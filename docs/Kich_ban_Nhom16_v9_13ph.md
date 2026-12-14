# Flash-sale trên MySQL, MongoDB và TiDB · Kịch bản v9 (Chuyên sâu DBMS · tối đa 20 phút)

**21 slide chính · Mục tiêu ~18 phút (tối đa 20 phút, nhịp nói ~175 tiếng/phút) · 1 người trình bày · 6 slide phản biện ngoài giờ trình bày**

Bắt đầu mỗi slide bằng câu in đậm ở mục **Câu dẫn đề xuất**, sau đó nói tiếp các đoạn bên dưới theo giọng trao đổi kỹ thuật tự nhiên, dứt khoát. Chữ nghiêng là gợi ý thao tác khi trình bày. Tên mục báo cáo dùng để tra cứu khi tập.

## Mốc tập nói

| Thời điểm | Vừa hoàn thành | Chuyển sang |
| --- | --- | --- |
| 02:00 | Bốn câu hỏi nghiên cứu | So sánh kiến trúc 3 DBMS |
| 05:35 | Ba luật tồn kho | Chẩn đoán nghẽn Hot SKU |
| 08:45 | Tiêm lỗi ứng dụng và Idempotency | Chia slot, cấp mã lô và phép thử đặc thù |
| 12:15 | Phép thử đặc thù từng DBMS và điều tiết | Mở rộng TiKV và đánh đổi 1–3 bản sao |
| 14:35 | Đánh đổi 1–3 bản sao trên TiDB | Đổi lược đồ trực tuyến |
| 17:15 | Đóng góp và liên hệ thực tiễn | Tổng hợp bốn câu hỏi |
| 18:00 | Tổng hợp bốn câu hỏi | Cảm ơn (còn ~2 phút đệm trước mốc 20:00) |
| 18:10 | Kết thúc trình bày | Giữ màn hình ở slide 21, mời hỏi đáp |

Nếu đến Slide 18 sau phút 16:30, hãy rút gọn ví dụ thực tế ở Slide 19 và đọc nhanh câu chốt từng hàng ở Slide 20 để chắc chắn dừng trước mốc 20:00.

## Lời thoại chính

### Slide 1. Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB

**00:00–00:20 (20 giây)** · Trang bìa

*Chào cô và các bạn, đọc rõ tên đề tài và ba họ kiến trúc DBMS.*

#### Câu dẫn đề xuất

**Kính thưa cô và các bạn, bài toán khó nhất của Flash-sale là chốt đơn thật nhanh nhưng tuyệt đối không sai tồn kho.**

Em đại diện nhóm 16 trình bày đề tài tối ưu giao dịch Flash-sale trên ba kiến trúc: MySQL (RDBMS), MongoDB (NoSQL) và TiDB (NewSQL).

### Slide 2. Nội dung trình bày

**00:20–00:35 (15 giây)** · Mục lục

*Lướt nhanh năm mục đã đánh số, không đọc từng chữ.*

#### Câu dẫn đề xuất

**Bài trình bày đi theo mạch từ bài toán thực tế đến cơ chế nội tại của từng DBMS.**

Từ thiết kế đo công bằng, nhóm chẩn đoán nghẽn, kiểm chứng tính đúng đắn ACID, tối ưu giao dịch, mở rộng phân tán, đổi lược đồ trực tuyến rồi chốt khuyến nghị.

### Slide 3. Bài toán Flash-sale lúc 0 giờ ngày 11/11

**00:35–01:25 (50 giây)** · Mở đầu

*Chỉ hình 11/11, đi lần lượt qua ba nhóm vấn đề rồi dừng ở thanh đáy giới thiệu ba hệ.*

#### Câu dẫn đề xuất

**Hãy hình dung 0 giờ ngày 11/11: hàng nghìn người cùng bấm mua một mặt hàng giới hạn.**

Dưới góc nhìn DBMS, xung đột ghi cực đoan này tạo ra ba bài toán rất thật.

Một là nghẽn cổ chai: hàng trăm giao dịch tranh sửa một dòng tồn kho làm TPS sập mạnh và độ trễ vọt cao.

Hai là bán vượt kho và trùng đơn: kho còn 10 nhưng chốt 12, hoặc ứng dụng dừng đúng lúc DB vừa commit khiến khách bấm lại thành hai đơn trùng.

Ba là vận hành: thêm server có tự nhanh hơn không, bật bản sao chịu lỗi tốn bao nhiêu tốc độ, và thêm cột cho bảng gần ba triệu dòng sao cho không treo web?

Nhóm đặt MySQL, MongoDB và TiDB lên cùng bàn cân tài nguyên để kiểm chứng bằng thực nghiệm.

### Slide 4. Mục tiêu và câu hỏi nghiên cứu

**01:25–02:00 (35 giây)** · Phần 2, mục tiêu nghiên cứu

*Chỉ lần lượt bốn khung câu hỏi theo đúng thứ tự sẽ tổng kết ở Slide 20.*

#### Câu dẫn đề xuất

**Ba bài toán đó dẫn tới bốn câu hỏi gắn trực tiếp với các cơ chế cốt lõi của DBMS.**

Một, vì sao chậm khi cùng mua một món?

Hai, làm sao phá nghẽn để chốt thêm đơn mà vẫn trừ đúng kho, không trùng đơn?

Ba, trên TiDB, thêm máy TiKV và thêm bản sao chịu lỗi tác động thế nào đến tốc độ ghi?

Bốn, đổi các trường trong lược đồ khi đang bán hàng thế nào để ít chặn nhất?

### Slide 5. So sánh kiến trúc MySQL, MongoDB và TiDB

**02:00–02:55 (55 giây)** · Mục 1.5

*Chỉ vào hàng Đồng thời và hàng cuối Nguy cơ gây nghẽn, đi từ trái sang phải.*

#### Câu dẫn đề xuất

**Cả ba hệ đều dùng MVCC để đọc không chặn ghi, nhưng Flash-sale là xung đột ghi với ghi nên cơ chế bên trong phản ứng hoàn toàn khác nhau.**

MySQL 8.4 dùng InnoDB dạng B+Tree đơn nút: khi tranh sửa một dòng, khóa hai pha 2PL cấp dòng buộc giao dịch đến sau xếp hàng chờ.

MongoDB 8.0 dùng WiredTiger lưu tài liệu BSON: thay vì xếp hàng dài, nó phát hiện xung đột ghi ở cấp tài liệu bằng `WriteConflict`, hủy giao dịch đến sau bắt ứng dụng thử lại.

TiDB 8.5 tách tầng SQL khỏi tầng lưu trữ: TiDB Server xử lý truy vấn, PD điều phối và cấp dấu thời gian toàn cục TSO, còn các nút TiKV chia dữ liệu thành Region chạy Multi-Raft và giao dịch phân tán Percolator 2PC. Vì vậy hiệu năng TiDB phụ thuộc tải ghi có rải đều nhiều Region hay dồn vào một điểm nóng.

### Slide 6. Thiết kế tải giao dịch tùy biến từ TPC-C

**02:55–03:45 (50 giây)** · Mục 2.1.1

*Đi theo sơ đồ luồng ở trên, sau đó chỉ vào hai dòng nút thắt trong bảng dưới.*

#### Câu dẫn đề xuất

**Để so sánh công bằng ba kiến trúc, nhóm xây dựng bộ sinh tải chung kế thừa chín bảng của chuẩn TPC-C.**

Tải gồm 50% đặt đơn từ một đến năm món và 50% thanh toán; nhóm tắt tự bù hàng để đo được lúc kho cạn. Độ tập trung quét từ mua đều, mua lệch Zipf, đến cực đoan là tất cả mua một món.

Bảng dưới chỉ hai điểm nghẽn ghi tự nhiên của mô hình. Một là cột `stock.s_quantity` khi nhiều đơn cùng mua một món. Hai là bộ đếm mã đơn `district.d_next_o_id`: dù mua khác món, mọi đơn cùng khu vực vẫn tranh khóa chung một dòng để xin số đơn.

### Slide 7. Hạ tầng thực nghiệm và quy trình đo

**03:45–04:45 (60 giây)** · Mục 2.1.3 và 2.1.4

*Chỉ máy tạo tải bên trái, ngân sách 24 vCPU / 3 GiB đệm ở giữa và nhấn mạnh phần ghi bền ở dưới.*

#### Câu dẫn đề xuất

**Để không hệ nào có lợi thế ảo, cả ba được khóa chặt cùng ngân sách tài nguyên và cùng độ bền dữ liệu.**

Trên AWS, máy tạo tải 16 vCPU chạy riêng. Mỗi hệ có 24 vCPU, 60 GiB RAM và tổng 3 GiB bộ đệm — gồm 3 GiB buffer pool của InnoDB, 3 GiB cache WiredTiger, hoặc 3 nút TiKV mỗi nút 1 GiB (kèm TiDB Server 16 vCPU để tầng SQL không thành điểm nghẽn).

Quan trọng nhất, cả ba đều ép ghi bền xuống đĩa trước khi báo commit: MySQL đồng bộ redo log và binlog; MongoDB bật `majority` kèm `journal`; TiKV đồng bộ nhật ký Raft. Không hệ nào thắng ảo nhờ hoãn ghi đĩa.

Mỗi lượt đều khôi phục sạch dữ liệu, làm nóng 30 giây, đo 60 giây, lặp ba lần lấy trung vị TPS và đếm tách riêng số đơn thành công.

### Slide 8. Ba luật tồn kho kiểm định tính đúng đắn

**04:45–05:35 (50 giây)** · Mục 2.1.2 và 2.7.3

*Đếm lần lượt ba luật trong bảng, sau đó chỉ cụm 839 lượt ở góc trái.*

#### Câu dẫn đề xuất

**Với cơ sở dữ liệu giao dịch, nhanh mà sai sổ là vô nghĩa — nên mọi lượt đo phải vượt qua ba luật tồn kho tự động.**

Luật một là tồn kho không âm trên từng dòng hoặc từng slot, nhưng riêng luật này chưa đủ. Luật hai là khớp sổ: tổng bán trên chi tiết đơn phải bằng đúng tổng kho đã giảm — đây là luật bắt sống mất cập nhật. Luật ba là không trùng đơn hay trùng thanh toán khi gửi lại cùng `request_id`.

Nhóm dùng tồn đầu $10^9$ để đo thuần tốc độ và tồn 1.000 để quan sát lúc kho cạn. Trong 839 lượt AWS, 825 lượt đạt tuyệt đối; cả 14 lượt sai đều là mẫu đọc rồi ghi đè cố tình tái hiện lỗi.

### Slide 9. Chẩn đoán nghẽn khi cùng mua một mặt hàng

**05:35–06:50 (75 giây)** · Mục 2.2

*Chỉ biểu đồ trái, đi qua ba cơ chế ở bảng dưới rồi chốt vào ô −7,9% bên phải.*

#### Câu dẫn đề xuất

**Trở lại câu hỏi một: khi 64 khách cùng mua một món, hệ thống nghẽn do cơ chế nội bộ nào?**

Biểu đồ trái cho thấy TPS cả ba hệ tụt chỉ còn 27 đến 36% so với mua đều, nhưng bản chất ở bảng dưới hoàn toàn khác nhau.

MySQL giữ tỷ lệ hủy 0% nhưng rơi vào xếp hàng im lặng: khóa dòng 2PL khiến 97% thời gian khách là chờ khóa trên một bản ghi.

MongoDB rơi vào bão `WriteConflict` với 75.207 lỗi mỗi lượt, 40,4% phải thử lại; cộng với chờ lùi lũy thừa năm lần làm p99 bị ghìm quanh 340 mili giây.

TiDB dùng khóa bi quan nên không hủy; tải ghi dồn vào một Region Leader nóng — lưu ý thời gian chờ riêng tại từng Region là lý giải theo kiến trúc, nhóm chưa đo trực tiếp.

Bảng phải chỉ ra bẫy TPS ảo: trên MongoDB từ 64 lên 256 khách, TPS tăng 71,3% nhưng đơn mua thật giảm 7,9%, vì giao dịch thanh toán không tranh kho chen vào kéo tổng TPS lên. Do đó phải luôn đo tách số đơn đặt thành công.

### Slide 10. Đọc rồi ghi đè và nguy cơ mất cập nhật

**06:50–07:50 (60 giây)** · Mục 2.3.1

*Chỉ sơ đồ ví dụ 5 chiếc ở trên, đối chiếu cột Tồn cuối với cột Vượt tồn và giải thích khác biệt giữa TiDB và MongoDB.*

#### Câu dẫn đề xuất

**Vì sao tồn không âm là chưa đủ? Đây là lỗi mất cập nhật — Lost Update — rất điển hình dưới Snapshot Isolation.**

Kho còn 5 chiếc, hai khách cùng mua 4. Nếu đọc tồn ra ứng dụng rồi ghi đè, cả hai đều thấy 5 từ ảnh chụp MVCC cũ, tính còn 1 rồi cùng ghi số 1: sổ bán ghi 8 nhưng kho chỉ giảm 4.

Trên kho 1.000, cả ba hệ đều báo tồn cuối bằng 0, nhưng luật khớp sổ lật tẩy MySQL bán 7.629 và TiDB bán 7.586 sản phẩm — vượt hơn 6.500 sản phẩm!

Điểm sâu về DBMS ở đây là: TiDB và MongoDB cùng đọc snapshot, nhưng MongoDB phát hiện xung đột phiên bản tài liệu lúc ghi nên hủy giao dịch đến sau bắt đọc lại; còn MySQL và TiDB bi quan vẫn cho giá trị cũ ghi đè lên nhau. Cách sửa triệt để là gộp kiểm tra và trừ kho vào một lệnh `UPDATE` có điều kiện nguyên tử.

### Slide 11. Kiểm chứng tính đúng đắn khi ứng dụng gặp sự cố

**07:50–08:45 (55 giây)** · Mục 2.3.2

*Dừng một nhịp ở ô "Ứng dụng dừng", chỉ thanh Idempotency 3 lớp rồi chỉ hàng cuối của bảng TiDB.*

#### Câu dẫn đề xuất

**Dù trừ kho đã nguyên tử, hệ thống thực tế vẫn gặp bẫy "commit mơ hồ".**

Cơ sở dữ liệu vừa commit đơn xuống đĩa thì ứng dụng dừng trước khi kịp phản hồi. Khách không thấy kết quả nên gửi lại cùng mã `request_id`.

Để chống trùng tuyệt đối, nhóm dùng Idempotency ba lớp: gom trừ kho và ghi đơn trong một giao dịch nguyên tử, gắn ràng buộc `UNIQUE(request_id)` ở tầng DB làm chốt chặn vật lý cuối cùng, và tra cứu lại trước khi thử lại.

Trên TiDB qua 76 và 95 lần cố ý giết ứng dụng ngay sau commit, không có đơn trùng nào. Khi tắt `UNIQUE` và kiểm tra lũy đẳng, hệ thống ghi thừa ngay 51 đơn và 56 thanh toán.

### Slide 12. Hiệu quả của kỹ thuật chia slot tồn kho

**08:45–09:40 (55 giây)** · Mục 2.4.1

*Giải thích sơ đồ 4 slot bên phải trước, sau đó chuyển sang biểu đồ cột bên trái.*

#### Câu dẫn đề xuất

**Đã bảo đảm đúng kho, giờ làm sao phá nút thắt tranh chấp mà vẫn giữ trọn ACID?**

Giải pháp là phân mảnh khóa nóng ngay ở mô hình dữ liệu — chia slot tồn kho. Như hình bên phải, thay vì dồn 100 chiếc vào một bản ghi khiến mọi luồng tranh chung một khóa dòng, một tài liệu hay một khóa Region, ta tách thành N dòng độc lập, ví dụ 4 slot mỗi slot 25 chiếc.

Khách A trừ ở slot 1, khách B trừ ở slot 2 chạy song song không chặn khóa nhau, tổng kho vẫn giảm đúng còn 98.

Biểu đồ trái ở 64 khách mua một món lúc còn nhiều hàng: đối chứng 1 slot không nhanh hơn vì vẫn một khóa; lên 27 slot kèm lô 50 mã giúp TPS tăng 5,9 đến 8,5 lần và số đơn chốt gấp 6,4 đến 8,5 lần trên cả ba hệ, 100% đạt ba luật.

### Slide 13. Cấp mã đơn theo lô và dịch chuyển nút thắt

**09:40–10:35 (55 giây)** · Mục 2.4.2

*Chỉ sơ đồ 3 bước ở trên, đối chiếu cột 1 slot (MySQL/TiDB −7%) với hai cột 9 slot rồi chốt con số +150% trên TiDB.*

#### Câu dẫn đề xuất

**Khi chia slot giải tỏa tồn kho, quy luật dịch chuyển nút cổ chai lập tức xuất hiện: bộ đếm mã đơn `d_next_o_id` lộ ra là điểm nghẽn kế tiếp.**

Thay vì mọi đơn khóa dòng `district` để cộng 1, mỗi tiến trình xin trước lô 50 mã rồi tự cấp cục bộ, giảm 50 lần tranh khóa. Đánh đổi nhỏ là mã đơn có thể có khoảng trống khi giao dịch hủy, nhưng không bao giờ trùng.

Nhóm tách biến lô 50 ra đo độc lập ở bảng giữa: khi chưa chia slot (N = 1), cấp lô chưa giúp MySQL và TiDB (−7%) vì dòng tồn kho vẫn kẹt chặt. Nhưng khi đã chia 9 slot, cấp lô tăng TPS thêm 1,2 đến 2,5 lần trên cả ba hệ — mạnh nhất là TiDB mua lệch Zipf tăng vọt 150%, từ 912 lên 2.276 TPS.

### Slide 14. Phép thử đặc thù từng DBMS và điều tiết giao dịch

**10:35–12:15 (100 giây)** · Mục 2.4.4, 2.3.3 và 2.4.3

*Đi qua ba thẻ MySQL, MongoDB, TiDB ở trên, nhấn mạnh cơ chế nội bộ từng phép thử rồi chốt dải điều tiết thích ứng ở dưới.*

#### Câu dẫn đề xuất

**Ngoài các kỹ thuật chung, mỗi DBMS có cơ chế tối ưu đặc thù ở tầng động cơ — nhưng tốc độ cao luôn kèm bẫy TPS ảo hoặc đánh đổi tính đúng đắn.**

Thẻ trái là MySQL ở 128 khách (mốc `legacy` 375 TPS). Thủ tục lưu sẵn gom giao dịch vào một `CALL`, bỏ các vòng mạng lúc đang giữ khóa dòng nên tăng thật 69% cả TPS lẫn đơn đặt (đổi lại logic dính DB). Ngược lại, `NOWAIT` là bẫy TPS ảo: không xếp hàng mà hủy ngay bằng Error 3572 khiến 65% đơn mua thất bại, đơn chốt giảm 10%, còn TPS tăng 72% chỉ nhờ Payment. Khóa theo thứ tự `i_id` không đổi ở đơn một món vì vốn chỉ có một khóa; nó dùng để tránh deadlock ở đơn nhiều món.

Thẻ giữa là MongoDB: mô hình nhúng bỏ giao dịch đa tài liệu đẩy tốc độ lên 8.354 TPS — gấp 9,9 lần, đơn gấp 15,2 lần, p99 còn 30 mili giây — nhờ triệt tiêu bão `WriteConflict` đưa tỷ lệ thử lại về 0%. Nhưng đánh đổi rất lớn: mất tính nguyên tử giữa trừ kho và ghi đơn, chết ứng dụng giữa chừng lập tức làm lệch sổ.

Thẻ phải là TiDB: khóa bi quan giữ 250 TPS và 7.486 đơn với 0% hủy, còn khóa lạc quan sụp xuống 22 TPS và chỉ chốt 63 đơn. Nguyên nhân là chế độ lạc quan chỉ kiểm tra xung đột muộn ở pha Prewrite của 2PC nên giao dịch hủy hàng loạt — kể cả tải nhẹ 32 khách vẫn thua hơn năm lần.

Dải dưới là điều tiết thích ứng ở tải vòng mở 256 khách: MongoDB giữ trọn 3.700 TPS và cắt p99 từ 327 xuống 67 mili giây. Còn MySQL đặt ngưỡng 500 mili giây thấp hơn p99 tự nhiên 1.736 mili giây nên bộ điều tiết cắt đôi giới hạn liên tục, từ chối 50,5% và giảm 48% TPS; nới lên 1.000–2.000 mili giây thì phục hồi ngang chia slot.

### Slide 15. Mở rộng TiKV và thiết kế lưu trữ trên TiDB

**12:15–13:25 (70 giây)** · Mục 2.5.1

*So hai cặp cột trái và hai cặp cột phải trên biểu đồ; đối chiếu bảng phân tách 2 đòn bẩy và chứng cứ CPU từng TiKV bên phải.*

#### Câu dẫn đề xuất

**Sang câu hỏi ba về TiDB: mua thêm máy TiKV có tự động cứu được Flash-sale không?**

Câu trả lời là không, nếu thiết kế dữ liệu chưa rải được tải ghi ra nhiều Region. Mỗi Region trong TiDB chỉ có đúng một Leader xử lý ghi trên một TiKV.

Ở bảng phải, nếu giữ một dòng tồn kho thì thêm từ 1 lên 3 TiKV chỉ nhích 1,22 đến 1,29 lần — chứng cứ là CPU ba nút lệch hẳn 66%, 123% và 63% trên trần 200%, máy còn dư tài nguyên nhưng bị chặn bởi hàng chờ khóa trên một Region duy nhất.

Ngược lại, chỉ chia 27 slot trên 1 TiKV cũng chỉ tăng 1,37 đến 1,44 lần vì cả 136 Region dồn một nút làm CPU chạm trần 200%.

Khi kết hợp cả hai — 27 slot rải đều 46, 45, 45 Region trên 3 TiKV — CPU ba nút cân bằng 138%, 199% và 190%, giúp thêm máy đạt 2,51 đến 2,64 lần và hiệu ứng tương tác gộp cả hai bước đạt 3,44 đến 3,80 lần. Tương tự, đổi khóa chính `orders` sang `AUTO_RANDOM` để xóa điểm nóng chèn cuối bảng cũng nâng mở rộng 1 lên 3 TiKV từ 2,20 lên 2,82 lần.

### Slide 16. Đánh đổi 1–3 bản sao trên TiDB: hiệu năng và chịu lỗi

**13:25–14:35 (70 giây)** · Mục 2.5.3

*Chỉ bảng đảo thứ tự `rf=3 → rf=1 → rf=3` bên trái, nêu nghẽn CPU Raft, rồi dừng nhấn mạnh khung cảnh báo góc phải dưới.*

#### Câu dẫn đề xuất

**Khi đã mở rộng được tốc độ ghi, bật 3 bản sao chịu lỗi `rf=3` đánh đổi bao nhiêu và bảo vệ được gì?**

Để loại nhiễu trôi hiệu năng theo thời gian, nhóm đo đảo thứ tự `rf=3 → rf=1 → rf=3` trên cùng cụm 3 TiKV (45 lượt hợp lệ). Cả 8 trên 8 phép so sánh tải ghi phân tán đều cho thấy `rf=3` giảm 25 đến 47% TPS. Trên một dòng nóng, chênh lệch đảo chiều nên nhóm trung thực chưa kết luận.

Chứng cứ góc trái dưới khẳng định nút thắt nằm ở CPU TiKV chứ không phải ổ đĩa: đĩa EBS mới dùng 39 đến 48% (`w_await` 1,1–1,5 mili giây), nhưng đồng thuận Multi-Raft ở `rf=3` nhân ba công việc ghi, làm `commit_log` tăng 39 đến 61% (3,50 lên 4,87–5,62 mili giây) và đẩy CPU cả ba TiKV 2 vCPU chạm trần 197 đến 200%.

Đánh đổi rất rõ: `rf=1` chỉ là mốc đo không dự phòng; `rf=3` giảm 25–47% tốc độ (trên 2 vCPU/nút) để khi một bản sao hỏng, hai bản sao còn lại đủ đa số Raft 2/3 bầu Leader mới thay thế và giữ dịch vụ chạy tiếp.

Đặc biệt lưu ý khung cảnh báo góc phải dưới: **chịu lỗi sao chép `rf=3` không phải sao lưu Backup**. `rf=3` chỉ thay thế khi một bản sao/nút gặp sự cố vật lý; nó **không khắc phục được dữ liệu sai** do lỗi logic ứng dụng hay xóa nhầm, vì dữ liệu sai lập tức được Raft nhân bản sang cả ba bản sao. Muốn cứu dữ liệu sai vẫn bắt buộc có sao lưu Backup / PITR riêng.

### Slide 17. Đổi lược đồ khi đang bán hàng

**14:35–15:45 (70 giây)** · Mục 2.6

*Chỉ biểu đồ so sánh ba hệ khi có đọc dài 60 giây, giải thích MDL / Online DDL / Snapshot Pinning, rồi lướt bảng ba chiến lược và quy trình ở đáy.*

#### Câu dẫn đề xuất

**Câu hỏi cuối: đang mở bán mà thêm cột giảm giá cho gần ba triệu dòng bảng `order_line` trên ba hệ thì làm sao ít chặn nhất?**

Trước hết là khi có một giao dịch đọc kéo dài 60 giây.

MySQL dù dùng `ALGORITHM=INSTANT` vẫn phải xin khóa siêu dữ liệu độc quyền `EXCLUSIVE MDL`; nó bị giao dịch đọc 60 giây chặn và kéo theo hàng đợi mua hàng đóng băng cứng 57 giây. Đặt giới hạn chờ `lock_wait_timeout` 3 giây rồi thử lại rút thời gian gián đoạn còn 2 giây.

TiDB dùng Online DDL đa phiên bản kiểu Google F1, chờ giao dịch cũ xong mà không chặn giao dịch mới nên đạt 0 giây đóng băng.

MongoDB không cần `ALTER` nên cũng 0 giây treo, nhưng khi chốt chỉ mục gặp đọc dài 60 giây, WiredTiger phải ghim chuỗi phiên bản cũ trong cache 3 GiB, tăng áp lực đẩy trang làm TPS tụt rõ.

Sang cập nhật gần ba triệu đơn cũ (đo sơ bộ Docker): chạy liên tục Eager tranh khóa và I/O mạnh khiến MySQL giảm 53% TPS (đỉnh p99 tải cao 22,2 giây), TiDB giảm 42%; chờ đọc mới sửa Lazy biến đọc thành ghi làm chậm lần đọc đầu. Cập nhật lô 1.000 dòng, nghỉ 20 mili giây giữ TPS cao nhất cả ba hệ, giảm 25,5 lần đỉnh p99 trên MySQL, cuối cùng đối soát dữ liệu.

### Slide 18. Khuyến nghị triển khai và giới hạn nghiên cứu

**15:45–16:30 (45 giây)** · Mục 2.5.2, 2.5.3 và 2.7.2 đến 2.7.3

*Chỉ dãy số [2, 1, 1] ở hàng giữa, dừng một nhịp ngắn rồi chốt hai giới hạn cuối.*

#### Câu dẫn đề xuất

**Hiệu quả chia slot gắn chặt với pha còn hàng — còn khi kho gần cạn cần lưu ý hai mặt trái.**

Thứ nhất là phân mảnh cục bộ: ví dụ ba slot còn 2, 1 và 1 chiếc, tổng còn 4 nhưng khách mua 3 vẫn bị từ chối oan. Thứ hai, khi kho hết sạch, mỗi yêu cầu phải dò qua nhiều slot nên xử lý từ chối chậm hơn cách một dòng. Do đó thực tế cần đo tỉ lệ từ chối nhầm, gom slot khi gần cạn và chặn sớm lúc hết hàng.

Nhóm cũng nêu rõ hai giới hạn: với đơn 1 đến 4 kho trên TiDB, ba lần lặp chưa tách được chi phí liên vùng khỏi nhiễu (do New-Order vốn đã ghi nhiều bảng/Region); và tiêm lỗi mới phủ chết ứng dụng, chưa bao gồm chết máy chủ cơ sở dữ liệu.

### Slide 19. Đóng góp và liên hệ thực tiễn

**16:30–17:15 (45 giây)** · Mục 2.7.4 và Kết luận

*Nêu gọn đóng góp bên trên, sau đó đi qua ba ví dụ Shopify, Shopee và Alibaba Cloud.*

#### Câu dẫn đề xuất

**Các quy luật nhóm đo được khớp sát với kiến trúc thực tế của các sàn thương mại điện tử lớn.**

Đề tài đóng góp bộ sinh tải công bằng trên cả ba hệ, chương trình đối soát tự động ba luật tồn kho và kịch bản tiêm lỗi tái hiện mất cập nhật cùng trùng đơn sau commit.

Đối chiếu thực tiễn: Shopify tách số dư tồn kho thành nhiều dòng trên MySQL — cùng nguyên lý chia slot phá khóa dòng InnoDB. Shopee mở rộng TiDB, khớp bài học phân tán khóa và Region trước khi thêm TiKV. Còn Alibaba Cloud tách trừ kho Tair khỏi ghi đơn bất đồng bộ, phản ánh đúng đánh đổi bỏ giao dịch đa tài liệu: rất nhanh nhưng bắt buộc có đối soát bù khi sự cố xảy ra giữa chừng.

Các số đo cụ thể chạy trên hạ tầng thử nghiệm riêng.

### Slide 20. Tổng hợp kết quả theo câu hỏi nghiên cứu

**17:15–18:00 (45 giây)** · Mục 2.7.1

*Chỉ nhanh lần lượt bốn hàng, đọc câu chốt gọn và dứt khoát.*

#### Câu dẫn đề xuất

**Em xin chốt lại bốn câu hỏi nghiên cứu đầu bài.**

Một, nghẽn Flash-sale do tranh ghi một dòng nóng: MySQL chờ khóa dòng 2PL, MongoDB bão `WriteConflict` thử lại, TiDB dồn một Region Leader nóng.

Hai, chia 27 slot kèm cấp mã lô tăng 6,4 đến 8,5 lần đơn khi còn nhiều hàng; đúng kho nhờ trừ nguyên tử có điều kiện và lũy đẳng `UNIQUE(request_id)`.

Ba, trên TiDB cần phân tán khóa trước khi thêm TiKV (27 slot tăng 2,51–2,64×, gộp hai bước 3,44–3,80×), tính trước chi phí 25–47% của 3 bản sao và luôn có sao lưu Backup riêng cho lỗi dữ liệu sai.

Bốn, đổi lược đồ khi bán: TiDB không treo, MongoDB chịu áp lực ghim snapshot, MySQL đặt giới hạn chờ khóa MDL (57 xuống 2 giây), rồi chuyển dữ liệu theo lô 1.000 dòng nghỉ 20 mili giây.

### Slide 21. Cảm ơn cô và các bạn!

**18:00–18:10 (10 giây)** · Kết luận

*Giữ màn hình ở trang cảm ơn, mỉm cười mời câu hỏi.*

#### Câu dẫn đề xuất

**Cảm ơn cô và các bạn đã lắng nghe phần trình bày của nhóm 16! Em xin mời cô và các bạn đặt câu hỏi ạ.**

## Phản biện ngoài giờ trình bày

Chọn đúng slide tương ứng với câu hỏi của giảng viên hoặc nhóm phản biện (6 slide: Hỏi đáp 1/6 đến 6/6).

### Slide 22. Tồn kho không âm vẫn có thể bán vượt

**NHÓM 11** · Mục 2.3.1 · Hỏi đáp 1/6

*Chỉ cột Tồn cuối (đều bằng 0) đối chiếu ngay với hai cột Đã bán và Vượt tồn.*

#### Câu dẫn đề xuất

**Có bán vượt: tồn kho không âm chưa đồng nghĩa với việc không bán vượt tồn.**

Trên bảng đối soát với tồn đầu 1.000 sản phẩm, cả ba hệ đều kết thúc ở tồn cuối bằng 0. Nhưng cộng từ sổ đơn đã chốt, MySQL đã bán 7.629 sản phẩm và TiDB bán 7.586 sản phẩm — vượt hơn 6.500 sản phẩm.

Hãy hình dung kho còn 10, khách A mua 3 và khách B mua 5 cùng đọc thấy 10: A ghi 7, B ghi đè 5, sổ bán ghi 8 nhưng kho chỉ giảm 5 thay vì còn 2. TiDB và MongoDB cùng đọc snapshot nhưng khác nhau ở lúc ghi: MongoDB phát hiện xung đột ghi, hủy giao dịch đến sau để đọc lại, còn MySQL và TiDB bi quan vẫn cho ghi đè. Cách sửa triệt để là trừ kho bằng một lệnh UPDATE có điều kiện.

### Slide 23. Chia slot: khuyến nghị cho pha còn hàng

**NHÓM 1** · Mục 2.4.1 và 2.7.3 · Hỏi đáp 2/6

*Đối chiếu cột Còn hàng bên trái (tăng 5,9–8,5 lần) với cột Hết hàng bên phải (số lượt từ chối giảm trên cả ba hệ).*

#### Câu dẫn đề xuất

**Khuyến nghị chia slot dựa trên pha còn hàng, còn khi kho đã hết thì hành vi sẽ đảo ngược.**

Khi còn hàng (64 khách, một món nóng), chia 27 slot kèm cấp mã đơn theo lô tăng tốc 5,9 đến 8,5 lần so với trừ có điều kiện.

Ngược lại, trong lượt tồn nhỏ 1.000 với 9 slot, khi kho đã cạn thì chia slot xử lý từ chối chậm hơn trên cả ba hệ — ví dụ TiDB giảm từ 21.000 xuống 2.400 lượt từ chối mỗi phút — vì mỗi yêu cầu phải dò hết cả 9 slot. Riêng MySQL phát sinh thêm khoảng 11.600 deadlock mỗi phút vì ở mức REPEATABLE READ vẫn giữ khóa trên slot không đủ hàng. Vì vậy thực tế nên chia slot lúc còn hàng và chặn sớm khi hết hàng; cơ chế chặn sớm này nhóm chưa đo.

### Slide 24. 9,9 lần: hai thay đổi cùng lúc

**NHÓM 1** · Mục 2.4.4 và 2.3.3 · Hỏi đáp 3/6

*Chỉ thẳng vào hàng Tỷ lệ thử lại (44,3% tụt xuống 0%) để giải thích nguyên nhân chính.*

#### Câu dẫn đề xuất

**Mức tăng 9,9 lần trên MongoDB là kết quả của hai thay đổi cùng lúc: nhúng tài liệu và bỏ giao dịch nhiều tài liệu.**

Nhóm chưa đo tách riêng từng yếu tố, nhưng bảng số liệu cho thấy nhiều khả năng phần lớn mức tăng đến từ việc bỏ giao dịch nhiều tài liệu, vì tỷ lệ yêu cầu phải thử lại giảm hẳn từ 44,3% xuống 0%, kéo số đơn thành công trong 60 giây từ 16.446 lên 250.616 đơn.

Tuy nhiên đánh đổi rất rõ: khi bỏ giao dịch đa tài liệu, nếu ứng dụng chết giữa bước trừ kho và bước ghi đơn thì kho đã giảm mà không có đơn tương ứng, vi phạm luật khớp sổ.

### Slide 25. Hàng kẹt trong slot và tồn kho nhỏ

**NHÓM 19** · Mục 2.4.1 và 2.7.3 · Hỏi đáp 4/6

*Nhấn mạnh rõ phần chưa đo thực tế trên DBMS, chỉ ví dụ [2, 1, 1] trước rồi đọc bảng cận lý thuyết.*

#### Câu dẫn đề xuất

**Nhóm chưa đo lượng hàng kẹt thực tế và chưa chạy 27 slot với tồn kho nhỏ, nên không khẳng định mức tăng 5,9 đến 8,5 lần vẫn giữ nguyên.**

Các lượt tồn 1.000 với 9 slot đều đúng cả ba luật, nhưng sau khi hết hàng thì chậm hơn trừ có điều kiện. Về phân mảnh, ví dụ ba slot còn 2, 1 và 1: tổng còn 4 nhưng khách mua 3 vẫn bị từ chối oan.

Bảng trên là cận trên lý thuyết N × (q − 1): khách cần mua 10 chiếc chỉ bị từ chối khi mọi slot đều còn tối đa 9 chiếc, tức tối đa 81 chiếc với 9 slot và 243 chiếc với 27 slot. Mô phỏng riêng (chưa chạy trên DBMS) cho trung vị lần từ chối oan đầu tiên xuất hiện khi kho còn 12 sản phẩm ở 9 slot và 40 sản phẩm ở 27 slot. Lưu ý hàng không bị kẹt vĩnh viễn vì các đơn nhỏ hơn vẫn mua được bình thường.

### Slide 26. Khả năng mở rộng TiDB khi thêm TiKV

**NHÓM 18** · Mục 2.5.1 · Hỏi đáp 5/6

*Đi theo ba hàng bảng từ trên xuống, kết hợp nêu chỉ số CPU ba TiKV để chứng minh tải đã trải đều.*

#### Câu dẫn đề xuất

**Không hẳn là TiDB mở rộng kém — TiDB mở rộng được, với điều kiện thiết kế dữ liệu để trải đều tải ghi.**

Nếu giữ một dòng tồn kho, toàn bộ lệnh ghi đi qua một Region và một Leader duy nhất nên CPU ba nút TiKV lệch rõ (66%, 123%, 63%) và thêm từ một lên ba TiKV chỉ tăng 1,22 đến 1,29 lần (616 lên 751 TPS).

Khi chia thành 27 slot, tải ghi dàn đều giúp cả ba nút TiKV cùng hoạt động sát trần (138%, 199%, 190% trên trần 200%), lúc này thêm từ một lên ba TiKV tăng 2,51 đến 2,64 lần (845 lên 2.121 TPS). Còn mức 3,44 đến 3,80 lần là hiệu ứng gộp khi thay đổi cả thiết kế dữ liệu lẫn số máy.

### Slide 27. Ngưỡng điều tiết trên MySQL

**NHÓM 18** · Mục 2.4.3 · Hỏi đáp 6/6

*Chỉ thẳng vào hàng Không áp dụng (p99 = 1.736 ms) so với hàng ngưỡng 500 ms (TPS giảm 48%, từ chối 50,5%).*

#### Câu dẫn đề xuất

**Nhận định này đúng một phần: ngưỡng 500 mili giây không phù hợp với MySQL, chứ không hẳn thuật toán vô tác dụng trên mọi hệ.**

Ở mức tải đặt 2.200 yêu cầu mỗi giây, ngay khi chưa điều tiết thì độ trễ p99 tự nhiên của MySQL đã là 1.736 mili giây. Do đó ngưỡng 500 mili giây liên tục bị vượt; mỗi lần vượt bộ điều tiết lại cắt một nửa số giao dịch đồng thời nhưng chỉ hồi phục cộng 1 mỗi giây, khiến giới hạn rơi sâu, từ chối 50,5% yêu cầu và làm TPS giảm 48%.

Khi nới ngưỡng lên 1.000 đến 2.000 mili giây, TPS phục hồi về gần mức chia slot (2.034 so với 2.041) chủ yếu vì bộ điều tiết ít can thiệp. Trong khi đó trên MongoDB ở 3.100 yêu cầu mỗi giây, cùng thuật toán này giảm rõ p99 từ 315 xuống 96 mili giây.
