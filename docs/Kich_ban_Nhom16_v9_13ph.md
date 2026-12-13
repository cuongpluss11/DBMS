# Flash-sale trên MySQL, MongoDB và TiDB · Kịch bản v9

**19 slide chính · 13 phút · 4 slide phản biện ngoài giờ trình bày**

Bắt đầu mỗi slide bằng câu in đậm ở mục **Câu dẫn đề xuất**, sau đó nói tiếp các đoạn bên dưới. Câu dẫn đã nằm trong thời lượng của từng slide. Chữ nghiêng là gợi ý thao tác khi trình bày. Tên mục báo cáo dùng để tra cứu khi tập.

## Mốc tập nói

| Thời điểm | Vừa hoàn thành | Chuyển sang |
| --- | --- | --- |
| 01:50 | Bốn câu hỏi nghiên cứu | So sánh kiến trúc |
| 04:30 | Ba luật tồn kho | Chẩn đoán nghẽn |
| 06:55 | Kiểm chứng khi ứng dụng gặp sự cố | Chia slot và cấp mã theo lô |
| 10:05 | Thêm TiKV và chi phí sao chép | Đổi lược đồ |
| 12:15 | Đóng góp và liên hệ thực tiễn | Tổng kết bốn câu hỏi |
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

**00:35–01:20 (45 giây)** · Mở đầu

*Chỉ vào hình 11/11 rồi đi qua ba vấn đề. Dừng ở dòng cuối để giới thiệu ba hệ quản trị.*

#### Câu dẫn đề xuất

**Hãy hình dung thời điểm 0 giờ ngày 11/11.**

Hàng nghìn khách cùng bấm mua một món hàng có số lượng giới hạn.

Cửa hàng phải xử lý ba việc. Trước hết, nhiều đơn cùng trừ kho nên có thể phải chờ nhau. Tiếp theo, dù ứng dụng gặp sự cố, cửa hàng vẫn không được bán vượt kho hay tạo đơn trùng.

Cuối cùng, cửa hàng vẫn phải nhận đơn khi thêm máy, tăng số bản sao hoặc đổi cấu trúc bảng.

Ba hệ MySQL, MongoDB và TiDB xử lý những việc này theo các cách khác nhau.

### Slide 4. Mục tiêu và câu hỏi nghiên cứu

**01:20–01:50 (30 giây)** · Phần 2, mục tiêu nghiên cứu

*Ở hai hàng cuối, tách việc mở rộng hệ thống khỏi việc đổi lược đồ.*

#### Câu dẫn đề xuất

**Ba vấn đề vừa nêu dẫn đến bốn câu hỏi nghiên cứu.**

Vì sao hệ thống chậm khi khách cùng mua một món? Làm sao chốt thêm đơn mà vẫn trừ đúng hàng?

Riêng phần vận hành có hai câu hỏi. Thêm máy và bản sao ảnh hưởng thế nào đến tốc độ ghi? Khi đổi lược đồ, cách nào ít làm gián đoạn việc bán hàng nhất?

### Slide 5. So sánh kiến trúc MySQL, MongoDB và TiDB

**01:50–02:20 (30 giây)** · Mục 1.5

*Chỉ hàng cuối, đi lần lượt từ MySQL sang MongoDB và TiDB.*

#### Câu dẫn đề xuất

**Ba hệ này khác nhau ở cách xử lý các giao dịch ghi đồng thời.**

Ở hàng cuối, với MySQL, các giao dịch cùng sửa một dòng có thể phải chờ khóa.

Với MongoDB, xung đột ghi có thể khiến giao dịch phải chạy lại. Còn TiDB lưu dữ liệu trên nhiều máy, nên cần xem tải ghi có phân bố đều hay không.

### Slide 6. Thiết kế tải giao dịch tùy biến từ TPC-C

**02:20–03:15 (55 giây)** · Mục 2.1.1

*Đi theo sơ đồ phía trên rồi chỉ hai dòng của bảng. Có thể đọc “số lượng còn lại” và “bộ đếm mã đơn” thay cho tên cột.*

#### Câu dẫn đề xuất

**Ba hệ có kiến trúc khác nhau, nên phép so sánh cần một kịch bản mua hàng chung.**

TPC-C là bộ kiểm thử mô phỏng các giao dịch xử lý đơn hàng. Trong kịch bản tùy biến này, một nửa yêu cầu là đặt đơn, một nửa là thanh toán. Khách chọn hàng từ mua đều đến cùng mua một món.

Bảng dưới chỉ ra hai điểm có thể gây nghẽn. Cùng mua một món tại một kho thì các đơn cùng sửa một dòng tồn kho.

Ngay cả khi mua khác mặt hàng, các đơn trong cùng khu vực của một kho vẫn lấy mã từ chung một bộ đếm.

### Slide 7. Hạ tầng thực nghiệm và quy trình đo

**03:15–03:55 (40 giây)** · Mục 2.1.3 và 2.1.4

*Chỉ vào tổng bộ nhớ đệm. Với TiDB, bộ nhớ đệm được chia đều cho ba máy TiKV.*

#### Câu dẫn đề xuất

**Để so sánh công bằng, ba hệ có cùng tổng tài nguyên và cùng yêu cầu về độ bền dữ liệu.**

Máy tạo tải chạy riêng. Mỗi hệ có tổng cộng 3 GiB bộ nhớ đệm và phải ghi nhật ký xuống đĩa trước khi báo thành công.

Sau khi khôi phục dữ liệu, mỗi lượt khởi động 30 giây rồi đo 60 giây. TPS tính mọi giao dịch thành công trong một giây. Số đơn mua được đếm riêng.

### Slide 8. Ba luật tồn kho kiểm định tính đúng đắn

**03:55–04:30 (35 giây)** · Mục 2.1.2 và 2.7.3

*Đếm lần lượt ba luật. Sau đó chỉ số lượt không đạt ở góc trái.*

#### Câu dẫn đề xuất

**Có một điều cần kiểm tra trước khi so tốc độ. Đơn đã chốt có khớp với số hàng đã trừ không?**

Có ba luật kiểm tra. Một, tồn kho không được âm. Hai, bán đi bao nhiêu thì kho phải giảm đúng bấy nhiêu. Ba, gửi lại cùng yêu cầu không được tạo thêm đơn.

Trong 839 lượt trên AWS, cả 14 lượt vi phạm đều dùng cách đọc số lượng trước rồi ghi đè kết quả sau.

### Slide 9. Chẩn đoán nghẽn khi cùng mua một mặt hàng

**04:30–05:30 (60 giây)** · Mục 2.2

*So hai đầu biểu đồ, chỉ từng cột cơ chế bên dưới và kết thúc ở ô số đơn giảm trong bảng.*

#### Câu dẫn đề xuất

**Trở lại câu hỏi đầu tiên. Khi mọi người cùng mua một món, hệ thống chậm ở đâu?**

Ở biểu đồ bên trái, cả ba hệ đều giảm tốc độ. Nhưng cách chúng xử lý tranh chấp lại khác nhau.

Trên MySQL, máy khách dành 97% thời gian để chờ khóa dòng. MongoDB gặp xung đột ghi nên nhiều giao dịch phải chạy lại. TiDB dùng khóa bi quan. Việc giao dịch chờ ở một vùng dữ liệu là giả thuyết, chưa đo trực tiếp.

Bảng bên phải cho thấy trên MongoDB, khi tăng từ 64 lên 256 khách, TPS tăng nhưng số đơn lại giảm 7,9%. Lý do là TPS còn tính cả thanh toán.

### Slide 10. Đọc rồi ghi đè và nguy cơ mất cập nhật

**05:30–06:15 (45 giây)** · Mục 2.3.1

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

### Slide 13. Cấp mã theo lô và điều tiết giao dịch

**07:50–09:00 (70 giây)** · Mục 2.4.2 đến 2.4.4 và 2.3.3

*Đọc kết quả cùng mua một món trước khi chuyển sang tải lệch. p99 là mốc thời gian mà 99% yêu cầu đã hoàn thành.*

#### Câu dẫn đề xuất

**Khi đã chia nhỏ tồn kho, bộ đếm mã đơn vẫn có thể khiến giao dịch phải chờ.**

Ứng dụng có thể lấy trước 50 mã rồi dùng dần. Nhìn bảng trên, khi chỉ có 1 slot trên MySQL, cách này không giúp tăng tốc.

Với 9 slot, cấp mã theo lô giúp cả ba hệ xử lý nhanh hơn. MongoDB tăng 51% khi cùng mua một món. Riêng mức tăng 150% của TiDB đến từ kịch bản mua lệch.

Bảng dưới cho thấy điều tiết cũng tùy từng hệ. Trên MongoDB, độ trễ p99 giảm từ 327 xuống 67 mili giây. Trên MySQL, ngưỡng quá thấp lại khiến nhiều yêu cầu bị từ chối.

Thủ tục lưu sẵn giúp MySQL chốt thêm đơn. Còn MongoDB nhúng chạy nhanh hơn, nhưng bỏ giao dịch nhiều tài liệu có thể làm lệch kho khi gặp sự cố.

### Slide 14. Mở rộng TiKV và chi phí sao chép trên TiDB

**09:00–10:05 (65 giây)** · Mục 2.5.1 và 2.5.3

*So từng cặp cột cùng cách lưu tồn. Chỉ vào phần sao chép ở dưới bên phải khi nói hai câu cuối.*

#### Câu dẫn đề xuất

**Trên TiDB, thêm máy lưu trữ và thêm bản sao là hai thay đổi khác nhau.**

Mỗi màu trong biểu đồ là một lần dựng cụm. Hai cặp cột bên trái cho thấy khi các đơn vẫn tranh một dòng tồn kho, thêm máy chỉ giúp tăng tốc nhẹ.

Ở hai cặp cột bên phải, cả hai cấu hình đều dùng 27 slot. Khi tải ghi đã phân tán, tăng từ 1 lên 3 máy giúp TPS đạt từ 2,51 đến 2,64 lần mức ban đầu.

Trong phép thử riêng, tăng từ 1 lên 3 bản sao làm TPS giảm 25 đến 47%. Mỗi máy TiKV chỉ có 2 CPU ảo và phải xử lý thêm việc đồng bộ bản sao.

### Slide 15. Đổi lược đồ khi đang bán hàng

**10:05–11:00 (55 giây)** · Mục 2.6

*Chỉ hai thanh 57 và 2 giây trên biểu đồ. Sau đó chuyển sang bảng ba chiến lược và quy trình bên dưới.*

#### Câu dẫn đề xuất

**Cửa hàng muốn thêm thông tin giảm giá cho đơn cũ trong khi khách vẫn đặt hàng.**

Trên MySQL, một giao dịch đọc giữ mở 60 giây khiến lệnh thêm cột làm hệ thống ngừng xử lý trong 57 giây. Giới hạn chờ khóa ở 3 giây rồi thử lại giúp rút khoảng dừng còn 2 giây.

Sau khi thêm cột, có ba cách cập nhật đơn cũ. Cập nhật liên tục làm tốc độ giảm mạnh. Chờ đến khi khách mở đơn mới cập nhật thì lần đọc đó chậm hơn.

Trong phép thử này, cập nhật từng lô 1.000 dòng giữ được tốc độ cao nhất. Cuối cùng cần đối soát dữ liệu.

### Slide 16. Khuyến nghị triển khai và giới hạn nghiên cứu

**11:00–11:35 (35 giây)** · Mục 2.5.2, 2.5.3 và 2.7.2 đến 2.7.3

*Chỉ dãy số ở hàng giữa, ngừng một nhịp để người nghe tự cộng.*

#### Câu dẫn đề xuất

**Khuyến nghị còn phụ thuộc vào lượng hàng còn lại.**

Khi còn nhiều hàng, chia slot và cấp mã theo lô giúp chốt thêm đơn. Nhưng nếu các slot còn 2, 1 và 1 chiếc, khách mua 3 vẫn bị từ chối dù tổng còn 4.

Cần đếm cả những lần từ chối nhầm. Với đơn nhiều kho, chi phí liên vùng vẫn chưa được tách riêng.

### Slide 17. Đóng góp và liên hệ thực tiễn

**11:35–12:15 (40 giây)** · Mục 2.7.4 và Kết luận

*Nêu đóng góp trước, sau đó đi lần lượt qua ba ví dụ.*

#### Câu dẫn đề xuất

**Các kết quả này cũng có thể đối chiếu với thực tế.**

Đề tài cung cấp bộ sinh tải, chương trình kiểm tra ba luật tồn kho và kịch bản tái hiện lỗi trùng đơn.

Shopify tách hàng thành nhiều dòng. Shopee dùng TiDB để mở rộng lưu trữ. Với kiến trúc của Alibaba Cloud, cần kiểm tra lại nếu xảy ra lỗi giữa lúc trừ kho và ghi đơn.

Các phép đo ở đây chạy trên hệ thống thử nghiệm riêng.

### Slide 18. Tổng hợp kết quả theo câu hỏi nghiên cứu

**12:15–12:50 (35 giây)** · Mục 2.7.1

*Chỉ lần lượt bốn hàng. Nói câu trả lời, không cần đọc lại từng câu hỏi hay toàn bộ số liệu.*

#### Câu dẫn đề xuất

**Xin trở lại bốn câu hỏi ở đầu bài.**

Một, các đơn cùng trừ kho có thể phải chờ nhau.

Hai, chia tồn và cấp mã theo lô giúp chốt thêm đơn khi hàng còn nhiều.

Ba, thêm máy có lợi khi tải ghi phân tán. Thêm bản sao lại tốn chi phí đồng bộ.

Bốn, chuyển đơn cũ theo lô giữ tốc độ cao nhất trong phép thử này.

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
