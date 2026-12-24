# Làm sập máy chủ cơ sở dữ liệu khi đang bán (24/12/2026)

Một máy tải `c6i.2xlarge` và một máy `c6i.4xlarge` chạy lần lượt từng hệ bằng Docker (8 vCPU, 16 GiB, ổ gp3 3.000 IOPS). 32 client, một món nóng, New-Order và Payment xen kẽ. Client giữ nguyên `request_id` và thử lại cho tới khi có kết quả. Script: `scripts/fault_db_crash.py`; bảng tổng hợp: `python scripts/summarize-crash.py results/official/db-crash/<thư mục>`.

| Thư mục | Nội dung |
| --- | --- |
| `chinh/` | Giết tiến trình (`proc`), sập máy ảo (`vm`), giết một TiKV với một bản sao (`tikv-…-rf1`); `weak` là đối chứng MySQL nới lỏng ghi đĩa |
| `tidb-3-ban-sao-va-sap-may/` | TiDB: giết một TiKV với ba bản sao và 10 lần sập máy ảo |
| `lap-cach-xa/` | Lặp lại với khoảng cách giữa hai lần sập trên 60 giây (tên có `tail75` và `tidb-vm`), kèm nhóm so sánh lặp sát nhau |
| `ket-noi-mongo/` | `hunt`: tìm lại lỗi client kẹt sau khi mongod khởi động lại; `fix`: client mở lại kết nối khi lỗi lặp 40 lần |
| `bang-chung/` | Trích log: PD không khởi động được, khóa TiDB còn hạn 20 giây, số thao tác MongoDB phát lại khi hồi phục |

Ghi chú:

- `chinh/tidb-vm-cond-rf1.json` có một chu kỳ không đo được thời gian (PD không khởi động lại). Sau khi dời hai thư mục đệm của PD, đối soát cho 2.747/2.747 đơn và 2.716/2.716 thanh toán đã xác nhận còn đủ, ba luật đúng.
- Hai chu kỳ `KHÔNG ĐẠT` của MongoDB (`lap-cach-xa` chu kỳ 1, `hunt-r4` chu kỳ 1) là do client kẹt ở kết nối cũ, dữ liệu vẫn đủ và ba luật vẫn đúng.
- Thời gian hồi phục là số sơ bộ trên một máy, không dùng để xếp hạng ba hệ. Tốc độ đơn/giây ở đây không so được với các bảng đo chính.
