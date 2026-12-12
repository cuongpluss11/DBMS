# Kịch bản thuyết trình (12–15 phút) và bố cục 18 slide tối giản chữ

Tài liệu này đi kèm tệp trình chiếu [`Nhom16_ThuyetTrinh_FlashSale_v2.pptx`](Nhom16_ThuyetTrinh_FlashSale_v2.pptx) (18 slide, giữ đúng tông màu pastel của bản mẫu Canva, đã bỏ toàn bộ slide chèn video demo).

Nguyên tắc trình bày của bộ slide mới: **trên slide chỉ đặt icon, sơ đồ, biểu đồ và số liệu mũi nhọn**, còn toàn bộ phần giải thích cơ chế và lập luận sâu được tách riêng vào mục **Lời nói (Speaker Notes)** để người trình bày chủ động nói tự nhiên thay vì đọc theo slide.

## 1. Phân bổ thời lượng 14 phút (dự phòng 1 phút)

| Chặng | Slide | Hình ảnh và trực quan trên slide | Trọng tâm khi nói | Thời lượng |
| :--- | :--- | :--- | :--- | :---: |
| 1. Mở đầu & bài toán | 1–4 | Icon lịch `SALE 11.11`, sơ đồ phễu `Nhiều người mua → 1 dòng tồn kho`, cặp logo `Shopify+MySQL`, `Shopee+TiDB`, `Alibaba+Tair` | Dẫn nhập từ 0h00 ngày 11-11, 3 rủi ro đồng thời và liên hệ Mục 2.7.4 | 2,0 phút |
| 2. Ba DBMS & TPC-C tùy biến | 5–8 | Icon 3 DBMS, 3 dấu tích xanh `✓` cho 3 luật, dấu hỏi `?` đối chiếu `TPC-C chuẩn (✗)` vs `Tùy biến (✓)`, 4 thẻ thông số AWS | Lý do chọn 3 kiến trúc, lý do tùy biến TPC-C, bài học Pilot và tự sửa lỗi đo | 2,5 phút |
| 3. Nghẽn Hot SKU (2.2) | 9 | Biểu đồ cột TPS `θ=0 → 1 món` + 3 thẻ số lớn (`97%`, `75.207`, `−72% đơn`) | Giải thích điểm nóng nền `district 73%`, công thức `p99 ~345 ms` và bẫy TPS ảo | 1,5 phút |
| 4. Không bán vượt & chịu lỗi (2.3) | 10–11 | 3 thẻ KPI (`7,6×`, `100% VALID`, `0/21`), bảng `p0`, luồng 4 bước `SIGKILL`, sơ đồ khoảng hở Thiết kế (b) | Giải thích `INV1` đạt vẫn bán vượt `7,6×`, TiDB bi quan vs Mongo snapshot, đối chứng âm `+51` đơn trùng | 2,25 phút |
| 5. Giảm nghẽn & biên đánh đổi (2.4) | 12–13 | Biểu đồ `p1 → 27 slot`, thẻ `5,9–8,5×`, bảng tách biến lô `50`, 3 thẻ độ nhạy `p3`, lưới 2×2 cơ chế riêng | Dịch chuyển nút cổ chai, độ nhạy ngưỡng `500` vs `1.000–2.000 ms`, `SP` thật vs `NOWAIT` ảo | 2,75 phút |
| 6. Mở rộng TiDB & `rf=3` (2.5) | 14–15 | Biểu đồ `2×2` (2 lần dựng cụm), 3 thẻ hệ số, biểu đồ chu trình đảo thứ tự ABA `rf=3→1→3`, thẻ `200% CPU` vs `48% Đĩa` | Hiệu ứng tương tác `3,44–3,80×`, `AUTO_RANDOM`, thuế CPU Raft `25–47%` và chủ động rút cấu hình B | 2,0 phút |
| 7. Mở rộng đổi lược đồ (2.6, phụ) | 16 | 1 slide duy nhất: 2 thẻ E1 (`57 s → 2 s`, `0 s`), bảng 3 dòng E2, quy trình 4 bước và hộp demo nhẹ | Bẫy MDL MySQL vs TiDB, Batch `1.000`, kèm demo nhẹ 30–40 giây trên MySQL | 1,25 phút |
| 8. Khuyến nghị & kết thúc | 17–18 | Bảng khuyến nghị ngắn + 4 biểu tượng giới hạn + 3 kết luận chính | Chốt ma trận quyết định, thừa nhận thẳng 4 giới hạn và mở Q&A | 1,25 phút |

## 2. Hướng dẫn từng slide: Tách riêng "Trên slide" và "Lời nói sâu"

### Slide 1: Trang bìa (15 giây)
- **Trên slide:** Tiêu đề đề tài, giấy note xanh *"Bán nhanh hơn, vẫn đúng từng đơn."*, 3 icon MySQL / MongoDB / TiDB và thông tin Nhóm 16.
- **Lời nói:** Kính chào cô và các bạn. Nhóm 16 trình bày đề tài *Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB*. Bài trình bày dài khoảng 14 phút, dồn trọng tâm vào giải thích cơ chế thực nghiệm và chứng minh giải pháp.

### Slide 2: Mục lục trình bày (15 giây)
- **Trên slide:** Thẻ tối bên trái (`12–15 phút · 18 slide`) và danh sách 6 chặng kèm nhãn phút bên phải.
- **Lời nói:** Nhóm đi nhanh qua bối cảnh và phương pháp để dành hơn một nửa thời lượng cho cơ chế thực nghiệm Mục 2.2 đến 2.5; phần đổi lược đồ Mục 2.6 gói gọn trong 1 slide cuối kèm demo nhẹ.

### Slide 3: Bài toán 11.11 và cách các sàn TMĐT xử lý (1 phút)
- **Trên slide (trực quan):**
  - Hàng trên: Icon lịch `SALE 11.11` + sơ đồ phễu `Nhiều người mua → 1 dòng tồn kho stock(w, i) → Đơn hàng ACID` + 3 thẻ icon rủi ro (`Nghẽn ghi`, `Bán vượt kho`, `Trùng đơn`).
  - Hàng dưới (Mục 2.7.4): 3 thẻ gắn cặp biểu tượng `Shopify + MySQL` (`Pool 1.000 dòng · SKIP LOCKED`), `Shopee + TiDB` (`>20 cụm · Sửa mô hình dữ liệu`), `Alibaba + Tair/Redis` (`Lua RAM · Đối soát hàng đợi`).
- **Lời nói:** Đúng 0 giờ ngày sale 11-11, hàng nghìn người mua cùng bấm đặt một mặt hàng giới hạn, dồn toàn bộ lệnh ghi vào đúng 1 dòng `stock(w, i)`. Ba rủi ro xảy ra cùng lúc là nghẽn ghi, bán vượt tồn kho và trùng đơn khi mạng đứt. Đối chiếu Mục 2.7.4, các nền tảng lớn chọn ba cách tiếp cận khác nhau: Shopify bỏ Redis quay về MySQL ACID bằng cách tách tồn kho thành pool tối đa 1.000 dòng kèm `SKIP LOCKED`; Shopee chạy hơn 20 cụm TiDB cho tải lớn nhưng vẫn phải sửa mô hình dữ liệu khi chuyển từ MySQL; còn Alibaba Cloud đẩy trừ kho lên RAM với Tair nhưng phải giải bài toán đối soát giữa hàng đợi và CSDL đơn hàng. Nhóm cô lập đúng tầng giao dịch CSDL bền vững để đo và lý giải các cơ chế này.

### Slide 4: Bốn câu hỏi nghiên cứu (30 giây)
- **Trên slide:** Thanh mục tiêu phía trên và 4 thẻ lưới 2×2 gắn icon (ổ khóa, khiên, tia sét, chip CPU), mỗi thẻ chỉ gồm 1 câu hỏi và 1 dòng từ khóa.
- **Lời nói:** Toàn bộ thực nghiệm trả lời 4 câu hỏi: nghẽn do đâu, làm sao không bán vượt và không trùng đơn khi sập tiến trình, tối ưu nào hiệu quả và có biên đánh đổi nào, cuối cùng là mở rộng TiDB cùng phần mở rộng đổi lược đồ.

### Slide 5: Ba DBMS lựa chọn và lý do đối chiếu (45 giây)
- **Trên slide:** 3 thẻ dọc gắn icon lớn của MySQL 8.4, MongoDB 8.0 và TiDB 8.5, mỗi thẻ 4 dòng ngắn (`Lưu trữ`, `Ghi–ghi`, `Ghi bền`, `Điểm nghẽn`), kèm 1 thanh chốt phía dưới về xung đột ghi–ghi.
- **Lời nói:** Nhóm chọn 3 đại diện cho 3 trường phái kiến trúc: MySQL 8.4 làm hệ đối chứng RDBMS đơn nút; MongoDB 8.0 đại diện NoSQL cho phép so trực tiếp Thiết kế (a) đa tài liệu và Thiết kế (b) nhúng bỏ đa giao dịch; TiDB 8.5 đại diện NewSQL phân tán tương thích SQL có Multi-Raft và Online DDL. Cả ba đều dùng MVCC, nhưng MVCC chỉ ngăn đọc chặn ghi, còn Flash-sale là xung đột ghi với ghi nên ba hệ tách thành hai triết lý trái ngược: xếp hàng chờ khóa (2PL) hoặc hủy rồi thử lại (`WriteConflict`).

### Slide 6: Ba luật kiểm định đúng đắn và các cách trừ kho (45 giây)
- **Trên slide:**
  - Trái: 3 thẻ xanh gắn **icon dấu tích `✓`** kèm công thức gọn (`s_quantity ≥ 0`, `Tồn đầu − Tồn cuối = Σ order_line`, `1 request_id = 1 dòng orders`) + thanh `Kiểm chéo 2 lớp: Python validator + truy vấn DB`.
  - Phải: 5 nhãn biến thể ngắn (`p0`, `p1`, `p2`, `p3`, `a/b`).
- **Lời nói:** Hiệu năng chỉ được ghi nhận khi lượt đo vượt qua cả 3 luật bất biến bằng 2 lớp kiểm tra độc lập (Python validator duyệt toàn bảng và truy vấn đối soát trực tiếp trên DB). Sai 1 luật là gắn nhãn `INVALID` và loại ngay.

### Slide 7: Sao phải tùy biến TPC-C và thiết lập AWS công bằng (1 phút)
- **Trên slide:**
  - Trên: **Icon dấu hỏi `?` lớn ("Sao dùng TPC-C tùy biến?")** kèm sơ đồ mũi tên đối chiếu `TPC-C chuẩn` (dấu `✗`: NURand quá loãng, tự bù `+91`, FK/ytd gây nhiễu) `→` `Flash-sale tùy biến` (dấu `✓`: Zipf `θ` + `1 món`, tách `10^9` vs `1.000`, tỉ lệ 1:1, tắt FK + `UNIQUE`).
  - Dưới: 4 thẻ số lớn (`24 vCPU / 60 GiB`, `3 GiB Cache`, `3.000 IOPS`, `3 lần · QC`).
- **Lời nói:** Nhóm kế thừa 9 bảng TPC-C để giữ độ phức tạp nghiệp vụ, nhưng tùy biến 5 điểm vì TPC-C chuẩn chọn món quá loãng và tự bù `+91` nên không tạo được điểm nóng hay hết hàng thực. Trên AWS, cả 3 hệ dùng chung ngân sách `24 vCPU / 60 GiB` (máy tải riêng `16 vCPU`), đồng bộ `3 GiB` cache (rút từ Pilot: nâng MySQL từ `128 MiB` lên `3 GiB` tăng `60%` TPS), giữ đĩa `3.000 IOPS` dưới ngưỡng duy trì `3.600 IOPS` của nút TiKV để tránh tụt tín chỉ burst, và bật ghi bền đồng bộ. Nhóm cũng kiểm `EXPLAIN` xác nhận `Point_Get`, tự phát hiện và sửa lỗi `nofile = 1.024` trên MongoDB ở 256 client (đo lại 27 lượt), và chạy đo đảo thứ tự `20 → 24 → 20 vCPU` trên MySQL để loại biến nhiễu buffer pool.

### Slide 8: Chuyển tiếp, quy mô bằng chứng (15 giây)
- **Trên slide:** Nền tối xanh đậm với 4 thẻ số lớn: `839` lượt AWS, `285 / 285` ô 0 sai lệch, `6/6 + ABA`, `159 / 159` lượt sơ bộ đổi lược đồ.
- **Lời nói:** Mọi lập luận ở các slide tiếp theo đều truy xuất trực tiếp về 839 lượt AWS và 159 lượt sơ bộ Docker, đã đối chiếu tự động 285 ô số liệu không có sai lệch.

### Slide 9: Thực nghiệm 1 (Mục 2.2), chẩn đoán nghẽn Hot SKU và bẫy TPS ảo (1,5 phút)
- **Trên slide:** Biểu đồ cột TPS (`θ=0 → 1 món`) chiếm 60% bên trái; 3 thẻ icon số lớn bên phải (`97% chờ khóa`, `75.207 lỗi/ph`, `−72% đơn đặt`).
- **Lời nói:** Ba cơ chế giải thích biểu đồ này:
  1. Từ `θ = 0` đến `0,7` gần như đi ngang vì ở cấu hình 1 kho, mọi đơn đều khóa 10 bộ đếm `district.d_next_o_id`, tạo sẵn `73%` chờ khóa nền trên MySQL ngay ở tải đều, che khuất tranh chấp nhẹ trên `stock`. Sang chế độ "một món", 1 dòng `stock` tuần tự hóa hệ thống làm TPS sụt `2,8–3,7×` (MySQL chờ khóa `97%`, `0%` hủy; TiDB đi ngang `~255 TPS` và đẩy `p99` lên `2,27 s`).
  2. Trên MongoDB, WiredTiger ném `75.207` lỗi `write_conflict`/phút (`40,4%` retry). Tổng 5 bậc backoff lũy thừa (`10+20+40+80+160 = 310 ms`) cộng thời gian thực thi ghìm chặt `p99` quanh `338–354 ms`.
  3. Bẫy "TPS ảo" ở `256 client`: TPS tổng MongoDB tăng từ `673` lên `1.153`, nhưng số đơn `New-Order` thành công thực tế giảm từ `16.385` xuống `15.096` vì `72%` yêu cầu đặt hàng thất bại, còn `Payment` không đụng món nóng chạy bù từ `23.977` lên `54.052`.

### Slide 10: Thực nghiệm 2a (Mục 2.3.1), không bán vượt và TiDB vs MongoDB (1,25 phút)
- **Trên slide:** 3 thẻ KPI phía trên (`7,6× tồn kho!`, `100% VALID`, `0/21 sai`), bảng 3 dòng `p0` ở giữa và 1 dòng chốt phía dưới (`INV1 không đủ → bắt buộc INV2`).
- **Lời nói:** Hai điểm quan trọng từ thí nghiệm đọc rồi ghi đè (`p0`):
  1. Ở lượt tồn `1.000`, MySQL và TiDB đều kết thúc với `s_quantity = 0` (Luật 1 vẫn đạt) vì ứng dụng có câu `if current >= qty`, nhưng 8 client cùng đọc `500` rồi ghi đè `495` làm tổng bán cộng từ `order_line` lên tới `7.629` và `7.586` (vượt `7,6×`). Vì vậy Luật 1 không âm kho là chưa đủ nếu thiếu Luật 2 đối soát từ `order_line`.
  2. TiDB và MongoDB cùng đọc snapshot nhưng cho kết quả trái ngược vì TiDB chế độ `pessimistic` giữ đúng ngữ nghĩa MySQL (`SELECT` đọc snapshot cũ, `UPDATE` chuyển sang current read mà không so xung đột với `start_ts`), còn WiredTiger áp dụng `First-Updater-Wins` hủy ngay giao dịch đến sau bằng `WriteConflict` (`3.075–78.699` lỗi/lượt). Luôn dùng cập nhật nguyên tử có điều kiện `p1`.

### Slide 11: Thực nghiệm 2b (Mục 2.3.2–2.3.3), chịu lỗi `SIGKILL` và đối chứng âm (1,25 phút)
- **Trên slide:** Luồng 4 ô phía trên (`Đơn + ID → ACID → SIGKILL → lookup + UNIQUE ✓`), bảng 3 dòng TiDB AWS `rf=3` bên trái và sơ đồ dọc 4 bước khoảng hở Thiết kế (b) bên phải.
- **Lời nói:** Cửa sổ "DB đã `COMMIT` nhưng ứng dụng chưa ghi `ACK`" ngoài thực tế rất hẹp, nên nhóm dùng `CommitWindowAdapter` chèn trễ ngay sau khi `COMMIT` xong (không đổi ngữ nghĩa giao dịch) để `SIGKILL` đánh trúng trực tiếp `76` và `95` lần trên TiDB AWS `rf=3`, thu được `0` đơn trùng (Rule of Three ≤ `3,9%` và `3,2%`). Khi tắt chống trùng ở đối chứng âm, bộ kiểm thử lập tức bắt được `51` đơn trùng và `56` thanh toán trùng, chứng minh quy trình kiểm định có khả năng phát hiện lỗi thật. Bên phải minh họa khoảng hở nguyên tử của MongoDB Thiết kế (b): nếu `SIGKILL` cắt ngang sau bước `updateOne` trừ `stock` và trước bước `insert` `orders`, khối hoàn kho không bao giờ chạy nên kho mất hàng vĩnh viễn (vi phạm INV2).

### Slide 12: Thực nghiệm 3a (Mục 2.4.1–2.4.2), chia slot và dịch chuyển nút cổ chai (1,5 phút)
- **Trên slide:** Biểu đồ cột `p1 → 27 slot` bên trái; bên phải gồm thẻ số lớn `5,9–8,5×`, bảng tách biến 3 dòng của lô mã `50` và 1 thẻ nhỏ lưu ý pha hết hàng.
- **Lời nói:** Chia tồn kho nóng thành `27 slot` kết hợp cấp mã đơn theo lô `50` nâng số đơn đặt thành công lên `6,4–8,5×` trên cả 3 hệ mà vẫn nằm gọn trong giao dịch ACID (`100% VALID`), đưa `p99` MongoDB từ `338 → 114 ms` và tỉ lệ hủy từ `15,8% → 0,2%`. Bảng tách biến chứng minh nguyên lý dịch chuyển nút cổ chai: ở `N = 1`, cấp mã theo lô không giúp MySQL/TiDB vì dòng `stock` đang bóp nghẽn tuyệt đối; khi chia `9 slot` giải tỏa `stock`, bộ đếm `district.d_next_o_id` lập tức trở thành nút thắt kế tiếp và lô `50` kéo TPS tăng thêm `1,23–2,50×`. Với pha cạn kho và hết hàng, nhóm chỉ rõ rủi ro phân mảnh cùng `11.600` deadlock/phút khi dò vòng tròn ở `REPEATABLE READ`, xử lý trong sản xuất bằng cách chọn `N` thích ứng theo `S / q_max` và dò dự phòng theo thứ tự tăng dần (`0..N-1`) hoặc `READ COMMITTED` / `SKIP LOCKED` kèm cờ `sold_out`.

### Slide 13: Thực nghiệm 3b (Mục 2.4.3–2.4.4), khi nào chi phí vượt lợi ích (1,5 phút)
- **Trên slide:** Trái là 3 thẻ số lớn về độ nhạy ngưỡng điều tiết `p3` (`327 → 67 ms`, `−22% → −48%`, `1.800 / 2.034`); phải là lưới 2×2 cơ chế riêng (`+69% đơn ✓`, `−10% đơn ✗`, `9,9× TPS ⚠`, `−91% TPS ✗`).
- **Lời nói:** Thí nghiệm độ nhạy ngưỡng `mysql-p3sens` chứng minh cú sụt `22–48%` của `p3` trên MySQL xuất phát từ ngưỡng cứng `500 ms` thấp hơn `p99` tự nhiên (`555 ms` ở `1.800/s`, `1.736 ms` ở `2.200/s`), khiến AIMD liên tục cắt giới hạn đồng thời xuống `1–2`. Khi nới ngưỡng lên `1.000–2.000 ms`, MySQL khôi phục ngang `p2`, còn trên MongoDB (`p99` nền `< 500 ms`) thì `p3` cắt `p99` xuống `67 ms`. Bên phải tách rõ tối ưu thật (`Stored Procedure +69%` cả đơn đặt nhờ rút ngắn thời gian giữ khóa) khỏi bẫy TPS ảo (`NOWAIT +72%` TPS tổng nhưng giảm `10%` đơn đặt do `65%` lỗi `3572`), làm rõ con số `9,9×` của Thiết kế (b) đến chủ yếu từ bỏ giao dịch đa tài liệu (cận dưới ở `78%` CPU loadgen), và TiDB lạc quan sụp `−91%` ở pha Prewrite (chỉ `63` đơn/60s).

### Slide 14: Thực nghiệm 4a (Mục 2.5.1), TiDB chia slot trước, thêm máy sau (1,25 phút)
- **Trên slide:** Biểu đồ ma trận `2×2` (2 lần dựng cụm độc lập) bên trái; bên phải là 3 thẻ hệ số (`1,22–1,29×`, `1,37–1,44×`, `3,44–3,80×`) và 1 thanh `AUTO_RANDOM 2,20× → 2,82×`.
- **Lời nói:** Lặp qua 2 lần dựng cụm độc lập với phân bố Region kiểm soát qua PD API, ma trận `2×2` khẳng định mở rộng ngang không tự phá điểm nóng đơn khóa. Thêm `1 → 3 TiKV` mà giữ `p1` chỉ tăng `1,22–1,29×` vì mọi ghi kẹt trên 1 Region Leader (`CPU 66/123/63%`, không nút nào chạm trần). Chỉ chia `27 slot` trên `1 TiKV` cũng chỉ tăng `1,37–1,44×` vì `136` Region dồn lên 1 nút chạm trần `200% CPU`. Chỉ khi kết hợp cả hai (rải `46/45/45` Region sang 3 TiKV), mở rộng riêng của việc thêm máy nhảy lên `2,51–2,64×` và hiệu ứng tương tác tổng đạt `3,44–3,80×`. Tương tự, `AUTO_RANDOM` xóa điểm nóng cuối bảng `orders`, nâng hệ số mở rộng từ `2,20×` lên `2,82×`.

### Slide 15: Thực nghiệm 4b (Mục 2.5.2–2.5.3), thuế chịu lỗi `rf=3` qua chu trình ABA (1 phút)
- **Trên slide:** Biểu đồ cột chu trình đảo thứ tự ABA (`rf=3 → rf=1 → rf=3`) bên trái; 3 thẻ icon bên phải (`−25% → −47%`, `200% CPU vs 48% Đĩa`, `Đơn nhiều kho 1.455–1.746`).
- **Lời nói:** Để tách ảnh hưởng của replication khỏi trôi hiệu năng cụm, nhóm đo đảo thứ tự `rf=3 → rf=1 → rf=3` trong cùng một phiên (`45` lượt `VALID`). Cả `8/8` phép so sánh tải ghi lan rộng xác nhận `rf=3` giảm `25–47%` TPS. Prometheus và `iostat` chỉ rõ nguyên nhân: `raft commit_log` tăng `39–61%` và CPU cả 3 TiKV (`2 vCPU/nút`) chạm trần `197–200%`, trong khi ổ đĩa EBS chỉ dùng `39–48%` (`w_await` `1,1–1,5 ms`). Riêng cấu hình B (hot SKU `p1`) đảo chiều do PD đổi vị trí Region nóng nên nhóm chủ động rút con số `−33%` trước đó. Với đơn nhiều kho (`1–4` kho), không thấy chi phí vượt nhiễu vì đơn 1 kho vốn đã ghi 5 bảng (đã đi qua 2PC) trong cùng 1 AZ độ trễ `0,15 ms`.

### Slide 16: Mở rộng (Mục 2.6, phần phụ), đổi lược đồ khi đang bán hàng và demo nhẹ (1–1,5 phút)
- **Trên slide:** 1 slide duy nhất gồm 2 thẻ E1 (`57 s → 2 s ✓`, `TiDB 0 s ✓`), bảng 3 dòng E2 (`Eager` vs `Batch 1.000` vs `Lazy`), quy trình 4 bước và hộp demo nhẹ 30–40 giây trên MySQL.
- **Lời nói:** Phần mở rộng Mục 2.6 khảo sát thêm 2 cột chiết khấu lên bảng `order_line` gần 3 triệu dòng ngay lúc đang bán hàng (`159/159 VALID`, sơ bộ Docker). Kết quả E1 phơi bày bẫy Metadata Lock trên MySQL: 1 giao dịch đọc mở `60 s` làm `ALTER ... INSTANT` treo cả bảng `57 s`; đặt `lock_wait_timeout = 3` kèm retry hạ xuống `2 s`, trong khi TiDB giữ `0 s` đóng băng. Ở pha chuyển 3 triệu dòng cũ, Batch `1.000` nghỉ `20 ms` giữ TPS cao nhất cả 3 hệ và tránh biến đọc thành `fsync` chậm `35–51×` như Lazy ở tầng ứng dụng. *(Nếu còn dư 30–40 giây, chuyển sang MySQL Workbench chạy nhanh demo nhẹ 4 bước ở Mục 3 bên dưới.)*

### Slide 17: Khuyến nghị triển khai và bốn giới hạn phạm vi (1 phút)
- **Trên slide:** Bảng khuyến nghị 5 dòng gọn bên trái và 4 thẻ icon giới hạn bên phải (`Chưa failover DB`, `Docker sơ bộ · rf=1`, `Chưa TTL & Redis`, `Phụ thuộc chia 24 vCPU`).
- **Lời nói:** Ma trận bên trái tổng hợp lựa chọn theo từng kịch bản kèm đúng phần đánh đổi kỹ thuật, đồng nhất với liên hệ Shopify, Shopee, Alibaba Cloud. Nhóm đồng thời nêu thẳng 4 giới hạn phạm vi để không ngoại suy quá dữ liệu đã đo.

### Slide 18: Ba kết luận chính và Hỏi đáp (30 giây)
- **Trên slide:** Tiêu đề cảm ơn, giấy note `Hỏi & đáp · Nhóm 16` và thẻ 3 kết luận 1 dòng ngắn gọn.
- **Lời nói:** Nhóm chốt lại ba điểm chính: phá điểm nóng dữ liệu trước khi thêm máy, đánh giá bằng số đơn thành công kèm kiểm định 3 luật và đối chứng âm thay vì nhìn TPS tổng, và luôn định lượng rõ biên đánh đổi của từng kỹ thuật. Cảm ơn cô và các bạn đã lắng nghe, nhóm sẵn sàng trả lời câu hỏi phản biện.

## 3. Hướng dẫn demo nhẹ cho Slide 16 (30–40 giây, tùy chọn)

Chỉ bật sẵn **1 hệ duy nhất (MySQL 8.4)** để minh họa trực quan bẫy Metadata Lock trong dưới 40 giây (nếu sát mốc 14 phút, dùng ngay số liệu trên Slide 16 và để dành lệnh này cho phần Q&A):

1. **Chuẩn bị trước giờ bảo vệ:** Chạy `docker compose -f docker/compose.mysql.yml up -d`, mở sẵn 4 kết nối độc lập từ màn hình Home của MySQL Workbench (`127.0.0.1:13306`, `read time out = 300s`, font `16 pt`) và tạo sẵn dữ liệu mẫu `demo_ose` (xem mục D1 trong [`docs/demo.md`](demo.md)).
2. **Thao tác nhanh 4 bước:**
   - Kết nối 1: `USE demo_ose; BEGIN; SELECT * FROM order_line LIMIT 1;` (không commit).
   - Kết nối 2: `USE demo_ose; ALTER TABLE order_line ADD COLUMN ol_discount BIGINT NULL, ADD COLUMN ol_mig_state VARCHAR(16) NOT NULL DEFAULT 'UNMIGRATED', ALGORITHM=INSTANT;` -> thấy lệnh bị treo.
   - Kết nối 3: `USE demo_ose; SELECT * FROM order_line WHERE ol_o_id = 1001;` -> khách mua hàng bị treo theo.
   - Kết nối 4: truy vấn `performance_schema.metadata_locks` hiện 3 dòng `SHARED_READ GRANTED`, `EXCLUSIVE PENDING`, `SHARED_READ PENDING`.
   - Hủy Kết nối 2 (Kết nối 3 chạy xong ngay), rồi chạy lại với `SET SESSION lock_wait_timeout = 3;` -> báo `Error 1205` sau đúng 3 giây và trả luồng.
3. **Dọn dẹp sau khi bảo vệ:** `DROP DATABASE IF EXISTS demo_ose;` và `docker compose -f docker/compose.mysql.yml stop`.
