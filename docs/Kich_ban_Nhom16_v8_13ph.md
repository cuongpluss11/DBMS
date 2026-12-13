# Flash-sale trên MySQL, MongoDB và TiDB · Kịch bản v8

**19 slide chính · 13 phút · 4 slide phản biện ngoài giờ trình bày**

Bắt đầu mỗi slide bằng câu in đậm ở mục **Câu dẫn đề xuất**, sau đó nói tiếp các đoạn bên dưới. Câu dẫn đã nằm trong thời lượng của từng slide. Chữ nghiêng là gợi ý thao tác khi trình bày. Tên mục báo cáo dùng để tra cứu khi tập.

## Mốc tập nói

| Thời điểm | Vừa hoàn thành | Chuyển sang |
| --- | --- | --- |
| 01:40 | Bốn câu hỏi nghiên cứu | So sánh kiến trúc |
| 04:30 | Ba luật tồn kho | Chẩn đoán nghẽn |
| 06:55 | Kiểm chứng khi ứng dụng gặp sự cố | Chia slot và cấp mã theo lô |
| 09:55 | Thêm máy TiKV | Đổi lược đồ |
| 12:00 | Đóng góp và liên hệ thực tiễn | Tổng kết bốn câu hỏi |
| 12:50 | Tổng kết | Cảm ơn |
| 13:00 | Kết thúc | Giữ màn hình ở slide 19 |

Nếu đến phần tổng kết muộn, chỉ cần nói ý chính ở từng hàng. Không cần đọc lại câu hỏi và các khoảng số liệu đã giải thích trước đó.

## Lời thoại chính

### Slide 1. Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB

**00:00–00:20 (20 giây)** · Trang bìa

*Chào người nghe, đọc tên đề tài và tên ba hệ.*

#### Câu dẫn đề xuất

**Kính thưa cô và các bạn, trong một đợt Flash-sale, cửa hàng cần chốt đơn nhanh và vẫn giao đủ hàng.**

Đề tài hôm nay phân tích cách tăng tốc độ xử lý đơn hàng trên MySQL, MongoDB và TiDB.

### Slide 2. Nội dung trình bày

**00:20–00:35 (15 giây)** · Mục lục

*Đi theo năm mục đã đánh số, gộp các mục thành một câu dẫn.*

#### Câu dẫn đề xuất

**Bài trình bày đi theo quá trình tìm và xử lý điểm nghẽn.**

Từ bài toán mở bán và cách đo, phần thực nghiệm sẽ dẫn đến các khuyến nghị triển khai.

### Slide 3. Bài toán Flash-sale lúc 0 giờ ngày 11/11

**00:35–01:10 (35 giây)** · Mở đầu

*Chỉ vào hình 11/11, sau đó chuyển xuống hai khó khăn.*

#### Câu dẫn đề xuất

**Hãy hình dung thời điểm vừa sang 0 giờ ngày 11/11.**

Hàng nghìn người cùng bấm mua một mặt hàng giảm giá. Trong khi đó, số hàng trong kho có hạn.

Có hai khó khăn. Khi nhiều người cùng mua, các giao dịch phải chờ nhau để trừ kho. Nếu khách đợi lâu rồi bấm lại, hệ thống phải nhận ra yêu cầu cũ để tránh tạo đơn trùng.

### Slide 4. Mục tiêu và câu hỏi nghiên cứu

**01:10–01:40 (30 giây)** · Phần 2, mục tiêu nghiên cứu

*Giới thiệu bốn câu hỏi theo thứ tự. Ở phần tổng kết, quay lại đúng thứ tự này.*

#### Câu dẫn đề xuất

**Từ tình huống mở bán này, đề tài đặt ra bốn câu hỏi.**

Vì sao hệ thống chậm khi khách cùng mua một món? Làm sao chốt thêm đơn mà vẫn đảm bảo tính đúng đắn?

Hai câu còn lại liên quan đến hiệu quả khi thêm máy và bản sao trên TiDB, cùng cách đổi lược đồ trong lúc bán.

### Slide 5. So sánh kiến trúc MySQL, MongoDB và TiDB

**01:40–02:15 (35 giây)** · Mục 1.5

*Chỉ hàng cuối, đi lần lượt từ MySQL sang MongoDB và TiDB.*

#### Câu dẫn đề xuất

**Ba hệ quản trị trong đề tài xử lý việc ghi dữ liệu đồng thời theo những cách khác nhau.**

Ở hàng cuối, với MySQL, các giao dịch cùng sửa một dòng có thể phải chờ khóa.

Với MongoDB, xung đột ghi có thể khiến giao dịch phải chạy lại. Còn TiDB lưu dữ liệu trên nhiều máy, nên cần xem tải ghi có phân bố đều hay không.

### Slide 6. Thiết kế tải giao dịch tùy biến từ TPC-C

**02:15–03:10 (55 giây)** · Mục 2.1.1

*Đi theo sơ đồ phía trên rồi chỉ hai dòng của bảng. Có thể đọc “số lượng còn lại” và “bộ đếm mã đơn” thay cho tên cột.*

#### Câu dẫn đề xuất

**Ba hệ có kiến trúc khác nhau, nên phép so sánh cần một kịch bản mua hàng chung.**

TPC-C là bộ kiểm thử mô phỏng các giao dịch xử lý đơn hàng. Trong kịch bản tùy biến này, một nửa yêu cầu là đặt đơn, một nửa là thanh toán. Khách chọn hàng từ mua đều đến cùng mua một món.

Bảng dưới chỉ ra hai điểm có thể gây nghẽn. Cùng mua một món tại một kho thì các đơn cùng sửa một dòng tồn kho.

Ngay cả khi mua khác mặt hàng, các đơn trong cùng khu vực của một kho vẫn lấy mã từ chung một bộ đếm.

### Slide 7. Hạ tầng thực nghiệm và quy trình đo

**03:10–03:50 (40 giây)** · Mục 2.1.3 và 2.1.4

*Chỉ máy tạo tải bên trái, rồi đến cụm TiDB và dòng thời gian đo.*

#### Câu dẫn đề xuất

**Kịch bản đã giống nhau. Bước tiếp theo là đưa ba hệ về cùng mức tài nguyên.**

Máy tạo tải chạy riêng trên AWS. Với TiDB, tổng tài nguyên chia cho máy xử lý truy vấn, máy điều phối và các máy lưu trữ.

Sau khi khôi phục dữ liệu, mỗi lượt chạy khởi động 30 giây rồi đo 60 giây. TPS là số giao dịch thành công mỗi giây. Số đơn mua thành công được đếm riêng.

### Slide 8. Ba luật tồn kho kiểm định tính đúng đắn

**03:50–04:30 (40 giây)** · Mục 2.1.2 và 2.7.3

*Đếm lần lượt ba luật. Sau đó chỉ số lượt không đạt ở góc trái.*

#### Câu dẫn đề xuất

**Có một điều cần kiểm tra trước khi so tốc độ. Đơn đã chốt có khớp với số hàng đã trừ không?**

Có ba luật kiểm tra. Một, tồn kho không được âm. Hai, bán đi bao nhiêu thì kho phải giảm đúng bấy nhiêu. Ba, gửi lại cùng yêu cầu không được tạo thêm đơn.

Trong 839 lượt trên AWS, cả 14 lượt vi phạm đều dùng cách đọc số lượng trước rồi ghi đè kết quả sau.

### Slide 9. Chẩn đoán nghẽn khi cùng mua một mặt hàng

**04:30–05:25 (55 giây)** · Mục 2.2

*So cụm cột đầu với cụm cuối. Dừng ở ô màu xanh bên phải để người nghe nhìn thấy mức giảm số đơn.*

#### Câu dẫn đề xuất

**Trở lại câu hỏi đầu tiên. Khi mọi người cùng mua một món, giao dịch phải chờ ở đâu?**

Biểu đồ bên trái cho thấy cả ba hệ đều chậm đi khi chuyển từ mua đều sang cùng mua một món. Trên MySQL, thời gian chờ khóa dòng chiếm tới 97% tổng thời gian của máy khách.

Bảng bên phải cho thấy một kết quả dễ gây nhầm. Khi tăng từ 64 lên 256 khách trên MongoDB, TPS tăng nhưng số đơn mua thành công lại giảm 7,9%.

TPS tính cả thanh toán. Vì thế, muốn biết cửa hàng bán được nhiều hơn hay không, cần xem thêm cột số đơn.

### Slide 10. Đọc rồi ghi đè và nguy cơ mất cập nhật

**05:25–06:15 (50 giây)** · Mục 2.3.1

*Chỉ sơ đồ trước, rồi nhìn cột tồn cuối và cột vượt tồn.*

#### Câu dẫn đề xuất

**Để thấy vì sao phải đối chiếu sổ đơn với kho, hãy xét một ví dụ nhỏ.**

Kho còn 5 chiếc. Hai khách cùng đặt, mỗi người mua 4 chiếc. Cả hai đều đọc thấy còn 5, cùng trừ đi 4 rồi ghi số 1 vào kho.

Sổ đơn ghi đã bán 8 chiếc, trong khi kho chỉ giảm 4. Đây là hiện tượng mất cập nhật.

Trong bảng, cả ba hệ đều báo tồn cuối bằng 0. Chỉ nhìn cột này sẽ bỏ sót lỗi. Cách sửa là kiểm tra đủ hàng và trừ kho trong cùng một lệnh.

### Slide 11. Kiểm chứng tính đúng đắn khi ứng dụng gặp sự cố

**06:15–06:55 (40 giây)** · Mục 2.3.2

*Dừng một nhịp ở ô ứng dụng dừng. Chỉ mã yêu cầu của khách và hai ô ghi trùng ở hàng cuối.*

#### Câu dẫn đề xuất

**Ngay cả khi đã trừ kho đúng, khách vẫn có thể nhận hai đơn cho cùng một lần mua.**

Cơ sở dữ liệu đã lưu đơn, nhưng ứng dụng dừng trước khi báo thành công. Khách chưa thấy kết quả nên gửi lại yêu cầu.

Nếu dùng lại cùng mã yêu cầu, hệ thống tìm được đơn đã lưu. Trong thử nghiệm trên TiDB, khi bỏ bước kiểm tra mã, hệ thống ghi thừa 51 đơn và 56 lần thanh toán.

### Slide 12. Hiệu quả của kỹ thuật chia slot tồn kho

**06:55–07:50 (55 giây)** · Mục 2.4.1

*Giải thích hình chia hàng bên phải trước. Chuyển sang biểu đồ bên trái khi nói về kết quả thực nghiệm.*

#### Câu dẫn đề xuất

**Để giảm thời gian chờ khi trừ kho, có thể chia nhỏ dòng tồn kho.**

Ở hình bên phải, 100 chiếc được chia thành 4 dòng, mỗi dòng giữ 25 chiếc. Mỗi dòng như vậy gọi là một slot.

Khách A và khách B chọn hai slot khác nhau nên có thể mua cùng lúc. Mỗi người mua một chiếc thì tổng còn 98 chiếc.

Biểu đồ bên trái là kết quả khi còn nhiều hàng. Với 27 slot và cấp mã theo lô, số đơn thành công gấp 6,4 đến 8,5 lần so với cách lưu trên một dòng.

### Slide 13. Cấp mã đơn theo lô và các kỹ thuật giảm nghẽn

**07:50–09:00 (70 giây)** · Mục 2.4.2 đến 2.4.4 và 2.3.3

*Dành nửa đầu cho bảng cấp mã. Ở bảng dưới, mỗi hàng chỉ cần một nhận xét.*

#### Câu dẫn đề xuất

**Khi đã có thể trừ kho song song, các đơn vẫn phải dùng chung bộ đếm mã.**

Để bớt số lần cập nhật bộ đếm, ứng dụng lấy trước một lô 50 mã rồi dùng dần.

Ở bảng trên, khi chỉ có 1 slot, cấp mã theo lô còn làm tốc độ giảm nhẹ. Các giao dịch vẫn chờ nhau để trừ kho. Khi đã chia thành 9 slot, cấp mã theo lô giúp TPS tăng thêm 22,8%.

Bảng dưới là các phép thử riêng. Trên MySQL, ngưỡng điều tiết quá thấp khiến nhiều yêu cầu bị từ chối. Gom các lệnh vào thủ tục lưu sẵn giúp chốt được nhiều đơn hơn.

Cấu hình MongoDB nhúng chạy nhanh hơn nhưng cũng bỏ giao dịch nhiều tài liệu. Nếu ứng dụng dừng giữa chừng, kho có thể đã giảm mà đơn chưa được ghi.

### Slide 14. Số nút TiKV và thiết kế tồn kho

**09:00–09:55 (55 giây)** · Mục 2.5.1

*So hai cặp cột bên trái, rồi hai cặp bên phải. Tránh so hai đầu biểu đồ để kết luận riêng về thêm máy.*

#### Câu dẫn đề xuất

**Vừa rồi là thay đổi cách lưu dữ liệu. Bây giờ hãy xem tác dụng của việc thêm máy cho TiDB.**

Mỗi màu trên biểu đồ là một lần dựng cụm. Hai cặp cột bên trái vẫn dùng một dòng tồn kho. Khi tăng từ 1 lên 3 máy TiKV, tốc độ chỉ tăng nhẹ.

Ở hai cặp cột bên phải, cả hai cấu hình đều dùng 27 slot. Lúc này thêm máy giúp TPS đạt từ 2,51 đến 2,64 lần mức ban đầu.

Nếu so cặp đầu với cặp cuối, mức tăng lớn hơn vì đã thay đổi cả số máy và cách lưu tồn.

### Slide 15. Đổi lược đồ khi đang bán hàng

**09:55–10:40 (45 giây)** · Mục 2.6

*Đọc theo thứ tự các hàng và kết thúc bằng quy trình phía dưới.*

#### Câu dẫn đề xuất

**Câu hỏi cuối cùng liên quan đến việc đổi lược đồ trong lúc bán hàng.**

Ví dụ ở đây là bổ sung thông tin giảm giá. Có thể cập nhật liên tục đến khi xong, chia thành từng lô có khoảng nghỉ, hoặc chờ lúc khách mở đơn cũ mới cập nhật.

Trong phép thử này, chuyển theo lô giữ được tốc độ cao nhất. Quy trình phía dưới bắt đầu bằng giới hạn chờ khóa, rồi thêm cột, chuyển từng lô và đối soát.

### Slide 16. Khuyến nghị triển khai và giới hạn nghiên cứu

**10:40–11:20 (40 giây)** · Mục 2.5.2, 2.5.3 và 2.7.2 đến 2.7.3

*Chỉ dãy số ở hàng giữa, ngừng một nhịp để người nghe tự cộng.*

#### Câu dẫn đề xuất

**Trước khi áp dụng các kết quả này, cần chú ý đến lượng hàng còn trong kho.**

Khi còn nhiều hàng, chia slot và cấp mã theo lô giúp chốt thêm đơn. Nhưng ở hàng giữa, các slot chỉ còn 2, 1 và 1 chiếc. Tổng còn 4, khách mua 3 vẫn bị từ chối vì từng slot đều thiếu.

Vì vậy cần đếm cả số lần từ chối nhầm. Với đơn lấy từ nhiều kho, chi phí liên vùng vẫn chưa được tách riêng.

### Slide 17. Đóng góp và liên hệ thực tiễn

**11:20–12:00 (40 giây)** · Mục 2.7.4 và Kết luận

*Nêu đóng góp trước, sau đó đi lần lượt qua ba ví dụ.*

#### Câu dẫn đề xuất

**Các kết quả này cũng có thể đối chiếu với thực tế.**

Đề tài cung cấp bộ sinh tải, chương trình kiểm tra ba luật tồn kho và kịch bản tái hiện lỗi trùng đơn.

Shopify tách hàng thành nhiều dòng. Shopee dùng TiDB để mở rộng lưu trữ. Với kiến trúc của Alibaba Cloud, cần kiểm tra lại nếu xảy ra lỗi giữa lúc trừ kho và ghi đơn.

Các phép đo ở đây chạy trên hệ thống thử nghiệm riêng.

### Slide 18. Tổng hợp kết quả theo câu hỏi nghiên cứu

**12:00–12:50 (50 giây)** · Mục 2.7.1

*Chỉ lần lượt bốn hàng. Nói câu trả lời, không cần đọc lại từng câu hỏi hay toàn bộ số liệu.*

#### Câu dẫn đề xuất

**Xin trở lại bốn câu hỏi ở đầu bài.**

Một, các giao dịch cùng sửa một dòng tồn kho nên phải chờ nhau.

Hai, khi còn nhiều hàng, chia slot và cấp mã theo lô giúp chốt thêm đơn. Cần kiểm tra và trừ kho cùng lúc, đồng thời dùng mã yêu cầu để tránh trùng đơn.

Ba, thêm máy có lợi hơn khi tải ghi phân tán, còn tăng số bản sao làm giảm tốc độ ghi.

Bốn, chuyển đơn cũ theo lô giữ được tốc độ cao nhất trong phép thử này.

### Slide 19. Cảm ơn cô và các bạn!

**12:50–13:00 (10 giây)** · Kết luận

*Dừng ở trang cảm ơn. Mở phần phản biện theo câu hỏi của giảng viên.*

#### Câu dẫn đề xuất

**Cảm ơn cô và các bạn!**

Xin mời cô và các bạn đặt câu hỏi.

## Phản biện ngoài 13 phút

Chọn slide theo câu hỏi của giảng viên. Slide 21 có hai phần trả lời độc lập.

### Slide 20. Kiểm chứng bán vượt tồn kho khi đọc rồi ghi đè

**NHÓM 11** · Mục 2.3.1

*Chỉ hai cột đã bán và vượt tồn. Đơn vị ở đây là sản phẩm.*

#### Câu dẫn đề xuất

**Điểm cần phân biệt ở đây là tồn kho không âm và bán đúng số hàng đang có.**

Ví dụ trên MySQL, ban đầu có 1.000 sản phẩm nhưng các đơn đã chốt ghi nhận 7.629 sản phẩm. Như vậy đã bán vượt 6.629 sản phẩm.

Ở TiDB, lần ghi sau có thể ghi đè bằng kết quả tính từ dữ liệu cũ. MongoDB có thể hủy giao dịch xung đột để ứng dụng đọc lại. Kết luận này chỉ áp dụng cho cách ghi và cấu hình trong bảng.

### Slide 21. Ngưỡng điều tiết và hiệu quả thêm TiKV

**NHÓM 18** · Mục 2.4.3 và 2.5.1

*Dùng bảng trái cho câu về điều tiết, bảng phải cho câu về thêm máy.*

#### Câu dẫn đề xuất

**Có hai phép so sánh riêng ở đây, một về ngưỡng điều tiết và một về số máy lưu trữ.**

**Điều tiết trên MySQL**

Ở bảng bên trái, p99 là mốc thời gian mà 99% yêu cầu đã hoàn thành. Khi chưa điều tiết, p99 đã là 1.736 ms. Ngưỡng 500 ms khiến bộ điều tiết giảm tải quá sớm. Nâng lên 2.000 ms chỉ đưa TPS về gần mức ban đầu.

**Thêm máy lưu trữ cho TiDB**

Ở bảng bên phải, muốn đo riêng lợi ích thêm máy thì phải giữ nguyên cách lưu tồn. Mức 3,44 đến 3,80 lần gộp cả chia slot lẫn thêm máy. Khi cùng dùng 27 slot, mức tăng do thêm máy là 2,51 đến 2,64 lần.

### Slide 22. Giới hạn của chia slot khi gần hết hàng

**NHÓM 1** · Mục 2.4.1 và 2.7.3

*Đối chiếu cột khởi động với cột đo chính.*

#### Câu dẫn đề xuất

**Điểm quan trọng là lúc bắt đầu đo chính thức, kho đã hết hàng.**

Vì vậy, trong suốt 60 giây đo chính, số đơn mua thành công bằng 0.

Khi kho cạn, một yêu cầu có thể phải dò cả 9 slot mới bị từ chối. Với cách trừ có điều kiện trên một dòng, chỉ cần kiểm tra dòng đó. Bảng cũng ghi nhận nhiều lần khóa chéo. Muốn kết luận nguyên nhân cụ thể thì cần xem thêm nhật ký khóa.

Vì vậy, để đánh giá lúc gần hết hàng, cần theo dõi ngay từ đơn đầu tiên.

### Slide 23. Phân mảnh tồn kho và nguy cơ từ chối nhầm

**NHÓM 19** · Mục 2.4.1 và 2.7.3

*Giải thích ví dụ ở cuối trước, sau đó mới đọc hàng cuối của bảng.*

#### Câu dẫn đề xuất

**Cần phân biệt lượng hàng có thể bị kẹt theo lý thuyết với lượng hàng thực sự còn khi khách bị từ chối.**

Ví dụ, các slot còn 2, 1 và 1 chiếc. Tổng còn 4, nhưng không slot nào đủ cho khách mua 3. Khách mua 1 chiếc vẫn có thể mua được.

Các con số trong bảng là giới hạn lý thuyết. Nếu khách cần 10 chiếc mà không slot nào đủ thì mỗi slot còn nhiều nhất 9 chiếc. Với 27 slot, tổng tối đa là 243 chiếc.

Muốn biết số hàng thực sự còn khi đơn bị từ chối, cần ghi lại số dư từng slot ngay lúc đó.
