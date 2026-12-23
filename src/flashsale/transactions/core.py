from dataclasses import dataclass, field
from datetime import datetime, timezone
import random
import time

from flashsale.adapters.base import Adapter, DBError, Row
from flashsale.migration import compute_discount
from flashsale.workload.generator import Request

# ol_dist_info của P0/P1/P2 là hằng: không đọc dòng stock chỉ để lấy chuỗi đệm (đọc thêm sẽ giữ khóa lâu hơn
# trên dòng nóng). Khác loader TPC-C chuẩn và khác `legacy`; ghi trong docs/assumptions.md.
DIST_FILLER = "FLASHSALE-NO-DIST-INFO"


@dataclass
class TxnContext:
    """Trạng thái của MỘT worker cho các biến thể mục 2.2 và 2.4 (mỗi worker có adapter riêng nên không chia sẻ)."""
    variant: str = "legacy"
    slots: int = 1
    hot_items: frozenset[int] = frozenset()
    order_id_batch: int = 0
    rng: random.Random = field(default_factory=random.Random)
    blocks: dict[tuple[int, int], list[int]] = field(default_factory=dict)
    slot_attempts: int = 0
    slot_items: int = 0
    # Cải tiến chia slot (mặc định tắt). `sold_out`: (kho, món) -> (số lượng nhỏ nhất đã bị từ chối sau một lần dò
    # đủ N slot, hạn hiệu lực theo time.monotonic). `merged`: các (kho, món) đã gộp về slot 0, chỉ dò slot 0.
    early_exit: bool = False
    early_exit_ttl: float = 1.0
    merge_slots: bool = False
    slot_probe: str = "lock"  # lock | ordered | peek (xem config.Settings)
    sold_out: dict[tuple[int, int], tuple[int, float]] = field(default_factory=dict)
    merged: set[tuple[int, int]] = field(default_factory=set)
    merge_pending: tuple[int, int, int] | None = None
    early_exits: int = 0
    false_rejects: int = 0
    merges: int = 0
    merge_errors: int = 0
    lock_order: bool = False
    nowait: bool = False
    design_b: bool = False
    design_b_txn: bool = False
    stored_procedure: bool = False
    migration_strategy: str = "none"
    migration_active: bool = True
    item_prices: dict[int, int] = field(default_factory=dict)
    migrated_on_demand: int = 0
    migration_conflicts: int = 0
    last_read_migrated: bool = False

    @property
    def is_2_1(self) -> bool:
        return (self.variant == "legacy" and self.order_id_batch == 0 and not self.lock_order
                and not self.nowait and not self.design_b and not self.stored_procedure
                and self.migration_strategy == "none")


def lookup(db: Adapter, req: Request) -> Row | None:
    if req.kind == "old_order":
        return None
    table = "orders" if req.kind == "new_order" else "history"
    return db.one(table, {"request_id": req.request_id})


def required(row: Row | None) -> Row:
    if row is None:
        raise DBError("application_error")
    return row


def execute(db: Adapter, req: Request, ctx: TxnContext | None = None) -> None:
    if ctx is None or not ctx.merge_slots:
        _execute(db, req, ctx)
        return
    ctx.merge_pending = None
    try:
        _execute(db, req, ctx)
    except DBError as exc:
        pending, ctx.merge_pending = ctx.merge_pending, None
        if exc.category == "out_of_stock" and pending is not None:
            # Giao dịch đã rollback; việc gộp chạy ở giao dịch riêng, lỗi (deadlock, xung đột) thì bỏ qua và
            # giữ nguyên kết quả từ chối của yêu cầu này.
            try:
                merge_slots(db, ctx, *pending)
            except Exception:
                ctx.merge_errors += 1
        raise


def _execute(db: Adapter, req: Request, ctx: TxnContext | None = None) -> None:
    if ctx is not None:
        ctx.last_read_migrated = False
    if ctx is not None and ctx.design_b and req.kind == "new_order":
        # Thiết kế (b): KHÔNG có giao dịch nhiều tài liệu (xem new_order_b).
        if ctx.design_b_txn:
            # b_txn: cùng cách nhúng như (b) nhưng toàn bộ đơn trong một giao dịch nhiều tài liệu: lỗi thì cả giao
            # dịch abort, không cần hoàn kho thủ công.
            with db.atomic():
                if not (req.idempotent and lookup(db, req) is not None):
                    _new_order_b(db, req, compensate=False)
            return
        if not (req.idempotent and lookup(db, req) is not None):
            new_order_b(db, req)
        return
    if ctx is not None and ctx.stored_procedure and req.kind == "new_order":
        # T4 (MySQL): cả giao dịch là một CALL; thủ tục tự BEGIN/COMMIT nên không dùng db.atomic().
        if not (req.idempotent and lookup(db, req) is not None):
            items = sorted(req.items) if ctx.lock_order else req.items
            db.call_new_order(req.warehouse, req.district, req.customer, req.request_id, req.run_id, list(items),
                              datetime.now(timezone.utc).replace(tzinfo=None))
        return
    if ctx is not None and ctx.order_id_batch > 0 and req.kind == "new_order":
        # Xin lô mã đơn TRƯỚC khi mở giao dịch của đơn (giao dịch riêng, commit ngay): BEGIN lồng trong một
        # giao dịch đang mở sẽ chốt giao dịch đó.
        ensure_order_ids(db, ctx, req.warehouse, req.district)
    with db.atomic():
        if req.idempotent and lookup(db, req) is not None:
            return
        if req.kind == "new_order":
            if ctx is None or ctx.is_2_1:
                new_order(db, req)
            else:
                new_order(db, req, ctx)
        elif req.kind == "old_order":
            old_order(db, req, ctx)
        else:
            payment(db, req)


def ensure_order_ids(db: Adapter, ctx: TxnContext, w: int, d: int) -> None:
    block = ctx.blocks.get((w, d))
    if block is not None and block[0] < block[1]:
        return
    key = {"d_w_id": w, "d_id": d}
    with db.atomic():
        first = required(db.one("district", key, lock=True))["d_next_o_id"]
        db.change("district", key, increment={"d_next_o_id": ctx.order_id_batch})
    # Chỉ ghi nhận lô sau khi commit thành công; lỗi thì ném DBError ra cho vòng retry của runner.
    ctx.blocks[(w, d)] = [first, first + ctx.order_id_batch]


def take_order_id(db: Adapter, req: Request, ctx: TxnContext | None) -> int:
    if ctx is not None and ctx.order_id_batch > 0:
        block = ctx.blocks[(req.warehouse, req.district)]
        order_id = block[0]
        # Mã đã lấy không trả lại nếu giao dịch bị hủy: chấp nhận khoảng trống mã, không bao giờ trùng mã.
        block[0] += 1
        return order_id
    key = {"d_w_id": req.warehouse, "d_id": req.district}
    order_id = required(db.one("district", key, lock=True))["d_next_o_id"]
    db.change("district", key, increment={"d_next_o_id": 1})
    return order_id


def take_stock(db: Adapter, req: Request, ctx: TxnContext, item: int, quantity: int,
               warehouse: int | None = None) -> None:
    """Trừ kho theo variant; hết hàng thì ném DBError('out_of_stock') để cả giao dịch rollback."""
    w = req.warehouse if warehouse is None else warehouse
    key = {"s_w_id": w, "s_i_id": item}
    stats = {"s_ytd": quantity, "s_order_cnt": 1}
    if ctx.variant == "p0":
        # Đọc rồi ghi: giá trị tuyệt đối tính ở ứng dụng, không khóa lúc đọc, nên hai giao dịch đồng thời
        # có thể ghi đè nhau (mất cập nhật) trên hệ không phát hiện được xung đột.
        current = required(db.one("stock", key))["s_quantity"]
        if current < quantity:
            raise DBError("out_of_stock")
        db.change("stock", key, set_values={"s_quantity": current - quantity}, increment=stats)
    elif ctx.variant == "p1" or item not in ctx.hot_items:
        if db.change("stock", key, increment={"s_quantity": -quantity, **stats},
                     at_least={"s_quantity": quantity}) != 1:
            raise DBError("out_of_stock")
    else:
        # P2, món nóng: chọn ngẫu nhiên một slot; slot không đủ thì thử lần lượt các slot còn lại.
        first = ctx.rng.randrange(ctx.slots)
        ctx.slot_items += 1  # đếm mọi lần trừ món nóng (kể cả thất bại hết hàng) làm mẫu số của số lần thử
        if ctx.early_exit:
            blocked = ctx.sold_out.get((w, item))
            if blocked is not None and quantity >= blocked[0] and time.monotonic() < blocked[1]:
                # Chặn sớm: một lần dò đủ N slot gần đây đã không tìm được slot đủ số lượng này (tồn chỉ giảm,
                # nên số lượng lớn hơn cũng không đủ). Không chạm DBMS; hạn hiệu lực ngắn để dò lại định kỳ.
                ctx.early_exits += 1
                raise DBError("out_of_stock")
        merged = (w, item) in ctx.merged
        if merged:
            order = [0]
        elif ctx.slot_probe == "ordered":
            order = list(range(ctx.slots))
        else:
            order = [(first + step) % ctx.slots for step in range(ctx.slots)]
        if ctx.slot_probe == "peek":
            # Đọc không khóa: chỉ để bỏ qua slot không đủ hàng; điều kiện trong UPDATE vẫn quyết định tính đúng đắn.
            enough = {row["ss_slot"] for row in db.many("stock_slot", {"ss_w_id": w, "ss_i_id": item})
                      if row["ss_quantity"] >= quantity}
            order = [number for number in order if number in enough]
        for number in order:
            ctx.slot_attempts += 1
            slot = {"ss_w_id": w, "ss_i_id": item, "ss_slot": number}
            if db.change("stock_slot", slot, increment={"ss_quantity": -quantity, "ss_ytd": quantity,
                                                        "ss_order_cnt": 1},
                         at_least={"ss_quantity": quantity}) == 1:
                return
        if ctx.early_exit:
            previous = ctx.sold_out.get((w, item))
            now = time.monotonic()
            smallest = min(previous[0], quantity) if previous is not None and now < previous[1] else quantity
            ctx.sold_out[w, item] = (smallest, now + ctx.early_exit_ttl)
        if ctx.merge_slots and not merged:
            ctx.merge_pending = (w, item, quantity)
        raise DBError("out_of_stock")


def merge_slots(db: Adapter, ctx: TxnContext, w: int, item: int, quantity: int) -> None:
    """Chia slot linh hoạt: sau một lần dò đủ N slot không đủ `quantity`, đọc lại mọi slot (khóa theo thứ tự slot
    tăng dần). Nếu tổng vẫn >= quantity thì đây là từ chối oan (hàng kẹt): chuyển hàng của slot 1..N-1 về slot 0 để
    mọi yêu cầu sau chỉ dò một slot. Tổng tồn không đổi nên ba luật tồn kho vẫn đúng."""
    key = {"ss_w_id": w, "ss_i_id": item}
    with db.atomic():
        rows = [required(db.one("stock_slot", {**key, "ss_slot": slot}, lock=True)) for slot in range(ctx.slots)]
        total = sum(row["ss_quantity"] for row in rows)
        complete = True  # false nếu có slot không chuyển được (đọc không khóa như MongoDB, đổi giữa chừng)
        if total >= quantity:
            for slot, row in enumerate(rows[1:], 1):
                moved = row["ss_quantity"]
                if moved <= 0:
                    continue
                if db.change("stock_slot", {**key, "ss_slot": slot}, increment={"ss_quantity": -moved},
                             at_least={"ss_quantity": moved}) == 1:
                    db.change("stock_slot", {**key, "ss_slot": 0}, increment={"ss_quantity": moved})
                else:
                    complete = False
        others_empty = all(row["ss_quantity"] == 0 for row in rows[1:])
    # Chỉ ghi nhận sau khi giao dịch gộp đã commit.
    if total >= quantity:
        ctx.false_rejects += 1
        ctx.merges += 1
        # Slot 0 vừa được dồn thêm hàng: bỏ ghi nhớ "đã hết" cũ, nếu không chặn sớm sẽ từ chối oan thêm tới hết hạn.
        ctx.sold_out.pop((w, item), None)
    if (total >= quantity and complete) or others_empty:
        ctx.merged.add((w, item))


def new_order(db: Adapter, req: Request, ctx: TxnContext | None = None) -> None:
    w, d = req.warehouse, req.district
    legacy = ctx is None or ctx.variant == "legacy"
    order_id = take_order_id(db, req, ctx)
    lines = []
    # Kho cung cấp từng món (đơn nhiều kho, mục 2.3 nhóm E); không có `supply` thì mọi món lấy từ kho nhà.
    entries = [(item, quantity, req.supply[i] if req.supply else w) for i, (item, quantity) in enumerate(req.items)]
    # T4: khóa các món theo (kho, i_id) tăng dần để hai đơn không giữ khóa theo thứ tự ngược nhau (deadlock).
    if ctx is not None and ctx.lock_order:
        entries.sort(key=lambda entry: (entry[2], entry[0]))
    all_local = int(all(entry[2] == w for entry in entries))
    for line_number, (item, quantity, sw) in enumerate(entries, 1):
        if legacy:
            key = {"s_w_id": sw, "s_i_id": item}
            stock = required(db.one("stock", key, lock=True, **({"nowait": True} if ctx and ctx.nowait else {})))
            if stock["s_quantity"] < quantity:
                raise DBError("out_of_stock")
            price = required(db.one("item", {"i_id": item}))["i_price"]
            db.change("stock", key, increment={"s_quantity": -quantity,
                                               "s_ytd": quantity, "s_order_cnt": 1})
            dist_info = stock[f"s_dist_{d:02d}"]
        else:
            take_stock(db, req, ctx, item, quantity, sw)
            price = required(db.one("item", {"i_id": item}))["i_price"]
            dist_info = DIST_FILLER
        line = dict(ol_w_id=w, ol_d_id=d, ol_o_id=order_id, ol_number=line_number,
                    ol_i_id=item, ol_supply_w_id=sw, ol_quantity=quantity, ol_delivery_d=None,
                    ol_amount=quantity * price, ol_dist_info=dist_info,
                    run_id=req.run_id)
        if ctx is not None and ctx.migration_strategy != "none":
            line["ol_discount"] = compute_discount(quantity, price)
            line["ol_mig_state"] = "MIGRATED"
        lines.append(line)
    db.insert("orders", dict(o_w_id=w, o_d_id=d, o_id=order_id, o_c_id=req.customer,
                            o_entry_d=datetime.now(timezone.utc).replace(tzinfo=None),
                            o_carrier_id=None, o_ol_cnt=len(lines), o_all_local=all_local,
                            request_id=req.request_id, run_id=req.run_id))
    db.insert("new_order", dict(no_w_id=w, no_d_id=d, no_o_id=order_id, run_id=req.run_id))
    db.insert_many("order_line", lines)


def new_order_b(db: Adapter, req: Request) -> None:
    """MongoDB thiết kế (b), đề mục 2.1/2.2: đơn nhúng order_lines trong một tài liệu orders; mỗi món trừ kho bằng một
    updateOne có điều kiện (nguyên tử trên MỘT tài liệu stock); hoàn lại các món đã trừ nếu gặp món hết hàng hoặc
    không ghi được đơn. Mã đơn lấy bằng findOneAndUpdate $inc. Điểm cam kết là việc ghi tài liệu orders (khóa UNIQUE
    request_id). Giới hạn đã biết của (b): nếu tiến trình chết giữa lúc trừ kho và lúc ghi đơn (hoặc kết quả ghi đơn
    không xác định và không đọc lại được), kho bị trừ mà không có đơn; validator luật 2 sẽ báo lệch."""
    try:
        _new_order_b(db, req)
    except DBError:
        raise
    except Exception as exc:
        converted = db.as_db_error(exc)
        if converted is exc:
            raise
        raise converted from exc


def _new_order_b(db: Adapter, req: Request, compensate: bool = True) -> None:
    w, d = req.warehouse, req.district
    order_id = db.take_counter("district", {"d_w_id": w, "d_id": d}, "d_next_o_id", 1)
    deducted: list[tuple[int, int]] = []
    keep_stock = False
    try:
        lines = []
        for line_number, (item, quantity) in enumerate(req.items, 1):
            if db.change("stock", {"s_w_id": w, "s_i_id": item},
                         increment={"s_quantity": -quantity, "s_ytd": quantity, "s_order_cnt": 1},
                         at_least={"s_quantity": quantity}) != 1:
                raise DBError("out_of_stock")
            deducted.append((item, quantity))
            price = required(db.one("item", {"i_id": item}))["i_price"]
            lines.append(dict(ol_number=line_number, ol_i_id=item, ol_supply_w_id=w, ol_quantity=quantity,
                              ol_amount=quantity * price, ol_dist_info=DIST_FILLER))
        try:
            db.insert("orders", dict(o_w_id=w, o_d_id=d, o_id=order_id, o_c_id=req.customer,
                                    o_entry_d=datetime.now(timezone.utc).replace(tzinfo=None),
                                    o_carrier_id=None, o_ol_cnt=len(lines), o_all_local=1,
                                    request_id=req.request_id, run_id=req.run_id, order_lines=lines))
        except Exception as exc:
            if getattr(db.as_db_error(exc), "category", None) == "duplicate_key":
                raise  # chắc chắn không phải tài liệu của lần này: hoàn kho rồi để vòng retry đối chiếu
            try:
                present = lookup(db, req) is not None
            except Exception:
                keep_stock = True  # không xác định được: giữ nguyên, tránh hoàn kho cho một đơn có thể đã ghi
                raise
            if not present:
                raise
        keep_stock = True  # từ đây đơn đã cam kết: lỗi ở bước sau không được hoàn kho
        db.insert("new_order", dict(no_w_id=w, no_d_id=d, no_o_id=order_id, run_id=req.run_id))
    except BaseException:
        if compensate and not keep_stock:
            for item, quantity in reversed(deducted):
                for _ in range(3):  # hoàn kho tốt nhất có thể; thất bại hẳn thì luật 2 sẽ phát hiện
                    try:
                        db.change("stock", {"s_w_id": w, "s_i_id": item},
                                  increment={"s_quantity": quantity, "s_ytd": -quantity, "s_order_cnt": -1})
                        break
                    except Exception:
                        continue
        raise


def old_order(db: Adapter, req: Request, ctx: TxnContext | None = None) -> list[Row]:
    """Giao dịch đọc 'Xem đơn cũ' (mục 2.4). Chọn một đơn nạp sẵn và đọc các dòng order_line của đơn đó.
    Ở P1 (eager) và P2 (batch): ứng dụng đọc tương thích cả dòng cũ lẫn mới. Ở P3 (lazy): nếu gặp dòng
    UNMIGRATED thì chuyển dòng đó bằng cập nhật có điều kiện ngay trước khi trả kết quả."""
    key = {"ol_w_id": req.warehouse, "ol_d_id": req.district, "ol_o_id": req.order_id}
    lines = db.many("order_line", key)
    if not lines:
        raise DBError("application_error")
    migrated_any = False
    for line in lines:
        if line.get("ol_mig_state") == "MIGRATED" and line.get("ol_discount") is not None:
            continue
        price = ctx.item_prices.get(line["ol_i_id"]) if ctx and ctx.item_prices else None
        if price is None:
            price = required(db.one("item", {"i_id": line["ol_i_id"]}))["i_price"]
        discount = compute_discount(line["ol_quantity"], price)
        if ctx is not None and ctx.migration_strategy == "lazy" and ctx.migration_active:
            line_key = {
                "ol_w_id": line["ol_w_id"], "ol_d_id": line["ol_d_id"],
                "ol_o_id": line["ol_o_id"], "ol_number": line["ol_number"],
                "ol_mig_state": "UNMIGRATED",
            }
            changed = db.change("order_line", line_key,
                                set_values={"ol_discount": discount, "ol_mig_state": "MIGRATED"})
            if changed == 1:
                ctx.migrated_on_demand += 1
                migrated_any = True
            else:
                ctx.migration_conflicts += 1
        line["ol_discount"] = discount
    if ctx is not None:
        ctx.last_read_migrated = migrated_any
    return lines


def payment(db: Adapter, req: Request) -> None:
    w, d, amount = req.warehouse, req.district, req.amount
    if req.payment_ytd:
        db.change("warehouse", {"w_id": w}, increment={"w_ytd": amount})
        db.change("district", {"d_w_id": w, "d_id": d}, increment={"d_ytd": amount})
    changed = db.change("customer", {"c_w_id": w, "c_d_id": d, "c_id": req.customer},
                        increment={"c_balance": -amount, "c_ytd_payment": amount, "c_payment_cnt": 1})
    if changed != 1:
        raise DBError("application_error")
    db.insert("history", dict(h_c_w_id=w, h_c_d_id=d, h_c_id=req.customer, h_w_id=w, h_d_id=d,
                             h_date=datetime.now(timezone.utc).replace(tzinfo=None),
                             h_amount=amount, h_data="FLASHSALE", request_id=req.request_id))
