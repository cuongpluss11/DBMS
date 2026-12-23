# ĐÁNH GIÁ SLIDE & KỊCH BẢN MỚI — CƠ SỞ LÝ THUYẾT, GIẢI MÃ SỐ LIỆU & ĐÁNH ĐỔI BẢO VỆ BTL

> **Đề tài:** Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB  
> **Học phần:** Hệ quản trị cơ sở dữ liệu — Khoa CNTT, Trường Đại học Công nghệ – ĐHQGHN (UET–VNU)  
> **Giảng viên hướng dẫn:** TS. Nguyễn Thị Cẩm Vân  
> **Nhóm 16:** Nguyễn Mạnh Cường (`24020052`), Hoàng Xuân Lực (`24020214`), Tạ Duy Anh (`24020025`)  
> **Đối tượng đánh giá & đối chiếu:**
> - Bản slide mới: `Nhom16_FlashSale_new.pptx` (**35 slide** = 29 slide chính + 6 slide hỏi đáp phản biện)
> - Kịch bản thuyết trình mới: `Kich_ban_Nhom16.md` (dự kiến **20:00**, 3.494 từ cho 29 slide chính)
> - Đối chiếu nguồn gốc: Báo cáo chính Nhóm 16 (Mục 1.1–2.7), Phụ lục C/D/E, Tài liệu đề xuất `MRVs & Chiller`, và dữ liệu thô + mã nguồn tại [cuongpluss11/DBMS](https://github.com/cuongpluss11/DBMS)

---

## MỤC LỤC NHANH

1. [Phần 1 — Đánh giá toàn diện bản Slide mới & Kịch bản thuyết trình mới](#phần-1--đánh-giá-toàn-diện-bản-slide-mới--kịch-bản-thuyết-trình-mới)
   - [1.1. Những cải tiến mạnh so với bản cũ (23 → 29 slide chính)](#11-những-cải-tiến-mạnh-so-với-bản-cũ-23--29-slide-chính)
   - [1.2. Các điểm yếu, rủi ro và lỗi kỹ thuật cần xử lý trước giờ bảo vệ](#12-các-điểm-yếu-rủi-ro-và-lỗi-kỹ-thuật-cần-xử-lý-trước-giờ-bảo-vệ)
   - [1.3. Chấm điểm tổng hợp & Bảng phân bổ lại thời gian (18:45 có đệm)](#13-chấm-điểm-tổng-hợp--bảng-phân-bổ-lại-thời-gian-1845-có-đệm)
2. [Phần 2 — Cơ sở lý thuyết, Giải mã từng con số & Đánh đổi cho từng Slide chính (Slide 01 → Slide 29)](#phần-2--cơ-sở-lý-thuyết-giải-mã-từng-con-số--đánh-đổi-cho-từng-slide-chính-slide-01--slide-29)
   - [Cụm A: Mở đầu, Bài toán & Mục tiêu (Slide 01–04)](#cụm-a-mở-đầu-bài-toán--mục-tiêu-slide-0104)
   - [Cụm B: Kiến trúc 3 DBMS, Thiết kế Workload, Hạ tầng & Ba luật kiểm định (Slide 05–08)](#cụm-b-kiến-trúc-3-dbms-thiết-kế-workload-hạ-tầng--ba-luật-kiểm-định-slide-0508)
   - [Cụm C: Chẩn đoán nghẽn & Kiểm chứng tính đúng đắn ACID (Slide 09–13)](#cụm-c-chẩn-đoán-nghẽn--kiểm-chứng-tính-đúng-đắn-acid-slide-0913)
   - [Cụm D: Giải pháp giảm nghẽn & Cơ chế đặc thù từng DBMS (Slide 14–19)](#cụm-d-giải-pháp-giảm-nghẽn--cơ-chế-đặc-thù-từng-dbms-slide-1419)
   - [Cụm E: Kiến trúc phân tán TiDB, Mở rộng TiKV, 2PC & Sao chép 1–3 bản sao (Slide 20–23)](#cụm-e-kiến-trúc-phân-tán-tidb-mở-rộng-tikv-2pc--sao-chép-13-bản-sao-slide-2023)
   - [Cụm F: Đổi lược đồ trực tuyến & Chuyển dữ liệu cũ (Slide 24–25)](#cụm-f-đổi-lược-đồ-trực-tuyến--chuyển-dữ-liệu-cũ-slide-2425)
   - [Cụm G: Khuyến nghị, Giới hạn, Liên hệ thực tiễn & Tổng kết (Slide 26–29)](#cụm-g-khuyến-nghị-giới-hạn-liên-hệ-thực-tiễn--tổng-kết-slide-2629)
3. [Phần 3 — Phân tích sắc bén 6 Slide Phản biện dự phòng (Slide 30 → Slide 35)](#phần-3--phân-tích-sắc-bén-6-slide-phản-biện-dự-phòng-slide-30--slide-35)
4. [Phần 4 — Ma trận Đánh đổi Tổng hợp, Ranh giới Khoa học & Chiến thuật Bảo vệ](#phần-4--ma-trận-đánh-đổi-tổng-hợp-ranh-giới-khoa-học--chiến-thuật-bảo-vệ)

---

## PHẦN 1 — ĐÁNH GIÁ TOÀN DIỆN BẢN SLIDE MỚI & KỊCH BẢN THUYẾT TRÌNH MỚI

### 1.1. Những cải tiến mạnh so với bản cũ (23 → 29 slide chính)

So với bản cũ trong repo (`docs/Nhom16_FlashSale.pptx` — 23 slide chính + 6 hỏi đáp), bản mới (`Nhom16_FlashSale_new.pptx` — 29 slide chính + 6 hỏi đáp) là một bước nâng cấp lớn về mặt sư phạm và tư duy kỹ thuật:

1. **Tách mạch "Cơ chế nội tại → Bằng chứng thực nghiệm" rất rõ ràng ở 6 chủ đề nặng:**
   - **Lost Update:** tách thành Slide 10 (sơ đồ timeline A/B đọc-ghi đè) → Slide 11 (bảng đối soát AWS `7.629` / `7.586` / `1.000`).
   - **Mất ACK sau COMMIT:** tách thành Slide 12 (sơ đồ sequence Khách–App–DBMS) → Slide 13 (3 lớp bảo vệ + bảng TiDB `76 / 95 / 107`).
   - **Cấp mã đơn theo lô:** tách thành Slide 15 (sơ đồ dịch chuyển nút thắt sang `d_next_o_id`) → Slide 16 (bảng tách biến `N=1` vs `N=9`).
   - **Điều tiết AIMD:** tách thành Slide 17 (sơ đồ tải vòng mở + công thức AIMD) → Slide 18 (bảng độ nhạy ngưỡng `500 ms / 1s / 2s`).
   - **Mở rộng TiDB:** tách thành Slide 20 (kiến trúc 3 tầng TiDB/PD/TiKV) → Slide 21 (bảng 2×2 hệ số mở rộng & CPU TiKV).
   - **Đổi lược đồ trực tuyến:** tách thành Slide 24 (DDL gốc + MDL + Expand-Migrate-Contract) → Slide 25 (so sánh 3 chiến lược Eager/Batch/Lazy).
   - **Giá trị khi bảo vệ:** Hội đồng không còn bị "ngộp chữ" trong 1 slide nhồi vừa sơ đồ vừa bảng số liệu, và người thuyết trình có thể dừng đúng slide sơ đồ để giải thích cơ chế khi bị ngắt hỏi.

2. **Độ chính xác toán học và tính truy xuất nguồn đạt mức rất cao:**
   - Kiểm tra tự động toàn bộ hơn 40 tỉ lệ phần trăm, hệ số tăng tốc, số lượng đơn và độ trễ xuất hiện trên cả 35 slide đối chiếu với Báo cáo chính (Mục 2.1–2.7), Phụ lục C/D và tệp thô `results/official/` (kết hợp `scripts/verify_doc_numbers.py`: **285/285 ô = 0 sai lệch**): **mọi con số chính đều khớp đến hàng thập phân** (không có lỗi cộng trừ hay bịa số).

3. **Kỷ luật khoa học sắc bén — tự rào trước hầu hết lỗ hổng dễ bị bắt bẻ:**
   - Slide 09 chủ động ghi *"Chưa đo trực tiếp thời gian chờ tại từng Region của TiDB"*.
   - Slide 13 & 26 ghi thẳng *"Mới tiêm lỗi tiến trình ứng dụng, chưa đo failover DB"*.
   - Slide 22 ghi rõ *"Chưa cô lập Async Commit/1PC; đơn 1 kho vẫn có thể đa Region; không coi bảng này là chi phí thuần 2PC"*.
   - Slide 23 có khung cảnh báo riêng **`rf=3 ≠ Backup`** (nhấn mạnh lỗi logic/xóa nhầm bị nhân bản sang cả 3 bản sao) — đây là điểm ăn điểm rất mạnh về tư duy vận hành DBMS.
   - Slide 25 gắn nhãn trung thực *"Docker sơ bộ, không suy rộng thành bảo đảm production"*.
   - Slide 33 phân tách rạch ròi *"cận lý thuyết `N × (q - 1)`"* và *"mô phỏng riêng (chưa chạy trên DBMS)"*.

---

### 1.2. Các điểm yếu, rủi ro và lỗi kỹ thuật cần xử lý trước giờ bảo vệ

Dù nội dung rất chắc, khi phân tích định lượng kịch bản, cấu trúc XML của file `.pptx` và đối chiếu chéo với dữ liệu thô, có **6 vấn đề thực tế** cần nắm rõ (và sửa nếu còn thời gian, hoặc chủ động kiểm soát bằng lời nói):

#### Vấn đề 1 [Rủi ro cao nhất]: Kịch bản 20:00 KHÔNG CÓ ĐỆM và 8 slide bị nén tốc độ nói quá nhanh
Phân tích định lượng toàn bộ 29 slide chính trong `Kich_ban_Nhom16.md`:
- Tổng cộng **3.494 từ tiếng Việt** phân bổ trong đúng **1.200 giây (20:00)** → tốc độ trung bình **174,7 từ/phút** — **chưa trừ 35–45 giây chết cho 28 lần chuyển slide và chỉ tay lên bảng/biểu đồ**.
- Tốc độ nói thuyết trình kỹ thuật rõ ràng, nhấn nhá được số liệu bằng tiếng Việt chỉ nên nằm trong khoảng **135–155 từ/phút**. Nếu đọc đúng kịch bản hiện tại ở tốc độ tự nhiên ~150 từ/phút + chuyển slide, bài nói sẽ mất **23 phút 30 giây – 24 phút**, tức **vượt trần 20 phút khoảng 3,5–4 phút** và có nguy cơ bị hội đồng cắt ngang ngay phần Tổng kết (Slide 26–28)!
- **Các điểm nghẽn nói quá nhanh cụ thể:**

| Slide | Thời lượng kịch bản | Số từ | Tốc độ ép (từ/phút) | Rủi ro thực tế |
| :--- | :---: | :---: | :---: | :--- |
| **Slide 28** (Tổng kết 4 RQ) | 35 s | 145 từ | **248,6 wpm** | Đọc dồn số liệu phút cuối, mất uy lực chốt bài |
| **Slide 23** (TiDB `rf=3` vs `rf=1`) | 55 s | 227 từ | **247,6 wpm** | Slide kỹ thuật dày nhất bị ép nói gấp gấp rưỡi bình thường |
| **Slide 27** (Đóng góp & thực tiễn) | 30 s | 121 từ | **242,0 wpm** | Lướt quá nhanh Shopify/Shopee/Alibaba Cloud |
| **Slide 02** (Nội dung trình bày) | 15 s | 54 từ | **216,0 wpm** | Mở màn đã phải chạy tốc độ |
| **Slide 03** (Bài toán 11/11) | 40 s | 138 từ | **207,0 wpm** | Chưa đủ nhịp tạo kịch tính bài toán |
| **Slide 04** (4 câu hỏi) | 25 s | 85 từ | **204,0 wpm** | Khán giả chưa kịp nhớ 4 câu hỏi |
| **Slide 14** (Chia slot tồn kho) | 45 s | 153 từ | **204,0 wpm** | Vừa giải thích hình 4 slot vừa đọc số 5,9–8,5× dễ vấp |
| **Slide 01** (Mở đầu) | 15 s | 49 từ | **196,0 wpm** | Chào hỏi vội vàng |

> **Khuyến nghị hành động:** Cắt bớt ~450–500 từ lặp ý (đặc biệt ở Slide 02, 03, 14, 23, 27, 28), khôi phục **bảng mốc kiểm tra thời gian (checkpoint)** như kịch bản cũ, và đặt mục tiêu kết thúc ở **18:45** (giữ **1:15 đệm** cho chuyển slide/lấy hơi).

#### Vấn đề 2 [Lỗi kỹ thuật file PPTX]: 4 liên kết mồ côi (orphan relationships) & đánh số hình lệch
Kiểm tra trực tiếp cấu trúc OOXML của `Nhom16_FlashSale_new.pptx`:
1. **Orphan relationships (tàn dư khi tách slide từ bản cũ):**
   - `Slide 20` (`slide16.xml`) và `Slide 21` (`slide34.xml`) vẫn còn liên kết `Rc7817238e7de4a8a -> charts/chart3.xml` trong file `.rels`, nhưng `chart3.xml` **không còn được tham chiếu trong XML hiển thị** (bản cũ có biểu đồ cột 2 lần dựng cụm, bản mới đã đổi thành sơ đồ + bảng). Không gây lỗi hiển thị PowerPoint nhưng làm phình file; quan trọng hơn là **cần kiểm tra lại Slide 21** xem nhóm cố tình bỏ biểu đồ cột để dùng bảng (gọn hơn) hay vô tình mất biểu đồ.
   - `Slide 24` (`slide19.xml`) và `Slide 25` (`slide35.xml`) còn liên kết mồ côi tới `../media/image9.png`.
2. **Đánh số hình không nhất quán:**
   - **Slide 14** ghi chú thích `"Hình 2. AWS, 64 khách cùng mua một món..."`, nhưng **Slide 09** (biểu đồ cột đầu tiên, `chart1.xml`) lại **không hề có nhãn `"Hình 1"`**. Nên bỏ chữ `"Hình 2."` ở Slide 14 (ghi thẳng `"AWS, 64 khách..."` đồng bộ với các slide khác) hoặc thêm `"Hình 1."` ở Slide 09.

#### Vấn đề 3 [Nhất quán ví dụ minh họa]: Slide 10 và Slide 30 dùng hai ví dụ Lost Update khác nhau
- **Slide 10** (phần chính): Kho còn **5**, khách A mua **4**, khách B mua **4** → cả hai đọc 5, ghi đè **1** → sổ bán **8**, kho giảm **4**.
- **Slide 30** (Hỏi đáp 1/6 — Nhóm 11): Kho còn **10**, khách A mua **3**, khách B mua **5** → A ghi **7**, B ghi đè **5** → sổ bán **8**, kho giảm **5**.
- **Đánh giá:** Cả hai ví dụ đều đúng toán học, nhưng **Slide 30 hay hơn Slide 10** ở chỗ hai giá trị ghi đè khác nhau (`7` rồi bị ghi đè thành `5`) nên người nghe thấy rõ ngay việc ghi đè của B đã xóa sạch dấu vết của A (còn Slide 10 cả hai cùng ghi `1`, dễ khiến người nghe nhầm là ghi cùng một giá trị). Khi trình bày, nhớ không nói nhầm số giữa hai slide!

#### Vấn đề 4 [Tinh tế số liệu]: Phân biệt `retry_pct = 44,3%` (Slide 19 & 32) với `abort_pct = 26,0%` (Bảng C.3.3)
- Trên Slide 19 và Slide 32 (`MongoDB, 128 khách, một món`), slide ghi **`Tỷ lệ thử lại: 44,3% → 0%`**.
- Trong Báo cáo/Phụ lục C (Bảng C.3.3), cột hiển thị là **`Abort: 26,0% → 0,0%`**.
- **Đối chiếu tệp thô `results/official/2.2-aws/mongo/runs/*/result.json`:** Cả hai con số đều **hoàn toàn chính xác**, đo hai đại lượng khác nhau:
  - `retry_pct = 44,35%` (làm tròn `44,3%`): tỷ lệ yêu cầu phát sinh ít nhất 1 lần thử lại (`123.315` lượt retry trong 60s). Ở MongoDB nhúng (`design=b`), `retry_pct = 0,027%` (`~137` lượt retry, làm tròn `0%`).
  - `abort_pct = 25,95%` (làm tròn `26,0%`): tỷ lệ yêu cầu thất bại hẳn sau khi dùng hết tối đa 5 lần retry. Ở MongoDB nhúng, `abort_pct = 0,0%`.
- **Cảnh báo bảo vệ:** Nếu thầy/cô mở Bảng C.3.3 thấy `26,0%` rồi hỏi *"Sao báo cáo ghi 26% mà slide ghi 44,3%?"*, chỉ cần trả lời ngay sự khác biệt giữa **tỷ lệ phải thử lại (`retry_pct`)** và **tỷ lệ hủy cuối cùng sau 5 lần thử lại (`abort_pct`)** — cực kỳ sắc bén!

#### Vấn đề 5 [Thiếu một ý đắt ở Slide 31]: Bỏ sót `~6.732 deadlock/phút` trên TiDB ở pha hết hàng
- Slide 31 (Hỏi đáp 2/6 — Nhóm 1) nêu rất tốt bảng từ chối khi hết hàng (`MySQL: 33.000 → 24.000`, `MongoDB: 27.500 → 19.000`, `TiDB: 21.000 → 2.400`) và giải thích `11.600 deadlock/phút` trên MySQL.
- Tuy nhiên, nếu hội đồng nhìn vào bảng và hỏi: *"Tại sao MySQL có 11.600 deadlock mà chỉ giảm từ 33.000 xuống 24.000 (−27%), trong khi TiDB lại sập gần 9 lần từ 21.000 xuống 2.400 (−88%)?"* — kịch bản hiện tại **chưa chuẩn bị câu trả lời**!
- **Dữ liệu thô trả lời thẳng câu hỏi đó:** Trên `tidb3` `p2` ở lượt tồn `1.000`, TiDB **cũng phát sinh `6.156–7.211` (trung vị `6.732`) deadlock/phút** do cùng lỗi dò vòng tròn ở `REPEATABLE READ` pessimistic; nhưng khác MySQL (phát hiện deadlock cục bộ trong RAM tức thì), TiDB phải chạy **phát hiện deadlock phân tán qua mạng (Deadlock Detector trên Leader của Region đầu tiên)** kèm 9 vòng RPC qua TiKV, khiến mỗi giao dịch bị kẹt rất lâu và ~505 yêu cầu `New-Order` cạn sạch 5 lần retry trước khi kịp báo `out_of_stock` (`2.439` `out_of_stock` so với `2.944` `Payment`)!

#### Vấn đề 6 [Cấu trúc bảng trùng lặp nhưng lệch độ chi tiết]: Slide 18 vs Slide 35
- Slide 18 (chính) chỉ có 3 cột (`Không điều tiết`, `500 ms`, `Nới ngưỡng`: chỉ hiện `1s` cho 1.800 và `2s` cho 2.200).
- Slide 35 (Hỏi đáp 6/6) bổ sung thêm hàng **`1.000 ms` ở tải 2.200** (`1.908 TPS / 2.128 ms / 12,8% từ chối`), cho thấy rõ quy luật chuyển tiếp mượt từ `500 ms → 1.000 ms → 2.000 ms`. Điều này tốt, chỉ cần người thuyết trình nhớ bật Slide 35 nếu bị hỏi về điểm trung gian `1.000 ms` ở tải `2.200`.

---

### 1.3. Chấm điểm tổng hợp & Bảng phân bổ lại thời gian (18:45 có đệm)

| Tiêu chí đánh giá | Điểm (/10) | Nhận xét cốt lõi |
| :--- | :---: | :--- |
| **Mạch kể chuyện & bố cục slide** | **9,0 / 10** | Tách rất khéo "Cơ chế → Số liệu"; 4 câu hỏi đầu (Slide 04) khớp 1-1 với tổng kết (Slide 28) |
| **Độ chính xác & truy xuất số liệu** | **9,5 / 10** | 100% tỉ lệ khớp báo cáo và dữ liệu thô AWS (`0/285` sai lệch); dẫn nguồn bảng rõ từng slide |
| **Chiều sâu kỹ thuật DBMS** | **9,0 / 10** | Nêu đúng bản chất 2PL, WriteConflict, Percolator 2PC, Multi-Raft CPU bound, MDL, `rf=3 ≠ Backup` |
| **Tính trung thực & nhận diện đánh đổi** | **9,5 / 10** | Không tô hồng kết quả; chủ động chỉ ra TPS ảo, giới hạn Docker/failover, cận lý thuyết vs đo thật |
| **Chất lượng kỹ thuật file PPTX** | **8,0 / 10** | Gọn đẹp nhưng còn 4 orphan rels (`chart3.xml`, `image9.png`) và nhãn `"Hình 2"` mồ côi ở Slide 14 |
| **Thời lượng & nhịp nói kịch bản** | **7,0 / 10** | **Điểm yếu lớn nhất:** 3.494 từ / 20:00 không đệm, 8 slide vượt 195–248 wpm → nguy cơ quá giờ 3–4 phút |

#### Bảng mốc thời gian đề xuất (Mục tiêu **18:45**, giữ **1:15 đệm** trước trần 20:00)

| Mốc cộng dồn | Cụm Slide | Thời lượng đề xuất | Mục tiêu cắt gọn từ kịch bản gốc |
| :---: | :--- | :---: | :--- |
| **00:00 – 01:35** | Slide 01–04 (Mở đầu, Bài toán, 4 RQ) | 1:35 | Giữ nguyên thời lượng nhưng rút ~60 từ thừa ở Slide 02–03 để nói ~150 wpm |
| **01:35 – 04:30** | Slide 05–08 (3 DBMS, TPC-C, Hạ tầng, 3 Luật) | 2:55 | Không đọc lặp bảng Slide 05; nhấn mạnh "đọc không chặn ghi, nhưng Flash-sale là ghi–ghi" |
| **04:30 – 07:45** | Slide 09–13 (Nghẽn, Lost Update, Mất ACK) | 3:15 | Slide 10–11 nói gọn theo sơ đồ; không đọc lại từng dòng bảng |
| **07:45 – 12:15** | Slide 14–19 (Chia slot, Lô mã, AIMD, Đặc thù) | 4:30 | Rút ~80 từ ở Slide 14 & 19; đọc thẳng số cốt lõi và 1 câu đánh đổi mỗi hệ |
| **12:15 – 15:45** | Slide 20–23 (Kiến trúc TiDB, TiKV, 2PC, `rf=3`) | 3:30 | **Bù thêm +15 s cho Slide 23** (70 s thay vì 55 s) và rút ~60 từ lặp ở Slide 23 để hạ từ 248 → ~145 wpm |
| **15:45 – 17:15** | Slide 24–25 (Online DDL & Migration) | 1:30 | Giữ nhịp 40 s + 50 s; nhấn mạnh "sơ bộ Docker" trong 1 câu ngắn |
| **17:15 – 18:45** | Slide 26–29 (Giới hạn, Thực tiễn, Tổng kết, Cảm ơn) | 1:30 | Cắt ~100 từ ở Slide 27–28 (không đọc lại toàn bộ số liệu đã nói, chỉ đọc câu chốt từng RQ) |
| **18:45 – 20:00** | **Quỹ dự phòng (Buffer)** | **1:15** | Bù chuyển slide, chỉ tay lên hình, hít thở hoặc sự cố máy chiếu |

---

## PHẦN 2 — CƠ SỞ LÝ THUYẾT, GIẢI MÃ TỪNG CON SỐ & ĐÁNH ĐỔI CHO TỪNG SLIDE CHÍNH (SLIDE 01 → SLIDE 29)

> **Cách đọc phần này:** Mỗi slide gồm đúng 4 lớp: **(1) Mục tiêu & nhận xét slide**, **(2) Cơ sở lý thuyết DBMS vững chắc**, **(3) Giải mã TỪNG con số/số liệu trên slide**, và **(4) Hạn chế, Đánh đổi & Mũi phản công khi bị hỏi xoáy**.

---

### Cụm A: Mở đầu, Bài toán & Mục tiêu (Slide 01–04)

#### Slide 01 — Mở đầu và giới thiệu đề tài (`00:00–00:15`)
- **Mục tiêu & Nhận xét:** Khẳng định ngay hai từ khóa xung đột của đề tài: *chốt đơn thật nhanh* vs *tuyệt đối không sai tồn kho*, và 3 họ kiến trúc DBMS. Kịch bản 49 từ / 15 s (196 wpm) hơi gấp — nên nói chậm lại trong 20 s để lấy phong thái tự tin.
- **Cơ sở lý thuyết nền tảng:**
  - Phân loại 3 thế hệ hệ quản trị giao dịch (OLTP): **RDBMS truyền thống** (MySQL/InnoDB — chuẩn ACID cục bộ, mở rộng dọc), **NoSQL hướng tài liệu** (MongoDB/WiredTiger — mô hình BSON linh hoạt, từng đánh đổi ACID lấy tốc độ rồi bổ sung multi-document ACID từ v4.0), và **NewSQL phân tán** (TiDB — giữ giao diện SQL + ACID đầy đủ nhưng tách tầng tính toán và tầng lưu trữ KV phân tán theo hướng Google Spanner/F1).
- **Giải mã con số / định danh:**
  - **3 kiến trúc:** MySQL `8.4.8 LTS` (RDBMS, đóng vai trò hệ đối chứng chuẩn), MongoDB `8.0.20` (NoSQL Community), TiDB `v8.5.7 LTS` (NewSQL).
- **Hạn chế & Mũi phản công:** Nếu bị hỏi *"Tại sao không chọn PostgreSQL hay Redis?"* → Trả lời rõ: đề bài khảo sát đối chiếu 3 họ **CSDL lưu trữ bền vững (persistent DBMS)** gồm RDBMS (MySQL làm chuẩn đối chứng vì cực phổ biến ở e-commerce như Shopify/Shopee), NoSQL (MongoDB) và NewSQL (TiDB); Redis là lớp đệm RAM không phải DBMS chính (được đối chiếu về mặt nguyên lý ở Slide 27 với Alibaba Cloud Tair).

---

#### Slide 02 — Nội dung trình bày (`00:15–00:30`)
- **Mục tiêu & Nhận xét:** Vẽ bản đồ 5 chặng cho hội đồng. Kịch bản 54 từ / 15 s (216 wpm) quá vội — chỉ cần 1 câu 25–30 từ (12–15 s): *"Bài trình bày đi theo 5 chặng: đặt bài toán, thiết kế đo công bằng trên 3 DBMS, chẩn đoán nghẽn và kiểm chứng ACID, các giải pháp tối ưu – mở rộng TiDB – đổi lược đồ, rồi chốt khuyến nghị."*
- **Cơ sở lý thuyết:** Quy trình nghiên cứu thực nghiệm hệ thống (*Systems Experimental Methodology*): Định nghĩa bài toán → Chuẩn hóa mốc đo & bất biến đúng đắn → Chẩn đoán nguyên nhân gốc (*Root Cause Analysis*) → Thiết kế can thiệp cô lập từng biến (*Ablation*) → Đánh giá giới hạn & đánh đổi.
- **Giải mã con số:** **5 mục chính** ánh xạ toàn bộ Phần 1 (kiến trúc) và Phần 2 (Mục 2.1–2.7) của Báo cáo chính.

---

#### Slide 03 — Bài toán Flash-sale lúc 0 giờ ngày 11/11 (`00:30–01:10`)
- **Mục tiêu & Nhận xét:** Đặt bối cảnh thực tế làm nổi bật 3 nhóm vấn đề kỹ thuật DBMS: (1) Nghẽn ghi cực đoan, (2) Bán vượt kho & Trùng đơn, (3) Vận hành thực tế (mở rộng ngang, replication, online DDL).
- **Cơ sở lý thuyết:**
  - **Bản chất tải Flash-sale khác OLTP chuẩn:** OLTP thông thường (như TPC-C gốc) có độ phân tán khóa cao (100.000 mặt hàng theo phân phối NURand), nên nhiều giao dịch ít va chạm nhau. Flash-sale là **tải xung đột ghi cực đoan (Extreme Write Contention / Hot-key Contention)** — mọi giao dịch tranh nhau sửa một điểm dữ liệu duy nhất (*point of serialization*). Theo **Định luật Amdahl** ($S(p) = \frac{1}{(1-f) + f/p}$), khi phần tuần tự $(1-f)$ trên 1 dòng tồn kho tiến gần 1, tăng số luồng hay tăng số máy chủ đều không thể tăng thông lượng.
  - **Bài toán phân tán & lỗi một phần (Partial Failure):** Khi ứng dụng và DBMS là hai tiến trình độc lập giao tiếp qua mạng, luôn tồn tại cửa sổ *"commit mơ hồ"* (*ambiguous commit / in-doubt transaction*) — kết quả của định lý Hai vị tướng (*Two Generals' Problem*): khách không thể phân biệt giữa "mất yêu cầu trước commit" và "mất ACK sau commit" nếu không có cơ chế lũy đẳng (*Idempotency*).
- **Giải mã con số:**
  - **`11/11` (0 giờ):** Ví dụ thực tế ngày hội mua sắm cực đại (Singles' Day / BFCM).
  - **`Kho còn 10 bán 12`:** Ví dụ minh họa định tính cho hiện tượng **bán vượt tồn kho (oversell)** do Lost Update (số đo thực tế ở Slide 11 còn nghiêm trọng hơn: kho `1.000` bán tới `7.629`).
  - **`Bảng gần 3 triệu dòng`:** Ám chỉ trực tiếp bảng `order_line` trong bộ dữ liệu TPC-C `W = 10` kho của nhóm, có chính xác **`2.998.678` dòng** (Slide 24).
- **Hạn chế & Đánh đổi:** Đề tài **cô lập tầng giao dịch DBMS bền vững**, không xây dựng tầng CDN/Redis/hàng đợi ở phía trước như sàn thương mại điện tử hoàn chỉnh (xem giới hạn ở Phụ lục E.3). Điều này là chủ đích khoa học để đo đúng bản chất động cơ lưu trữ thay vì đo tốc độ bộ đệm RAM.

---

#### Slide 04 — Mục tiêu và câu hỏi nghiên cứu (`01:10–01:35`)
- **Mục tiêu & Nhận xét:** Chốt 4 câu hỏi nghiên cứu lớn dẫn dắt toàn bộ bài trình bày và ánh xạ 1-1 sang Slide 28. Lưu ý trong Báo cáo chính (Bảng 2.7.1) tách thành 6 câu hỏi nhỏ (tách câu 2 thành "có bán vượt không", "cách giảm nghẽn", "khi nào chi phí vượt lợi ích"); gom thành 4 câu hỏi trên slide giúp khán giả dễ nhớ hơn rất nhiều.
- **Cơ sở lý thuyết:** Bốn câu hỏi bao phủ đủ 4 trụ cột của một HQTCSDL hiện đại: (1) **Concurrency Control** (kiểm soát đồng thời & điểm nghẽn), (2) **ACID Correctness & Optimization** (tính đúng đắn + tối ưu truy cập nóng), (3) **Distributed Consensus & Scaling** (mở rộng ngang + 2PC + Raft), (4) **Online Schema Evolution** (tiến hóa lược đồ không gián đoạn).
- **Giải mã con số:** **4 câu hỏi (`01` → `04`)** tương ứng trực tiếp với các mục Báo cáo: Q1 = Mục 2.2; Q2 = Mục 2.3 & 2.4; Q3 = Mục 2.5; Q4 = Mục 2.6.
- **Hạn chế:** Câu hỏi 3 chỉ khảo sát mở rộng ngang trên **TiDB** (không dựng MySQL Sharding/Vitess hay MongoDB Sharded Cluster), vì đề tài so sánh kiến trúc mặc định/đặc trưng của 3 họ trong cùng ngân sách `24 vCPU`.

---

### Cụm B: Kiến trúc 3 DBMS, Thiết kế Workload, Hạ tầng & Ba luật kiểm định (Slide 05–08)

#### Slide 05 — So sánh kiến trúc MySQL, MongoDB và TiDB (`01:35–02:25`)
- **Mục tiêu & Nhận xét:** Đặt nền móng lý thuyết quan trọng nhất của cả bài: *Cả ba đều dùng MVCC để đọc không chặn ghi, nhưng Flash-sale là xung đột Ghi–Ghi (Write–Write), nên cách xử lý xung đột của 3 động cơ lưu trữ rẽ thành 3 ngả hoàn toàn khác nhau.*
- **Cơ sở lý thuyết chuyên sâu:**
  1. **Tại sao MVCC không giải được xung đột Ghi–Ghi?** MVCC (Multi-Version Concurrency Control) duy trì chuỗi phiên bản quá khứ (MySQL dùng *Undo Log* nối qua `DB_ROLL_PTR`; WiredTiger dùng chuỗi cập nhật trong bộ nhớ/history store; TiKV lưu nhiều bản `(Key, commit_ts)` trong RocksDB). Nhờ đó **Đọc không chặn Ghi** (*Snapshot Read*). Nhưng khi hai giao dịch T1 và T2 **cùng ghi đè cùng 1 bản ghi**, hệ thống bắt buộc phải xác lập một thứ tự toàn phần cho hai phép ghi để bảo toàn tính nhất quán → buộc phải chọn **Khóa bi quan (2PL)** hoặc **Phát hiện xung đột & Hủy (First-Updater-Wins / OCC)**.
  2. **MySQL 8.4.8 (InnoDB):** Lưu bảng dưới dạng **Clustered B+Tree** theo khóa chính. Giao dịch dùng **Strict 2PL (Two-Phase Locking)** cấp dòng: khi cập nhật theo khóa chính, InnoDB lấy khóa độc quyền `X, REC_NOT_GAP` và giữ tới khi `COMMIT`/`ROLLBACK`. Giao dịch đến sau **xếp hàng chờ khóa (blocking)** trong hàng đợi khóa nội bộ.
  3. **MongoDB 8.0.20 (WiredTiger):** Lưu tài liệu BSON trong cấu trúc B-Tree của WiredTiger. Với giao dịch đa tài liệu (`readConcern: "snapshot"`), WiredTiger áp dụng kiểm tra xung đột ghi ở cấp tài liệu theo quy tắc **First-Updater-Wins**: nếu tài liệu đã bị giao dịch khác sửa/khóa kể từ thời điểm snapshot, giao dịch đến sau không chờ lâu mà lập tức bị **hủy (`WriteConflict`, mã lỗi 112)** để ứng dụng thử lại.
  4. **TiDB v8.5.7 (TiDB / PD / TiKV):** Kiến trúc **Compute–Storage Separation**:
     - *TiDB Server:* tầng SQL phi trạng thái, biên dịch SQL → kế hoạch phân tán, điều phối 2PC.
     - *PD (Placement Driver):* cấp dấu thời gian đơn điệu toàn cục **TSO** (nhờ Raft nội bộ của PD) và giữ bản đồ vị trí Region.
     - *TiKV:* tầng lưu trữ KV phân tán trên **RocksDB**, chia dải khóa liên tục thành các **Region** (~96 MiB mặc định). Mỗi Region là một nhóm đồng thuận **Multi-Raft** độc lập (1 Leader nhận ghi, các Follower sao chép). Giao dịch đa khóa dùng **Percolator 2PC** (mặc định chế độ khóa bi quan từ TiDB 3.0.8+).
- **Giải mã con số:**
  - Phiên bản chính xác kiểm chứng từ `manifest.json` (`results/official/VERIFY.md`): **`MySQL 8.4.8`** (LTS), **`MongoDB 8.0.20`** (Community), **`TiDB 8.5.7`** (`8.0.11-TiDB-v8.5.7`).
- **Hạn chế & Đánh đổi:** Bảng so sánh tóm tắt ở mức kiến trúc mặc định. Cần lưu ý khi hội đồng hỏi: *MongoDB cũng hỗ trợ Sharded Cluster*, và *MySQL cũng có Group Replication / NDB*, nhưng trong phạm vi 24 vCPU đơn cụm, nhóm so sánh đúng mô hình đại diện: MySQL đơn nút, MongoDB Replica Set 1 nút (để bật multi-document transaction), và TiDB cụm phân tán 3 TiKV.

---

#### Slide 06 — Thiết kế tải giao dịch tùy biến từ TPC-C (`02:25–03:10`)
- **Mục tiêu & Nhận xét:** Giải thích lý do phải tùy biến TPC-C thay vì dùng nguyên bản, và chỉ ra trước 2 điểm nghẽn tự nhiên trong lược đồ (`stock.s_quantity` và `district.d_next_o_id`) để tạo mạch nối sang Slide 09, 14, 15.
- **Cơ sở lý thuyết:**
  - **Vì sao TPC-C chuẩn (rev. 5.11) không tạo được Flash-sale?** Trong TPC-C gốc, xác suất chọn mặt hàng theo hàm `NURand(8191, 1, 100000)` trải khá đều trên 100.000 mã hàng; đồng thời mỗi lần `s_quantity < 10`, TPC-C **tự động cộng thêm `+91`** nên kho không bao giờ cạn! Hơn nữa, TPC-C có thêm 3 giao dịch phụ (Delivery, Order-Status, Stock-Level) làm loãng áp lực ghi.
  - **5 tùy biến có chủ đích** (Bảng 2.1.1a):
    1. Rút `New-Order` còn `1–5` món (TPC-C gốc là `5–15` món) và cố định tỉ lệ `New-Order : Payment = 50% : 50%`.
    2. Tắt tự động bù kho `+91`, tách 2 mức tồn đầu ($10^9$ để đo thuần hiệu năng vs `1.000` để đo hết hàng).
    3. `Payment` **không cập nhật `w_ytd` và `d_ytd`** trong các lượt chính (để không tạo điểm nóng giả ở bảng `warehouse`/`district` làm nhiễu việc chẩn đoán tranh chấp tồn kho; có chạy đối chứng bật `w_ytd/d_ytd` riêng ở `configs/payment-ytd.toml`).
    4. **Không tạo `FOREIGN KEY`**, thêm cột `request_id` có ràng buộc `UNIQUE` ở `orders` và `history`: Lý do cực sâu về InnoDB — khi có FK, mỗi lệnh `INSERT` vào bảng con bắt buộc InnoDB đặt **`S-lock` (khóa chia sẻ)** lên dòng cha (`district`), khiến `Payment` hoặc đơn khác bị chặn bởi `X-lock` trên `district` dù không sửa cùng cột; trong khi MongoDB vốn không có FK. Bỏ FK (giống chuẩn `go-tpc` của PingCAP) tạo sân chơi công bằng, còn toàn vẹn tham chiếu được validator Python kiểm sau mỗi lượt.
    5. Chọn mặt hàng theo **phân phối Zipf** ($P(k) \propto k^{-\theta}$ với $\theta \in \{0; 0,5; 0,7; 0,9\}$) cộng chế độ cực đoan **"một món"** (`hot_sku = True`), ánh xạ hạng sang `i_id` qua **hoán vị cố định theo seed** (tránh gom top mặt hàng nóng nằm liền kề nhau ở đầu lá B+Tree hoặc chung 1 Region TiKV!).
- **Giải mã con số:**
  - **`9 bảng`:** `warehouse`, `district`, `customer`, `history`, `new_order`, `orders`, `order_line`, `item`, `stock` (khi chia slot thêm bảng phụ `stock_slot`).
  - **`50%` đặt đơn / `50%` thanh toán:** Cố định xác suất 1:1 cho `New-Order` và `Payment`.
  - **`1–5` mặt hàng/đơn:** Mỗi đơn gồm 1–5 dòng (`ol_quantity` ngẫu nhiên `1–10` chiếc/dòng, trung bình 5,5 chiếc). Ở chế độ "một món", mỗi đơn mua 1 mặt hàng nóng duy nhất.
  - **Số kho (`W`):** `W = 10` ở Mục 2.2–2.4 & 2.6 (`10 × 100.000 = 1.000.000` dòng `stock`, `100` dòng `district`, `300.000` khách, `2.998.678` dòng `order_line`); riêng Mục 2.5 dùng **`W = 12`** để chia chẵn thành `3 nhóm × 4 kho` cho thí nghiệm đơn `3–4 kho`.
- **Hạn chế & Đánh đổi:**
  - Đây là **workload Flash-sale tùy biến**, tuyệt đối không so sánh trực tiếp con số TPS với `tpmC` của TPC-C chuẩn.
  - Do `TPS = New-Order + Payment`, khi `New-Order` bị lỗi hủy hàng loạt, `Payment` (không đụng `stock`) sẽ chạy nhanh hơn và kéo **TPS tổng tăng giả tạo** → buộc phải báo cáo kèm **số đơn `New-Order` thành công riêng** (lộ diện rất rõ ở Slide 09 và Slide 19).

---

#### Slide 07 — Hạ tầng thực nghiệm và quy trình đo (`03:10–03:55`)
- **Mục tiêu & Nhận xét:** Chứng minh tính công bằng (apples-to-apples) về tài nguyên tính toán, bộ đệm RAM, ổ đĩa và độ bền ghi đĩa trước khi công bố kết quả.
- **Cơ sở lý thuyết:**
  - **Cơ chế ghi bền (Durability / Write-Ahead Logging — WAL):** Nguyên tắc ARIES/WAL yêu cầu mọi bản ghi nhật ký phải được đẩy xuống bộ nhớ bền vững (`fsync`) **trước khi** báo `COMMIT` thành công về ứng dụng:
    - *MySQL:* `innodb_flush_log_at_trx_commit = 1` (fsync Redo Log mỗi commit) + `sync_binlog = 1` (fsync Binary Log mỗi commit, kích hoạt **Internal XA 2PC** để giữ đồng bộ giữa InnoDB và Binlog, có *Group Commit*).
    - *MongoDB:* `writeConcern: {w: "majority", j: true}` (bắt buộc đẩy vào WiredTiger Journal trên đĩa của đa số thành viên Replica Set trước khi trả ACK).
    - *TiKV:* `raftstore.sync-log = true` (mặc định v8.5.7 — đồng bộ Raft log xuống RocksDB/Raft Engine trên đĩa trước khi áp dụng).
  - **Tại sao không dùng trung bình (mean) mà dùng trung vị (median) của 3 lần lặp kèm khoảng `min–max`?** Trong hệ thống lưu trữ, các tác vụ nền (WiredTiger checkpoint mỗi ~60s, InnoDB purge/flush, TiKV RocksDB compaction) dễ tạo ngoại lai (outlier) làm lệch giá trị trung bình; trung vị chống nhiễu tốt hơn và khoảng `min–max` cho biết hai phương án có thực sự tách biệt khỏi nhiễu hay không.
- **Giải mã từng con số trên Slide 07:**
  - **`16 vCPU` (Máy tạo tải):** EC2 `c6i.4xlarge` chạy tách riêng cùng AZ `us-east-1c` (RTT nội bộ `~0,14–0,15 ms`). Thực đo CPU loadgen tối đa: `27%` (MySQL), `67%` (MongoDB giao dịch), `78%` (MongoDB nhúng), `16%` (TiDB) — đều dưới ngưỡng bão hòa 80%.
  - **`8–256 khách`:** Các mức đồng thời khảo sát: `8, 32, 64, 128, 256` client.
  - **`24 vCPU, 60 GiB RAM` (ngân sách mỗi hệ):**
    - MySQL & MongoDB: `m6i.8xlarge` giới hạn cpuset/RAM `24 vCPU / 60 GiB` (MongoDB đã nâng `nofile = 64.000` sau khi phát hiện trần `1.024` làm rớt kết nối ở 256 client).
    - TiDB: TiDB Server `c6i.4xlarge` (**`16 vCPU, 32 GiB`**) + PD `c6i.large` (**`2 vCPU, 4 GiB`**) + 3 TiKV `m6i.large` (`3 × 2 =` **`6 vCPU`**, `3 × 8 =` **`24 GiB`**) → tổng cộng `16 + 2 + 6 = 24 vCPU` và `32 + 4 + 24 = 60 GiB RAM`!
  - **`Tổng 3 GiB bộ đệm`:** `innodb_buffer_pool_size = 3 GiB`; `wiredTigerCacheSizeGB = 3`; TiKV `storage.block-cache.capacity = 1 GiB × 3 nút = 3 GiB`. Lý do chọn 3 GiB (thay vì mặc định 128 MiB của MySQL): đủ chứa tập dữ liệu nóng (~1–2 GiB) để tránh MySQL bị nghẽn đọc đĩa giả tạo như Pilot đã phát hiện (`718 read/s + 2.281 write/s ≈ 3.000 IOPS`).
  - **Đĩa dữ liệu:** AWS EBS `gp3 100 GiB`, cố định **`3.000 IOPS / 125 MB/s`** (vì `c6i.large`/`m6i.large` chỉ có baseline EBS bền vững ~3.600 IOPS; nâng lên 10.000 IOPS sẽ ăn burst credit ~30 phút rồi bị bóp, mất tính tái lập).
  - **`30 giây` warmup + `60 giây` đo + `lặp 3 lần`:** Kiểm tra ổn định qua `warmup_analysis.py`: tỉ số trung vị 10 s cuối warmup / pha đo ≈ `1,00` (MongoDB 0/135, MySQL 10/187, TiDB 52/214 nằm ngoài `[0,9; 1,1]` nhưng dao động cân đối hai chiều 30 dương / 22 âm).
- **Hạn chế & Đánh đổi (CỰC HAY BỊ HỎI!):**
  1. **Cách chia 24 vCPU cho TiDB (16 SQL / 2 PD / 6 TiKV):** TiDB phải trả "thuế kiến trúc phân tán" cho tầng SQL và PD tách rời (ở Pilot 12 vCPU, TiDB Server 4 vCPU chạm 100% ngay ở 32 client nên buộc phải cấp 16 vCPU). Do đó, **thứ hạng TPS tuyệt đối giữa 3 hệ phụ thuộc cách chia này**; trọng tâm nghiên cứu là cơ chế nghẽn và hệ số cải thiện nội bộ của từng hệ.
  2. **TiDB chạy `rf = 1` ở Mục 2.2–2.4:** Nhằm ngang bằng với MySQL 1 nút và MongoDB Replica Set 1 nút (cùng ghi bền 1 bản sao xuống EBS), rồi mới đo tách riêng chi phí `rf = 3` ở Mục 2.5.3 (Slide 23).
  3. **Khôi phục dữ liệu bằng `flashsale reset` thay vì EBS Snapshot:** Khôi phục chính xác trạng thái logic 9 bảng, bù lại bằng 30 s warmup + đo đảo thứ tự ABA cho các phép đo nhạy cảm trôi hiệu năng.

---

#### Slide 08 — Ba luật tồn kho kiểm định tính đúng đắn (`03:55–04:40`)
- **Mục tiêu & Nhận xét:** Thiết lập "hàng rào chân lý" cho toàn bộ thực nghiệm: hiệu năng vô nghĩa nếu sai sổ. Con số quy mô `839` + `159` + `285` tạo độ tin cậy học thuật cực lớn ngay đầu phần kết quả.
- **Cơ sở lý thuyết (Formal Invariants — Bất biến giao dịch):**
  - Trong lý thuyết giao dịch (Chữ **C — Consistency** trong ACID), tính đúng đắn nghiệp vụ được định nghĩa bằng tập các vị từ bất biến $I(D)$ phải thỏa trên trạng thái CSDL $D$ sau mỗi giao dịch commit:
    - **Luật 1 (INV1 — Non-negativity):** $\forall (w, i, s):\ q_{w,i,s} \ge 0$. Lưu ý về mặt logic toán học: **INV1 là điều kiện CẦN nhưng KHÔNG ĐỦ** để kết luận không bán vượt (chứng minh ở Slide 10–11).
    - **Luật 2 (INV2 — Conservation / Ledger Reconciliation):** $\forall (w, i):\ \text{Stock}_{\text{init}}(w,i) - \sum_s \text{Stock}_{\text{final}}(w,i,s) = \sum_{ol \in \text{Committed Orders}} ol\_quantity(w,i)$. Đây là **định luật bảo toàn vật chất** bắt sống mọi trường hợp *Lost Update* hoặc *mất nguyên tử giữa trừ kho và ghi đơn*!
    - **Luật 3 (INV3 — Idempotency / Exactly-Once Effect):** $\forall r \in \text{Acked Requests}:\ |\{\text{orders với } request\_id = r\}| = 1$ (và tương tự cho `history` của Payment).
- **Giải mã từng con số trên Slide 08:**
  - **`839 lượt AWS` (`825 đạt, 14 sai do ghi đè`):** Tổng toàn bộ các lượt đo chính thức ở Mục 2.2–2.5 (`results/official/VERIFY.md`: 2.2-aws gồm 135+15+48+12 mongo + 157+30+48 mysql + 145 tidb3 = 590; 2.3-aws gồm 30+45 mysql + 21+15+48+15+30+45 tidb = 249; tổng `590 + 249 = 839`!). Trong đó **14 lượt INVALID** = đúng `7 lượt MySQL p0 + 7 lượt TiDB p0` cố tình chạy mẫu đọc-ghi đè không bảo vệ; **825/825 lượt của mọi phương pháp có bảo vệ đều `VALID`**.
  - **`159 lượt Docker`:** Toàn bộ lượt đo Mục 2.6 & Phụ lục D về Đổi lược đồ trực tuyến (`66 MySQL + 54 MongoDB + 39 TiDB = 159`, `159/159 VALID` qua 6 điều kiện kiểm định, gắn nhãn *sơ bộ* vì chạy 1 VM `c6i.4xlarge` 8 vCPU / 16 GiB).
  - **`285 ô số liệu` (`0 sai lệch`):** Kết quả chạy script tự động `scripts/verify_doc_numbers.py` đối chiếu trực tiếp toàn bộ bảng biểu tài liệu với CSV/JSON gốc (`results/official/VERIFY.md`).
  - **`Tồn đầu 10⁹` vs `Tồn đầu 1.000`:** $10^9$ giữ giao dịch luôn ở pha còn hàng (không bị hết hàng sớm làm ngắn giao dịch và méo TPS); `1.000` ép xảy ra hết hàng thật (`out_of_stock > 0`, gồm 32 lượt tồn nhỏ trong đó 27 lượt có bảo vệ `VALID` và 2 lượt `p0` MySQL/TiDB `INVALID`, 3 lượt `p0` MongoDB `VALID`).
- **Hạn chế & Đánh đổi:**
  - Bộ 3 luật kiểm định tính đúng đắn **an toàn (Safety)** (không âm, không lệch sổ, không trùng đơn), nhưng **chưa kiểm định tính hoạt động / tỷ lệ phục vụ (Liveness / Fulfillment)** — cụ thể một hệ thống chia slot từ chối oan khi còn `[2, 1, 1]` vẫn vượt qua cả 3 luật và báo `VALID`! Đây là giới hạn được tự chỉ ra thẳng thắn ở Slide 26 và Slide 33.

---

### Cụm C: Chẩn đoán nghẽn & Kiểm chứng tính đúng đắn ACID (Slide 09–13)

#### Slide 09 — Chẩn đoán nghẽn khi cùng mua một mặt hàng (`04:40–05:35`)
- **Mục tiêu & Nhận xét:** Trả lời trực diện **Câu hỏi 1** bằng 3 bằng chứng trực quan: (1) Biểu đồ đường gãy TPS khi tăng $\theta \to$ "một món", (2) Bảng chẩn đoán cơ chế nội bộ của 3 hệ, (3) Bảng phơi bày **bẫy TPS ảo** trên MongoDB (64 → 256 khách).
- **Cơ sở lý thuyết:**
  - **Định luật Little & Điểm bão hòa nối tiếp (Serial Bottleneck):** Với $N_c$ client trong hệ thống vòng đóng, $\text{TPS} = \frac{N_c}{R}$ (với $R$ là thời gian phản hồi trung bình). Khi toàn bộ giao dịch phải đi qua một khóa duy nhất có thời gian phục vụ $S_{\text{lock}}$, thông lượng bị chặn cứng bởi trần $\text{TPS}_{\max} \le \frac{1}{S_{\text{lock}}}$. Tăng số client $N_c$ từ 64 lên 256 không làm tăng $\text{TPS}_{\max}$ mà chỉ kéo dài thời gian xếp hàng $R \propto N_c$.
  - **Cơ chế nghẽn phân kỳ theo kiến trúc:**
    - *MySQL (Pessimistic 2PL):* Giao dịch giữ `X-lock` trên bản ghi `stock(1, hot_item)` từ lúc `UPDATE` tới lúc `COMMIT` (gồm cả `fsync` redo + binlog). Các luồng sau ngủ trong lock wait queue → **0% abort**, nhưng gần như toàn bộ thời gian là chờ khóa.
    - *MongoDB (MVCC Optimistic-like WriteConflict):* WiredTiger không xếp hàng dài mà **hủy tức thì (`WriteConflict`)** các giao dịch đụng tài liệu nóng → gây **bão hủy & thử lại (abort/retry storm)** làm lãng phí CPU & tài nguyên. Do chính sách **Exponential Backoff 5 lần** (`10 + 20 + 40 + 80 + 160 = 310 ms`), bất cứ khi nào tỷ lệ yêu cầu chạm mức retry thứ 5 vượt 1%, độ trễ đuôi `p99` hội tụ cứng quanh **`310 ms + thời gian thực thi ≈ 338–346 ms`**!
    - *TiDB (Pessimistic Multi-Raft):* Khóa bi quan giữ **0% abort**, nhưng toàn bộ lệnh ghi vào 1 dòng tồn kho đổ dồn về **1 Region → 1 Raft Leader trên duy nhất 1 nút TiKV**, đồng thời mỗi giao dịch còn gánh thêm RPC mạng tới PD (lấy TSO) và TiKV (2PC).
  - **Hiệu ứng "Bẫy TPS ảo" (Mixed Workload Distortion):** Trong hỗn hợp `50% New-Order + 50% Payment`, khi `New-Order` bị hủy nhanh hoặc kẹt và thất bại, các worker quay sang thực thi được nhiều giao dịch `Payment` hơn (vì `Payment` không chạm `stock`). TPS tổng tăng vọt nhưng sản lượng kinh doanh thực (`New-Order` thành công) lại **giảm**!
- **Giải mã TỪNG con số trên Slide 09:**
  - **Biểu đồ cột (`chart1.xml`, Bảng 2.2.1, 64 khách, trừ có điều kiện `p1`, tồn $10^9$):**
    - MySQL: `1.416` ($\theta=0$) → `1.387` ($0,5$) → `1.392` ($0,7$) → `1.252` ($0,9$) → **`426`** (một món). Tỉ lệ giữ lại: $426 / 1.416 = \mathbf{30,1\%}$ (sụt `3,3×`).
    - MongoDB giao dịch: `1.884` → `1.880` → `1.867` → `1.698` → **`673`**. Tỉ lệ giữ lại: $673 / 1.884 = \mathbf{35,7\%}$ (sụt `2,8×`).
    - TiDB: `956` → `929` → `983` → `807` → **`255`**. Tỉ lệ giữ lại: $255 / 956 = \mathbf{26,7\%}$ (sụt `3,7×`).
    - → Khẳng định trên slide: **"TPS chỉ còn `27–36%` so với mua đều"** (làm tròn từ `26,7%–35,7%`).
  - **Bảng chẩn đoán nội bộ (`CONTENTION.md`, Bảng 2.2.2, 64 khách, một món):**
    - MySQL **`97%` chờ khóa dòng:** Tổng thời gian chờ khóa tích lũy trong 60s là `3.720.299 ms` trên tổng quỹ thời gian client `64 × 60.000 = 3.840.000 ms` → $3.720.299 / 3.840.000 = \mathbf{96,9\%} \approx 97\%$. Tỷ lệ hủy **`0%`**. *(Chi tiết đắt nếu bị hỏi: ngay cả ở $\theta=0$, MySQL đã có `73%` chờ khóa dòng = `2.800.429 ms` vì mọi đơn đều vào 1 kho có 10 dòng `district.d_next_o_id`!)*
    - MongoDB **`75.207` xung đột ghi/lượt**, **`40,4%` thử lại** (và `15,8%` hủy cuối cùng sau 5 lần retry), `p99 = 338 ms` (kịch bản nói "quanh `340 ms`").
    - TiDB **`0%` hủy**, `p99 = 605 ms`.
  - **Bảng phải — Bẫy TPS ảo MongoDB (`Bảng C.1.4`, một món):**
    - `64 khách`: `673 TPS`, **`16.385` đơn mua/60s** (và `23.977` Payment; abort `15,8%`).
    - `256 khách`: `1.153 TPS` (**`+71,3%`**, vì $(1.153-673)/673 = +71,32\%$), nhưng đơn mua tụt xuống **`15.096` đơn/60s** (**`−7,9%`**, vì $(15.096-16.385)/16.385 = -7,87\%$) do **~72% yêu cầu New-Order bị hủy** (abort chung `36%`) còn Payment vọt lên `54.052` lượt!
- **Hạn chế & Đánh đổi:**
  - Trên **TiDB**, nhóm chưa đo trực tiếp metric thời gian chờ khóa tại từng Region (như `innodb_row_lock_time` của MySQL), nên kết luận "chờ tại Region nóng" là **suy luận nhất quán từ kiến trúc khóa bi quan + bằng chứng CPU lệch ở Slide 21** — đã ghi chú minh bạch ngay chân slide!
  - Trên **MySQL**, chỉ số `97%` lock wait là tổng gộp chưa tách riêng giữa khóa `stock` và khóa `district` (tuy nhiên bước nhảy từ `73%` ở $\theta=0$ lên `97%` ở một món cho thấy phần tăng đột biến đến từ dòng `stock`).

---

#### Slide 10 — Đọc rồi ghi đè: nguy cơ Lost Update (`05:35–06:20`)
- **Mục tiêu & Nhận xét:** Minh họa trực quan cơ chế **Lost Update** (mất cập nhật) ở mẫu `p0` (*Read–Modify–Write* không khóa khi đọc) để chuẩn bị cho kết quả sốc ở Slide 11.
- **Cơ sở lý thuyết (Berenson et al. 1995 — *A Critique of ANSI SQL Isolation Levels*):**
  - Theo phân loại bất thường kinh điển, **Lost Update (P4)** xảy ra với lịch trình: $r_1[x] \dots r_2[x] \dots w_1[x] \dots c_1 \dots w_2[x] \dots c_2$.
  - **Tại sao mức cô lập `REPEATABLE READ` mặc định của MySQL InnoDB và TiDB Pessimistic KHÔNG ngăn được Lost Update với `SELECT` thường?**
    - Trong InnoDB/TiDB Pessimistic, lệnh `SELECT s_quantity FROM stock WHERE ...` là **Consistent Non-locking Read (Snapshot Read)** — đọc từ ảnh chụp tại thời điểm bắt đầu giao dịch (`ReadView` ở MySQL / `start_ts` ở TiDB), **không đặt khóa dòng**.
    - Tiếp đó, lệnh `UPDATE stock SET s_quantity = <hằng_số_tính_ở_app>` thực hiện **Current Read** (đọc phiên bản mới nhất hiện hành), đặt khóa ghi độc quyền `X` lên dòng đó — nhưng vì giá trị mới `<hằng_số>` đã được tính sẵn từ snapshot cũ ở ứng dụng, nên khi B lấy được khóa sau khi A commit, **khóa chỉ tuần tự hóa hai phép ghi mà KHÔNG kiểm tra xem dữ liệu có đổi kể từ lúc B đọc hay không** → B ghi đè sạch kết quả của A!
  - **Sự khác biệt với Snapshot Isolation (SI) chuẩn:** Theo lý thuyết SI chuẩn (Berenson 1995), quy tắc **First-Committer-Wins / First-Updater-Wins** bắt buộc hủy T2 nếu $x$ đã bị sửa bởi một giao dịch commit sau `start_ts(T2)`. MySQL InnoDB và TiDB Pessimistic **cố tình phá vỡ quy tắc First-Updater-Wins cho cặp `SELECT` thường + `UPDATE`** để tương thích ngược và giảm tỉ lệ abort, đổi lại ứng dụng tự chịu trách nhiệm dùng `SELECT ... FOR UPDATE` hoặc `UPDATE ... SET s = s - q WHERE s >= q`.
- **Giải mã con số trên Slide 10:**
  - Ví dụ minh họa: Kho ban đầu = **`5`**, Đơn A mua **`4`**, Đơn B mua **`4`**. Cả hai đọc `5`, đều tính `5 - 4 = 1`. A ghi `1` và commit; B lấy khóa sau A nhưng vẫn ghi đè **`1`** và commit. Tổng sổ bán = $4 + 4 = \mathbf{8}$ chiếc, nhưng kho chỉ giảm $5 - 1 = \mathbf{4}$ chiếc → **Luật 1 (`1 >= 0`) vẫn PASS, nhưng Luật 2 (Khớp sổ: `8 ≠ 4`) THẤT BẠI!**
- **Hạn chế & Lưu ý khi trình bày:** Nhớ phân biệt ví dụ Slide 10 (`kho 5, mua 4 & 4`) với ví dụ Slide 30 (`kho 10, mua 3 & 5`).

---

#### Slide 11 — Lost Update: kết quả kiểm chứng (`06:20–06:55`)
- **Mục tiêu & Nhận xét:** Đưa bằng chứng định lượng gây ấn tượng mạnh từ thực nghiệm AWS (tồn đầu `1.000`) chứng minh không thể chỉ kiểm tra "kho không âm" để kết luận "không oversell".
- **Cơ sở lý thuyết:**
  - **Đối chiếu 3 cơ chế trên cùng mã nguồn `p0`:**
    - *MySQL & TiDB Pessimistic:* Current Read trên `UPDATE` không kiểm tra phiên bản so với `SELECT` trước đó → Lost Update cực nặng.
    - *MongoDB giao dịch (`readConcern: "snapshot"`):* WiredTiger thực thi **Snapshot Isolation có First-Updater-Wins nghiêm ngặt** — nếu tài liệu đã bị giao dịch khác sửa sau thời điểm mở snapshot, WiredTiger ném `WriteConflict (code 112)`, hủy giao dịch đến sau và buộc ứng dụng đọc lại snapshot mới khi retry → **chặn hoàn toàn Lost Update**.
  - **Hai cách sửa tổng quát cho mọi DBMS:**
    1. **Cập nhật nguyên tử có điều kiện (`p1`):** `UPDATE stock SET s_quantity = s_quantity - :q WHERE s_w_id = :w AND s_i_id = :i AND s_quantity >= :q` — gộp đọc phiên bản hiện tại, kiểm tra điều kiện và trừ tồn vào **1 câu lệnh nguyên tử** giữ `X-lock` (kiểm tra `affected_rows == 1`).
    2. **Khóa bi quan từ lúc đọc (`legacy`):** `SELECT s_quantity ... FOR UPDATE` — đặt `X-lock` ngay ở bước đọc, biến Read thành Current Read có khóa. *(Chậm hơn `p1` vì tốn thêm 1 vòng RTT mạng trong lúc giữ khóa — xem Slide 19!)*
- **Giải mã TỪNG con số trên Slide 11:**
  - Thiết lập: AWS, **`8 khách`**, chế độ **"một món"**, tồn đầu **`1.000` chiếc** (`configs/correctness.toml`, `p0`).
  - **MySQL:** Tồn cuối = **`0`** (INV1 đạt!), đã bán trên `order_line` = **`7.629` chiếc** (`1.437` đơn thành công) → bán vượt **`6.629` chiếc** ($7.629 - 1.000 = 6.629$, gấp **`7,63×`** tồn kho thực!).
  - **TiDB:** Tồn cuối = **`0`** (INV1 đạt!), đã bán = **`7.586` chiếc** (`1.423` đơn) → bán vượt **`6.586` chiếc** (gấp **`7,59×`**!).
  - **MongoDB (giao dịch):** Tồn cuối = **`0`**, đã bán = **`1.000` chiếc** (`179–189` đơn), vượt tồn = **`0`** (ở 3 lượt tồn 1.000 phát sinh `3.075–3.127` lỗi `write_conflict`; ở 64 khách lên tới `74.055–78.699` lỗi `write_conflict`).
  - *(Chú ý từ Bảng 2.3.1 Báo cáo: trên toàn bộ 7 cấu hình `p0`, MySQL có `7/7 INVALID` với `1.328` dòng lệch và `30` deadlock; TiDB có `7/7 INVALID` với `1.031` dòng lệch và `19` deadlock; MongoDB có `0/21 INVALID`.)*
- **Hạn chế & Đánh đổi:**
  - Bằng chứng trên MongoDB giao dịch là **bằng chứng gián tiếp** qua đếm lỗi `write_conflict` (chưa tắt cơ chế phát hiện xung đột của WiredTiger để đối chứng âm).
  - **Tuyệt đối không khuyến nghị viết `p0` trên MongoDB**, vì nếu bỏ giao dịch đa tài liệu (như MongoDB nhúng) sẽ bị Lost Update ngay, và dù bật giao dịch vẫn tạo bão `WriteConflict` cực tốn tài nguyên.

---

#### Slide 12 — Mất ACK sau COMMIT: nguy cơ trùng đơn (`06:55–07:35`)
- **Mục tiêu & Nhận xét:** Mở rộng định nghĩa tính đúng đắn ra khỏi phạm vi nội bộ DBMS sang **ranh giới giữa Ứng dụng và DBMS** — nơi sự cố hay xảy ra nhất trong hệ thống phân tán thực tế.
- **Cơ sở lý thuyết:**
  - **Cửa sổ Commit mơ hồ (*Ambiguous Commit / Outcome Uncertainty*):** Trong giao thức Client–Server qua TCP, sau khi ứng dụng gửi gói tin `COMMIT`, DBMS thực thi `fsync` bền vững rồi gửi gói `ACK` trả về. Nếu tiến trình ứng dụng bị `SIGKILL` hoặc mạng đứt **sau khi DB đã commit nhưng trước khi ứng dụng lưu/trả ACK cho khách**, trạng thái bên phía khách là **không xác định**.
  - **Idempotency (Tính lũy đẳng) & Exactly-Once Semantics:** Trong hệ thống phân tán, truyền thông *at-least-once* (retry khi mất ACK) kết hợp với thao tác **lũy đẳng (*idempotent*)** tạo ra hiệu ứng *exactly-once*: $f(f(R)) = f(R)$. Khóa lũy đẳng (`request_id`) phải được sinh **một lần duy nhất từ phía khách/yêu cầu gốc** và **giữ nguyên qua mọi lần retry**.
- **Giải mã con số / ký hiệu:** Luồng 6 bước trên sơ đồ: `request_id = R` → `BEGIN, trừ kho, ghi đơn R` → `COMMIT` → DB `ACK` → **Mất ACK (ứng dụng chết)** → Khách retry cùng `R` → Ứng dụng **tra cứu `R` trong DB** trước khi ghi lại → Đã tồn tại thì trả kết quả cũ.
- **Hạn chế & Đánh đổi:** Tra cứu trước khi retry thêm 1 truy vấn `SELECT` theo chỉ mục `UNIQUE(request_id)` trên nhánh khôi phục (chỉ chạy khi xảy ra lỗi mơ hồ, không ảnh hưởng luồng bình thường). Đổi lại phải duy trì chỉ mục `UNIQUE(request_id)` trên bảng `orders` và `history` (tốn nhẹ RAM chỉ mục và ghi chỉ mục phụ trên mọi giao dịch).

---

#### Slide 13 — Chống trùng đơn: cơ chế và kết quả (`07:35–08:15`)
- **Mục tiêu & Nhận xét:** Chứng minh thiết kế 3 lớp phòng thủ chống trùng đơn hoạt động thực sự thông qua **đối chứng âm (negative control)** — điểm cực sáng về phương pháp luận kiểm thử.
- **Cơ sở lý thuyết:**
  - **Phòng thủ nhiều lớp (*Defense in Depth*):**
    1. *Giao dịch nguyên tử (Atomicity):* Trừ `stock` + chèn `orders`/`order_line` (kèm `request_id`) nằm trong **cùng 1 giao dịch** → không bao giờ có trạng thái "đã trừ kho mà chưa ghi `request_id`" hoặc ngược lại.
    2. *Ràng buộc `UNIQUE(request_id)` ở tầng DBMS:* Hàng rào cứng ở cấp storage engine; kể cả khi hai request retry chạy đồng thời (race condition vượt qua bước tra cứu), DBMS vẫn chặn bản ghi thứ hai bằng lỗi `DuplicateKey` (`Error 1062` / `E11000`).
    3. *Tra cứu trước retry (`lookup()` trong `src/flashsale/workload/retry.py`):* Khi bắt gặp ngoại lệ có cờ `exc.ambiguous = True`, worker thay thế truy vấn DB theo `request_id` để khôi phục đúng kết quả đã commit thay vì chạy lại mù.
  - **Ý nghĩa của Đối chứng âm (Negative Control) & Quy tắc 3 (Rule of Three):**
    - Nếu một bài test chỉ báo `0 lỗi` mà chưa từng chứng minh nó biết cách báo `FAIL` khi tắt bảo vệ, bài test đó có thể bị lỗi ngầm (tautological pass). Bật `--idempotency-off` lập tức sinh `51` đơn trùng và `56` thanh toán trùng → xác nhận bộ kiểm thử có độ nhạy thực.
    - **Quy tắc 3 trong thống kê (*Rule of Three*):** Khi quan sát $0$ sự kiện lỗi trong $n$ phép thử độc lập, cận trên khoảng tin cậy 95% của xác suất lỗi là $p_{\text{upper}} \approx \frac{3}{n}$. Do đó với `n = 76` → $3/76 = \mathbf{3,95\%}$; với `n = 95` → $3/95 = \mathbf{3,16\%}$. Tính đúng đắn đến từ **thiết kế toán học**, còn thực nghiệm xác minh mã nguồn triển khai đúng thiết kế đó.
- **Giải mã TỪNG con số trên Slide 13 (`results/official/fault-injection/tidb-*.json`, Bảng 2.3.2):**
  - Thiết lập: TiDB trên AWS, **`6.000` yêu cầu/cấu hình** (`16` worker, `post_commit_delay_ms = 40 ms` chèn sau khi `COMMIT` xong để tăng xác suất `SIGKILL` đánh trúng cửa sổ "đã commit, chưa ACK").
  - **Có bảo vệ, tồn 30 (`tidb-kill-stockout.json`):** `92` lần giết → **`76`** lần rơi trúng cửa sổ sau commit (`16` lần trước commit), chốt `119/119` đơn (phần còn lại `2.881` out_of_stock + `3.000` payment) → **`0` đơn trùng, `0` payment trùng** (`VALID`, $p_{\text{upper}} = 3,95\%$).
  - **Có bảo vệ, tồn 2.000 (`tidb-kill-orders.json`):** `128` lần giết → **`95`** lần trúng cửa sổ (`33` lần trước commit), chốt `3.000/3.000` đơn + `3.000/3.000` payment → **`0` đơn trùng, `0` payment trùng** (`VALID`, $p_{\text{upper}} = 3,16\%$).
  - **Tắt bảo vệ, tồn 2.000 (`tidb-kill-idempotency-off.json`):** `129` lần giết → **`107`** lần trúng cửa sổ (`22` lần trước commit), DB ghi `3.051` đơn (so với `3.000` ack) và `3.056` payment (so với `3.000` ack) → **`51` đơn trùng + `56` payment trùng** (`51 + 56 = 107`, khớp tuyệt đối!).
  - *(Chú ý: MySQL và MongoDB chạy sơ bộ Docker cũng đạt `0` trùng khi bật bảo vệ [20 và 14 lần trúng cửa sổ], và sinh `12 đơn + 15 payment` trên MySQL, `2 đơn + 4 payment` trên MongoDB khi tắt bảo vệ.)*
- **Hạn chế & Đánh đổi:**
  - Độ trễ `40 ms` sau commit là nhân tạo (đặt *sau* khi `db.atomic()` commit xong, không ảnh hưởng ngữ nghĩa ACID của DBMS).
  - Số lần giết còn nhỏ (`76–107` lần trúng cửa sổ); MySQL/MongoDB mới đo trên Docker sơ bộ; **chưa tiêm lỗi sập nút DBMS (failover) hay chia cắt mạng (network partition)**.

---

### Cụm D: Giải pháp giảm nghẽn & Cơ chế đặc thù từng DBMS (Slide 14–19)

#### Slide 14 — Kỹ thuật chia slot tồn kho (`08:15–09:00`)
- **Mục tiêu & Nhận xét:** Đưa ra giải pháp trung tâm (Mục 2.4.1) giải quyết tận gốc nút thắt tranh khóa đơn dòng mà vẫn giữ trọn vẹn 3 luật ACID. *(Chú ý sửa nhỏ: bỏ chữ `"Hình 2."` ở chú thích biểu đồ vì Slide 09 không đánh `"Hình 1."`, và giảm ~25 từ lời thoại để không phải nói 204 wpm!)*
- **Cơ sở lý thuyết (Data Partitioning / Row Splitting / Escrowing):**
  - Kỹ thuật **chia slot** thuộc họ tối ưu *Horizontal Counter Splitting / Numeric Partitioning* (liên hệ học thuật với **Escrow Transactions** của O'Neil 1986 và **MRVs** của Faria & Pereira 2023): thay vì biểu diễn số dư tồn kho $S$ bằng 1 bản ghi duy nhất (mức độ song song tối đa $= 1$), ta phân rã $S = \sum_{k=0}^{N-1} s_k$ với $s_k \ge 0$ thành $N$ dòng độc lập trong bảng `stock_slot(ss_w_id, ss_i_id, ss_slot)`.
  - Mỗi giao dịch chọn ngẫu nhiên một `slot` ban đầu `first = rng.randrange(N)` và thực hiện phép trừ có điều kiện nguyên tử (`WHERE ss_quantity >= q`).
  - Xác suất hai giao dịch đồng thời đụng chung khóa giảm khoảng **$N$ lần**, nâng mức độ song song ghi lý thuyết lên $N$ luồng độc lập mà **không hề nới lỏng mức cô lập ACID**: mỗi giao dịch vẫn trừ `stock_slot` và ghi `orders`/`order_line` trong đúng 1 giao dịch nguyên tử!
- **Giải mã TỪNG con số trên Slide 14 (`chart2.xml`, Bảng 2.4.1 & Bảng C.3.1, AWS, 64 khách, một món, tồn $10^9$):**
  - Ví dụ hình phải: `100 chiếc` → `4 slot × 25`, A trừ 1 ở slot 1 (còn 24), B trừ 1 ở slot 2 (còn 24) song song không chặn nhau → tổng còn `98`.
  - **Biểu đồ cột TPS trung vị (`1 dòng p1 [không lô]` → `1 slot [lô 50]` → `3 slot [lô 50]` → `9 slot [lô 50]` → `27 slot [lô 50]`):**
    - **MySQL:** `426` → `397` → `992` → `1.847` → **`2.741 TPS`** (tăng $2.741/426 = \mathbf{6,43\times}$). Đơn đặt thành công/60s: `12.756` → **`82.228`** (tăng **`6,45×`**).
    - **MongoDB giao dịch:** `673` → `808` → `1.603` → `2.854` → **`3.955 TPS`** (tăng $3.955/673 = \mathbf{5,88\times} \approx \mathbf{5,9\times}$). Đơn đặt thành công/60s: `16.385` → **`118.443`** (tăng **`7,23×`**! *Vì sao TPS chỉ tăng 5,9× mà đơn đặt tăng tới 7,2×?* Vì ở mốc 1 dòng, MongoDB bị hủy 15,8% chủ yếu ở New-Order; lên 27 slot, tỷ lệ hủy rơi từ `15,8%` xuống **`0,2%`**, `p99` tụt từ `338 ms` xuống **`114 ms`**!).
    - **TiDB:** `255` → `229` → `588` → `1.286` → **`2.157 TPS`** (tăng $2.157/255 = \mathbf{8,46\times} \approx \mathbf{8,5\times}$). Đơn đặt thành công/60s: `7.646` → **`64.694`** (tăng **`8,46×`**, `p99` giảm từ `605 ms` xuống **`161 ms`**).
  - **Ý nghĩa cột đối chứng `1 slot`:** Trên MySQL (`426 → 397`) và TiDB (`255 → 229`), `1 slot` không nhanh hơn (thậm chí nhẹ hơn ~7% do thêm thao tác bảng phụ/chi phí lô) vì vẫn chỉ có 1 khóa; riêng MongoDB tăng `673 → 808` là nhờ tác dụng của **lô 50 mã** (giải thích ở Slide 16)!
- **Hạn chế & Đánh đổi (CỰC QUAN TRỌNG):**
  1. **Con số `5,9–8,5×` là hiệu ứng GỘP của `27 slot + lô 50 mã`** (Slide 16 sẽ tách riêng phần đóng góp của lô mã!).
  2. **Chỉ đại diện cho pha còn dồi dào hàng (`tồn 10⁹`)** nơi mỗi yêu cầu chỉ cần thử ~`1` slot. Khi gần cạn sẽ phát sinh **phân mảnh cục bộ (hết hàng giả)**, và khi đã hết sạch hàng sẽ **từ chối chậm hơn + deadlock vòng tròn** (chi tiết tại Slide 26, 31, 33).
  3. **Truy vấn xem tổng tồn kho** phải chạy `SUM(ss_quantity)` trên $N$ dòng thay vì đọc 1 dòng (chi phí đọc tăng nhẹ $O(N)$).

---

#### Slide 15 — Cấp mã đơn theo lô: dịch chuyển nút thắt (`09:00–09:40`)
- **Mục tiêu & Nhận xét:** Minh họa một nguyên lý kinh điển của tối ưu hiệu năng hệ thống: **Bottleneck Shifting (Dịch chuyển nút thắt)** — phá xong nút thắt số 1 (`stock.s_quantity`), nút thắt số 2 (`district.d_next_o_id`) lập tức trồi lên chi phối hiệu năng!
- **Cơ sở lý thuyết:**
  - **Quy luật Dịch chuyển Nút thắt (Theory of Constraints / Bottleneck Migration):** Hiệu năng toàn hệ thống bị chặn bởi khâu chậm nhất $\text{TPS} \le \min(\text{TPS}_{\text{stock}}, \text{TPS}_{\text{district}}, \text{TPS}_{\text{disk}}, \dots)$. Trong lược đồ TPC-C 1 kho chỉ có đúng **10 dòng `district`**. Khi 64 worker cùng tăng `d_next_o_id = d_next_o_id + 1` trên 10 dòng đó, trung bình ~6,4 worker đồng thời xếp hàng trên mỗi dòng `district`!
  - **Kỹ thuật Pre-allocation / Sequence Batching (Hi-Lo Algorithm):** Mỗi tiến trình worker mở một giao dịch cực ngắn độc lập (hoặc thực hiện nguyên tử `UPDATE district SET d_next_o_id = d_next_o_id + 50`), giữ trọn một đoạn mã `[start, start + 49]` trong RAM cục bộ và tự phát dần cho 50 đơn hàng tiếp theo. Số lần khóa dòng `district` giảm **tối đa 50 lần** (98% xung đột trên `district` biến mất!).
- **Giải mã con số trên Slide 15:**
  - **`+1 mã` vs `+50 mã`:** Worker 1 giữ `[1–50]`, Worker 2 giữ `[51–100]`, Worker 3 giữ `[101–150]` — hoàn toàn rời nhau (disjoint), đảm bảo tính duy nhất toàn cục (Uniqueness) mà không cần giao tiếp giữa các worker.
  - **`Giảm tối đa 50 lần`:** Khi mọi mã trong lô đều được tiêu thụ thành công.
- **Hạn chế & Đánh đổi:**
  - **Khoảng trống mã đơn (Non-contiguous / Gap in Order IDs):** Nếu một giao dịch bị hủy (`ROLLBACK` do hết hàng/xung đột) hoặc worker chết trước khi dùng hết 50 mã trong RAM, các mã chưa dùng sẽ bị bỏ trống vĩnh viễn. Điều này **vi phạm yêu cầu liên tiếp chặt của TPC-C chuẩn**, nhưng hoàn toàn chấp nhận được trong thương mại điện tử hiện đại (nơi mã đơn chỉ cần **duy nhất**, thậm chí tránh dùng mã liên tiếp vì lý do bảo mật kinh doanh không muốn lộ sản lượng đơn!).
  - **Đứt gãy nhẹ thứ tự thời gian (Out-of-order IDs):** Đơn tạo sau ở Worker 1 (mã `45`) có thể có ID nhỏ hơn đơn tạo trước ở Worker 2 (mã `51`).

---

#### Slide 16 — Cấp mã theo lô: số liệu thực nghiệm (`09:40–10:15`)
- **Mục tiêu & Nhận xét:** Tách biến hoàn hảo (ablation study) chứng minh định lượng hiện tượng *dịch chuyển nút thắt*: ở `N = 1` cấp lô gần như vô tác dụng trên MySQL/TiDB, nhưng lên `N = 9` cấp lô tăng vọt tới `2,5×`!
- **Cơ sở lý thuyết:** Kiểm chứng trực tiếp tương tác phi tuyến (*epistatic interaction*) giữa hai nút thắt nối tiếp: khi $\text{TPS}_{\text{stock}} \ll \text{TPS}_{\text{district}}$ (tại $N=1$), tăng $\text{TPS}_{\text{district}}$ lên 50 lần vẫn không nhích nổi $\min(\text{TPS}_{\text{stock}}, \text{TPS}_{\text{district}})$. Ngược lại, trên **MongoDB** ở `N=1`, vì `district` bị sửa bên trong cùng giao dịch đa tài liệu với `stock`, bỏ cập nhật `district` giúp rút ngắn thời gian sống giao dịch và loại bỏ một điểm gây `WriteConflict` thứ hai → MongoDB tăng ngay `+21%`!
- **Giải mã TỪNG con số trên Slide 16 (Bảng 2.4.2 & C.3.1, 64 khách, trung vị 3 lượt):**
  - **Cột `1 slot, một món` (N = 1):**
    - MySQL: `425 → 397` (**`−7%`**, chính xác `−6,59%`, nằm trong nhiễu + chi phí tách giao dịch xin lô).
    - MongoDB: `668 → 808` (**`+21%`**, chính xác `+20,96%`, abort giảm `15,9% → 12,5%` nhờ bớt xung đột trên `district` trong giao dịch đa tài liệu).
    - TiDB: `246 → 229` (**`−7%`**, chính xác `−6,91%`).
  - **Cột `9 slot, một món` (N = 9):**
    - MySQL: `1.504 → 1.847` (**`+23%`**, hay `1,23×`).
    - MongoDB: `1.893 → 2.854` (**`+51%`**, hay `1,51×`; `p99` tụt mạnh `344 → 184 ms`).
    - TiDB: `958 → 1.286` (**`+34%`**, hay `1,34×`).
  - **Cột `9 slot, Zipf θ = 0,9` (N = 9):**
    - MySQL: `1.423 → 1.786` (**`+26%`**, hay `1,26×`).
    - MongoDB: `1.874 → 3.060` (**`+63%`**, hay `1,63×`).
    - TiDB: `912 → 2.276` (**`+150%`**, hay **`2,50×`**!).
    - *Tại sao TiDB ở $\theta = 0,9$ lại tăng tới `+150%` (mạnh hơn cả ở chế độ một món `+34%`)?* Vì ở $\theta=0,9$, tải `stock` đã rải ra nhiều mặt hàng khác nhau nên gần như không còn nghẽn `stock`; **10 dòng `district` trở thành nút thắt chi phối tuyệt đối** trên 1 Region nóng của bảng `district` → gỡ khóa `district` giải phóng ngay gấp `2,5×` TPS!
  - Khoảng chốt trên slide: **`1,2–2,5 lần`** (từ `1,23×` MySQL đến `2,50×` TiDB).
- **Hạn chế & Đánh đổi:** Nhóm chỉ cố định kích thước lô = **`50`**, chưa khảo sát độ nhạy theo kích thước lô (ví dụ `10, 50, 200, 1.000`). Ngoài ra ở chế độ 1 kho chỉ có 10 quận; nếu có 100 quận trải đều nhiều kho thì áp lực `district` sẽ nhẹ hơn.

---

#### Slide 17 — Tải vòng mở và bộ điều tiết AIMD (`10:15–10:55`)
- **Mục tiêu & Nhận xét:** Giới thiệu hai khái niệm nâng cao rất đắt giá trong kỹ thuật đánh giá hiệu năng hệ thống: **Tải vòng mở (Open-loop Workload)** chống *Coordinated Omission*, và **Bộ điều tiết đồng thời AIMD** kiểu kiểm soát tắc nghẽn TCP.
- **Cơ sở lý thuyết:**
  1. **Vòng đóng (Closed-loop) vs Vòng mở (Open-loop) & Lỗi *Coordinated Omission* (Gil Tene):**
     - Trong tải vòng đóng, mỗi trong $N_c$ client gửi 1 yêu cầu rồi **đợi xong mới gửi tiếp**. Khi DB bị chậm, tốc độ gửi yêu cầu tự động chậm theo → vô tình che giấu hiện tượng hàng đợi dồn đọng!
     - Trong tải vòng mở (`ArrivalFeed` trong `src/flashsale/workload/throttle.py`), yêu cầu được phát theo lịch độc lập với tốc độ xử lý của DB (`50%–120%` tải đỉnh). Độ trễ được đo từ **thời điểm yêu cầu đáng lẽ phải được gửi** (gồm cả thời gian chờ hàng đợi ứng dụng) → phản ánh đúng trải nghiệm người dùng khi Flash-sale bị quá tải (*Queueing Delay* theo lý thuyết hàng đợi $M/M/c/K$ với dung lượng hàng đợi hữu hạn $K = 64$/worker).
  2. **Thuật toán AIMD (Additive Increase, Multiplicative Decrease — Chiu & Jain 1989):**
     - Tương tự cơ chế kiểm soát tắc nghẽn TCP Reno (và Netflix Concurrency Limits): duy trì cửa sổ giới hạn số giao dịch đồng thời $L$ được phép chạm vào điểm nóng (`hot_items`).
     - Mỗi chu kỳ 1 giây, quan sát `p99` dịch vụ (tách riêng khỏi thời gian chờ hàng đợi để tránh phản hồi giả) và `abort_rate`:
       - Nếu `p99 > 500 ms` **hoặc** `abort_rate > 10%`: cắt giảm theo cấp số nhân $L \leftarrow \max(1, \lfloor L/2 \rfloor)$.
       - Ngược lại: tăng chậm tuyến tính $L \leftarrow L + 1$.
     - **Mục tiêu lý thuyết:** Giữ hệ thống hoạt động ở đỉnh đường cong thông lượng (*knee of the throughput curve*) trước khi rơi vào vùng suy giảm ngược (*thrashing / retrograde region*) nơi càng nhiều luồng đồng thời thì `p99` càng nổ tung và TPS càng sập.
- **Giải mã con số trên Slide 17:**
  - Thiết lập: **`256 khách`**, **`θ = 0,9`**, **`9 slot`**, **`lô 50`**.
  - **`50–120% tải đỉnh`**: lấy mốc 100% là đỉnh vòng đóng 64 khách (`~3.100 req/s` MongoDB; `~1.800 req/s` MySQL) → quét 4 mức: MongoDB `{1.500, 2.500, 3.100, 3.700}` req/s; MySQL `{900, 1.450, 1.800, 2.200}` req/s.
  - **`Tối đa 64 yêu cầu / tiến trình`**: hàng đợi hữu hạn chống tràn RAM; đầy thì trả `busy` ngay (load shedding).
  - **`500 ms`**, **`10%`**, **`⌊L/2⌋`**, **`+1`/giây**: tham số mặc định theo đặc tả bộ điều tiết AIMD (`SharedThrottle`).
- **Hạn chế:** Chưa đo tải vòng mở trên **TiDB** (đã ghi rõ trên slide). Ngoài ra, thuật toán chỉ dùng **1 ngưỡng tĩnh `500 ms`** và tốc độ hồi phục cực chậm **`+1`/giây** (trong khi trần 256 luồng bị chia đôi liên tục chỉ mất 8 giây để rơi từ 256 về 1, nhưng cần tận 255 giây mới hồi lại được — bất đối xứng quá mạnh trong lượt đo 60 giây!).

---

#### Slide 18 — Điều tiết AIMD: số liệu theo ngưỡng (`10:55–11:40`)
- **Mục tiêu & Nhận xét:** Phản ánh trung thực kết quả trái ngược giữa MongoDB (rất tốt) và MySQL (phản tác dụng ở 500 ms, cần hiệu chỉnh ngưỡng) — thể hiện tư duy thực nghiệm biết nghi ngờ và kiểm chứng độ nhạy tham số thay vì bỏ qua kết quả xấu!
- **Cơ sở lý thuyết:**
  - **Vì sao AIMD cực hiệu quả trên MongoDB nhưng lại gây hại ở `500 ms` trên MySQL?**
    - **Trên MongoDB:** Ở 256 khách, khi không điều tiết, 256 luồng cùng lao vào 9 slot tạo ra xung đột `WriteConflict` và retry kéo `p99` lên `315–327 ms` (nhưng vẫn **dưới 500 ms**). AIMD giữ mức đồng thời ở vùng tối ưu, dập tắt bão retry → **cắt giảm `p99` 3,3–4,9 lần (`315 → 96 ms`, `327 → 67 ms`)** trong khi vẫn đáp ứng trọn vẹn `3.700 req/s` với `0%` từ chối!
    - **Trên MySQL:** Do MySQL ghi bền kép (`redo + binlog`) dưới khóa 2PL trên đĩa 3.000 IOPS, **độ trễ `p99` tự nhiên khi không điều tiết đã là `555 ms` (ở 1.800 req/s) và `1.736 ms` (ở 2.200 req/s)** — đều lớn hơn `500 ms`! Do đó điều kiện `p99 > 500 ms` bị kích hoạt liên tục từng giây → $L$ bị cắt đôi liên hồi tụt xuống sàn (`1–2` luồng), biến chính bộ điều tiết thành nút cổ chai nhân tạo làm tràn hàng đợi 64 chỗ → từ chối `20,7%–50,5%`, `p99` (tính cả chờ hàng đợi) nổ tung lên `4.712–5.172 ms`, TPS sụt `−22%` đến `−48%`!
  - **Vì sao nới ngưỡng lên `1s–2s` trên MySQL cũng chỉ ngang bằng chứ không vượt chia slot?** Vì MySQL dùng khóa 2PL (0% abort), ở `2.200 req/s` MySQL không bị sụp đổ thông lượng (*throughput collapse*) như bão `WriteConflict` — nó đơn giản đang chạm trần phục vụ ~`2.041 TPS`. Khi không có *thrashing*, giới hạn đồng thời không thể tạo thêm năng lực phục vụ vật lý.
- **Giải mã TỪNG con số trên Slide 18 (Bảng 2.4.3–2.4.4, 256 khách, `θ=0,9`, 9 slot, lô 50, trung vị 3 lượt):**
  - `MongoDB 3.100 req/s`: Không điều tiết `3.099 / 315 ms / 0%` → Ngưỡng 500 ms `3.100 / 96 ms / 0%` (`p99` giảm **3,28×**).
  - `MongoDB 3.700 req/s`: Không điều tiết `3.699 / 327 ms / 0%` → Ngưỡng 500 ms `3.700 / 67 ms / 0%` (`p99` giảm **4,88×**).
  - `MySQL 1.800 req/s`: Không điều tiết `1.788 / 555 ms / 0%` → Ngưỡng 500 ms `1.399 / 4.712 ms / 20,7%` (TPS giảm `−21,8%`) → Nới `1s`: `1.800 / 598 ms / 0%`.
  - `MySQL 2.200 req/s`: Không điều tiết `2.041 / 1.736 ms / 5,7%` → Ngưỡng 500 ms `1.071 / 5.172 ms / 50,5%` (TPS giảm **`−47,5%` ≈ `−48%`**) → Nới `2s`: `2.034 / 1.634 ms / 5,9%` (và ở Slide 35 có thêm mốc `1s`: `1.908 / 2.128 ms / 12,8%`).
  - *(Ghi chú nhỏ nếu bị hỏi sự khác biệt nhẹ giữa Bảng 2.4.3 và Bảng 2.4.4 trên MySQL: Bảng 2.4.3 là phiên đo chung `mysql-t3` [`1.798 / 580 ms` và `2.055 / 1.750 ms`], còn Bảng 2.4.4 là phiên đo độ nhạy `mysql-p3sens` chạy tất cả 3 ngưỡng trong cùng 1 phiên để loại trôi hiệu năng [`1.788 / 555 ms` và `2.041 / 1.736 ms`] — sai lệch giữa 2 phiên <1%.)*
- **Hạn chế & Đánh đổi:**
  - Ở `3.700 req/s` (`256 khách`), MongoDB vẫn phục vụ `3.700/3.700` (`0%` từ chối) → **thí nghiệm chưa đẩy MongoDB vào trạng thái quá tải thật sự**, và ở `128 khách` lợi ích giảm `p99` trên MongoDB không đồng đều (Bảng C.3.2: ở `1.500 req/s`, `p99` lại tăng nhẹ `28 → 60 ms`).
  - **Chưa đo tải vòng mở trên TiDB.**

---

#### Slide 19 — Cơ chế đặc thù của các DBMS (`11:40–13:05`)
- **Mục tiêu & Nhận xét:** Slide dày thông tin nhất của phần 2.4 (85 giây — hợp lý, 145 wpm vừa đẹp!), đặt 3 cột song song chứng minh: **tối ưu đặc thù ở tầng động cơ có thể tạo con số ấn tượng, nhưng luôn đi kèm bẫy TPS ảo hoặc đánh đổi ACID nghiêm trọng**.
- **Cơ sở lý thuyết cho từng cột:**
  1. **MySQL 8.4 (InnoDB):**
     - *Stored Procedure (`1 CALL`):* Trong 2PL, thông lượng trên khóa nóng tỉ lệ nghịch với **Lock Hold Time** ($T_{\text{hold}}$). Chạy SQL từ ứng dụng (mốc `legacy`) buộc MySQL phải giữ `X-lock` trên dòng `stock` trong lúc chờ các vòng mạng RTT (client nhận kết quả `SELECT FOR UPDATE` → xử lý Python → gửi `UPDATE` → gửi `INSERT orders`/`order_line` → gửi `COMMIT`). Gom toàn bộ vào Stored Procedure chạy trong 1 lệnh `CALL` triệt tiêu toàn bộ RTT giữa các câu lệnh trong khi đang giữ khóa → giảm $T_{\text{hold}}$ → tăng thật cả TPS lẫn số đơn!
     - *`FOR UPDATE NOWAIT`:* Không xếp hàng chờ khóa; gặp dòng đang bị khóa thì trả ngay `Error 3572 (ER_LOCK_NOWAIT)` trong `0 ms`. Khác hoàn toàn **`SKIP LOCKED`** (bỏ qua dòng bị khóa để chọn dòng rảnh khác trong pool — không dùng được khi chỉ có 1 dòng tồn kho!).
     - *Khóa theo thứ tự `i_id` (`--lock-order`):* Phá vỡ điều kiện **Circular Wait** (một trong 4 điều kiện cần của Coffman cho Deadlock) bằng thứ tự toàn phần (*total ordering*) khi giao dịch khóa nhiều dòng `stock`. Với đơn chỉ có 1 món, tập khóa có kích thước 1 nên không phát sinh chu trình → TPS không đổi.
  2. **MongoDB 8.0 (WiredTiger):**
     - *Mô hình nhúng + bỏ giao dịch đa tài liệu (Thiết kế b):* Trong MongoDB, thao tác trên **1 tài liệu đơn lẻ luôn nguyên tử** (*Single-document Atomicity*). Nhúng mảng `order_lines` vào thẳng `orders` đảm bảo `orders` + `order_lines` luôn nguyên tử mà không cần Multi-document Transaction, đồng thời trừ kho bằng `updateOne({s_quantity: {$gte: q}}, {$inc: {s_quantity: -q}})` đơn tài liệu (dùng khóa ghi ngắn mức tài liệu trong WiredTiger, không cần giữ snapshot đa tài liệu nên triệt tiêu bão `WriteConflict`). **Đánh đổi chí mạng:** hai lệnh `updateOne(stock)` và `insertOne(orders)` là **hai giao dịch rời nhau** → nếu ứng dụng chết giữa 2 lệnh, kho bị trừ vĩnh viễn không có đơn (**vi phạm Atomicity & INV2**).
  3. **TiDB 8.5 (Pessimistic vs Optimistic):**
     - *Pessimistic (mặc định):* Gặp DML là xin khóa bi quan ngay trên TiKV → xếp hàng trật tự, 0% hủy.
     - *Optimistic (Percolator nguyên bản):* Hoãn toàn bộ việc kiểm tra xung đột tới tận pha **Prewrite của 2PC** lúc `COMMIT`. Khi 128 khách cùng đọc 1 dòng nóng ở thời điểm gần nhau rồi cùng chạy tới `COMMIT`, chỉ **1 giao dịch thắng**, còn **127 giao dịch kia đều phát hiện khóa đã có phiên bản mới hơn `start_ts` → bị hủy hàng loạt** (*Livelock / Abort Thrashing*)!
- **Giải mã TỪNG con số trên Slide 19 (Bảng 2.4.5 & C.3.3, 128 khách, một món, 60 s, trung vị 3 lần):**
  - **MySQL:**
    - Mốc `legacy` (`SELECT FOR UPDATE` rồi `UPDATE`): **`375 TPS`**, **`11.214` đơn New-Order** (`11.286` Payment), `0%` abort, `p99 = 907 ms`.
    - `Stored Procedure`: **`633 TPS`** ($+68,8\% \approx \mathbf{+69\%}$), **`18.962` đơn** ($+69,1\% \approx \mathbf{+69\%}$; `19.033` Payment), `p99 = 563 ms`.
    - `FOR UPDATE NOWAIT`: **`644 TPS`** ($+71,7\% \approx \mathbf{+72\%}$), nhưng đơn đặt tụt xuống **`10.052` đơn** ($-10,4\% \approx \mathbf{-10\%}$!), `p99 = 340 ms`, **`65%` yêu cầu New-Order bị hủy tức thì Error 3572** (abort tổng `32,4%`), TPS tăng giả hoàn toàn nhờ **`28.656` lượt Payment**!
    - `Khóa theo thứ tự i_id`: **`379 TPS`** ($+1,1\% \approx \mathbf{+1\%}$), `11.345` đơn, `p99 = 904 ms`.
  - **MongoDB:**
    - Mốc đa tài liệu (Thiết kế a): **`845 TPS`**, **`16.446` đơn** (`34.261` Payment), `p99 = 341 ms`, `retry_pct = 44,3%` (`abort_pct = 26,0%`).
    - Mô hình nhúng bỏ giao dịch (Thiết kế b): **`8.354 TPS`** ($8.354/845 = \mathbf{9,89\times} \approx \mathbf{9,9\times}$), **`250.616` đơn** (`250.627` Payment; $250.616/16.446 = \mathbf{15,24\times} \approx \mathbf{15,2\times}$), `p99 = 30 ms`, `retry_pct = 0,027% ≈ 0%`, CPU máy tạo tải **`78%`** (nên `8.354 TPS` có thể chỉ mới là cận dưới!).
  - **TiDB:**
    - `Bi quan`: **`250 TPS`**, **`7.486` đơn** (`7.533` Payment), **`0%` hủy**, `p99 = 1.045 ms`.
    - `Lạc quan`: **`22 TPS`** (**`−91%`**, chính xác `−91,2%`), chỉ **`63` đơn** (**`−99,2%`**, chính xác `−99,16%`; `1.217` Payment), **`46%` abort tổng** (tức ~99% New-Order bị hủy!), `p99 = 3.790 ms`.
    - Kiểm chứng tải nhẹ hơn (`θ = 0,9, 32 khách`): Lạc quan **`152 TPS`** vs Bi quan **`798 TPS`** (thua $798/152 = \mathbf{5,25\times} > 5\times$).
- **Hạn chế & Đánh đổi:**
  - *Stored Procedure:* Dính chặt logic nghiệp vụ vào DB, khó kiểm soát phiên bản/CI-CD/mở rộng ngang tầng ứng dụng.
  - *MongoDB nhúng:* **Gộp hai biến cùng lúc** (nhúng `order_lines` + bỏ giao dịch đa tài liệu — làm rõ ở Slide 32) và **phá vỡ INV2 khi app chết giữa 2 lệnh**. Muốn dùng trong thực tế phải bổ sung *Outbox / Saga / Đối soát bù* (như Alibaba Cloud Tair ở Slide 27).
  - *Khóa theo `i_id`:* Thí nghiệm Bảng 2.4.5 đo ở chế độ "một món" nên chưa định lượng số deadlock giảm được ở đơn nhiều món (dù ở Bảng 2.2.2 đã ghi nhận `23` deadlock tại `θ=0,9` trên MySQL và `22` deadlock trên TiDB khi đơn có 1–5 món).

---

### Cụm E: Kiến trúc phân tán TiDB, Mở rộng TiKV, 2PC & Sao chép 1–3 bản sao (Slide 20–23)

#### Slide 20 — Kiến trúc phân tán TiDB (`13:05–13:45`)
- **Mục tiêu & Nhận xét:** Xây dựng trực giác kiến trúc 3 tầng (TiDB Server / PD / TiKV) để người nghe hiểu **tại sao** thêm máy TiKV không tự động tăng tốc Hot SKU trước khi xem bảng số liệu ở Slide 21. *(Lỗi kỹ thuật nhỏ file PPTX: có orphan rel `chart3.xml`, không ảnh hưởng khi chiếu.)*
- **Cơ sở lý thuyết:**
  - **Ánh xạ dữ liệu SQL → Key-Value có thứ tự trong TiKV:** Mỗi dòng bảng được mã hóa thành khóa `t{tableID}_r{rowID}` và sắp xếp theo thứ tự từ điển trong RocksDB. Dải khóa liên tục được cắt thành các **Region** (~96 MiB mặc định).
  - **Đơn vị đồng thuận là Region (Multi-Raft):** Mỗi Region là một nhóm Raft độc lập gồm 1 **Leader** (nhận toàn bộ đọc/ghi mạnh) và các Follower. Do một khóa `stock(1, hot_item)` tại một thời điểm chỉ nằm trong **đúng 1 Region → đúng 1 Leader trên duy nhất 1 nút TiKV**, mọi lệnh ghi vào khóa đó buộc phải đi qua duy nhất 1 nút đó bất kể cụm có 3 hay 30 nút TiKV!
  - **Vai trò của PD (Placement Driver):** Đảm nhiệm hai việc tối quan trọng: (1) Cấp **TSO (Timestamp Oracle)** — dấu thời gian logic + vật lý đơn điệu tăng toàn cục giúp MVCC và 2PC xác lập thứ tự toàn phần mà không cần đồng hồ vật lý đồng bộ tuyệt đối (khác TrueTime của Google Spanner); (2) Điều phối cân bằng Region/Leader giữa các store TiKV.
- **Giải mã con số / ký hiệu:** 3 tầng (`TiDB Server`, `PD`, `3 nút TiKV` chứa `Region A/B/C Leader` dùng `RocksDB + Raft`).
- **Hạn chế & Đánh đổi:** Tách tầng Compute–Storage giúp mở rộng độc lập SQL và KV, nhưng đánh đổi bằng **độ trễ mạng nội bộ (RPC tới PD xin TSO + RPC tới TiKV)** — đó là lý do ở cùng ngân sách 24 vCPU đơn cụm, độ trễ cơ sở của TiDB cao hơn MySQL/MongoDB cục bộ.

---

#### Slide 21 — Mở rộng TiKV: cần phân tán tải ghi (`13:45–14:30`)
- **Mục tiêu & Nhận xét:** Trả lời nửa đầu **Câu hỏi 3** bằng thiết kế thực nghiệm **Ma trận 2×2** cực kỳ chặt chẽ (tách rõ hiệu ứng thêm máy, hiệu ứng chia slot, và hiệu ứng tương tác), được kiểm chứng lặp lại trên **2 lần dựng cụm độc lập**.
- **Cơ sở lý thuyết:**
  - **Hiệu ứng tương tác nhân (Super-additive / Multiplicative Interaction):**
    - Nếu chỉ thêm máy (`1 → 3 TiKV`) mà giữ 1 dòng tồn: bị chặn bởi **điểm nóng khóa tuần tự** trên 1 Region Leader (`CPU TiKV` chỉ `66% / 123% / 63%`, còn dư rất nhiều CPU nhưng không dùng được!).
    - Nếu chỉ chia `27 slot` trên `1 TiKV`: gỡ được nghẽn khóa logic, nhưng cả `136 Region` của `stock_slot` nằm gọn trên 1 nút TiKV 2 vCPU → **chạm trần cứng CPU `200%`**!
    - Khi **kết hợp cả hai** (`27 slot` + `SPLIT TABLE` + PD đặt đều `46/45/45` Region lên 3 TiKV): vừa gỡ nghẽn khóa logic, vừa giải phóng trần CPU `200% → 600%` (3 nút × 2 vCPU) → hệ số mở rộng của riêng việc thêm máy vọt lên **`2,51–2,64×`** (đạt **84%–88% hiệu suất mở rộng tuyến tính lý tưởng `3,0×`**)!
  - **Điểm nóng khóa chính tự tăng (`AUTO_INCREMENT` Write Hotspot) & `AUTO_RANDOM`:** Trong TiKV, bảng lưu theo thứ tự khóa chính; `AUTO_INCREMENT` dồn 100% lệnh `INSERT` mới vào cuối dải khóa (đúng 1 Region cuối). **`AUTO_RANDOM`** trộn các bit ngẫu nhiên (*shard bits*) vào phần bit cao của khóa nguyên 64-bit, tự động rải đều các lệnh `INSERT` lên toàn bộ các Region/TiKV!
- **Giải mã TỪNG con số trên Slide 21 (Bảng 2.5.1, C.4.1–C.4.3, `PLACEMENT-2x2.md`, 64 khách, `θ=0,9`, lô 50, `W=12`, 2 lần dựng cụm, mỗi TiKV 2 vCPU = trần 200%):**
  - **1 dòng, `1 → 3 TiKV`:** Lần dựng 1: `616 → 751` (`1,22×`); Lần dựng 2: `631 → 812` (`1,29×`) → **`1,22–1,29×`**. CPU 3 TiKV (lần 1): **`66% / 123% / 63%`** (lệch hẳn về `tikv2` đang giữ Leader nóng).
  - **1 TiKV, `1 → 27 slot`:** Lần dựng 1: `616 → 845` (`1,37×`); Lần dựng 2: `631 → 908` (`1,44×`) → **`1,37–1,44×`**. CPU 1 TiKV: **`200%`** (chạm trần tuyệt đối; `136 Region` `stock_slot` dồn trên 1 nút).
  - **27 slot, `1 → 3 TiKV`:** Lần dựng 1: `845 → 2.121` (`2,51×`); Lần dựng 2: `908 → 2.397` (`2,64×`) → **`2,51–2,64×`**. CPU 3 TiKV: **`138% / 199% / 190%`** (136 Region trải đều `46 / 45 / 45`; TiDB Server mới dùng `844% / 1.600%`).
  - **Hiệu ứng kết hợp (`1 dòng, 1 TiKV` → `27 slot, 3 TiKV`):** Lần 1: `616 → 2.121` (**`3,44×`**); Lần 2: `631 → 2.397` (**`3,80×`**) → **`3,44–3,80×`**!
  - **Khóa chính `orders` (Bảng C.4.3, tải đều `θ=0`, 64 khách, không dùng lô):**
    - `AUTO_INCREMENT`: `766 → 1.682 TPS` = **`2,20×`**.
    - `AUTO_RANDOM`: `788 → 2.222 TPS` = **`2,82×`** (đạt 94% mở rộng tuyến tính lý tưởng `3,0×`!).
- **Hạn chế & Đánh đổi:**
  - Cụm 1 TiKV và cụm 3 TiKV được dựng tách biệt (nên mới chạy kiểm chứng 2 lần dựng cụm độc lập; 4/5 cấu hình tái lập với độ lệch TPS `2–13%`, riêng `N=3` dao động mạnh giữa 2 lần dựng: `2,44×` vs `1,72×`, và `N=27` trên 3 TiKV lần 1 có khoảng `min–max` khá rộng `1.545–2.188 TPS`).
  - Thí nghiệm dùng `rf = 1` và chủ động `SPLIT TABLE` + chuyển Leader qua PD API (trong sản xuất cần cấu hình `PRE_SPLIT_REGIONS` / Placement Rules thay vì để PD tự tách muộn khi đã nghẽn).
  - Dùng `AUTO_RANDOM` làm mất tính tăng đơn điệu theo thời gian của khóa chính `orders`.

---

#### Slide 22 — Giao dịch 2PC liên Region và kết quả (`14:30–15:30`)
- **Mục tiêu & Nhận xét:** Giải thích rõ giao thức **Percolator 2PC** của TiDB và báo cáo kết quả thực nghiệm đơn 1–4 kho một cách **cực kỳ trung thực về mặt thống kê** (chỉ kết luận những gì vượt khỏi khoảng chồng lấn `min–max`).
- **Cơ sở lý thuyết:**
  - **Percolator 2PC (Peng & Dabek, OSDI 2010 — nền tảng giao dịch phân tán của TiDB):** Không cần bộ điều phối bền vững trung tâm như 2PC cổ điển; thay vào đó chọn **1 khóa làm Primary Key**, mọi khóa còn lại là **Secondary Keys** lưu con trỏ trỏ về Primary:
    1. *Lấy `start_ts` từ PD:* Xác định ảnh chụp MVCC nhất quán cho toàn giao dịch.
    2. *Pha 1 — Prewrite (song song tới mọi Region):* Kiểm tra xung đột ghi (có phiên bản nào commit sau `start_ts` hoặc khóa của giao dịch khác không); nếu sạch thì ghi dữ liệu vào cột `Default` và đặt khóa tạm vào cột `Lock` trên cả Primary và Secondary. Nếu bất kỳ Region nào lỗi → hủy toàn bộ (`Rollback`).
    3. *Pha 2 — Commit:* Lấy `commit_ts` từ PD → **chốt khóa Primary trước** (chuyển sang cột `Write` với `commit_ts` và xóa `Lock`). **Khoảnh khắc Primary commit xong là điểm nguyên tử không thể đảo ngược** của cả giao dịch! Sau đó hoàn tất các khóa Secondary (nếu TiDB Server sập trước khi xong Secondary, giao dịch khác gặp Secondary Lock sẽ tra về Primary để biết quyết định thực — cơ chế *Lock Resolution*).
  - **Các tối ưu hiện đại trong TiDB v8.5.7 (bật mặc định):**
    - *1PC (`tidb_enable_1pc = ON`):* Nếu toàn bộ khóa ghi của giao dịch nằm gọn trong **1 Region duy nhất**, bỏ hẳn 2PC, commit trong 1 lượt RPC.
    - *Async Commit (`tidb_enable_async_commit = ON`):* Cho phép trả `ACK` cho client ngay sau khi xong Prewrite nếu đảm bảo tính toán được `min_commit_ts` từ các Secondary, giảm 1 RTT mạng ở pha 2.
- **Giải mã TỪNG con số trên Slide 22 (Bảng 2.5.2 & C.4.4, 3 TiKV, `W=12`, 64 khách, tải đều `θ=0`, 3 lượt):**
  - **`1 kho`:**
    - `PD tự quyết`: **`1.569 TPS` (`163 ms`)** — khoảng min–max: `1.343–1.829`.
    - `Tách (spread)`: **`1.459 TPS` (`209 ms`)** — khoảng min–max: `1.282–1.580`.
    - `Gom (group)`: **`2.022 TPS` (`133 ms`)** — khoảng min–max: `1.664–2.158`.
    - → So sánh thống kê: `Gom` (`1.664–2.158`) **tách biệt hoàn toàn** với `Tách` (`1.282–1.580`) nên kết luận chắc chắn gom tốt hơn tách ở 1 kho (`+38,6%`). Nhưng `Gom` vs `PD tự quyết` (`1.343–1.829`) có **khoảng min–max chồng nhau** (`1.664 < 1.829`) dù trung vị cao hơn `29%`, nên nhóm **không vội kết luận** gom hơn PD tự quyết!
  - **`2 kho`:** PD `1.746 (135)` [`1.520–1.765`], Tách `1.562 (189)` [`1.525–1.620`], Gom `1.455 (202)` [`1.399–2.046`] → khoảng chồng nhau toàn bộ.
  - **`3–4 kho`:** PD `1.487 (158)` [`1.351–1.789`], Tách `1.539 (183)` [`1.371–1.610`], Gom `1.462 (203)` [`1.456–1.796`] → khoảng chồng nhau toàn bộ.
- **Hạn chế & Đánh đổi (Nêu sắc bén khi hội đồng hỏi *"Sao không thấy chi phí 2PC?"*):**
  1. **Đơn 1 kho thực tế đã là giao dịch đa Region:** `New-Order` ghi vào 5 bảng (`stock`, `district`, `orders`, `new_order`, `order_line`) nằm trên nhiều Region khác nhau → đã phải đi qua 2PC rồi, không kích hoạt được 1PC!
  2. **Mạng nội bộ cùng 1 AZ cực nhanh (`RTT ~0,14–0,15 ms`):** Chi phí thêm 1–2 RPC sang TiKV khác quá bé so với độ trễ giao dịch `~150–200 ms`, bị chìm vào nhiễu tự nhiên giữa 3 lần lặp.
  3. **Nhiễu từ bộ sinh đơn & chưa cô lập đường commit:** Đơn nhiều kho có số dòng rút khác nhau (từ số kho đến 5 rồi gộp món trùng), và nhóm chưa tắt `Async Commit`/`1PC` để tách chi phí thuần 2PC. (Tài liệu `MRVs & Chiller` đã thiết kế sẵn thí nghiệm cố định 4 dòng hàng để đo sạch trong giai đoạn mở rộng.)

---

#### Slide 23 — Đánh đổi 1–3 bản sao trên TiDB: hiệu năng và chịu lỗi (`15:30–16:25`)
- **Mục tiêu & Nhận xét:** Một trong những slide mạnh nhất toàn bài: chứng minh chi phí chịu lỗi `rf=3` bằng **thiết kế đảo thứ tự ABA (`rf=3 → rf=1 → rf=3`)**, chỉ ra đúng nút thắt ở **CPU TiKV** (không phải đĩa!), và nhấn mạnh nguyên tắc sống còn **`Replication ≠ Backup`**. *(Cảnh báo pacing: kịch bản hiện tại 227 từ / 55 s = **248 wpm** — BẮT BUỘC rút gọn ~60 từ và kéo thời lượng lên ~65–70 s!)*
- **Cơ sở lý thuyết:**
  - **Thuật toán đồng thuận Raft (Ongaro & Ousterhout 2014) & Quorum:** Với $R$ bản sao, số bản sao tối thiểu cần đồng thuận để ghi/bầu Leader là **Quorum** $Q = \lfloor R/2 \rfloor + 1$, chịu được tối đa $f = \lfloor (R-1)/2 \rfloor$ nút hỏng.
    - Với `rf = 1`: $Q = 1, f = 0$ → nhanh nhất vì không sao chép mạng, nhưng **chỉ cần 1 nút hỏng là mất vùng dữ liệu/gián đoạn** (SPOF — Single Point of Failure).
    - Với `rf = 3`: $Q = 2, f = 1$ → chịu được 1 nút/ổ đĩa hỏng (2 bản sao còn lại đủ đa số `2/3` để bầu Leader mới và tiếp tục phục vụ không mất dữ liệu đã commit).
  - **Vì sao `rf=3` nhân ba công việc CPU trên Multi-Raft?** Với mỗi lệnh ghi, Leader phải tuần tự hóa Raft entry, ghi log cục bộ, gửi RPC `AppendEntries` tới 2 Follower; mỗi Follower giải mã, ghi log, gửi phản hồi; sau khi đủ Quorum (`commit_log`), **cả 3 nút đều phải giải mã và `apply_log` vào RocksDB**! Vì mỗi TiKV chỉ có 2 vCPU, tải ghi phân tán đẩy CPU cả 3 nút chạm trần `200%` trước khi đĩa EBS kịp bão hòa.
  - **Thiết kế đảo thứ tự ABA (`rf=3 → rf=1 → rf=3`):** Loại bỏ hiện tượng **trôi hiệu năng theo thời gian (performance drift)** (do compaction, cache ấm dần hay biến động nền AWS) — chỉ khi cả Pha 1 và Pha 3 (`rf=3`) đều thấp hơn Pha 2 (`rf=1`) mới kết luận chắc chắn có chi phí sao chép.
  - **Chịu lỗi sao chép (`rf=3`) ≠ Sao lưu (`Backup / PITR`):** Replication bảo vệ **Tính sẵn sàng & Chịu lỗi vật lý** (sập server/hỏng ổ đĩa — High Availability), nhưng đồng bộ **mù quáng mọi thay đổi hợp lệ về mặt SQL**. Nếu ứng dụng có bug trừ sai kho hoặc quản trị viên chạy nhầm `DELETE/DROP`, dữ liệu sai lập tức được Raft nhân bản sang cả 3 bản sao trong vài mili-giây! Khôi phục lỗi logic bắt buộc phải dùng **Backup định kỳ + PITR (Point-in-Time Recovery)** lưu trữ tách biệt.
- **Giải mã TỪNG con số trên Slide 23 (Bảng 2.5.3, 3 TiKV `2 vCPU`/nút, 45 lượt VALID):**
  - **Chu trình `rf=3 (Pha 1) / rf=3 (Pha 3)` vs `rf=1 (Pha 2)`:**
    - `Tải đều (θ=0)`: `1.597 / 1.128` vs `2.147` → **`−26% / −47%`** (trôi nội bộ giữa Pha 1 & Pha 3 là `−29%`).
    - `Chia slot N=3`: `1.030 / 984` vs `1.370` → **`−25% / −28%`** (trôi `−4%`).
    - `Chia slot N=9`: `1.280 / 1.365` vs `2.391` → **`−46% / −43%`** (trôi `+7%`).
    - `Chia slot N=27`: `1.272 / 1.403` vs `1.915` → **`−34% / −27%`** (trôi `+10%`).
    - → **8/8 phép so sánh nhất quán 100% cùng chiều giảm `25–47%`**!
  - **Hàng ẩn ở footnote — `1 dòng nóng (p1, θ=0,9)`:** `667` (Pha 1) vs `535` (Pha 2 `rf=1`) vs `519` (Pha 3) → chênh lệch đảo chiều **`+25% / −3%`** (trôi `−22%`) nên **chưa kết luận**. *Nguyên nhân kỹ thuật nếu bị hỏi:* Khi đổi `max-replicas` 3→1→3, PD dịch chuyển Leader khiến 1 Region nóng duy nhất rơi vào các nút khác nhau (`CPU tikv2` nhảy `85% → 23% → 176%`), trong khi không nút nào chạm trần CPU nên nhiễu vị trí Region lấn át thuế Raft!
  - **Bằng chứng nút thắt CPU (không phải đĩa):**
    - Raft `commit_log`: `3,50 ms` (`rf=1`) → **`4,87–5,62 ms`** (`rf=3`), tăng **`+39%` đến `+61%`**!
    - Raft `apply_log`: `0,36 ms` → **`0,45–0,65 ms`**.
    - CPU cả 3 TiKV (pha 3 tải đều): **`197% / 200% / 199%`** (trần `200%`).
    - Đĩa EBS `%util`: chỉ **`39–48%`** ở `rf=3` (`34–38%` ở `rf=1`), độ trễ ghi đĩa `w_await` chỉ **`1,1–1,5 ms`** → chứng minh rõ ràng nút thắt là **CPU TiKV** chứ không phải I/O đĩa!
- **Hạn chế & Đánh đổi:**
  - Mức giảm `25–47%` gắn chặt với cấu hình **`2 vCPU / TiKV`** (trên nút TiKV 8–16 vCPU trong production, thuế CPU sẽ nhỏ hơn và nút thắt có thể chuyển sang độ trễ mạng liên AZ hoặc đĩa).
  - Metric Raft là trung bình cả pha, chưa tách từng điểm đo riêng lẻ; vẫn còn độ trôi `−29% đến +10%` giữa Pha 1 và Pha 3 nên nhóm trung thực báo cáo theo khoảng `25–47%` thay vì một con số duy nhất.

---

### Cụm F: Đổi lược đồ trực tuyến & Chuyển dữ liệu cũ (Slide 24–25)

#### Slide 24 — Đổi lược đồ khi đang bán hàng (`16:25–17:05`)
- **Mục tiêu & Nhận xét:** Mở sang **Câu hỏi 4** (Mục 2.6 & Phụ lục D) với một phát hiện vận hành cực kỳ thực tế: ngay cả `ALGORITHM=INSTANT` của MySQL 8.4 vẫn có thể đánh sập toàn bộ hệ thống bán hàng trong 57 giây vì bẫy **Metadata Lock (MDL)**!
- **Cơ sở lý thuyết:**
  1. **MySQL 8.4 — Ba thuật toán DDL & Bẫy Anti-Starvation của MDL:**
     - `COPY` (chép toàn bảng ~3 triệu dòng, mất ~22,7 s, chặn ghi) → `INPLACE` (sửa tại chỗ, đệm row log) → `INSTANT` (chỉ sửa định nghĩa bảng trong Data Dictionary trong `0,05 s`).
     - **Bẫy MDL:** Mọi lệnh `ALTER TABLE` — kể cả `INSTANT` — bắt buộc xin khóa **`EXCLUSIVE MDL`** ở pha mở đầu/kết thúc để đảm bảo không có giao dịch nào dùng phiên bản siêu dữ liệu cũ. Khi có 1 truy vấn báo cáo dài đang giữ `SHARED_READ MDL (GRANTED)`, lệnh `ALTER` xếp hàng ở `EXCLUSIVE (PENDING)`. Do quy tắc **chống đói khóa (anti-starvation)** của MySQL, **tất cả các giao dịch `SHARED_READ` / `SHARED_WRITE` đến sau `ALTER` đều bị chặn cứng đằng sau nó** → tạo hiệu ứng domino đóng băng toàn bảng (`0 TPS`)!
     - **Cách phòng vệ:** `SET SESSION lock_wait_timeout = 3` (giây) kèm vòng lặp retry cho phiên DDL: nếu quá 3 giây không lấy được `EXCLUSIVE MDL`, lệnh `ALTER` tự rút lui (`Error 1205`), lập tức xả hàng đợi giao dịch mua hàng đang chờ!
  2. **MongoDB 8.0 — Schemaless & Áp lực ghim Snapshot (Snapshot Pinning):**
     - Không cần `ALTER TABLE` để thêm trường `ol_discount` vào tài liệu mới (`0 s` đóng băng).
     - Tuy nhiên, khi chạy **`createIndex`** đồng thời với 1 giao dịch đa tài liệu giữ snapshot `60 s`: (i) pha chốt chỉ mục phải đợi giao dịch cũ nhả *intent lock*; (ii) nghiêm trọng hơn, WiredTiger buộc phải **ghim (pin) toàn bộ chuỗi lịch sử phiên bản MVCC trong cache `3 GiB`** để phục vụ snapshot 60 s đang mở → tăng áp lực đẩy trang (*eviction pressure*) khiến TPS tụt sâu dù không rơi về `0 TPS`.
  3. **TiDB 8.5 — Online DDL đa phiên bản kiểu Google F1 (Rae et al., VLDB 2013):**
     - Chuyển đổi lược đồ qua các **trạng thái trung gian** (*Absent → Delete Only → Write Only → Write Reorganization → Public*) sao cho tại mọi thời điểm chỉ tồn tại tối đa **2 phiên bản lược đồ kế tiếp** không xung đột nhau.
     - Cơ chế MDL thế hệ mới của TiDB cho phép tiến trình DDL đứng chờ giao dịch đọc cũ hoàn tất (*schema lease*), **nhưng không xếp hàng chặn các giao dịch mới** → duy trì `0 s` đóng băng!
  4. **Mẫu kiến trúc `Expand → Migrate → Contract`:** Tách hẳn bước mở rộng lược đồ (không chặn) khỏi bước chuyển đổi dữ liệu lịch sử (chạy nền có kiểm soát), trong thời gian chuyển tiếp giữ tương thích kép (đơn mới ghi thẳng `ol_discount` + `MIGRATED`, đơn cũ đọc/chuyển dần), xong mới đối soát và thu gọn.
- **Giải mã TỪNG con số trên Slide 24 (Bảng D.1, Docker sơ bộ 8 vCPU / 16 GiB, 64 khách, `θ=0,5`, `q=25%`, đọc mở `60 s`):**
  - **`2.998.678` dòng `order_line`:** Tổng số dòng dữ liệu nền của bảng lớn nhất trong TPC-C `W = 10` kho (chạy kiểm định 6 điều kiện sau chuyển đổi: bảo toàn đúng số dòng, `0` dòng `UNMIGRATED`, `0` dòng sai công thức).
  - **MySQL:** `INSTANT` không có đọc dài: `0 s` đóng băng (`1.420,2 TPS`). Có 1 giao dịch đọc mở `60 s` (DDL phát lúc `t = 5 s`): **`57 s` đóng băng `0 TPS`** (`502,1 TPS`, `47–52` giao dịch Flash-sale treo `PENDING` trong `performance_schema.metadata_locks`). Bật `lock_wait_timeout = 3` + retry: đóng băng giảm từ **`57 s → 2 s`** (`1.276,8 TPS`, tăng `2,54×`).
  - **MongoDB:** **`0 s` đóng băng** (`0 TPS`), nhưng `createIndex` gặp snapshot `60 s` làm TPS giảm **`2.125,5 → 706,1`** (tụt **`−66,8%`**).
  - **TiDB:** **`0 s` đóng băng** (`1.042,2 TPS`).
- **Hạn chế & Đánh đổi:** Toàn bộ Mục 2.6 là **đo sơ bộ trên 1 VM Docker (`8 vCPU / 16 GiB`)**, không trộn số TPS tuyệt đối với cụm AWS 24 vCPU; ngoài ra thí nghiệm tạo cột mới + index đơn giản, chưa kiểm thử các thao tác DDL nặng buộc viết lại toàn bảng (như đổi kiểu dữ liệu cột hay đổi khóa chính).

---

#### Slide 25 — Chuyển dữ liệu cũ: so sánh và khuyến nghị (`17:05–18:00`)
- **Mục tiêu & Nhận xét:** So sánh định lượng 3 chiến lược backfill dữ liệu lịch sử (Eager, Batch nền, Lazy lấy cảm hứng từ BullFrog SIGMOD 2021) và đưa ra quy trình vận hành 4 bước cực kỳ thực tiễn.
- **Cơ sở lý thuyết:**
  - **Đánh đổi cốt lõi (Migration Speed vs Foreground Impact):**
    - *Eager (chạy liên tục, `sleep = 0`, lô lớn):* Giành tối đa băng thông khóa, buffer pool và `fsync` đĩa → hoàn thành nhanh nhất nhưng gây tranh chấp nặng và tạo gai độ trễ đuôi khổng lồ cho luồng mua hàng.
    - *Batch nhỏ có nghỉ (`1.000` dòng theo tiền tố khóa chính cụm + `sleep 20 ms`):* Khóa phạm vi hẹp (chỉ vài chục trang lá B+Tree theo thứ tự tuần tự tránh random I/O), gom 1.000 dòng mới `fsync` 1 lần, và khoảng nghỉ `20 ms` đóng vai trò **van điều áp (pacing / throttling)** nhường tài nguyên cho giao dịch mua hàng xen kẽ. *(Lưu ý: tăng lô lên `5.000` dòng làm hại hơn — MySQL tụt `−26,3%`, TiDB tải cao tụt `−47,1%` vì phạm vi khóa và giao dịch 2PC quá lớn!)*
    - *Lazy (lấy cảm hứng từ BullFrog, SIGMOD 2021, cài đặt ở tầng ứng dụng):* Chỉ chuyển đổi bản ghi `UNMIGRATED` khi có truy vấn đọc "Xem đơn cũ" chạm vào nó, kết hợp quét nền rất chậm (`sleep ≥ 50 ms`). **Điểm mấu chốt giải thích vì sao Lazy thua Batch ở `q ≥ 25%`:** BullFrog gốc sửa nhân PostgreSQL để biến đổi trên trang RAM không tốn `fsync` riêng; còn khi triển khai ở **tầng ứng dụng**, mỗi lần Lazy chạm đơn cũ sẽ **biến một truy vấn `SELECT` MVCC siêu nhẹ thành một giao dịch `UPDATE + COMMIT (fsync)` đồng bộ**! Trên MySQL, độ trễ đọc nhảy từ `16,5 ms` (`read_clean`) lên **`575,0 ms`** (`read_migrated`, chậm **`34,8×`**; ở tải cao là `14,6 → 739,5 ms`, chậm **`50,7×`**)!
- **Giải mã TỪNG con số trên Slide 25 (Hình 2.6.2, Bảng D.2–D.4, Docker sơ bộ, `64 khách`, `θ=0,5`, `q=25%`):**
  - **Eager liên tục:**
    - MySQL **`−53,0%`** (tải cao `128c, θ=0,9`: tụt `−62,8%`, gai `p99` vọt **`22.201 ms = 22,2 s`**).
    - MongoDB **`−6,1%`**.
    - TiDB **`−42,0%`**.
    - Thời gian hoàn thành toàn bảng `2,998 triệu` dòng: **`71–127 s`** (nhanh nhất).
  - **Batch `1.000` dòng nghỉ `20 ms`:**
    - MySQL **`−16,3%`** (`1.499,6 → 1.255,2 TPS`).
    - MongoDB **`−0,6%`** (`2.185,4 → 2.172,4 TPS`).
    - TiDB **`−8,7%`**.
    - **Giảm `25,5×` gai `p99` trên MySQL tải cao:** Eager `22.201,0 ms` → Batch 1.000 `868,7 ms` ($22.201 / 868,7 = \mathbf{25,56\times} \approx 25,5\times$)!
  - **Lazy khi đọc:**
    - Giữ `p99` toàn pha sát nền nhất trên MongoDB (**`1,02×` nền**: `143,6` vs `140,7 ms`) và TiDB (**`1,13×` nền**), nhờ luồng nền chạy rất thưa.
    - Nhưng về TPS ở `q = 25%`: MySQL tụt `−28,7%` (`141.056` dòng bị chuyển on-demand), MongoDB tụt `−19,7%` (`228.944` dòng). Ở `q = 50%`, Batch `1.000` thắng Lazy **`+33,3%`** trên MySQL và **`+58,2%`** trên MongoDB. Chỉ ở `q = 5%` trên MySQL (`0,92%` bảng chuyển on-demand), trung vị Lazy (`1.027 TPS`) nhỉnh hơn Batch (`988 TPS`) nhưng khoảng `min–max` chồng nhau (`1.022–1.106` vs `980–1.041`).
- **Hạn chế & Đánh đổi:**
  - Số liệu sơ bộ trên 1 VM Docker; chưa quét `q ∈ {5%, 50%}` trên TiDB; và ở tải cao (`128c, θ=0,9`), khoảng `min–max` của Batch `1.000` và Eager chồng nhau trên TiDB và MongoDB.
  - Batch `1.000` nghỉ `20 ms` mất thời gian hoàn tất backfill dài hơn Eager đáng kể → nếu nghiệp vụ bắt buộc xong chuyển đổi trong vài phút (trước cửa sổ bảo trì ngắn), phải cân nhắc tăng dần kích thước lô có giám sát `p99`.

---

### Cụm G: Khuyến nghị, Giới hạn, Liên hệ thực tiễn & Tổng kết (Slide 26–29)

#### Slide 26 — Khuyến nghị triển khai và giới hạn nghiên cứu (`18:00–18:45`)
- **Mục tiêu & Nhận xét:** Thể hiện bản lĩnh khoa học trưởng thành — không chỉ khoe cái làm được mà chỉ thẳng điểm yếu của chính giải pháp của mình (phân mảnh `[2, 1, 1]`, dò slot khi hết hàng, 2 giới hạn thực nghiệm lớn) trước khi hội đồng kịp hỏi!
- **Cơ sở lý thuyết:**
  - **Điều kiện Hết hàng giả (*False Out-of-Stock / Fragmentation*):** Tại một trạng thái nhất quán $s = (s_1, \dots, s_N)$, một đơn mua số lượng $q$ bị từ chối oan khi và chỉ khi:
    $$\max_i(s_i) < q \le \sum_{i=1}^N s_i$$
    - Với ví dụ `[2, 1, 1]` và $q = 3$: $\max(s) = 2 < 3 \le 4 = \sum s$ → đơn mua 3 bị từ chối dù tổng kho vẫn còn 4!
    - **Hướng giải quyết lý thuyết (từ bài báo MRVs 2023 — *đề xuất chưa thực nghiệm*):** Giữ đường nhanh 1-slot khi còn nhiều hàng; khi 1 slot không đủ thì chuyển sang đường **gom nhiều slot có thứ tự khóa tăng dần `(supply_w_id, item_id, slot_id)`** trong cùng giao dịch ACID, trừ từng phần $d_k = \min(s_k, q_{\text{còn lại}})$, nếu đi hết vẫn thiếu thì rollback toàn bộ.
- **Giải mã con số trên Slide 26:**
  - **`6,4–8,5 lần`:** Hệ số tăng **số đơn đặt hàng thành công** khi dùng 27 slot + lô 50 mã ở tồn lớn (64 khách, một món).
  - **`[2, 1, 1]`, tổng `4`, mua `3`:** Ví dụ kinh điển minh họa phân mảnh cục bộ (Slide 33 khai triển tiếp thành cận trên $N(q-1)$).
  - **`25–47%`:** Mức giảm TPS của TiDB khi bật `rf=3` trên tải ghi phân tán (2 vCPU/TiKV).
  - **`1–4 kho` / `3 lần lặp`:** Phạm vi thí nghiệm E.a chưa tách được chi phí liên vùng khỏi nhiễu.
- **Hạn chế:** Hai giới hạn cốt lõi nhắc rõ trên slide: (1) đơn 1–4 kho chưa tách khỏi nhiễu trong 3 lần lặp; (2) tiêm lỗi mới dừng ở chết tiến trình ứng dụng, chưa kiểm tra sự cố/failover máy chủ DB.

---

#### Slide 27 — Đóng góp và liên hệ thực tiễn (`18:45–19:15`)
- **Mục tiêu & Nhận xét:** Kết nối thực nghiệm học thuật với 3 kiến trúc sản xuất hàng đầu thế giới (Shopify, Shopee, Alibaba Cloud) để chứng minh tính ứng dụng, đồng thời giữ thái độ khiêm tốn (*"chạy trên hạ tầng thử nghiệm riêng, không ngoại suy trực tiếp con số QPS"*). *(Cảnh báo pacing: kịch bản 121 từ / 30 s = **242 wpm** — nên rút xuống ~75–80 từ cho 30 s!)*
- **Cơ sở lý thuyết & Đối chiếu chuẩn xác (Phụ lục E):**
  1. **Shopify Engineering (2026) — Phân tách tồn kho trên MySQL ACID:**
     - Shopify bỏ Redis quay về MySQL ACID cho giữ hàng (*inventory reservations*), tách thành **pool tối đa 1.000 dòng/sản phẩm** (1 dòng = 1 đơn vị hàng) + `SELECT ... FOR UPDATE SKIP LOCKED` + `READ COMMITTED`, có nạp bù pool dưới khóa.
     - *Giống nhau:* Cùng nguyên lý phá nghẽn khóa dòng 97% (Slide 09) bằng cách chia nhỏ tồn kho thành nhiều dòng (Slide 14).
     - *Khác nhau (phải nói rõ nếu bị hỏi!):* Nhóm chia tĩnh $N \in \{1..27\}$ slot (mỗi slot chứa nhiều đơn vị) và chưa đo `SKIP LOCKED` (không đánh đồng `NOWAIT` với `SKIP LOCKED`!).
  2. **Shopee (PingCAP Case Study 2020) — Mở rộng ngang TiDB:**
     - Shopee chạy >20 cụm TiDB (>400 nút) cho dữ liệu lớn cần mở rộng ngang & Online DDL, từng gặp bài học khi gộp 1.000 bảng MySQL sang TiDB phải thiết kế lại mô hình dữ liệu/truy vấn. Khớp 100% với Ma trận 2×2 ở Slide 21: **phân tán khóa trước khi thêm TiKV**.
  3. **Alibaba Cloud (Tair/Redis + Hàng đợi bất đồng bộ):**
     - Dùng lớp lọc biên (>600k QPS) + Lua script trừ tồn nguyên tử trong RAM Tair (>100k QPS) + đẩy đơn qua Message Queue ghi bất đồng bộ xuống CSDL.
     - *Liên hệ sắc bén:* Một Lua script nguyên tử trong RAM **không tự tạo giao dịch nguyên tử xuyên qua hàng đợi và CSDL đơn hàng** nếu thiếu đối soát/phục hồi — bản chất y hệt **khoảng hở nguyên tử ở MongoDB nhúng** (Slide 19 & Mục 2.3.3)!
- **Giải mã con số / đóng góp:** 3 đóng góp kỹ thuật cụ thể nằm trọn trong repo `cuongpluss11/DBMS`: (1) Bộ sinh tải công bằng cho 3 hệ (`src/flashsale/workload/`), (2) Chương trình đối soát 3 luật tồn kho (`src/flashsale/validation/checks.py`), (3) Kịch bản tiêm lỗi Lost Update & Mất ACK sau commit (`src/flashsale/faults.py`, `scripts/fault_kill_cycles.py`).
- **Hạn chế khi liên hệ thực tiễn:** Thực nghiệm của nhóm bao phủ 3 khâu cuối (*Dịch vụ đặt hàng → DBMS bền vững → Đối soát*), chưa mô hình hóa quy trình *giữ hàng có TTL → chờ cổng thanh toán → hoàn tồn khi quá hạn*.

---

#### Slide 28 — Tổng hợp kết quả theo câu hỏi nghiên cứu (`19:15–19:50`)
- **Mục tiêu & Nhận xét:** Đóng vòng tròn khép kín với Slide 04 — mỗi câu hỏi nhận đúng một câu kết luận có số liệu định lượng. *(Cảnh báo pacing: kịch bản 145 từ / 35 s = **248,6 wpm** — hãy rút gọn còn ~85–95 từ, chỉ đọc đúng cụm chốt của 4 hàng, không lặp lại chi tiết phụ!)*
- **Đối chiếu 100% số liệu trên Slide 28:**
  - **RQ1:** MySQL chờ khóa dòng (`97%`), MongoDB thử lại do xung đột ghi (`40,4%`), TiDB tập trung tại Region Leader nóng (64 khách, một món).
  - **RQ2:** `27 slot` + lô mã 50 → số đơn gấp **`6,4–8,5 lần`** (tồn lớn, 64 khách, một món); trừ nguyên tử có điều kiện + `UNIQUE(request_id)` + tra cứu trước retry giữ đúng 3 luật.
  - **RQ3:** Với `27 slot`, `1 → 3 TiKV` tăng **`2,51–2,64 lần`** (gộp 2 bước `3,44–3,80×`); trên phép thử riêng tải ghi phân tán, `rf=1 → rf=3` giảm **`25–47%`** TPS (kèm Backup riêng).
  - **RQ4:** TiDB Online DDL **`0 s`** đóng băng, MongoDB chịu áp lực snapshot dài, MySQL đặt `lock_wait_timeout = 3` giảm đóng băng **`57 s → 2 s`**; chuyển đơn cũ dùng lô **`1.000 dòng`** giữ TPS cao nhất cả 3 hệ (sơ bộ Docker).

---

#### Slide 29 — Cảm ơn cô và các bạn! (`19:50–20:00`)
- **Mục tiêu:** Dừng gọn gàng, giữ màn hình ở Slide 29 (sẵn sàng nhảy thẳng sang Slide 30–35 bằng phím số + Enter trong PowerPoint khi các nhóm phản biện đặt câu hỏi!).

---

## PHẦN 3 — PHÂN TÍCH SẮC BÉN 6 SLIDE PHẢN BIỆN DỰ PHÒNG (SLIDE 30 → SLIDE 35)

> **Mẹo phòng bảo vệ:** Trong PowerPoint ở chế độ Slide Show, gõ số trang rồi bấm `Enter` (ví dụ `30` + `Enter`) sẽ nhảy thẳng tới đúng slide phản biện trong 1 giây! Dưới đây là phân tích lý thuyết, kiểm tra số liệu và **bẫy câu hỏi tiếp theo (Follow-up Trap)** cho từng slide.

### Slide 30 — Hỏi đáp 1/6 (Nhóm 11): Tồn kho không âm vẫn có thể bán vượt
- **Trả lời trực diện:** **CÓ bán vượt nghiêm trọng** (`6.629` sản phẩm trên MySQL, `6.586` trên TiDB với tồn đầu `1.000`, dù tồn cuối đều bằng `0`).
- **Cơ sở lý thuyết then chốt (đập tan thắc mắc *"TiDB và MongoDB đều dùng Snapshot sao kết quả trái ngược?"*):**
  - Cả hai đều đọc không khóa ở bước `SELECT` / `findOne` (Snapshot Read).
  - **Khác biệt nằm ở pha ghi:** **MongoDB WiredTiger** thực thi quy tắc *First-Updater-Wins* nghiêm ngặt so với thời điểm snapshot của giao dịch → thấy tài liệu đã đổi là hủy ngay bằng `WriteConflict (112)`, bắt ứng dụng đọc lại snapshot mới. Còn **TiDB Pessimistic** (cố tình mô phỏng ngữ nghĩa MySQL InnoDB) thực hiện *Current Read* trên lệnh `UPDATE` và **không kiểm tra phiên bản cũ lúc `SELECT`** → ghi đè giá trị hằng tính từ snapshot cũ → Lost Update!
- **Giải mã số liệu:** Tồn đầu `1.000`, `8 khách`, AWS: MySQL `0 / 7.629 / 6.629` (`1.437` đơn); TiDB `0 / 7.586 / 6.586` (`1.423` đơn); MongoDB giao dịch `0 / 1.000 / 0` (`179–189` đơn).
- **Bẫy câu hỏi tiếp theo (Follow-up Trap):** *"Nếu chuyển TiDB sang chế độ Lạc quan (`optimistic`) thì có hết Lost Update với `p0` không?"*
  - **Phản công sắc bén:** **Có**, TiDB Optimistic kiểm tra xung đột so với `start_ts` ở pha Prewrite nên cũng chặn được Lost Update như MongoDB — **nhưng** như Slide 19 đã đo, chế độ Lạc quan trên TiDB sụp đổ thảm hại dưới tải Flash-sale (`250 → 22 TPS`, chỉ chốt `63` đơn/60s!). Vì vậy giải pháp chuẩn mực nhất trên mọi hệ là **gộp kiểm tra + trừ vào 1 lệnh `UPDATE` nguyên tử có điều kiện (`p1`)**, không bao giờ dựa vào cơ chế ngầm của mức cô lập!

---

### Slide 31 — Hỏi đáp 2/6 (Nhóm 1): Chia slot — khuyến nghị cho pha còn hàng
- **Trả lời trực diện:** Khuyến nghị chia slot dựa trên **Pha 1 (pha còn hàng — tạo ra toàn bộ doanh thu)**; ở **Pha 3 (hậu hết hàng)** hành vi đảo ngược đúng như Nhóm 1 chỉ ra.
- **Cơ sở lý thuyết & Giải mã số liệu (`results/official/2.2-aws/*/correctness`, `8 khách`, tồn `1.000`, `N = 9`):**
  - **Cột trái (Pha còn hàng, 64 khách, tồn $10^9$, 27 slot + lô 50 vs `p1`):** MySQL **`6,4×`** (`2.741/426`), MongoDB **`5,9×`** (`3.955/673`), TiDB **`8,5×`** (`2.157/255`).
  - **Cột phải (Pha hết hàng, 60 s đo sau khi `1.000` hàng đã bán sạch ngay giây đầu warmup — lượt từ chối `out_of_stock` / 60 s, `p1 → 9 slot`):**
    - MySQL: `33.120 → 23.999` (slide làm tròn **`33.000 → 24.000`**), phát sinh **`11.554` client / `11.572` server ≈ `11.600` deadlock/phút**.
    - MongoDB: `27.493 → 18.996` (làm tròn **`27.500 → 19.000`**), **`0` deadlock** (chỉ chậm hơn do gửi 9 lần `updateOne` thay vì 1).
    - TiDB: `21.185 → 2.439` (làm tròn **`21.000 → 2.400`**), phát sinh **`6.732` deadlock/phút** (`6.156–7.211`)!
  - **Root Cause cực sâu của 11.600 deadlock MySQL & 6.732 deadlock TiDB:** Trong `take_stock()` (`src/flashsale/transactions/core.py`), mỗi worker chọn ngẫu nhiên điểm bắt đầu `first` rồi dò **vòng tròn `(first + step) % 9`**. Ở mức **`REPEATABLE READ`**, khi chạy `UPDATE stock_slot ... WHERE ... AND ss_quantity >= q` trên dòng có `ss_quantity = 0` (`0 rows affected`), **InnoDB và TiDB Pessimistic vẫn ĐẶT VÀ GIỮ khóa độc quyền `X` lên bản ghi đó cho đến khi `ROLLBACK`**! 8 luồng cùng giữ và xin khóa vòng tròn tạo **Circular Wait Deadlock**! Riêng TiDB phải chạy **phát hiện deadlock phân tán qua mạng** nên sập mạnh nhất (`21.000 → 2.400`, ~505 đơn cạn 5 lần retry deadlock).
- **Bẫy câu hỏi tiếp theo:** *"Sửa lỗi 11.600 deadlock và chậm pha hết hàng bằng cách nào?"*
  - **Phản công sắc bén (3 bản vá chuẩn sản xuất, ghi rõ là đề xuất chưa đo lại):**
    1. **Triệt tiêu 100% deadlock vòng tròn:** Chỉ chọn ngẫu nhiên slot đầu; nếu miss thì dò phần còn lại theo **thứ tự khóa tăng dần cố định `0, 1, ..., N-1`** (phá điều kiện Circular Wait của Coffman), HOẶC chuyển sang `READ COMMITTED` (InnoDB nhả khóa dòng không khớp `WHERE` ngay lập tức), HOẶC dùng `FOR UPDATE SKIP LOCKED` như Shopify.
    2. **Chặn sớm pha hết hàng (Fast-Fail):** Bật cờ `sold_out` ở tầng ứng dụng/cache chỉ sau khi xác minh nhất quán tổng tồn bằng `0` (tránh chặn nhầm khách mua 1 khi chỉ hết hàng giả với đơn mua 10!).

---

### Slide 32 — Hỏi đáp 3/6 (Nhóm 1): `9,9 lần` — hai thay đổi cùng lúc
- **Trả lời trực diện:** Thừa nhận thẳng thắn **chưa đo tách riêng** giữa (1) nhúng mảng `order_lines` vào `orders` và (2) bỏ giao dịch đa tài liệu; phần lớn mức tăng **`9,9×` TPS (`845 → 8.354`)** và **`15,2×` đơn (`16.446 → 250.616`)** nhiều khả năng đến từ **bỏ giao dịch đa tài liệu**.
- **Cơ sở lý thuyết & Giải mã số liệu:**
  - Nhúng `order_lines` vào `orders` là **điều kiện kiến trúc đi kèm bắt buộc** khi bỏ giao dịch đa tài liệu để không sinh `orphan_order_line` (giữ nguyên tử `orders` + `order_lines` trong 1 tài liệu BSON).
  - Bằng chứng mạnh nhất trên bảng: **`retry_pct` tụt từ `44,3%` (`123.315` lượt thử lại) xuống `0%` (`0,027%`)**, đồng thời **`abort_pct` tụt từ `26,0%` xuống `0,0%`**, kéo `p99` từ `341 ms` xuống `30 ms`.
  - **Đánh đổi không thể che giấu:** Mất nguyên tử giữa `updateOne(stock)` và `insertOne(orders)` → chết ứng dụng giữa 2 lệnh làm lệch sổ (`INVALID` ở Mục 2.3.3).
- **Bẫy câu hỏi tiếp theo:** *"Nếu muốn tách biến triệt để nhóm sẽ thiết kế thực nghiệm thế nào?"*
  - **Phản công sắc bén:** Chạy đúng 3 cấu hình so sánh (như tài liệu cải tiến đã đề xuất): **(1)** Tách collection + có giao dịch đa tài liệu; **(2)** Nhúng `order_lines` + **vẫn bọc giao dịch đa tài liệu**; **(3)** Nhúng + bỏ giao dịch đa tài liệu — so `(1) vs (2)` ra lợi ích thuần của nhúng, so `(2) vs (3)` ra chi phí thuần của giao dịch đa tài liệu!

---

### Slide 33 — Hỏi đáp 4/6 (Nhóm 19): Hàng kẹt trong slot và tồn kho nhỏ
- **Trả lời trực diện:** Thừa nhận thẳng **chưa đo lượng hàng kẹt thực tế** và **chưa chạy `N = 27` với tồn nhỏ** nên **không khẳng định** mức tăng `5,9–8,5×` giữ nguyên ở tồn nhỏ.
- **Cơ sở lý thuyết (Nguyên lý Dirichlet / Pigeonhole Principle & Điều kiện giữ hiệu năng):**
  - **Chứng minh cận trên $N \times (q - 1)$:** Để một đơn mua $q$ chiếc bị từ chối bởi thuật toán 1-slot, mọi slot $i \in \{1..N\}$ phải thỏa $s_i \le q - 1$ (vì $s_i$ nguyên). Do đó tổng tồn kho tối đa tại thời điểm từ chối là:
    $$\sum_{i=1}^N s_i \le N \times (q - 1)$$
    - Với $q = 10$: $N=3 \Rightarrow 3 \times 9 = \mathbf{27}$; $N=9 \Rightarrow 9 \times 9 = \mathbf{81}$; $N=27 \Rightarrow 27 \times 9 = \mathbf{243}$ chiếc.
    - Với $q = 1$ (nhiều Flash-sale thực tế giới hạn 1 chiếc/người!): $N \times (1 - 1) = \mathbf{0}$ → **hoàn toàn không xảy ra phân mảnh cục bộ!**
  - **Vì sao hàng không bị "kẹt chết vĩnh viễn"?** Các đơn nhỏ hơn ($q = 1, 2$) đến sau vẫn tiếp tục mua hết phần lẻ trong từng slot! Thực tế trên lượt tồn `1.000` ($N=9$, $q \sim U\{1..10\}$), `p2` vẫn chốt được **`180–193` đơn** (ngang thậm chí nhỉnh hơn `p1`: `176–187` đơn).
  - **Điều kiện giữ mức tăng `5,9–8,5×`:** Phụ thuộc tỉ số tồn kho/slot so với kích thước đơn ($S / N \gg q_{\max}$). Nếu $S = 10.000, q_{\max} = 2, N = 27 \Rightarrow 370$ chiếc/slot (đủ ~185–370 đơn/slot) → giữ gần trọn `5,9–8,5×` trong >95% đợt bán. Ngược lại nếu $S = 1.000, q_{\max} = 10$, nên chọn $N$ thích ứng nhỏ hơn ($N = 3..9$) thay vì $27$.
- **Giải mã con số mô phỏng (`12` và `40`) & duyệt cạn (`6.250`):**
  - **`12` sản phẩm (9 slot) và `40` sản phẩm (27 slot):** Kết quả mô phỏng tuần tự riêng (*chưa chạy trên DBMS*) cho trung vị tổng tồn còn lại tại thời điểm xuất hiện **lần từ chối oan đầu tiên** — thấp hơn rất nhiều so với cận trên cực đoan `81` và `243`.
  - *(Số liệu bổ sung đắt từ tài liệu `MRVs & Chiller` nếu hội đồng hỏi cách sửa: duyệt cạn toàn bộ $5^4 = 625$ phân bố 4 slot với $q \in [1..10]$ = `6.250` ca → `4.752` ca đủ tổng tồn, cách 1-slot chỉ phục vụ được `2.146` ca, còn phép gom nhiều slot kiểu MRVs cứu được toàn bộ `2.606` ca bị từ chối oan mà vẫn bảo toàn 3 luật — luôn nói rõ đây là kiểm chứng mô hình tuần tự, chưa chạy trên DBMS!)*

---

### Slide 34 — Hỏi đáp 5/6 (Nhóm 18): Khả năng mở rộng TiDB khi thêm TiKV
- **Trả lời trực diện:** Không phải TiDB mở rộng kém — TiDB mở rộng rất tốt (`2,51–2,64×` trên 3 máy), **với điều kiện tiên quyết là thiết kế dữ liệu để phân tán khóa ghi ra nhiều Region Leader**.
- **Cơ sở lý thuyết:** Áp dụng trực tiếp **Định luật Amdahl** trên kiến trúc Multi-Raft: 1 khóa nóng = 1 Region = 1 Leader = 1 TiKV. Không một hệ phân tán ACID nào có thể phá giới hạn tuần tự trên 1 khóa đơn bằng cách mua thêm phần cứng.
- **Giải mã số liệu (trùng khớp tuyệt đối Slide 21):**
  - Giữ 1 dòng tồn (`1 → 3 TiKV`): **`1,22–1,29×`** (`616 → 751 TPS` lần 1), CPU lệch **`66% / 123% / 63%`** (trần `200%`).
  - Giữ 27 slot (`1 → 3 TiKV`): **`2,51–2,64×`** (`845 → 2.121 TPS` lần 1), CPU cân bằng sát trần **`138% / 199% / 190%`** (136 Region rải `46/45/45`).
  - Vừa chia slot vừa thêm máy: **`3,44–3,80×`** (`616 → 2.121` lần 1; `631 → 2.397` lần 2).
- **Bẫy câu hỏi tiếp theo:** *"Trên 3 TiKV đó các bạn mới đo ở `rf=1`. Nếu bật `rf=3` thực tế thì mở rộng ngang còn lợi không?"*
  - **Phản công sắc bén:** Ở Slide 23 đã đo thẳng: bật `rf=3` trên cụm 3 TiKV (2 vCPU/nút) làm giảm `25–47%` TPS ở tải ghi phân tán (ví dụ `27 slot` từ `1.915 → 1.272–1.403 TPS`), nhưng vẫn cao hơn hẳn mốc 1 TiKV `1 dòng` (`616 TPS`) và mốc `3 TiKV 1 dòng` (`751 TPS`). Muốn tiếp tục mở rộng ngang ở `rf=3`, phải **nâng số TiKV lên >3 nút (ví dụ 6–9 TiKV)** hoặc nâng vCPU/TiKV vì ở 3 TiKV với `rf=3`, cả 3 nút đang chạm trần CPU `197–200%` do mỗi lệnh ghi phải nhân bản lên toàn bộ 3/3 nút!

---

### Slide 35 — Hỏi đáp 6/6 (Nhóm 18): Ngưỡng điều tiết trên MySQL
- **Trả lời trực diện:** Đúng một phần — **ngưỡng `500 ms` quá thấp so với `p99` tự nhiên của MySQL (`1.736 ms`)** khiến AIMD tự bóp nghẽn, chứ thuật toán không vô tác dụng trên mọi hệ (trên MongoDB giảm `p99` `315 → 96 ms` ở 3.100 req/s và `327 → 67 ms` ở 3.700 req/s).
- **Cơ sở lý thuyết:** Mọi bộ điều khiển phản hồi (*Closed-loop Feedback Controller* như AIMD) đều mất ổn định hoặc rơi vào trạng thái đói tài nguyên (*starvation*) nếu điểm đặt (*setpoint* = `500 ms`) nằm **dưới độ trễ phục vụ tự nhiên ở trạng thái không tắc nghẽn** (*uncongested baseline latency* = `555–1.736 ms`). Kết hợp hệ số giảm mạnh (`L/2`) và hồi phục chậm (`+1/s`) gây dao động sụp sâu giới hạn đồng thời.
- **Giải mã số liệu (`mysql-p3sens`, 256 khách, 2.200 req/s, trung vị 3 lượt):**
  - `Không áp dụng`: **`2.041 TPS`**, `p99 = 1.736 ms`, từ chối `5,7%`.
  - `500 ms`: **`1.071 TPS`** (`−47,5% ≈ −48%`), `p99 = 5.172 ms`, từ chối **`50,5%`** (lặp lại lần 2 cho `1.070 TPS / 5.005 ms / 50,5%` — chứng minh không phải lỗi ngẫu nhiên!).
  - `1.000 ms`: **`1.908 TPS`** (`−6,5%`), `p99 = 2.128 ms`, từ chối `12,8%`.
  - `2.000 ms`: **`2.034 TPS`**, `p99 = 1.634 ms`, từ chối `5,9%` (phục hồi ngang chia slot vì AIMD hầu như không cắt nữa).
- **Bẫy câu hỏi tiếp theo:** *"Nếu nới lên 2.000 ms mà chỉ ngang không điều tiết thì tại sao vẫn cần điều tiết trong hệ thống thật?"*
  - **Phản công sắc bén:** Trong thí nghiệm này tải tối đa mới đặt ở `120%` (`2.200 req/s`), chưa tạo cơn bão quá tải `300%–500%` làm cạn connection pool hoặc tràn RAM. Trong thực tế Flash-sale, điều tiết không nhằm tăng TPS vượt trần phần cứng, mà nhằm **bảo vệ hệ thống khỏi sập dây chuyền (cascading failure) bằng cách từ chối nhanh (fast load shedding) ở tầng biên** (như Nginx/Lua của Shopify), dùng **ngưỡng thích ứng theo độ trễ tối thiểu nền** (như TCP Vegas / CoDel) thay vì một hằng số `500 ms` cứng.

---

## PHẦN 4 — MA TRẬN ĐÁNH ĐỔI TỔNG HỢP, RANH GIỚI KHOA HỌC & CHIẾN THUẬT BẢO VỆ

### 4.1. Tám đánh đổi cốt lõi cần thuộc lòng (Trade-off Cheat Sheet)

| # | Giải pháp / Quyết định kiến trúc | Lợi ích thực đo | Cái giá phải trả (Đánh đổi) | Điều kiện áp dụng chuẩn |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Trừ nguyên tử (`p1`) thay vì đọc–ghi đè (`p0`)** | Triệt tiêu 100% Lost Update (`6.629` vượt tồn → `0`) | Chặn khóa nối tiếp trên 1 dòng nóng (MySQL chờ khóa `97%`) | **Bắt buộc tối thiểu** ở mọi hệ thống có tồn kho |
| **2** | **Chia slot tồn kho (`p2`, $N=27$)** | Tăng `5,9–8,5×` TPS & `6,4–8,5×` đơn ở pha còn hàng (`100% VALID`) | Phân mảnh cục bộ gần cạn ($N(q-1)$); chậm + deadlock vòng tròn khi đã hết sạch hàng; đọc tổng tốn `SUM` | Pha còn hàng ($S/N \gg q_{\max}$); cần gom slot cuối đợt + chặn sớm khi hết hàng |
| **3** | **Cấp mã đơn theo lô (`batch = 50`)** | Gỡ nút thắt thứ cấp `d_next_o_id`, tăng thêm `1,2–2,5×` khi đã chia slot | Mã đơn có **khoảng trống** khi hủy/crash và hơi lệch thứ tự thời gian giữa các worker | Nghiệp vụ chỉ cần mã **duy nhất**, không cần liên tiếp |
| **4** | **Điều tiết AIMD theo `p99`** | Giảm `p99` MongoDB `3,3–4,9×` (`327 → 67 ms`) ở 256 khách | Nhạy cảm cực mạnh với ngưỡng: đặt dưới `p99` tự nhiên làm MySQL mất `48%` TPS & từ chối `50,5%` | Phải hiệu chỉnh ngưỡng theo đường nền từng DBMS (hoặc dùng CoDel/Vegas ở tầng biên) |
| **5** | **MySQL Stored Procedure (`1 CALL`)** | Tăng thật `+69%` cả TPS lẫn đơn đặt (`11.214 → 18.962`) | Logic nghiệp vụ dính chặt vào DB, khó test/CI-CD/scale tầng app | Khi không thể đổi lược đồ/chia slot nhưng cần ép giảm *lock hold time* |
| **6** | **MongoDB nhúng + bỏ giao dịch đa tài liệu** | Tăng `9,9×` TPS (`8.354`), `15,2×` đơn (`250.616`), `p99 = 30 ms` | **Mất nguyên tử giữa `stock` và `orders`**: app chết giữa 2 lệnh làm lệch sổ (`INVALID`) | Chỉ dùng khi chấp nhận nhất quán cuối cùng + có Outbox/Saga/đối soát bù |
| **7** | **TiDB `rf = 3` (Multi-Raft Quorum 2/3)** | Chịu hỏng 1 nút TiKV không mất dữ liệu đã commit, tự bầu Leader | Giảm **`25–47%`** TPS ghi phân tán (trên 2 vCPU/TiKV); **không chống được lỗi logic/xóa nhầm** | Bắt buộc ở production, nhưng **luôn phải đi kèm Backup / PITR riêng** |
| **8** | **Online Migration: Batch `1.000` (nghỉ `20 ms`) vs Eager / Lazy** | Giữ TPS cao nhất ở `q ≥ 25%` (`−0,6%` đến `−16,3%`), cắt `25,5×` gai `p99` so với Eager | Hoàn tất chậm hơn Eager (`71–127 s`); kém hơn Lazy về `p99` nền trên MongoDB/TiDB ở `q` rất thấp | Mặc định cho bảng lớn đang có tải; dùng Lazy chỉ khi `q` rất nhỏ hoặc sửa nhân kiểu BullFrog |

---

### 4.2. Ranh giới cứng của bằng chứng (Nguyên tắc "KHÔNG NÓI QUÁ PHẠM VI ĐÃ ĐO")

Ghi nhớ 3 vòng tròn đồng tâm sau để không bao giờ bị hội đồng bắt bẻ là *"kết luận đi xa hơn thực nghiệm"*:

1. **Vòng 1 — Đã thực nghiệm chính thức trên AWS đa VM (`839 lượt`, 24 vCPU / 60 GiB, 3 GiB cache, 3.000 IOPS):**
   - Mục 2.2 (chẩn đoán nghẽn Hot SKU), Mục 2.3 (Lost Update `p0` & tiêm lỗi `SIGKILL` trên TiDB AWS), Mục 2.4 (chia slot, lô 50 mã, AIMD vòng mở trên MySQL/MongoDB, cơ chế đặc thù 3 hệ), Mục 2.5 (TiDB 1 vs 3 TiKV qua 2 lần dựng cụm, đơn 1–4 kho, `rf=3` vs `rf=1` đảo thứ tự ABA).
2. **Vòng 2 — Đã thực nghiệm nhưng gắn nhãn SƠ BỘ (1 VM Docker `8 vCPU / 16 GiB`):**
   - Toàn bộ Mục 2.6 & Phụ lục D (**159 lượt `VALID`** về Online DDL & Eager/Batch/Lazy).
   - Tiêm lỗi `SIGKILL` trên MySQL (`1.500` req) và MongoDB (`600` req) ở Bảng 2.3.2.
3. **Vòng 3 — Cơ sở lý thuyết, Mô phỏng độc lập & Đề xuất cải tiến CHƯA CHẠY TRÊN DBMS:**
   - Mô phỏng lần từ chối oan đầu tiên (`12` sản phẩm ở 9 slot, `40` ở 27 slot — Slide 33).
   - Kiểm chứng duyệt cạn tuần tự `6.250` trạng thái 4 slot & thuật toán gom nhiều slot theo **MRVs (2023)**, tối ưu thứ tự thao tác/gom cặp khóa nóng theo **Chiller (2018/2020)**.
   - Cơ chế chặn sớm pha hết hàng (`sold_out` flag), dò slot tăng dần phá deadlock, `SKIP LOCKED` kiểu Shopify, và kịch bản **failover sập nút DBMS / chia cắt mạng**.

---

### 4.3. Năm câu khẩu quyết phản xạ nhanh trong phòng bảo vệ

1. **Khi bị hỏi về con số "lạ" giữa 2 bảng:** *"Thưa cô/các bạn, hai bảng đang đo hai đại lượng/phiên đo khác nhau — ví dụ `44,3%` là tỷ lệ phải thử lại (`retry_pct`) còn `26,0%` là tỷ lệ hủy cuối cùng sau 5 lần thử (`abort_pct`); cả hai đều truy xuất trực tiếp từ `result.json` với `0/285` sai lệch."*
2. **Khi bị hỏi *"Tại sao chia 24 vCPU mà TiKV chỉ có 6 vCPU, thế có bất công cho TiDB không?"*:** *"Đây chính là 'thuế kiến trúc' của NewSQL khi cố định tổng ngân sách phần cứng 24 vCPU: TiDB Server phải đủ 16 vCPU để tầng SQL không nghẽn như Pilot 4 vCPU đã gặp. Vì vậy nhóm không xếp hạng ai nhanh tuyệt đối mà tập trung vào cơ chế nghẽn và hệ số cải thiện nội bộ của từng hệ."*
3. **Khi bị hỏi *"Đĩa 3.000 IOPS có bóp hiệu năng DBMS không?"*:** *"Ở Hot SKU 64 khách, MySQL sập xuống `426 TPS` trong khi chính ổ đĩa `3.000 IOPS` đó đạt tới `2.741 TPS` khi chia 27 slot — chứng minh điểm nghẽn Hot SKU là khóa dòng (`97%`), không phải đĩa. Còn ở TiDB `rf=3`, đĩa EBS chỉ bận `39–48%` trong khi CPU TiKV chạm `197–200%`."*
4. **Khi bị hỏi điểm yếu chưa làm được (failover DB, tồn nhỏ 27 slot, tải vòng mở TiDB, tách biến MongoDB nhúng):** **Không bao giờ biện hộ vòng vo** — xác nhận thẳng là giới hạn đã công bố ở Mục 2.7.3 & Slide 26, giải thích cơ chế lý thuyết dự đoán điều gì sẽ xảy ra, và nêu rõ kịch bản đo tách biến cụ thể sẽ làm nếu mở rộng (ví dụ 3 cấu hình MongoDB tách biến, hoặc phép gom nhiều slot MRVs có thứ tự khóa tăng dần).
5. **Khi thuyết trình bị quá giờ ở phút 16:00:** Nhìn mốc bảng mục 1.3 — nếu tới Slide 24 sau phút `16:00`, đọc gọn Slide 25 còn 30 giây, rút Slide 27 còn 15 giây (chỉ nêu tên 3 hãng + 1 cụm từ khóa mỗi hãng), và đọc thẳng 4 dòng chốt Slide 28 để **dứt điểm đúng trước 19:30**!
