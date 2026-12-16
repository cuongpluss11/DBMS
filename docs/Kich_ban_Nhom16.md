# Flash-sale trên MySQL, MongoDB và TiDB · Kịch bản thuyết trình (Chuyên sâu DBMS · tối đa 20 phút)

**23 slide chính · Mục tiêu ~18,5–19 phút (tối đa 20 phút) · 1 người trình bày · 6 slide phản biện ngoài giờ trình bày**

Bắt đầu mỗi slide bằng câu in đậm ở mục **Câu dẫn đề xuất**, sau đó nói tiếp các đoạn bên dưới theo giọng trao đổi kỹ thuật tự nhiên, dứt khoát. Chữ nghiêng là gợi ý thao tác khi trình bày. Tên mục báo cáo dùng để tra cứu khi tập.

## Mốc tập nói

| Thời điểm | Vừa hoàn thành | Chuyển sang |
| --- | --- | --- |
| 01:45 | Bốn câu hỏi nghiên cứu | So sánh kiến trúc 3 DBMS |
| 05:05 | Ba luật tồn kho | Chẩn đoán nghẽn Hot SKU |
| 08:05 | Tiêm lỗi ứng dụng và Idempotency | Phần 2.4: Chia slot, lô mã, AIMD, cơ chế riêng |
| 12:00 | Cơ chế đặc thù của các DBMS | Phần 2.5: TiDB (TiKV, 2PC liên phân vùng, 1–3 bản sao) |
| 15:10 | Đánh đổi 1–3 bản sao trên TiDB | Đổi lược đồ trực tuyến |
| 17:40 | Đóng góp và liên hệ thực tiễn | Tổng hợp bốn câu hỏi |
| 18:25 | Tổng hợp bốn câu hỏi | Cảm ơn (còn ~1,5 phút đệm trước mốc 20:00) |
| 18:35 | Kết thúc trình bày | Giữ màn hình ở slide 23, mời hỏi đáp |

Nếu đến Slide 20 (Khuyến nghị và giới hạn) sau phút 17:00, hãy rút gọn ví dụ thực tế ở Slide 21 và đọc nhanh câu chốt từng hàng ở Slide 22 để chắc chắn kết thúc trước mốc 20:00.

## Lời thoại chính

### Slide 1. Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB

**00:00–00:15 (15 giây)** · Trang bìa

*Chào cô và các bạn, đọc rõ tên đề tài và ba họ kiến trúc DBMS.*

#### Câu dẫn đề xuất

**Kính thưa cô và các bạn, bài toán khó nhất của Flash-sale là chốt đơn thật nhanh nhưng tuyệt đối không sai tồn kho.**

Em đại diện nhóm 16 trình bày đề tài tối ưu giao dịch Flash-sale trên ba kiến trúc: MySQL (RDBMS), MongoDB (NoSQL) và TiDB (NewSQL).

### Slide 2. Nội dung trình bày

**00:15–00:30 (15 giây)** · Mục lục

*Lướt nhanh năm mục đã đánh số, không đọc từng chữ.*

#### Câu dẫn đề xuất

**Bài trình bày đi theo mạch từ bài toán thực tế đến cơ chế nội tại của từng DBMS.**

Từ thiết kế đo công bằng, nhóm chẩn đoán nghẽn, kiểm chứng tính đúng đắn ACID, các giải pháp giảm nghẽn, kiến trúc phân tán TiDB, đổi lược đồ trực tuyến rồi chốt khuyến nghị.

### Slide 3. Bài toán Flash-sale lúc 0 giờ ngày 11/11

**00:30–01:15 (45 giây)** · Mở đầu

*Chỉ hình 11/11, đi lần lượt qua ba nhóm vấn đề rồi dừng ở thanh đáy giới thiệu ba hệ.*

#### Câu dẫn đề xuất

**Hãy hình dung 0 giờ ngày 11/11: hàng nghìn người cùng bấm mua một mặt hàng giới hạn.**

Xung đột ghi cực đoan này tạo ra ba bài toán rất thật về DBMS. Một là nghẽn cổ chai: hàng trăm giao dịch tranh sửa cùng một dòng tồn kho làm TPS sập mạnh, độ trễ tăng vọt. Hai là bán vượt kho và trùng đơn: kho còn 10 nhưng chốt 12, hoặc ứng dụng dừng đúng lúc DB vừa commit khiến khách bấm lại thành hai đơn trùng. Ba là vận hành: thêm server có tự nhanh hơn không, bật bản sao chịu lỗi tốn bao nhiêu tốc độ, và thêm cột cho bảng gần ba triệu dòng sao cho không treo web? Nhóm đặt MySQL, MongoDB và TiDB lên cùng bàn cân tài nguyên để kiểm chứng.

### Slide 4. Mục tiêu và câu hỏi nghiên cứu

**01:15–01:45 (30 giây)** · Phần 2, mục tiêu nghiên cứu

*Chỉ lần lượt bốn khung câu hỏi theo đúng thứ tự sẽ tổng kết ở Slide 22.*

#### Câu dẫn đề xuất

**Ba bài toán đó dẫn tới bốn câu hỏi gắn trực tiếp với các cơ chế cốt lõi của DBMS.**

Một, vì sao chậm khi cùng mua một món? Hai, làm sao phá nghẽn để chốt thêm đơn mà vẫn trừ đúng kho, không trùng đơn? Ba, trên TiDB, thêm máy TiKV, giao dịch liên phân vùng và thêm bản sao chịu lỗi tác động ra sao đến tốc độ ghi? Bốn, đổi lược đồ khi đang bán hàng thế nào để ít chặn nhất?

### Slide 5. So sánh kiến trúc MySQL, MongoDB và TiDB

**01:45–02:35 (50 giây)** · Mục 1.5

*Chỉ vào hàng Đồng thời và hàng cuối Nguy cơ gây nghẽn, đi từ trái sang phải.*

#### Câu dẫn đề xuất

**Cả ba hệ đều dùng MVCC để đọc không chặn ghi, nhưng Flash-sale là xung đột ghi với ghi nên cơ chế bên trong phản ứng hoàn toàn khác nhau.**

MySQL 8.4 dùng InnoDB dạng B+Tree đơn nút: khi tranh sửa một dòng, khóa hai pha 2PL cấp dòng buộc giao dịch đến sau xếp hàng chờ. MongoDB 8.0 dùng WiredTiger lưu tài liệu BSON: thay vì xếp hàng dài, nó phát hiện xung đột ghi ở cấp tài liệu bằng `WriteConflict`, hủy giao dịch đến sau bắt thử lại. TiDB 8.5 tách tầng SQL khỏi tầng lưu trữ TiKV, dùng PD cấp dấu thời gian toàn cục TSO, Multi-Raft quản lý từng Region và giao dịch phân tán Percolator 2PC — nên hiệu năng phụ thuộc tải ghi có rải đều nhiều Region hay dồn một điểm nóng.

### Slide 6. Thiết kế tải giao dịch tùy biến từ TPC-C

**02:35–03:20 (45 giây)** · Mục 2.1.1

*Đi theo sơ đồ luồng ở trên, sau đó chỉ vào hai dòng nút thắt trong bảng dưới.*

#### Câu dẫn đề xuất

**Để so sánh công bằng ba kiến trúc, nhóm xây dựng bộ sinh tải chung kế thừa chín bảng của chuẩn TPC-C.**

Tải gồm 50% đặt đơn từ một đến năm món và 50% thanh toán; nhóm tắt tự bù hàng để đo được lúc kho cạn. Độ tập trung quét từ mua đều, mua lệch Zipf, đến tất cả cùng mua một món.

Bảng dưới chỉ hai nút thắt ghi tự nhiên: cột `stock.s_quantity` khi nhiều đơn tranh mua cùng một món, và bộ đếm mã đơn `district.d_next_o_id` khi mọi đơn cùng khu vực phải xin số thứ tự từ chung một dòng.

### Slide 7. Hạ tầng thực nghiệm và quy trình đo

**03:20–04:15 (55 giây)** · Mục 2.1.3 và 2.1.4

*Chỉ máy tạo tải bên trái, ngân sách 24 vCPU / 3 GiB đệm ở giữa và nhấn mạnh phần ghi bền ở dưới.*

#### Câu dẫn đề xuất

**Để không hệ nào có lợi thế ảo, cả ba được khóa chặt cùng ngân sách tài nguyên và cùng độ bền dữ liệu.**

Trên AWS, máy tạo tải 16 vCPU chạy tách riêng. Mỗi hệ có 24 vCPU, 60 GiB RAM và tổng 3 GiB bộ đệm — gồm 3 GiB InnoDB buffer pool, 3 GiB WiredTiger cache, hoặc 3 TiKV mỗi nút 1 GiB (kèm TiDB Server 16 vCPU để tầng SQL không nghẽn).

Quan trọng nhất, cả ba đều ép ghi bền xuống đĩa trước khi báo commit: MySQL đồng bộ redo log và binlog; MongoDB bật `majority` và `journal`; TiKV đồng bộ nhật ký Raft. Mỗi lượt khôi phục sạch dữ liệu, làm nóng 30 giây, đo 60 giây, lặp ba lần lấy trung vị TPS và đếm riêng số đơn thành công.

### Slide 8. Ba luật tồn kho kiểm định tính đúng đắn

**04:15–05:05 (50 giây)** · Mục 2.1.2 và 2.7.3

*Đếm lần lượt ba luật trong bảng, sau đó chỉ cụm 839 lượt ở góc trái.*

#### Câu dẫn đề xuất

**Với cơ sở dữ liệu giao dịch, nhanh mà sai sổ là vô nghĩa — mọi lượt đo đều phải vượt qua ba luật tồn kho tự động.**

Luật một là tồn kho không âm trên từng dòng hoặc từng slot, nhưng riêng luật này chưa đủ. Luật hai là khớp sổ: tổng bán trên chi tiết đơn phải bằng đúng lượng kho giảm — đây là luật bắt sống mất cập nhật. Luật ba là không trùng đơn hay trùng thanh toán khi gửi lại cùng `request_id`.

Nhóm tách tồn đầu $10^9$ để đo thuần tốc độ và tồn 1.000 để quan sát lúc kho cạn. Trong 839 lượt AWS, 825 lượt đạt tuyệt đối; cả 14 lượt sai đều là mẫu đọc rồi ghi đè cố tình tái hiện lỗi.

### Slide 9. Chẩn đoán nghẽn khi cùng mua một mặt hàng

**05:05–06:10 (65 giây)** · Mục 2.2

*Chỉ biểu đồ trái, đi qua ba cơ chế ở bảng dưới rồi chốt vào ô −7,9% bên phải.*

#### Câu dẫn đề xuất

**Trở lại câu hỏi một: khi 64 khách cùng mua một món, hệ thống nghẽn do cơ chế nội bộ nào?**

Biểu đồ trái cho thấy TPS cả ba hệ tụt chỉ còn 27 đến 36% so với mua đều, nhưng bản chất ở bảng dưới hoàn toàn khác nhau. MySQL giữ tỷ lệ hủy 0% nhưng xếp hàng im lặng: khóa dòng 2PL khiến 97% thời gian khách là chờ khóa. MongoDB rơi vào bão `WriteConflict` với 75.207 lỗi mỗi lượt, 40,4% phải thử lại; cộng backoff lũy thừa kéo p99 quanh 340 mili giây. TiDB dùng khóa bi quan nên 0% hủy; tải ghi dồn vào một Region Leader nóng (nhóm ghi chú thời gian chờ riêng tại từng Region chưa đo trực tiếp).

Bảng phải lộ ra bẫy TPS ảo: trên MongoDB từ 64 lên 256 khách, TPS tăng 71,3% nhưng đơn mua thật giảm 7,9%, vì Payment không tranh kho chen vào kéo tổng TPS lên.

### Slide 10. Đọc rồi ghi đè và nguy cơ mất cập nhật

**06:10–07:15 (65 giây)** · Mục 2.3.1

*Chỉ sơ đồ ví dụ 5 chiếc ở trên, nhấn mạnh điểm khóa dòng lúc UPDATE không cứu được việc thiếu khóa độc quyền lúc đọc, rồi đối chiếu bảng 1.000 sản phẩm.*

#### Câu dẫn đề xuất

**Vì sao tồn kho không âm là chưa đủ? Đây là lỗi mất cập nhật — Lost Update — xảy ra ngay cả khi câu lệnh `UPDATE` có xin khóa dòng.**

Hãy nhìn sơ đồ trên: kho còn 5 chiếc, hai khách cùng đặt 4. Trong mẫu đọc rồi ghi đè, bước `SELECT` đọc tồn kho ban đầu không đặt khóa độc quyền lên bản ghi (không có `FOR UPDATE`) mà chỉ đọc từ ảnh chụp MVCC cũ, nên cả hai giao dịch đều đọc thấy 5 và tự tính còn 1 ở ứng dụng. Đến lúc chạy `UPDATE SET s_quantity = 1`, mặc dù MySQL và TiDB vẫn xin khóa dòng trên bản ghi, khóa dòng đó chỉ xếp thứ tự cho hai lệnh ghi đè lần lượt ghi cùng con số 1 chứ không bảo vệ giá trị đã đọc trước đó. Kết quả sổ bán ghi 8 chiếc nhưng kho chỉ giảm 4.

Trên kho 1.000, cả ba hệ đều báo tồn cuối bằng 0, nhưng MySQL bán 7.629 và TiDB bán 7.586 sản phẩm — vượt hơn 6.500 sản phẩm! Riêng MongoDB dù cũng đọc snapshot nhưng WiredTiger kiểm tra xung đột phiên bản tài liệu lúc ghi, hủy giao dịch đến sau bắt đọc lại nên vẫn khớp đúng 1.000.

Cách sửa triệt để là đặt khóa độc quyền lúc đọc hoặc tốt hơn là gộp kiểm tra và trừ kho vào một lệnh `UPDATE` có điều kiện nguyên tử (`WHERE s_quantity >= qty`).

### Slide 11. Kiểm chứng tính đúng đắn khi ứng dụng gặp sự cố

**07:15–08:05 (50 giây)** · Mục 2.3.2

*Dừng một nhịp ở ô "Ứng dụng dừng", chỉ thanh Idempotency 3 lớp rồi chỉ hàng cuối của bảng TiDB.*

#### Câu dẫn đề xuất

**Dù trừ kho đã nguyên tử, hệ thống thực tế vẫn gặp bẫy "commit mơ hồ".**

Cơ sở dữ liệu vừa commit đơn xuống đĩa thì ứng dụng dừng trước khi kịp báo khách. Khách gửi lại yêu cầu kèm cùng `request_id`.

Để chống trùng tuyệt đối, nhóm dùng Idempotency ba lớp: gom trừ kho và ghi đơn trong một giao dịch nguyên tử, gắn ràng buộc `UNIQUE(request_id)` ở tầng DB làm chốt chặn vật lý cuối cùng, và tra cứu lại trước khi thử lại. Trên TiDB qua 76 và 95 lần cố ý dừng ứng dụng sau commit, không có đơn trùng nào; khi tắt bảo vệ, hệ thống ghi thừa ngay 51 đơn và 56 thanh toán.

### Slide 12. Kỹ thuật chia slot tồn kho

**08:05–08:55 (50 giây)** · Mục 2.4.1

*Giải thích sơ đồ 4 slot bên phải trước, sau đó chuyển sang biểu đồ cột bên trái.*

#### Câu dẫn đề xuất

**Bước sang nhóm giải pháp giảm nghẽn ở Mục 2.4 — mở đầu là kỹ thuật chia slot tồn kho.**

Như hình bên phải, thay vì dồn 100 chiếc vào một bản ghi khiến hàng trăm luồng tranh chung một khóa dòng, một tài liệu hay một khóa Region, ta phân mảnh tồn kho thành N dòng độc lập gọi là slot, ví dụ 4 slot mỗi slot 25 chiếc. Khách A trừ ở slot 1, khách B trừ ở slot 2 chạy song song không chặn khóa nhau, tổng kho vẫn giảm chính xác còn 98.

Biểu đồ trái ở 64 khách mua một món lúc còn nhiều hàng: đối chứng 1 slot không nhanh hơn vì vẫn một khóa; lên 27 slot kèm lô 50 mã giúp TPS tăng 5,9 đến 8,5 lần và số đơn thành công gấp 6,4 đến 8,5 lần trên cả ba hệ, 100% đạt ba luật.

### Slide 13. Cấp mã đơn theo lô

**08:55–09:45 (50 giây)** · Mục 2.4.2

*Chỉ sơ đồ 3 bước ở trên, đối chiếu cột 1 slot (MySQL/TiDB −7%) với hai cột 9 slot rồi chốt con số +150% trên TiDB.*

#### Câu dẫn đề xuất

**Giải pháp thứ hai là cấp mã đơn theo lô — minh họa rất rõ quy luật dịch chuyển nút cổ chai.**

Khi chia slot giải tỏa dòng tồn kho, bộ đếm mã đơn `district.d_next_o_id` lập tức lộ ra là điểm tranh khóa mới. Thay vì mọi đơn khóa dòng `district` để cộng 1, mỗi tiến trình xin trước lô 50 mã rồi tự cấp cục bộ, giảm 50 lần tranh khóa; đổi lại mã đơn có thể có khoảng trống khi giao dịch hủy nhưng không bao giờ trùng.

Bảng giữa chứng minh rõ: ở 1 slot, cấp lô chưa giúp MySQL và TiDB (−7%) vì vẫn kẹt dòng tồn kho. Nhưng khi đã chia 9 slot, cấp lô tăng TPS thêm 1,2 đến 2,5 lần trên cả ba hệ — mạnh nhất là TiDB mua lệch Zipf tăng 150%, từ 912 lên 2.276 TPS.

### Slide 14. Điều tiết giao dịch (AIMD)

**09:45–10:55 (70 giây)** · Mục 2.4.3

*Đi theo sơ đồ tải vòng mở và vòng phản hồi AIMD ở trên, đối chiếu hai cặp hàng MongoDB vs MySQL trong bảng chứng minh rồi giải thích nguyên nhân trái ngược.*

#### Câu dẫn đề xuất

**Giải pháp thứ ba là điều tiết thích ứng AIMD — để đo quá tải thật, nhóm dùng mô hình tải vòng mở Open-loop.**

Khác với vòng đóng nơi DB chậm thì khách tự gửi chậm theo, bộ sinh tải vòng mở bắn cố định 50 đến 120% công suất đỉnh vào hàng đợi 64 yêu cầu, đầy là từ chối ngay. Trước khi vào DB, AIMD khống chế số giao dịch đồng thời `L`: mỗi giây nếu `p99` vượt ngưỡng 500 mili giây hoặc hủy quá 10% thì cắt đôi `L`, ngược lại chỉ tăng chậm cộng 1.

Bảng chứng minh cho thấy hai hệ phản ứng trái ngược. Trên MongoDB (tải 100% và 120%), AIMD kìm số luồng vừa đủ để giảm bão `WriteConflict`, giữ trọn 3.700 TPS (0% từ chối) và cắt `p99` từ 327 xuống 67 mili giây.

Trái lại trên MySQL, ngưỡng 500 mili giây phản tác dụng nặng: ở tải 120% (2.200/s), TPS tụt 48% còn 1.071, từ chối 50,5% và `p99` vọt 5,17 giây. Lý do lộ ngay ở cột chia slot: `p99` tự nhiên của MySQL đã là 555 mili giây (100%) và 1.736 mili giây (120%), vượt sẵn ngưỡng 500 mili giây. AIMD vì thế cắt đôi `L` liên tục nhưng hồi rất chậm +1/giây, gây ứ hàng đợi ứng dụng. Nới ngưỡng lên 1.000–2.000 mili giây giúp MySQL phục hồi ngang chia slot (1.800 và 2.034 TPS).

### Slide 15. Cơ chế đặc thù của các DBMS

**10:55–12:00 (65 giây)** · Mục 2.4.4 và 2.3.3

*Đi qua ba cột MySQL, MongoDB, TiDB — đối chiếu TPS, số đơn New-Order và đánh đổi của từng cơ chế.*

#### Câu dẫn đề xuất

**Khép lại Mục 2.4, nhóm đo độc lập các cơ chế đặc thù từng động cơ lưu trữ ở 128 khách một món.**

Trên MySQL (mốc `legacy` 375 TPS): thủ tục lưu sẵn chạy trong một lệnh `CALL` bỏ vòng mạng khi giữ khóa dòng, tăng thật 69% cả TPS lẫn đơn đặt (18.962 đơn), đổi lại logic dính DB. Ngược lại, `NOWAIT` là bẫy TPS ảo: 65% New-Order hủy tức thì Error 3572 làm đơn giảm 10% (10.052), TPS tăng 72% chỉ nhờ Payment. Khóa theo `i_id` không đổi ở đơn một món, tác dụng là tránh deadlock cho đơn nhiều món.

Trên MongoDB: mô hình nhúng bỏ giao dịch đa tài liệu đạt 8.354 TPS (×9,9), đơn chốt ×15,2 và `p99` còn 30 mili giây nhờ tỷ lệ thử lại giảm 44,3% về 0%. Nhưng đánh đổi lớn: mất nguyên tử xuyên tài liệu, chết giữa trừ kho và ghi đơn lập tức làm lệch sổ.

Trên TiDB: khóa bi quan giữ 250 TPS (7.486 đơn, 0% hủy), còn lạc quan sụp xuống 22 TPS (chỉ 63 đơn) vì kiểm tra xung đột muộn ở pha Prewrite 2PC — kể cả tải nhẹ 32 khách vẫn thua hơn 5 lần (152 vs 798 TPS).

### Slide 16. Mở rộng TiKV và thiết kế lưu trữ trên TiDB

**12:00–13:00 (60 giây)** · Mục 2.5.1

*So hai cặp cột trái–phải trên biểu đồ; đối chiếu bảng phân tách 2 đòn bẩy và chứng cứ CPU từng TiKV bên phải.*

#### Câu dẫn đề xuất

**Sang Phần 2.5 về TiDB: mua thêm máy TiKV có tự động cứu được Flash-sale không?**

Ma trận 2×2 trên hai lần dựng cụm chứng minh thêm máy chỉ hiệu quả khi dữ liệu rải được tải ghi ra nhiều Region.

Ở bảng phải: giữ một dòng tồn kho rồi tăng 1 lên 3 TiKV chỉ nhích 1,22–1,29 lần — CPU ba nút lệch hẳn 66%, 123% và 63% (trần 200%), máy dư CPU nhưng kẹt khóa trên một Region Leader. Ngược lại, chỉ chia 27 slot trên 1 TiKV cũng chỉ tăng 1,37–1,44 lần vì 136 Region dồn một nút chạm trần 200%.

Khi kết hợp 27 slot rải đều 46/45/45 Region lên 3 TiKV, CPU cân bằng 138%, 199% và 190%, giúp thêm máy đạt 2,51–2,64 lần và gộp hai bước đạt 3,44–3,80 lần. Tương tự, đổi khóa `orders` sang `AUTO_RANDOM` xóa điểm nóng cuối bảng nâng mở rộng từ 2,20 lên 2,82 lần.

### Slide 17. Kiến trúc TiDB và giao dịch 2PC liên phân vùng

**13:00–14:05 (65 giây)** · Mục 1.3 và Mục 2.5.2

*Chỉ sơ đồ kiến trúc bên trái (Client → TiDB Server ↔ PD → 3 TiKV qua 2 pha Percolator 2PC), sau đó giải thích bảng đơn nhiều kho bên phải.*

#### Câu dẫn đề xuất

**Để hiểu rõ cách TiDB chạy giao dịch phân tán, nhóm minh họa kiến trúc TiDB và đo giao dịch 2PC liên phân vùng trên đơn nhiều kho.**

Sơ đồ trái: TiDB Server là tầng SQL điều phối 2PC; PD định tuyến Region và cấp dấu thời gian toàn cục TSO; dữ liệu chia thành các Region ~96 MiB trên ba TiKV chạy RocksDB và Multi-Raft. Khi giao dịch chạm nhiều Region, TiDB chạy Percolator 2PC: pha 1 Prewrite chọn một khóa Primary, ghi khóa tạm lên Primary và các Secondary Region; pha 2 Commit xin `commit_ts` từ PD, chốt Primary làm điểm nguyên tử rồi hoàn tất Secondary (kèm Async Commit và 1PC mặc định ở TiDB 8.5).

Bảng phải đo trên 3 TiKV (tải đều) cho đơn 1, 2 và 3–4 kho theo ba cách đặt Leader. Ở 1 kho, gom Leader (`group`, 2.022 TPS) cao hơn rõ cách tách (`spread`, 1.459), nhưng khoảng min–max chồng với PD tự quyết. Sang 2–4 kho, cả ba cách dao động 1.455–1.746 TPS trong nhiễu 3 lần lặp nên chưa tách được chi phí liên vùng — vì ngay cả đơn 1 kho của New-Order cũng ghi năm bảng, vốn đã chạm nhiều Region và đi qua 2PC.

### Slide 18. Đánh đổi 1–3 bản sao trên TiDB: hiệu năng và chịu lỗi

**14:05–15:10 (65 giây)** · Mục 2.5.3

*Chỉ bảng đảo thứ tự `rf=3 → rf=1 → rf=3` bên trái, nêu nghẽn CPU Raft, rồi dừng nhấn mạnh khung cảnh báo góc phải dưới.*

#### Câu dẫn đề xuất

**Khép lại phần TiDB: bật 3 bản sao chịu lỗi `rf=3` đánh đổi bao nhiêu tốc độ và bảo vệ được gì?**

Nhóm đo đảo thứ tự `rf=3 → rf=1 → rf=3` trên cùng cụm 3 TiKV (45 lượt hợp lệ) để loại nhiễu trôi hiệu năng. Cả 8/8 phép so sánh tải ghi phân tán đều cho thấy `rf=3` giảm 25–47% TPS (còn 1 dòng nóng đảo chiều nên chưa kết luận).

Góc trái dưới chứng minh nút thắt nằm ở CPU TiKV chứ không phải đĩa: đĩa EBS chỉ bận 39–48%, còn Multi-Raft ở `rf=3` nhân ba công việc ghi, đẩy `commit_log` tăng 39–61% (3,50 lên 4,87–5,62 ms) và CPU cả ba TiKV 2 vCPU chạm trần 197–200%.

Đánh đổi rất rõ: `rf=1` chỉ làm mốc đo không dự phòng; `rf=3` giảm 25–47% tốc độ để khi một bản sao hỏng, hai bản sao còn lại đủ đa số Raft 2/3 bầu Leader thay thế.

Đặc biệt lưu ý khung cảnh báo góc phải dưới: **chịu lỗi sao chép `rf=3` không phải sao lưu Backup**. `rf=3` chỉ thay thế khi một bản sao/nút gặp sự cố vật lý; nó **không khắc phục được dữ liệu sai** (lỗi logic hay xóa nhầm) vì dữ liệu sai lập tức đồng bộ sang cả ba bản sao — vẫn bắt buộc có sao lưu Backup / PITR riêng.

### Slide 19. Đổi lược đồ khi đang bán hàng

**15:10–16:15 (65 giây)** · Mục 2.6

*Chỉ biểu đồ so sánh ba hệ khi có đọc dài 60 giây, giải thích MDL / Online DDL / Snapshot Pinning, rồi lướt bảng ba chiến lược và quy trình ở đáy.*

#### Câu dẫn đề xuất

**Câu hỏi cuối: đang mở bán mà thêm cột giảm giá cho gần ba triệu dòng `order_line` trên ba hệ thì làm sao ít chặn nhất?**

Khi có giao dịch đọc mở 60 giây: MySQL dù dùng `INSTANT` vẫn cần khóa độc quyền `EXCLUSIVE MDL`, bị đọc 60 giây chặn làm đóng băng 57 giây — đặt `lock_wait_timeout` 3 giây rút còn 2 giây. TiDB dùng Online DDL đa phiên bản kiểu Google F1, chờ giao dịch cũ mà không chặn giao dịch mới nên 0 giây treo. MongoDB cũng 0 giây treo nhưng khi tạo chỉ mục gặp đọc dài 60 giây, WiredTiger phải ghim chuỗi phiên bản cũ trong cache 3 GiB làm TPS tụt rõ.

Sang cập nhật đơn cũ (sơ bộ Docker): chạy liên tục Eager làm MySQL giảm 53% TPS (đỉnh p99 22,2 giây), TiDB giảm 42%; Lazy biến đọc thành ghi làm chậm lần đọc đầu. Lô 1.000 dòng, nghỉ 20 mili giây giữ TPS cao nhất cả ba hệ, giảm 25,5 lần đỉnh p99 trên MySQL, chốt bằng đối soát.

### Slide 20. Khuyến nghị triển khai và giới hạn nghiên cứu

**16:15–16:55 (40 giây)** · Mục 2.5.2, 2.5.3 và 2.7.2 đến 2.7.3

*Chỉ dãy số [2, 1, 1] ở hàng giữa, dừng một nhịp ngắn rồi chốt hai giới hạn cuối.*

#### Câu dẫn đề xuất

**Hiệu quả chia slot gắn chặt với pha còn hàng — khi kho cạn dần cần chú ý hai mặt trái.**

Một là phân mảnh cục bộ: ba slot còn 2, 1 và 1, tổng còn 4 nhưng đơn mua 3 vẫn bị từ chối oan. Hai là khi hết sạch hàng, phải dò nhiều slot nên từ chối chậm hơn cách một dòng. Vì vậy cần đo tỉ lệ từ chối nhầm, gom slot khi gần cạn và chặn sớm khi hết hàng. Hai giới hạn nghiên cứu là đơn 1–4 kho chưa tách khỏi nhiễu và tiêm lỗi mới dừng ở chết ứng dụng.

### Slide 21. Đóng góp và liên hệ thực tiễn

**16:55–17:40 (45 giây)** · Mục 2.7.4 và Kết luận

*Nêu gọn đóng góp bên trên, sau đó đi qua ba ví dụ Shopify, Shopee và Alibaba Cloud.*

#### Câu dẫn đề xuất

**Các quy luật đo được khớp rõ với kiến trúc thực tế của những sàn thương mại điện tử lớn.**

Đề tài đóng góp bộ sinh tải công bằng cho ba hệ, chương trình đối soát ba luật tồn kho và kịch bản tiêm lỗi mất cập nhật cùng trùng đơn sau commit.

Đối chiếu thực tiễn: Shopify tách tồn kho nhiều dòng trên MySQL — cùng nguyên lý chia slot. Shopee mở rộng TiDB, khớp bài học phân tán khóa trước khi thêm TiKV. Còn Alibaba Cloud tách trừ kho Tair khỏi ghi đơn bất đồng bộ, phản ánh đúng đánh đổi bỏ đa giao dịch: rất nhanh nhưng bắt buộc có đối soát bù khi sự cố xảy ra.

### Slide 22. Tổng hợp kết quả theo câu hỏi nghiên cứu

**17:40–18:25 (45 giây)** · Mục 2.7.1

*Chỉ nhanh lần lượt bốn hàng, đọc câu chốt gọn và dứt khoát.*

#### Câu dẫn đề xuất

**Em xin chốt lại bốn câu hỏi nghiên cứu đầu bài.**

Một, nghẽn do tranh ghi một dòng nóng: MySQL chờ khóa 2PL, MongoDB bão `WriteConflict`, TiDB dồn một Region Leader nóng.

Hai, 27 slot kèm lô 50 mã tăng 6,4–8,5 lần đơn khi còn hàng; AIMD giảm mạnh p99 trên MongoDB nhưng nhạy ngưỡng trên MySQL; đúng kho nhờ trừ nguyên tử và `UNIQUE(request_id)`.

Ba, trên TiDB cần phân tán khóa trước khi thêm TiKV (27 slot tăng 2,51–2,64×, gộp hai bước 3,44–3,80×), đơn nhiều kho chưa tách khỏi nhiễu 2PC, và phải tính chi phí 25–47% của 3 bản sao kèm Backup riêng cho lỗi dữ liệu sai.

Bốn, đổi lược đồ khi bán: TiDB không treo, MongoDB chịu áp lực ghim snapshot, MySQL giới hạn chờ MDL (57 xuống 2 giây), rồi chuyển dữ liệu lô 1.000 dòng nghỉ 20 mili giây.

### Slide 23. Cảm ơn cô và các bạn!

**18:25–18:35 (10 giây)** · Kết luận

*Giữ màn hình ở trang cảm ơn, mỉm cười mời câu hỏi.*

#### Câu dẫn đề xuất

**Cảm ơn cô và các bạn đã lắng nghe phần trình bày của nhóm 16! Em xin mời cô và các bạn đặt câu hỏi ạ.**

## Phản biện ngoài giờ trình bày

Chọn đúng slide tương ứng với câu hỏi của giảng viên hoặc nhóm phản biện (6 slide: Hỏi đáp 1/6 đến 6/6).

### Slide 24. Tồn kho không âm vẫn có thể bán vượt

**NHÓM 11** · Mục 2.3.1 · Hỏi đáp 1/6

*Chỉ cột Tồn cuối (đều bằng 0) đối chiếu ngay với hai cột Đã bán và Vượt tồn.*

#### Câu dẫn đề xuất

**Có bán vượt: tồn kho không âm chưa đồng nghĩa với việc không bán vượt tồn.**

Trên bảng đối soát với tồn đầu 1.000 sản phẩm, cả ba hệ đều kết thúc ở tồn cuối bằng 0. Nhưng cộng từ sổ đơn đã chốt, MySQL đã bán 7.629 sản phẩm và TiDB bán 7.586 sản phẩm — vượt hơn 6.500 sản phẩm.

Hãy hình dung kho còn 10, khách A mua 3 và khách B mua 5 cùng đọc thấy 10 do bước đọc không đặt khóa độc quyền lên bản ghi: dù lúc `UPDATE` có khóa dòng, A ghi 7 rồi B ghi đè 5, sổ bán ghi 8 nhưng kho chỉ giảm 5 thay vì còn 2. TiDB và MongoDB cùng đọc snapshot nhưng khác nhau ở lúc ghi: MongoDB phát hiện xung đột ghi, hủy giao dịch đến sau để đọc lại, còn MySQL và TiDB bi quan vẫn cho ghi đè. Cách sửa triệt để là trừ kho bằng một lệnh UPDATE có điều kiện.

### Slide 25. Chia slot: khuyến nghị cho pha còn hàng

**NHÓM 1** · Mục 2.4.1 và 2.7.3 · Hỏi đáp 2/6

*Đối chiếu cột Còn hàng bên trái (tăng 5,9–8,5 lần) với cột Hết hàng bên phải (số lượt từ chối giảm trên cả ba hệ).*

#### Câu dẫn đề xuất

**Khuyến nghị chia slot dựa trên pha còn hàng, còn khi kho đã hết thì hành vi sẽ đảo ngược.**

Khi còn hàng (64 khách, một món nóng), chia 27 slot kèm cấp mã đơn theo lô tăng tốc 5,9 đến 8,5 lần so với trừ có điều kiện.

Ngược lại, trong lượt tồn nhỏ 1.000 với 9 slot, khi kho đã cạn thì chia slot xử lý từ chối chậm hơn trên cả ba hệ — ví dụ TiDB giảm từ 21.000 xuống 2.400 lượt từ chối mỗi phút — vì mỗi yêu cầu phải dò hết cả 9 slot. Riêng MySQL phát sinh thêm khoảng 11.600 deadlock mỗi phút vì ở mức REPEATABLE READ vẫn giữ khóa trên slot không đủ hàng. Vì vậy thực tế nên chia slot lúc còn hàng và chặn sớm khi hết hàng; cơ chế chặn sớm này nhóm chưa đo.

### Slide 26. 9,9 lần: hai thay đổi cùng lúc

**NHÓM 1** · Mục 2.4.4 và 2.3.3 · Hỏi đáp 3/6

*Chỉ thẳng vào hàng Tỷ lệ thử lại (44,3% tụt xuống 0%) để giải thích nguyên nhân chính.*

#### Câu dẫn đề xuất

**Mức tăng 9,9 lần trên MongoDB là kết quả của hai thay đổi cùng lúc: nhúng tài liệu và bỏ giao dịch nhiều tài liệu.**

Nhóm chưa đo tách riêng từng yếu tố, nhưng bảng số liệu cho thấy nhiều khả năng phần lớn mức tăng đến từ việc bỏ giao dịch nhiều tài liệu, vì tỷ lệ yêu cầu phải thử lại giảm hẳn từ 44,3% xuống 0%, kéo số đơn thành công trong 60 giây từ 16.446 lên 250.616 đơn.

Tuy nhiên đánh đổi rất rõ: khi bỏ giao dịch đa tài liệu, nếu ứng dụng chết giữa bước trừ kho và bước ghi đơn thì kho đã giảm mà không có đơn tương ứng, vi phạm luật khớp sổ.

### Slide 27. Hàng kẹt trong slot và tồn kho nhỏ

**NHÓM 19** · Mục 2.4.1 và 2.7.3 · Hỏi đáp 4/6

*Nhấn mạnh rõ phần chưa đo thực tế trên DBMS, chỉ ví dụ [2, 1, 1] trước rồi đọc bảng cận lý thuyết.*

#### Câu dẫn đề xuất

**Nhóm chưa đo lượng hàng kẹt thực tế và chưa chạy 27 slot với tồn kho nhỏ, nên không khẳng định mức tăng 5,9 đến 8,5 lần vẫn giữ nguyên.**

Các lượt tồn 1.000 với 9 slot đều đúng cả ba luật, nhưng sau khi hết hàng thì chậm hơn trừ có điều kiện. Về phân mảnh, ví dụ ba slot còn 2, 1 và 1: tổng còn 4 nhưng khách mua 3 vẫn bị từ chối oan.

Bảng trên là cận trên lý thuyết N × (q − 1): khách cần mua 10 chiếc chỉ bị từ chối khi mọi slot đều còn tối đa 9 chiếc, tức tối đa 81 chiếc với 9 slot và 243 chiếc với 27 slot. Mô phỏng riêng (chưa chạy trên DBMS) cho trung vị lần từ chối oan đầu tiên xuất hiện khi kho còn 12 sản phẩm ở 9 slot và 40 sản phẩm ở 27 slot. Lưu ý hàng không bị kẹt vĩnh viễn vì các đơn nhỏ hơn vẫn mua được bình thường.

### Slide 28. Khả năng mở rộng TiDB khi thêm TiKV

**NHÓM 18** · Mục 2.5.1 · Hỏi đáp 5/6

*Đi theo ba hàng bảng từ trên xuống, kết hợp nêu chỉ số CPU ba TiKV để chứng minh tải đã trải đều.*

#### Câu dẫn đề xuất

**Không hẳn là TiDB mở rộng kém — TiDB mở rộng được, với điều kiện thiết kế dữ liệu để trải đều tải ghi.**

Nếu giữ một dòng tồn kho, toàn bộ lệnh ghi đi qua một Region và một Leader duy nhất nên CPU ba nút TiKV lệch rõ (66%, 123%, 63%) và thêm từ một lên ba TiKV chỉ tăng 1,22 đến 1,29 lần (616 lên 751 TPS).

Khi chia thành 27 slot, tải ghi dàn đều giúp cả ba nút TiKV cùng hoạt động sát trần (138%, 199%, 190% trên trần 200%), lúc này thêm từ một lên ba TiKV tăng 2,51 đến 2,64 lần (845 lên 2.121 TPS). Còn mức 3,44 đến 3,80 lần là hiệu ứng gộp khi thay đổi cả thiết kế dữ liệu lẫn số máy.

### Slide 29. Ngưỡng điều tiết trên MySQL

**NHÓM 18** · Mục 2.4.3 · Hỏi đáp 6/6

*Chỉ thẳng vào hàng Không áp dụng (p99 = 1.736 ms) so với hàng ngưỡng 500 ms (TPS giảm 48%, từ chối 50,5%).*

#### Câu dẫn đề xuất

**Nhận định này đúng một phần: ngưỡng 500 mili giây không phù hợp với MySQL, chứ không hẳn thuật toán vô tác dụng trên mọi hệ.**

Ở mức tải đặt 2.200 yêu cầu mỗi giây, ngay khi chưa điều tiết thì độ trễ p99 tự nhiên của MySQL đã là 1.736 mili giây. Do đó ngưỡng 500 mili giây liên tục bị vượt; mỗi lần vượt bộ điều tiết lại cắt một nửa số giao dịch đồng thời nhưng chỉ hồi phục cộng 1 mỗi giây, khiến giới hạn rơi sâu, từ chối 50,5% yêu cầu và làm TPS giảm 48%.

Khi nới ngưỡng lên 1.000 đến 2.000 mili giây, TPS phục hồi về gần mức chia slot (2.034 so với 2.041) chủ yếu vì bộ điều tiết ít can thiệp. Trong khi đó trên MongoDB ở 3.100 yêu cầu mỗi giây, cùng thuật toán này giảm rõ p99 từ 315 xuống 96 mili giây.
