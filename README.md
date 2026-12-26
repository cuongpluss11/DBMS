# Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB

![MySQL InnoDB](https://img.shields.io/badge/MySQL_InnoDB-8.4.8_LTS-4479A1?style=flat&logo=mysql&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-8.0.20-47A248?style=flat&logo=mongodb&logoColor=white)
![TiDB](https://img.shields.io/badge/TiDB_/_TiKV_/_PD-v8.5.7_LTS-E30C34?style=flat&logo=tidb&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat&logo=python&logoColor=white)
![PyMySQL](https://img.shields.io/badge/PyMySQL-1.1.2-00758F?style=flat&logo=python&logoColor=white)
![PyMongo](https://img.shields.io/badge/PyMongo-4.15.5-00ED64?style=flat&logo=mongodb&logoColor=black)
<br/>
![AWS EC2](https://img.shields.io/badge/AWS-EC2_%26_EBS_gp3-FF9900?style=flat&logo=amazonwebservices&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-IaC-844FBA?style=flat&logo=terraform&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker-Ready-2496ED?style=flat&logo=docker&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04_LTS-E95420?style=flat&logo=ubuntu&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-Metrics-E6522C?style=flat&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-Dashboards-F46800?style=flat&logo=grafana&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Verified-0A9EDC?style=flat&logo=pytest&logoColor=white)

> **BÁO CÁO BÀI TẬP LỚN — HỆ QUẢN TRỊ CƠ SỞ DỮ LIỆU**
> **Trường Đại học Công nghệ – Đại học Quốc gia Hà Nội (UET – VNU) · Khoa Công nghệ thông tin**
> - **Giảng viên hướng dẫn:** TS. Nguyễn Thị Cẩm Vân
> - **Thực hiện — Nhóm 16:**
>   1. **Nguyễn Mạnh Cường** — `24020052`
>   2. **Hoàng Xuân Lực** — `24020214`
>   3. **Tạ Duy Anh** — `24020025`

---

## 1. Tổng quan

Kho mã này chứa bộ khung đo, kịch bản demo và toàn bộ số liệu gốc của báo cáo **Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB**. Tải Flash-sale được tùy biến từ TPC-C (9 bảng/collection, giao dịch `New-Order` và `Payment`), không phải phép đo TPC-C chính thức. Ba hệ được đo với cùng ngân sách phần cứng, cùng bộ đệm 3 GiB và cùng mức bền dữ liệu:

- **MySQL 8.4.8 (InnoDB)**: hệ quan hệ, dùng làm đối chứng.
- **MongoDB 8.0.20**: hệ tài liệu, gồm hai cách làm là giao dịch nhiều tài liệu và đơn hàng nhúng.
- **TiDB v8.5.7**: hệ NewSQL phân tán (TiDB Server, PD, TiKV).

Mỗi lượt đo được kiểm ba luật: **không âm kho, khớp sổ tồn kho, không trùng đơn**. Lượt giữ đủ ba luật ghi `VALID`, ngược lại ghi `INVALID`.

| Đợt đo | Số lượt | Dùng ở | Dữ liệu |
| :--- | ---: | :--- | :--- |
| Đợt chính trên AWS (24 vCPU / 60 GiB mỗi hệ) | 839 | Mục 2.2–2.5 | [`2.2-aws`](results/official/2.2-aws/), [`2.3-aws`](results/official/2.3-aws/) |
| Đợt bổ sung 12/2026 trên AWS | 668 | Mục 2.4.5–2.4.6 | [`improve-2026-12`](results/official/improve-2026-12/README.md) |
| Đo kiểm chứng cơ chế 23–24/12/2026 trên AWS | 84 | Phụ lục C.3.4, C.3.5, C.4, D.2 | [`verify-2026-12`](results/official/verify-2026-12/README.md) |
| Đổi lược đồ (Docker trên một máy AWS, sơ bộ) | 159 | Mục 2.6, Phụ lục D | [`2.4-*`](results/official/README.md) |
| Mốc nền (12 vCPU mỗi hệ) | 152 | Phụ lục C.1.1 | [`2.1-aws`](results/official/2.1-aws/) |

### Báo cáo và phụ lục

| Tài liệu | Nội dung |
| :--- | :--- |
| [Báo cáo chính (PDF)](docs/BaoCao_Nhom16.pdf) | Toàn văn báo cáo |
| [Phụ lục A](https://docs.google.com/document/d/1tuwSdhGOqczBC76sgue1jkqTp92-qOtrCqPhb3AZhwI/edit?usp=sharing) | Kiến trúc, cơ chế hoạt động và triển khai MongoDB |
| [Phụ lục B](https://docs.google.com/document/d/1ZjtvQ5f5nf7lIuxGuguv4_Z4PTLBw9P8cZZs6BXABeg/edit?usp=sharing) | Kiến trúc, cơ chế hoạt động và triển khai TiDB |
| [Phụ lục C](https://docs.google.com/document/d/1GNyBCmPJHCge0VktsT61yvvi6fh3VLqrVwM3MWJOCNc/edit?usp=sharing) | Số liệu và bằng chứng bổ trợ cho Phần 2 |
| [Phụ lục D](https://docs.google.com/document/d/1N58HDlE21rFKYCDXu71_wI41QkIqE_iqSgJykdiZWuk/edit?usp=sharing) | Đổi lược đồ trực tuyến trên MySQL, MongoDB và TiDB |
| [Phụ lục E](https://docs.google.com/document/d/1Unsbh9ZOvYLZDy_O3vBjQzSFkqHh0wqIwg2YuUe1pUk/edit?usp=sharing) | Đối chiếu với kiến trúc Flash-sale thực tế và khả năng ứng dụng |

### Tra một con số trong báo cáo

Trang [`docs/doi-chieu`](docs/doi-chieu/README.md) liệt kê từng con số trong các bảng chính của báo cáo, số tính lại từ dữ liệu gốc và link tới đúng các lượt đo. Bản dạng CSV: [`doi-chieu.csv`](results/official/doi-chieu.csv).

Ví dụ: Bảng 2.4.1 ghi MySQL đạt 2.741 TPS với 27 slot. Mở [Bảng 2.4.1](docs/doi-chieu/muc-2.4.md), dòng "MySQL, 27 slot, lô 50" có link tới ba lượt đo; trung vị trường `measurement.tps` của ba file là 2.741. Nhật ký lúc chạy (thời điểm từng lượt, iostat) nằm trong thư mục `logs/` của cùng đợt đo.

Tính lại toàn bộ, không cần cài DBMS: `python scripts/doi_chieu_bao_cao.py`.

Ngoài ra, 285 con số trong tài liệu thực nghiệm được đối chiếu tự động với CSV/JSON gốc bằng [`scripts/verify_doc_numbers.py`](scripts/verify_doc_numbers.py), kết quả ở [`VERIFY.md`](results/official/VERIFY.md).

---

## 2. Kết quả chính

| Câu hỏi | Kết quả |
| :--- | :--- |
| **Nghẽn do đâu?** (2.2) | Khi mọi khách mua một món, TPS ở 64 client giảm 2,8–3,7 lần. MySQL chờ khóa dòng 97% thời gian client; MongoDB hủy rồi thử lại 40,4%. |
| **Có bán vượt tồn kho không?** (2.3) | Các cách có bảo vệ đều giữ ba luật trong mọi lượt đo trên AWS. Đọc rồi ghi đè làm mất cập nhật trên MySQL và TiDB (14 lượt `INVALID`). Giết tiến trình ứng dụng trúng cửa sổ commit (TiDB 76 và 95 lần, MySQL 62, MongoDB 60) không gây vi phạm. |
| **Giảm nghẽn mà vẫn đúng?** (2.4) | Chia tồn kho thành 27 slot kèm cấp mã đơn theo lô tăng TPS 5,9–8,5 lần, số đơn thành công 6,4–8,5 lần. |
| **Thêm máy có đủ không?** (2.5) | 1 → 3 TiKV chỉ tăng 1,22–1,29 lần với mặt hàng nóng; kèm chia slot đạt 3,44–3,80 lần. Tăng bản sao từ 1 lên 3 làm giảm 25–47% TPS ở tải ghi lan rộng. |
| **Đổi lược đồ khi đang bán?** (2.6, sơ bộ) | Một phiên đọc mở 60 giây làm `ADD COLUMN INSTANT` trên MySQL treo 57 giây; `lock_wait_timeout = 3` rút còn 2 giây. Chuyển dữ liệu theo lô 1.000 dòng giữ TPS cao nhất khi 25% giao dịch đọc đơn cũ. |

### Phần cải tiến bổ sung (12/2026)

| Cải tiến | Kết quả |
| :--- | :--- |
| **Tăng client đến 2.048** (2.4.6) | Ở chế độ một món, 9 slot vẫn cho số đơn gấp 4,3–6,0 lần trừ có điều kiện trên MySQL và TiDB. |
| **Xử lý pha hết hàng** (2.4.5, 2.4.6) | Chia 9 slot chỉ còn 12–57% TPS của trừ có điều kiện khi hết hàng. Dò slot không khóa loại bỏ deadlock trên MySQL và TiDB, ở 512 client nhanh gấp 1,8–6,0 lần trừ có điều kiện, nhưng kém 20% trên MySQL ở 8 client. |
| **Sập máy chủ cơ sở dữ liệu khi đang bán** (2.3.2, 2.5.3) | 107 lần sập ở cấu hình ghi bền: không mất đơn đã xác nhận, không trùng đơn. Đối chứng MySQL nới lỏng ghi đĩa mất đơn ở cả 10 lần. TiDB ba bản sao bán lại sau 10–19 giây khi mất một TiKV. Số liệu: [`db-crash`](results/official/db-crash/README.md). |
| **Giết tiến trình ứng dụng trên MySQL và MongoDB** (2.3.2) | Đo thêm trên AWS, trúng cửa sổ commit 62 và 60 lần, không vi phạm ba luật. |
| **Điều tiết thích ứng** (2.4.3, 2.4.6) | Chưa có lợi ích chung cho cả ba hệ. Trên TiDB ở 1.024 client, TPS gấp khoảng 3,9 lần chia slot đơn thuần khi `θ = 0,9` nhưng chỉ hơn khoảng 12% ở chế độ một món. |
| **Kiểm chứng cơ chế** (Phụ lục C.3.4, C.3.5, C.4, D.2) | Nhật ký deadlock của InnoDB, khóa của `createIndex`, chia lại vCPU giữa TiDB Server và TiKV, ổ đĩa 3.000 so với 10.000 IOPS. |

TPS gồm cả `Payment`, nên khi có nhiều đơn bị hủy cần so bằng số đơn thành công. Giới hạn của phép đo nằm ở Mục 2.7.3 của báo cáo.

---

## 3. Từ báo cáo đến mã nguồn và số liệu

Tên thư mục và tài liệu trong repo dùng số của đề cương ban đầu, khác số mục báo cáo: `2.2` trong repo ứng với Mục 2.2–2.4, `2.3` ứng với Mục 2.5, `2.4` ứng với Mục 2.6.

| Mục báo cáo | Tài liệu | Mã nguồn và script | Số liệu và hình |
| :--- | :--- | :--- | :--- |
| 1.4, Phụ lục A, B: cài đặt và minh họa | [`demo.md`](docs/demo.md) | [`scripts/demo/`](scripts/demo/), [`docker/`](docker/) | Ảnh chụp trong phụ lục |
| 2.1, Phụ lục C.1.1: tải, hạ tầng, cách đo | [`experiment-2.1.md`](docs/experiment-2.1.md), [`acceptance-2.1.md`](docs/acceptance-2.1.md) | [`workload/`](src/flashsale/workload/), [`validation/`](src/flashsale/validation/), [`infra/aws/`](infra/aws/), [`run-matrix-2.1.sh`](scripts/run-matrix-2.1.sh) | [`2.1-aws`](results/official/2.1-aws/SUMMARY.md), [`explain-tidb.json`](results/official/explain-tidb.json) |
| 2.2, Phụ lục C.1: chẩn đoán nghẽn | [`experiment-2.2.md`](docs/experiment-2.2.md) | [`transactions/`](src/flashsale/transactions/), [`run-matrix-2.2.sh`](scripts/run-matrix-2.2.sh) | [`2.2-aws`](results/official/2.2-aws/), [`CONTENTION.md`](results/official/2.2-aws/CONTENTION.md) |
| 2.3, Phụ lục C.2: không bán vượt, tiêm lỗi | [`fault-injection.md`](docs/fault-injection.md) | [`faults.py`](src/flashsale/faults.py), [`fault_kill_cycles.py`](scripts/fault_kill_cycles.py) | [`fault-injection`](results/official/fault-injection/) (TiDB), [`improve-2026-12/fault-injection`](results/official/improve-2026-12/fault-injection/) (MySQL, MongoDB) |
| 2.4.1–2.4.4, Phụ lục C.3: chia slot, lô mã, điều tiết | [`experiment-2.2.md`](docs/experiment-2.2.md) | [`transactions/`](src/flashsale/transactions/), [`make_figures.py`](scripts/make_figures.py) | [`2.2-aws`](results/official/2.2-aws/), [`figures`](results/official/figures/) |
| 2.4.5–2.4.6: hết hàng, tăng client | [`assumptions.md`](docs/assumptions.md) | [`run-matrix-improve.sh`](scripts/run-matrix-improve.sh), [`collect-improve.py`](scripts/collect-improve.py), [`plot-client-scaling.py`](scripts/plot-client-scaling.py) | [`improve-2026-12`](results/official/improve-2026-12/README.md), [`docs/figures/scale`](docs/figures/scale/) |
| 2.5, Phụ lục C.4: thêm TiKV, sao chép | [`experiment-2.3.md`](docs/experiment-2.3.md) | [`placement.py`](src/flashsale/data/placement.py), [`run-matrix-2.3.sh`](scripts/run-matrix-2.3.sh) | [`2.3-aws`](results/official/2.3-aws/SUMMARY-speedup.md), [`PLACEMENT-2x2.md`](results/official/2.3-aws/PLACEMENT-2x2.md) |
| 2.6, Phụ lục D: đổi lược đồ | [`experiment-2.4.md`](docs/experiment-2.4.md) | [`e1_ddl.py`](src/flashsale/e1_ddl.py), [`migration.py`](src/flashsale/migration.py), [`plot-2.4.py`](scripts/plot-2.4.py) | [`2.4-*`](results/official/README.md), [`docs/figures/2.4`](docs/figures/2.4/) |
| 2.7.3, Phụ lục C.5: kiểm soát chất lượng đo | [`assumptions.md`](docs/assumptions.md) | [`verify_doc_numbers.py`](scripts/verify_doc_numbers.py), [`verify_results.py`](scripts/verify_results.py) | [`VERIFY.md`](results/official/VERIFY.md), [`mysql-ctl`](results/official/2.3-aws/mysql-ctl/) |
| Phụ lục C.3.4, C.3.5, C.4, D.2: kiểm chứng cơ chế | [`verify-2026-12`](results/official/verify-2026-12/README.md) | `scripts/run-verify-*.sh`, [`summarize-verify.py`](scripts/summarize-verify.py) | [`verify-2026-12`](results/official/verify-2026-12/README.md) |
| 2.3.2, 2.5.3: sập máy chủ cơ sở dữ liệu | [`fault-injection.md`](docs/fault-injection.md) | [`fault_db_crash.py`](scripts/fault_db_crash.py), [`summarize-crash.py`](scripts/summarize-crash.py) | [`db-crash`](results/official/db-crash/README.md) |
| Phụ lục C.6: kịch bản trực quan | [`demo.md`](docs/demo.md) | [`scripts/demo/`](scripts/demo/) | Ảnh chụp trong phụ lục |

---

## 4. Kiến trúc hệ thống & Thiết lập công bằng

### 4.1. Cấu trúc package `src/flashsale/`
- `adapters/`: Giao diện kết nối, quản lý giao dịch và truy vấn đồng nhất cho MySQL, MongoDB và TiDB (bảo toàn đúng ngữ nghĩa riêng của từng hệ).
- `workload/`: Bộ sinh tải Flash-sale theo phân phối xếp hạng Zipf (`θ ∈ {0; 0,3; 0,5; 0,7; 0,9}` và chế độ *"một món"* qua hoán vị cố định theo `seed`), định tuyến kho (`uniform`, `single-warehouse`, đơn nhiều kho `1–4` kho), backoff lũy thừa khởi điểm `10 ms` (tối đa `5` lần thử lại).
- `transactions/`: Nghiệp vụ `New-Order` (`1–5` mặt hàng với bốn phương pháp: *đọc rồi ghi đè* `p0`, *trừ có điều kiện* `p1`, *chia slot* `p2`, *chia slot kèm điều tiết* `p3`, tách riêng biến *cấp mã đơn theo lô*) và `Payment` tách biệt khỏi cơ chế kết nối.
- `e1_ddl.py` & `migration.py`: Mô-đun phát lệnh DDL gốc dưới tải, lấy mẫu `performance_schema.metadata_locks`, chạy chuyển đổi dữ liệu lịch sử theo ba chiến lược (`eager`, `batch`, `lazy`) kết hợp giao dịch đọc `"Xem đơn cũ"` và kiểm định 6 điều kiện chuyển đổi.
- `benchmark/`: Tiến trình sinh tải đa worker (vòng đóng & vòng mở), tách riêng `30 s` khởi động (*warmup*) và `60 s` đo chính thức, xuất `tps_per_second.csv`, độ trễ `p50/p95/p99` và chỉ số tài nguyên.
- `validation/`: Kiểm chứng độc lập **ba luật tồn kho** (*không âm kho*, *đối soát khớp sổ sách* từ `order_line`, *không trùng đơn* theo `request_id`) bằng cả validator Python lẫn truy vấn/aggregation kiểm chéo trên DBMS (`doc_reconciliation`).
- `data/`: Khởi tạo lược đồ 9 bảng/collection TPC-C, nạp dữ liệu (`W = 10` ở Mục 2.2–2.4 & 2.6; `W = 12` ở Mục 2.5; `100.000` mặt hàng/kho), đặt chủ động Region/Leader trên TiDB (`placement.py`), lưu snapshot và khôi phục sạch trước mỗi lần chạy.

### 4.2. Hạ tầng và độ bền dữ liệu ngang nhau (Bảng 2.1.3)

| Hệ quản trị / Máy tải | Hạ tầng AWS chính thức (Mục 2.2–2.5) | Docker Compose (Mục 1.4 & sơ bộ Mục 2.6) | Cấu hình bộ nhớ đệm & Độ bền giao dịch |
| :--- | :--- | :--- | :--- |
| **MySQL 8.4.8 (InnoDB)** | `m6i.8xlarge`, giới hạn `24 vCPU / 60 GiB` | `8 vCPU / 16 GiB` (`:13306`) | Buffer pool `3 GiB`, `innodb_flush_log_at_trx_commit = 1`, `sync_binlog = 1` (đẩy nhật ký xuống đĩa mỗi lần chốt đơn). |
| **MongoDB 8.0.20** | `m6i.8xlarge`, giới hạn `24 vCPU / 60 GiB` | `8 vCPU / 16 GiB` (`:27018`) | Replica Set 1 nút `flashsale`, WiredTiger cache `3 GiB`, `readConcern: "snapshot"`, `{w: "majority", j: true}`, `nofile = 64000`. |
| **TiDB v8.5.7** | TiDB `c6i.4xlarge` (`16 vCPU/32 GiB`) + PD `c6i.large` + `3 ×` TiKV `m6i.large` (`2 vCPU/8 GiB`) = `24 vCPU / 60 GiB` | `1 PD + 1 TiDB + 3 TiKV` (tổng `8 vCPU / 16 GiB`, SQL `:14000`, PD `:12379`) | Block cache `1 GiB × 3 TiKV = 3 GiB`, đồng bộ nhật ký Raft mặc định, giao dịch `pessimistic`, lượt chính `rf = 1` (đo `rf = 3` ở Mục 2.5.3). |
| **Máy tải** | `c6i.4xlarge` (`16 vCPU`), EBS `gp3` | Chạy trên `c6i.4xlarge` (Docker) | Script Python 3.12 đa tiến trình; CPU tối đa thực đo: `27%` (MySQL), `67%` (MongoDB giao dịch), `78%` (MongoDB nhúng), `16%` (TiDB). |

---

## 5. Hướng dẫn Cài đặt, Chạy Demo & Vận hành Benchmark

### 5.1. Thiết lập môi trường (Ubuntu 24.04 LTS / WSL2)

Yêu cầu máy ảo `x86_64` có Python 3.12, `venv`, Docker Engine và Docker Compose V2 (khuyến nghị `≥ 12 vCPU, 20 GiB RAM` khi nạp dataset đầy đủ `W = 10`):

```bash
sudo apt-get update
sudo apt-get install -y python3.12 python3.12-venv git

# Nếu máy ảo chưa cài Docker Engine & Compose V2 (tách riêng bước cần quyền quản trị):
sudo bash scripts/bootstrap-docker.sh --install
sudo usermod -aG docker "$USER"   # đăng nhập lại sau lệnh này
```

Khởi tạo môi trường ảo Python, chạy unit test và kiểm tra trạng thái Docker:

```bash
bash scripts/setup.sh
source .venv/bin/activate
flashsale doctor
```

### 5.2. Thực thi các kịch bản Demo trực quan (Mục 1.4, 2.5 & 2.6)

Thực hiện trên máy cá nhân có Docker Desktop (chỉ bật **1 hệ quản trị tại một thời điểm**):

```bash
# 1. Demo Mục 1.4 / Phụ lục A.8 trên MongoDB 8.0.20 (Compass: mongodb://127.0.0.1:27018/?directConnection=true)
docker compose -f docker/compose.mongo.yml up -d
docker exec -i flashsale-mongo-mongo-1 mongosh --quiet < scripts/demo/demo_mongo_1.4.js
docker compose -f docker/compose.mongo.yml stop

# 2. Demo Mục 1.4 / Phụ lục B.8 & Mục 2.5 (tách Region 3 TiKV) trên TiDB v8.5.7
#    Workbench: 127.0.0.1:14000 | TiDB Dashboard: http://127.0.0.1:12379/dashboard
docker compose -f docker/compose.tidb.yml up -d
# -> Mở scripts/demo/demo_tidb_1.4.sql hoặc xem docs/demo.md (mục 2.5 và 2.6)
docker compose -f docker/compose.tidb.yml stop
```

### 5.3. Kiểm tra nhanh một hệ DBMS (Integration Test & Smoke Benchmark)

Thay `mysql` bằng `mongo` hoặc `tidb` tùy hệ cần kiểm tra:

```bash
flashsale start mysql
flashsale status mysql
FLASHSALE_TEST_ENGINE=mysql python -m pytest -m integration -q
flashsale smoke mysql
flashsale stop mysql
```

*(Có thể chạy `bash scripts/setup.sh --smoke-all` để tải các image đã pin SHA256 và chạy smoke tuần tự cả ba hệ).*

### 5.4. Quy trình nạp dữ liệu, chạy Benchmark `W = 10` & Đối soát 3 luật

```bash
# 1. Khởi động MySQL (mặc định 128 MiB cho mốc baseline; đặt 3 GiB cho baseline-tuned)
FLASHSALE_MYSQL_BUFFER_POOL_BYTES=3221225472 flashsale start mysql
flashsale status mysql

# 2. Nạp dataset W=10 (9 bảng TPC-C) và lưu tên database
DATASET=$(flashsale load mysql --config configs/baseline-tuned.toml |
    python -c 'import json,sys; print(json.load(sys.stdin)["database"])')

# 3. Chạy 3 lần lặp độc lập (30s warmup + 60s đo), tự động khôi phục dataset giữa các lần
flashsale run mysql --config configs/baseline-tuned.toml --dataset "$DATASET" --reset-between

# 4. Đối soát độc lập lại 3 luật tồn kho (thay RUN_UUID_HEX bằng run_id thực tế) và dừng hệ
flashsale validate mysql --run-id RUN_UUID_HEX
flashsale stop mysql
```

Mỗi lần chạy sinh `run_id` riêng và lưu đầy đủ `manifest.json`, `result.json`, `result.csv` cùng `tps_per_second.csv` vào `results/<run_id>/`.

### 5.5. Bảng tra cứu lệnh CLI `flashsale`

| Lệnh CLI | Chức năng |
| :--- | :--- |
| `flashsale doctor` · `flashsale status ENGINE` | Kiểm tra môi trường chung và readiness thực tế của từng DBMS (`mysql`, `mongo`, `tidb`). |
| `flashsale start ENGINE` · `flashsale stop ENGINE` | Bật hoặc dừng container của hệ tương ứng (bảo toàn volume dữ liệu). |
| `flashsale smoke ENGINE [--variant p2 --slots 9]` | Nạp dataset thu gọn, kiểm thử tình huống hết hàng, đối soát 3 luật rồi tự dọn sạch. |
| `flashsale load ENGINE --config PROFILE` | Khởi tạo lược đồ, nạp dữ liệu TPC-C và xuất fingerprint dataset. |
| `flashsale reset ENGINE --config PROFILE --dataset NAME --confirm NAME` | Khôi phục tồn kho và bảng đơn hàng về trạng thái ban đầu trước lượt đo mới. |
| `flashsale run ENGINE --config PROFILE --dataset NAME --reset-between` | Thực thi điểm đo nhiều lần lặp, thu thập độ trễ, xung đột và tự động kiểm 3 luật. |
| `flashsale validate ENGINE --run-id ID` | Chạy kiểm tra độc lập 3 luật tồn kho + câu truy vấn đối soát chéo trên DB. |
| `flashsale report --results-dir DIR --out OUT` | Tổng hợp `INDEX.csv`, `SUMMARY.md` và phân tích độ ổn định warmup. |
| `flashsale drop ENGINE --dataset NAME --confirm NAME` | Xóa tường minh dataset đã đăng ký (yêu cầu tên xác nhận khớp tuyệt đối). |

### 5.6. Tái lập các ma trận thực nghiệm & Kiểm chứng số liệu báo cáo

```bash
# Chạy lưới thực nghiệm chính (thêm --dry-run để xem trước danh sách cấu hình):
bash scripts/run-matrix-2.1.sh mysql --dry-run
bash scripts/run-matrix-2.2.sh mysql --dry-run
bash scripts/run-matrix-2.3.sh --dry-run

# Chạy các kịch bản Đổi lược đồ trực tuyến (Mục 2.6 & Phụ lục D) và sinh biểu đồ:
bash scripts/run-2.4-e1.sh mysql
bash scripts/run-2.4-eager.sh mysql
bash scripts/run-2.4-batch.sh mysql
Q_LIST="5 25 50" bash scripts/run-2.4-lazy.sh mysql
python scripts/plot-2.4.py

# Vẽ biểu đồ Phần 2 và đối chiếu tự động 285 con số trong tài liệu thực nghiệm với CSV gốc:
python scripts/make_figures.py
python scripts/verify_doc_numbers.py
```

---

## 6. Tài liệu trong repo

- [`docs/doi-chieu`](docs/doi-chieu/README.md): tra từng con số trong báo cáo về lượt đo gốc.
- [`docs/README.md`](docs/README.md): danh mục tài liệu, gồm slide thuyết trình.
- [`results/official/README.md`](results/official/README.md): danh mục số liệu gốc và cách đọc.
- [`infra/aws/README.md`](infra/aws/README.md): dựng và hủy hạ tầng AWS bằng Terraform.
