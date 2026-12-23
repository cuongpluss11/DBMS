import argparse
from contextlib import contextmanager
from dataclasses import replace
import json
import logging
from pathlib import Path
import subprocess
import sys

from flashsale.adapters.base import Endpoint, open_adapter
from flashsale.benchmark.metrics import write_json
from flashsale.benchmark.runner import run_one
from flashsale.config import ISOLATIONS, SLOT_PROBES, MIGRATION_STRATEGIES, VARIANTS, Settings, read_settings, uses_migration, uses_slots
from flashsale.data.loader import fingerprint, load, reset
from flashsale.infra import (BUDGET_CPUS, BUDGET_MEMORY_BYTES, ENGINES, ROOT, active_engines, container_limits, endpoint, enforce_one,
                            host_info, pd_status, project_lock, ready, remote_nodes, source_hashes, setting, start, stop, tcp_rtt_ms)
from flashsale.validation.checks import validate

RESULTS = ROOT / "results"


@contextmanager
def connect(target: Endpoint, *, admin: bool = False):
    # Đối soát, nạp và reset dữ liệu có thể chạy hàng chục giây trên dataset lớn (vd. aggregation MongoDB sau lượt
    # 2.000 TPS); timeout 15 giây của client đo gây NetworkTimeout giả. Client đo dùng timeout riêng ở runner.
    db = open_adapter(target, admin=admin, timeout=float(setting("FLASHSALE_ADMIN_TIMEOUT_SECONDS", "900")))
    try:
        yield db
    finally:
        db.close()


def state_path(target: Endpoint) -> Path:
    return RESULTS / "datasets" / f"{target.engine}-{target.database}.json"


def load_dataset(target: Endpoint, cfg: Settings) -> dict:
    path = state_path(target)
    path.parent.mkdir(parents=True, exist_ok=True)
    state = {"engine": target.engine, "database": target.database,
             "fingerprint": fingerprint(cfg.dataset, cfg.seed, cfg.idempotency, cfg.orders_key),
             "status": "loading"}
    write_json(path, state)
    with connect(target, admin=True) as db:
        db.create(idempotency=cfg.idempotency, orders_key=cfg.orders_key)
        state["counts"] = load(db, cfg.dataset, cfg.seed)
    state["status"] = "ready"
    write_json(path, state)
    return state


def dataset_state(target: Endpoint, cfg: Settings) -> dict:
    path = state_path(target)
    if not path.is_file():
        raise ValueError("Dataset chưa được đăng ký bằng lệnh load của dự án")
    state = json.loads(path.read_text(encoding="utf-8"))
    if state["fingerprint"] != fingerprint(cfg.dataset, cfg.seed, cfg.idempotency, cfg.orders_key):
        raise ValueError("Dataset hoặc seed của config khác lúc load")
    if "counts" not in state:
        raise ValueError("Dataset chưa nạp xong, hãy tạo dataset mới")
    return state


def restore(target: Endpoint, cfg: Settings, state: dict) -> dict:
    path = state_path(target)
    state = {**state, "status": "resetting"}
    write_json(path, state)
    with connect(target) as db:
        reset(db, cfg.dataset)
    state["status"] = "ready"
    write_json(path, state)
    return state


def assert_baseline(db, cfg: Settings, state: dict) -> None:
    if state["status"] != "ready":
        raise RuntimeError("Dataset đã sử dụng, cần reset có xác nhận trước khi chạy")
    counts = {table: db.count(table) for table in state["counts"]}
    if counts != state["counts"]:
        raise RuntimeError(f"Dataset khác số dòng sau load: {counts}")
    report = validate(db, cfg.dataset, "", [])
    if report["status"] != "VALID":
        raise RuntimeError("Dataset khác tồn đầu hoặc có dòng benchmark trước khi đo")


MYSQL_BASELINES = {"baseline", "baseline-tuned"}
# Điểm θ=0 uniform (8 client) và 1 client cho từng hệ: tài liệu yêu cầu "một điểm θ = 0 với 1 client cho mỗi hệ".
CROSS_ENGINE_BASELINES = {"baseline-cross"}
DEFAULT_BUFFER_POOL_BYTES = 128 * 1024 ** 2


def check_mysql_variant(cfg: Settings, server: dict) -> None:
    """'MySQL-mặc-định' (nhãn baseline) phải chạy buffer pool mặc định, còn 'MySQL-chỉnh'
    (baseline-tuned) phải lớn hơn mặc định; tránh gắn nhầm nhãn so với cấu hình thật."""
    pool = server.get("buffer_pool_bytes")
    if cfg.label == "baseline" and pool != DEFAULT_BUFFER_POOL_BYTES:
        raise ValueError(f"Baseline MySQL-mặc-định cần buffer pool {DEFAULT_BUFFER_POOL_BYTES}, đang là {pool}")
    if cfg.label == "baseline-tuned" and (pool is None or pool <= DEFAULT_BUFFER_POOL_BYTES):
        raise ValueError("baseline-tuned cần đặt FLASHSALE_MYSQL_BUFFER_POOL_BYTES lớn hơn mặc định rồi start lại MySQL")


def run(target: Endpoint, cfg: Settings, config_path: Path, *, reset_between: bool) -> list[dict]:
    if cfg.repetitions > 1 and not reset_between:
        raise ValueError("Thêm --reset-between để cho phép khôi phục dataset giữa các lần lặp")
    if cfg.label in CROSS_ENGINE_BASELINES and (cfg.theta != 0 or cfg.hot_item):
        raise ValueError("baseline-cross dùng theta=0 và tắt hot_item")
    if cfg.label in MYSQL_BASELINES and (target.engine != "mysql" or cfg.theta != 0 or cfg.hot_item):
        raise ValueError("Baseline dùng MySQL, theta=0 và tắt hot_item")
    if (cfg.nowait or cfg.lock_order) and target.engine == "mongo":
        raise ValueError("lock_order và nowait chỉ áp dụng cho MySQL và TiDB (đòn bẩy T4)")
    if cfg.placement != "none" and target.engine != "tidb":
        raise ValueError("placement chỉ áp dụng cho TiDB")
    if cfg.stored_procedure and target.engine != "mysql":
        raise ValueError("stored_procedure chỉ áp dụng cho MySQL (TiDB không hỗ trợ, MongoDB không có)")
    if cfg.mongo_design != "a" and target.engine != "mongo":
        raise ValueError("mongo_design chỉ áp dụng cho MongoDB")
    if cfg.txn_mode != "default" and target.engine != "tidb":
        raise ValueError("txn_mode chỉ áp dụng cho TiDB")
    if cfg.isolation != "default" and target.engine == "mongo":
        raise ValueError("isolation chỉ áp dụng cho MySQL và TiDB")
    state = dataset_state(target, cfg)
    environment = host_info()
    environment["source_sha256"] = source_hashes()
    # Ghi chú tự do của người vận hành cho lượt chạy (ví dụ "ebs_iops=10000"), để tách nhóm khi tổng hợp.
    environment["run_note"] = setting("FLASHSALE_RUN_NOTE")
    # RTT mạng tới DBMS khi DBMS ở máy khác (AWS); null khi chạy cục bộ.
    environment["db_tcp_rtt_ms"] = None if target.host in ("127.0.0.1", "localhost") else tcp_rtt_ms(target.host, target.port)
    if target.engine == "tidb":
        environment["pd"] = pd_status()
    limits = container_limits(target.engine)
    if remote_nodes() is None and (environment["docker_cpu_count"] < BUDGET_CPUS
                                   or environment["docker_memory_bytes"] < BUDGET_MEMORY_BYTES):
        raise RuntimeError(f"Docker cần ít nhất {BUDGET_CPUS} CPU và {BUDGET_MEMORY_BYTES // 1024 ** 3} GiB RAM "
                           "cho ngân sách container")
    reports = []
    for repetition in range(1, cfg.repetitions + 1):
        if repetition > 1:
            state = restore(target, cfg, state)
        with connect(target) as db:
            assert_baseline(db, cfg, state)
            check_mysql_variant(cfg, db.ping(cfg.concurrency))
            write_json(state_path(target), {**state, "status": "dirty"})
            reports.append(run_one(target, cfg, db, repetition, RESULTS, environment,
                                   limits, str(config_path), state))
            if reports[-1]["validation"]["status"] == "INVALID":
                break
    return reports


def project_smoke(engine: str, cfg: Settings, config: Path, *, manage: bool) -> list[dict]:
    if cfg.label != "smoke" or cfg.repetitions != 1:
        raise ValueError("Lệnh smoke yêu cầu cấu hình smoke với đúng một lần lặp")
    target = endpoint(engine)
    was_running = bool(active_engines()[engine])
    try:
        if manage and not was_running:
            start(engine)
        enforce_one(engine)
        try:
            load_dataset(target, cfg)
            return run(target, cfg, config, reset_between=False)
        finally:
            if state_path(target).is_file():
                with connect(target, admin=True) as db:
                    db.drop()
                state_path(target).unlink()
    finally:
        if manage and not was_running:
            stop(engine)


def parser() -> argparse.ArgumentParser:
    cli = argparse.ArgumentParser(prog="flashsale")
    commands = cli.add_subparsers(dest="command", required=True)
    setup = commands.add_parser("setup")
    setup.add_argument("--smoke-all", action="store_true")
    commands.add_parser("doctor")
    report = commands.add_parser("report", help="Tổng hợp results/ thành INDEX.csv và SUMMARY.md (không cần DBMS)")
    report.add_argument("--results-dir", type=Path, default=ROOT / "results" / "official" / "2.1")
    report.add_argument("--out", type=Path, default=None, help="Mặc định: cùng thư mục với --results-dir")
    for name in ("start", "stop", "status", "load", "reset", "run", "benchmark", "validate", "smoke", "drop"):
        command = commands.add_parser(name)
        command.add_argument("engine", choices=ENGINES)
        if name in {"load", "reset", "run", "benchmark", "smoke"}:
            command.add_argument("--config", type=Path, default=ROOT / "configs" /
                                 ("smoke.toml" if name == "smoke" else "baseline.toml"))
        if name in {"reset", "run", "benchmark", "drop"}:
            command.add_argument("--dataset", required=True)
        if name in {"reset", "drop"}:
            command.add_argument("--confirm", required=True)
        if name in {"run", "benchmark"}:
            command.add_argument("--reset-between", action="store_true")
            command.add_argument("--concurrency", type=int)
            command.add_argument("--warehouse-mode", choices=("uniform", "single-warehouse"))
            command.add_argument("--repetitions", type=int)
            command.add_argument("--theta", type=float, choices=(0, 0.3, 0.5, 0.7, 0.9))
            command.add_argument("--hot-item", action=argparse.BooleanOptionalAction, default=None,
                                 help="Mọi yêu cầu chọn đúng một món (mức cực đoan của đề)")
            add_variant_arguments(command)
        if name == "validate":
            command.add_argument("--run-id", required=True)
        if name == "smoke":
            command.add_argument("--start", action="store_true")
            add_variant_arguments(command)
    return cli


VARIANT_FIELDS = ("variant", "slots", "hot_items", "order_id_batch", "arrival_rate", "queue_size",
                  "p99_limit_ms", "abort_limit_pct", "limit_min", "limit_decrease_factor", "limit_increase_step",
                  "early_exit", "early_exit_ttl_seconds", "merge_slots", "slot_probe", "isolation", "lock_order", "nowait", "txn_mode", "mongo_design", "stored_procedure", "order_warehouses_min",
                  "order_warehouses_max", "warehouse_groups", "placement", "placement_scope", "placement_slot_items",
                  "migration_strategy", "old_order_read_pct", "migration_batch_size", "migration_sleep_ms",
                  "migration_delay_seconds")


def add_variant_arguments(command) -> None:
    """Biến thể trừ kho của mục 2.2 và chiến lược chuyển dữ liệu của mục 2.4 (mặc định tắt để 2.1 không đổi)."""
    command.add_argument("--variant", choices=VARIANTS,
                         help="legacy (2.1), p0 đọc rồi ghi, p1 cập nhật có điều kiện, p2 chia tồn kho thành slot, "
                              "p3 = p2 + điều tiết thích ứng")
    command.add_argument("--slots", type=int, help="p2: số slot N mỗi món nóng mỗi kho")
    command.add_argument("--hot-items", type=int, dest="hot_items", help="p2: số món đầu bảng hạng Zipf được chia slot")
    command.add_argument("--order-id-batch", type=int, dest="order_id_batch",
                         help="0 = tăng d_next_o_id mỗi đơn; B > 0 = mỗi worker xin lô B mã đơn")
    command.add_argument("--arrival-rate", type=float, dest="arrival_rate",
                         help="Tải vòng mở: số yêu cầu đến mỗi giây (tổng); 0 = vòng kín")
    command.add_argument("--queue-size", type=int, dest="queue_size", help="Hàng đợi hữu hạn Q mỗi process (vòng mở)")
    command.add_argument("--p99-limit-ms", type=float, dest="p99_limit_ms", help="P3: ngưỡng p99 dịch vụ (ms)")
    command.add_argument("--abort-limit-pct", type=float, dest="abort_limit_pct", help="P3: ngưỡng tỉ lệ hủy (%%)")
    command.add_argument("--limit-min", type=int, dest="limit_min", help="P3: sàn của giới hạn đồng thời")
    command.add_argument("--limit-decrease-factor", type=float, dest="limit_decrease_factor",
                         help="P3: hệ số giảm giới hạn khi vượt ngưỡng (mặc định 0,5 = giảm một nửa)")
    command.add_argument("--limit-increase-step", type=int, dest="limit_increase_step",
                         help="P3: bước tăng giới hạn mỗi giây khi dưới ngưỡng (mặc định 1)")
    command.add_argument("--early-exit", action=argparse.BooleanOptionalAction, default=None, dest="early_exit",
                         help="P2/P3: chặn sớm yêu cầu khi một lần dò đủ N slot vừa không đủ hàng")
    command.add_argument("--early-exit-ttl-seconds", type=float, dest="early_exit_ttl_seconds",
                         help="P2/P3: số giây một worker tin kết quả 'đã hết' trước khi dò lại")
    command.add_argument("--merge-slots", action=argparse.BooleanOptionalAction, default=None, dest="merge_slots",
                         help="P2/P3: chia slot linh hoạt, gộp slot về slot 0 khi gặp từ chối oan (hàng kẹt)")
    command.add_argument("--slot-probe", choices=SLOT_PROBES, dest="slot_probe",
                         help="P2/P3: cách dò slot: lock (vòng tròn, giữ khóa) | ordered (từ slot 0) | peek (đọc trước)")
    command.add_argument("--isolation", choices=ISOLATIONS,
                         help="Mức cô lập của phiên tải (MySQL, TiDB): default | read-committed")
    command.add_argument("--lock-order", action=argparse.BooleanOptionalAction, default=None, dest="lock_order",
                         help="T4: khóa các món của đơn theo i_id tăng dần (MySQL, TiDB)")
    command.add_argument("--nowait", action=argparse.BooleanOptionalAction, default=None,
                         help="T4: SELECT ... FOR UPDATE NOWAIT rồi thử lại (MySQL, TiDB; chỉ variant legacy)")
    command.add_argument("--stored-procedure", action=argparse.BooleanOptionalAction, default=None,
                         dest="stored_procedure",
                         help="T4: cả giao dịch đặt hàng trong một stored procedure (chỉ MySQL, variant legacy)")
    command.add_argument("--order-warehouses-min", type=int, dest="order_warehouses_min",
                         help="2.3 nhóm E: số kho tối thiểu mỗi đơn chạm (1-4)")
    command.add_argument("--order-warehouses-max", type=int, dest="order_warehouses_max",
                         help="2.3 nhóm E: số kho tối đa mỗi đơn chạm (1-4)")
    command.add_argument("--warehouse-groups", type=int, dest="warehouse_groups",
                         help="2.3 nhóm E: chia W kho thành nhóm; đơn nhiều kho chỉ chọn kho cùng nhóm")
    command.add_argument("--placement", choices=("none", "spread", "group"),
                         help="2.3 (TiDB): tách Region theo kho và đặt leader: spread | group | none (PD tự quyết)")
    command.add_argument("--placement-scope", choices=("stock", "all"), dest="placement_scope",
                         help="2.3: chỉ stock (và stock_slot) hay mọi bảng bắt đầu bằng mã kho")
    command.add_argument("--placement-slot-items", type=int, dest="placement_slot_items",
                         help="2.3 nhóm C: số món nóng đầu bảng hạng có slot được tách và đặt leader")
    command.add_argument("--mongo-design", choices=("a", "b", "b_txn"), dest="mongo_design",
                         help="T4: MongoDB (a) giao dịch nhiều tài liệu | (b) nhúng order_line, updateOne từng món "
                              "| b_txn: như (b) nhưng trong một giao dịch (cần --variant p1)")
    command.add_argument("--txn-mode", choices=("default", "optimistic", "pessimistic"), dest="txn_mode",
                         help="T4: chế độ giao dịch của TiDB")
    command.add_argument("--migration-strategy", choices=MIGRATION_STRATEGIES, dest="migration_strategy",
                         help="Mục 2.4: none, eager (P1), batch (P2), lazy (P3)")
    command.add_argument("--old-order-read-pct", type=float, dest="old_order_read_pct",
                         help="Mục 2.4: tỉ lệ %% giao dịch 'Xem đơn cũ' (q = 5, 25, 50)")
    command.add_argument("--migration-batch-size", type=int, dest="migration_batch_size",
                         help="Mục 2.4 P2/P3: cỡ lô chuyển nền (ví dụ 1000 hoặc 5000 dòng)")
    command.add_argument("--migration-sleep-ms", type=float, dest="migration_sleep_ms",
                         help="Mục 2.4 P2/P3: thời gian nghỉ giữa các lô nền (ms)")
    command.add_argument("--migration-delay-seconds", type=float, dest="migration_delay_seconds",
                         help="Mục 2.4: số giây đầu pha đo trước khi kích hoạt migration")


def execute_command(args) -> dict | list:
    command = args.command
    if command == "doctor":
        return {"environment": host_info(), "running": active_engines()}
    engine = args.engine
    if command == "start":
        return start(engine)
    if command == "stop":
        stop(engine)
        return {"status": "stopped"}
    if command == "status":
        return ready(engine, timeout=0) if active_engines()[engine] else {"status": "stopped"}
    if command == "smoke":
        smoke = read_settings(args.config)
        smoke = replace(smoke, **{name: getattr(args, name) for name in VARIANT_FIELDS
                                  if getattr(args, name) is not None})
        return project_smoke(engine, smoke, args.config, manage=args.start)
    enforce_one(engine)
    if command == "validate":
        from uuid import UUID
        if UUID(hex=args.run_id).hex != args.run_id:
            raise ValueError("run_id phải là UUID hex")
        folder = RESULTS / args.run_id
        manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
        if manifest["engine"] != engine:
            raise ValueError("DBMS khác manifest")
        from flashsale.config import Dataset
        target = endpoint(engine, manifest["database"])
        expected = json.loads((folder / "successful_new_orders.json").read_text(encoding="utf-8"))
        with connect(target) as db:
            return validate(db, Dataset(**manifest["config"]["dataset"]), args.run_id, expected,
                            manifest["dataset_state"]["counts"],
                            slots=uses_slots(manifest["config"].get("variant", "legacy")),
                            embedded=manifest["config"].get("mongo_design") in ("b", "b_txn"),
                            migration=uses_migration(manifest["config"].get("migration_strategy", "none")))

    target = endpoint(engine, getattr(args, "dataset", None))
    if command in {"reset", "drop"} and target.database != args.confirm:
        raise ValueError("--confirm phải khớp tên dataset Flash-sale")
    if command == "drop":
        if not state_path(target).is_file():
            raise ValueError("Dataset không thuộc registry của dự án")
        with connect(target, admin=True) as db:
            db.drop()
        state_path(target).unlink()
        return {"status": "dropped", "database": target.database}
    cfg = read_settings(args.config)
    if command == "load":
        return load_dataset(target, cfg)
    if command == "reset":
        return restore(target, cfg, dataset_state(target, cfg))
    cfg = replace(cfg, **{name: getattr(args, name) for name in ("concurrency", "warehouse_mode", "repetitions", "theta", "hot_item",
                                                                 *VARIANT_FIELDS)
                          if getattr(args, name) is not None})
    return run(target, cfg, args.config, reset_between=args.reset_between)


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    args = parser().parse_args()
    if args.command == "setup":
        return subprocess.call(["bash", str(ROOT / "scripts" / "setup.sh"),
                                *(["--smoke-all"] if args.smoke_all else [])], cwd=ROOT)
    if args.command == "report":
        try:
            from flashsale.benchmark.report import write_report
            print(json.dumps(write_report(args.results_dir, args.out or args.results_dir), indent=2))
            return 0
        except Exception as exc:
            logging.error("%s: %s", type(exc).__name__, exc)
            return 1
    try:
        with project_lock():
            result = execute_command(args)
        print(json.dumps(result, indent=2, default=str))
        results = result if isinstance(result, list) else [result]
        return int(any(item.get("status") == "INVALID" or item.get("validation", {}).get("status") == "INVALID"
                       for item in results))
    except Exception as exc:
        logging.error("%s: %s", type(exc).__name__, exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
