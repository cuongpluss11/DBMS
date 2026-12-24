# Kết quả đo mốc nền mục 2.1

## Cấu hình và kiểm tra trên AWS

Ngày chạy 2026-11-20 và 2026-11-21 trên AWS `us-east-1c`, mỗi thành phần một VM riêng, một VM tải riêng (Python), Ubuntu 24.04, một DBMS tại một thời điểm. Dữ liệu thô: [results/official/2.1-aws/](../results/official/2.1-aws/INDEX.csv) (152 lượt, `INDEX.csv`, `SUMMARY.md`, `logs/` gồm log ma trận và `iostat`, `integration/` gồm các lượt smoke của integration test). Các lượt Docker cũ (51 lượt) ở [results/official/2.1/](../results/official/2.1/INDEX.csv) là **số đo sơ bộ**, không dùng để so sánh chính thức. Dựng lại: [infra/aws/README.md](../infra/aws/README.md), `scripts/run-matrix-2.1.sh`, `scripts/aws-tidb-up.sh`.

**Cấu hình đo chính thức (khác Docker):** MySQL và MongoDB là một VM `c6i.4xlarge` giới hạn còn **12 vCPU / 24 GiB** (cpuset 0–11); TiDB gồm PD `c6i.large` (2 vCPU), TiDB server `c6i.xlarge` (4 vCPU) và 3 TiKV `m6i.large` (2 vCPU, 8 GiB mỗi nút) = **12 vCPU / 36 GiB**; mọi ổ dữ liệu gp3 **3000 IOPS / 125 MB/s**, cùng AZ. Máy tải `c6i.2xlarge` (8 vCPU) cho MySQL và `c6i.4xlarge` (16 vCPU) cho MongoDB ở 64–256 client và TiDB. Phiên bản: MySQL 8.4.8, MongoDB 8.0.20, TiDB/PD/TiKV v8.5.7. Độ bền: MySQL `innodb_flush_log_at_trx_commit=1` và `sync_binlog=1`; MongoDB `{w:"majority", j:true}`, cache WiredTiger 3 GiB; TiKV giữ đồng bộ log Raft mặc định, block cache 1 GiB, `max-replicas=1`. MySQL-mặc-định có buffer pool 128 MiB; MySQL-chỉnh 3 GiB. Manifest ghi `source_sha256` của mã nguồn (VM không có `.git` nên không có `git_commit`).

| Nội dung kiểm tra | Kết quả | Bằng chứng |
| --- | --- | --- |
| Phiên bản thực tế ba hệ | Đạt | `dbms.version` trong manifest; TiDB `Release Version: v8.5.7`, ba store TiKV `8.5.7` |
| Nạp và kiểm đếm 9 bảng/collection W=10 | Đạt | `dataset_state.counts` giống nhau ở cả ba hệ: warehouse 10, item 100.000, district 100, stock 1.000.000, customer 300.000, history 300.000, orders 300.000, new_order 90.000, order_line 2.998.678 |
| New-Order và Payment đúng trên các adapter | Đạt | `pytest -m integration` chạy **trên AWS** với DBMS ở VM riêng: 4 passed trên mỗi hệ (MySQL, MongoDB, TiDB); 152 lượt đo |
| Zipf/seed tái lập, uniform và single-warehouse | Đạt | Unit test; các lượt θ và kiểu kho trong `INDEX.csv` |
| Baseline MySQL theo thông số 2.1 | Đạt | MySQL-mặc-định, MySQL-chỉnh, một kho, 1 client: 3/3 VALID mỗi điểm |
| CSV/JSON, manifest phiên bản và tài nguyên | Đạt | `result.csv`, `result.json`, `manifest.json` mỗi lượt; `tps_per_second.csv` |
| Tự kiểm ba luật sau mỗi lượt | Đạt | 152 lượt; phép kiểm chéo SQL/aggregation của tài liệu `doc_check.violations = 0` ở mọi lượt có kết quả |
| EXPLAIN đúng chỉ mục | Đạt | `access_paths.plans` và `indexed=true` trong manifest của cả ba hệ |
| Region TiDB | Đạt (ghi nhận) | `stock` 5 Region, leader chỉ ở 2/3 store; `history` 16 Region (`SHARD_ROW_ID_BITS=4`, `PRE_SPLIT_REGIONS=4`), 1 peer mỗi Region |
| Lượt phụ: một kho, 1 client, `payment-ytd`, `idempotency-off` | Đạt | Xem bảng dưới; `idempotency-off` INVALID luật 3 trên cả ba hệ (TiDB: 3 đơn trùng ở lần chạy lại, lần chạy đầu không sinh đơn trùng) |
| Các mức θ và số client 8–256 | Đạt (lưới `evidence`) | Bảng dưới; lưới θ × client đo ở mục 2.2 |
| Kiểm warmup | Đạt (có lưu ý) | `warmup_stability`, `tps_per_second.csv` và hình [TPS mỗi giây, 8 client](../results/official/2.1-aws/plots/tps-per-second-8-client.svg), [64 và 256 client](../results/official/2.1-aws/plots/tps-per-second-64-256-client.svg) (`scripts/plot_tps_per_second.py`); xem lưu ý dưới |
| Nút thắt đĩa xác nhận bằng `iostat` | Đạt | `logs/*/iostat-*.gz` cho từng hệ |

### Kết quả chính (TPS trung vị của 3 lần lặp, 8 client, θ=0, kho uniform, tồn 10^9)

| Điểm | MySQL | MongoDB | TiDB |
| --- | --- | --- | --- |
| Baseline (MySQL-mặc-định; cross cho hệ khác) | 259 (p99 150 ms) | 448 (p99 54 ms) | 447 (p99 46 ms) |
| MySQL-chỉnh (buffer pool 3 GiB) | 438 (p99 65 ms) | — | — |
| MySQL một kho / 1 client | 381 / 185 | — / 190 | — / 96 |
| `payment-ytd` | 251 | 410 | 417 |
| `correctness` (tồn 1.000, hết hàng thực) | 399 | 439 | 316 |

Số client (θ=0, uniform), TPS và p99:

| Client | MySQL | MongoDB (64–256 client: máy tải 16 vCPU) | TiDB |
| --- | --- | --- | --- |
| 8 | 257 (149 ms) | 458 (51 ms) | 400 (49 ms) |
| 32 | 412 (254 ms) | 1.186 (121 ms) | 911 (106 ms) |
| 64 | 496 (404 ms) | 2.119 (158 ms) | 946 (230 ms) |
| 128 | 552 (781 ms) | 3.053 (245 ms) | 930 (586 ms) |
| 256 | 506 (2.172 ms) | 2.968 (218 ms) | 948 (1.439 ms) |

Các mức θ ở 8 client (kho uniform) gần như không đổi TPS ở cả ba hệ (MySQL 255–271, MongoDB 452–458, TiDB 399–469 TPS); mức "mọi người mua một món" tăng TPS (MySQL 498, MongoDB 595, TiDB 544) vì dồn vào ít dữ liệu nóng hơn. Ảnh hưởng của θ được phân tích ở mục 2.2. Chi tiết từng nhóm: `results/official/2.1-aws/SUMMARY.md`.

### Lưu ý khi đọc số liệu (xem thêm [assumptions.md](assumptions.md))
- **TiDB bị nghẽn ở tầng SQL từ 32 client:** TiDB server (4 vCPU) đạt ~96–100% CPU nên TPS đứng quanh 910–950. Quyết định: giữ ngân sách 12 vCPU bằng nhau cho ba hệ và coi đây là kết quả ở ngân sách bằng nhau; **không dùng các điểm TiDB ≥32 client để kết luận khả năng mở rộng của TiKV** (làm rõ ở 2.3 với TiDB server cỡ đủ lớn).
- **RAM không bằng nhau:** cụm TiDB 36 GiB so với 24 GiB của MySQL/MongoDB, vì TiKV bị OOM-kill trên `c6i.large` (4 GiB, anon-rss 3,5 GB) nên dùng `m6i.large` (8 GiB). Bộ nhớ của MySQL (buffer pool) và MongoDB (cache) đặt tường minh nên không phụ thuộc giới hạn container, nhưng điều kiện "cùng tổng RAM" không được đáp ứng.
- **Máy tải:** MongoDB ở 64/128/256 client lần đầu chạy với máy tải 8 vCPU bị bão hòa (CPU 81–94%, TPS 2.150–2.500); đã chạy lại với 16 vCPU (TPS 2.100–3.050, không còn cảnh báo). Cả hai bộ đều ở `INDEX.csv`; bộ lần đầu có cảnh báo `loadgen_cpu_*` nên **bị thay thế**, nhóm bằng `run_note=loadgen_c6i.4xlarge`.
- **Lượt hỏng do lỗi công cụ, giữ lại để minh bạch:** 1 lượt MongoDB 64 client (`98b015c5…`) INVALID vì timeout 15 giây khi đối soát sau lượt 2.000 TPS; đã sửa (timeout 900 giây cho đối soát, nạp và reset) và chạy lại. Lần dựng TiDB đầu tiên (TiKV `c6i.large`) bị OOM giữa chừng; toàn bộ kết quả TiDB trong thư mục lấy từ lần dựng lại.
- `max_connections=400` cho MySQL ở toàn bộ lượt AWS (để 256 client kết nối được), thay vì 151 mặc định; buffer pool và các tham số khác của MySQL-mặc-định giữ nguyên.
- **Warmup:** 35/152 lượt bị đánh dấu `WARMUP_MAY_BE_SHORT` (chủ yếu MongoDB ở 64–256 client). Chuỗi theo giây cho thấy TPS đạt trạng thái ổn định trong vài giây đầu; độ lệch do **WiredTiger checkpoint định kỳ (~60 giây)** làm TPS tụt vài giây rơi vào cuối warmup hoặc đầu đo, không phải do chưa ổn định. 30 giây warmup được coi là đủ; số đo vẫn gồm các lần tụt này. Hình TPS theo giây cho thấy MySQL ổn định sau ~3 giây, MongoDB có các lần tụt định kỳ (ở 256 client kéo dài cỡ 10 giây và xuống dưới nửa mức bình thường), TiDB nhiễu hơn nhưng không có xu hướng tăng hay giảm.
- **`idempotency-off` trên TiDB:** lần chạy đầu (1 lần lặp) VALID, tức không có đơn trùng ngẫu nhiên; lần chạy lại (`run_note=idem_off_rerun`) INVALID luật 3 với 3 đơn trùng. Một điểm một lần lặp, không đủ để kết luận tần suất.
- **Dao động của TiDB ở 8 client lớn hơn:** cùng cấu hình (8 client, θ=0, uniform) cho 447 TPS ở profile `baseline-cross` và 400 TPS ở `performance` (khoảng min–max 341–471 giữa các lần lặp); chênh dưới ~15% ở 8 client nằm trong nhiễu.
- **Máy tải không có `.git`** nên manifest không ghi `git_commit` (có `source_sha256`).
- `iostat` ghi liên tục cả ma trận (gồm reset và đối soát), chỉ dùng để thấy xu hướng.

### Giới hạn

Các nội dung sau không nằm trong đợt đo này:

- Lưới θ × số client (8–256) trên cả ba hệ (đo ở mục 2.2).
- Thời gian chờ khóa và số deadlock của MongoDB và TiDB (chỉ MySQL có; hai hệ kia lưu `null`).
- Grafana của cụm TiDB đã được dựng nhưng chưa dùng làm bằng chứng; tham số `raftstore.sync-log` không còn ở TiDB v8.5.7.
- Khôi phục dữ liệu bằng EBS snapshot (dùng `flashsale reset` thay thế).
- Bộ TPC-C chuẩn go-tpc để nạp dữ liệu và đo mốc (dùng loader Python thay thế).
- MySQL-chỉnh chỉ chạy trên MySQL; chưa có "MongoDB-chỉnh" hay TiDB-chỉnh.
- Lặp lại giữa các lần dựng VM (mọi lượt AWS cùng một lần dựng cho mỗi hệ, trừ MongoDB 64–256 client).
- Replica 3 của TiDB, pin leader/Region, `SPLIT TABLE` (thuộc 2.3).

## Đo thử trên Docker, báo cáo không dùng

Trước khi đo trên AWS, nhóm chạy thử 51 lượt bằng Docker trên một máy `c6i.4xlarge` (19 và 20/11/2026) để kiểm tra bộ nạp dữ liệu, bộ đối soát và chương trình tạo tải. Trong đó 48 lượt VALID; 3 lượt INVALID là các lượt chủ động tắt mã chống trùng, vi phạm luật 3 như dự kiến. Dữ liệu gốc và danh mục từng lượt: [results/official/2.1](../results/official/2.1/README.md).

## Tái hiện
Xem [README](../README.md). Ví dụ baseline MySQL:

```bash
flashsale start mysql
DATASET=$(flashsale load mysql --config configs/baseline.toml | python -c 'import json,sys; print(json.load(sys.stdin)["database"])')
flashsale run mysql --config configs/baseline.toml --dataset "$DATASET" --reset-between
```

Lưới số client: thêm `--concurrency N` và đặt `FLASHSALE_MYSQL_MAX_CONNECTIONS=400` trước `flashsale start mysql`.
