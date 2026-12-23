# Số liệu đo kiểm chứng ngày 23/12/2026

Ba thí nghiệm ngắn trên AWS để kiểm tra các giả thuyết trong báo cáo. Cả 48 lượt đều VALID và không tính vào 668 lượt của
`improve-2026-12`. Tổng hợp lại bằng `python scripts/summarize-verify.py`.

| Thư mục | Nội dung | Dùng ở | Script đo |
| --- | --- | --- | --- |
| `mysql-deadlock` | 9 slot, dò từ slot ngẫu nhiên và dò tăng dần (12 lượt); `innodb-status.txt` là mục LATEST DETECTED DEADLOCK đọc mỗi 7 giây | Mục 2.4.1, 2.4.6; Phụ lục C.3.4 | `scripts/run-verify-mechanisms.sh` |
| `mongo-createindex` | `createIndex` khi có và không có phiên đọc mở 60 giây (6 lượt); `mongo-currentop.jsonl` là mẫu khóa mỗi giây | Mục 2.6.1, 2.6.2; Phụ lục D.2 | `scripts/run-verify-mechanisms.sh`, `scripts/sample-mongo-locks.py` |
| `tidb-vcpu` | chia vCPU 16 + 3 × 2, 8 + 3 × 4, rồi đo lại 16 + 3 × 2 (30 lượt) | Mục 2.5.3, 2.7.3; Bảng C.4.5 | `scripts/run-verify-tidb-split.sh` |

## Lưu ý khi đọc

- MySQL và MongoDB chạy bằng Docker trên một máy c6i.4xlarge (8 vCPU / 16 GiB cho DBMS), nên không so trực tiếp với đợt đo 24 vCPU / 60 GiB.
- `m-out8-*` là pha hết hàng ở 8 client, `m-in64-*` là khi còn hàng ở 64 client.
- Trong `tidb-vcpu`, số đầu tên thư mục và tên file là thứ tự đo. RAM cũng đổi theo loại máy; hai điểm `rf=3` không được đo lại ở cấu hình đầu.
- `tps` gồm cả Payment.
