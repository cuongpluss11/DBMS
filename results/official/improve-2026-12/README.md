# Số liệu đợt bổ sung 12/2026

Đo trên AWS từ ngày 21 đến 23/12/2026, ngân sách 24 vCPU / 60 GiB mỗi hệ như Bảng 2.1.3 của báo cáo. Toàn bộ 668 lượt đều VALID.

- `<đợt đo>/<điểm>.json`: nội dung gốc của từng điểm, đủ các lần lặp và chuỗi TPS theo giây.
- `summary.csv`: một dòng mỗi lượt. Báo cáo lấy trung vị các lần lặp.
- `disk-w-mysql-*/iostat.txt`: iostat của máy MySQL, gồm cả lúc đặt lại dữ liệu giữa các lượt.
- `fault-injection/`: giết tiến trình ứng dụng trên MySQL và MongoDB. Hai file `*-idem-off` là đối chứng âm (tắt chống trùng
  đơn) nên INVALID là kết quả mong đợi; không tính vào 668 lượt ở trên.

Tạo lại thư mục này từ `results/` bằng `python scripts/collect-improve.py`.

| Bảng trong báo cáo | Thư mục |
| --- | --- |
| 2.2.2 (TiDB, thời gian RPC khóa bi quan) | `improve-t2-tidb` |
| 2.3.2a (giết tiến trình, MySQL và MongoDB) | `fault-injection` |
| 2.4.6 (hết hàng, 8 client) | `improve-s-*` |
| 2.4.7 (điều tiết, tải vòng mở) | `improve-q-mysql`, `improve-qm-mongo` (nhóm `matrix-q`), `improve-q2-tidb`; lần dựng cụm đầu của TiDB: `improve-q-tidb`; 5 lần lặp: `scale-q-tidb` |
| 2.4.8 (tồn nhỏ, 10 kho) | `improve-w-*` |
| 2.4.5 (đối chứng ổ đĩa 3.000 và 10.000 IOPS) | `disk-w-mysql-*` |
| 2.4.9 (tăng client, θ = 0,9) | `scale-c-*` |
| 2.4.10 (tăng client, hết hàng) | `scale-cs-*` |
| 2.4.11 (tăng client, một món) | `one-c-*` |
| 2.4.12 (dò slot không khóa, `slot_probe` = `peek`) | `probe-p-*` |
| MongoDB nhúng còn giữ giao dịch (mức tăng khoảng 16%) | `improve-qm-mongo` (nhóm `matrix-m`) |

## Lưu ý khi đọc

- `tps` gồm cả Payment. Khi có nhiều đơn bị hủy, dùng `don_thanh_cong_moi_giay`.
- `canh_bao` có `loadgen_cpu_*` là lượt mà máy tạo tải dùng từ 80% CPU trở lên, nên thông lượng chỉ là cận dưới.
- Trừ `probe-p-*`, các lượt có gộp slot kèm chặn sớm dùng mã trước khi `merge_slots` xóa ghi nhớ hết hàng, nên có thể từ chối oan tối đa 1 giây.
- Bảng 2.4.12 lấy lượt từ chối từ `out_of_stock_all` và số deadlock từ `error_counts` trong file JSON; `deadlock_may_chu` chỉ có ở MySQL.
- Từ `scale-*` trở đi, bộ điều tiết giãn dần khoảng chờ (0,5 đến 20 ms), nên không so trực tiếp với `improve-q*`.
