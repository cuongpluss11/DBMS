# Flash-sale trên MySQL, MongoDB và TiDB · Kịch bản v9

**21 slide chính · 13 phút · 1 người trình bày · 6 slide phản biện ngoài giờ trình bày**

Bắt đầu mỗi slide bằng câu in đậm ở mục **Câu dẫn đề xuất**, sau đó nói tiếp các đoạn bên dưới. Câu dẫn đã nằm trong thời lượng của từng slide. Chữ nghiêng là gợi ý thao tác khi trình bày. Tên mục báo cáo dùng để tra cứu khi tập.

## Mốc tập nói

| Thời điểm | Vừa hoàn thành | Chuyển sang |
| --- | --- | --- |
| 01:50 | Bốn câu hỏi nghiên cứu | So sánh kiến trúc |
| 04:30 | Ba luật tồn kho | Chẩn đoán nghẽn |
| 06:55 | Kiểm chứng khi ứng dụng gặp sự cố | Chia slot, cấp mã lô và phép thử riêng |
| 09:10 | Phép thử đặc thù từng DBMS và điều tiết | Mở rộng TiKV và đánh đổi 1–3 bản sao |
| 10:20 | Đánh đổi 1–3 bản sao trên TiDB | Đổi lược đồ |
| 12:15 | Đóng góp và liên hệ thực tiễn | Tổng kết bốn câu hỏi |
| 12:50 | Tổng kết | Cảm ơn |
| 13:00 | Kết thúc | Giữ màn hình ở slide 21 |

Nếu đến phần tổng kết muộn, chỉ cần nói câu chốt ngắn ở từng hàng. Không cần đọc lại câu hỏi hay toàn bộ khoảng số liệu đã giải thích trước đó.

## Lời thoại chính

### Slide 1. Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB

**00:00–00:20 (20 giây)** · Trang bìa

*Chào người nghe, đọc rõ tên đề tài và ba hệ quản trị.*

#### Câu dẫn đề xuất

**Kính thưa cô và các bạn, bài toán khó nhất của Flash-sale là chốt đơn thật nhanh nhưng tuyệt đối không sai tồn kho.**

Em đại diện nhóm 16 trình bày đề tài tối ưu giao dịch Flash-sale trên MySQL, MongoDB và TiDB.

### Slide 2. Nội dung trình bày

**00:20–00:35 (15 giây)** · Mục lục

*Lướt nhanh theo năm mục đã đánh số, không đọc từng chữ.*

#### Câu dẫn đề xuất

**Bài trình bày đi theo đúng mạch giải quyết vấn đề.**

Từ bài toán mở bán và phép đo công bằng, nhóm chẩn đoán nghẽn, kiểm chứng đúng đắn, tối ưu và chốt khuyến nghị.

### Slide 3. Bài toán Flash-sale lúc 0 giờ ngày 11/11

**00:35–01:20 (45 giây)** · Mở đầu

*Chỉ hình 11/11, đi lần lượt qua ba vấn đề thực tế rồi dừng ở thanh đáy giới thiệu ba hệ.*

#### Câu dẫn đề xuất

**Hãy hình dung 0 giờ ngày 11/11: hàng nghìn người cùng bấm mua một món hàng giới hạn.**

Hệ thống lập tức gặp ba nỗi đau rất thật.

Một là nghẽn cổ chai: trăm giao dịch tranh sửa một dòng tồn kho khiến tốc độ sập mạnh, độ trễ tăng vọt.

Hai là bán vượt kho và trùng đơn: kho còn 10 cái nhưng bán 12, hoặc ứng dụng dừng đúng lúc DB vừa chốt đơn khiến khách bấm lại thành hai đơn trùng.

Ba là vận hành: thêm server có nhanh hơn không, bật bản sao tốn bao nhiêu, thêm cột bảng ba triệu dòng sao cho không treo web?

Nhóm đặt MySQL, MongoDB và TiDB lên cùng bàn cân.

### Slide 4. Mục tiêu và câu hỏi nghiên cứu

**01:20–01:50 (30 giây)** · Phần 2, mục tiêu nghiên cứu

*Chỉ lần lượt bốn khung câu hỏi theo đúng thứ tự sẽ tổng kết ở Slide 20.*

#### Câu dẫn đề xuất

**Ba bài toán đó dẫn đến bốn câu hỏi, với mục tiêu chốt nhiều đơn hơn mà vẫn đúng kho.**

Một, vì sao chậm khi cùng mua một món?

Hai, làm sao phá nghẽn mà vẫn trừ đúng hàng, không trùng đơn?

Ba, trên TiDB, thêm máy và bản sao ảnh hưởng tốc độ ghi ra sao?

Bốn, thay đổi các trường trong lược đồ khi bán hàng thế nào để ít chặn nhất?

### Slide 5. So sánh kiến trúc MySQL, MongoDB và TiDB

**01:50–02:20 (30 giây)** · Mục 1.5

*Chỉ vào hàng Đồng thời và hàng cuối Nguy cơ gây nghẽn, đi từ trái sang phải.*

#### Câu dẫn đề xuất

**Cả ba hệ đều dùng MVCC để đọc không chặn ghi, nhưng Flash-sale là xung đột ghi với ghi nên phản ứng rất khác nhau.**

Ở hàng cuối, MySQL khóa dòng nên người đến sau xếp hàng chờ.

MongoDB phát hiện xung đột ghi rồi hủy giao dịch bắt chạy lại.

TiDB chia dữ liệu theo Region trên nhiều TiKV, nên phụ thuộc tải ghi có phân tán đều không.

### Slide 6. Thiết kế tải giao dịch tùy biến từ TPC-C

**02:20–03:15 (55 giây)** · Mục 2.1.1

*Đi theo sơ đồ luồng ở trên, sau đó chỉ vào hai dòng nút thắt trong bảng dưới.*

#### Câu dẫn đề xuất

**Để so sánh công bằng ba kiến trúc, nhóm dùng một kịch bản mua hàng chung kế thừa chín bảng của chuẩn TPC-C.**

Tải gồm 50% đặt đơn từ một đến năm món, 50% thanh toán, và tắt tự bù hàng để đo được lúc kho cạn. Độ tập trung quét từ mua đều, mua lệch Zipf, đến cực đoan là tất cả mua một món.

Bảng dưới chỉ hai điểm nghẽn tự nhiên của mô hình này.

Một là dòng tồn kho khi nhiều đơn cùng mua một món. Hai là bộ đếm mã đơn của từng khu vực: dù mua khác món, các đơn cùng khu vực vẫn phải xin số từ chung một dòng.

### Slide 7. Hạ tầng thực nghiệm và quy trình đo

**03:15–03:55 (40 giây)** · Mục 2.1.3 và 2.1.4

*Chỉ máy tạo tải bên trái, ngân sách 24 vCPU / 3 GiB đệm ở giữa và dòng quy trình ở dưới.*

#### Câu dẫn đề xuất

**Để không hệ nào có lợi thế ảo, cả ba được khóa chặt cùng tài nguyên và cùng độ bền dữ liệu.**

Trên AWS, máy tạo tải chạy riêng; mỗi hệ có 24 vCPU, 60 GiB RAM và tổng 3 GiB bộ đệm.

Quan trọng nhất, cả ba đều ép ghi nhật ký xuống đĩa trước khi báo thành công — từ redo log, majority và journal, đến nhật ký Raft.

Mỗi lượt khôi phục sạch dữ liệu, khởi động 30 giây, đo 60 giây, lặp ba lần lấy trung vị TPS và đếm riêng số đơn.

### Slide 8. Ba luật tồn kho kiểm định tính đúng đắn

**03:55–04:30 (35 giây)** · Mục 2.1.2 và 2.7.3

*Đếm lần lượt ba luật trong bảng, sau đó chỉ cụm 839 lượt ở góc trái.*

#### Câu dẫn đề xuất

**Trước khi khen hệ nào nhanh, phải kiểm chứng dữ liệu bán ra có đúng không.**

Nhóm bắt buộc mọi lượt đo đạt đủ ba luật. Một, tồn kho không âm — nhưng riêng luật này chưa đủ. Hai, khớp sổ: bán bao nhiêu trên chi tiết đơn thì kho giảm đúng bấy nhiêu. Ba, không trùng đơn khi gửi lại cùng mã yêu cầu.

Trong 839 lượt trên AWS, toàn bộ 14 lượt sai đều là cách đọc rồi ghi đè.

### Slide 9. Chẩn đoán nghẽn khi cùng mua một mặt hàng

**04:30–05:30 (60 giây)** · Mục 2.2

*Chỉ hai cụm cột đầu–cuối ở biểu đồ trái, lướt bảng ba cơ chế ở dưới rồi chốt vào ô −7,9% bên phải.*

#### Câu dẫn đề xuất

**Trở lại câu hỏi một: khi mọi người cùng mua một món, hệ thống nghẽn do đâu?**

Biểu đồ trái cho thấy ở 64 khách cùng mua một món, TPS cả ba hệ tụt còn 27 đến 36%, nhưng cơ chế hoàn toàn khác.

Bảng dưới: MySQL xếp hàng im lặng — không hủy, nhưng 97% thời gian khách là chờ khóa dòng. MongoDB rơi vào bão xung đột ghi với hơn 75 nghìn lỗi mỗi lượt, 40,4% phải thử lại. TiDB dùng khóa bi quan nên không hủy; chờ tại Region nóng là giả thuyết chưa đo trực tiếp.

Bảng phải cho thấy bẫy TPS ảo: trên MongoDB từ 64 lên 256 khách, TPS tăng 71% nhưng đơn mua lại giảm gần 8%, vì TPS cộng cả thanh toán không xung đột.

### Slide 10. Đọc rồi ghi đè và nguy cơ mất cập nhật

**05:30–06:15 (45 giây)** · Mục 2.3.1

*Chỉ sơ đồ ví dụ 5 chiếc ở trên, sau đó chỉ cột Tồn cuối và Vượt tồn trong bảng.*

#### Câu dẫn đề xuất

**Vì sao tồn không âm là chưa đủ? Hãy xem ví dụ mất cập nhật này.**

Kho còn 5 chiếc, hai khách cùng mua 4 chiếc. Với cách đọc rồi ghi đè, cả hai đọc thấy 5 từ ảnh chụp cũ, tính còn 1 rồi cùng ghi đè số 1. Sổ ghi bán 8, nhưng kho chỉ giảm 4.

Trên kho 1.000, cả ba hệ đều báo tồn cuối bằng 0, nhưng MySQL và TiDB bán vượt hơn 6.500 sản phẩm! Riêng MongoDB hủy giao dịch xung đột nên khớp sổ.

Cách sửa là kiểm tra và trừ kho trong cùng một lệnh nguyên tử.

### Slide 11. Kiểm chứng tính đúng đắn khi ứng dụng gặp sự cố

**06:15–06:55 (40 giây)** · Mục 2.3.2

*Dừng một nhịp ở ô "Ứng dụng dừng", chỉ thanh cơ chế bảo vệ Idempotency rồi chỉ hàng cuối của bảng TiDB.*

#### Câu dẫn đề xuất

**Dù trừ kho đã đúng, vẫn có bẫy: cơ sở dữ liệu vừa chốt đơn thì ứng dụng dừng trước khi kịp báo khách.**

Khách gửi lại cùng request_id. Để chống trùng đơn, nhóm áp dụng cơ chế idempotency gồm ba lớp: gom trừ kho và ghi đơn trong một giao dịch nguyên tử, gắn ràng buộc UNIQUE cho request_id, và tra cứu lại trước khi thử lại.

Trên TiDB, qua 76 và 95 lần dừng sau khi ghi, không có đơn trùng nào. Khi tắt UNIQUE và kiểm tra lũy đẳng, hệ thống ghi thừa ngay 51 đơn và 56 thanh toán.

### Slide 12. Hiệu quả của kỹ thuật chia slot tồn kho

**06:55–07:50 (55 giây)** · Mục 2.4.1

*Giải thích sơ đồ 4 slot bên phải trước, sau đó chuyển sang biểu đồ cột bên trái.*

#### Câu dẫn đề xuất

**Đã đảm bảo đúng đắn, giờ làm sao phá nút thắt tồn kho để tăng tốc?**

Hình bên phải minh họa rất trực quan: thay vì dồn 100 chiếc vào một dòng khiến khách xếp chung một hàng, ta chia tồn kho thành nhiều dòng con gọi là slot — ví dụ bốn slot, mỗi slot 25 chiếc.

Khách A trừ ở slot 1, khách B trừ ở slot 2 song song không chặn nhau, tổng kho vẫn giảm đúng còn 98.

Kết quả bên trái ở 64 khách cùng mua một món: khi còn nhiều hàng, 27 slot kèm cấp mã lô giúp TPS tăng 5,9 đến 8,5 lần và đơn thành công gấp 6,4 đến 8,5 lần, vẫn đúng cả ba luật.

### Slide 13. Cấp mã đơn theo lô và dịch chuyển nút thắt

**07:50–08:25 (35 giây)** · Mục 2.4.2

*Chỉ sơ đồ 3 bước ở trên, đối chiếu cột 1 slot (MySQL/TiDB −7%) với hai cột 9 slot rồi chốt con số +150% trên TiDB.*

#### Câu dẫn đề xuất

**Khi chia nhỏ tồn kho, một nút cổ chai thứ hai lập tức lộ ra: bộ đếm mã đơn dùng chung.**

Thay vì mọi đơn tranh khóa dòng `district` để cộng từng mã, mỗi tiến trình xin trước lô 50 mã rồi tự cấp dần — chấp nhận có khoảng trống khi giao dịch hủy nhưng không bao giờ trùng.

Bảng số liệu minh họa rõ nguyên lý dịch chuyển nút thắt: ở 1 slot, cấp lô gần như không giúp MySQL và TiDB (−7%) vì vẫn kẹt dòng tồn kho. Nhưng khi đã chia 9 slot, cấp lô tăng TPS 1,2 đến 2,5 lần trên cả ba hệ — nổi bật nhất là TiDB mua lệch Zipf tăng 150%, từ 912 lên 2.276 TPS.

### Slide 14. Phép thử đặc thù từng DBMS và điều tiết giao dịch

**08:25–09:10 (45 giây)** · Mục 2.4.4, 2.3.3 và 2.4.3

*Đi qua ba thẻ MySQL, MongoDB, TiDB ở trên rồi chốt nhanh dải điều tiết thích ứng ở dưới.*

#### Câu dẫn đề xuất

**Ngoài chia slot và cấp mã lô, mỗi DBMS còn có cơ chế tối ưu đặc thù — nhưng tốc độ cao luôn đi kèm bẫy TPS ảo hoặc đánh đổi tính đúng đắn.**

Trên MySQL ở 128 khách: thủ tục lưu sẵn giúp tăng 69% cả TPS lẫn đơn đặt nhờ rút ngắn vòng mạng lúc giữ khóa. Ngược lại, NOWAIT tăng TPS tới 72% nhưng là bẫy TPS ảo: 65% đơn mua bị hủy tức thì, đơn thành công giảm 10%, TPS tăng chỉ nhờ thanh toán.

Trên MongoDB, mô hình nhúng tăng TPS gấp 9,9 lần và p99 còn 30 mili giây, nhưng bỏ giao dịch đa tài liệu khiến ứng dụng chết giữa chừng gây lệch sổ kho.

Trên TiDB, khóa lạc quan sụp đổ hoàn toàn dưới tranh chấp cao: tụt từ 250 xuống 22 TPS, chỉ chốt được 63 đơn trong 60 giây.

Cuối cùng, điều tiết thích ứng ở tải vòng mở giúp MongoDB cắt p99 từ 327 xuống 67 mili giây; còn MySQL đặt ngưỡng 500 mili giây thấp hơn độ trễ tự nhiên nên từ chối sớm làm giảm 48% TPS — khi nới lên 1.000 đến 2.000 mili giây thì phục hồi ngang chia slot.

### Slide 15. Mở rộng TiKV và thiết kế lưu trữ trên TiDB

**09:10–09:45 (35 giây)** · Mục 2.5.1

*So hai cặp cột trái và hai cặp cột phải trên biểu đồ; đối chiếu bảng phân tách 2 đòn bẩy và chỉ số CPU bên phải.*

#### Câu dẫn đề xuất

**Sang câu hỏi ba về TiDB: thêm máy lưu trữ TiKV có tự cứu được Flash-sale không?**

Câu trả lời là không, nếu dữ liệu vẫn dồn một chỗ. Trên bảng phải, khi giữ nguyên một dòng tồn kho, thêm từ một lên ba TiKV chỉ nhích 1,22 đến 1,29 lần vì mọi lệnh ghi kẹt ở một Region Leader, CPU ba nút lệch hẳn 66, 123 và 63%.

Ngược lại, nếu chỉ chia 27 slot trên một TiKV thì 136 Region dồn một nút khiến CPU chạm trần 200%, chỉ tăng 1,37 đến 1,44 lần.

Khi kết hợp cả hai — chia 27 slot rải đều 46, 45, 45 Region trên ba TiKV — thêm máy tăng tới 2,51 đến 2,64 lần, và hiệu ứng gộp cả hai bước đạt 3,44 đến 3,80 lần. Tương tự, đổi khóa chính `orders` sang `AUTO_RANDOM` cũng nâng hệ số mở rộng từ 2,20 lên 2,82 lần.

### Slide 16. Đánh đổi 1–3 bản sao trên TiDB: hiệu năng và chịu lỗi

**09:45–10:20 (35 giây)** · Mục 2.5.3

*Chỉ bảng đảo thứ tự `rf=3 → rf=1 → rf=3` bên trái, nêu nghẽn CPU Raft, rồi nhấn mạnh khung cảnh báo góc phải dưới về sao chép khác sao lưu.*

#### Câu dẫn đề xuất

**Khi đã mở rộng được tốc độ ghi, bật 3 bản sao chịu lỗi trên TiDB sẽ đánh đổi bao nhiêu?**

Để tránh nhiễu trôi hiệu năng theo thời gian, nhóm đo đảo thứ tự `rf=3`, rồi `rf=1`, rồi quay lại `rf=3` trên cùng cụm ba TiKV. Cả 8 trên 8 phép so sánh tải ghi phân tán đều cho thấy `rf=3` giảm 25 đến 47% TPS. Nguyên nhân không phải ổ đĩa mà là CPU: đồng bộ nhật ký Raft làm `commit_log` tăng 39 đến 61%, đẩy CPU cả ba nút TiKV hai vCPU chạm trần gần 200%.

Đánh đổi ở đây rất rõ: `rf=1` chỉ làm mốc đo, còn `rf=3` chịu giảm tốc độ để khi một bản sao gặp sự cố, hai bản sao còn lại vẫn đủ đa số Raft thay thế và giữ dịch vụ chạy tiếp.

Tuy nhiên cần nhấn mạnh một giới hạn quan trọng: chịu lỗi ở `rf=3` chỉ là khả năng thay thế khi một bản sao bị hỏng, hoàn toàn không khắc phục được dữ liệu sai do lỗi nghiệp vụ hay xóa nhầm — vì dữ liệu sai cũng sẽ được nhân bản sang cả ba nút. Do đó hệ thống vẫn bắt buộc phải có cơ chế sao lưu backup riêng.

### Slide 17. Đổi lược đồ khi đang bán hàng

**10:20–11:10 (50 giây)** · Mục 2.6

*Chỉ biểu đồ so sánh ba hệ khi có giao dịch đọc dài 60 giây, rồi lướt bảng ba chiến lược và quy trình ở đáy.*

#### Câu dẫn đề xuất

**Câu hỏi cuối: đang mở bán mà thêm cột giảm giá cho gần ba triệu dòng đơn cũ trên ba hệ thì làm sao ít chặn nhất?**

Khi có một giao dịch đọc mở 60 giây: TiDB dùng Online DDL nên không đóng băng; MongoDB cũng không treo nhưng giảm TPS do phải giữ snapshot dài; còn MySQL bị kẹt khóa siêu dữ liệu treo cứng 57 giây — đặt giới hạn chờ 3 giây rồi thử lại rút còn 2 giây.

Sang cập nhật đơn cũ trên Docker: chạy liên tục làm MySQL giảm 53%, TiDB giảm 42% TPS; chờ khách đọc mới sửa lại chậm lần đọc đầu.

Cập nhật lô 1.000 dòng, nghỉ 20 mili giây giữ TPS cao nhất cả ba hệ và giảm 25,5 lần đỉnh p99 trên MySQL, cuối cùng đối soát dữ liệu.

### Slide 18. Khuyến nghị triển khai và giới hạn nghiên cứu

**11:10–11:40 (30 giây)** · Mục 2.5.2, 2.5.3 và 2.7.2 đến 2.7.3

*Chỉ dãy số [2, 1, 1] ở hàng giữa, dừng một nhịp ngắn rồi chốt hai giới hạn cuối.*

#### Câu dẫn đề xuất

**Hiệu quả chia slot phụ thuộc lớn vào lượng hàng còn lại.**

Khi hàng còn nhiều, chia slot chốt thêm rất nhiều đơn. Nhưng khi cạn dần — ví dụ các slot còn 2, 1 và 1 chiếc — tổng còn 4 nhưng khách mua 3 vẫn bị từ chối nhầm.

Cần đếm tỉ lệ từ chối nhầm và gom nhiều slot khi kho cạn. Ngoài ra, đơn nhiều kho chưa tách được khỏi nhiễu, và thử lỗi chưa gồm chết máy chủ cơ sở dữ liệu.

### Slide 19. Đóng góp và liên hệ thực tiễn

**11:40–12:15 (35 giây)** · Mục 2.7.4 và Kết luận

*Nêu gọn đóng góp bên trên, sau đó đi qua ba ví dụ Shopify, Shopee và Alibaba Cloud.*

#### Câu dẫn đề xuất

**Kết quả thực nghiệm khớp rõ với kinh nghiệm của các nền tảng lớn.**

Đề tài đóng góp bộ sinh tải công bằng, chương trình đối soát ba luật và kịch bản tái hiện lỗi trùng đơn.

Đối chiếu thực tế: Shopify tách tồn kho nhiều dòng trên MySQL — cùng nguyên lý chia slot. Shopee mở rộng TiDB, khớp bài học phân tán khóa trước khi thêm máy. Còn với Alibaba Cloud tách trừ kho Tair khỏi ghi đơn, luôn cần đối soát khi chết giữa chừng.

Các số đo chạy trên hạ tầng thử nghiệm riêng.

### Slide 20. Tổng hợp kết quả theo câu hỏi nghiên cứu

**12:15–12:50 (35 giây)** · Mục 2.7.1

*Chỉ nhanh lần lượt bốn hàng, nói câu chốt ngắn gọn, không đọc lại cả bảng.*

#### Câu dẫn đề xuất

**Xin chốt lại bốn câu hỏi đầu bài.**

Một, nghẽn do tranh ghi một dòng: MySQL chờ khóa, MongoDB bão xung đột, TiDB dồn Region nóng.

Hai, chia slot kèm cấp mã lô tăng 6,4 đến 8,5 lần đơn; đúng kho nhờ trừ nguyên tử và request_id.

Ba, trên TiDB cần phân tán dữ liệu trước khi thêm máy, tính chi phí 25 đến 47% của ba bản sao.

Bốn, đổi lược đồ khi bán: TiDB không treo, MySQL giới hạn chờ khóa, rồi chuyển lô 1.000 dòng.

### Slide 21. Cảm ơn cô và các bạn!

**12:50–13:00 (10 giây)** · Kết luận

*Giữ màn hình ở trang cảm ơn, mỉm cười mời câu hỏi.*

#### Câu dẫn đề xuất

**Cảm ơn cô và các bạn đã lắng nghe! Em xin mời cô và các bạn đặt câu hỏi ạ.**

## Phản biện ngoài 13 phút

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

