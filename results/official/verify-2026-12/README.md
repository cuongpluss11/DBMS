# Số liệu đo kiểm chứng ngày 23/12/2026

Bốn thí nghiệm ngắn trên AWS để kiểm tra các giả thuyết trong báo cáo (`disk-one` đo ngày 24/12/2026). Cả 84 lượt đều VALID và không tính vào 668 lượt của
`improve-2026-12`. Tổng hợp lại bằng `python scripts/summarize-verify.py`.

| Thư mục | Nội dung | Dùng ở | Script đo |
| --- | --- | --- | --- |
| `mysql-deadlock` | 9 slot, dò từ slot ngẫu nhiên và dò tăng dần (12 lượt); `innodb-status.txt` là mục LATEST DETECTED DEADLOCK đọc mỗi 7 giây | Mục 2.4.1, 2.4.6; Phụ lục C.3.4 | `scripts/run-verify-mechanisms.sh` |
| `mongo-createindex` | `createIndex` khi có và không có phiên đọc mở 60 giây (6 lượt); `mongo-currentop.jsonl` là mẫu khóa mỗi giây | Mục 2.6.1, 2.6.2; Phụ lục D.2 | `scripts/run-verify-mechanisms.sh`, `scripts/sample-mongo-locks.py` |
| `tidb-vcpu` | chia vCPU 16 + 3 × 2, 8 + 3 × 4, rồi đo lại 16 + 3 × 2 (30 lượt) | Mục 2.5.3, 2.7.3; Bảng C.4.5 | `scripts/run-verify-tidb-split.sh` |
| `disk-one` | một món, trừ có điều kiện, 9 và 27 slot trên MySQL và MongoDB, ổ 3.000 rồi 10.000 IOPS (36 lượt); `iostat.txt` lấy mẫu mỗi 5 giây | Mục 2.7.3; Bảng C.3.6 | `scripts/run-verify-disk.sh` |

## Lưu ý khi đọc

- Trong `mysql-deadlock` và `mongo-createindex`, DBMS chạy bằng Docker trên một máy c6i.4xlarge (8 vCPU / 16 GiB cho DBMS), nên không so trực tiếp với đợt đo 24 vCPU / 60 GiB.
- `m-out8-*` là pha hết hàng ở 8 client, `m-in64-*` là khi còn hàng ở 64 client.
- Trong `tidb-vcpu`, số đầu tên thư mục và tên file là thứ tự đo. RAM cũng đổi theo loại máy; hai điểm `rf=3` không được đo lại ở cấu hình đầu.
- `tps` gồm cả Payment.
- `disk-one` dùng cấu hình 24 vCPU / 60 GiB như Bảng 2.4.1; mỗi hệ chỉ đo theo thứ tự 3.000 rồi 10.000 IOPS.
