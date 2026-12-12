# TÀI LIỆU KỸ THUẬT CHUYÊN SÂU & CẨM NANG CHUẨN BỊ BẢO VỆ BÀI TẬP LỚN

> **Đề tài:** Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB  
> **Học phần:** Hệ quản trị cơ sở dữ liệu — Khoa CNTT, Trường Đại học Công nghệ – ĐHQGHN (UET–VNU)  
> **Giảng viên hướng dẫn:** TS. Nguyễn Thị Cẩm Vân  
> **Thực hiện — Nhóm 16:** Nguyễn Mạnh Cường (`24020052`), Hoàng Xuân Lực (`24020214`), Tạ Duy Anh (`24020025`)  
> **Kho mã nguồn & bằng chứng thực nghiệm:** `https://github.com/cuongpluss11/DBMS`  

---

## MỤC LỤC NHANH

1. [Tổng quan đề tài, 6 câu hỏi nghiên cứu & Quy mô bằng chứng](#1-tổng-quan-đề-tài-6-câu-hỏi-nghiên-cứu--quy-mô-bằng-chứng)
2. [Phần I — Cơ sở lý thuyết chuyên sâu về 3 kiến trúc DBMS](#2-phần-i--cơ-sở-lý-thuyết-chuyên-sâu-về-3-kiến-trúc-dbms)
   - [2.1. Lý thuyết giao dịch ACID, MVCC, mức cô lập & bất thường Lost Update](#21-lý-thuyết-giao-dịch-acid-mvcc-mức-cô-lập--bất-thường-lost-update)
   - [2.2. MySQL 8.4.8 (InnoDB): 2PL, Record Lock, Redo/Binlog & Bẫy Metadata Lock](#22-mysql-848-innodb-2pl-record-lock-redobinlog--bẫy-metadata-lock)
   - [2.3. MongoDB 8.0.20 (WiredTiger): Document Model, MVCC WriteConflict & Snapshot Pinning](#23-mongodb-8020-wiredtiger-document-model-mvcc-writeconflict--snapshot-pinning)
   - [2.4. TiDB v8.5.7 (NewSQL / HTAP): Region, Multi-Raft, Percolator 2PC & Online DDL](#24-tidb-v857-newsql--htap-region-multi-raft-percolator-2pc--online-ddl)
   - [2.5. Bảng tổng hợp cơ chế phản ứng của 3 hệ khi xảy ra Flash-sale](#25-bảng-tổng-hợp-cơ-chế-phản-ứng-của-3-hệ-khi-xảy-ra-flash-sale)
3. [Phần II — Phương pháp luận đo đạc, Lý do thiết kế & Kiểm soát chất lượng (Mục 2.1)](#3-phần-ii--phương-pháp-luận-đo-đạc-lý-do-thiết-kế--kiểm-soát-chất-lượng-mục-21)
   - [3.1. Tại sao tùy biến TPC-C? 5 điều chỉnh có chủ đích](#31-tại-sao-tùy-biến-tpc-c-5-điều-chỉnh-có-chủ-đích)
   - [3.2. Thiết kế hạ tầng công bằng, độ bền ngang nhau & bài học từ Pilot](#32-thiết-kế-hạ-tầng-công-bằng-độ-bền-ngang-nhau--bài-học-từ-pilot)
   - [3.3. Ba luật bất biến tồn kho, chính sách Retry & Xử lý Commit mơ hồ](#33-ba-luật-bất-biến-tồn-kho-chính-sách-retry--xử-lý-commit-mơ-hồ)
   - [3.4. Quy trình đo đạc chuẩn hóa & 4 lớp kiểm soát chất lượng (QC)](#34-quy-trình-đo-đạc-chuẩn-hóa--4-lớp-kiểm-soát-chất-lượng-qc)
4. [Phần III — Báo cáo kỹ thuật từng thực nghiệm: Lý do → Thiết kế → Kết quả → Cơ chế → Đánh đổi](#4-phần-iii--báo-cáo-kỹ-thuật-từng-thực-nghiệm-lý-do--thiết-kế--kết-quả--cơ-chế--đánh-đổi)
   - [4.1. Thực nghiệm 1 (Mục 2.2) — Chẩn đoán điểm nghẽn Hot SKU](#41-thực-nghiệm-1-mục-22--chẩn-đoán-điểm-nghẽn-hot-sku)
   - [4.2. Thực nghiệm 2 (Mục 2.3) — Kiểm chứng không Oversell & Chịu lỗi (Fault Injection)](#42-thực-nghiệm-2-mục-23--kiểm-chứng-không-oversell--chịu-lỗi-fault-injection)
   - [4.3. Thực nghiệm 3 (Mục 2.4) — Giảm nghẽn giao dịch mà vẫn bảo toàn tính đúng đắn](#43-thực-nghiệm-3-mục-24--giảm-nghẽn-giao-dịch-mà-vẫn-bảo-toàn-tính-đúng-đắn)
   - [4.4. Thực nghiệm 4 (Mục 2.5) — Mở rộng ngang TiDB, Đơn nhiều kho & Chi phí Replication](#44-thực-nghiệm-4-mục-25--mở-rộng-ngang-tidb-đơn-nhiều-kho--chi-phí-replication)
   - [4.5. Thực nghiệm 5 (Mục 2.6 & Phụ lục D) — Đổi lược đồ trực tuyến khi đang bán hàng](#45-thực-nghiệm-5-mục-26--phụ-lục-d--đổi-lược-đồ-trực-tuyến-khi-đang-bán-hàng)
5. [Phần IV — Ma trận đánh đổi, Giới hạn nghiên cứu & Liên hệ thực tiễn](#5-phần-iv--ma-trận-đánh-đổi-giới-hạn-nghiên-cứu--liên-hệ-thực-tiễn)
6. [Phần V — Ngân hàng 20 câu hỏi phản biện chuyên sâu & Chiến lược trả lời bảo vệ](#6-phần-v--ngân-hàng-20-câu-hỏi-phản-biện-chuyên-sâu--chiến-lược-trả-lời-bảo-vệ)
7. [Phần VI — Giải đáp Trực diện Các Câu hỏi Phản biện Chính thức (Nhóm 11, Nhóm 18, Nhóm 1, Nhóm 19)](#7-phần-vi--giải-đáp-trực-diện-các-câu-hỏi-phản-biện-chính-thức-nhóm-11-nhóm-18-nhóm-1-nhóm-19)
   - [7.1. Phản biện Nhóm 11 (Chính): Lost Update khi tồn không âm & Sự trái ngược giữa TiDB và MongoDB](#71-phản-biện-nhóm-11-chính-lost-update-khi-tồn-không-âm--sự-trái-ngược-giữa-tidb-và-mongodb)
   - [7.2. Phản biện Nhóm 18 (Câu 1 & Câu 2): Điều tiết thích ứng trên MySQL & Mở rộng ngang TiDB](#72-phản-biện-nhóm-18-câu-1--câu-2-điều-tiết-thích-ứng-trên-mysql--mở-rộng-ngang-tidb)
   - [7.3. Phản biện Nhóm 1 (Phụ): Pha hết hàng, 11.600 deadlock/phút của chia slot & Con số 9,9× của MongoDB nhúng](#73-phản-biện-nhóm-1-phụ-pha-hết-hàng-11600-deadlockphút-của-chia-slot--con-số-99-của-mongodb-nhúng)
   - [7.4. Phản biện Nhóm 19 (Phụ): Lượng hàng kẹt trong slot & Khả năng giữ mức tăng 5,9–8,5× khi tồn kho nhỏ](#74-phản-biện-nhóm-19-phụ-lượng-hàng-kẹt-trong-slot--khả-năng-giữ-mức-tăng-5985-khi-tồn-kho-nhỏ)
8. [Phần VII — Kiến trúc mã nguồn, lược đồ dữ liệu và luồng vận hành dự án](#8-phần-vii--kiến-trúc-mã-nguồn-lược-đồ-dữ-liệu-và-luồng-vận-hành-dự-án)
   - [8.1. Sơ đồ luồng thực thi của bộ benchmark `flashsale`](#81-sơ-đồ-luồng-thực-thi-của-bộ-benchmark-flashsale)
   - [8.2. Bản đồ giải mã từng tệp nguồn chính](#82-bản-đồ-giải-mã-từng-tệp-nguồn-chính)
   - [8.3. Thiết kế lược đồ dữ liệu trên 3 DBMS](#83-thiết-kế-lược-đồ-dữ-liệu-trên-3-dbms)
   - [8.4. Bốn đoạn mã hay bị hỏi sâu khi bảo vệ](#84-bốn-đoạn-mã-hay-bị-hỏi-sâu-khi-bảo-vệ)
9. [Phần VIII — Lộ trình ôn tập và danh mục kiểm tra trước giờ bảo vệ](#9-phần-viii--lộ-trình-ôn-tập-và-danh-mục-kiểm-tra-trước-giờ-bảo-vệ)

---

## 1. Tổng quan đề tài, 6 câu hỏi nghiên cứu & Quy mô bằng chứng

### 1.1. Bản chất bài toán
Trong thương mại điện tử, sự kiện **Flash-sale** tạo ra kịch bản tải cực đoan khác biệt hoàn toàn với OLTP thông thường: hàng trăm đến hàng nghìn giao dịch ghi đồng thời đổ dồn vào **một vài bản ghi tồn kho nóng (Hot SKU)** trong khoảng thời gian rất ngắn. Hệ thống đứng trước ba yêu cầu xung đột nhau:
1. **Tính đúng đắn tuyệt đối (Correctness):** Không bao giờ bán âm kho, không lệch sổ tồn kho – đơn hàng và không sinh đơn trùng kể cả khi ứng dụng/mạng gặp sự cố.
2. **Hiệu năng và độ trễ đuôi (Performance & Tail Latency):** Giữ được thông lượng đơn đặt hàng thành công cao và độ trễ `p99` ổn định dưới tranh chấp ghi gay gắt.
3. **Khả năng mở rộng và vận hành liên tục (Scalability & Online Evolution):** Mở rộng ngang có thực sự phá được điểm nóng hay không, chi phí chịu lỗi (`rf=3`) là bao nhiêu, và làm sao thay đổi lược đồ bảng triệu dòng ngay trong lúc đang bán hàng mà không treo hệ thống.

Đề tài đối chiếu **ba đại diện của ba trường phái kiến trúc DBMS** trên cùng ngân sách tài nguyên và cùng mức độ bền ghi đĩa:
- **RDBMS truyền thống (hệ đối chứng):** MySQL InnoDB `8.4.8 LTS`
- **NoSQL hướng tài liệu:** MongoDB Community `8.0.20` (gồm hai mô hình: *MongoDB giao dịch* đa tài liệu và *MongoDB nhúng* đơn tài liệu)
- **NewSQL phân tán:** TiDB / TiKV / PD `v8.5.7 LTS`

### 1.2. Sáu câu hỏi nghiên cứu (RQ1–RQ6) & Ánh xạ Báo cáo ↔ Mã nguồn

| Mã | Câu hỏi nghiên cứu | Mục Báo cáo | Mã nguồn chính (`src/flashsale/` & `scripts/`) | Bằng chứng dữ liệu (`results/official/`) |
| :--- | :--- | :--- | :--- | :--- |
| **RQ1** | Khi nhiều người cùng mua một mặt hàng, **nghẽn do đâu**? | Mục 2.2, Phụ lục C.1 | `transactions/core.py`, `scripts/run-matrix-2.2.sh`, `scripts/contention_summary.py` | `2.2-aws/{mysql,mongo,tidb3}/`, `2.2-aws/CONTENTION.md` |
| **RQ2** | Hệ thống **có bán vượt tồn kho không**, kể cả khi ứng dụng chết đột ngột? | Mục 2.3, Phụ lục C.2 | `validation/checks.py`, `faults.py`, `workload/retry.py`, `scripts/fault_kill_cycles.py` | `2.2-aws/` (lượt `p0` + `correctness`), `fault-injection/*.json` |
| **RQ3** | **Cách nào giảm nghẽn** mà vẫn bảo toàn 3 luật tồn kho? | Mục 2.4.1–2.4.2, Phụ lục C.3.1 | `transactions/core.py` (`take_stock`, `ensure_order_ids`), `scripts/run-matrix-2.2.sh` | `2.2-aws/{mysql,mongo,tidb3}/` (tier T2) |
| **RQ4** | **Khi nào chi phí vượt lợi ích** (điều tiết tải vòng mở & cơ chế riêng từng hệ)? | Mục 2.4.3–2.4.4, Phụ lục C.3.2–C.3.3 | `workload/throttle.py` (`SharedThrottle`, `ArrivalFeed`), `transactions/core.py` (`new_order_b`, `call_new_order`) | `2.2-aws/{mysql-t3,mysql-p3sens,mongo-t3,mongo-t3-p2-postfix}/` |
| **RQ5** | Trên TiDB, **thêm TiKV và replication (`rf=3`) giúp gì và tốn gì**? | Mục 2.5, Phụ lục C.4 | `data/placement.py`, `scripts/run-matrix-2.3.sh`, `scripts/placement_summary.py` | `2.3-aws/{tidb1,tidb3,tidb1-build2,tidb3-build2,tidb3-R,tidb3-R2}/` |
| **RQ6** | **Đổi lược đồ khi đang bán hàng** thế nào để ít chặn giao dịch nhất? | Mục 2.6, Phụ lục D | `e1_ddl.py`, `migration.py`, `scripts/run-2.4-*.sh`, `scripts/plot-2.4.py` | `2.4-{e1,baseline,eager,batch,lazy,highload}/` |

### 1.3. Quy mô bằng chứng thực nghiệm và tính truy xuất
- **839 lượt đo chính thức trên AWS đa máy ảo** (Mục 2.2–2.5, ngân sách `24 vCPU / 60 GiB RAM` mỗi hệ), toàn bộ lưu kèm `manifest.json`, `result.json`, `result.csv`, `tps_per_second.csv`. Trong đó:
  - **825/839 lượt `VALID`** trên tất cả các phương pháp có bảo vệ.
  - **14/839 lượt `INVALID`** đều rơi duy nhất vào biến thể đối chứng *đọc rồi ghi đè* (`p0`: 7 lượt MySQL, 7 lượt TiDB) — đúng mục tiêu chứng minh nguy cơ mất cập nhật.
- **159/159 lượt đo `VALID`** cho phần mở rộng Đổi lược đồ trực tuyến (Mục 2.6 & Phụ lục D: 66 MySQL, 54 MongoDB, 39 TiDB) chạy trên 1 VM AWS `c6i.4xlarge` (Docker Compose `8 vCPU / 16 GiB`, gắn nhãn trung thực là *sơ bộ*).
- **152 lượt đo nghiệm thu nền** (Mục 2.1, ngân sách `12 vCPU`) + 2 thí nghiệm Pilot (AWS vs Docker & Disk Sensitivity 3.000 vs 10.000 IOPS) + 7 kịch bản kiểm chứng trực quan (`demo_p2`) và 12 kịch bản demo cơ bản (`demo_mongo_1.4.js`, `demo_tidb_1.4.sql`).
- **Đối soát tự động 100%:** Script `scripts/verify_doc_numbers.py` đối chiếu trực tiếp **285 ô số liệu** giữa tài liệu và CSV/JSON gốc trong `results/official/` với **0 sai lệch** (`results/official/VERIFY.md`).

---

## 2. Phần I — Cơ sở lý thuyết chuyên sâu về 3 kiến trúc DBMS

### 2.1. Lý thuyết giao dịch ACID, MVCC, mức cô lập & bất thường Lost Update

#### a) Bốn thuộc tính ACID trong bối cảnh Flash-sale
- **Atomicity (Tính nguyên tử):** Toàn bộ giao dịch `New-Order` (cấp mã đơn → trừ tồn kho `1..5` món → chèn `orders`, `new_order`, `order_line`) phải cùng thành công (`COMMIT`) hoặc cùng hoàn tác (`ROLLBACK`). Nếu ứng dụng chết giữa bước trừ kho và chèn đơn (như ở *MongoDB nhúng*), tính nguyên tử bị phá vỡ → kho mất hàng nhưng không có đơn.
- **Consistency (Tính nhất quán):** Giao dịch chuyển CSDL từ trạng thái hợp lệ này sang trạng thái hợp lệ khác, cụ thể trong đề tài là bảo toàn **3 điều kiện bất biến (INV1, INV2, INV3)**.
- **Isolation (Tính cô lập):** Thực thi đồng thời nhiều giao dịch không làm lộ dữ liệu chưa chốt và không gây ghi đè sai lệch giữa các giao dịch.
- **Durability (Tính bền vững):** Khi DBMS trả lời `ACK` cho `COMMIT`, dữ liệu đã được đẩy xuống bộ nhớ bền vững (ổ đĩa EBS thông qua redo log + binlog / journal / Raft log), không mất dù tiến trình DBMS mất điện.

#### b) MVCC (Multi-Version Concurrency Control) không tự giải quyết xung đột Ghi–Ghi (Write–Write)
Cả ba hệ quản trị (InnoDB, WiredTiger, TiKV) đều sử dụng **MVCC** để lưu nhiều phiên bản của một bản ghi kèm dấu thời gian/mã giao dịch:
- **Lợi ích cốt lõi của MVCC:** **Đọc không chặn Ghi, và Ghi không chặn Đọc** (*readers don't block writers, writers don't block readers*). Giao dịch đọc chỉ cần đọc phiên bản thỏa mãn ảnh chụp (snapshot) tại thời điểm bắt đầu.
- **Điểm chí mạng trong Flash-sale:** Flash-sale không phải là tranh chấp Đọc–Ghi mà là **xung đột Ghi–Ghi (Write–Write Conflict)** trên cùng một dòng tồn kho `stock(w, i)`. MVCC **không bao giờ triệt tiêu được xung đột Ghi–Ghi**; khi hai giao dịch cùng sửa một dòng, DBMS buộc phải chọn một trong hai triết lý:
  1. **Khóa bi quan (2PL — Pessimistic Locking):** Kẻ đến sau xếp hàng chờ khóa (blocking) đến khi kẻ đến trước `COMMIT`/`ROLLBACK` (MySQL InnoDB, TiDB Pessimistic).
  2. **Phát hiện xung đột & Hủy (Optimistic / First-Committer-Wins):** Cho phép chạy nhưng khi phát hiện xung đột ghi trên cùng bản ghi/tài liệu thì **hủy (abort)** một giao dịch và bắt ứng dụng thử lại (MongoDB WiredTiger multi-document transaction, TiDB Optimistic).

#### c) Giải phẫu bất thường Lost Update (Mất cập nhật) ở mức `REPEATABLE READ` / Snapshot Isolation
Theo phân loại kinh điển của Berenson et al. (1995) *[11]*, mẫu **đọc–sửa–ghi không bảo vệ (Read–Modify–Write, biến thể `p0`)**:
```text
T1: BEGIN; SELECT s_quantity FROM stock WHERE ...   --> đọc được 100 (từ Snapshot)
T2: BEGIN; SELECT s_quantity FROM stock WHERE ...   --> đọc được 100 (từ Snapshot)
T1: UPDATE stock SET s_quantity = 97 WHERE ...; COMMIT;  --> ghi đè 97
T2: UPDATE stock SET s_quantity = 98 WHERE ...; COMMIT;  --> ghi đè 98 (XÓA MẤT kết quả trừ 3 của T1!)
```
- **Tại sao MySQL InnoDB (`REPEATABLE READ`) và TiDB Pessimistic (`REPEATABLE READ`) lại BỊ Lost Update với `p0`?**
  - Trong InnoDB và TiDB Pessimistic, lệnh `SELECT` thường là **consistent non-locking read** (đọc snapshot cũ, không đặt khóa).
  - Sau đó lệnh `UPDATE stock SET s_quantity = <hằng số tính ở ứng dụng>` thực hiện **current read** (đọc phiên bản mới nhất, lấy khóa độc quyền X rồi ghi đè giá trị tuyệt đối `98` mà ứng dụng đã tính dựa trên snapshot `100` cũ). Do không kiểm tra xem bản ghi có thay đổi từ lúc đọc hay không, giao dịch T2 ghi đè lên kết quả của T1 mà **không hề báo lỗi** → tổng bán là `3 + 2 = 5`, nhưng kho chỉ giảm từ `100 → 98` (chỉ giảm `2`, lệch `3` đơn vị → **vi phạm INV2**).
- **Tại sao MongoDB giao dịch (`readConcern: "snapshot"`) KHÔNG bị Lost Update với `p0`?**
  - WiredTiger áp dụng quy tắc **First-Updater-Wins / Snapshot Write Conflict Detection**: nếu một giao dịch đa tài liệu đã mở snapshot ở $t_1$ và cố gắng sửa một tài liệu đã bị một giao dịch khác sửa/commit sau $t_1$, WiredTiger phát hiện xung đột phiên bản và ném lỗi `WriteConflict` (`code 112`, `TransientTransactionError`), buộc T2 phải `abort` và đọc lại snapshot mới khi `retry`.
- **Cách sửa chuẩn trên mọi hệ (`p1` — Conditional Atomic Update):**
  Gộp kiểm tra và trừ kho vào **một lệnh ghi nguyên tử** dùng giá trị hiện tại trên máy chủ:
  ```sql
  UPDATE stock
  SET s_quantity = s_quantity - :qty, s_ytd = s_ytd + :qty, s_order_cnt = s_order_cnt + 1
  WHERE s_w_id = :w AND s_i_id = :i AND s_quantity >= :qty;
  ```
  Lệnh `UPDATE` đọc phiên bản mới nhất (current read), lấy khóa ghi độc quyền ngay lập tức, đánh giá `s_quantity >= :qty` và trừ trực tiếp trên giá trị mới nhất. Nếu `affected_rows != 1` → hết hàng → `ROLLBACK` cả giao dịch.

---

### 2.2. MySQL 8.4.8 (InnoDB): 2PL, Record Lock, Redo/Binlog & Bẫy Metadata Lock

1. **Tổ chức lưu trữ Clustered Index (B+Tree):**
   - Trong InnoDB, bảng được lưu trực tiếp theo khóa chính dạng cây B+Tree (*clustered index*). Ví dụ `stock` có khóa chính `(s_w_id, s_i_id)`, `order_line` có khóa chính `(ol_w_id, ol_d_id, ol_o_id, ol_number)`.
   - Khi câu lệnh `UPDATE` tìm đúng khóa chính, InnoDB đi thẳng vào đúng 1 bản ghi lá (`Point lookup`) và chỉ đặt khóa dòng **Record Lock (`X,REC_NOT_GAP`)** lên đúng bản ghi đó.
2. **Buffer Pool & Cơ chế ghi bền kép (`innodb_flush_log_at_trx_commit = 1` + `sync_binlog = 1`):**
   - **Buffer Pool (`3 GiB`):** Lưu các trang B+Tree trong RAM. Khi buffer pool quá nhỏ (mặc định `128 MiB`), InnoDB phải liên tục đẩy trang bẩn và đọc lại trang từ đĩa → bão hòa IOPS đĩa (`718 read/s + 2.281 write/s ≈ 3.000 IOPS`).
   - **Ghi bền kép (Full ACID Durability):** Mỗi lần `COMMIT`, InnoDB phải thực thi chuẩn **Internal XA / Two-Phase Commit nội bộ** giữa **Redo Log** và **Binary Log**, đồng thời gọi `fsync()` xuống đĩa EBS cho cả hai log (có hỗ trợ *group commit* khi nhiều giao dịch commit đồng thời). Đây là lý do khi tải ghi lớn trên đĩa `3.000 IOPS`, nút thắt nhanh chóng rơi vào đĩa hoặc hàng chờ khóa, khiến CPU MySQL chỉ sử dụng `1,1–2,0 vCPU` dù được cấp `20–24 vCPU`.
3. **Cơ chế khóa 2PL, Deadlock, `NOWAIT` và Stored Procedure:**
   - InnoDB giữ khóa độc quyền `X` từ lúc `UPDATE` / `SELECT ... FOR UPDATE` cho đến tận khi `COMMIT`/`ROLLBACK`.
   - **Deadlock:** Xảy ra khi hai giao dịch nhiều món khóa cùng tập mặt hàng theo thứ tự ngược nhau (ví dụ T1 khóa món A rồi xin khóa B; T2 khóa B rồi xin khóa A). Sắp xếp thứ tự khóa tăng dần theo `(w_id, i_id)` (`--lock-order`) loại bỏ hoàn toàn chu trình chờ này.
   - **`FOR UPDATE NOWAIT`:** Thay vì xếp hàng chờ khóa, trả ngay lỗi `Error 3572` trong `0 ms`, giải phóng kết nối và worker ngay lập tức (nhưng làm tăng mạnh tỉ lệ hủy yêu cầu đặt hàng nếu chỉ có 1 dòng tồn kho nóng). Khác căn bản với `SKIP LOCKED` (bỏ qua dòng bị khóa để chọn dòng rảnh kế tiếp trong pool).
   - **Stored Procedure (`CALL new_order_sp(...)`):** Loại bỏ toàn bộ các vòng mạng (RTT) giữa ứng dụng và MySQL trong lúc giao dịch đang nắm giữ khóa dòng → rút ngắn **thời gian giữ khóa (lock hold time)** → giảm tắc nghẽn nối tiếp theo định luật Little.
4. **Online DDL & Bẫy Metadata Lock (MDL):**
   - MySQL 8.4 có 3 thuật toán DDL:
     - `ALGORITHM=COPY`: Tạo bảng tạm, sao chép vật lý toàn bộ ~3 triệu dòng, chặn ghi toàn bảng.
     - `ALGORITHM=INPLACE`: Dựng chỉ mục/sửa cấu trúc tại chỗ, ghi đệm thay đổi đồng thời vào *row log*, chỉ khóa ngắn đầu/cuối.
     - `ALGORITHM=INSTANT`: Chỉ cập nhật định nghĩa cột trong Data Dictionary (`0,05 s`), không chạm dữ liệu.
   - **Bẫy MDL (Critical Defense Point):** Ngay cả `ALGORITHM=INSTANT` vẫn **bắt buộc xin khóa `EXCLUSIVE MDL`** ở pha mở đầu/kết thúc để đảm bảo không có giao dịch nào dùng phiên bản metadata cũ. Do cơ chế **chống đói khóa (anti-starvation)** của MySQL, khi 1 giao dịch đọc dài đang cầm `SHARED_READ MDL (GRANTED)`, lệnh `ALTER` xếp hàng ở `EXCLUSIVE (PENDING)` và **chặn toàn bộ mọi giao dịch `SHARED_READ` / `SHARED_WRITE` đến sau nó** → gây đóng băng toàn bảng (`0 TPS`). Giải pháp: đặt `SET SESSION lock_wait_timeout = 3` kèm retry cho phiên DDL để DDL tự rút khỏi hàng đợi nếu không lấy được khóa.

---

### 2.3. MongoDB 8.0.20 (WiredTiger): Document Model, MVCC WriteConflict & Snapshot Pinning

1. **Mô hình Document BSON — Embedding vs. Referencing:**
   - **Thiết kế (a) — Referencing + Multi-document Transaction (*MongoDB giao dịch*):** Tách 9 collection tương đương 9 bảng TPC-C, dùng giao dịch nhiều tài liệu (`readConcern: "snapshot"`, `writeConcern: {w: "majority", j: true}`) để trừ `stock` và ghi `orders`/`order_line` nguyên tử.
   - **Thiết kế (b) — Embedding không giao dịch đa tài liệu (*MongoDB nhúng*):** Nhúng mảng `order_lines` vào thẳng 1 tài liệu `orders`, lấy mã đơn bằng `findOneAndUpdate($inc)` nguyên tử, trừ từng món bằng `updateOne({s_quantity: {$gte: q}}, {$inc: {s_quantity: -q}})` nguyên tử đơn tài liệu, sau đó chèn `orders`. Đánh đổi: **mất tính nguyên tử xuyên collection** giữa `stock` và `orders`.
2. **WiredTiger Storage Engine — Cache, Journal & Checkpoint:**
   - **WiredTiger Cache (`3 GiB`):** Lưu các trang B-Tree và lịch sử phiên bản MVCC trong bộ nhớ.
   - **Journal (`j: true`):** Nhật ký ghi trước (WAL) đảm bảo độ bền ngay khi `COMMIT`.
   - **Checkpoint định kỳ (~60 giây):** Định kỳ đẩy ảnh chụp nhất quán từ cache xuống tệp dữ liệu trên đĩa → có thể gây sụt TPS ngắn vài giây (đây là lý do giải thích một số cảnh báo `warmup_drift_pct` ở Mục 2.1).
3. **MVCC & Xung đột ghi (`WriteConflict`):**
   - WiredTiger không xếp hàng chờ khóa dòng như InnoDB cho các cập nhật xung đột trong giao dịch đa tài liệu; thay vào đó nó phát hiện xung đột ghi ở cấp tài liệu và trả ngay lỗi **`WriteConflict` (`code 112`, nhãn `TransientTransactionError`)**.
   - Dưới tải tranh chấp cực cao ("một món"), hiện tượng này tạo ra **"bão hủy và thử lại" (abort/retry storm)** — `75.207` lỗi `write_conflict` mỗi lượt 60s ở 64 client (tỉ lệ retry `40,4%`).
   - Kết hợp với chính sách **Exponential Backoff 5 lần** (`10 + 20 + 40 + 80 + 160 = 310 ms`), khi tỉ lệ yêu cầu chạm mức 5 lần retry vượt ~1%, độ trễ `p99` end-to-end hội tụ ngay quanh hằng số **~340–350 ms**.
4. **Flexible Schema & Áp lực ghim Snapshot (Snapshot Pinning):**
   - MongoDB không cần `ALTER TABLE` để thêm trường mới (`ol_discount`), nhưng dữ liệu cũ không tự biến đổi (vẫn cần backfill/migration).
   - Khi chạy `createIndex` trong lúc có 1 giao dịch đa tài liệu giữ mở snapshot `60 s`: bước chốt chỉ mục (*commit index build*) phải đợi giao dịch cũ nhả khóa ý định (*intent lock*), đồng thời WiredTiger bị buộc phải **ghim (pin) toàn bộ chuỗi phiên bản cũ trong cache `3 GiB`** để phục vụ snapshot đang mở → tăng áp lực đẩy trang (*eviction pressure*) làm TPS giảm mạnh (`2.125 → 706 TPS`) dù không bị treo về `0 TPS`.

---

### 2.4. TiDB v8.5.7 (NewSQL / HTAP): Region, Multi-Raft, Percolator 2PC & Online DDL

1. **Kiến trúc phân tách Compute – Storage – Coordination:**
   - **TiDB Server (stateless SQL layer):** Tương thích giao thức MySQL, phân tích/tối ưu truy vấn, điều phối 2PC. Không lưu dữ liệu bền vững. (Cần đủ CPU để không trở thành nút thắt tầng SQL — như đã phát hiện ở pilot `4 vCPU` chạm `100%`, nên đã nâng lên `c6i.4xlarge` `16 vCPU`).
   - **Placement Driver (PD):** Bộ não điều phối — quản lý metadata định tuyến Region, cân bằng tải (scheduler) và cấp phát **TSO (Timestamp Oracle)** đơn điệu tăng toàn cục cho MVCC và 2PC.
   - **TiKV (Distributed Key-Value Storage):** Lưu dữ liệu bảng và chỉ mục đã mã hóa thành cặp `Key-Value` có thứ tự, chia thành các khoảng khóa liên tục gọi là **Region** (mặc định ~96 MiB/Region hoặc tách chủ động bằng `SPLIT TABLE`).
   - **TiFlash:** Lưu trữ dạng cột cho OLAP (kiến trúc HTAP; không bật trong thực nghiệm OLTP Flash-sale này).
2. **Multi-Raft & Đồng thuận sao chép (`rf=1` vs `rf=3`):**
   - Mỗi Region được quản lý bởi một nhóm **Raft** độc lập (1 Leader nhận đọc/ghi + các Follower sao chép nhật ký). Một nút TiKV chứa hàng trăm Peer của nhiều Region khác nhau (**Multi-Raft**).
   - Khi `rf=3`, mỗi lệnh ghi trên Leader phải gửi `append_log` qua mạng tới các Follower, chờ đa số xác nhận (**Quorum = 2/3**) để `commit_log`, rồi mới `apply_log` vào RocksDB cục bộ. Vì vậy mỗi ghi nhân ba công việc xử lý CPU/Raft trên toàn cụm.
   - **Hạn chế tự nhiên với Hot SKU:** Mọi cập nhật lên 1 bản ghi `stock(w, i)` đều đi vào **đúng 1 khóa → đúng 1 Region → đúng 1 Leader trên duy nhất 1 nút TiKV**. Thêm 10 nút TiKV cũng không chia được khóa đó nếu không tách khóa ở tầng mô hình dữ liệu (`stock_slot`).
   - **Hạn chế với khóa chính tự tăng (`AUTO_INCREMENT`):** Mọi lệnh `INSERT` vào `orders` đều đổ vào cuối dải khóa → dồn vào đúng 1 Region cuối cùng (*write hotspot*). Dùng **`AUTO_RANDOM`** (trộn bit shard ngẫu nhiên vào phần cao của khóa 64-bit) hoặc `SHARD_ROW_ID_BITS` + `PRE_SPLIT_REGIONS` (áp dụng cho bảng `history`) giúp rải đều các lệnh chèn lên toàn bộ các TiKV.
3. **Giao dịch phân tán Percolator 2PC, Pessimistic vs. Optimistic, Async Commit & 1PC:**
   - **Percolator 2PC:** Chọn 1 khóa làm **Primary Key**, các khóa còn lại là **Secondary Keys** (trỏ về Primary).
     - *Pha 1 (Prewrite):* Ghi khóa tạm và dữ liệu chưa chốt lên tất cả các Region liên quan (kiểm tra xung đột).
     - *Pha 2 (Commit):* Xin `commit_ts` từ TSO, chốt **Primary Key** trước (điểm quyết định nguyên tử của toàn giao dịch), sau đó hoàn tất các Secondary Keys (có thể bất đồng bộ; nếu giao dịch khác gặp Secondary Lock treo thì tra về Primary để **Lock Resolution**).
   - **Pessimistic (mặc định) vs. Optimistic:**
     - *Pessimistic:* Xin khóa bi quan sớm ngay khi chạy DML (`UPDATE`/`FOR UPDATE`), xếp hàng chờ khóa thay vì chờ tới lúc commit mới hủy → sống sót tốt dưới tải Flash-sale.
     - *Optimistic:* Chỉ kiểm tra xung đột ở pha Prewrite → dưới tải "một món", hầu như mọi giao dịch đều xung đột với phiên bản vừa commit → hủy hàng loạt (sụp từ `250 TPS` xuống `22 TPS`, chỉ đặt được `63 đơn` trong 60s!).
   - **Tối ưu 2PC (Async Commit & 1PC):** Bật mặc định trong TiDB v8.5.7 (`tidb_enable_async_commit=ON`, `tidb_enable_1pc=ON`). 1PC chỉ kích hoạt khi toàn bộ khóa ghi của giao dịch nằm gọn trong **1 Region duy nhất**; Async Commit giảm độ trễ chờ pha 2.
4. **Online DDL đa phiên bản kiểu Google F1:**
   - TiDB chuyển đổi lược đồ qua máy trạng thái trung gian (ví dụ `ADD INDEX`: `None → Delete Only → Write Only → Write Reorganization → Public`) và đảm bảo tại mọi thời điểm trong cụm chỉ tồn tại tối đa 2 phiên bản lược đồ kế tiếp nhau.
   - **Metadata Lock thế hệ mới của TiDB:** Khi có giao dịch đọc mở `60 s`, tiến trình DDL tự đứng chờ giao dịch cũ kết thúc để tránh lỗi `Information schema is changed`, **nhưng không chặn hàng đợi các giao dịch mới** → duy trì `0 s` đóng băng (`1.042 TPS`).

---

### 2.5. Bảng tổng hợp cơ chế phản ứng của 3 hệ khi xảy ra Flash-sale

```mermaid
flowchart LR
    Hot["64-256 Client cung mua 1 Hot SKU"] --> M["MySQL 8.4 InnoDB"]
    Hot --> G["MongoDB 8.0 WiredTiger"]
    Hot --> T["TiDB 8.5 TiKV / Multi-Raft"]

    M --> M1["2PL Record Lock X,REC_NOT_GAP"]
    M1 --> M2["Xep hang cho khoa: 97% thoi gian client, 0% abort"]

    G --> G1["MVCC Snapshot + Document WriteConflict"]
    G1 --> G2["Bao huy & thu lai: 75.207 loi/luot, 40.4% retry, p99 ~345 ms"]

    T --> T1["Pessimistic Lock tai 1 Region Leader + 2PC + Raft"]
    T1 --> T2["Xep hang tai Region nong + chi phi RPC/2PC, lech CPU ve 1 TiKV"]
```

| Khía cạnh kỹ thuật | MySQL 8.4.8 (InnoDB) | MongoDB 8.0.20 (WiredTiger) | TiDB v8.5.7 (TiDB/PD/TiKV) |
| :--- | :--- | :--- | :--- |
| **Lưu trữ & Cấu trúc** | Clustered B+Tree đơn nút | Document BSON, WiredTiger B-Tree | Key-Value phân tán theo Region (RocksDB) |
| **Kiểm soát đồng thời ghi** | MVCC + 2PL khóa cấp dòng (blocking) | MVCC + phát hiện xung đột cấp document (abort & retry) | MVCC (TSO) + Pessimistic (khóa sớm) hoặc Optimistic (hủy ở Prewrite) |
| **Ghi bền (Durability)** | Redo log + Binlog (`flush=1, sync_binlog=1`) | Journal (`w: "majority", j: true`) + Checkpoint 60s | Raft log đồng bộ mặc định (Quorum khi `rf=3`) |
| **Nguyên tử đa bản ghi** | Giao dịch cục bộ 1 nút | Multi-document txn (a) hoặc bỏ giao dịch ở (b) | Percolator 2PC (+ Async Commit / 1PC) |
| **Phản ứng với Hot SKU** | Hàng chờ khóa dài (97% thời gian client), 0% abort | Bão `WriteConflict` (retry 40,4%, abort 15,8–36%) | Xếp hàng tại 1 Region Leader, dồn CPU 1 TiKV |
| **Phản ứng khi DDL gặp đọc dài 60s** | **Kẹt MDL treo cứng 57 s** (cần `lock_wait_timeout=3`) | Không treo 0 TPS, nhưng **tụt 66,8% TPS** do snapshot pinning | **0 s đóng băng, không tụt TPS** (Online DDL đa phiên bản) |

---

## 3. Phần II — Phương pháp luận đo đạc, Lý do thiết kế & Kiểm soát chất lượng (Mục 2.1)

### 3.1. Tại sao tùy biến TPC-C? 5 điều chỉnh có chủ đích

**Lý do cốt lõi:** Chuẩn TPC-C gốc (rev. 5.11) *không phù hợp để đo Flash-sale*: mỗi terminal chỉ gắn 1 kho nhà, xác suất chọn mặt hàng theo phân phối `NURand` trên `100.000` mặt hàng quá loãng nên không tạo ra điểm nóng cực đoan; hơn nữa cơ chế tự động bù `+91` khi tồn `< 10` làm hệ thống không bao giờ hết hàng thực sự. Do đó nhóm **kế thừa lược đồ 9 bảng/collection và tập dữ liệu khởi tạo của TPC-C** (`W=10` ở Mục 2.2–2.4 & 2.6, `W=12` ở Mục 2.5; mỗi kho `100.000` dòng `stock`, `10` quận, `3.000` khách/quận, `2.998.678` dòng `order_line` nền ở `W=10`), nhưng áp dụng **5 tùy biến có chủ đích** (và ghi rõ đây là *workload Flash-sale tùy biến*, không so sánh đơn vị với `tpmC` chuẩn):

| # | Tùy biến so với TPC-C chuẩn | Lý do kỹ thuật | Ảnh hưởng & Đánh đổi |
| :--- | :--- | :--- | :--- |
| **1** | Rút gọn `New-Order` còn `1–5` mặt hàng; tỉ lệ `New-Order : Payment = 1 : 1` (bỏ Delivery, Order-Status, Stock-Level) | Tập trung áp lực ghi trực tiếp vào dòng tồn kho và thanh toán, loại nhiễu từ các giao dịch đọc/báo cáo phụ | TPS là tổng `New-Order + Payment`; khi có lỗi hủy rơi chủ yếu vào `New-Order`, **bắt buộc phải tách riêng số đơn đặt hàng thành công** để tránh "TPS ảo" |
| **2** | Tách 2 chế độ tồn kho: **Đo tốc độ ($10^9$/món, bỏ bù `+91`)** và **Kiểm luật (`1.000`/món)** | Tồn $10^9$ ngăn tình trạng hết hàng giữa chừng làm ngắn giao dịch và làm sai lệch TPS; tồn `1.000` tạo hết hàng thực để kiểm chứng chống oversell | Lượt `correctness` bị đánh `INVALID` nếu không quan sát được hết hàng thực tế (`out_of_stock > 0`) |
| **3** | `Payment` bỏ cập nhật `w_ytd` và `d_ytd` trong các lượt chính (chỉ đo riêng ở mốc `payment-ytd`) | Loại bỏ 2 điểm nóng giả ở bảng `warehouse` và `district` vốn làm nhiễu chẩn đoán điểm nóng tồn kho | Tách biệt rõ tranh chấp của `New-Order` khỏi `Payment` (ở 2.1 đã đo đối chứng bật `w_ytd/d_ytd`: giảm nhẹ TPS trên cả 3 hệ) |
| **4** | Không tạo `FOREIGN KEY`; thêm `request_id` có ràng buộc `UNIQUE` trong `orders` và `history` | InnoDB lấy `S-lock` trên dòng cha khi chèn dòng con → `New-Order` giữ `X-lock` trên `district` sẽ chặn `Payment` dù đã bỏ `d_ytd`; trong khi MongoDB vốn không có FK | Tạo sân chơi ngang bằng cho cả 3 hệ (giống cách làm của `go-tpc`), tính toàn vẹn tham chiếu được validator Python kiểm tra sau mỗi lượt |
| **5** | Chọn mặt hàng theo **Zipf ($\theta \in \{0; 0,5; 0,7; 0,9\}$)** qua **hoán vị cố định theo seed** + chế độ cực đoan **"một món"** | Mô phỏng phổ tập trung từ đều đến cực đoan; phép hoán vị theo seed tránh dồn các mặt hàng nóng nằm liền kề ở đầu khóa chính (tránh sai lệch cục bộ trang B+Tree/Region) | Tái lập chính xác 100% dãy yêu cầu giữa MySQL, MongoDB và TiDB |

- **Lý do dùng `W = 12` ở Mục 2.5 (thay vì `W = 10`):** Kịch bản đơn nhiều kho (Nhóm E.a) chia các kho thành 3 nhóm bằng nhau và yêu cầu mỗi đơn chạm tới `3–4` kho trong cùng một nhóm. Với `W = 10`, chia 3 nhóm thành `4 + 3 + 3` → nhóm 3 kho không đủ tạo đơn 4 kho; `W = 12` chia chẵn `3 × 4` kho. Vì khác `W`, số liệu tuyệt đối của Mục 2.5 không so trực tiếp với 2.2–2.4.

---

### 3.2. Thiết kế hạ tầng công bằng, độ bền ngang nhau & bài học từ Pilot

#### a) Ngân sách công bằng trên AWS đa máy ảo (Mục 2.2–2.5)
Mỗi thành phần chạy trên một EC2 VM độc lập trong cùng vùng sẵn sàng `us-east-1c` (RTT TCP nội bộ ~`0,14–0,15 ms`), cố định tổng ngân sách **`24 vCPU / 60 GiB RAM`** (không tính máy tải) và **bộ nhớ đệm `3 GiB`** cùng **độ bền ghi đĩa đồng bộ** ngang nhau:

| Thành phần | Máy ảo & Giới hạn tài nguyên | Bộ nhớ đệm (`3 GiB`) | Cấu hình Độ bền (Durability) & Cô lập |
| :--- | :--- | :--- | :--- |
| **MySQL 8.4.8** | `m6i.8xlarge`, cpuset/mem giới hạn `24 vCPU / 60 GiB` | `innodb_buffer_pool_size = 3 GiB` | `innodb_flush_log_at_trx_commit = 1`, `sync_binlog = 1`, `REPEATABLE READ`, `max_connections = 1000` |
| **MongoDB 8.0.20** | `m6i.8xlarge`, giới hạn `24 vCPU / 60 GiB`, `nofile = 64000` | `wiredTigerCacheSizeGB = 3` | Replica Set 1 nút `flashsale`, `readConcern: "snapshot"`, `{w: "majority", j: true}` |
| **TiDB v8.5.7** | TiDB `c6i.4xlarge` (`16 vCPU/32 GiB`) + PD `c6i.large` (`2/4`) + `3 × TiKV m6i.large` (`2/8` mỗi nút) = `24 vCPU / 60 GiB` | `storage.block-cache.capacity = 1 GiB × 3 TiKV = 3 GiB` | Raft `sync-log` mặc định v8.5.7, lượt chính `rf = 1` (đo `rf = 3` ở 2.5.3), `REPEATABLE READ`, `pessimistic`, `async_commit = ON`, `1pc = ON` |
| **Máy tải (Loadgen)** | `c6i.4xlarge` (`16 vCPU`), Python 3.12 đa tiến trình | — | CPU tối đa thực đo: `27%` (MySQL), `67%` (Mongo giao dịch), `78%` (Mongo nhúng), `16%` (TiDB) — tất cả dưới ngưỡng cảnh báo `80%` |
| **Đĩa dữ liệu** | AWS EBS `gp3 100 GiB` mỗi nút lưu trữ | — | Cố định **`3.000 IOPS / 125 MB/s`** cho mọi hệ |

#### b) 4 quyết định hạ tầng quan trọng rút ra từ các phép đo Pilot (rất dễ bị hỏi khi bảo vệ!)
1. **Tại sao phải có cấu hình *MySQL-chỉnh (`3 GiB`)* thay vì dùng MySQL mặc định (`128 MiB`)?**
   - Pilot AWS vs Docker (`docs/pilot-aws-vs-docker.md`) chứng minh bằng `iostat`: ở buffer pool mặc định `128 MiB`, MySQL phát sinh `718 read/s + 2.281 write/s ≈ 3.000 IOPS` (đĩa `%util = 97%`, `w_await = 10,7 ms`) → đạt `247,1 TPS` (`p99 = 149,4 ms`). Khi nâng lên `3 GiB` (ngang cache 3 TiKV và WiredTiger), đọc đĩa giảm còn `113 read/s`, `%util = 71,5%`, `w_await = 2,8 ms`, TPS nhảy lên **`394,7 TPS` (+60%)** và `p99` giảm còn **`53,5 ms` (giảm >2,5×)**. Ở mốc 2.1 (`12 vCPU`), nâng `128 MiB → 3 GiB` tăng `259 → 438 TPS` (+69,5%). Nếu so MySQL mặc định với MongoDB/TiDB `3 GiB` thì phép so sánh sẽ bị sai lệch nặng do kích thước cache.
2. **Tại sao giữ đĩa `3.000 IOPS` dù Pilot Disk Sensitivity cho thấy nâng lên `10.000 IOPS` tăng TPS MySQL 2,1×?**
   - Pilot (`docs/pilot-disk-sensitivity.md`) đo trên MySQL `c6i.2xlarge` ở `64 client`: nâng `3.000 → 10.000 IOPS` làm TPS tăng từ `1.035 → 2.158` (`2,1×`) và `p99` giảm từ `357 → 106 ms`.
   - **Tuy nhiên**, kiểm tra bằng `aws ec2 describe-instance-types` cho thấy nút TiKV `c6i.large` chỉ có **IOPS cơ bản duy trì được (baseline) là `3.600 IOPS`**; mức `10.000 IOPS` chỉ chạy được trong **tín chỉ burst (~30 phút/ngày)** rồi bị bóp xuống `3.600 IOPS`, khiến các lượt đo sau chậm hơn lượt đầu và **mất khả năng tái lập**. Do đó bắt buộc giữ `3.000 IOPS` (thấp hơn baseline của mọi loại instance) để đảm bảo ổn định tuyệt đối, đồng thời công bố minh bạch rằng ở tải ghi cao đĩa là giới hạn chung và phải báo cáo kèm `p99` + thời gian chờ khóa.
3. **Tại sao nâng TiDB Server lên `c6i.4xlarge` (`16 vCPU`) và nâng ngân sách chung từ `12` lên `24 vCPU`?**
   - Ở đợt 2.1 (`12 vCPU`), TiDB Server `4 vCPU` chạm **`96–100%` CPU** ngay từ `32 client` → mọi so sánh mở rộng `1 → 3` TiKV sẽ cho hệ số `≈ 1` do bị nghẽn tầng SQL chứ không phải tầng TiKV. Ngoài ra TiKV bị OOM-kill trên `c6i.large 4 GiB` nên phải đổi sang `m6i.large 8 GiB`. Nâng TiDB Server lên `16 vCPU` (tổng cụm `24 vCPU / 60 GiB`) và giữ đúng tổng ngân sách đó cho MySQL/MongoDB giúp loại trừ nút thắt tầng SQL.
4. **Tại sao nâng máy tải lên `c6i.4xlarge` (`16 vCPU`)?**
   - Ở `c6i.xlarge` (`4 vCPU`) trong Pilot 10.000 IOPS và `c6i.2xlarge` (`8 vCPU`) với MongoDB `64–256 client`, CPU máy tải Python chạm `81–99%` (kích hoạt cảnh báo `loadgen_cpu_*`), biến máy tải thành nút thắt. Nâng lên `c6i.4xlarge` (`16 vCPU`) giải quyết dứt điểm nút thắt sinh tải trên tất cả các lượt chính (riêng MongoDB nhúng `128 client` đạt `74–78%`, sát ngưỡng `80%`, nên báo cáo ghi rõ `8.354 TPS` là *cận dưới*).

---

### 3.3. Ba luật bất biến tồn kho, chính sách Retry & Xử lý Commit mơ hồ

#### a) Ba điều kiện bất biến (`src/flashsale/validation/checks.py`)
Mọi lượt đo chỉ được xếp hạng khi đạt `VALID` trên cả ba luật, được kiểm định độc lập bằng **hai lớp độc lập** (Python validator duyệt toàn bộ bảng/collection + câu truy vấn SQL/MongoDB Aggregation `doc_reconciliation` kiểm chéo trực tiếp trên DBMS):
- **INV1 — Không âm kho (`nonnegative`):** $\forall (w, i): s\_quantity(w, i) \ge 0$ (với chia slot, kiểm tra từng dòng con $ss\_quantity(w, i, s) \ge 0$).
- **INV2 — Khớp sổ sách (`reconciliation`):** Với mọi cặp $(w, i)$:
  $$S_0 - \left(s\_quantity_{\text{final}}(w, i) + \sum_{s=0}^{N-1} ss\_quantity_{\text{final}}(w, i, s)\right) = \sum_{\text{committed } order\_line} ol\_quantity(w, i)$$
  Tổng hàng bán được cộng **trực tiếp từ bảng `order_line`** (và kiểm đủ `1..o_ol_cnt` dòng, không có dòng mồ côi `orphan_order_line`), không bao giờ suy ngược từ hiệu số tồn kho.
- **INV3 — Không trùng đơn & Lũy đẳng (`idempotency`):** Tập `request_id` ứng dụng nhận `ACK` thành công khớp 1-1 với tập `request_id` tồn tại trong bảng `orders` (và mỗi `request_id` xuất hiện đúng 1 lần).

#### b) Chính sách Retry & Giao thức chống trùng khi Commit mơ hồ (`src/flashsale/workload/retry.py`)
- **Retry với Exponential Backoff:** Tối đa `1` lần chạy đầu + `5` lần thử lại (`MAX_RETRIES = 5`), khoảng chờ `10, 20, 40, 80, 160 ms` (tổng tối đa `310 ms`, có thể nhân jitter `[0.5, 1.5]`). Độ trễ `p99` báo cáo là độ trễ **end-to-end** (bao gồm toàn bộ thời gian retry, backoff, chờ cổng điều tiết và tra cứu đối chiếu).
- **Xử lý Ambiguous Commit (Commit mơ hồ):** Khi lỗi xảy ra ở ranh giới commit (timeout/đứt kết nối khiến ứng dụng không biết server đã commit hay chưa, cờ `exc.ambiguous = True`), vòng lặp đặt `unresolved = True` và **tuyệt đối cấm gửi lại mù quáng**:
  1. Bắt buộc thực thi `lookup(db, req)` tra cứu `request_id` trong `orders` (hoặc `history` với Payment).
  2. Nếu tìm thấy bản ghi → đơn đã chốt trước đó → trả về `success` ngay mà không chèn lại.
  3. Nếu không tìm thấy (hoặc gặp lỗi đọc tiếp) → chỉ gửi lại sau khi đọc xác nhận không có, và nếu hết 5 lần retry mà vẫn không xác định được trạng thái → trả về `unknown_commit` (khiến lượt đo bị đánh `INVALID` thay vì bỏ qua âm thầm).
  4. Ngay cả khi gửi lại lọt qua tầng ứng dụng, ràng buộc **`UNIQUE(request_id)`** ở tầng CSDL vẫn đóng vai trò chốt chặn cuối cùng (ném `Error 1062` / `duplicate_key`).

---

### 3.4. Quy trình đo đạc chuẩn hóa & 4 lớp kiểm soát chất lượng (QC)

1. **Cấu trúc mỗi điểm đo:** `3` lần lặp độc lập × (`30 s` warmup + `60 s` đo chính thức), dùng đồng hồ `monotonic` với barrier đồng bộ đầu/cuối pha. Yêu cầu bắt đầu trong cửa sổ nhưng kết thúc sau deadline được tách riêng vào `drained_requests` (vẫn đối soát đủ 3 luật nhưng không tính vào TPS pha đo). Giữa các lần lặp, `flashsale reset` khôi phục sạch tồn kho, số dư, `d_next_o_id` và xóa các dòng có dấu `run_id`.
2. **Thống kê chống nhiễu:** Báo cáo **trung vị (median)** kèm khoảng **`min–max`** của 3 lần lặp thay vì chỉ dùng trung bình (tránh bị kéo lệch bởi 1 lần lặp bất thường).
3. **Phân tích ổn định Warmup (`scripts/warmup_analysis.py`):** Tách `tps_per_second.csv` từng giây và so sánh 10 giây cuối warmup với 10 giây đầu đo. Kết quả cho thấy tỉ số trung vị xấp xỉ **`1,00`** trên cả 3 hệ (`MongoDB 0/135`, `MySQL 10/187`, `TiDB 52/214` lượt ngoài `[0.9, 1.1]`, nhưng phân bố hai phía 30 cao / 22 thấp nên là dao động ngẫu nhiên chứ không phải chưa nóng máy; riêng trên MongoDB ở 2.1 có dao động định kỳ do WiredTiger checkpoint mỗi ~60s).
4. **3 phép đo đối chứng tự phát hiện & tự sửa lỗi (Điểm cộng lớn về kỷ luật khoa học):**
   - **Kiểm soát `EXPLAIN` trước đo (`results/official/explain-tidb.json`):** Xác nhận cả 4 câu lệnh cốt lõi (`UPDATE stock`, `UPDATE stock_slot`, `SELECT ... FOR UPDATE district`, `SELECT orders BY request_id`) đều dùng `Point_Get` (`estRows = 1.00`) qua chỉ mục chính/UNIQUE, loại trừ hoàn toàn nhiễu do quét toàn bảng.
   - **Phát hiện & xử lý sự cố `nofile` trên MongoDB ở 256 client (Phụ lục C.6.2):** Container `mongod` mặc định chạy với soft limit `nofile = 1.024` gây `8.597` lỗi kết nối và `15.016` lỗi timeout ở `256 client` (và crash "Too many open files" ở tải vòng mở), kéo tụt TPS `12–46%` (trong khi 120 lượt ở `8–128 client` có `0` lỗi). Nhóm đã nâng `ulimits.nofile = 64000`, đo lại toàn bộ **27 lượt** ở `256 client` (`mongo-t1-c256-postfix`, `mongo-t3-p2-postfix`), lỗi giảm về **`0`** và lưu cả dữ liệu trước/sau minh bạch trong repo.
   - **Đo kiểm soát đảo thứ tự MySQL `20 → 24 → 20 vCPU` (Phụ lục C.6.1):** Phép đo ngày 22/11 cho thấy MySQL 24 vCPU chậm hơn 20 vCPU (`0,89–0,94×`), nhưng bị lẫn hai biến gây nhiễu (buffer pool `3 GiB` vs `1 GiB` và thứ tự đo). Nhóm thực hiện 45 lượt kiểm soát `20 → 24 → 20 vCPU` giữ cố định buffer pool `3 GiB` trên cùng VM/dataset: chênh lệch 24 vs 20 vCPU chỉ là **`−0,8%` đến `+2,2%`** (trong độ trôi `±1,5%`), CPU MySQL chỉ dùng `1,1–2,0 vCPU` → kết luận workload bị giới hạn bởi chờ khóa và/hoặc ghi đồng bộ, đồng thời **chủ động loại bỏ** bảng cũ `0,89–0,94×` khỏi bằng chứng báo cáo.

---

## 4. Phần III — Báo cáo kỹ thuật từng thực nghiệm: Lý do → Thiết kế → Kết quả → Cơ chế → Đánh đổi

### 4.1. Thực nghiệm 1 (Mục 2.2) — Chẩn đoán điểm nghẽn Hot SKU

#### 1) Lý do thực hiện
Trước khi tối ưu, cần trả lời dứt khoát: *Khi nhiều người cùng tranh mua một sản phẩm, hiệu năng sụp ở ngưỡng tập trung nào, tăng thêm client có tăng được đơn hàng không, và cơ chế tắc nghẽn nội bộ ở MySQL, MongoDB, TiDB khác nhau thế nào?*

#### 2) Thiết kế thí nghiệm
- Phương pháp trừ kho mốc an toàn: **`p1` (trừ có điều kiện)**, 1 kho (`W=10`), tồn $10^9$, `24 vCPU / 60 GiB`.
- Ma trận `5 mức độ lệch × 3 mức đồng thời`: $\theta \in \{0; 0,5; 0,7; 0,9\}$ + chế độ cực đoan **"một món"** × `{8, 64, 256}` client.

#### 3) Kết quả thực nghiệm cốt lõi (Bảng 2.2.1, 2.2.2 & Phụ lục C.1.2–C.1.4)

| Hệ DBMS | $\theta=0$ (64c) | $\theta=0,5$ (64c) | $\theta=0,7$ (64c) | $\theta=0,9$ (64c) | **Một món (64c)** | Sụt giảm ($\theta=0 \to$ 1 món) | Một món: 8c → 64c → 256c (TPS / **Đơn New-Order 60s**) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **MySQL 8.4** | 1.416 | 1.387 | 1.392 | 1.252 | **426** | **↓ 3,3×** | 412 → 426 → 427 TPS (**12.359 → 12.756 → 12.771 đơn**) |
| **MongoDB (a)** | 1.884 | 1.880 | 1.867 | 1.698 | **673** | **↓ 2,8×** | 403 → 673 → 1.153 TPS (**11.906 → 16.385 → 15.096 đơn!**) |
| **TiDB 8.5** | 956 | 929 | 983 | 807 | **255** | **↓ 3,7×** | 262 → 255 → 260 TPS (**7.852 → 7.646 → 7.745 đơn**) |

**Chỉ số tranh chấp tại 64 client (Bảng 2.2.2 & `CONTENTION.md`):**
- **MySQL:** `abort = 0%`, `retry = 0%`, nhưng thời gian chờ khóa dòng (`Innodb_row_lock_time`) đạt `2,80 triệu ms` (**73%** tổng thời gian client `64 × 60s`) ngay tại $\theta=0$ và vọt lên `3,72 triệu ms` (**97%**) ở chế độ "một món" (`23` deadlock ở $\theta=0,9$).
- **MongoDB (a):** `75.207` lỗi `write_conflict` mỗi lượt 60s, tỉ lệ `retry = 40,4%`, `abort = 15,8%` (ở 256 client `abort` lên tới `36,0%`, tương đương **~72% yêu cầu `New-Order` thất bại**).
- **TiDB:** `abort = 0%`, `retry = 0%`, `22` deadlock ở $\theta=0,9$. Không có counter server đo thời gian chờ khóa, nhưng hành vi đi ngang tuyệt đối (`262 → 255 → 260 TPS`) cùng `p99` vọt từ `66 ms → 605 ms → 2.268 ms` nhất quán với cơ chế xếp hàng chờ khóa bi quan tại 1 Region nóng.

#### 4) Ba phát hiện sâu & Cơ chế giải thích (Cực kỳ đắt giá khi bảo vệ)
1. **Tại sao không có điểm gãy trong vùng $\theta \le 0,7$ và tại sao MySQL đã chờ khóa 73% ngay ở $\theta = 0$?**
   - Ở cấu hình 1 kho (`single-warehouse`), mọi giao dịch `New-Order` đều phải khóa và tăng bộ đếm mã đơn `d_next_o_id` trên chỉ **10 dòng `district`**. Khi mặt hàng được phân tán ($\theta \le 0,7$), tranh chấp nhẹ trên `stock` bị **che khuất** bởi điểm nóng thứ hai là 10 bộ đếm `district` (chờ khóa nền 73%) và giới hạn ghi đĩa. Chỉ khi tất cả 64 client đâm vào **1 dòng duy nhất** ("một món"), hàng chờ khóa trên dòng `stock` mới hoàn toàn tuần tự hóa hệ thống (`97%`), khiến TPS sụp `2,8–3,7×`.
2. **Bẫy "TPS ảo" trên MongoDB ở 256 client:**
   - Nhìn thoáng qua, MongoDB tăng từ `673` lên `1.153 TPS` khi tăng từ `64 → 256 client`. Nhưng khi tách loại giao dịch (Bảng C.1.4), **số đơn đặt hàng thành công thực tế lại GIẢM từ `16.385` xuống `15.096` đơn** (`72%` yêu cầu `New-Order` bị hủy sau 5 lần retry vì `write_conflict`), trong khi `Payment` (không đụng dòng tồn kho nóng) tranh thủ chạy vọt từ `23.977` lên `54.052` giao dịch! Bài học: **Không bao giờ đánh giá Flash-sale chỉ bằng TPS tổng mà không tách số đơn đặt hàng thành công và tỉ lệ hủy.**
3. **Tại sao `p99` của MongoDB (a) luôn dừng quanh hằng số `338–354 ms` ở 64 và 256 client?**
   - Tổng thời gian chờ của 5 lần retry backoff là $10 \times (1 + 2 + 4 + 8 + 16) = 310\text{ ms}$. Khi tỉ lệ retry cao ($\ge 25\%$, có trên `1%` yêu cầu phải chạy qua đủ các bậc retry), `p99` end-to-end (vốn tính cả backoff) bị ghìm đúng bằng `310 ms + thời gian thực thi ≈ 345 ms`. Phân nhóm dữ liệu thực đo xác nhận rõ: `retry < 1% → p99 = 11 ms`; `retry 1–10% → 67 ms`; `retry 10–25% → 114 ms`; `retry ≥ 25% → 345 ms`.

---

### 4.2. Thực nghiệm 2 (Mục 2.3) — Kiểm chứng không Oversell & Chịu lỗi (Fault Injection)

#### 1) Lý do thực hiện
Trong Flash-sale, một giải pháp chạy nhanh nhưng bán vượt tồn kho hoặc sinh đơn trùng khi mạng chập chờn là **vô nghĩa**. Nhóm kiểm chứng tính đúng đắn qua 3 góc độ từ nhẹ đến khắc nghiệt: (i) Nguy cơ mất cập nhật nếu lập trình sai (`p0`); (ii) Ứng dụng chết đột ngột hoặc mất phản hồi commit (`FaultyAdapter` + giết tiến trình `SIGKILL` thật kèm đối chứng âm); (iii) Khoảng hở nguyên tử khi bỏ giao dịch đa tài liệu (*MongoDB nhúng*).

#### 2) Thiết kế & Kết quả

**a) Kiểm chứng mất cập nhật với `p0` (Đọc rồi ghi đè không khóa, Bảng 2.3.1):**

| Hệ DBMS | Số lượt `p0` | Lượt `INVALID` | `write_conflict` / lượt | Deadlock (tổng) | Dòng vi phạm INV2 (tổng) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **MySQL 8.4** | 7 | **7/7** | 0 | 30 | **1.328** *(CONTENTION.md ghi 1.335 gồm 7 mục tổng hợp `doc_sql_check`)* |
| **TiDB 8.5** | 7 | **7/7** | 0 | 19 | **1.031** *(CONTENTION.md ghi 1.038 gồm 7 mục tổng hợp `doc_sql_check`)* |
| **MongoDB (a)** | 21 | **0/21** | 3.075–78.699 | 0 | **0** |

- **Điểm cần nhấn mạnh:** Trên MySQL/TiDB, `p0` **không làm âm kho (INV1 vẫn PASS)** ở các lượt tồn $10^9$, mà gây **mất cập nhật làm sai lệch sổ tồn kho (INV2 FAIL)** — tức bán nhiều hơn số lượng bị trừ trong kho! Trên MongoDB (a), cơ chế phát hiện xung đột ghi mức tài liệu của giao dịch snapshot WiredTiger đã tự động chặn Lost Update (bằng chứng gián tiếp: `74.055–78.699` lỗi `write_conflict`/lượt ở 64 client, ~34% retry).
- **Lượt tồn nhỏ có hết hàng thực (`1.000`/món, 8 client, "một món"):** Toàn bộ **27/27 lượt** của 3 phương pháp có bảo vệ (`p1`, `p2 N=9`, `p3`) trên cả 3 hệ đều phát sinh hết hàng thực tế và đều **`VALID`**.

**b) Tiêm lỗi xác định & Giết tiến trình thật (`scripts/fault_kill_cycles.py`, Bảng 2.3.2):**
- **Mô hình lỗi công bố:** Tiến trình ứng dụng chết (`SIGKILL`) hoặc mất kết nối trong lúc đang xử lý yêu cầu; DBMS và mạng giữa các nút vẫn sống. (Không mô phỏng DBMS chết/failover hay chia cắt mạng).
- **Tầng 1 — Tiêm lỗi xác định (`FaultyAdapter`):** Cả 3 hệ đều vượt qua **6/6 kịch bản** (`before_commit`, `crash_before_commit`, `after_commit` mất phản hồi cho cả New-Order & Payment, `fail_reads` lỗi đọc đối chiếu 2 lần, lỗi đọc đối chiếu vĩnh viễn → trả `unknown_commit`, hết hàng rồi mất phản hồi). Riêng MongoDB có thêm bài test thứ 7 xác nhận *MongoDB nhúng* (`crash_on_insert`) **vi phạm INV2 đúng như dự đoán**.
- **Tầng 2 & 3 — Giết tiến trình ngẫu nhiên + Đối chứng âm (`--idempotency-off`):** Vì cửa sổ nguy hiểm *"đã commit trên DB nhưng chưa kịp ghi ACK"* ngoài thực tế chỉ kéo dài vài mili-giây, thí nghiệm dùng `CommitWindowAdapter` chèn độ trễ nhân tạo ngay sau `COMMIT` (không đổi ngữ nghĩa giao dịch) để tăng xác suất `SIGKILL` đánh trúng cửa sổ này, đồng thời đo trực tiếp số lần đánh trúng bằng truy vấn đọc trước khi chạy lại:

| Hệ (Môi trường) | Chế độ | Yêu cầu | Lần giết | Trúng cửa sổ "commit, chưa ACK" | Đơn DB / đã ACK | Kết quả |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **TiDB (AWS, rf=3)** | Thường, tồn 30 (có hết hàng) | 6.000 | 92 | **76** | 119 / 119 | **`VALID`** |
| **TiDB (AWS, rf=3)** | Thường, tồn 2.000 (nhiều đơn) | 6.000 | 128 | **95** | 3.000 / 3.000 | **`VALID`** |
| **TiDB (AWS, rf=3)** | **Đối chứng âm** (`--idempotency-off`) | 6.000 | 129 | 107 | **3.051 / 3.000** | **`INVALID`** (51 đơn trùng, 56 payment trùng) |
| **MySQL (Docker, sơ bộ)** | Thường / Đối chứng âm | 1.500 | 28 / 32 | 20 / 27 | 112/112 vs **762/750** | `VALID` vs **`INVALID`** (12 đơn, 15 payment trùng) |
| **MongoDB (a) (Docker, sơ bộ)** | Thường / Đối chứng âm | 600 | 29 / 92 | 14 / 6 | 105/105 vs **211/209** | `VALID` vs **`INVALID`** (2 đơn, 4 payment trùng) |

- **Diễn giải thống kê chuẩn mực:** Với `0` vi phạm trong `76` và `95` lần đánh trúng cửa sổ commit trên TiDB, theo **Quy tắc ba (Rule of Three)** $p_{\text{upper}} \approx 3/n$, giới hạn trên của xác suất vi phạm ở độ tin cậy 95% là `3,9%` và `3,2%`. **Lưu ý quan trọng:** Thực nghiệm không "chứng minh toán học" mà **xác minh mã nguồn đã hiện thực hóa đúng thiết kế** (`UNIQUE(request_id)` + giao dịch nguyên tử + đối chiếu DB trước khi retry), còn **đối chứng âm** chứng minh bộ kiểm thử thực sự có khả năng bắt lỗi chứ không báo `PASS` giả.

**c) Đánh đổi của MongoDB nhúng (Thiết kế b, Mục 2.3.3):**
- Trong `_new_order_b()`, ứng dụng trừ tồn kho từng món bằng `updateOne` có điều kiện rồi mới chèn tài liệu `orders`. Nếu ứng dụng chết đúng giữa 2 bước (hoặc lỗi ghi đơn không xác định và không đọc lại được), dù có cơ chế cố gắng hoàn kho trong `except`, tiến trình đã chết bằng `SIGKILL` không thể chạy khối hoàn kho → **tồn kho bị trừ vĩnh viễn mà không có đơn hàng** (vi phạm INV2).

---

### 4.3. Thực nghiệm 3 (Mục 2.4) — Giảm nghẽn giao dịch mà vẫn bảo toàn tính đúng đắn

#### 1) Lý do thực hiện
Sau khi biết nghẽn đến từ 1 dòng tồn kho nóng (và bộ đếm mã đơn `d_next_o_id`), cần định lượng hiệu quả và **điểm đánh đổi** của từng lớp tối ưu: (i) Tối ưu mô hình dữ liệu (**Chia slot** `p2`); (ii) Khử nút thắt thứ cấp (**Cấp mã đơn theo lô** `B=50`); (iii) Kiểm soát tải đầu vào (**Điều tiết thích ứng** `p3` dưới tải vòng mở); và (iv) **Cơ chế đặc thù của từng DBMS** (`T4`).

#### 2) Kết quả & Phân tích cơ chế từng giải pháp

**a) Chia slot tồn kho (`p2`, $N \in \{1, 3, 9, 27\}$, 64 client, "một món", lô mã 50 — Bảng 2.4.1 & C.3.1):**

| Hệ DBMS | Trừ có điều kiện (`p1`, không lô) | `p2` $N=1$ (lô 50) | `p2` $N=3$ (lô 50) | `p2` $N=9$ (lô 50) | **`p2` $N=27$ (lô 50)** | **Hệ số tăng (TPS / Đơn đặt)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **MySQL 8.4** | 426 TPS (12.756 đơn) | 397 | 992 | 1.847 | **2.741 TPS (82.228 đơn)** | **6,4× / 6,4×** (`p99`: 474 → 487 ms) |
| **MongoDB (a)** | 673 TPS (16.385 đơn) | 808 | 1.603 | 2.854 | **3.955 TPS (118.443 đơn)** | **5,9× / 7,2×** (`p99`: 338 → 114 ms, abort 15,8% → 0,2%) |
| **TiDB 8.5** | 255 TPS (7.646 đơn) | 229 | 588 | 1.286 | **2.157 TPS (64.694 đơn)** | **8,5× / 8,5×** (`p99`: 605 → 161 ms) |

- **Tại sao hiệu quả đột phá?** Thay vì 64 client cùng tranh 1 khóa dòng / 1 tài liệu / 1 Region, tồn kho mặt hàng nóng được tách thành $N$ dòng độc lập trong bảng `stock_slot`. Mỗi giao dịch chọn ngẫu nhiên 1 slot và chỉ khóa đúng dòng slot đó (vẫn nằm trong cùng giao dịch ACID với ghi đơn → **100% `VALID`** cả 3 luật).
- **Đánh đổi:** Khi gần hết hàng, có thể xảy ra **phân mảnh cục bộ** (ví dụ tổng 27 slot còn 4 sản phẩm nhưng mỗi slot còn 1–2 sản phẩm → đơn mua 3 cái thử hết cả 27 slot vẫn báo hết hàng, dù không vi phạm 3 luật). Số lần thử slot (`slot_attempts_per_item`) cũng tăng khi các slot dần cạn.

**b) Phân tách biến độc lập: Cấp mã đơn theo lô (`order_id_batch = 50`, Bảng 2.4.2):**

| Hệ DBMS | $N=1$, một món (không lô → lô 50) | $N=9$, một món (không lô → lô 50) | $N=9$, $\theta=0,9$ (không lô → lô 50) |
| :--- | :---: | :---: | :---: |
| **MySQL 8.4** | 425 → 397 *(không giúp)* | 1.504 → **1.847** (**1,23×**) | 1.423 → **1.786** (**1,26×**) |
| **MongoDB (a)** | 668 → **808** *(+21%)* | 1.893 → **2.854** (**1,51×**) | 1.874 → **3.060** (**1,63×**) |
| **TiDB 8.5** | 246 → 229 *(không giúp)* | 958 → **1.286** (**1,34×**) | 912 → **2.276** (**2,50×**) |

- **Ý nghĩa lý thuyết (Nguyên lý Dịch chuyển nút cổ chai — Bottleneck Shifting):** Khi $N=1$, dòng `stock` là nút thắt chi phối tuyệt đối nên giảm tranh chấp trên `district.d_next_o_id` không giúp MySQL/TiDB. Nhưng ngay khi chia 9 slot giải tỏa được `stock`, **bộ đếm mã đơn lập tức lộ ra là nút thắt kế tiếp** — đặc biệt trên TiDB ở $\theta=0,9$, cấp mã theo lô giúp tăng vọt **2,50×**!
- **Đánh đổi:** Mã `o_id` đã lấy vào bộ đệm worker sẽ không trả lại nếu giao dịch hủy → mã đơn hàng có khoảng trống (*gap*, không liên tục như TPC-C chuẩn), nhưng không bao giờ trùng và vẫn giữ nguyên tính đúng đắn đối soát (`ol_o_id > 3000`).

**c) Tải vòng mở & Điều tiết thích ứng (`p3`) + Phân tích độ nhạy ngưỡng (Bảng 2.4.3 & 2.4.4):**
- **Tại sao phải dùng tải vòng mở (Open-loop) cho T3?** Trong tải vòng đóng (Closed-loop), khi DB chậm đi, các client tự động gửi chậm lại theo → không bao giờ tái hiện được tình huống quá tải thực sự (hiện tượng *Coordinated Omission*). Tải vòng mở (`ArrivalFeed`) bắn yêu cầu theo lịch cố định `50%, 80%, 100%, 120%` công suất đỉnh bất kể DB xử lý kịp hay không, có hàng đợi hữu hạn `64` yêu cầu/process (đầy thì từ chối ngay `busy`).
- **Luật điều khiển AIMD (`SharedThrottle`):** Mỗi giây, nếu `p99` độ trễ dịch vụ (chỉ tính thời gian chạy DB, không tính chờ hàng đợi để tránh tự khuếch đại) vượt ngưỡng `p99_limit_ms` (mặc định `500 ms`) hoặc `abort_pct > 10%` → giảm nửa giới hạn đồng thời $L \leftarrow \max(1, \lfloor L/2 \rfloor)$; ngược lại tăng tuyến tính $L \leftarrow \min(C, L + 1)$.
- **Kết quả trái ngược giữa MongoDB và MySQL tại ngưỡng mặc định `500 ms` (256 client, $\theta=0,9$, $N=9$, lô 50):**
  - **MongoDB:** Cả `p2` và `p3` đều đáp ứng trọn tải tới `3.700 req/s` (`0%` từ chối — tức chưa đưa MongoDB vào quá tải), nhưng `p3` cắt giảm mạnh độ trễ đuôi `p99` ở tải cao: từ **`315 → 96 ms`** ở `3.100/s` và **`327 → 67 ms`** ở `3.700/s`.
  - **MySQL:** Dưới `80%` (`≤ 1.450/s`) hai bên ngang nhau; nhưng từ `100%` (`1.800/s`) và `120%` (`2.200/s`), `p3` ở ngưỡng `500 ms` **sụt TPS nặng `-27%` đến `-46%`** (`1.798 → 1.303` và `2.055 → 1.100 TPS`), từ chối `26–49%` yêu cầu và đẩy `p99` lên **`4,8–5,0 giây`**!
- **Thí nghiệm kiểm chứng độ nhạy ngưỡng trên MySQL (`mysql-p3sens`, Bảng 2.4.4):**
  Khi nâng ngưỡng `p99` từ `500 ms` lên `1.000 ms` và `2.000 ms` (lặp lại `500 ms` đầu và cuối phiên để kiểm trôi):
  - Ở tải `1.800/s`: `p2` đạt `1.788 TPS (p99 555 ms)`; `p3 (500 ms)` tụt còn `1.399 / 1.383 TPS` (từ chối `21%`); nhưng `p3 (1.000 ms)` và `p3 (2.000 ms)` khôi phục hoàn toàn về **`1.800 / 1.799 TPS` (`p99 ~600 ms`, `0%` từ chối)**.
  - Ở tải `2.200/s`: `p2` đạt `2.041 TPS (p99 1.736 ms)`; `p3 (500 ms)` tụt còn `1.071 / 1.070 TPS` (từ chối `50,5%`); `p3 (2.000 ms)` khôi phục về **`2.034 TPS` (`p99 1.634 ms`, `5,9%` từ chối)**.
  - **Kết luận sâu sắc:** Sự sụt giảm trên MySQL là **hiệu ứng cấu hình ngưỡng thấp hơn `p99` tự nhiên của hệ thống** (`500 ms < 555 ms`), làm bộ điều khiển liên tục chia đôi $L$ xuống `1–2`, biến thời gian chờ khóa thành hàng đợi ứ đọng ở tầng ứng dụng. Tuy nhiên, ngay cả khi chỉnh ngưỡng phù hợp, `p3` vẫn **chưa cho thấy lợi ích rõ rệt hơn `p2`** trên MySQL trong dải tải đã đo.

**d) Cơ chế đặc thù từng DBMS (`T4`, 128 client, "một món" — Bảng 2.4.5 & C.3.3):**

| Hệ DBMS | Cơ chế đặc thù | TPS | Đơn `New-Order` (60s) | `Payment` (60s) | `p99` (ms) | Đánh giá & Đánh đổi |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **MySQL** | `legacy` (mốc `SELECT FOR UPDATE`) | 375 | 11.214 | 11.286 | 907 | Mốc đối chứng giữ khóa qua nhiều RTT |
| **MySQL** | **`Stored Procedure`** (1 `CALL`) | **633 (+69%)** | **18.962 (+69%)** | **19.033** | **563** | **Tăng thực chất cả TPS lẫn đơn đặt** nhờ bỏ RTT khi giữ khóa; đổi lại logic nghiệp vụ dính vào DB, khó bảo trì/versioning |
| **MySQL** | **`FOR UPDATE NOWAIT`** | **644 (+72%)** | **10.052 (-10%)** | **28.656** | **340** | **Bẫy TPS ảo!** `65%` New-Order bị hủy tức thì (`Error 3572`), phần TPS tăng hoàn toàn nhờ `Payment` |
| **MySQL** | Khóa theo thứ tự `i_id` (`--lock-order`) | 379 (+1%) | 11.345 | 11.392 | 904 | Không đổi ở "một món" (chỉ có 1 khóa), tác dụng thật là triệt tiêu deadlock ở đơn nhiều món |
| **MongoDB** | Thiết kế (a) — Giao dịch đa tài liệu | 845 | 16.446 | 34.261 | 341 | Bảo toàn đủ 3 luật nhưng chịu bão `write_conflict` (abort `26%`) |
| **MongoDB** | **Thiết kế (b) — Nhúng (bỏ đa txn)** | **8.354 (9,9×)** | **250.616 (15,2×)** | **250.627** | **30** | **Cận dưới** (CPU loadgen đạt 78%). Tốc độ cực đại nhưng **vi phạm INV2 nếu ứng dụng chết giữa trừ kho và ghi đơn** |
| **TiDB** | Chế độ **Bi quan (`pessimistic`)** | **250** | **7.486** | 7.533 | 1.045 | Xếp hàng ổn định, `0%` abort |
| **TiDB** | Chế độ **Lạc quan (`optimistic`)** | **22 (-91%)** | **63 (-99,2%)** | 1.217 | 3.790 | **Sụp đổ hoàn toàn** dưới tranh chấp cao (`46%` abort tổng, gần 100% New-Order xung đột ở pha Prewrite) |

---

### 4.4. Thực nghiệm 4 (Mục 2.5) — Mở rộng ngang TiDB, Đơn nhiều kho & Chi phí Replication

#### 1) Lý do thực hiện
NewSQL (TiDB) hứa hẹn mở rộng ngang bằng cách thêm nút lưu trữ TiKV. Thí nghiệm trả lời 4 câu hỏi thực dụng: *(i) Thêm TiKV từ 1 → 3 nút có tự cứu được Hot SKU không hay phải kết hợp chia slot? (ii) Khóa chính tự tăng hay `AUTO_RANDOM` mở rộng tốt hơn? (iii) Đơn nhiều kho (2–4 kho) có làm bùng phát chi phí 2PC liên phân vùng không? (iv) Bật sao chép chịu lỗi `rf=3` tốn bao nhiêu phần trăm thông lượng và nghẽn ở CPU hay đĩa?*

#### 2) Thiết kế kiểm soát biến chặt chẽ
- `W = 12`, `64 client`, giữ cố định **TiDB Server `c6i.4xlarge` (`16 vCPU`)** và **PD `c6i.large`** cho cả cụm 1 TiKV (`20 vCPU/44 GiB`) và 3 TiKV (`24 vCPU/60 GiB`, mỗi TiKV `m6i.large` `2 vCPU / 8 GiB`).
- Đặt vị trí Region & Leader **chủ động** bằng `SPLIT TABLE ... BY (...)` + PD HTTP API (`transfer-peer` / `transfer-leader`), tạm khóa scheduler tự động cân bằng/gộp Region, rồi **đọc lại `SHOW TABLE REGIONS` xác nhận** trước khi đo (sai lập tức đánh `INVALID placement_failed`).

#### 3) Kết quả & Phân tích cơ chế

**a) Ma trận 2×2: Số nút TiKV × Thiết kế tồn kho ($\theta=0,9$, 1 kho, 64 client, lô mã 50 — lặp qua 2 lần dựng cụm độc lập, Bảng 2.5.1 & C.4.1–C.4.2):**

| Thiết kế tồn kho | 1 TiKV (Lần dựng 1 / Lần dựng 2) | 3 TiKV (Lần dựng 1 / Lần dựng 2) | Hệ số tăng khi thêm nút (`3 ÷ 1` TiKV) | CPU từng TiKV (Lần dựng 1, trần `200%`/nút) |
| :--- | :---: | :---: | :---: | :--- |
| **Trừ có điều kiện (`p1`, $N=1$)** | 616 / 631 TPS | 751 / 812 TPS | **1,22× / 1,29×** | 1 TiKV: `165%` → 3 TiKV: **`66% / 123% / 63%`** *(lệch về 1 store, không store nào chạm trần!)* |
| **Chia slot (`p2`, $N=27$)** | 845 / 908 TPS | **2.121 / 2.397 TPS** | **2,51× / 2,64×** | 1 TiKV: **`200%`** *(136 Region trên 1 store)* → 3 TiKV: **`138% / 199% / 190%`** *(46/45/45 Region)* |
| **Hệ số tăng khi chia slot** | **1,37× / 1,44×** | **2,82× / 2,95×** | **Tương tác kết hợp: 3,44× / 3,80×** | TiDB Server mới dùng `844% / 1.600%` (không nghẽn SQL) |

- **Thông điệp cốt lõi (Hiệu ứng tương tác — Interaction Effect):**
  - Thêm 2 nút TiKV mà giữ nguyên 1 dòng tồn kho chỉ tăng **1,22–1,29×** (vì hàng chờ khóa vẫn bị khóa chặt trên 1 Region Leader, CPU các TiKV còn dư nhiều).
  - Chia 27 slot mà giữ nguyên 1 TiKV chỉ tăng **1,37–1,44×** (vì 136 Region vẫn dồn vào 1 nút TiKV duy nhất, CPU chạm trần `200%`).
  - **Kết hợp cả hai (chia slot + rải Region trên 3 TiKV)** tạo hiệu ứng tương tác bứt phá lên **`3,44–3,80×`**!
- **Kiểm chứng độ lặp lại giữa 2 lần dựng cụm:** 4/5 cấu hình ổn định tốt (A tải đều: `1,98× → 1,96×`; B: `1,22× → 1,29×`; `N=9`: `2,46× → 2,39×`; `N=27`: `2,51× → 2,64×`); riêng `N=3` dao động mạnh (`2,44× → 1,72×`) do biến thiên lớn giữa các lần lặp nên báo cáo trung thực ghi nhận khoảng dao động.

**b) Ảnh hưởng khóa chính `orders` (Nhóm D, $\theta=0$, 64 client, không lô mã — Bảng C.4.3):**
- Khóa ghép TPC-C gốc `(o_w_id, o_d_id, o_id)`: `1.136 → 2.250 TPS` (**`1,98×`**).
- Đổi sang `o_seq AUTO_INCREMENT` (+ UNIQUE phụ): `766 → 1.682 TPS` (**`2,20×`**).
- Đổi sang `o_seq AUTO_RANDOM` (+ UNIQUE phụ): `788 → 2.222 TPS` (**`2,82×`**).
- **Insight bảo vệ cực hay:** (1) Ở 1 TiKV, `AUTO_RANDOM` chỉ hơn `AUTO_INCREMENT` ~3% (nằm trong nhiễu), và cả hai đều thấp hơn khóa ghép TPC-C (`~770` vs `1.136`) vì tốn thêm chi phí ghi chỉ mục phụ UNIQUE `(o_w_id, o_d_id, o_id)`. (2) Giá trị thật của `AUTO_RANDOM` chỉ bộc lộ khi **mở rộng lên 3 TiKV** (`2,82×` so với `2,20×`) nhờ xóa điểm nóng chèn tuần tự ở Region cuối bảng!

**c) Đơn nhiều kho & Vị trí Leader (Nhóm E.a, 3 TiKV, $\theta=0$ — Bảng 2.5.2 & C.4.4):**
- Gom chung theo nhóm (`group`) đạt trung vị `2.022 TPS` (`1.664–2.158`) ở đơn 1 kho — cao hơn rõ rệt so với `spread` (`1.459`, `1.282–1.580`) nhưng khoảng `min–max` chồng với PD tự quyết (`1.569`, `1.343–1.829`).
- Khi đơn chạm `2` hoặc `3–4` kho, cả 3 cách đặt (`none`, `spread`, `group`) đều dao động quanh `1.455–1.746 TPS` với khoảng `min–max` chồng lấn nhau → **chưa quan sát được chi phí đơn nhiều kho vượt khỏi nhiễu trong 3 lần lặp**. Lý do kỹ thuật quan trọng: ngay cả đơn 1 kho của `New-Order` cũng ghi vào nhiều bảng (`stock`, `district`, `orders`, `new_order`, `order_line`) nên vốn đã chạm nhiều Region và đã đi qua 2PC chứ không phải giao dịch 1-Region thuần túy.

**d) Chi phí Replication (`rf=3` vs `rf=1`) với chu trình đảo thứ tự `rf=3 → rf=1 → rf=3` (Nhóm R & R2 — Bảng 2.5.3):**
- **Tại sao phải chạy thêm Nhóm R2 đảo thứ tự sau Nhóm R?** Ở Nhóm R, nhóm đo `rf=1` trước rồi nâng lên `rf=3`, thu được mức giảm `−33% đến −41%` ở mọi ô (kể cả B hot SKU `−33%`). Nhưng đo một chiều dễ lẫn với **trôi hiệu năng theo thời gian của cụm**. Nhóm R2 chạy đảo thứ tự **`rf=3 (pha 1) → rf=1 (pha 2) → rf=3 (pha 3)`** trong cùng 1 phiên, 1 dataset (`45 lượt VALID`):
  - **Điều R2 xác nhận (8/8 phép so sánh nhất quán):** Ở tải đều (A) và toàn bộ các cấu hình chia slot (`N=3, 9, 27`), `rf=3` luôn thấp hơn `rf=1` từ **`−25%` đến `−47%`** (ví dụ `N=9`: `1.280 → 2.391 → 1.365 TPS`, tức `−46% / −43%`).
  - **Điều R2 bác bỏ:** Ở cấu hình B (`p1` hot SKU, $\theta=0,9$), chênh lệch đảo chiều (`667 → 535 → 519 TPS`, tức `+25%` rồi `−3%`), do vị trí Region nóng thay đổi store sau mỗi lần đổi replica (CPU `tikv2` đổi `85% → 23% → 176%`). Nhờ chạy R2, nhóm **chủ động rút lại con số `−33%`** ở hot SKU của R và kết luận thận trọng rằng chưa đủ cơ sở kết luận ở cấu hình này!
- **Bằng chứng cơ chế (Prometheus + `iostat`):**
  - Thời gian **`raft commit_log`** tăng từ `3,50 ms` (`rf=1`) lên `4,87–5,62 ms` (`rf=3`, tức **`+39% đến +61%`**); `apply_log` tăng `0,36 → 0,45–0,65 ms`.
  - Đĩa dữ liệu EBS **không bão hòa**: `%util` chỉ `34–38%` (`rf=1`) và `39–48%` (`rf=3`), `w_await` chỉ `1,1–1,5 ms`.
  - Trong khi đó, **CPU cả 3 nút TiKV chạm trần `197% / 200% / 199%`** trên `200%` ở pha 3 tải đều!
  - **Kết luận cơ chế:** Mỗi thao tác ghi ở `rf=3` phải nhân ba công việc xử lý Raft/apply trên 3 peer → **nút thắt là CPU của TiKV (`2 vCPU/nút`), không phải ổ đĩa**.

---

### 4.5. Thực nghiệm 5 (Mục 2.6 & Phụ lục D) — Đổi lược đồ trực tuyến khi đang bán hàng

#### 1) Lý do thực hiện
Trong vận hành thực tế, đội ngũ thường phải thêm trường mới (ví dụ trường chiết khấu `ol_discount` và cờ trạng thái `ol_mig_state` lên bảng lớn nhất `order_line` có **`2.998.678` dòng** ở `W=10`) ngay khi đang bán hàng. Thí nghiệm tách bạch 2 giai đoạn có nút thắt hoàn toàn khác nhau:
- **Giai đoạn 1 (E1 — DDL cấu trúc):** Kiểm chứng tuyên bố "Online DDL không chặn" khi gặp 1 giao dịch đọc kéo dài `60 s` (mô phỏng truy vấn báo cáo chậm hoặc kết nối quên commit).
- **Giai đoạn 2 (E2 & E3 — Chuyển dữ liệu lịch sử *Data Migration*):** Áp dụng quy trình 2 phiên bản tương thích (**Expand → Migrate → Contract**), bổ sung giao dịch `"Xem đơn cũ"` chiếm tỉ lệ $q$ tổng tải, đối chiếu 3 chiến lược: **Eager** (chạy liên tục `sleep=0`), **Batch nền** (lô `1.000` hoặc `5.000` dòng theo tiền tố khóa chính, nghỉ `20 ms`), và **Lazy** (chuyển on-demand trên đường đọc kiểu *BullFrog* [8] ở tầng ứng dụng + quét nền chậm `sleep ≥ 50 ms`).
- **Môi trường & 6 điều kiện VALID:** **159/159 lượt `VALID`** trên 1 VM AWS `c6i.4xlarge` (Docker Compose giới hạn `8 vCPU / 16 GiB`, cache `3 GiB`, độ bền ngang nhau — ghi nhãn *sơ bộ*). Mỗi lượt kiểm đủ 3 luật tồn kho + bảo toàn chính xác số dòng `order_line` + `0` dòng `UNMIGRATED` + `0` dòng sai công thức `ol_discount`.

#### 2) Kết quả E1 — Bẫy Metadata Lock (DDL gốc tại `t=5s`, có/không đọc mở `60s`, Bảng D.1)

| Hệ DBMS | Kịch bản E1 | TPS trung vị | Đỉnh `p99` 1s (ms) | Thời gian DDL | **Đóng băng `0 TPS`** | Cơ chế bên trong |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **MySQL 8.4** | `ADD COLUMN INSTANT` (thường) | 1.420,2 | 713,7 | **0,05 s** | **0 s** | Chỉ sửa Data Dictionary |
| **MySQL 8.4** | `ADD COLUMN COPY` | 903,4 | **22.857,9** | 22,7 s | **21 s** | Chép lại ~3 triệu dòng, chặn ghi |
| **MySQL 8.4** | `ADD INDEX INPLACE` | 1.084,6 | 3.255,2 | 24,3 s | **1 s** | Dựng B+Tree tại chỗ |
| **MySQL 8.4** | **`mdl_freeze` (đọc 60s + `INSTANT`)** | **502,1 (-66,5%)** | **58.066,7** | 58,0 s | **57 s** | 1 đọc dài `SHARED_READ` → `ALTER` kẹt `EXCLUSIVE PENDING` → **chặn cứng 47–52 phiên sau!** |
| **MySQL 8.4** | **`mdl_timeout_retry` (`lock_wait_timeout=3`)** | **1.276,8 (2,54×)** | **3.208,6 (-18×)** | 29,5 s *(retry)* | **2 s (-28,5×)** | DDL tự rút sau 3s, thông luồng ngay cho Flash-sale |
| **MongoDB 8.0** | `createIndex` (thường) | 2.125,5 | 422,9 | 8,8 s | **0 s** | Không cần DDL thêm cột |
| **MongoDB 8.0** | **`createIndex` + đọc mở 60s** | **706,1 (-66,8%)** | 359,0 | 66,8 s | **0 s** | Không treo `0 TPS`, nhưng commit index chờ khóa ý định + ghim snapshot gây áp lực cache 3 GiB |
| **TiDB 8.5** | `ADD COLUMN` / `ADD INDEX` (thường) | 920,1 / 848,1 | 380 / 733 | 1,2 s / 41,9 s | **0 s** | Online DDL đa phiên bản |
| **TiDB 8.5** | **`mdl_long_txn` (đọc 60s + `ADD COLUMN`)** | **1.042,2** | **422,7** | 59,3 s | **0 s** | **Hệ duy nhất không chặn giao dịch mới & không tụt TPS!** |

> **Cảnh báo thống kê hay bị hỏi ở Bảng D.1:** Tại sao `p99` toàn pha của `mdl_freeze` chỉ là `350,8 ms` trông nhỏ hơn cả bình thường (`523,9 ms`)? **Giải thích:** Vì bảng bị treo cứng suốt `57 s`, số giao dịch bị tắc dồn vào đúng 1 đợt xả cuối pha (số mẫu ít hơn nhiều so với hàng chục nghìn giao dịch chạy trơn ở pha thường), nên `p99` gộp toàn pha bị che khuất! Do đó với kịch bản đóng băng bắt buộc phải nhìn **thời gian đóng băng (`57 s`)** và **đỉnh `p99` theo từng giây (`58.066,7 ms`)**.

#### 3) Kết quả E2 — So sánh 3 chiến lược ở Tải chuẩn (`64c, θ=0,5`) & Tải cao (`128c, θ=0,9`) tại $q=25\%$ (Bảng D.2 & D.3)

| Hệ DBMS | Chiến lược | Tải chuẩn: TPS (vs nền) / `p99` (× nền) / Hoàn tất | Tải cao Flash-sale: TPS (vs nền) / Đỉnh 1s `p99` / Hoàn tất | `read_clean` / `read_migrated` `p99` (tải chuẩn → tải cao) |
| :--- | :--- | :--- | :--- | :--- |
| **MySQL 8.4** | Nền (`none`) | 1.499,6 / 457,6 ms | 1.890,3 / — | — → 12,5 / — |
| | **Eager** | 704,9 (**-53,0%**) / 1,96× / **71,3 s** | 702,6 (**-62,8%**) / **22.201 ms** / **128,8 s** | 13,8 / — |
| | **Batch 5.000** | 1.104,8 (-26,3%) / 1,35× / 89,7 s | 1.472,4 (-22,1%) / 1.038 ms / 163,3 s | 15,3 / — |
| | **Batch 1.000** | **1.255,2 (-16,3%)** / **1,26×** / 106,5 s | **1.587,8 (-16,0%)** / **868,7 ms (-25,5×)** / 170,0 s | 15,4 / — |
| | **Lazy** | 1.069,8 (-28,7%) / 1,29× / 97,6 s | 1.288,0 (-31,9%) / 873,9 ms / 166,9 s | **16,5 / 575,0 ms (35×)** → **14,6 / 739,5 ms (51×)** |
| **MongoDB 8.0** | Nền (`none`) | 2.185,4 / 140,7 ms | 2.652,3 / — | 94,8 / — |
| | **Eager** | 2.053,0 (-6,1%) / 1,43× / **126,8 s** | 2.425,6 (-8,5%) / 487,9 ms / **138,3 s** | 158,4 / — |
| | **Batch 1.000** | **2.172,4 (-0,6%)** / 1,15× / 207,8 s | **2.478,6 (-6,5%)** / **448,8 ms** / 211,5 s | 107,7 / — |
| | **Lazy** | 1.755,2 (-19,7%) / **1,02×** / 202,0 s | 1.979,6 (-25,4%) / 502,4 ms / 203,1 s | 99,2 / 102,6 ms → 128,1 / 136,1 ms |
| **TiDB 8.5** | Nền (`none`) | 980,1 / 276,6 ms | 1.073,5 / — | 35,5 / — |
| | **Eager** | 568,5 (**-42,0%**) / 2,13× / **81,3 s** | 708,6 (-34,0%) / 2.027 ms / **85,3 s** | 60,0 / — |
| | **Batch 5.000** | 702,1 (-28,4%) / 1,83× / 117,4 s | 568,2 (**-47,1%**) / 2.109 ms / 127,1 s | 55,1 / — |
| | **Batch 1.000** | **895,0 (-8,7%)** / 1,23× / 133,8 s | **710,4 (-33,8%)** / **1.434 ms** / 131,6 s | 39,9 / — |
| | **Lazy** | 655,0 (-33,2%) / **1,13×** / 131,9 s | 567,8 (-47,1%) / 1.492 ms / 145,7 s | **39,0 / 226,9 ms (5,8×)** → **71,7 / 373,6 ms** |

- **Giải thích 3 quy luật kiến trúc:**
  1. **Tại sao Eager "giết" MySQL (`-53%` đến `-62,8%`) và TiDB (`-42%`) nhưng chỉ làm MongoDB giảm nhẹ (`-6,1%` đến `-8,5%`)?** Trên MySQL, Eager khóa ~300.000 dòng/giao dịch, làm ngập buffer pool `3 GiB` bằng trang bẩn và nghẽn redo/binlog; trên TiDB, Eager gây bão 2PC/Raft trên hàng vạn khóa. Ngược lại, MongoDB WiredTiger khóa từng tài liệu độc lập (vùng `ol_o_id <= 3000` hoàn toàn tách biệt với `stock` và đơn mới) và gom ghi qua *group commit* vào journal.
  2. **Tại sao Batch `1.000` (nghỉ `20 ms`) thắng toàn diện và vượt xa Batch `5.000`?** Lô nhỏ giữ phạm vi khóa hẹp và nhịp nghỉ `20 ms` đóng vai trò "van điều áp" nhường `fsync`/Raft cho Flash-sale; đặc biệt trên TiDB ở tải cao, lô `5.000` tạo xung đột 2PC quá lớn làm tụt `-47,1%` (cần lưu ý trung thực: ở tải cao trên TiDB và MongoDB, khoảng `min–max` của `Batch 1.000` có chồng một phần với `Eager`).
  3. **Bằng chứng vật lý của Lazy:** Biến 1 lệnh đọc MVCC siêu nhẹ (`16,5 ms`) thành `UPDATE + COMMIT (fsync)` đồng bộ làm chính lệnh đọc đó chậm lên **`575 ms` (35×)** ở tải chuẩn và **`739,5 ms` (51×)** ở tải cao trên MySQL!

#### 4) Kết quả E3 — Ảnh hưởng của tỉ lệ đọc đơn cũ $q \in \{5\%, 25\%, 50\%\}$ (Bảng D.4)
- **MySQL 8.4:**
  - **$q = 5\%$:** Chỉ `27.515` dòng (`0,92%`) bị chuyển on-demand. Trung vị của Lazy (`1.027,1 TPS`, `-18,6%`, `p99 = 603,8 ms`) nhỉnh hơn Batch 1.000 (`988,0 TPS`, `-21,7%`, `p99 = 644,7 ms`), **nhưng khoảng `min–max` chồng nhau** (`1.022–1.106` vs `980–1.041`) nên báo cáo kết luận thận trọng là *chưa phân biệt được*.
  - **$q = 25\%$ và $q = 50\%$:** Số dòng chuyển on-demand tăng gấp 5–10 lần (`141k` và `294k` dòng), biến nửa lưu lượng đọc thành `fsync` nhỏ lẻ → **Batch 1.000 thắng áp đảo**: `+17,3%` TPS tại $q=25\%$ và **`+33,3%` TPS** tại $q=50\%$ (`1.553,4` vs `1.165,4 TPS`).
- **MongoDB 8.0:** Batch 1.000 thắng về TPS ở **mọi mức $q$** (`+4,6%` ở $q=5\%$, `+23,8%` ở $q=25\%$, **`+58,2%`** ở $q=50\%$) vì `bulkWrite` nền quá nhẹ (`-0,6%` đến `-7,0%`), trong khi Lazy bị ghìm trần quanh `~1.755–1.789 TPS` do mỗi lượt on-demand phải chạy giao dịch `majority + j:true`. **Đánh đổi:** Nếu mục tiêu tối thượng là giữ `p99` toàn pha sát nền nhất, Lazy lại đạt `1,02×–1,06×` so với nền.

---

## 5. Phần IV — Ma trận đánh đổi, Giới hạn nghiên cứu & Liên hệ thực tiễn

### 5.1. Ma trận quyết định kiến trúc & Đánh đổi (Bảng 2.7.2)

| Kịch bản vận hành | Khuyến nghị kiến trúc | Cơ sở định lượng từ thực nghiệm | Đánh đổi bắt buộc chấp nhận |
| :--- | :--- | :--- | :--- |
| **Hot SKU yêu cầu đúng đắn tuyệt đối (không oversell, không lệch sổ)** | Cập nhật có điều kiện (`p1`) + **Chia slot (`p2`, $N=9..27$)** + **Cấp mã đơn theo lô (`B=50`)** + `UNIQUE(request_id)` trong cùng giao dịch ACID | Tăng **5,9–8,5× TPS** (**6,4–8,5× đơn đặt**), **100% VALID** cả 3 luật (gồm 27 lượt hết hàng thực & 76/95 lần kill trúng cửa sổ commit) | Phân mảnh tồn kho gần lúc hết hàng (có thể báo hết hàng cục bộ dù tổng slot còn ít); mã đơn hàng `o_id` có khoảng trống (*gap*) khi hủy giao dịch |
| **Ưu tiên tốc độ tối đa trên MongoDB** | Cân nhắc **MongoDB nhúng (Thiết kế b)** khi mọi thao tác cần nguyên tử nằm gọn trong 1 tài liệu hoặc đã xây dựng tầng đối soát/bù trừ kiểm chứng kỹ | Đạt **≥ 8.354 TPS** (gấp **9,9× TPS / 15,2× đơn đặt** so với giao dịch đa tài liệu, `p99 = 30 ms` vs `341 ms`) | Mất tính nguyên tử xuyên `stock` và `orders` → **vi phạm INV2 (mất tồn kho)** nếu ứng dụng chết giữa trừ kho và ghi đơn |
| **Điều tiết tải đầu vào khi quá tải** | Bật điều tiết thích ứng (`p3`) **chỉ sau khi hiệu chỉnh ngưỡng `p99` cao hơn độ trễ tự nhiên của từng DBMS** | Hạ `p99` MongoDB `327 → 67 ms` ở 256 client; nhưng trên MySQL ngưỡng `500 ms` quá thấp làm **sụt 22–48% TPS**, từ chối `21–51%` | Nếu đặt ngưỡng sai sẽ phản tác dụng (chuyển chờ khóa thành từ chối sớm và ứ hàng đợi ứng dụng); trên MySQL ngay cả ở ngưỡng cao vẫn chưa hơn `p2` |
| **Mở rộng ngang trên TiDB** | **Tối ưu mô hình dữ liệu trước** (chia slot + cấp mã theo lô + `AUTO_RANDOM`), **sau đó mới thêm nút TiKV** | Thêm 1→3 TiKV đơn lẻ chỉ tăng **1,22–1,29×**; kết hợp chia 27 slot đạt **3,44–3,80×**; `AUTO_RANDOM` đẩy hệ số từ `2,20×` lên `2,82×` | Bật chịu lỗi **`rf=3` tốn 25–47% TPS** ở tải ghi lan rộng trên nút `2 vCPU/TiKV` (giới hạn CPU Raft); đổi sang `o_seq` + UNIQUE phụ tốn thêm chi phí ghi chỉ mục |
| **Đổi lược đồ bảng lớn khi đang có tải** | **4 bước Expand → Migrate → Contract:** (1) Đặt `lock_wait_timeout = 3` + retry trên MySQL; (2) Dùng `INSTANT` / Online DDL; (3) Chuyển dữ liệu bằng **Batch `1.000` (nghỉ `20 ms`)**; (4) Đối soát & Thu gọn | Giảm đóng băng MDL MySQL **57 s → 2 s** (`28,5×`); Batch 1.000 dẫn đầu TPS cả 3 hệ ở $q \ge 25\%$ và cắt **25,5×** gai `p99` Eager trên MySQL (`22,2 s → 869 ms`) | Thời gian hoàn tất chuyển đổi nền lâu hơn Eager `1,3–1,6×` (`106–208 s` vs `71–127 s`); cần viết mã ứng dụng tương thích hai phiên bản lược đồ |

### 5.2. Bốn nhóm giới hạn nghiên cứu (Nêu chủ động để ghi điểm phản biện!)
1. **Phạm vi chưa khảo sát:**
   - Chưa đo tải vòng mở (T3) trên TiDB; chưa quét biên $q = 5\%, 50\%$ trên TiDB ở Mục 2.6.
   - Chưa tách riêng hiệu quả `Async Commit` / `1PC` trên TiDB; chưa đo chỉ số Raft chi tiết theo từng điểm đo; chưa ghi tọa độ Region nóng của cấu hình B ($\theta=0,9$).
   - Tiêm lỗi giết tiến trình trên MySQL/MongoDB và toàn bộ 159 lượt Đổi lược đồ (Mục 2.6) chạy trên 1 VM Docker (nhãn *sơ bộ*); **chưa mô phỏng sự cố nút DBMS chết (failover) hay chia cắt mạng**.
2. **Mức độ chắc chắn thống kê:**
   - Mỗi điểm cấu hình lặp `3` lần; các phân tích cơ chế (chờ khóa nền, Region nóng, CPU Raft) ở mức **bằng chứng nhất quán** chứ chưa phải chứng minh nhân quả tách từng yếu tố riêng rẽ (chưa đo trực tiếp `fsync` riêng hay `data_locks` theo bảng).
   - Ở TiDB, độ trôi tự nhiên giữa hai pha `rf=3` lên tới `−29% đến +10%`, và `N=3` lệch nhiều giữa 2 lần dựng cụm (`2,44×` vs `1,72×`).
3. **Thiên lệch cấu hình & hạ tầng:**
   - Trong ngân sách `24 vCPU`, TiDB Server giữ `16 vCPU` nên 3 TiKV chỉ còn `6 vCPU` (`2 vCPU/nút`) → so sánh tuyệt đối giữa 3 hệ và mức giảm `25–47%` của `rf=3` gắn chặt với cách chia tài nguyên này.
   - Lượt chính TiDB dùng `rf=1` để cô lập biến và công bằng với MySQL/MongoDB đơn bản sao, không đại diện độ bền production (`rf=3`).
   - Máy tải Python chạm `78%` CPU ở MongoDB nhúng `128 client` (`8.354 TPS` là cận dưới); ở tải vòng mở MongoDB chưa bị đẩy vào trạng thái quá tải (`> 4.000 req/s`).
   - Giữa các lượt lặp dùng `flashsale reset` thay vì khôi phục EBS snapshot lạnh (cache/file vật lý có thể lưu vết, được che bớt bằng 30s warmup).
4. **Giới hạn ngoại suy sang hệ thống sản xuất (Phụ lục E):**
   - Thực nghiệm gộp trừ kho + chốt đơn trong 1 giao dịch ngắn, chưa mô hình hóa quy trình *giữ hàng có thời hạn (TTL)* → *chờ cổng thanh toán bên thứ ba* → *hoàn tồn nếu quá hạn*.
   - Tắt hoàn toàn các lớp đệm ngoài DB (CDN, Redis/Tair, hàng đợi thông điệp) để cô lập tầng giao dịch CSDL bền vững.

### 5.3. Đối chiếu với kiến trúc Flash-sale thực tế (Mục 2.7.4 & Phụ lục E)
- **Shopify *[12]–[15]*:**
  - *Phân tách tồn kho trên MySQL ACID (2026):* Shopify bỏ Redis quay về dùng MySQL ACID cho giữ hàng (*inventory reservations*) bằng cách tách thành **pool tối đa 1.000 dòng / sản phẩm** kết hợp `SELECT ... FOR UPDATE SKIP LOCKED` và `READ COMMITTED`, cùng nguyên lý phá điểm nóng khóa dòng 97% như **chia slot** của nhóm. Điểm khác biệt cần nắm rõ: nhóm chia tĩnh $N \in \{1..27\}$ slot (mỗi slot chứa nhiều đơn vị) và chọn ngẫu nhiên, còn Shopify chia 1 dòng/đơn vị kèm `SKIP LOCKED` và nạp bù pool đồng bộ dưới khóa. Nhóm không đánh đồng `NOWAIT` với `SKIP LOCKED`, vì `NOWAIT` trên 1 dòng làm 65% `New-Order` hủy ngay, còn `SKIP LOCKED` bỏ qua dòng bận để lấy dòng rảnh khác trong pool.
  - *Kiểm thử tải cực đoan BFCM & Backpressure:* Giống phát hiện Mục 2.2 của nhóm (điểm gãy 2,8–3,7× chỉ lộ ở chế độ "một món"), Shopify xây dựng kịch bản riêng mô phỏng nhiều người tranh mua cùng 1 sản phẩm và đo cả **số lượt checkout thành công** bên cạnh QPS. Tuy nhiên Shopify đặt bộ điều tiết Nginx/Lua kèm hàng đợi công bằng theo thời gian đến ở tầng biên mạng, còn nhóm đo điều tiết theo `p99` ở tầng ứng dụng.
- **Shopee *[16]*:** Vận hành >20 cụm TiDB (>400 nút) cho các tải lớn cần mở rộng ngang và Online DDL, nhưng khi gộp 1.000 bảng MySQL sang TiDB phải tối ưu lại mô hình dữ liệu và truy vấn. Quy luật này khớp với ma trận 2×2 Mục 2.5 của nhóm: tối ưu mô hình dữ liệu trước khi thêm nút TiKV.
- **Alibaba Cloud (Tair/Redis + Hàng đợi bất đồng bộ) *[17]*:** Đạt `>100.000 QPS` nhờ trừ tồn bằng Lua script trong RAM và đẩy đơn qua hàng đợi, nhưng tính nguyên tử của Lua trong RAM không tự tạo giao dịch nguyên tử xuyên qua hàng đợi xuống CSDL đơn hàng nếu thiếu đối soát và phục hồi. Bản chất khoảng hở này trùng với đánh đổi của **MongoDB nhúng (Mục 2.3.3)**.

**Ba nguyên tắc thực tiễn rút ra từ Mục 2.7.4:**
1. **Tối ưu điểm nóng dữ liệu trước khi mở rộng phần cứng:** Phá tranh chấp trên bản ghi dùng chung mang lại hiệu quả lớn hơn thêm máy chủ đơn lẻ (Mục 2.4 và 2.5). Sau khi giải tỏa dòng tồn kho, cần theo dõi tiếp điểm nghẽn dịch chuyển sang bộ đếm mã đơn hoặc kết nối CSDL.
2. **Đánh giá hiệu năng gắn liền với kết quả nghiệp vụ:** TPS tổng tăng có thể che giấu việc đơn đặt hàng thành công giảm (MongoDB ở 256 client hoặc MySQL `NOWAIT`). Đo Flash-sale cần đồng thời xét TPS, số đơn thành công, độ trễ đuôi `p99`, tỉ lệ hủy và ba luật tồn kho.
3. **Bảo đảm tính đúng đắn theo ranh giới giao dịch:** Tính nguyên tử cục bộ (như `updateOne` trên 1 tài liệu hoặc Lua script trong RAM) không tự đảm bảo nhất quán toàn quy trình khi ứng dụng chết giữa chừng. Cần ràng buộc `UNIQUE(request_id)`, đọc đối chiếu trước khi thử lại và kiểm soát sổ tồn kho từ `order_line`.

**Quy trình 5 bước áp dụng tham khảo (Phụ lục E.4):**
1. *Khảo sát tải và tạo kịch bản cực đoan:* Đo cả tải phân tán lẫn kịch bản nhiều người mua cùng một sản phẩm (như BFCM của Shopify [13] và Mục 2.2).
2. *Đặt mốc đối chứng và tiêu chí đúng đắn:* Dùng cập nhật có điều kiện trong giao dịch ACID làm mốc, định nghĩa rõ các luật bất biến (mở rộng thêm giữ hàng TTL và hoàn tồn nếu có).
3. *Chẩn đoán và chọn lớp tối ưu:* Chia tồn kho, tách bộ đếm dùng chung, giám sát nút thắt kế tiếp; chỉ bật điều tiết khi hiệu chỉnh ngưỡng theo độ trễ nền và chỉ thêm nút lưu trữ khi có bằng chứng giới hạn tài nguyên.
4. *Đo lại toàn diện:* Đối chiếu TPS, số đơn thành công, `p99`, tỉ lệ lỗi và kết quả kiểm tra bất biến trước và sau tối ưu.
5. *Kiểm chứng trước sản xuất:* Bổ sung bài test cho pha hết hàng, giữ hàng TTL, thanh toán lỗi, thông điệp trùng, sự cố sập nút DBMS và failover.

---

## 6. Phần V — Ngân hàng 20 câu hỏi phản biện chuyên sâu & Chiến lược trả lời bảo vệ

> **Mẹo trình bày khi bảo vệ:** Khi bị hỏi xoáy vào điểm yếu hoặc con số lạ, luôn trả lời theo công thức **3 bước**: *(1) Khẳng định trực diện dữ kiện thực đo / cơ chế lý thuyết → (2) Dẫn chứng con số hoặc phép đo đối chứng cụ thể trong báo cáo/repo → (3) Thừa nhận trung thực giới hạn phạm vi nếu câu hỏi nằm ngoài mô hình đã đo*.

### Nhóm A — Phương pháp luận, Công bằng Hạ tầng & Kiểm soát Nhiễu

**Câu 1: Tại sao trong ngân sách 24 vCPU, MySQL và MongoDB có trọn 24 vCPU cho một tiến trình, còn TiDB phải chia 16 vCPU cho TiDB Server, 2 cho PD và chỉ còn 6 vCPU cho 3 TiKV? Như vậy so sánh TPS giữa 3 hệ ở Mục 2.2 và 2.4 có công bằng không?**
- **Trả lời chuẩn:** Đây là hệ quả tất yếu của **đánh đổi kiến trúc** khi cố định cùng một ngân sách tổng `24 vCPU / 60 GiB` (không tính máy tải). Ở đợt đo nền 2.1 (`12 vCPU`), khi TiDB Server chỉ có `4 vCPU`, nó chạm `96–100% CPU` ngay từ 32 client, làm nghẽn hoàn toàn tầng SQL trước khi chạm tới TiKV. Vì vậy nhóm bắt buộc phải cấp `16 vCPU` cho TiDB Server (để tầng SQL không bao giờ là nút thắt — thực đo chỉ dùng tối đa ~53% = `844%/1600%`) và `2 vCPU` cho PD. Điều này phản ánh đúng thực tế triển khai NewSQL: **bạn phải trả một phần "thuế ngân sách tài nguyên" cho tầng điều phối và SQL tách rời**. Đồng thời, nhóm đã công bố rất rõ ở Mục 2.7.3 rằng thứ hạng TPS tuyệt đối giữa 3 hệ phụ thuộc vào cách chia 24 vCPU này, nên trọng tâm của đề tài là **cơ chế gây nghẽn, độ nhạy theo tải và hệ số cải thiện nội bộ của từng hệ**, chứ không phải tuyên bố hệ nào "nhanh nhất tuyệt đối".

**Câu 2: Tại sao các lượt đo chính của TiDB lại chạy với `rf = 1` (1 bản sao) thay vì `rf = 3` như production? Có phải nhóm đang "thiên vị" TiDB không?**
- **Trả lời chuẩn:** Ngược lại, dùng `rf = 1` ở Mục 2.2 và 2.4 là để **cô lập biến và công bằng với MySQL 1 nút và MongoDB Replica Set 1 nút** (cả 3 hệ đều ghi bền 1 bản sao xuống đĩa EBS qua redo+binlog / journal / Raft log). Nếu để TiDB chạy `rf = 3` ngay từ đầu thì sẽ lẫn hai hiệu ứng khác nhau: (1) chi phí phân tán/tranh chấp của TiDB và (2) chi phí sao chép mạng 3 bản sao. Sau khi cô lập xong, nhóm đã **đo riêng và định lượng rất kỹ chi phí `rf = 3` so với `rf = 1` ở Mục 2.5.3 (Nhóm R và R2 đảo thứ tự)** và báo cáo thẳng khoản thuế chịu lỗi là **`−25% đến −47%` TPS** trên cấu hình `2 vCPU/TiKV`.

**Câu 3: Thí nghiệm Pilot Disk Sensitivity cho thấy nâng đĩa lên `10.000 IOPS` tăng TPS MySQL lên 2,1×. Vậy giữ `3.000 IOPS` có phải là nhóm chỉ đang đo tốc độ ổ đĩa EBS thay vì đo DBMS không?**
- **Trả lời chuẩn:** Đúng là ở tải cao `≥ 64 client` không chia slot hoặc ghi đồng bộ mạnh, đĩa `3.000 IOPS` là giới hạn chung, và nhóm **chủ động chứng minh điều đó bằng `iostat` + thí nghiệm Disk Sensitivity** thay vì giấu đi. Lý do kỹ thuật bắt buộc giữ `3.000 IOPS`: kiểm tra `aws ec2 describe-instance-types` cho thấy nút TiKV `c6i.large` chỉ duy trì bền vững `3.600 IOPS` cơ bản; nếu cấu hình `10.000 IOPS`, TiKV chỉ chạy được nhờ burst credit ~30 phút/ngày rồi bị AWS bóp lại → **kết quả các lượt đo sau không lặp lại được**. Hơn nữa, ở chế độ "một món" `64 client`, TPS MySQL sụp xuống `426 TPS` (thấp hơn rất nhiều mức `2.741 TPS` mà chính ổ `3.000 IOPS` đó đạt được khi chia `27 slot`!) → chứng tỏ **điểm nghẽn ở Hot SKU là chờ khóa dòng (`97%`), hoàn toàn không phải do đĩa `3.000 IOPS`!**

**Câu 4: Tại sao nhóm không khôi phục bằng EBS Snapshot giữa các lượt đo mà dùng `flashsale reset`? Liệu dữ liệu còn trong buffer pool/cache có làm sai lệch lượt sau không?**
- **Trả lời chuẩn:** Với gần `1.000` lượt chạy, việc tách volume – khôi phục EBS snapshot – đọc toàn bộ volume để tránh lazy-loading của AWS tốn rất nhiều giờ và khó tự động hóa ổn định. `flashsale reset` khôi phục chính xác trạng thái logic của toàn bộ 9 bảng và đối soát lại số dòng + tồn đầu trước mỗi lượt. Đúng là trạng thái ấm của buffer pool/file vật lý có thể lưu vết, nên nhóm đã: (1) **chạy `30 s` warmup riêng** trước mỗi lượt 60 s đo để mọi lượt đều đo ở trạng thái ấm ổn định (được kiểm tra bằng `warmup_analysis.py`, tỉ số ramp trung vị `~1,00`); (2) chạy **đo đảo thứ tự (ABA)** ở các thí nghiệm nhạy cảm với trôi hệ thống (MySQL `20 → 24 → 20 vCPU` và TiDB `rf=3 → rf=1 → rf=3`); và (3) ghi nhận rõ khác biệt này trong `docs/assumptions.md`.

**Câu 5: Trong repo có cảnh báo `WARMUP_MAY_BE_SHORT` (ví dụ `52/214` lượt TiDB). Tại sao nhóm vẫn giữ `30 s` warmup mà không kéo dài lên `60 s` hay `120 s`?**
- **Trả lời chuẩn:** Nhóm đã viết hẳn công cụ `scripts/warmup_analysis.py` để kiểm tra chuỗi `tps_per_second.csv` của từng giây thay vì chỉ nhìn cờ tự động. Kết quả cho thấy: (1) trên TiDB, trung vị tỉ số giữa 10 giây cuối warmup và pha đo là **`1,00–1,01`**, thậm chí 10 giây đầu warmup đã đạt `1,01`; 52 lượt nằm ngoài `[0,9; 1,1]` phân bố **hai chiều cân đối** (30 lượt cuối warmup cao hơn pha đo, 22 lượt thấp hơn) → đây là **dao động ngẫu nhiên** của cụm phân tán chứ không phải xu hướng đang tăng (chưa nóng máy); (2) trên MongoDB ở 2.1, WiredTiger checkpoint định kỳ mỗi ~60 s gây nhịp sụt ngắn nếu rơi đúng vào cửa sổ 10 s cuối warmup. Vì vậy kéo dài warmup không loại bỏ được dao động ngẫu nhiên/checkpoint này; nhóm giải quyết bằng cách dùng **trung vị kèm khoảng `min–max`** của 3 lần lặp.

**Câu 6: Nhóm phát hiện lỗi `nofile = 1.024` trên MongoDB và chạy lại 27 lượt ở `256 client`, tại sao không chạy lại toàn bộ các lượt `8–128 client`?**
- **Trả lời chuẩn:** Nhóm đã kiểm tra toàn bộ bộ đếm lỗi phía client của tất cả các lượt MongoDB trước khi sửa: trên **120 lượt ở mức `8, 32, 64, 128 client`**, tổng số lỗi `connection` và `timeout` đều bằng **đúng `0`**. Trái lại, trên **15 lượt vòng đóng ở `256 client`** trước khi sửa, xuất hiện tới **`8.597` lỗi `connection` và `15.016` lỗi `timeout`** (và sau khi nâng `nofile = 64.000`, lỗi giảm về đúng **`0`** và TPS tăng `+11%` đến `+46%`). Điều này cung cấp bằng chứng định lượng rõ ràng rằng chỉ mức `256 client` chạm trần file descriptor của `mongod`.

**Câu 7: Tại sao phép đo đầu tiên MySQL 24 vCPU lại chậm hơn 20 vCPU (`0,89–0,94×`) và tại sao nhóm lại bác bỏ kết quả đó?**
- **Trả lời chuẩn:** Phép đo ngày 22/11 vô tình thay đổi đồng thời **hai yếu tố** (24 vCPU dùng buffer pool `3 GiB` đo trước; 20 vCPU dùng buffer pool `1 GiB` đo sau trên cùng dataset). Để kiểm chứng xem thêm CPU có thật sự làm chậm MySQL hay không, nhóm đã chạy phép đo kiểm soát chuẩn khoa học **`20 → 24 → 20 vCPU`** (`mysql-ctl`, 45 lượt `VALID`) giữ cố định buffer pool `3 GiB` trong cùng một phiên. Kết quả 24 vs 20 vCPU chỉ lệch `−0,8% đến +2,2%` (nằm gọn trong độ trôi nội bộ `±1,5%`), vì MySQL thực tế chỉ tiêu thụ `1,1–2,0 vCPU` (nghẽn ở khóa và ghi đồng bộ). Kết quả cũ không tái hiện được nên nhóm chủ động loại bỏ khỏi bằng chứng mở rộng dọc — thể hiện kỷ luật loại trừ biến gây nhiễu.

---

### Nhóm B — Cơ chế Đồng thời, Hiệu năng & Tính Đúng đắn

**Câu 8: Tại sao ở chế độ "một món" từ 64 lên 256 client, TPS MongoDB tăng từ `673` lên `1.153`, vậy có thể nói MongoDB xử lý Flash-sale tốt hơn MySQL (`427 TPS`) ở 256 client không?**
- **Trả lời chuẩn:** **Không thể nhìn mỗi con số `1.153 TPS` để kết luận.** Khi bóc tách thành phần giao dịch (Bảng C.1.4), ở `256 client`, **số đơn `New-Order` thành công của MongoDB thực chất GIẢM từ `16.385` (64c) xuống `15.096` (256c)**, và có tới **~72% yêu cầu đặt hàng bị thất bại** (`abort` chung `36%`) sau 5 lần thử lại do bão `WriteConflict`. Phần TPS vọt lên đến từ `Payment` (`23.977 → 54.052` giao dịch) vì `Payment` không đụng vào dòng tồn kho nóng. Nếu so về số đơn đặt hàng thành công thì ở 256 client MongoDB (`15.096` đơn, tỉ lệ lỗi 72%) chỉ nhỉnh hơn MySQL (`12.771` đơn, **0% lỗi**) khoảng 18% nhưng đánh đổi trải nghiệm người dùng cực tệ (7/10 khách đặt hàng bị báo lỗi).

**Câu 9: Tại sao trên MySQL `p1` (trừ có điều kiện) ở `64 client`, thời gian chờ khóa lại đã lên tới `73%` ngay cả ở tải đều $\theta = 0$?**
- **Trả lời chuẩn:** Vì thí nghiệm 2.2 chạy ở cấu hình **1 kho (`single-warehouse`)**. Dù mặt hàng `stock` được trải đều trên `100.000` sản phẩm ($\theta=0$), mọi giao dịch `New-Order` của cả 64 client đều phải chạy `SELECT ... FOR UPDATE` và tăng bộ đếm mã đơn `d_next_o_id` chỉ trên **10 dòng `district`** của kho 1! Điểm nóng thứ cấp trên 10 dòng `district` này tạo ra nền chờ khóa `73%`, và bằng chứng gián tiếp chứng minh giả thuyết này nằm ngay ở Mục 2.4.2: khi tách khóa `stock` (9 slot) rồi bật **cấp mã đơn theo lô 50**, TPS tăng thêm ngay `1,23–2,50×` trên cả 3 hệ. (Nhóm cũng nêu trung thực rằng chưa tách riêng `data_locks` giữa bảng `district` và `stock`).

**Câu 10: Tại sao biến thể `p0` (đọc rồi ghi đè) bị `INVALID` trên MySQL và TiDB nhưng lại `VALID` 100% (`21/21` lượt) trên MongoDB giao dịch? Nếu vậy có thể viết code kiểu "đọc rồi ghi đè" trên MongoDB không?**
- **Trả lời chuẩn:**
  - *Nguyên nhân kỹ thuật:* Ở mức `REPEATABLE READ`, MySQL và TiDB Pessimistic thực hiện `SELECT` không khóa trên snapshot cũ rồi `UPDATE` ghi đè hằng số lên phiên bản mới nhất → gây **Lost Update** (`1.328` dòng lệch trên MySQL, `1.031` dòng trên TiDB). Ngược lại, giao dịch đa tài liệu của MongoDB dùng `readConcern: "snapshot"` trên WiredTiger áp dụng cơ chế phát hiện xung đột ghi mức tài liệu: nếu tài liệu đã bị giao dịch khác thay đổi kể từ khi mở snapshot, lệnh `update` của T2 lập tức bị hủy với lỗi `WriteConflict` (`74k–79k` lỗi/lượt) → chặn được Lost Update.
  - *Khuyến nghị thực tế:* **Tuyệt đối KHÔNG nên viết kiểu `p0` trên MongoDB**, vì (1) chỉ đúng khi bọc trong multi-document snapshot transaction (nếu bỏ transaction như thiết kế (b) thì vẫn mất cập nhật ngay!), và (2) vẫn gây bão `WriteConflict` cực nặng làm tụt hiệu năng; dùng cập nhật nguyên tử có điều kiện (`$gte` + `$inc`) luôn an toàn và rõ ràng hơn.

**Câu 11: Tại sao trong kiểm thử giết tiến trình (`fault_kill_cycles.py`), nhóm lại chèn thêm độ trễ nhân tạo `--post-commit-delay-ms`? Như vậy có làm sai lệch thực tế không?**
- **Trả lời chuẩn:** **Không làm sai lệch tính đúng đắn**, bởi hai lý do:
  1. Trong `CommitWindowAdapter` (`src/flashsale/faults.py`), `time.sleep()` đặt **sau khi `with self._inner.atomic():` đã hoàn tất `COMMIT` thành công**, nên hoàn toàn không thay đổi ngữ nghĩa giao dịch, khóa hay ghi đĩa của DBMS.
  2. Mục đích của thí nghiệm 2.3.2 là **kiểm thử chức năng (correctness testing)** chứ không phải đo hiệu năng. Ngoài thực tế, cửa sổ *"DB đã commit nhưng app chưa kịp ghi ACK"* chỉ rộng vài mili-giây; nếu không mở rộng cửa sổ này, 100 lần `SIGKILL` ngẫu nhiên có thể chỉ trúng `0–1` lần → kết quả `PASS` sẽ vô nghĩa! Nhờ kéo dài cửa sổ này, nhóm đã ép được **`76` và `95` lần đánh trúng trực tiếp cửa sổ nguy hiểm trên TiDB** (và **đối chứng âm** khi tắt idempotency lập tức sinh `51` đơn trùng và `56` payment trùng), chứng minh bộ kiểm thử thực sự có răng nanh.

**Câu 12: Nếu ứng dụng chết bằng `SIGKILL`, còn giả sử bản thân máy chủ DBMS chết đột ngột hoặc failover giữa chừng thì kết luận của nhóm còn đúng không?**
- **Trả lời chuẩn:** Nhóm **không tuyên bố kết luận cho sự cố DBMS chết/failover**, và đã công bố rõ ranh giới **Mô hình lỗi (Fault Model)** ở Mục 2.3.2 & 2.7.3: thí nghiệm chỉ bao phủ lỗi *tiến trình ứng dụng chết hoặc đứt kết nối*, trong khi DBMS vẫn sống. Tuy nhiên, về mặt lý thuyết kiến trúc: vì cả 3 hệ đều bật ghi bền đồng bộ (`flush=1, sync_binlog=1`; `{w:"majority", j:true}`; Raft sync + `rf=3` quorum), bất kỳ giao dịch nào đã trả `ACK` về ứng dụng đều đã nằm trên nhật ký bền vững để phục hồi sau crash; song việc kiểm chứng thực nghiệm kịch bản failover/chia cắt mạng (ví dụ dùng Jepsen/Chaos Mesh) là hướng mở rộng tiếp theo của đề tài.

---

### Nhóm C — Tối ưu Chia Slot, Điều tiết & Mở rộng ngang TiDB

**Câu 13: Kỹ thuật chia slot (`p2`) gặp vấn đề gì khi hàng sắp hết? Trong thực tế xử lý "hết hàng giả" (false out-of-stock) này thế nào?**
- **Trả lời chuẩn:** Đúng là đánh đổi lớn nhất của chia slot tĩnh là **phân mảnh tồn kho ở giai đoạn cuối Flash-sale**: giả sử mặt hàng còn tổng cộng 4 cái rải đều ở 4 slot (mỗi slot còn 1 cái), nhưng một khách đặt mua 2 cái trong cùng một dòng đơn — thuật toán thử hết cả $N$ slot đều không đủ `≥ 2` nên sẽ báo `out_of_stock` dù tổng kho vẫn đủ (không vi phạm 3 luật nhưng giảm tỉ lệ chốt đơn ở những giây cuối). Ngoài ra số lần thử slot tăng lên tuyến tính khi nhiều slot về 0.
- **Cách xử lý trong sản xuất:** (1) Gộp nhiều slot trong cùng 1 giao dịch khi chạm biên (fallback sang khóa nhiều dòng theo thứ tự `slot_id` tăng dần để tránh deadlock); (2) Chạy tiến trình nền **tái cân bằng / gom slot (slot compaction)** khi tổng tồn giảm xuống dưới ngưỡng; hoặc (3) Dùng thiết kế kiểu **Shopify** (1 dòng = 1 đơn vị trong pool + `SELECT ... FOR UPDATE SKIP LOCKED` + nạp bù pool từ sổ tổng).

**Câu 14: Ở Mục 2.4.3, `p3` (điều tiết thích ứng) làm giảm TPS MySQL tới 22–48%. Vậy tại sao không bỏ luôn điều tiết ở tầng ứng dụng?**
- **Trả lời chuẩn:** Thực nghiệm độ nhạy ngưỡng (Bảng 2.4.4) đã chứng minh rất rõ: mức sụt giảm `22–48%` **không phải lỗi bản chất của điều tiết**, mà do **ngưỡng `500 ms` theo đặc tả ban đầu thấp hơn độ trễ `p99` tự nhiên của chính MySQL** (`555 ms` ở tải 1.800 và `1.736 ms` ở tải 2.200). Khi ngưỡng thấp hơn độ trễ tự nhiên, thuật toán AIMD liên tục cắt đôi giới hạn đồng thời $L$ về `1–2`, tự bóp nghẽn hệ thống. Khi nới ngưỡng lên `1.000–2.000 ms`, hiệu năng khôi phục hoàn toàn ngang bằng `p2`. Ngược lại trên MongoDB (vốn có `p99` tự nhiên thấp hơn 500 ms), `p3` hạ được `p99` từ `327 → 67 ms` ở 256 client. Bài học rút ra là: **không bao giờ dùng một ngưỡng cứng cố định cho mọi DBMS; ngưỡng điều tiết phải được hiệu chỉnh dựa trên đường nền độ trễ của từng hệ thống, và nếu cần cắt tải công bằng khi quá tải cực đoan nên đặt hàng đợi ưu tiên ở tầng biên (như Nginx/Lua của Shopify)**.

**Câu 15: Trên MySQL (Bảng 2.4.5), `FOR UPDATE NOWAIT` tăng TPS tới `+72%` (`375 → 644`), cao hơn cả `Stored Procedure` (`+69%`). Tại sao nhóm lại không khuyến nghị `NOWAIT`?**
- **Trả lời chuẩn:** Đây là ví dụ kinh điển thứ hai về **bẫy TPS tổng**. Khi bóc tách giao dịch (Bảng C.3.3):
  - **`Stored Procedure`:** Tăng đều cả hai loại — `New-Order` tăng `+69%` (`11.214 → 18.962` đơn) và `Payment` tăng `+69%` (`11.286 → 19.033`). Đây là **tối ưu thật** nhờ rút ngắn thời gian giữ khóa dòng (bỏ RTT mạng).
  - **`NOWAIT`:** `New-Order` thực tế lại **GIẢM `-10%`** (`11.214 → 10.052` đơn) và **65% yêu cầu đặt hàng bị hủy tức thì với `Error 3572`**! TPS tổng nhảy lên `644` hoàn toàn do `Payment` vọt lên `28.656` giao dịch vì worker không còn ngồi chờ khóa cho `New-Order`. Do đó `NOWAIT` không hề giải quyết được nút thắt bán hàng trên 1 dòng tồn kho.

**Câu 16: Tại sao ở thí nghiệm đơn nhiều kho (Nhóm E.a, Mục 2.5.2), tăng từ 1 kho lên 3–4 kho lại không thấy chi phí 2PC tăng rõ rệt như lý thuyết dự đoán?**
- **Trả lời chuẩn:** Có 3 nguyên nhân kỹ thuật mà nhóm đã phân tích thẳng thắn ở Mục 2.5.2:
  1. **Đơn 1 kho thực tế đã là giao dịch đa Region (multi-Region):** Một giao dịch `New-Order` phải cập nhật/chèn vào tận 5 bảng (`stock`, `district`, `orders`, `new_order`, `order_line`), nên kể cả khi chỉ lấy hàng từ 1 kho, các khóa ghi vẫn nằm trên nhiều Region khác nhau và **đã phải đi qua giao thức 2PC rồi** (không kích hoạt được tối ưu 1PC). Do đó thí nghiệm thực chất đang so *"đa Region ít bảng/kho"* với *"đa Region nhiều kho hơn"*, chứ chưa so được *"1-Region thuần túy vs đa-Region"*.
  2. **Mạng nội bộ siêu thấp cùng 1 AZ (`us-east-1c`):** RTT giữa các nút chỉ `~0,14–0,15 ms` nên chi phí thêm 1–2 RPC sang nút TiKV khác quá nhỏ so với tổng độ trễ giao dịch (`~150–200 ms`).
  3. **Nhiễu tự nhiên của cụm TiDB:** Với 3 lần lặp, khoảng `min–max` giữa các cấu hình chồng lấn nhau (`1.343–1.829` vs `1.520–1.765` vs `1.351–1.789`), nên chi phí tăng thêm (nếu có) nhỏ hơn biên độ nhiễu.

**Câu 17: Tại sao ở Nhóm R2 (`rf=3 → rf=1 → rf=3`), cấu hình hot SKU không chia slot (B) lại không giảm ổn định như 4 cấu hình kia, thậm chí pha 1 `rf=3` (`667`) còn cao hơn `rf=1` (`535`)?**
- **Trả lời chuẩn:** Ở cấu hình B (`p1`, 1 dòng nóng, $\theta=0,9$), toàn bộ thông lượng phụ thuộc vào **duy nhất 1 Region nóng**. Khi đổi cấu hình `max-replicas` qua lại `3 → 1 → 3`, PD dịch chuyển Peer/Leader khiến Region nóng đó nằm ở những nút TiKV khác nhau với sự phân bố các Region nền khác nhau xung quanh nó (bằng chứng: CPU `tikv2` nhảy `85% → 23% → 176%` qua 3 pha!). Do không có nút TiKV nào bị bão hòa CPU ở cấu hình B (vì nút thắt chính là hàng chờ khóa nối tiếp trên 1 dòng), độ nhiễu do bố trí Region lớn hơn tác động của Raft. Ngược lại, ở tải đều (A) và chia slot (`N=3, 9, 27`), tải ghi phân tán đẩy CPU cả 3 TiKV lên sát trần `200%` ở `rf=3`, nên hiệu ứng thuế CPU của Raft lộ ra nhất quán tuyệt đối ở **8/8 phép so sánh (`−25% đến −47%`)**.

---

### Nhóm D — Đổi Lược đồ Trực tuyến (Online Schema Evolution — Mục 2.6 & Phụ lục D)

**Câu 18: MySQL 8.4 đã có `ALGORITHM=INSTANT` hoàn tất trong `0,05 s`, tại sao khi có 1 giao dịch đọc mở `60 s` nó lại làm treo cứng toàn bảng `order_line` suốt `57 s`?**
- **Trả lời chuẩn:** Đây là hiểu lầm rất phổ biến trong vận hành MySQL! `ALGORITHM=INSTANT` chỉ loại bỏ **chi phí chép lại dữ liệu vật lý** (so với `COPY` mất `22,7 s`), nhưng nó **KHÔNG bỏ qua Metadata Lock (MDL)**. Để thay đổi định nghĩa cột trong Data Dictionary một cách nhất quán, `ALTER TABLE` vẫn phải xin khóa `EXCLUSIVE MDL`.
  - Khi 1 truy vấn báo cáo (`BEGIN; SELECT ...`) đang cầm `SHARED_READ MDL (GRANTED)`, lệnh `ALTER` buộc phải đợi ở trạng thái `EXCLUSIVE (PENDING)`.
  - Theo quy tắc **chống đói khóa (anti-starvation)** của MySQL, một khi có yêu cầu `EXCLUSIVE MDL` đang đứng chờ trong hàng đợi, **tất cả mọi giao dịch `SHARED_READ` và `SHARED_WRITE` đến sau đều bị chặn phía sau nó** (nhóm đã chụp trực tiếp `performance_schema.metadata_locks` thấy `47–52` giao dịch Flash-sale bị treo `PENDING` suốt `57 s`).
  - Đặt `SET SESSION lock_wait_timeout = 3` kèm retry giúp lệnh `ALTER` tự thoát sau `3 s` (`Error 1205`) để xả hàng đợi giao dịch, cắt thời gian đóng băng từ `57 s` xuống còn **`2 s`** và tăng TPS cả pha lên `2,54×`.

**Câu 19: Bài báo BullFrog (SIGMOD 2021) cho rằng Lazy Migration hiệu quả hơn Eager/Batch, nhưng thực nghiệm E2/E3 của nhóm lại cho thấy Batch `1.000` thắng Lazy trên cả 3 hệ ở $q \ge 25\%$. Phải chăng kết quả của nhóm mâu thuẫn với BullFrog?**
- **Trả lời chuẩn:** **Không hề mâu thuẫn**, mà phản ánh chính xác hai yếu tố: **(1) tầng triển khai** và **(2) tỉ lệ truy cập dữ liệu cũ $q$**:
  1. Trong bài báo gốc, **BullFrog sửa trực tiếp nhân PostgreSQL** để chuyển đổi trên trang bộ nhớ (in-memory page transformation) mà không phát sinh thêm giao dịch `COMMIT/fsync` riêng cho từng bản ghi đọc. Còn đề tài của nhóm triển khai ở **tầng ứng dụng không sửa nhân DBMS** (thực tế vận hành của đa số kỹ sư), nên mỗi lần Lazy đụng bản ghi `UNMIGRATED` trên đường đọc phải chạy một lệnh **`UPDATE + COMMIT (fsync)` đồng bộ**. Bảng D.2–D.3 đo được bằng chứng trực tiếp: độ trễ đọc nhảy từ `16,5 ms` lên `575 ms` (35×) trên MySQL và `739,5 ms` (51×) ở tải cao!
  2. Khi **$q$ rất nhỏ (`q = 5%` trên MySQL)**, chỉ `0,92%` bảng bị chuyển on-demand nên trung vị của Lazy thực sự cao hơn Batch `1.000` (`1.027` vs `988 TPS`, `p99 = 603,8` vs `644,7 ms` — dù khoảng `min–max` chồng nhau). Nhưng khi $q$ tăng lên `25%–50%`, hàng trăm nghìn truy vấn đọc MVCC siêu nhẹ bị biến thành hàng trăm nghìn lần `fsync` lẻ, trong khi Batch `1.000` giữ nguyên tốc độ đọc MVCC và gom `1.000` dòng mới `fsync` 1 lần → Batch `1.000` vượt xa Lazy (`+33,3%` MySQL, `+58,2%` MongoDB ở $q=50\%$).

**Câu 20: Toàn bộ 159 lượt đo của Mục 2.6 chạy trên 1 VM Docker (`8 vCPU / 16 GiB`), khác với 839 lượt trên AWS đa VM (`24 vCPU / 60 GiB`) của Mục 2.2–2.5. Vậy các kết luận Mục 2.6 có đáng tin cậy không?**
- **Trả lời chuẩn:** Nhóm hoàn toàn minh bạch bằng cách **gắn nhãn *sơ bộ (1 VM Docker)*** và **không bao giờ trộn số TPS tuyệt đối của Mục 2.6 với Mục 2.2–2.5**. Tuy nhiên, các kết luận cơ chế và thứ hạng chiến lược của Mục 2.6 vẫn có giá trị kỹ thuật rất cao vì:
  1. Trên cùng 1 VM `c6i.4xlarge`, cả 3 hệ vẫn được **cố định tài nguyên ngang nhau** (`8 vCPU / 16 GiB`, bộ nhớ đệm `3 GiB`, độ bền ghi đĩa ngang nhau) và chỉ chạy **1 DBMS tại một thời điểm**.
  2. Toàn bộ **159/159 lượt đạt `VALID`** qua 6 điều kiện kiểm định nghiêm ngặt, lặp 3 lần độc lập.
  3. Các cơ chế cốt lõi phát hiện được — như **hàng đợi MDL trên MySQL** (chứng minh bằng `performance_schema.metadata_locks`), **Online DDL đa phiên bản không chặn của TiDB**, **áp lực ghim snapshot của MongoDB**, và **chi phí biến đọc thành ghi đồng bộ (`read_clean` vs `read_migrated`) của Lazy** — đều là đặc tính kiến trúc nội tại của từng DBMS, không phải sản phẩm phụ của Docker (dù trên cụm TiDB nhiều VM vật lý, chi phí mạng 2PC có thể làm chênh lệch giữa Batch `1.000` và Batch `5.000` rõ hơn nữa).

---

## 7. Phần VI — Giải đáp Trực diện Các Câu hỏi Phản biện Chính thức (Nhóm 11, Nhóm 18, Nhóm 1, Nhóm 19)

> **Lưu ý chiến thuật phòng bảo vệ:** Dưới đây là phân tích và kịch bản trả lời chi tiết cho **toàn bộ 4 nhóm phản biện chính thức**, được trích xuất đối chứng trực tiếp từ tệp dữ liệu thô `result.json` trong `results/official/2.2-aws/` và mã nguồn thực thi tại `src/flashsale/transactions/core.py`. Nguyên tắc trả lời: **Trả lời thẳng vào câu hỏi → Dẫn chứng số liệu gốc & cơ chế nội tại DBMS → Thừa nhận trung thực ranh giới thực nghiệm (nếu có) và nêu giải pháp kỹ thuật cho sản xuất**.

---

### 7.1. Phản biện Nhóm 11 (Chính): Lost Update khi tồn không âm & Sự trái ngược giữa TiDB và MongoDB

> **Câu hỏi Nhóm 11:** *Tại mục 2.3.1, nhóm cho biết đọc rồi ghi đè làm MySQL và TiDB mất cập nhật, nhưng luật tồn kho không âm vẫn đúng. Tuy nhiên, TiDB và MongoDB đều đọc theo snapshot, mà cùng một cách làm đó MongoDB lại không mất cập nhật. Vậy khi tồn kho chưa hề âm thì hệ thống có thực sự bán vượt không, và vì sao TiDB và MongoDB cho kết quả trái ngược?*

#### Phần 1: Khi tồn kho chưa hề âm, hệ thống CÓ thực sự bán vượt (oversell) không?
**Trả lời dứt khoát: CÓ — bán vượt cực kỳ nghiêm trọng!** Tồn kho cuối không âm chỉ là hệ quả giả tạo của dòng kiểm tra ở ứng dụng, hoàn toàn không có nghĩa là không bán vượt.

1. **Bằng chứng định lượng trực tiếp từ chính lượt tồn nhỏ `1.000` sản phẩm (`configs/correctness.toml`, `results/official/2.2-aws/`):**
   - **MySQL `p0` (`run_id = 6ec6f852...`):** `stock_initial = 1.000`, `stock_final = 0` (**Luật 1 `INV1` không âm kho vẫn PASS!**), **NHƯNG** tổng số lượng đã chốt bán trong `order_line` là **`7.629` sản phẩm** (`1.437` đơn hàng thành công) → `delta = -6.629`, tức **bán vượt tồn kho `6.629` sản phẩm (gấp `7,63×` lượng hàng thực có!)**.
   - **TiDB `p0` (`run_id = 1921d044...`):** `stock_initial = 1.000`, `stock_final = 0` (**`INV1` vẫn PASS!**), **NHƯNG** tổng số lượng đã chốt bán trong `order_line` là **`7.586` sản phẩm** (`1.423` đơn hàng thành công) → `delta = -6.586`, tức **bán vượt tồn kho `6.586` sản phẩm (gấp `7,59×` lượng hàng thực có!)**.
   - **MongoDB (a) `p0` (`5b384fae`, `81270fed`, `9114d137`):** `0` sai lệch ở cả 3 lần lặp, chỉ chốt `179–189` đơn (khớp tổng tồn `1.000`).

2. **Vì sao bán vượt tới `7,6×` mà `s_quantity` vẫn không bao giờ âm?**
   - Trong `take_stock()` (`src/flashsale/transactions/core.py`), biến thể `p0` chạy:
     ```python
     current = db.one("stock", key)["s_quantity"]   # đọc không khóa
     if current < quantity:
         raise DBError("out_of_stock")
     db.change("stock", key, set_values={"s_quantity": current - quantity})
     ```
   - Vì ứng dụng luôn kiểm tra `current >= quantity`, nên giá trị tuyệt đối `current - quantity` ghi xuống luôn $\ge 0$ (`s_quantity` không thể rơi xuống số âm). Nhưng khi 8 client cùng đọc thấy `current = 500`, mỗi người trừ 5 cái và lần lượt ghi đè `495` lên nhau, **cả 8 đơn (tổng 40 cái) đều được `COMMIT` thành công nhưng tồn kho chỉ giảm đúng 5 cái**!
   - **Ý nghĩa khoa học:** Đây chính là lý do cốt lõi trong thiết kế kiểm định của nhóm: **Luật 1 (`s_quantity >= 0`) hoàn toàn không đủ để phát hiện oversell; bắt buộc phải có Luật 2 (`INV2`: đối soát tổng bán trực tiếp từ bảng `order_line`)**.

#### Phần 2: Vì sao TiDB và MongoDB đều đọc theo Snapshot mà kết quả ở `p0` lại trái ngược?
Điểm mấu chốt nằm ở sự khác biệt về **cách thực thi mức cô lập Snapshot Isolation khi chuyển từ đọc sang ghi** giữa **TiDB chế độ Bi quan (mặc định)** và **MongoDB WiredTiger**:

| Khía cạnh | TiDB v8.5.7 — Chế độ `pessimistic` (mặc định, `REPEATABLE READ`) | MongoDB 8.0.20 — Giao dịch `readConcern: "snapshot"` (WiredTiger) |
| :--- | :--- | :--- |
| **Lệnh đọc đầu (`SELECT` / `findOne`)** | **Snapshot Read** tại `start_ts` (không đặt khóa) | **Snapshot Read** tại `read_timestamp` (không đặt khóa) |
| **Lệnh ghi kế tiếp (`UPDATE SET s_quantity = <hằng>`)** | Thực hiện **Current Read** (lấy khóa bi quan theo `for_update_ts` mới nhất) và **KHÔNG kiểm tra xem dòng đã thay đổi kể từ `start_ts` hay chưa** | Kiểm tra **First-Updater-Wins nghiêm ngặt so với `read_timestamp`**: nếu tài liệu đã bị giao dịch khác sửa/commit sau thời điểm mở snapshot của giao dịch hiện tại → **lập tức hủy giao dịch!** |
| **Lý do thiết kế của DBMS** | TiDB thiết kế chế độ `pessimistic` **cố tình tương thích ngữ nghĩa MySQL InnoDB** (vốn cho phép current read trên phiên bản mới nhất khi `UPDATE` mà không báo lỗi xung đột với `SELECT` trước đó) | WiredTiger áp dụng chuẩn **Snapshot Isolation kiểm tra xung đột ghi–ghi** cho Multi-document Transaction |
| **Hệ quả thực đo với `p0`** | T2 xếp hàng sau T1, lấy khóa rồi ghi đè giá trị hằng tính từ snapshot cũ → **Mất cập nhật (`7/7 INVALID`)** | T2 bị hủy ngay với **`WriteConflict (code 112)`** (`3.075–3.127` lỗi ở tồn `1.000`; `74k–79k` lỗi ở 64c) và đọc lại snapshot mới khi retry → **Không mất cập nhật (`0/21 INVALID`)** |

> **Ý bổ sung ăn điểm:** Nếu chuyển TiDB sang chế độ **Lạc quan (`tidb_txn_mode = 'optimistic'`)**, TiDB sẽ kiểm tra xung đột tại pha Prewrite so với `start_ts` giống Snapshot Isolation thuần túy và cũng chặn được Lost Update như MongoDB — **nhưng** như Bảng 2.4.5 đã đo, chế độ lạc quan trên TiDB sụp đổ hoàn toàn dưới Hot SKU (`250 → 22 TPS`, chỉ đặt được `63 đơn/60s`). Do đó trong mọi hệ thống sản xuất, **không bao giờ dựa vào cơ chế ngầm của mức cô lập để viết mẫu đọc–ghi đè `p0`**, mà phải luôn dùng cập nhật nguyên tử có điều kiện (`p1`).

---

### 7.2. Phản biện Nhóm 18 (Câu 1 & Câu 2): Điều tiết thích ứng trên MySQL & Mở rộng ngang TiDB

#### Câu 1 — Điều tiết thích ứng trên MySQL làm TPS giảm 48% và `p99` tăng mạnh (Bảng 2.4.4)

> **Câu hỏi Nhóm 18 (Câu 1):** *Về lý thuyết, điều tiết thích ứng được sử dụng để giảm quá tải. Tuy nhiên, tại Bảng 2.4.4, khi sử dụng điều tiết trên MySQL, thông lượng lại giảm tới 48% và p99 tăng mạnh. Liệu điều này cho thấy thuật toán điều tiết của nhóm chưa phù hợp với bài toán Flash-sale?*

**Trả lời theo 2 tầng rõ ràng (Tách biệt "lỗi tham số ngưỡng" khỏi "hạn chế thuật toán"):**

1. **Tầng 1 — Cú sụt 48% ở Bảng 2.4.4 là hệ quả của ngưỡng cứng `500 ms` thấp hơn độ trễ tự nhiên của MySQL, không phải lỗi nguyên lý điều tiết:**
   - Quan sát ngay trong Bảng 2.4.4: khi **không bật điều tiết (`p2`)**, `p99` tự nhiên của MySQL đã là **`555 ms`** ở tải `1.800 req/s` và **`1.736 ms`** ở tải `2.200 req/s`.
   - Việc giữ nguyên ngưỡng đặc tả `500 ms` khiến điều kiện kích hoạt (`p99 > 500 ms`) **luôn đúng mỗi giây**, ép bộ điều khiển AIMD liên tục chia đôi giới hạn đồng thời $L$ tụt xuống sàn **`min_limit = 1–2`** (trên `256` client). Hậu quả: MySQL bị bóp nghẹt còn 1–2 kết nối chạy dù hệ thống chưa sụp đổ, `21–51%` yêu cầu bị từ chối và các yêu cầu còn lại phải xếp hàng chờ dài trong hàng đợi ứng dụng (`p99` vọt lên `4,7–5,2 s`).
   - **Bằng chứng kiểm chứng độ nhạy (Bảng 2.4.4):** Chỉ cần nới ngưỡng lên `1.000–2.000 ms` (cao hơn `p99` nền của MySQL), TPS khôi phục hoàn toàn về **`1.800` và `2.034 TPS`** (ngang bằng `p2`), và ở tải `2.200 req/s` ngưỡng `2.000 ms`, `p99` thậm chí giảm nhẹ từ `1.736 → 1.634 ms`. Hơn nữa, **chính cùng thuật toán và mã nguồn đó trên MongoDB** (nơi `p99` tự nhiên `< 500 ms`) lại cắt giảm `p99` rất tốt từ `327 → 67 ms` ở 256 client!

2. **Tầng 2 — Thừa nhận thẳng 2 điểm thuật toán P3 hiện tại thực sự chưa tối ưu cho Flash-sale sản xuất:**
   - **Điểm 1:** Trên MySQL ở mức `N = 9` và `2.200 req/s`, MySQL **không bị sụp đổ thông lượng do tranh chấp (throughput collapse / thrashing)** — TPS vẫn giữ đỉnh `~2.041`. Về lý thuyết hàng đợi, điều tiết mức đồng thời chỉ tăng TPS khi hệ thống rơi vào vùng suy giảm ngược (*retrograde region*, như bão `WriteConflict` hoặc thrashing khóa); nếu không có thrashing thì ngay cả khi đặt ngưỡng `2.000 ms`, P3 chỉ ngang bằng P2 chứ không vượt P2.
   - **Điểm 2:** Thuật toán P3 theo đặc tả đề tài dùng **ngưỡng tĩnh cố định + luật cắt mạnh `limit // 2` + hàng đợi tầng ứng dụng** còn khá thô. Để phù hợp thực sự với Flash-sale sản xuất, cần cải tiến theo 2 hướng: (i) dùng **ngưỡng thích ứng theo đường nền độ trễ** (kiểu Little's Law / Vegas / CoDel thay vì một con số `500 ms` cứng cho mọi DBMS); và (ii) đặt cơ chế **cắt tải nhanh (load shedding) & hàng đợi ưu tiên ở tầng biên mạng** (tương tự Nginx/Lua của Shopify [14][15]) để từ chối tức thì thay vì giữ người dùng chờ 4–5 giây trong hàng đợi.

---

#### Câu 2 — Thêm `1 → 3` TiKV chỉ tăng `1,22–1,29×` ở tải tập trung

> **Câu hỏi Nhóm 18 (Câu 2):** *TiDB được thiết kế để mở rộng theo chiều ngang. Tuy nhiên, kết quả của nhóm cho thấy khi tăng từ một lên ba TiKV, thông lượng ở tải tập trung chỉ tăng 1,22–1,29 lần. Phải chăng khả năng mở rộng ngang của TiDB không thực sự hiệu quả đối với Flash-sale?*

**Trả lời sắc gọn bằng Ma trận 2×2 (Mục 2.5.1) và Định luật Amdahl:**

1. **Nếu giữ nguyên thiết kế 1 dòng tồn kho cho Hot SKU — ĐÚNG là mở rộng ngang không thể cứu được Flash-sale (với MỌI CSDL phân tán có ACID, không riêng TiDB):**
   - Trong kiến trúc Multi-Raft, một bản ghi `stock(w, i)` tại một thời điểm chỉ thuộc **đúng 1 Region** và mọi lệnh ghi phải đi qua **đúng 1 Raft Leader nằm trên duy nhất 1 nút TiKV**.
   - Bằng chứng CPU ở Hình 2.5.1b (`PLACEMENT-2x2.md`): ở cấu hình `3 TiKV + p1`, `tikv2` đạt `123%`, còn `tikv1` và `tikv3` chỉ dùng `66%` và `63%` (trần `200%`) — **không nút nào bão hòa CPU**, toàn bộ hệ thống bị chặn bởi hàng chờ khóa nối tiếp trên 1 dòng nóng. Thêm lên 10 hay 30 nút TiKV cũng chỉ gánh thêm phần tải phụ (`Payment`, các món nguội), không phá được nút thắt tuần tự này.

2. **Nhưng khi tối ưu mô hình dữ liệu ĐÚNG CÁCH, khả năng mở rộng ngang của TiDB lại CỰC KỲ HIỆU QUẢ cho Flash-sale:**
   - Xem trực tiếp Ma trận `2×2` qua **2 lần dựng cụm độc lập** (Bảng 2.5.1 & C.4.2):
     - Chỉ thêm `1 → 3 TiKV` (giữ `p1`): **`1,22×` (lần 1) và `1,29×` (lần 2)**.
     - Chỉ chia `27 slot` (giữ `1 TiKV`): **`1,37×` và `1,44×`** (vì 136 Region dồn lên 1 nút chạm trần `200% CPU`).
     - **Kết hợp chia `27 slot` + rải `136` Region (`46/45/45`) lên `3 TiKV`:** Hệ số mở rộng ngang riêng của việc thêm máy nhảy vọt từ `1,22–1,29×` lên **`2,51–2,64×`** (tiệm cận mức lý tưởng `3,0×`!), và **hiệu ứng tương tác tổng đạt `3,44–3,80×`** (`616 → 2.121` và `631 → 2.397 TPS`), đẩy CPU cả 3 TiKV lên cân bằng (`138% / 199% / 190%`).
   - Tương tự ở bảng `orders` (Bảng C.4.3): khử điểm nóng khóa cuối bảng bằng **`AUTO_RANDOM`** đẩy hệ số mở rộng `1 → 3 TiKV` từ `2,20×` (`AUTO_INCREMENT`) lên **`2,82×`**.

3. **Thông điệp chốt:** Khả năng mở rộng ngang của TiDB **không phải phép màu tự động phá điểm nóng đơn khóa**, mà là **hệ số nhân tài nguyên** chỉ kích hoạt sau khi tối ưu mô hình dữ liệu (chia slot, cấp mã theo lô, `AUTO_RANDOM`) — đồng thời phải tính trước khoản chi phí chịu lỗi **`25–47%` TPS** khi bật `rf = 3` trên cấu hình `2 vCPU/TiKV`.

---

### 7.3. Phản biện Nhóm 1 (Phụ): Pha hết hàng, 11.600 deadlock/phút của chia slot & Con số 9,9× của MongoDB nhúng

> **Nhận xét & Câu hỏi Nhóm 1:**
> - *Nhận xét:* Thực nghiệm lớn và kỹ (839 lượt đo trên AWS, có kiểm tính đúng sau mỗi lượt), nhưng kết luận đi xa hơn cái đã đo. Khuyến nghị cho flash sale mà chưa đo lúc hết hàng. Con số 9,9 lần được gán cho mô hình nhúng, trong khi phần lớn đến từ việc bỏ giao dịch.
> - *Câu hỏi:* 336 lượt đo tốc độ có chia slot đều chạy với kho $10^9$ món, nên chưa lần nào phải dò sang slot khác. Với kho 1.000 món, hàng hết ngay giây đầu, và sau đó chia slot lại chậm hơn trừ có điều kiện ở cả ba hệ; riêng MySQL còn khoảng 11.600 deadlock mỗi phút. Vậy khuyến nghị chia slot cho flash sale dựa trên pha nào?

> **Đánh giá:** Đây là câu hỏi phản biện **sắc bén nhất** vì Nhóm 1 đã đào sâu tận dữ liệu `result.json` của lượt `correctness`. Tuyệt đối không né tránh — hãy **cảm ơn, xác nhận chính xác số liệu, giải phẫu nguyên nhân gốc rễ (Root Cause) ở mức mã nguồn & cơ chế khóa InnoDB/TiKV, và phân tách rõ 3 pha của Flash-sale**!

#### Phần 1: Giải trình nhận xét về con số `9,9×` của "MongoDB nhúng"
- **Thừa nhận thẳng thắn:** Nhận xét của Nhóm 1 **hoàn toàn chính xác về mặt tách biến**. Trong báo cáo, cụm từ *"MongoDB nhúng"* là **tên gọi tắt cho Thiết kế (b)** — vốn gộp đồng thời hai thay đổi: **(1) nhúng mảng `order_lines` vào tài liệu `orders`** và **(2) bỏ giao dịch nhiều tài liệu** (dùng lệnh `updateOne` đơn tài liệu có điều kiện trên `stock` và `insert` độc lập trên `orders`). Nhóm **chưa chạy cấu hình đối chứng trung gian** (*nhúng `order_lines` nhưng vẫn bọc trong giao dịch đa tài liệu*).
- **Giải thích cơ chế:** Về bản chất, phần lớn mức tăng **`9,9×` TPS (`845 → 8.354`) và `15,2×` đơn đặt hàng (`16.446 → 250.616`)** thực sự đến từ việc **bỏ giao dịch đa tài liệu** (triệt tiêu hoàn toàn bão `WriteConflict` `26%` abort và chuỗi backoff `341 ms → 30 ms`). Việc nhúng `order_lines` vào `orders` là **điều kiện kiến trúc đi kèm bắt buộc** khi bỏ giao dịch đa tài liệu để giữ nguyên tính nguyên tử giữa phần đầu đơn `orders` và chi tiết `order_lines` (nếu tách 2 collection mà bỏ giao dịch thì sẽ sinh `orphan_order_line`). Đánh đổi trả giá ngay lập tức là **mất tính nguyên tử giữa `stock` và `orders`** (vi phạm INV2 khi ứng dụng chết giữa chừng, Mục 2.3.3). Nhóm ghi nhận và sẽ diễn đạt chính xác tuyệt đối là *"Thiết kế (b): nhúng đơn hàng kèm bỏ giao dịch đa tài liệu"*.

#### Phần 2: Xác nhận số liệu lượt tồn `1.000` & Giải phẫu nguyên nhân gốc của `~11.600` deadlock/phút trên MySQL (và `~6.700` trên TiDB)

Đối chiếu trực tiếp dữ liệu thô trong `results/official/2.2-aws/` cho các lượt `correctness` (`inventory = 1.000`, `8 client`, chế độ "một món", `p2` & `p3` dùng `N = 9`, `order_id_batch = 50`):

| Hệ DBMS | Cấu hình (`inventory = 1.000`) | Đơn thành công (Warmup / **Meas 60s**) | TPS pha đo *(toàn là `Payment`)* | Số `deadlock` trong 60s đo | `slot_attempts` / lần gọi |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **MySQL 8.4** | `p1` (1 dòng) | `178–187` / **`0`** | **552,0** | **`0`** | — |
| | `p2` (`N=9`, dò vòng tròn) | `182–191` / **`0`** | **402,5** | **`11.553–11.753`** | `7,91` *(bị ngắt sớm do deadlock)* |
| | `p3` (`N=9` + điều tiết) | `183–193` / **`0`** | **398,6** | **`2.445–2.689`** *(giảm 4,4×)* | `8,75` |
| **TiDB 8.5** | `p1` (1 dòng) | `176–187` / **`0`** | **353,1** | **`0`** | — |
| | `p2` (`N=9`, dò vòng tròn) | `180–193` / **`0`** | **49,1** | **`6.156–7.211`** | `7,21` |
| | `p3` (`N=9` + điều tiết) | `182–194` / **`0`** | **87,8** | **`843–922`** *(giảm 7,8×)* | `8,63` |
| **MongoDB (a)** | `p1` (1 dòng) | `178–186` / **`0`** | **458,3** | **`0`** *(3.203 `wc` ở `district`)* | — |
| | `p2` (`N=9`, dò vòng tròn) | `186–191` / **`0`** | **316,7** | **`0`** *(1 `wc`)* | `9,00` |

**Tại sao trong pha hậu hết hàng `p2` lại chậm hơn `p1` trên cả 3 hệ và bùng phát `11.600` deadlock/phút trên MySQL (`6.700` trên TiDB)?**
- **Đọc trực tiếp mã nguồn `take_stock()` (`src/flashsale/transactions/core.py`, dòng 133–142):**
  ```python
  first = ctx.rng.randrange(ctx.slots)
  for step in range(ctx.slots):
      slot = {"ss_w_id": w, "ss_i_id": item, "ss_slot": (first + step) % ctx.slots}
      if db.change("stock_slot", slot, ..., at_least={"ss_quantity": quantity}) == 1:
          return
  raise DBError("out_of_stock")
  ```
- **Cơ chế khóa gây Deadlock vòng tròn (Circular Wait Deadlock):**
  1. Ở các lượt `correctness` (`inventory = 1.000`), toàn bộ `1.000` sản phẩm **đã bán sạch ngay trong ~1 giây đầu của pha `warmup`** (`180–193` đơn đã hoàn tất trong warmup). Do đó toàn bộ **60 giây đo chính thức (`measurement`) có `new_order_success = 0`** — tức là 100% thời gian đo đang ở **pha hậu hết hàng (post-stockout)**!
  2. Trên **MySQL InnoDB** và **TiDB Pessimistic** ở mức cô lập **`REPEATABLE READ`**, khi chạy câu lệnh `UPDATE stock_slot SET ... WHERE ss_w_id=1 AND ss_i_id=X AND ss_slot=s AND ss_quantity >= q`, kể cả khi điều kiện `ss_quantity >= q` sai (`0 rows affected`), **DBMS vẫn đặt và GIỮ khóa độc quyền (`X`) trên dòng khóa chính `(1, X, s)` đó cho đến tận khi giao dịch `ROLLBACK`!**
  3. Vì 8 client chọn các điểm bắt đầu `first` ngẫu nhiên khác nhau và cùng dò **vòng tròn `(first + step) % 9`** qua cả 9 slot đang bằng `0` (ví dụ T1 khóa `2 → 3 → 4` và xin khóa `5`, trong khi T2 đang giữ `5 → 6 → 7` và xin khóa `2`), hệ thống rơi vào **chu trình chờ khóa kinh điển (Circular Wait)** → phát sinh `~11.600` deadlock/phút trên MySQL và `~6.700` deadlock/phút trên TiDB! *(Bằng chứng xác nhận kép ngay trong bảng trên: khi `p3` hạ mức đồng thời $L$, deadlock giảm mạnh `4,4–7,8×`; còn MongoDB WiredTiger không giữ khóa ghi khi `matched_count == 0` nên có **`0` deadlock** và chỉ chậm hơn `p1` từ `458 → 317 TPS` do phải gửi `9` vòng mạng thay vì `1` vòng mạng cho mỗi đơn bị từ chối!)*

#### Phần 3: Trả lời trực diện — Khuyến nghị chia slot dựa trên pha nào & Cách khắc phục cho sản xuất?
1. **Tách rõ 3 pha của một đợt Flash-sale:**
   - **Pha 1 — Pha bán hàng chính (*Main Selling Phase*, khi các slot còn hàng):** Đây là **pha tạo ra toàn bộ doanh thu và là pha mà 372 lượt đo tốc độ (`inventory = 10^9`) đại diện**. Trong pha này, gần như mọi yêu cầu trúng ngay slot đầu (`slot_attempts ≈ 1,0`), chia `27 slot + lô 50` nâng số đơn đặt hàng thành công lên **`6,4–8,5×`**. **Khuyến nghị chia slot của nhóm dựa trực tiếp trên Pha 1 này.**
   - **Pha 2 — Pha đuôi cạn kho (*Depletion Tail Phase*, vài % hàng cuối cùng):** Các slot cạn dần không đều → `slot_attempts` tăng dần từ `1 → N` và bắt đầu xuất hiện tranh chấp dò nhiều slot. Nhóm **thừa nhận thẳng thắn** đây là pha chuyển tiếp chưa được đo tách biệt thành một thí nghiệm riêng.
   - **Pha 3 — Pha hậu hết hàng (*Post-Stockout Phase*, tồn = 0):** Đây chính là 60 giây đo của lượt `correctness` mà Nhóm 1 chỉ ra. **Trong hệ thống sản xuất, không ai thiết kế để hàng chục nghìn yêu cầu sau khi đã hết hàng tiếp tục mở giao dịch SQL dò vòng tròn hết cả $N$ slot!**
2. **Hai bản vá kiến trúc đơn giản để loại bỏ hoàn toàn nhược điểm ở Pha 2 & Pha 3:**
   - **Triệt tiêu `100%` deadlock vòng tròn khi dò slot:** Thay vì dò vòng tròn `(first + step) % N` giữ khóa tích lũy trong `REPEATABLE READ`, chỉ thử ngẫu nhiên slot đầu `first`; nếu miss (`0 rows`), dò các slot dự phòng theo **thứ tự tăng dần cố định `ss_slot` (`0, 1, ..., N-1`)** (*monotonic lock ordering* — phá điều kiện chu trình chờ của Coffman → `0` deadlock!), hoặc chuyển giao dịch trừ slot sang `READ COMMITTED` (InnoDB nhả khóa ngay cho dòng không thỏa `WHERE`), hoặc dùng `SELECT ... FOR UPDATE SKIP LOCKED` kiểu Shopify.
   - **Chốt chặn nhanh Pha 3 (Post-stockout Fast-Fail):** Bật cờ `sold_out` ở tầng ứng dụng/cache (hoặc đọc nhanh không khóa 1 dòng/tổng trạng thái) ngay khi phát hiện toàn bộ slot bằng `0` để từ chối tức thì ở tầng biên mà không đẩy tải vô ích xuống vòng lặp $N$ câu lệnh SQL.

---

### 7.4. Phản biện Nhóm 19 (Phụ): Lượng hàng kẹt trong slot & Khả năng giữ mức tăng 5,9–8,5× khi tồn kho nhỏ

> **Câu hỏi Nhóm 19:** *Ở Mục 2.4, chia slot (`N = 27`) giúp thông lượng tăng 5,9–8,5 lần, nhưng nhóm cũng nêu rằng gần hết hàng có thể báo hết hàng dù tổng các slot vẫn đủ. Các lượt đo tốc độ dùng tồn $10^9$, còn lượt kiểm hết hàng chỉ dùng `N = 9`. Vậy nhóm có đo lượng hàng bị kẹt trong các slot không, và với tồn kho nhỏ như Flash-sale thực tế thì mức tăng này còn giữ được không?*

#### Phần 1: Nhóm có đo trực tiếp lượng hàng bị kẹt (*stranded inventory*) trong các slot không?
- **Thừa nhận thẳng thắn:** Trong mã nguồn kiểm định (`src/flashsale/validation/checks.py`), validator có cộng toàn bộ $\sum_{s=0}^{N-1} ss\_quantity_{\text{final}}(s)$ để đối soát chặt chẽ Luật 2 (`INV2`), đảm bảo không mất hay lệch 1 đơn vị nào. Tuy nhiên, khi lượt chạy đạt `VALID`, validator **chưa xuất riêng trường `stranded_stock = sum(slot_final)` ra tệp `result.json`** (chỉ in `stock_final` khi có vi phạm INV2).
- **Phân tích cận trên toán học & Bằng chứng gián tiếp từ dữ liệu thực đo `correctness` (`inventory = 1.000`, $N=9$):**
  - *Cận trên tức thời (khi 1 đơn mua số lượng $q$ lớn bị từ chối):* Nếu mỗi đơn mua $q \in \{1, \dots, q_{\max}\}$ (trong benchmark là `1..10`), một đơn mua $q$ cái sẽ bị báo `out_of_stock` cục bộ khi mọi slot đều còn $\le q - 1$ cái → tại thời điểm từ chối đơn lớn đó, tổng lượng hàng phân mảnh nằm rải rác trên $N$ slot tối đa là **$N \times (q - 1)$** (ví dụ $N=9, q=10 \Rightarrow \le 81$ cái; $N=27, q=10 \Rightarrow \le 243$ cái).
  - *Lượng hàng thực sự "kẹt chết" cuối đợt Flash-sale:* Nếu dòng khách tiếp tục có các **đơn mua nhỏ ($q = 1, 2, 3$)** — mà trong Flash-sale thực tế đa số nền tảng giới hạn **"mỗi tài khoản mua tối đa 1–2 sản phẩm"** ($q_{\max} = 1..2$) — thì:
    - Với $q = 1$: **lượng hàng kẹt bằng ĐÚNG `0`** (vì bất kỳ slot nào còn $\ge 1$ đều bán được ngay!).
    - Ngay cả trong benchmark của nhóm (`q ~ Uniform{1..10}`, trung bình `5,5` cái/đơn, có xác suất 10% đơn mua `q=1`), dữ liệu thực đo ở `correctness` (`inventory = 1.000`) cho thấy tổng số đơn chốt thành công của **`p2` (`N=9`) là `180–193` đơn (trung vị `183–187`)**, thậm chí **nhỉnh hơn nhẹ so với `p1` (`176–187` đơn, trung vị `180–184`)** — chứng tỏ các đơn nhỏ đã vét gần sạch phần lẻ trong cả 9 slot chứ không để kẹt lượng hàng lớn!

#### Phần 2: Với tồn kho nhỏ như Flash-sale thực tế, mức tăng `5,9–8,5×` của `N = 27` có còn giữ được không?
**Câu trả lời kỹ thuật chính xác: Phụ thuộc vào tỉ số tồn kho trên mỗi slot ($S / N$) so với kích thước mỗi đơn ($q_{\max}$)!**

1. **Khi nào mức tăng `5,9–8,5×` ĐƯỢC GIỮ GẦN TRỌN VẸN?**
   - Điều kiện là **$S / N \gg q_{\max}$**.
   - *Ví dụ thực tế:* Một đợt Flash-sale bán **`S = 10.000` sản phẩm** (giới hạn `1–2` cái/khách, $q_{\max} = 2$), chia **`N = 27` slot** → mỗi slot chứa **`~370` sản phẩm** (đủ phục vụ `~185–370` đơn/slot). Khi đó trong **`~95–98%` tổng lượng hàng bán ra**, tất cả 27 slot đều còn dồi dào, `slot_attempts ≈ 1,0`, nên **mức tăng `5,9–8,5×` được duy trì gần như trọn vẹn** trong suốt thời gian mở bán; chỉ vài phần trăm cuối cùng khi các slot chạm đáy mới phát sinh dò slot.
2. **Khi nào mức tăng `5,9–8,5×` KHÔNG GIỮ ĐƯỢC (và không nên dùng `N = 27`)?**
   - Nếu tồn kho rất nhỏ (ví dụ **$S = 100$ hoặc `1.000` sản phẩm** với đơn mua `1–10` cái), chia `N = 27` khiến mỗi slot chỉ còn `3–37` cái (chỉ `1–7` đơn/slot). Slot sẽ cạn rất nhanh và lệch nhau, đẩy hệ thống sớm rơi vào pha đuôi dò nhiều slot và tăng mạnh tỉ lệ phân mảnh cục bộ.
3. **Quy tắc chọn số slot $N$ & cơ chế chống kẹt cho thực tế sản xuất:**
   - **Chọn $N$ thích ứng theo $S$ và $q_{\max}$:** Thay vì cố định $N = 27$ cho mọi mặt hàng, đặt $N = \min\big(N_{\max},\, \max(1, \lfloor S / (k \cdot q_{\max}) \rfloor)\big)$ (với $k \approx 10..20$ đơn/slot). Với $S = 1.000$ và $q_{\max}=10$, chỉ nên chia $N = 3..9$ thay vì $27$.
   - **Xử lý pha đuôi (chống kẹt tuyệt đối):** Khi tổng tồn giảm dưới ngưỡng (ví dụ $< 5\% \cdot S$), chạy tác vụ **gom tồn về 1 slot cuối (slot compaction)** trong cùng giao dịch ACID, hoặc dùng cơ chế **pool 1 dòng/đơn vị + `FOR UPDATE SKIP LOCKED`** kiểu Shopify [12] để vừa chống kẹt 0%, vừa tránh dò vòng tròn khi hết hàng.

---

## 8. Phần VII — Kiến trúc mã nguồn, lược đồ dữ liệu và luồng vận hành dự án

Phần này giúp nắm chắc cách mã nguồn trong kho `cuongpluss11/DBMS` thực thi từng thí nghiệm, vị trí của từng hàm quan trọng và cách trả lời trực tiếp khi hội đồng yêu cầu mở mã nguồn đối chứng.

### 8.1. Sơ đồ luồng thực thi của bộ benchmark `flashsale`

```mermaid
flowchart TD
    CLI["cli.py (lenh flashsale load / run / reset / validate)"] --> RUN["benchmark/runner.py (da tien trinh, 30s warmup + 60s do)"]
    RUN --> GEN["workload/generator.py (Zipf theta, hoan vi theo seed, 1-4 kho)"]
    GEN --> FEED["Vong dong hoac ArrivalFeed vong mo (throttle.py)"]
    FEED --> THR["SharedThrottle AIMD (chi bat voi p3)"]
    THR --> RET["workload/retry.py (run_request: backoff 10..160ms + lookup commit mo ho)"]
    RET --> TXN["transactions/core.py (New-Order p0/p1/p2, Payment, old_order, design_b, SP)"]
    TXN --> ADP["adapters/sql.py (PyMySQL) / adapters/mongo.py (PyMongo)"]
    ADP --> DB["MySQL 8.4.8 / MongoDB 8.0.20 / TiDB v8.5.7"]
    DB --> VAL["validation/checks.py (INV1 + INV2 + INV3 + doc_reconciliation + migration_check)"]
```

### 8.2. Bản đồ giải mã từng tệp nguồn chính

| Tệp nguồn | Lớp / Hàm cốt lõi | Nhiệm vụ trong dự án | Khi nào hội đồng có thể hỏi tới |
| :--- | :--- | :--- | :--- |
| `src/flashsale/cli.py` | `load`, `run`, `reset`, `validate`, `smoke`, `doctor` | Giao diện dòng lệnh điều phối vòng đời một lượt đo từ nạp dữ liệu tới đối soát | Hỏi cách tái lập một điểm đo hoặc cách `flashsale reset` khôi phục trạng thái giữa 3 lần lặp |
| `src/flashsale/data/schema.py` | `TABLES`, `EXTRA_TABLES`, `ddl()` | Khai báo 9 bảng TPC-C, bảng phụ `stock_slot`, chỉ mục `UNIQUE(request_id)`, `AUTO_RANDOM` và tắt FK | Hỏi khóa chính từng bảng, lý do tắt FK hoặc cách tạo khóa `o_seq AUTO_RANDOM` ở Nhóm D |
| `src/flashsale/data/placement.py` | Tách Region và chuyển Leader qua PD API | Chạy `SPLIT TABLE ... BY (...)`, gọi PD HTTP API `transfer-peer` / `transfer-leader`, đối chiếu `SHOW TABLE REGIONS` | Hỏi cách đảm bảo 136 Region của `stock_slot` được rải đều `46/45/45` lên 3 TiKV ở Mục 2.5 |
| `src/flashsale/workload/generator.py` | Bộ sinh yêu cầu Zipf & định tuyến kho | Ánh xạ hạng Zipf qua hoán vị cố định theo seed, sinh `request_id = <run_id>-...` | Hỏi tại sao hoán vị mặt hàng theo seed (tránh gom món nóng liền kề ở đầu B+Tree/Region) |
| `src/flashsale/workload/retry.py` | `run_request()`, `MAX_RETRIES = 5` | Thử lại với backoff `10, 20, 40, 80, 160 ms`, chặn gửi lại mù khi `exc.ambiguous = True` bằng `lookup()` | Hỏi cách chống trùng đơn khi mất mạng ngay sau `COMMIT` và tại sao `p99` MongoDB dừng quanh `345 ms` |
| `src/flashsale/workload/throttle.py` | `SharedThrottle`, `next_limit()`, `ArrivalFeed` | Điều tiết AIMD theo `p99` dịch vụ (tách khỏi chờ hàng đợi) và bộ phát tải vòng mở chống *Coordinated Omission* | Hỏi vì sao `p3` tụt 22–48% trên MySQL ở ngưỡng `500 ms` và cấu trúc tải vòng mở khác vòng đóng chỗ nào |
| `src/flashsale/transactions/core.py` | `execute()`, `ensure_order_ids()`, `take_stock()`, `new_order()`, `new_order_b()`, `old_order()` | Hiện thực hóa đủ 4 phương pháp trừ kho (`p0`, `p1`, `p2`, `legacy`), cấp mã đơn theo lô, khóa tăng dần, `NOWAIT`, Stored Procedure và MongoDB nhúng | Hỏi cách chia slot dò vòng tròn gây 11.600 deadlock ở pha hết hàng, hoặc điểm hở nguyên tử của `new_order_b()` |
| `src/flashsale/faults.py` & `scripts/fault_kill_cycles.py` | `FaultyAdapter`, `CommitWindowAdapter` | Tiêm lỗi xác định trước/sau commit và chèn trễ sau `COMMIT` để `SIGKILL` đánh trúng cửa sổ "đã commit, chưa ACK" | Hỏi tại sao chèn `--post-commit-delay-ms` không đổi ngữ nghĩa ACID và vai trò của đối chứng âm `--idempotency-off` |
| `src/flashsale/validation/checks.py` | `check()`, `validate()` | Kiểm chứng 3 luật tồn kho (`nonnegative`, `reconciliation` từ `order_line`, `idempotency`), gọi `doc_reconciliation` kiểm chéo trực tiếp trên DB | Hỏi bằng cách nào đảm bảo validator Python không đếm thiếu đơn hoặc che giấu mất cập nhật |
| `src/flashsale/e1_ddl.py` & `src/flashsale/migration.py` | `execute_ddl_action()`, `run_long_read_txn()`, `migrate_background()`, `compute_discount()` | Chạy thí nghiệm E1 (MDL, `lock_wait_timeout = 3`), chuyển dữ liệu Eager/Batch/Lazy và kiểm tra 6 điều kiện chuyển đổi | Hỏi công thức `ol_discount`, cách Batch `1.000` quét tiền tố khóa chính và chụp `metadata_locks` |
| `scripts/verify_doc_numbers.py` | Trình kiểm chéo CSV/JSON với tài liệu | Đối chiếu tự động 285 ô số liệu giữa `docs/` và `results/official/` (kết quả 0 sai lệch) | Hỏi độ tin cậy và khả năng truy xuất nguồn gốc số liệu báo cáo |

### 8.3. Thiết kế lược đồ dữ liệu trên 3 DBMS

1. **Chín bảng TPC-C gốc (`TABLES` trong `src/flashsale/data/schema.py`):**
   - `warehouse(w_id)`, `item(i_id)`, `district(d_w_id, d_id)` (chứa bộ đếm `d_next_o_id`), `stock(s_w_id, s_i_id)` (100.000 dòng/kho), `customer(c_w_id, c_d_id, c_id)`.
   - Ba bảng ghi đơn: `orders(o_w_id, o_d_id, o_id)` kèm `UNIQUE(request_id)` và chỉ mục `ix_run_id`, `new_order(no_w_id, no_d_id, no_o_id)`, `order_line(ol_w_id, ol_d_id, ol_o_id, ol_number)` (`2.998.678` dòng nạp sẵn ở `W = 10`).
   - Bảng thanh toán: `history` kèm `UNIQUE(request_id)`.
   - Cả 3 hệ tắt `FOREIGN KEY` mặc định để tránh InnoDB đặt khóa chia sẻ `S-lock` lên dòng cha (`district`/`customer`) khi chèn đơn, giữ sân chơi đồng nhất với MongoDB. Khi chạy đối chứng âm `--idempotency-off`, `ddl()` hạ `UNIQUE KEY uq_request_id` xuống thành `KEY ix_request_id` thường.
2. **Bảng mở rộng `stock_slot` cho chia slot (`p2`):**
   - Khóa chính `(ss_w_id, ss_i_id, ss_slot)` chứa `ss_quantity`, `ss_ytd`, `ss_order_cnt`.
   - Được giữ trong `EXTRA_TABLES` (ngoài `TABLES`), chỉ tạo khi chạy `p2` và xóa sạch khi `reset`, giúp phép đếm 9 bảng của Mục 2.1 không bị ảnh hưởng.
3. **Khác biệt lược đồ riêng của TiDB và MongoDB:**
   - **TiDB:** Mọi bảng có khóa chính khai báo `CLUSTERED`; bảng `history` gắn `SHARD_ROW_ID_BITS = 4 PRE_SPLIT_REGIONS = 4` để rải ghi ngay từ đầu; Nhóm D (Mục 2.5) đổi khóa chính `orders` sang `o_seq AUTO_INCREMENT` hoặc `o_seq AUTO_RANDOM` kèm `UNIQUE KEY uq_order_key (o_w_id, o_d_id, o_id)`.
   - **MongoDB Thiết kế (a) vs (b):** Thiết kế (a) tách 9 collection giống 9 bảng SQL và chạy multi-document transaction (`readConcern: "snapshot"`, `writeConcern: {w: "majority", j: true}`). Thiết kế (b) bỏ multi-document transaction và nhúng mảng `order_lines` trực tiếp vào tài liệu `orders` (collection `order_line` giữ nguyên số dòng nạp ban đầu).
4. **Lược đồ đích của thí nghiệm Đổi lược đồ trực tuyến (Mục 2.6):**
   - Mở rộng bảng lớn nhất `order_line` (`2.998.678` dòng) thêm `ol_discount BIGINT NULL` và `ol_mig_state VARCHAR(16) NOT NULL DEFAULT 'UNMIGRATED'` (MongoDB không cần DDL, tài liệu cũ thiếu trường được hiểu là `UNMIGRATED`).
   - Phép biến đổi xác định, lũy đẳng: `ol_discount = floor(ol_quantity * i_price * r / 100)`, với `r = 10` khi `i_price >= 5000`, `r = 5` khi `2500 <= i_price < 5000`, còn lại `r = 0`.
   - Batch nền và Eager quét theo đúng tiền tố khóa chính `(ol_w_id, ol_d_id, ol_o_id <= 3000)` để không chạm vào vùng đơn mới (`ol_o_id > 3000`, vốn đã ghi sẵn `ol_discount` và `'MIGRATED'`).

### 8.4. Bốn đoạn mã hay bị hỏi sâu khi bảo vệ

1. **Chống trùng đơn sau commit mơ hồ (`src/flashsale/workload/retry.py`, hàm `run_request`):**
   - Khi bắt được `DBError` có cờ `exc.ambiguous = True` (ví dụ đứt kết nối ngay lúc `COMMIT`), biến `unresolved` chuyển thành `True`.
   - Trước mọi lần gửi lại, điều kiện `if not unresolved or lookup(db, req) is None:` ép chương trình phải đọc đối chiếu `request_id` trong `orders` (hoặc `history`) thành công. Nếu đơn đã nằm trong DB thì trả `success` ngay; nếu hết 5 lần thử lại vẫn không đọc xác minh được thì trả `unknown_commit` để đánh dấu `INVALID`, tuyệt đối không bỏ qua im lặng.
2. **Vì sao `ensure_order_ids()` chạy ngoài giao dịch chính (`src/flashsale/transactions/core.py`, dòng 71–98):**
   - Trong MySQL/TiDB, phát lệnh `BEGIN` khi đang nằm trong một giao dịch mở sẽ tự động `COMMIT` ngầm giao dịch trước đó. Vì vậy `execute()` gọi `ensure_order_ids()` (mở `db.atomic()` riêng, khóa `district`, tăng `d_next_o_id` thêm `50`, commit ngay) **trước** khi vào `with db.atomic():` của `new_order()`. Nếu giao dịch đặt hàng sau đó bị `ROLLBACK`, mã đã cấp trong bộ đệm worker không trả lại nên sinh khoảng trống mã (`gap`), nhưng không bao giờ trùng mã.
3. **Điểm hở nguyên tử của MongoDB nhúng (`src/flashsale/transactions/core.py`, hàm `_new_order_b`, dòng 203–246):**
   - Hàm chạy lần lượt: `take_counter` lấy `order_id` -> lặp `updateOne` trừ từng món trong `stock` -> `insert` tài liệu `orders` chứa mảng `order_lines` -> đặt `keep_stock = True`.
   - Nếu lỗi thông thường xảy ra trước khi chèn `orders`, khối `except BaseException:` cố gắng hoàn kho tối đa 3 lần cho các món trong danh sách `deducted`. Tuy nhiên khi tiến trình bị giết bằng `SIGKILL`, khối `except` không có cơ hội thực thi nên tồn kho bị mất vĩnh viễn dù không có đơn hàng (vi phạm INV2).
4. **Chống *Coordinated Omission* và tự khuếch đại trên `SharedThrottle` (`src/flashsale/workload/throttle.py`):**
   - `ArrivalFeed` phát yêu cầu theo mốc thời gian định lịch `arrival = start + count * interval` và lưu cặp `(req, arrival)` vào hàng đợi hữu hạn `queue.Queue(64)`. Độ trễ cuối cùng đo từ `arrival` nên tính đủ cả thời gian chờ hàng đợi.
   - Ngược lại, `SharedThrottle.observe(service_ms, aborted)` chỉ đưa **độ trễ dịch vụ của DB** (không tính chờ hàng đợi) vào biểu đồ 61 ô log (`1.2^i ms`) để quyết định tăng `+1` hay giảm `limit // 2`, tránh vòng lặp khuếch đại giả khi hàng đợi ứng dụng dài ra.

---

## 9. Phần VIII — Lộ trình ôn tập và danh mục kiểm tra trước giờ bảo vệ

### 9.1. Lộ trình học nhanh trong 3 vòng

1. **Vòng 1 (Hiểu khung lớn, ~30 phút):** Đọc Phần 1 (6 câu hỏi nghiên cứu), Bảng tổng hợp 2.5 (cơ chế phản ứng của 3 hệ), Phần 3.1–3.2 (5 tùy biến TPC-C và ngân sách AWS `24 vCPU / 60 GiB / 3 GiB cache / 3.000 IOPS`) và Phần 5.1–5.3 (ma trận đánh đổi và 3 nguyên tắc thực tiễn Mục 2.7.4).
2. **Vòng 2 (Nắm vững cơ chế và 5 cụm thực nghiệm, ~60 phút):** Học Phần 4.1–4.5 theo đúng mạch *hiện tượng -> con số -> cơ chế nội bộ -> đánh đổi* và đọc Phần 8.3–8.4 để mở được đúng tệp mã nguồn khi hội đồng hỏi.
3. **Vòng 3 (Luyện phản xạ phản biện và chạy thử demo, ~45 phút):** Đọc kỹ 4 câu phản biện chính thức ở Phần 7 (Nhóm 11, 18, 1, 19), lướt nhanh 20 câu ở Phần 6, rồi chạy nháp đúng 1 lần theo kịch bản tại [`docs/kich-ban-thuyet-trinh-va-demo.md`](kich-ban-thuyet-trinh-va-demo.md) (và tài liệu lệnh đầy đủ tại [`docs/demo.md`](demo.md)).

### 9.2. Danh mục tự kiểm tra trước khi bước vào phòng bảo vệ

- Nói trôi chảy trong 60 giây lý do tùy biến TPC-C và vì sao phải giữ đĩa `3.000 IOPS` cùng buffer pool `3 GiB`.
- Phân biệt rành mạch 3 "bẫy số liệu": (1) `INV1` không âm nhưng vẫn bán vượt gấp `7,6×` ở `p0`; (2) TPS tổng tăng ở MongoDB 256 client và MySQL `NOWAIT` trong khi số đơn thành công giảm; (3) `p99` gộp toàn pha che khuất treo `57 s` của MySQL `mdl_freeze`.
- Giải thích được bằng cơ chế vì sao `p0` lỗi trên MySQL/TiDB (`REPEATABLE READ` + current read) nhưng không lỗi trên MongoDB snapshot (`First-Updater-Wins`), vì sao chia slot gặp `11.600` deadlock/phút ở pha hậu hết hàng (dò vòng tròn trong `REPEATABLE READ`), và cách vá bằng khóa theo thứ tự tăng dần hoặc `READ COMMITTED` / `SKIP LOCKED`.
- Chủ động nêu rõ 4 nhóm giới hạn (Mục 5.2): nhãn *sơ bộ* 1 VM Docker của Mục 2.6, `rf = 1` ở lượt chính TiDB, cách chia `16 + 2 + 6 vCPU` trên TiDB, và mô hình lỗi chỉ dừng ở sập ứng dụng chưa gồm failover nút DBMS.
- Kiểm tra sẵn môi trường demo trên máy thuyết trình theo danh mục trong [`docs/kich-ban-thuyet-trinh-va-demo.md`](kich-ban-thuyet-trinh-va-demo.md).

---

## PHỤ LỤC NHANH — BẢN ĐỒ SỐ LIỆU "PHẢI NHỚ" TRONG PHÒNG BẢO VỆ

| Chủ đề | Con số vàng cần ghi nhớ |
| :--- | :--- |
| **Quy mô thực nghiệm** | **839 lượt AWS** (825 `VALID` + 14 `INVALID` đều là `p0`) + **159/159 lượt `VALID`** Mục 2.6 (Docker) + **152 lượt** Mục 2.1 + **285 ô đối soát `0` sai lệch** |
| **Ngân sách công bằng** | `24 vCPU / 60 GiB RAM`, cache **`3 GiB`**, EBS gp3 **`3.000 IOPS / 125 MB/s`**, ghi bền đầy đủ (`flush=1, sync_binlog=1` / `w:majority, j:true` / Raft sync) |
| **Chẩn đoán nghẽn (2.2)** | Chế độ "một món" (64c) sụt **2,8–3,7×** (MySQL `1.416→426`, Mongo `1.884→673`, TiDB `956→255`). MySQL chờ khóa **97%**; MongoDB **`75.207` `write_conflict`/lượt** (`40,4%` retry, `p99 ~345 ms`, ở 256c `72%` New-Order fail) |
| **Chống Oversell (2.3)** | `p0` mất cập nhật: MySQL **7/7 INVALID** (`1.328` dòng lệch), TiDB **7/7 INVALID** (`1.031` dòng lệch), MongoDB (a) **0/21 INVALID**. Hết hàng thực: **27/27 VALID**. Giết tiến trình TiDB: **0 vi phạm / 76 & 95 lần trúng cửa sổ commit** (Rule of Three ≤ `3,9% / 3,2%`); đối chứng âm sinh `51` đơn trùng |
| **Tối ưu giảm nghẽn (2.4)** | **27 slot + lô 50** tăng **5,9–8,5× TPS** (**6,4–8,5× đơn đặt**: MySQL `2.741`, Mongo `3.955`, TiDB `2.157`). Riêng **lô 50 ở `N=9`** tăng **1,2–2,5×**. Điều tiết `p3`: MongoDB hạ `p99` `327→67 ms`; MySQL ngưỡng `500 ms` giảm **22–48% TPS**, nới `1.000–2.000 ms` ngang `p2`. Cơ chế riêng: MySQL SP **`+69%`** cả đơn; NOWAIT `+72%` TPS nhưng **`−10%` đơn**; MongoDB nhúng **`8.354 TPS` (`9,9×` / `15,2×` đơn)** nhưng sai INV2 khi crash; TiDB lạc quan sụp **`250 → 22 TPS`** (chỉ `63` đơn) |
| **Mở rộng TiDB (2.5)** | `1 → 3` TiKV đơn lẻ: **`1,22–1,29×`**; kết hợp 27 slot: **`3,44–3,80×`**. `AUTO_RANDOM` đẩy mở rộng từ `2,20×` lên **`2,82×`**. **`rf=3` vs `rf=1`** (chu trình đảo thứ tự R2): giảm **`25–47%`** TPS tải ghi rộng (CPU TiKV chạm `200%`, đĩa `%util` chỉ `39–48%`, Raft `commit_log` tăng `+39%` đến `+61%`) |
| **Đổi lược đồ (2.6)** | MySQL `INSTANT` + đọc 60s → treo **`57 s`** (`47–52` phiên kẹt MDL); `lock_wait_timeout=3` giảm còn **`2 s`** (`28,5×`). TiDB **`0 s`** đóng băng (`1.042 TPS`). MongoDB `0 s` nhưng tụt **`66,8%`** TPS. **Batch `1.000`** thắng TPS cả 3 hệ ở $q=25\%$ (`−0,6%` Mongo, `−8,7%` TiDB, `−16,3%` MySQL) và cắt **`25,5×`** gai `p99` của Eager trên MySQL (`22,2 s → 869 ms`). Lazy làm đọc đơn cũ chậm **`35–51×`** trên MySQL (`16,5 → 575–739,5 ms`) |
