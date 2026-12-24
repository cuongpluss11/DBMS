# Đối chiếu số liệu báo cáo với lượt đo gốc

Mỗi dòng trong các trang dưới đây là một con số trong báo cáo, số tính lại từ dữ liệu gốc, và link tới đúng các lượt đo đã dùng. Các trang do [`scripts/doi_chieu_bao_cao.py`](../../scripts/doi_chieu_bao_cao.py) sinh ra; bản dạng bảng tính là [`doi-chieu.csv`](../../results/official/doi-chieu.csv).

**Kết quả:** 599/599 con số khớp, thuộc 31 bảng.

| Bảng trong báo cáo | Nội dung | Số con số | Khớp |
| --- | --- | ---: | ---: |
| [Bảng 2.2.1](muc-2.2-2.3.md#bảng-221) | TPS ở 64 client theo mức tập trung | 15 | 15 |
| [Bảng 2.2.2](muc-2.2-2.3.md#bảng-222) | Chỉ số tranh chấp ở 64 client, một món | 7 | 7 |
| [Bảng 2.3.1](muc-2.2-2.3.md#bảng-231) | Đọc rồi ghi đè làm mất cập nhật | 9 | 9 |
| [Bảng 2.3.2a](muc-2.2-2.3.md#bảng-232a) | Giết tiến trình ứng dụng | 36 | 36 |
| [Bảng 2.3.2b](muc-2.2-2.3.md#bảng-232b) | Làm sập máy chủ cơ sở dữ liệu | 24 | 24 |
| [Bảng 2.4.1](muc-2.4.md#bảng-241) | Chia slot ở 64 client, một món | 15 | 15 |
| [Bảng 2.4.2](muc-2.4.md#bảng-242) | Cấp mã đơn theo lô, 9 slot, 64 client | 12 | 12 |
| [Bảng 2.4.3](muc-2.4.md#bảng-243) | Chia slot và điều tiết, tải vòng mở, 256 client | 32 | 32 |
| [Bảng 2.4.4](muc-2.4.md#bảng-244) | Độ nhạy theo ngưỡng p99, MySQL, 256 client | 20 | 20 |
| [Bảng 2.4.5](muc-2.4.md#bảng-245) | Cơ chế riêng từng hệ, một món, 128 client | 8 | 8 |
| [Bảng 2.4.6](muc-2.4.md#bảng-246) | Hết hàng, một món, 8 client | 24 | 24 |
| [Bảng 2.4.7](muc-2.4.md#bảng-247) | Điều tiết, tải vòng mở, 256 client | 40 | 40 |
| [Bảng 2.4.8](muc-2.4.md#bảng-248) | Tồn nhỏ trên 10 kho, 64 client | 18 | 18 |
| [Bảng 2.4.9](muc-2.4.md#bảng-249) | Tăng client khi còn hàng, θ = 0,9 | 44 | 44 |
| [Bảng 2.4.10](muc-2.4.md#bảng-2410) | Tăng client khi hết hàng, một món | 24 | 24 |
| [Bảng 2.4.11](muc-2.4.md#bảng-2411) | Tăng client khi còn hàng, một món | 56 | 56 |
| [Bảng 2.4.12](muc-2.4.md#bảng-2412) | Dò slot không khóa khi hết hàng, một món | 16 | 16 |
| [Bảng 2.5.1](muc-2.5.md#bảng-251) | Thêm TiKV, θ = 0,9, 64 client | 4 | 4 |
| [Bảng 2.5.2](muc-2.5.md#bảng-252) | Đơn nhiều kho và vị trí leader, 3 TiKV | 18 | 18 |
| [Bảng 2.5.3](muc-2.5.md#bảng-253) | Sao chép: rf=3 → rf=1 → rf=3 | 15 | 15 |
| [Bảng C.1.1](phu-luc-c.md#bảng-c11) | Các điểm mốc nền | 22 | 22 |
| [Bảng C.1.3](phu-luc-c.md#bảng-c13) | TPS theo mức tập trung ở 8 và 256 client (64 client xem Bảng 2.2.1) | 30 | 30 |
| [Bảng C.3.5](phu-luc-c.md#bảng-c35) | Vị trí bắt đầu dò slot trên MySQL | 6 | 6 |
| [Bảng C.3.6](phu-luc-c.md#bảng-c36) | Ổ đĩa 3.000 và 10.000 IOPS, một món, 64 client | 12 | 12 |
| [Bảng C.4.2](phu-luc-c.md#bảng-c42) | Lần dựng cụm 2 của Bảng 2.5.1 | 5 | 5 |
| [Bảng C.4.5](phu-luc-c.md#bảng-c45) | Chia vCPU giữa TiDB Server và TiKV | 10 | 10 |
| [Bảng C.5.1](phu-luc-c.md#bảng-c51) | MySQL qua ba pha 20 → 24 → 20 vCPU | 15 | 15 |
| [Bảng D.1](phu-luc-d.md#bảng-d1) | Đổi lược đồ gốc khi đang có tải | 20 | 20 |
| [Bảng D.2](phu-luc-d.md#bảng-d2) | Chuyển dữ liệu cũ, 64 client, θ = 0,5, q = 25% | 15 | 15 |
| [Bảng D.3](phu-luc-d.md#bảng-d3) | Chuyển dữ liệu cũ, 128 client, θ = 0,9, q = 25% | 15 | 15 |
| [Bảng D.4](phu-luc-d.md#bảng-d4) | Batch 1.000 và Lazy theo tỉ lệ đọc đơn cũ, 64 client | 12 | 12 |

## Cách đọc

- Số trong báo cáo là trung vị các lần lặp, trừ các dòng đếm (số lượt, số lần giết, số đơn). TPS gồm cả New-Order và Payment.
- Mỗi link mở một file JSON: cấu hình ở các trường `engine`, `variant`, `slots`, `concurrency`, `theta`, `hot_item`; kết quả ở `measurement`; ba luật tồn kho ở `validation`; TPS từng giây ở `tps_series`. File ở `improve-2026-12` và `verify-2026-12` chứa đủ các lần lặp của một điểm.
- Ở `2.1-aws`, `2.2-aws`, `2.3-aws` và `2.4-*`, thư mục của mỗi lượt còn có `manifest.json` (thời điểm chạy, phiên bản DBMS, máy, cấu hình đầy đủ).
- `p0` là đọc rồi ghi đè, `p1` là trừ có điều kiện, `p2` là chia slot, `p3` là chia slot kèm điều tiết.
- Bảng 2.4.10 chỉ đếm lượt từ chối trong 60 giây đo; Bảng 2.4.12 và C.3.5 tính cả các yêu cầu đang chạy dở lúc hết giờ, nên cao hơn một chút.
- Bảng 2.3.2b chưa gồm dòng TiDB sập máy ảo vì số liệu nằm ở nhiều đợt, có lần phải sửa PD bằng tay; xem [`db-crash`](../../results/official/db-crash/README.md).
- Bảng không có ở đây xem nguồn số liệu ở mục 3 của [README](../../README.md).
