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

## 1. Tổng quan đề tài

Kho mã nguồn này lưu trữ bộ khung thực nghiệm khả lập lại (**reproducible benchmark suite**), kịch bản kiểm chứng giao diện và toàn bộ dữ liệu bằng chứng gốc cho báo cáo chính thức **Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB**. Kế thừa lược đồ 9 bảng/collection của chuẩn **TPC-C**, nhóm xây dựng kịch bản tải **Flash-sale tùy biến** (không phải phép đo chuẩn TPC-C chính thức) để đối chiếu ba kiến trúc cơ sở dữ liệu dưới cùng ngân sách phần cứng, cùng bộ nhớ đệm (`3 GiB`) và cùng mức ghi bền dữ liệu xuống ổ đĩa:
- **RDBMS truyền thống:** **MySQL InnoDB 8.4.8 LTS** (hệ đối chứng).
- **NoSQL hướng tài liệu:** **MongoDB Community 8.0.20** (*MongoDB giao dịch* dùng giao dịch nhiều tài liệu trên Replica Set và *MongoDB nhúng* dùng tài liệu đơn hàng nhúng).
- **NewSQL phân tán:** **TiDB / TiKV / PD v8.5.7 LTS** (kiến trúc phân tách SQL – lưu trữ phân tán Multi-Raft và giao dịch hai pha 2PC).

> **Quy mô bằng chứng thực nghiệm:** **839 lượt đo chính thức trên hạ tầng AWS đa máy ảo** (Mục 2.2–2.5, ngân sách `24 vCPU / 60 GiB RAM` mỗi hệ), **159 lượt đo `VALID` cho mở rộng đổi lược đồ** trên AWS Docker `c6i.4xlarge` (Mục 2.6 & Phụ lục D, nhãn *sơ bộ*) và **152 lượt đo nghiệm thu nền** (Mục 2.1 & Phụ lục C.1.1). Mọi con số trong báo cáo đều truy xuất trực tiếp về CSV/JSON trong [`results/official/`](results/official/) và được đối chiếu tự động qua [`scripts/verify_doc_numbers.py`](scripts/verify_doc_numbers.py) (**285 ô số liệu, 0 sai lệch**; xem [`results/official/VERIFY.md`](results/official/VERIFY.md)).

---

## 2. Tổng hợp kết quả, đánh đổi và liên hệ thực tiễn (Mục 2.7)

### 2.1. Tổng hợp trả lời các câu hỏi nghiên cứu (Bảng 2.7.1)

| Câu hỏi nghiên cứu | Kết quả thực nghiệm chính |
| :--- | :--- |
| **Nghẽn do đâu?** *(Mục 2.2)* | Nghẽn xuất phát trực tiếp từ **điểm nóng ghi** chứ không đơn thuần từ độ lệch Zipf `θ`: chế độ *"một món"* làm thông lượng ở `64 client` sụt **2,8–3,7 lần** trên cả ba hệ và tăng client từ `64` lên `256` không làm tăng đáng kể số đơn đặt hàng thành công (trên *MongoDB giao dịch*, `72%` yêu cầu `New-Order` ở `256 client` thất bại, phần TPS tăng chủ yếu từ `Payment`). Hai cơ chế đo trực tiếp là **chờ khóa dòng trên MySQL** (`97%` thời gian client) và **hủy rồi thử lại trên MongoDB** (`75.207` lỗi `write_conflict`/lượt, tỉ lệ retry `40,4%`); trên TiDB cơ chế được suy ra là xếp hàng ở Region nóng nhưng chưa đo trực tiếp thời gian chờ. |
| **Có bán vượt tồn kho không?** *(Mục 2.3)* | Trong **839 lượt đo chính thức trên AWS**, mọi phương pháp có bảo vệ (*trừ có điều kiện, chia slot, chia slot kèm điều tiết*) đều thỏa mãn cả ba luật (*không âm kho, khớp sổ, không trùng đơn*), bao gồm **27 lượt tồn nhỏ (`1.000`)** có phát sinh hết hàng thực tế (`8 client`, *"một món"*, đều `VALID`); **14 lượt `INVALID`** đều thuộc cách *đọc rồi ghi đè* (7 trên MySQL, 7 trên TiDB). *MongoDB giao dịch* không mất cập nhật ở 21 lượt *đọc rồi ghi đè* (bằng chứng gián tiếp qua `write_conflict`). Khi giết tiến trình ngẫu nhiên, TiDB không vi phạm ở **76 và 95 lần trúng cửa sổ commit**; MySQL và MongoDB mới đo sơ bộ trên Docker. *MongoDB nhúng* vi phạm luật khớp sổ nếu ứng dụng chết giữa bước trừ kho và ghi đơn. |
| **Cách nào giảm nghẽn mà vẫn đúng?** *(Mục 2.4)* | **Chia slot tồn kho (`27` slot) kèm cấp mã đơn theo lô (`50` mã)** là đòn bẩy hiệu quả nhất, tăng TPS **5,9–8,5×** (**đơn đặt thành công: 6,4–8,5×**) so với *trừ có điều kiện* (`64 client`, *"một món"*) và giữ trạng thái `VALID` trên mọi lượt đo. Khi đã chia `9` slot, **cấp mã đơn theo lô** tăng thêm **1,2–2,5×**, nhưng ở `N = 1` gần như không giúp MySQL và TiDB. Ngược lại, **điều tiết thích ứng** chưa cho thấy lợi ích tổng quát: trên MongoDB giảm `p99` rõ ở `256 client`, còn trên MySQL phụ thuộc ngưỡng và ở ngưỡng cao chỉ ngang *chia slot*. |
| **Khi nào chi phí vượt lợi ích?** *(Mục 2.4)* | Trên MySQL từ mức tải `≥ 100%` với ngưỡng đặc tả `500 ms`, điều tiết làm TPS giảm **22–48%** (từ chối `21–51%` yêu cầu) do từ chối quá sớm; khi nâng ngưỡng lên `1.000–2.000 ms` thì hiệu năng gần tương đương *chia slot*. Với cơ chế riêng từng hệ: trên MySQL, `Stored Procedure` tăng `69%` cả TPS lẫn đơn đặt, còn `NOWAIT` tăng `72%` TPS nhưng làm số đơn đặt thành công giảm `10%`; **MongoDB nhúng** đạt TPS gấp khoảng **9,9×** *MongoDB giao dịch* (**đơn đặt thành công gấp 15,2×**) nhưng đánh đổi tính đúng đắn do vi phạm luật khớp sổ khi chết giữa chừng. |
| **Thêm TiKV, replication giúp gì và tốn gì?** *(Mục 2.5)* | Với hot SKU, bổ sung từ `1` lên `3` TiKV đơn lẻ chỉ tăng **`1,22–1,29×`** (qua hai lần dựng cụm), nhưng khi kết hợp **chia slot tồn kho** đạt hiệu ứng tương tác **`3,44–3,80×`**. Nâng hệ số sao chép từ `rf = 1` lên `rf = 3` (chu trình đảo thứ tự `rf=3 → rf=1 → rf=3`) làm giảm **25–47% TPS** ở các tải ghi lan rộng trên cấu hình `2 vCPU/TiKV`, trong khi ở tải hot SKU (*trừ có điều kiện*) số liệu biến động lớn nên chưa đủ cơ sở kết luận. Với đơn nhiều kho (`2–4` kho), chưa quan sát được chi phí liên phân vùng vượt khỏi mức nhiễu trong 3 lần lặp. |
| **Đổi lược đồ khi đang bán thế nào ít chặn nhất?** *(Mục 2.6 & Phụ lục D)* | `ADD COLUMN INSTANT` trên MySQL không gây treo khi tải bình thường (`0 s`, `1.420,2 TPS`), nhưng **1 giao dịch đọc mở `60 s`** làm treo cứng **57 s**; đặt `lock_wait_timeout = 3` kèm retry giảm còn **2 s** (`1.276,8 TPS`). TiDB Online DDL không đóng băng (`0 s`); MongoDB không rơi về `0 TPS` nhưng giảm TPS khi giữ snapshot dài. Khi chuyển dữ liệu cũ ở `q = 25%`, **Batch lô `1.000`** giữ TPS cao nhất (trên TiDB và MongoDB ở tải cao, khoảng `min–max` chồng với `Eager`) và giảm **25,5×** gai `p99` của `Eager` trên MySQL; `Eager` xong nhanh nhất nhưng làm MySQL giảm `53,0%` TPS ở tải chuẩn (`62,8%` ở tải cao). Ở `q = 5%` trên MySQL, `Lazy` và `Batch 1.000` chưa phân biệt được (`1.022–1.106` so với `980–1.041 TPS`), còn từ `q ≥ 25%` `Batch 1.000` cao hơn rõ; trên MongoDB, `Batch 1.000` cao hơn ở mọi `q`. *(Số đo sơ bộ trên Docker).* |

### 2.2. Ma trận đánh đổi cho bài toán triển khai thực tế (Bảng 2.7.2 & Mục 2.7.4)

| Kịch bản vận hành | Khuyến nghị kiến trúc | Đánh đổi tương ứng |
| :--- | :--- | :--- |
| **Hot SKU yêu cầu đúng đắn tuyệt đối** | Áp dụng cập nhật có điều kiện kết hợp **chia slot tồn kho** và **cấp mã đơn theo lô** trong cùng giao dịch nguyên tử. | Phức tạp hơn khi gần hết hàng (cần tìm slot còn hàng). |
| **Ưu tiên tốc độ tối đa trên MongoDB** | Sử dụng **MongoDB nhúng**, bỏ giao dịch nhiều tài liệu. | Có nguy cơ lệch tồn kho/đơn hàng (vi phạm luật khớp sổ) nếu ứng dụng chết giữa bước trừ kho và ghi đơn. |
| **Mở rộng ngang TiDB** | Tối ưu mô hình dữ liệu (**chia slot kèm cấp mã theo lô**, `AUTO_RANDOM`) **trước**, sau đó mới bổ sung nút TiKV. | Cấu hình chịu lỗi `rf = 3` tiêu tốn khoảng `25–47%` thông lượng ghi ở cấu hình `2 vCPU/TiKV`. |
| **Đổi lược đồ bảng lớn khi đang có tải** | Thêm cột bằng cơ chế ít chặn nhất (`INSTANT` / Online DDL, kèm `lock_wait_timeout = 3` trên MySQL), sau đó chuyển dữ liệu cũ bằng **Batch lô `1.000`**. | Thời gian hoàn tất chuyển dữ liệu chậm hơn `Eager`, đổi lại ít làm sụt TPS và `p99` hơn. |

> **Liên hệ thực tiễn (Mục 2.7.4 & Phụ lục E):** Đối chiếu với các công bố kỹ thuật của **Shopify** (giữ hàng trên MySQL ACID, kiểm thử tải BFCM một sản phẩm nóng, điều tiết biên Nginx/Lua), **Shopee** (mở rộng cụm TiDB theo đặc trưng truy cập) và **Alibaba Cloud** (kiến trúc nhiều lớp Tair/Lua + hàng đợi bất đồng bộ) củng cố ba nguyên tắc: *(1) tối ưu điểm nóng dữ liệu trước khi mở rộng phần cứng, đồng thời theo dõi sự dịch chuyển nút thắt sang bộ đếm mã đơn*; *(2) đánh giá hiệu năng gắn liền với số đơn thành công và ba luật tồn kho thay vì chỉ nhìn TPS tổng*; *(3) bảo đảm tính nhất quán xuyên suốt ranh giới giao dịch khi có sự cố gián đoạn*.

---

## 3. Bản đồ Ánh xạ Từng Mục Báo cáo Cuối cùng ↔ Bằng chứng trong Repo

> **Lưu ý quy ước tên tệp lịch sử trong repo:** Trong quá trình phát triển theo đề cương ban đầu, các thư mục dữ liệu và tài liệu kỹ thuật dùng mã giai đoạn nội bộ (`2.1` → thiết lập nền; `2.2` → tranh chấp khóa & giảm nghẽn; `2.3` → mở rộng TiDB & replication; `2.4` → đổi lược đồ trực tuyến). Trong **Báo cáo cuối cùng (50 trang + Phụ lục A–E)**, các nội dung này được tách và đánh số chuẩn thành **Phần 1 (Mục 1.1–1.5)** và **Phần 2 (Mục 2.1–2.7)**. Bảng dưới đây ánh xạ chính xác từng mục của báo cáo cuối cùng về đúng đường dẫn trong repo:

| Mục trong Báo cáo cuối cùng & Phụ lục | Tài liệu phân tích & Kịch bản Demo | Mã nguồn & Script tái lập | Bằng chứng Dữ liệu gốc (`results/official/`) & Biểu đồ |
| :--- | :--- | :--- | :--- |
| **Phần 1 — Mục 1.1–1.5 & Phụ lục A, Phụ lục B** *(Kiến trúc NoSQL/NewSQL, cài đặt & minh họa vận hành MongoDB 8.0.20 / TiDB v8.5.7; Hình 1.4.1–1.4.2, Bảng 1.4–1.5, Phụ lục A.7–A.8 & B.7–B.8)* | [`docs/demo.md`](docs/demo.md) | [`scripts/demo/demo_mongo_1.4.js`](scripts/demo/demo_mongo_1.4.js)<br/>[`scripts/demo/demo_tidb_1.4.sql`](scripts/demo/demo_tidb_1.4.sql)<br/>[`docker/compose.mongo.yml`](docker/compose.mongo.yml)<br/>[`docker/compose.tidb.yml`](docker/compose.tidb.yml)<br/>[`docker/compose.mysql.yml`](docker/compose.mysql.yml) | 12 kịch bản kiểm chứng trực quan phiên bản, Replica Set / 5 nút TiDB, CRUD, cập nhật có điều kiện, giao dịch ACID (`COMMIT`/`ROLLBACK`), phân bố Region, khóa bi quan & Online DDL trên **Compass**, **MySQL Workbench** và **TiDB Dashboard**. |
| **Phần 2 — Mục 2.1 & Phụ lục C.1.1, C.7** *(Workload tùy biến TPC-C, 3 luật tồn kho, hạ tầng AWS `24 vCPU/60 GiB`, quy trình đo & `EXPLAIN`; Bảng 2.1.1a–b, 2.1.3 & Hình C.7.1)* | [`docs/acceptance-2.1.md`](docs/acceptance-2.1.md)<br/>[`docs/experiment-2.1.md`](docs/experiment-2.1.md)<br/>[`docs/pilot-aws-vs-docker.md`](docs/pilot-aws-vs-docker.md)<br/>[`docs/pilot-disk-sensitivity.md`](docs/pilot-disk-sensitivity.md) | [`src/flashsale/workload/`](src/flashsale/workload/)<br/>[`src/flashsale/validation/`](src/flashsale/validation/)<br/>[`infra/aws/`](infra/aws/)<br/>[`scripts/run-matrix-2.1.sh`](scripts/run-matrix-2.1.sh)<br/>[`scripts/warmup_analysis.py`](scripts/warmup_analysis.py) | • Mốc nền `12 vCPU` (C.1.1): [`results/official/2.1-aws/INDEX.csv`](results/official/2.1-aws/INDEX.csv), [`SUMMARY.md`](results/official/2.1-aws/SUMMARY.md)<br/>• Đối chứng Docker & EBS IOPS: [`pilot-aws-vs-docker/`](results/official/pilot-aws-vs-docker/), [`pilot-disk-sensitivity/`](results/official/pilot-disk-sensitivity/)<br/>• Kiểm tra chỉ mục TiDB: [`results/official/explain-tidb.json`](results/official/explain-tidb.json)<br/>• Phân tích warmup `30 s`: [`warmup-analysis-mysql.md`](results/official/warmup-analysis-mysql.md), [`warmup-analysis-mongo.md`](results/official/warmup-analysis-mongo.md), [`warmup-analysis-tidb.md`](results/official/warmup-analysis-tidb.md) |
| **Phần 2 — Mục 2.2 & Phụ lục C.1.2–C.1.5, C.7** *(Chẩn đoán nghẽn Hot SKU theo `θ` và `8/64/256` client; Bảng 2.2.1–2.2.2 & Hình C.7.2–C.7.3)* | [`docs/experiment-2.2.md`](docs/experiment-2.2.md)<br/>[`docs/demo.md`](docs/demo.md) | [`src/flashsale/transactions/`](src/flashsale/transactions/)<br/>[`scripts/run-matrix-2.2.sh`](scripts/run-matrix-2.2.sh) | • Tổng hợp chờ khóa & `write_conflict`: [`results/official/2.2-aws/CONTENTION.md`](results/official/2.2-aws/CONTENTION.md)<br/>• Dữ liệu CSV theo hệ: [`2.2-aws/mysql/`](results/official/2.2-aws/mysql/), [`2.2-aws/mongo/`](results/official/2.2-aws/mongo/), [`2.2-aws/mongo-t1-c256-postfix/`](results/official/2.2-aws/mongo-t1-c256-postfix/), [`2.2-aws/tidb3/`](results/official/2.2-aws/tidb3/)<br/>• Biểu đồ: [`fig1_t1_theta.png`](results/official/figures/fig1_t1_theta.png) ([`CSV`](results/official/figures/fig1_t1_theta.csv)) |
| **Phần 2 — Mục 2.3 & Phụ lục C.1.2, C.2, C.7** *(Kiểm chứng không oversell: đọc rồi ghi đè, giết tiến trình ngẫu nhiên, đối chứng âm & giới hạn MongoDB nhúng; Bảng 2.3.1–2.3.2, Hình 2.3.2 & Hình C.7.4–C.7.5; Video demo mục 2.3)* | [`docs/fault-injection.md`](docs/fault-injection.md)<br/>[`docs/experiment-2.2.md`](docs/experiment-2.2.md)<br/>[`docs/demo.md`](docs/demo.md) | [`src/flashsale/faults.py`](src/flashsale/faults.py)<br/>[`scripts/fault_kill_cycles.py`](scripts/fault_kill_cycles.py)<br/>[`tests/test_fault_injection.py`](tests/test_fault_injection.py) | • Lượt đọc–ghi đè (`14 INVALID` MySQL/TiDB, `21 VALID` Mongo): [`2.2-aws/mysql/`](results/official/2.2-aws/mysql/), [`2.2-aws/tidb3/`](results/official/2.2-aws/tidb3/), [`2.2-aws/mongo/`](results/official/2.2-aws/mongo/)<br/>• Tiêm lỗi & đối chứng âm: [`results/official/fault-injection/`](results/official/fault-injection/) ([`tidb-kill-stockout.json`](results/official/fault-injection/tidb-kill-stockout.json), [`tidb-kill-orders.json`](results/official/fault-injection/tidb-kill-orders.json), [`tidb-kill-idempotency-off.json`](results/official/fault-injection/tidb-kill-idempotency-off.json), [`mysql-kill.json`](results/official/fault-injection/mysql-kill.json), [`mongo-kill.json`](results/official/fault-injection/mongo-kill.json), [`tidb-integration-pytest.txt`](results/official/fault-injection/tidb-integration-pytest.txt)) |
| **Phần 2 — Mục 2.4 & Phụ lục C.3.1–C.3.3, C.7** *(Chia slot `N=1..27`, cấp mã đơn theo lô, tải vòng mở & độ nhạy ngưỡng điều tiết, cơ chế riêng từng DBMS; Bảng 2.4.1–2.4.5 & Hình C.7.6–C.7.7)* | [`docs/experiment-2.2.md`](docs/experiment-2.2.md)<br/>[`docs/demo.md`](docs/demo.md) | [`src/flashsale/transactions/`](src/flashsale/transactions/)<br/>[`scripts/run-matrix-2.2.sh`](scripts/run-matrix-2.2.sh)<br/>[`scripts/make_figures.py`](scripts/make_figures.py) | • Tải vòng mở & độ nhạy ngưỡng `500/1000/2000 ms`: [`2.2-aws/mysql-t3/`](results/official/2.2-aws/mysql-t3/), [`2.2-aws/mysql-p3sens/`](results/official/2.2-aws/mysql-p3sens/), [`2.2-aws/mongo-t3/`](results/official/2.2-aws/mongo-t3/), [`2.2-aws/mongo-t3-p2-postfix/`](results/official/2.2-aws/mongo-t3-p2-postfix/)<br/>• Biểu đồ & CSV: [`fig2_p1_to_p2.png`](results/official/figures/fig2_p1_to_p2.png), [`fig3_batch_effect.png`](results/official/figures/fig3_batch_effect.png), [`fig5_t3_p99.png`](results/official/figures/fig5_t3_p99.png), [`fig6_t4.png`](results/official/figures/fig6_t4.png) |
| **Phần 2 — Mục 2.4.5–2.4.6** *(Đợt bổ sung 21–23/12/2026: gộp slot, chặn sớm, hết hàng, 10 kho, ổ đĩa 3.000/10.000 IOPS, tăng đến 2.048 client, dò slot không khóa; Bảng 2.4.6–2.4.12, Hình 2.4.1–2.4.3)* | [`docs/assumptions.md`](docs/assumptions.md) | [`scripts/run-matrix-improve.sh`](scripts/run-matrix-improve.sh)<br/>[`scripts/collect-improve.py`](scripts/collect-improve.py)<br/>[`scripts/plot-client-scaling.py`](scripts/plot-client-scaling.py) | • `668/668` lượt `VALID`, ánh xạ từng bảng: [`improve-2026-12/`](results/official/improve-2026-12/README.md) ([`summary.csv`](results/official/improve-2026-12/summary.csv))<br/>• Biểu đồ & CSV: [`docs/figures/scale/`](docs/figures/scale/) |
| **Phụ lục C.3.4, C.4.5 & D.2** *(Đo kiểm chứng 23/12/2026: nhật ký deadlock InnoDB, khóa của `createIndex` trên MongoDB, chia lại vCPU giữa TiDB Server và TiKV)* | [`verify-2026-12/README.md`](results/official/verify-2026-12/README.md) | [`scripts/run-verify-mechanisms.sh`](scripts/run-verify-mechanisms.sh)<br/>[`scripts/run-verify-tidb-split.sh`](scripts/run-verify-tidb-split.sh)<br/>[`scripts/summarize-verify.py`](scripts/summarize-verify.py) | • `48/48` lượt `VALID`: [`verify-2026-12/`](results/official/verify-2026-12/) |
| **Phần 2 — Mục 2.5 & Phụ lục C.4.1–C.4.4** *(Ma trận `2×2` `1→3` TiKV qua 2 lần dựng cụm, đơn nhiều kho `2PC`, sao chép Raft `rf=3 ↔ rf=1`; Bảng 2.5.1–2.5.3, Hình 2.5.1a–b; Video demo mục 2.5)* | [`docs/experiment-2.3.md`](docs/experiment-2.3.md)<br/>[`docs/demo.md`](docs/demo.md) | [`src/flashsale/data/placement.py`](src/flashsale/data/placement.py)<br/>[`scripts/placement_summary.py`](scripts/placement_summary.py)<br/>[`scripts/run-matrix-2.3.sh`](scripts/run-matrix-2.3.sh) | • Phân bố Region & CPU TiKV: [`2.3-aws/PLACEMENT-2x2.md`](results/official/2.3-aws/PLACEMENT-2x2.md), [`SUMMARY-speedup.md`](results/official/2.3-aws/SUMMARY-speedup.md)<br/>• Hai lần dựng cụm `1` & `3` TiKV: [`tidb1/`](results/official/2.3-aws/tidb1/), [`tidb1-build2/`](results/official/2.3-aws/tidb1-build2/), [`tidb3/`](results/official/2.3-aws/tidb3/), [`tidb3-build2/`](results/official/2.3-aws/tidb3-build2/)<br/>• Nhóm Replication `R` & `R2`: [`tidb3-R/`](results/official/2.3-aws/tidb3-R/), [`tidb3-R2/`](results/official/2.3-aws/tidb3-R2/)<br/>• Biểu đồ: [`fig4_tidb_2x2.png`](results/official/figures/fig4_tidb_2x2.png), [`fig7_replication.png`](results/official/figures/fig7_replication.png), [`fig8_replication_order.png`](results/official/figures/fig8_replication_order.png), [`fig9_speedup_two_builds.png`](results/official/figures/fig9_speedup_two_builds.png) |
| **Phần 2 — Mục 2.6 & Phụ lục D.1–D.5** *(Đổi lược đồ khi đang bán hàng: DDL gốc & MDL, `Eager / Batch / Lazy` tải chuẩn & tải cao, quét `q`; Hình 2.6.1–2.6.2 & Bảng/Hình D.1–D.6 — sơ bộ Docker)* | [`docs/experiment-2.4.md`](docs/experiment-2.4.md)<br/>[`docs/demo.md`](docs/demo.md) | [`src/flashsale/e1_ddl.py`](src/flashsale/e1_ddl.py)<br/>[`src/flashsale/migration.py`](src/flashsale/migration.py)<br/>[`scripts/run-2.4-e1.sh`](scripts/run-2.4-e1.sh)<br/>[`scripts/run-2.4-eager.sh`](scripts/run-2.4-eager.sh)<br/>[`scripts/run-2.4-batch.sh`](scripts/run-2.4-batch.sh)<br/>[`scripts/run-2.4-lazy.sh`](scripts/run-2.4-lazy.sh)<br/>[`scripts/plot-2.4.py`](scripts/plot-2.4.py) | • `159/159` lượt `VALID`: [`2.4-e1/`](results/official/2.4-e1/), [`2.4-baseline/`](results/official/2.4-baseline/), [`2.4-eager/`](results/official/2.4-eager/), [`2.4-batch/`](results/official/2.4-batch/), [`2.4-lazy/`](results/official/2.4-lazy/), [`2.4-highload/`](results/official/2.4-highload/)<br/>• Biểu đồ Báo cáo chính: [`fig6_bar_e1_mdl.png`](docs/figures/2.4/fig6_bar_e1_mdl.png), [`fig6_bar_e2_strategies.png`](docs/figures/2.4/fig6_bar_e2_strategies.png)<br/>• Biểu đồ Phụ lục D: [`fig6_e1_mdl_freeze.png`](docs/figures/2.4/fig6_e1_mdl_freeze.png), [`fig6_e2_strategies.png`](docs/figures/2.4/fig6_e2_strategies.png), [`fig6c_e2_highload.png`](docs/figures/2.4/fig6c_e2_highload.png), [`fig6_bar_e3_q_sweep.png`](docs/figures/2.4/fig6_bar_e3_q_sweep.png), [`fig6b_e3_q_sweep.png`](docs/figures/2.4/fig6b_e3_q_sweep.png) |
| **Phần 2 — Mục 2.7.1–2.7.3 & Phụ lục C.6** *(Tổng hợp câu hỏi nghiên cứu, ma trận đánh đổi, giới hạn, đo kiểm soát `20 ↔ 24 vCPU` MySQL, xử lý `nofile = 64000` MongoDB & đối soát tự động; Bảng 2.7.1–2.7.2)* | [`docs/assumptions.md`](docs/assumptions.md) | [`scripts/verify_doc_numbers.py`](scripts/verify_doc_numbers.py)<br/>[`scripts/verify_results.py`](scripts/verify_results.py) | • Báo cáo đối soát `285` ô số liệu: [`results/official/VERIFY.md`](results/official/VERIFY.md)<br/>• Đo kiểm soát `20 → 24 → 20 vCPU` MySQL: [`results/official/2.3-aws/mysql-ctl/`](results/official/2.3-aws/mysql-ctl/), [`warmup-analysis-mysql-ctl.md`](results/official/warmup-analysis-mysql-ctl.md)<br/>• Đo lại MongoDB `256 client` sau nâng `nofile`: [`2.2-aws/mongo-t1-c256-postfix/`](results/official/2.2-aws/mongo-t1-c256-postfix/), [`2.2-aws/mongo-t3-p2-postfix/`](results/official/2.2-aws/mongo-t3-p2-postfix/) |
| **Phần 2 — Mục 2.7.4, Kết luận & Phụ lục E.1–E.3** *(Liên hệ thực tiễn & khả năng ứng dụng; đối chiếu với Shopify [12]–[15], Shopee [16] và Alibaba Cloud [17]; Bảng E.1–E.2)* | Trình bày trong báo cáo và Phụ lục E | — *(Tổng hợp & đối chiếu từ kết quả thực nghiệm Mục 2.2–2.6)* | Đối chiếu cơ chế phân tách tồn kho ACID, kiểm thử tải một sản phẩm nóng, điều tiết *backpressure*, mở rộng ngang TiDB và ranh giới nguyên tử giao dịch kèm 4 giới hạn ngoại suy. |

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
| **Máy tải** | `c6i.4xlarge` (`16 vCPU`), EBS `gp3` | Chạy trên `c6i.4xlarge` / máy dev (ghi nhãn *sơ bộ*) | Script Python 3.12 đa tiến trình; CPU tối đa thực đo: `27%` (MySQL), `67%` (MongoDB giao dịch), `78%` (MongoDB nhúng), `16%` (TiDB). |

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

## 6. Tài liệu tham chiếu bổ sung trong Repo

- [`docs/danh-gia-slide-va-co-so-ly-thuyet-bao-ve.md`](docs/danh-gia-slide-va-co-so-ly-thuyet-bao-ve.md): Đánh giá bản slide & kịch bản mới, cơ sở lý thuyết DBMS, giải mã 100% số liệu từng slide và ma trận hạn chế – đánh đổi cho buổi bảo vệ.
- [`docs/tai-lieu-ky-thuat-bao-ve.md`](docs/tai-lieu-ky-thuat-bao-ve.md): Tài liệu kỹ thuật chuyên sâu, kiến trúc mã nguồn, lược đồ 3 DBMS và cẩm nang giải đáp phản biện bảo vệ.
- [Kịch bản thuyết trình Flash-sale](docs/Kich_ban_Nhom16.md) gồm lời thoại chuyên sâu DBMS cho bài trình bày ~19 phút (28 slide chính) và 5 slide hỏi đáp dự phòng.
- [Slide thuyết trình Flash-sale](docs/Nhom16_FlashSale.pptx) gồm 28 slide chính và 5 slide phản biện, có ghi chú cho người trình bày.
- [`docs/demo.md`](docs/demo.md): Lệnh chạy lại các kịch bản demo trên Docker.
- [`infra/aws/README.md`](infra/aws/README.md): Cấu hình Terraform, TiUP topology và quy trình vận hành hạ tầng AWS nhiều máy ảo.
- [`docs/assumptions.md`](docs/assumptions.md): Các quyết định thiết kế có chủ đích và khác biệt so với TPC-C chuẩn.
- [`docs/cau-lenh-dbms-2.1.md`](docs/cau-lenh-dbms-2.1.md): Tập câu lệnh SQL / MongoDB mẫu giải thích cơ chế giao dịch và truy vấn đối soát.
