# Kịch bản thuyết trình và bố cục 18 slide tối giản chữ

Tài liệu này đi kèm tệp trình chiếu [`Nhom16_ThuyetTrinh_FlashSale_v2.pptx`](Nhom16_ThuyetTrinh_FlashSale_v2.pptx) (18 slide, giữ đúng tông màu pastel của bản mẫu Canva, đã bỏ toàn bộ slide chèn video demo).

Nguyên tắc trình bày của bộ slide mới:
- Trên mặt slide chỉ đặt icon, sơ đồ, biểu đồ và số liệu mũi nhọn.
- Không đưa ký hiệu nội bộ của báo cáo (như mã mục, mã biến thể, mã luật hay số phút) lên slide để người nghe theo dõi tự nhiên ngay từ lần nhìn đầu tiên.
- Toàn bộ phần giải thích cơ chế sâu nằm ở mục **Lời nói** (và đã gắn sẵn trong Speaker Notes của tệp `.pptx`).

## 1. Cấu trúc 18 slide

| Chặng | Slide | Hình ảnh và trực quan trên slide | Trọng tâm khi nói |
| :--- | :--- | :--- | :--- |
| Mở đầu & bài toán | 1–4 | Icon lịch `SALE 11.11`, sơ đồ phễu `Nhiều người mua → 1 dòng tồn kho`, cặp biểu tượng `Shopify + MySQL`, `Shopee + TiDB`, `Alibaba + Tair/Redis` | Dẫn nhập từ 0h00 ngày 11-11, 3 rủi ro đồng thời và cách các sàn TMĐT lớn xử lý |
| Ba DBMS & cách đo | 5–8 | Icon 3 DBMS, 3 dấu tích xanh `✓` cho 3 luật đúng, dấu hỏi `?` đối chiếu `TPC-C chuẩn (✗)` và `Tùy biến (✓)`, 4 thẻ thông số AWS | Lý do chọn 3 kiến trúc, lý do tùy biến TPC-C, bài học đo thử và tự sửa lỗi đo |
| Chẩn đoán nghẽn | 9 | Biểu đồ cột TPS `Đều → Một món` + 3 thẻ số lớn (`97%`, `75.207`, `−72% đơn`) | Điểm nóng nền trên 10 bộ đếm mã đơn, cơ chế backoff ghìm độ trễ và bẫy TPS ảo |
| Chứng minh tính đúng | 10–11 | 3 thẻ KPI (`7,6×`, `100% đúng`, `0/21`), bảng đọc–ghi đè, luồng 4 bước tắt ứng dụng, sơ đồ rủi ro MongoDB nhúng | Vì sao tồn không âm vẫn bán vượt `7,6×`, TiDB bi quan vs MongoDB giao dịch, đối chứng âm sinh `51` đơn trùng |
| Giảm nghẽn & đánh đổi | 12–13 | Biểu đồ `1 dòng → 27 slot`, thẻ `5,9–8,5×`, bảng tách riêng cấp mã theo lô `50`, 3 thẻ ngưỡng điều tiết, lưới 2×2 cơ chế riêng | Dịch chuyển nút cổ chai, độ nhạy ngưỡng điều tiết, tối ưu thật (`Stored Procedure`) vs TPS ảo (`NOWAIT`) |
| Mở rộng ngang TiDB | 14–15 | Biểu đồ `1 TiKV` vs `3 TiKV` (2 lần dựng cụm), 3 thẻ hệ số, biểu đồ đo đảo thứ tự `3 bản → 1 bản → 3 bản`, thẻ `200% CPU` vs `48% Đĩa` | Hiệu ứng kết hợp `3,44–3,80×`, khóa `AUTO_RANDOM`, chi phí CPU Raft `25–47%` và trung thực rút kết luận ở 1 dòng nóng |
| Đổi lược đồ (phần phụ) | 16 | 1 slide gọn: thẻ `57 s → 2 s`, thẻ `TiDB 0 s`, bảng chuyển gần 3 triệu dòng, quy trình 4 bước và hộp demo nhẹ trên MySQL | Bẫy khóa metadata trên MySQL vs TiDB, chuyển từng lô `1.000`, kèm demo nhẹ nếu dư thời gian |
| Khuyến nghị & kết thúc | 17–18 | Bảng khuyến nghị ngắn + 4 biểu tượng giới hạn + 3 kết luận chính | Chốt ma trận quyết định, thừa nhận thẳng 4 giới hạn và mở hỏi đáp |

## 2. Hướng dẫn từng slide: Tách riêng "Trên slide" và "Lời nói"

### Slide 1: Trang bìa
- **Trên slide:** Tiêu đề đề tài, giấy note xanh *"Bán nhanh hơn, vẫn đúng từng đơn."*, 3 icon MySQL / MongoDB / TiDB và thông tin Nhóm 16.
- **Lời nói:** Kính chào cô và các bạn. Nhóm 16 trình bày đề tài *Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB*. Bài trình bày tập trung vào cơ chế gây nghẽn, bằng chứng kiểm chứng tính đúng đắn và các giải pháp tối ưu trên ba hệ quản trị cơ sở dữ liệu.

### Slide 2: Nội dung trình bày
- **Trên slide:** Thẻ tối bên trái (`Mạch trình bày Nhóm 16`) và 6 dòng mục lục ngắn kèm nhãn chủ đề bên phải.
- **Lời nói:** Nhóm đi nhanh qua bối cảnh bài toán và thiết lập đo để dành phần lớn thời lượng cho việc phân tích cơ chế thực nghiệm, chứng minh giải pháp và khuyến nghị triển khai.

### Slide 3: Bài toán 11.11 và cách các sàn TMĐT xử lý
- **Trên slide:**
  - Hàng trên: Icon lịch `SALE 11.11` + sơ đồ phễu `Nhiều người mua → 1 dòng tồn kho stock(w, i) → Đơn hàng ACID` + 3 thẻ rủi ro (`Nghẽn ghi`, `Bán vượt kho`, `Trùng đơn`).
  - Hàng dưới: 3 thẻ gắn cặp biểu tượng `Shopify + MySQL`, `Shopee + TiDB`, `Alibaba + Tair/Redis` kèm 2 dòng từ khóa ngắn.
- **Lời nói:** Đúng 0 giờ ngày sale 11-11, hàng nghìn người mua cùng bấm đặt một mặt hàng giới hạn, dồn toàn bộ giao dịch ghi vào đúng một dòng tồn kho. Ba rủi ro xảy ra đồng thời là nghẽn ghi, bán vượt tồn kho và trùng đơn khi mạng đứt. Trong thực tế, các nền tảng lớn chọn ba hướng xử lý khác nhau: Shopify bỏ Redis quay về MySQL ACID bằng cách tách tồn kho thành pool tối đa 1.000 dòng kèm `SKIP LOCKED`; Shopee chạy hơn 20 cụm TiDB cho tải lớn và đổi lược đồ nhưng vẫn phải chỉnh lại mô hình dữ liệu khi chuyển từ MySQL; còn Alibaba Cloud đẩy trừ kho lên RAM với Tair nhưng phải giải bài toán đối soát giữa hàng đợi và CSDL đơn hàng. Đề tài này cô lập đúng tầng giao dịch CSDL bền vững để đo và lý giải các cơ chế đó.

### Slide 4: Bốn câu hỏi nhóm đặt ra
- **Trên slide:** Thanh mục tiêu và lưới 2×2 gắn 4 icon (ổ khóa, khiên, tia sét, chip CPU) với 4 câu hỏi ngắn.
- **Lời nói:** Toàn bộ thực nghiệm trả lời 4 câu hỏi: nghẽn do đâu, làm sao không bán vượt và không trùng đơn khi ứng dụng sập, tối ưu nào hiệu quả cùng biên đánh đổi, và mở rộng TiDB kèm đổi lược đồ dưới tải ra sao.

### Slide 5: Ba DBMS lựa chọn và lý do đối chiếu
- **Trên slide:** 3 thẻ dọc gắn icon lớn của MySQL 8.4.8, MongoDB 8.0.20 và TiDB v8.5.7, mỗi thẻ 4 dòng ngắn gọn và 1 thanh chốt về xung đột ghi–ghi.
- **Lời nói:** Nhóm chọn 3 đại diện cho 3 trường phái kiến trúc: MySQL 8.4 làm hệ đối chứng RDBMS đơn nút quen thuộc; MongoDB 8.0 đại diện NoSQL cho phép so trực tiếp bản dùng giao dịch đa tài liệu và bản nhúng bỏ giao dịch đa tài liệu; TiDB 8.5 đại diện NewSQL phân tán tương thích SQL có Multi-Raft và Online DDL. Cả ba đều dùng MVCC để đọc không chặn ghi, nhưng Flash-sale là xung đột ghi với ghi nên ba hệ tách thành hai triết lý đối lập: xếp hàng chờ khóa hoặc hủy rồi thử lại.

### Slide 6: Thế nào là đúng và các cách trừ tồn kho
- **Trên slide:**
  - Trái: 3 thẻ xanh gắn dấu tích `✓` (`Không âm kho`, `Khớp sổ sách`, `Không trùng đơn`) và thanh kiểm chéo 2 lớp.
  - Phải: 5 cách trừ tồn kho bằng tiếng Việt dễ hiểu (`Đọc rồi ghi đè`, `Trừ có điều kiện`, `Chia slot + cấp mã theo lô`, `Chia slot + điều tiết tải`, `MongoDB giao dịch vs nhúng`).
- **Lời nói:** Mọi con số tốc độ chỉ được công nhận khi vượt qua đủ 3 luật kiểm tra độc lập bằng cả script kiểm định lẫn truy vấn trực tiếp trên DB: không âm kho, tổng kho giảm khớp đúng tổng hàng cộng từ chi tiết đơn hàng, và không trùng đơn theo mã yêu cầu duy nhất. Sai một luật là loại ngay.

### Slide 7: Sao phải tùy biến TPC-C và thiết lập AWS công bằng
- **Trên slide:** Icon dấu hỏi `?` lớn (*"Sao dùng TPC-C tùy biến?"*) kèm sơ đồ đối chiếu `TPC-C chuẩn (✗)` `→` `Flash-sale tùy biến (✓)` ở trên; 4 thẻ thông số AWS ở dưới (`24 vCPU / 60 GiB`, `3 GiB Cache`, `3.000 IOPS`, `Lặp 3 lần`).
- **Lời nói:** Nhóm kế thừa lược đồ 9 bảng TPC-C để giữ độ phức tạp nghiệp vụ, nhưng tùy biến 5 điểm vì TPC-C chuẩn chọn mặt hàng quá loãng trên 100.000 món và tự bù tồn `+91` nên không tạo được điểm nóng hay hết hàng thực. Trên AWS, 3 hệ chia chung ngân sách `24 vCPU / 60 GiB` (máy tạo tải tách riêng `16 vCPU`), đồng bộ `3 GiB` cache (rút từ đo thử: nâng MySQL từ `128 MiB` lên `3 GiB` tăng `60%` TPS), cố định ổ đĩa `3.000 IOPS` dưới ngưỡng duy trì `3.600 IOPS` của nút TiKV để tránh tụt tín chỉ burst, và cùng ép ghi nhật ký xuống đĩa trước khi báo thành công. Nhóm cũng tự phát hiện và sửa trần file mở trên MongoDB ở 256 client cùng phép đo kiểm soát đảo thứ tự `20 → 24 → 20 vCPU` trên MySQL.

### Slide 8: Quy mô bằng chứng thực nghiệm
- **Trên slide:** Nền tối xanh đậm với 4 thẻ số lớn (`839` lượt đo AWS, `285 / 285` số liệu kiểm chéo 0 sai lệch, `6 / 6` kịch bản giả lập lỗi có đối chứng âm, `159 / 159` lượt đổi lược đồ sơ bộ Docker).
- **Lời nói:** Toàn bộ kết quả sau đây đều truy xuất trực tiếp về 839 lượt đo chính thức trên AWS và 159 lượt sơ bộ đổi lược đồ, đã kiểm chéo tự động 285 ô số liệu không có sai lệch.

### Slide 9: Nghẽn khi nhiều người cùng mua một món
- **Trên slide:** Biểu đồ cột TPS (`Đều → Một món`) bên trái và 3 thẻ icon số lớn bên phải (`97% chờ khóa`, `75.207 lỗi/ph`, `−72% đơn đặt!`).
- **Lời nói:** Ba cơ chế lý giải biểu đồ này:
  1. Từ tải đều đến `θ = 0,7` tốc độ gần như đi ngang vì ở một kho, mọi đơn hàng đều tranh 10 bộ đếm mã đơn trên bảng quận, tạo nền chờ khóa sẵn `73%` trên MySQL và che khuất tranh chấp nhẹ trên kho. Sang chế độ "một món", một dòng tồn kho tuần tự hóa hệ thống làm tốc độ sụt `2,8–3,7×` (MySQL chờ khóa `97%`, `0%` hủy; TiDB đi ngang `~255 TPS` và đẩy độ trễ đuôi lên `2,27 s`).
  2. Trên MongoDB giao dịch, WiredTiger phát sinh `75.207` lỗi xung đột ghi mỗi phút (`40,4%` thử lại). Năm bậc chờ lũy thừa (`10+20+40+80+160 = 310 ms`) cộng thời gian chạy ghìm độ trễ đuôi quanh `338–354 ms`.
  3. Bẫy "TPS ảo" ở `256 client`: tốc độ tổng MongoDB tăng từ `673` lên `1.153`, nhưng số đơn đặt hàng thành công thực chất giảm từ `16.385` xuống `15.096` vì `72%` yêu cầu đặt hàng thất bại, còn giao dịch thanh toán không đụng món nóng chạy bù kéo tốc độ tổng lên.

### Slide 10: Không bán vượt: vì sao đọc rồi ghi đè bị sai
- **Trên slide:** 3 thẻ số lớn (`7,6× tồn kho!`, `100% đúng ✓`, `0 / 21 sai ✓`), bảng 3 dòng đối chứng đọc–ghi đè và thanh chốt phía dưới.
- **Lời nói:** Hai điểm quan trọng khi thử mẫu đọc rồi ghi đè không khóa:
  1. Ở lượt tồn `1.000` sản phẩm, MySQL và TiDB đều kết thúc với tồn kho bằng `0` (tức luật không âm kho vẫn đạt) vì ứng dụng có dòng kiểm tra còn hàng trước khi ghi đè. Nhưng 8 client cùng đọc `500` rồi lần lượt ghi đè `495` làm tổng hàng bán cộng từ sổ chi tiết đơn lên tới `7.629` và `7.586` (bán vượt `7,6×`). Do đó kiểm tồn kho không âm là chưa đủ, bắt buộc phải đối soát tổng bán trực tiếp từ bảng chi tiết đơn hàng.
  2. Dù TiDB và MongoDB đều đọc theo ảnh chụp snapshot, TiDB chế độ bi quan giữ đúng ngữ nghĩa MySQL (cho lệnh cập nhật đọc hiện tại mà không so xung đột với ảnh chụp cũ nên vẫn ghi đè mất dữ liệu), còn WiredTiger của MongoDB hủy ngay giao dịch đến sau bằng lỗi xung đột ghi. Cách làm chuẩn trên mọi hệ là gộp kiểm tra và trừ kho vào một lệnh trừ có điều kiện.

### Slide 11: Tắt ứng dụng đột ngột vẫn không trùng đơn
- **Trên slide:** Luồng 4 bước phía trên, bảng giết tiến trình thật trên TiDB AWS bên trái và sơ đồ 4 bước rủi ro của MongoDB nhúng bên phải.
- **Lời nói:** Cửa sổ "CSDL đã ghi xong nhưng ứng dụng chưa kịp nhận phản hồi" ngoài thực tế chỉ kéo dài vài mili-giây, nên nhóm chèn độ trễ ngay sau khi giao dịch chốt xong (không đổi ngữ nghĩa giao dịch) để ép tắt ứng dụng bằng `SIGKILL` đánh trúng trực tiếp `76` và `95` lần trên TiDB 3 bản sao, thu được `0` đơn trùng. Ở phép đối chứng âm, chỉ cần tắt lớp kiểm tra mã yêu cầu duy nhất là lập tức xuất hiện `51` đơn trùng và `56` thanh toán trùng, khẳng định quy trình kiểm thử thực sự bắt được lỗi. Bên phải minh họa rủi ro của MongoDB nhúng (bỏ giao dịch đa tài liệu): nếu ứng dụng chết giữa bước trừ tồn kho và bước ghi đơn, khối hoàn kho không có cơ hội chạy nên kho bị mất hàng vĩnh viễn.

### Slide 12: Giảm nghẽn bằng chia slot và cấp mã theo lô
- **Trên slide:** Biểu đồ cột `1 dòng → 27 slot` bên trái; bên phải gồm thẻ số lớn `5,9–8,5×`, bảng tách riêng lợi ích cấp mã theo lô `50` và thẻ lưu ý xử lý pha gần hết hàng.
- **Lời nói:** Tách dòng tồn kho nóng thành `27 slot` độc lập kèm cấp mã đơn theo lô `50` giúp số đơn đặt thành công tăng `6,4–8,5×` trên cả ba hệ mà vẫn nằm trọn trong giao dịch ACID (`100%` đúng cả 3 luật), hạ độ trễ MongoDB từ `338` xuống `114 ms` và tỉ lệ hủy từ `15,8%` xuống `0,2%`. Bảng tách biến chứng minh nguyên lý dịch chuyển nút cổ chai: khi còn `1 slot`, cấp mã theo lô không giúp MySQL và TiDB vì dòng tồn kho đang bóp nghẽn tuyệt đối; nhưng ngay khi chia `9 slot` giải tỏa tồn kho, bộ đếm mã đơn lập tức trở thành nút thắt kế tiếp và cấp mã theo lô tăng thêm từ `1,23` đến `2,50×` (mạnh nhất trên TiDB). Ở pha gần hết hàng, để tránh phân mảnh và deadlock khi dò vòng tròn, hệ thống sản xuất nên chọn số slot theo lượng tồn kho, dò slot dự phòng theo thứ tự tăng dần hoặc dùng `SKIP LOCKED` kiểu Shopify kèm cờ báo hết hàng ở biên.

### Slide 13: Khi nào tối ưu lại phản tác dụng?
- **Trên slide:** Bên trái là 3 thẻ về độ nhạy ngưỡng điều tiết tải; bên phải là lưới 2×2 cơ chế riêng của từng hệ (`Stored Proc +69%`, `NOWAIT −10%`, `MongoDB nhúng 9,9×`, `TiDB lạc quan −91%`).
- **Lời nói:** Thí nghiệm thay đổi ngưỡng điều tiết chứng minh cú sụt `22–48%` trên MySQL không phải lỗi thuật toán, mà do ngưỡng cứng `500 ms` thấp hơn độ trễ đuôi tự nhiên `555 ms` của chính MySQL khiến bộ điều tiết liên tục bóp số luồng đồng thời xuống `1–2`. Khi nới ngưỡng lên `1.000–2.000 ms`, tốc độ khôi phục ngang chia slot; còn trên MongoDB vốn có độ trễ nền thấp hơn `500 ms` thì điều tiết hạ độ trễ xuống `67 ms`. Bên phải tách rõ tối ưu thật (`Stored Procedure` trên MySQL tăng thực `69%` cả đơn đặt nhờ rút ngắn thời gian giữ khóa) khỏi bẫy TPS ảo (`NOWAIT` tăng `72%` tốc độ tổng nhưng giảm `10%` đơn đặt do `65%` bị hủy ngay), làm rõ `9,9×` của MongoDB nhúng đến chủ yếu từ bỏ giao dịch đa tài liệu (đánh đổi lệch kho khi sập), còn TiDB lạc quan sụp `−91%` dưới tranh chấp cao (chỉ chốt `63` đơn mỗi phút).

### Slide 14: TiDB: chia slot trước, thêm máy sau
- **Trên slide:** Biểu đồ `1 TiKV` vs `3 TiKV` lặp qua 2 lần dựng cụm bên trái; 3 thẻ hệ số (`1,22–1,29×`, `1,37–1,44×`, `3,44–3,80×`) và thanh `AUTO_RANDOM 2,20× → 2,82×` bên phải.
- **Lời nói:** Lặp kiểm chứng qua hai lần dựng cụm độc lập với phân bố vùng dữ liệu kiểm soát chặt, kết quả khẳng định mở rộng ngang không tự phá điểm nóng đơn khóa. Thêm từ `1` lên `3` nút TiKV mà giữ `1` dòng tồn kho chỉ tăng `1,22–1,29×` vì mọi ghi vẫn kẹt vào một nút chính (CPU lệch `66/123/63%`, không nút nào chạm trần). Chỉ chia `27 slot` trên `1 TiKV` cũng chỉ tăng `1,37–1,44×` vì nút duy nhất chạm trần `200% CPU`. Chỉ khi kết hợp cả hai và rải đều `46/45/45` vùng dữ liệu sang 3 máy, hệ số mở rộng riêng của việc thêm máy nhảy lên `2,51–2,64×` và mức tăng tổng đạt `3,44–3,80×`. Tương tự, đổi khóa chính bảng đơn hàng sang `AUTO_RANDOM` xóa điểm nóng chèn cuối bảng, nâng hệ số mở rộng từ `2,20×` lên `2,82×`.

### Slide 15: Chi phí sao chép 3 bản trên TiDB
- **Trên slide:** Biểu đồ đo đảo thứ tự `3 bản → 1 bản → 3 bản` bên trái; 3 thẻ icon bên phải (`−25% → −47%`, `200% CPU vs 48% Đĩa`, `Đơn nhiều kho 1.455–1.746`).
- **Lời nói:** Để tránh lẫn chi phí sao chép với trôi hiệu năng cụm, nhóm đo đảo thứ tự `3 bản → 1 bản → 3 bản` trong cùng một phiên. Cả `8/8` phép so sánh trên tải ghi lan rộng xác nhận sao chép 3 bản làm giảm `25–47%` tốc độ. Số liệu giám sát chỉ rõ nguyên nhân: thời gian chốt Raft tăng `39–61%` và CPU cả 3 nút TiKV (`2 vCPU/nút`) chạm trần `197–200%`, trong khi ổ đĩa chỉ dùng `39–48%`. Riêng cấu hình 1 dòng nóng đảo chiều do cụm tự dời vị trí vùng nóng khi đổi số bản sao, nên nhóm trung thực rút con số `−33%` trước đó. Với đơn nhiều kho (`1–4` kho), chưa thấy chi phí vượt nhiễu vì đơn 1 kho vốn đã ghi 5 bảng (đã qua giao dịch hai pha) trong cùng một vùng mạng độ trễ `0,15 ms`.

### Slide 16: Đổi lược đồ khi đang bán hàng
- **Trên slide:** 1 slide gọn gồm 2 thẻ thêm cột (`57 s → 2 s ✓`, `TiDB 0 s ✓`), bảng 3 dòng chuyển gần 3 triệu dòng đơn cũ, quy trình 4 bước và hộp demo nhẹ trên MySQL.
- **Lời nói:** Ở phần mở rộng, nhóm khảo sát việc thêm 2 cột chiết khấu lên bảng chi tiết đơn hàng gần 3 triệu dòng ngay lúc đang bán (số đo sơ bộ trên Docker, `159/159` lượt đúng). Phát hiện đáng chú ý là bẫy khóa metadata trên MySQL: chỉ một giao dịch đọc mở `60 s` đủ làm lệnh thêm cột tức thì treo cả bảng `57 s`; đặt giới hạn chờ khóa `3 s` kèm thử lại hạ đóng băng xuống còn `2 s`, trong khi TiDB giữ `0 s` đóng băng. Khi chuyển 3 triệu dòng cũ, chạy từng lô `1.000` dòng nghỉ `20 ms` giữ tốc độ cao nhất cả ba hệ, tránh cú sụt `53%` của làm một mạch và tránh làm chậm lệnh đọc `35–51×` như chuyển khi đọc ở tầng ứng dụng. *(Nếu còn dư khoảng 30 giây, mở nhanh MySQL Workbench minh họa bẫy khóa metadata và mở khóa sau 3 giây.)*

### Slide 17: Khuyến nghị triển khai và giới hạn
- **Trên slide:** Bảng 5 tình huống triển khai kèm đánh đổi bên trái và 4 thẻ icon giới hạn bên phải.
- **Lời nói:** Bảng bên trái tóm tắt khuyến nghị cho từng tình huống gắn với đúng phần đánh đổi kỹ thuật. Nhóm đồng thời nêu thẳng 4 giới hạn để không ngoại suy quá dữ liệu đã đo: chưa thử sập máy chủ CSDL (failover), phần đổi lược đồ mới đo sơ bộ trên Docker, chưa mô hình hóa giữ hàng theo thời hạn cùng lớp đệm Redis, và thứ hạng tuyệt đối phụ thuộc cách chia ngân sách `24 vCPU`.

### Slide 18: Ba kết luận chính và Hỏi đáp
- **Trên slide:** Tiêu đề cảm ơn, giấy note `Hỏi & đáp · Nhóm 16` và 3 dòng kết luận ngắn gọn.
- **Lời nói:** Nhóm chốt lại ba điểm chính: tối ưu điểm nóng dữ liệu trước khi nâng phần cứng, đánh giá bằng số đơn thành công kèm đối soát sổ đơn và đối chứng âm thay vì nhìn tốc độ tổng, và luôn định lượng rõ biên đánh đổi của từng kỹ thuật. Cảm ơn cô và các bạn đã lắng nghe, nhóm sẵn sàng trả lời câu hỏi phản biện.

## 3. Hướng dẫn demo nhẹ cho Slide 16 (tùy chọn)

Chỉ bật sẵn MySQL 8.4 (`docker compose -f docker/compose.mysql.yml up -d`), mở sẵn 4 kết nối độc lập từ màn hình Home của MySQL Workbench (`127.0.0.1:13306`, `read time out = 300s`, font `16 pt`) và tạo sẵn dữ liệu mẫu `demo_ose` (xem [`docs/demo.md`](demo.md)):

1. Kết nối 1: `USE demo_ose; BEGIN; SELECT * FROM order_line LIMIT 1;` (không commit).
2. Kết nối 2: `USE demo_ose; ALTER TABLE order_line ADD COLUMN ol_discount BIGINT NULL, ADD COLUMN ol_mig_state VARCHAR(16) NOT NULL DEFAULT 'UNMIGRATED', ALGORITHM=INSTANT;` -> thấy lệnh bị treo.
3. Kết nối 3: `USE demo_ose; SELECT * FROM order_line WHERE ol_o_id = 1001;` -> khách mua hàng bị treo theo.
4. Kết nối 4: truy vấn `performance_schema.metadata_locks` hiện 3 dòng `SHARED_READ GRANTED`, `EXCLUSIVE PENDING`, `SHARED_READ PENDING`.
5. Hủy Kết nối 2 (Kết nối 3 trả kết quả ngay), rồi chạy lại với `SET SESSION lock_wait_timeout = 3;` -> báo `Error 1205` sau đúng 3 giây và trả luồng.
6. Dọn dẹp sau buổi bảo vệ: `DROP DATABASE IF EXISTS demo_ose;` và `docker compose -f docker/compose.mysql.yml stop`.
