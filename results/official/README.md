# Số liệu gốc

Để tra một con số cụ thể trong báo cáo, xem [`docs/doi-chieu`](../../docs/doi-chieu/README.md) hoặc [`doi-chieu.csv`](doi-chieu.csv).

Số trong tên thư mục theo đề cương ban đầu, khác số mục của báo cáo.

| Thư mục | Mục báo cáo | Nội dung |
| :--- | :--- | :--- |
| [`2.1-aws`](2.1-aws/) | Phụ lục C.1.1 | Mốc nền, 12 vCPU mỗi hệ, 152 lượt |
| [`2.2-aws`](2.2-aws/) | 2.2–2.4, Phụ lục C.1, C.3 | Tranh chấp khóa, chia slot, điều tiết; tổng hợp ở [`CONTENTION.md`](2.2-aws/CONTENTION.md) |
| [`2.3-aws`](2.3-aws/) | 2.5, Phụ lục C.4, C.5.1 | Thêm TiKV và sao chép; tổng hợp ở [`SUMMARY-speedup.md`](2.3-aws/SUMMARY-speedup.md) |
| [`2.4-baseline`](2.4-baseline/), [`2.4-e1`](2.4-e1/), [`2.4-eager`](2.4-eager/), [`2.4-batch`](2.4-batch/), [`2.4-lazy`](2.4-lazy/), [`2.4-highload`](2.4-highload/) | 2.6, Phụ lục D | Đổi lược đồ, 159 lượt, Docker trên một máy AWS |
| [`fault-injection`](fault-injection/) | 2.3, Phụ lục C.2 | Giết tiến trình ứng dụng. Số của MySQL và MongoDB trong báo cáo lấy từ [`improve-2026-12/fault-injection`](improve-2026-12/fault-injection/); hai file MySQL, MongoDB ở đây là lần thử trước trên Docker |
| [`improve-2026-12`](improve-2026-12/README.md) | 2.4.5, 2.4.6 | Đợt bổ sung 21–23/12/2026, 668 lượt |
| [`verify-2026-12`](verify-2026-12/README.md) | 2.7.3, Phụ lục C.3.4, C.3.5, C.4, D.2 | Đo kiểm chứng 23–24/12/2026, 84 lượt |
| [`db-crash`](db-crash/README.md) | 2.3.2, 2.5.3 | Làm sập máy chủ cơ sở dữ liệu khi đang bán, 24/12/2026 |
| [`2.1`](2.1/README.md), [`pilot-aws-vs-docker`](pilot-aws-vs-docker/), [`pilot-disk-sensitivity`](pilot-disk-sensitivity/) | Không dùng làm số chính | Đo thử trước đợt chính |
| [`figures`](figures/) | 2.2–2.5, Phụ lục C | Biểu đồ và CSV đi kèm |

## Cách đọc

- Mỗi lượt đo có `manifest.json` (cấu hình, phiên bản), `result.json` và thường kèm chuỗi TPS theo giây. Các đợt 12/2026 gộp các lần lặp của một điểm vào một file JSON.
- Trong `2.2-aws` và `2.3-aws`, `runs/` là kết quả từng lượt, `logs/` là nhật ký gốc lúc chạy (thời điểm từng lượt, iostat của máy cơ sở dữ liệu). Riêng `2.2-aws/tidb3`, `2.3-aws/tidb1` và `2.3-aws/tidb3` không có iostat vì máy tải không đăng nhập SSH được vào máy TiDB.
- `INDEX.csv` có một dòng mỗi lượt; `SUMMARY.md` là trung vị và min–max theo cấu hình.
- `tps` gồm cả `Payment`. Khi có nhiều đơn bị hủy, dùng số đơn thành công (`new_order_success`).
- `VALID` là giữ đủ ba luật tồn kho. Các lượt `idempotency-off` cố ý tắt chống trùng đơn nên `INVALID` là kết quả mong đợi.
- `warmup-analysis-*.md` kiểm tra độ ổn định sau khởi động. [`VERIFY.md`](VERIFY.md) đối chiếu số trong tài liệu với CSV gốc.
