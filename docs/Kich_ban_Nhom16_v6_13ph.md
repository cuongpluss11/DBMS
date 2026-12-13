# Kịch bản thuyết trình Flash-sale · Bản v6

**Thời lượng dự kiến 13 phút.** Phần trình bày gồm 18 slide với 12 phút 40 giây lời thoại và 20 giây dự phòng cho chuyển trang, đổi người nói hoặc ngắt nhịp. Bốn slide phản biện nằm ngoài thời lượng này. Chữ nghiêng là chỉ dẫn khi trình bày.

## Mốc tập nói

| Mốc kết thúc | Nội dung vừa trình bày |
| --- | --- |
| 01:45 | Bài toán 11/11 và mục tiêu nghiên cứu |
| 04:30 | Ba hệ quản trị, bộ thử, hạ tầng và ba luật tồn kho |
| 07:00 | Chẩn đoán nghẽn, mất cập nhật và trùng đơn |
| 10:30 | Chia tồn kho, cấp mã theo lô và mở rộng TiDB |
| 12:40 | Đổi lược đồ, khuyến nghị, liên hệ thực tế và cảm ơn |

Khi tập, bấm giờ ngay từ lời chào. Nếu đến slide 14 muộn hơn dự kiến, chỉ cần nói rằng các vùng dữ liệu phân bố gần đều trên ba máy. Giữ phần so sánh hiệu quả thêm máy ở hai cách lưu tồn.

## Lời thoại chính

### Slide 1. Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB

**00:00–00:20 (20 giây)**

*Nhìn người nghe. Nhấn vào hai tiêu chí, số đơn thành công và độ chính xác của tồn kho.*

Kính thưa cô và các bạn, bài trình bày hôm nay phân tích hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB. Mục tiêu là chốt được nhiều đơn hơn mà vẫn trừ đúng hàng và tránh ghi trùng đơn.

### Slide 2. Nội dung trình bày

**00:20–00:35 (15 giây)**

*Lướt qua năm mục theo thứ tự.*

Bài trình bày bắt đầu từ tình huống mở bán, sau đó giới thiệu cách đo, phân tích nguyên nhân gây nghẽn, đánh giá các giải pháp và nêu điều kiện áp dụng.

### Slide 3. Bài toán Flash-sale lúc 0 giờ ngày 11/11

**00:35–01:15 (40 giây)**

*Chỉ vào hình SALE 11/11, sau đó chỉ lần lượt vào stock.s_quantity và district.d_next_o_id. Giá trị cấp cho đơn hiện tại là orders.o_id.*

Đúng không giờ ngày mười một tháng mười một, hàng nghìn người cùng bấm mua một mặt hàng chỉ còn một trăm chiếc. Hệ thống phải phản hồi nhanh, tránh bán vượt kho và tránh tạo đơn trùng.

Hai thao tác có thể gây nghẽn. Thứ nhất, các đơn cùng mua một mặt hàng tại một kho phải trừ trên cùng dòng tồn kho. Thứ hai, ngay cả khi mua khác mặt hàng, các đơn cùng khu vực vẫn phải lần lượt lấy mã từ một bộ đếm chung.

### Slide 4. Mục tiêu và phạm vi nghiên cứu

**01:15–01:45 (30 giây)**

*Nhấn mạnh điều kiện một đơn được tính là thành công.*

Để đánh giá một cách xử lý đơn hàng, trước hết cần biết có bao nhiêu đơn thành công và lượng hàng đã trừ có khớp hay không. Bốn nội dung nghiên cứu gồm xác định điểm nghẽn, kiểm tra tính đúng khi xảy ra lỗi, đo riêng tác động của từng giải pháp và thử thay đổi lược đồ trong lúc bán.

### Slide 5. So sánh kiến trúc của ba hệ quản trị

**01:45–02:25 (40 giây)**

*Theo hàng cuối của bảng, nối từng hệ với loại nghẽn cần quan sát.*

Ba hệ đại diện cho ba cách xử lý cùng một vấn đề. Với MySQL, InnoDB dùng khóa để kiểm soát các lần ghi trên cùng dòng. Đại lượng cần đo là thời gian chờ khóa. MongoDB lưu dữ liệu dưới dạng tài liệu. Khi hai giao dịch cùng sửa một tài liệu, một bên có thể phải hủy và làm lại. TiDB phân phối dữ liệu qua nhiều máy lưu trữ gọi là TiKV. Phép thử ở đây đo hiệu quả thêm máy khi tải ghi tập trung.

### Slide 6. Bộ benchmark Flash-sale tùy biến từ TPC-C

**02:25–03:10 (45 giây)**

*Đi theo sơ đồ từ trái sang phải. TPC-C được tùy biến cho tình huống Flash-sale.*

Bộ thử dựa trên mô hình xử lý đơn hàng TPC-C, giữ chín bảng logic nhưng tắt tự động bù hàng để quan sát lúc kho cạn. Bộ sinh tải viết bằng Python tạo một nửa yêu cầu đặt đơn và một nửa yêu cầu thanh toán. Phân phối Zipf giúp tăng dần tỷ lệ khách chọn các mặt hàng phổ biến. Ở mức tập trung cao nhất, tất cả cùng mua một món. Ba bộ kết nối thực hiện cùng nghiệp vụ trên từng hệ. Sau mỗi lượt, chương trình tự đối chiếu đơn với kho.

### Slide 7. Hạ tầng AWS và quy trình đo

**03:10–03:50 (40 giây)**

*Chỉ vào máy tạo tải riêng và cụm TiDB. Đọc rõ thời lượng khởi động và đo chính.*

Máy tạo tải chạy riêng để tránh dùng chung tài nguyên với cơ sở dữ liệu. Trong phép so sánh chính, mỗi hệ có cùng tổng số CPU và dung lượng bộ nhớ. Với TiDB, tài nguyên chia cho máy xử lý truy vấn, máy điều phối và ba máy lưu trữ. Mỗi lượt khôi phục dữ liệu, khởi động ba mươi giây rồi đo một phút. Hai chỉ số chính là số giao dịch thành công mỗi giây, gọi là TPS, và số đơn mua thành công.

### Slide 8. Ba luật tồn kho và kết quả kiểm định

**03:50–04:30 (40 giây)**

*Đếm ba luật theo thứ tự. Dừng một nhịp ở luật khớp sổ.*

Có 839 lượt chạy trên AWS và 159 lượt thử sơ bộ về đổi lược đồ trên Docker. Mỗi lượt AWS phải qua ba luật. Một, tồn kho không âm. Hai, lượng hàng giảm phải bằng tổng số lượng trên các đơn đã chốt. Ba, gửi lại cùng yêu cầu không được tạo đơn thứ hai. Cả 14 lượt sai đều dùng cách đọc rồi ghi đè. Chương trình cũng đối chiếu 285 ô số liệu trong báo cáo với dữ liệu gốc và không phát hiện sai lệch.

### Slide 9. MongoDB tăng TPS nhưng chốt ít đơn hơn

**04:30–05:25 (55 giây)**

*Chỉ hai đầu biểu đồ trước, rồi chỉ vào hai tỷ lệ trái chiều trong bảng.*

Đọc biểu đồ bên trái từ tải đều đến lúc cùng mua một món. Với sáu mươi tư khách, cả ba hệ chỉ còn khoảng một phần ba tốc độ ban đầu. Trên MySQL, chờ khóa dòng chiếm tới chín mươi bảy phần trăm tổng thời gian của các máy khách. Bảng bên phải cho thấy một điều dễ bỏ qua. Khi tăng số khách trên MongoDB lên hai trăm năm mươi sáu, TPS tăng hơn bảy mươi phần trăm, nhưng số đơn mua thành công lại giảm gần tám phần trăm. Lý do là TPS còn tính cả thanh toán, trong khi đơn mua dễ bị hủy do xung đột ghi.

### Slide 10. Đọc rồi ghi đè làm mất cập nhật tồn kho

**05:25–06:15 (50 giây)**

*Minh họa phép tính 5 trừ 4 trước khi đọc hàng MySQL.*

Giả sử còn năm chiếc. Hai khách cùng đặt bốn chiếc và cùng đọc thấy năm. Mỗi bên tính năm trừ bốn bằng một rồi ghi một vào kho. Hai đơn đã bán tám chiếc nhưng kho chỉ giảm bốn. Đây là mất cập nhật. Trong thử nghiệm với một nghìn chiếc, MySQL ghi nhận bán hơn bảy nghìn sáu trăm chiếc, dù tồn cuối bằng không. Luật một vẫn đạt, nhưng luật hai phát hiện sai lệch. Để ngăn lỗi này, một lệnh duy nhất vừa kiểm tra đủ hàng vừa trừ trực tiếp trên số dư hiện tại. Nếu thiếu một món thì hủy cả đơn.

### Slide 11. Mã yêu cầu duy nhất ngăn tạo đơn trùng

**06:15–07:00 (45 giây)**

*Dừng một nhịp ở thời điểm ứng dụng tắt. Phân biệt mã yêu cầu gửi lại với mã đơn vừa cấp.*

Một lỗi khác xảy ra khi cơ sở dữ liệu đã chốt đơn nhưng khách chưa nhận được phản hồi. Phép thử kéo dài khoảng chờ này, dừng ứng dụng rồi gửi lại yêu cầu. Nếu khách gửi lại cùng mã, ứng dụng tìm được đơn đã chốt và trả kết quả cũ. Ở hai cấu hình có bảo vệ trên TiDB, không có đơn trùng. Khi bỏ bảo vệ, hệ thống ghi thừa năm mươi mốt đơn và năm mươi sáu thanh toán. Phép thử này chỉ dừng ứng dụng, máy chủ dữ liệu vẫn chạy.

### Slide 12. Chia tồn kho thành nhiều dòng để giảm chờ khóa

**07:00–08:00 (60 giây)**

*Dùng sơ đồ bốn slot để giải thích cơ chế trước khi đọc kết quả 27 slot.*

Trở lại dòng tồn kho lúc mở bán. Nếu cả hai khách cùng sửa số một trăm trên một dòng, một người phải chờ. Có thể tách một trăm chiếc thành bốn dòng, mỗi dòng hai mươi lăm chiếc. Mỗi dòng được gọi là một slot. Giao dịch bắt đầu ở một slot ngẫu nhiên. Hai người chọn hai slot khác nhau có thể mua song song. Biểu đồ bên trái là kết quả đo khi còn nhiều hàng. Với hai mươi bảy slot và cấp mã theo lô, số đơn thành công tăng từ sáu phẩy bốn đến tám phẩy năm lần so với một dòng. Để biết phần nào đến từ cấp mã, cần so sánh hai cách cấp mã ở cùng số slot.

### Slide 13. Sau khi chia tồn, bộ đếm mã đơn có thể gây nghẽn

**08:00–09:25 (85 giây)**

*Quay lại bộ đếm ở slide 3. Đọc bảng trên theo hàng, rồi dành khoảng 45 giây cho ba thử nghiệm bên dưới.*

Cấp mã theo lô nghĩa là lấy một lần năm mươi mã để dùng dần. Khi chỉ có một slot, cách này làm TPS của MySQL giảm từ 425 xuống 397. Dòng tồn kho vẫn khiến mọi người chờ. Với chín slot, cấp mã theo lô lại tăng tốc độ thêm hai mươi ba phần trăm. Lúc này, nhiều giao dịch có thể trừ kho song song nên việc chờ bộ đếm mã đơn mới bộc lộ rõ.

Ba thử nghiệm tiếp theo có các mốc so sánh riêng. Điều tiết thích ứng giảm số giao dịch chạy đồng thời khi phản hồi chậm. Trên MySQL, đặt ngưỡng nửa giây khiến hệ thống từ chối hơn nửa số yêu cầu ở mức tải 2.200 yêu cầu mỗi giây. Ở phép đo khác, gom lệnh vào thủ tục lưu sẵn trên máy chủ giúp số đơn tăng sáu mươi chín phần trăm. Cuối cùng, cấu hình MongoDB nhúng nhanh gần mười lần nhưng cũng bỏ giao dịch nhiều tài liệu. Nếu ứng dụng dừng sau khi trừ kho, đơn có thể chưa được ghi. Vì thế chưa thể quy toàn bộ mức tăng cho thao tác nhúng.

### Slide 14. TiDB tận dụng thêm máy khi tải ghi phân tán

**09:25–10:30 (65 giây)**

*So sánh trong từng cặp cấu hình có cùng cách lưu tồn. Sau đó mới so hai đầu biểu đồ.*

Phép đo mở rộng TiDB được lặp lại trên hai lần dựng cụm độc lập. Mỗi màu trong hình là một lần dựng. Trước hết, so hai cặp cột bên trái. Tăng từ một lên ba TiKV nhưng vẫn ghi vào một dòng chỉ giúp thông lượng tăng khoảng một phần tư. Máy mới khó chia sẻ việc khi giao dịch vẫn tranh cùng một khóa.

Với hai mươi bảy slot, các vùng dữ liệu, gọi là Region, phân bố gần đều trên ba máy. Số vùng đo được lần lượt là bốn mươi sáu, bốn mươi lăm và bốn mươi lăm. Lúc này, cùng phép tăng máy cho tốc độ hơn hai lần rưỡi. Mức tăng trên ba lần khi so hai đầu biểu đồ bao gồm cả đổi cách lưu tồn và thêm máy. Phải tách hai so sánh đó để đánh giá đúng hiệu quả phần cứng.

### Slide 15. Đổi lược đồ trong lúc cửa hàng vẫn nhận đơn

**10:30–11:10 (40 giây)**

*Nêu ba phương pháp, nhấn vào hàng tô xanh và đọc quy trình theo mũi tên.*

Cửa hàng cần thêm thông tin giảm giá vào gần ba triệu dòng đơn cũ trong lúc vẫn nhận đơn. Chuyển một lần dồn tải ghi vào một đợt. Chuyển khi đọc khiến khách mở đơn cũ phải chờ. Chuyển theo lô giữ TPS cao nhất trong phép thử sơ bộ trên Docker. Quy trình đề xuất là giới hạn thời gian chờ khóa, thêm cột trực tuyến, chuyển từng lô một nghìn dòng, nghỉ hai mươi mili giây rồi đối soát.

### Slide 16. Khuyến nghị theo trạng thái tồn kho và tải ghi

**11:10–11:45 (35 giây)**

*Đọc ví dụ 2, 1, 1. Nhấn mạnh tổng còn bốn chiếc, khách cần ba nhưng mỗi slot chỉ có tối đa hai.*

Khi hàng còn nhiều và nhu cầu tập trung, có thể thử chia slot và cấp mã theo lô. Gần hết hàng, ba slot còn hai, một và một chiếc vẫn có thể từ chối đơn mua ba. Cần đo số lần từ chối nhầm và thử gom nhiều slot. Với đơn lấy hàng từ một đến bốn kho, ba lần lặp chưa đủ để xác định riêng chi phí liên vùng.

### Slide 17. Đóng góp của đề tài và liên hệ thực tế

**11:45–12:25 (40 giây)**

*Nêu đóng góp của đề tài trước. Các ví dụ thương mại điện tử chỉ để đối chiếu kiến trúc.*

Đề tài đóng góp một bộ thử dùng chung cho ba hệ, chương trình kiểm tra ba luật tồn kho và kịch bản tái hiện lỗi trùng đơn. Có ba liên hệ thực tế. Shopify tách từng đơn vị hàng thành các dòng riêng, gần với ý tưởng giảm tranh chấp bằng slot. Shopee dùng TiDB để mở rộng lưu trữ. Kiến trúc Tair của Alibaba Cloud đưa đơn vào hàng đợi sau khi trừ tồn, nên cần đối chiếu hai bước nếu xảy ra lỗi.

### Slide 18. Cảm ơn cô và các bạn!

**12:25–12:40 (15 giây)**

*Chốt điều kiện còn nhiều hàng, cảm ơn và dừng tại đây. Chỉ mở phần sau khi có câu hỏi.*

Khi còn nhiều hàng, chia tồn và cấp mã theo lô giúp chốt số đơn gấp hơn sáu lần trong phép thử này. Xin cảm ơn cô và các bạn.

## Phản biện sau phần cảm ơn

Chọn slide tương ứng với câu hỏi. Trả lời kết quả chính trước, sau đó dùng bảng số liệu để giải thích khi cần.

### Slide 19. Tồn kho không âm vẫn có thể bán vượt

*NHÓM 11 · Phân biệt bán vượt kho và sai lệch sổ khi đọc rồi ghi đè.*

Có bán vượt trong hai lượt kiểm tồn nhỏ. Với 1.000 sản phẩm ban đầu và tồn cuối bằng 0, sổ đơn ghi nhận MySQL bán 7.629 sản phẩm, vượt 6.629, còn TiDB bán 7.586, vượt 6.586. Đây là số sản phẩm, không phải số đơn. Ở lượt tồn lớn, lệch sổ tự nó chưa chứng minh đã bán vượt tổng tồn.

Ví dụ, hai khách cùng đọc còn 5, mỗi người mua 4 rồi cùng ghi 1. Kho vẫn dương nhưng đã xác nhận bán 8. Snapshot quyết định phiên bản được đọc. Cách hệ thống xử lý hai lần ghi lên cùng bản ghi mới giải thích khác biệt. Với TiDB ở chế độ khóa bi quan, lệnh ghi có thể chờ khóa rồi ghi giá trị tuyệt đối đã tính từ lần đọc cũ. MongoDB trong giao dịch nhiều tài liệu có thể hủy giao dịch gặp xung đột ghi để ứng dụng thử lại từ đầu. Cả 21 lượt MongoDB đều khớp sổ. Số lỗi xung đột ủng hộ cách giải thích này, nhưng chưa có phép thử tắt cơ chế đó để đối chứng.

Cách khắc phục là kiểm tra đủ hàng và trừ trực tiếp trên số dư hiện hành trong cùng lệnh, kiểm tra số dòng cập nhật và ghi đơn trong cùng giao dịch.

### Slide 20. Ngưỡng điều tiết và khả năng mở rộng TiDB

*NHÓM 18 · Hai nội dung phản biện gồm ngưỡng điều tiết MySQL và cách tách hiệu quả thêm máy TiDB.*

**1. Ngưỡng điều tiết MySQL**

Về điều tiết, p99 là mốc thời gian mà 99% yêu cầu hoàn thành trong khoảng đó hoặc sớm hơn. Ngưỡng năm trăm mili giây quá thấp cho cấu hình MySQL này. Khi chỉ chia slot, p99 đã là một nghìn bảy trăm ba mươi sáu mili giây. Bộ điều tiết giảm số yêu cầu được nhận quá sớm. Nâng ngưỡng lên hai giây chỉ đưa hiệu năng về gần mức cũ. Nếu dịch vụ buộc phản hồi trong nửa giây, cần đo số đơn đúng hạn trên toàn bộ yêu cầu gửi tới.

**2. Hiệu quả mở rộng TiDB**

Về TiDB, mức tăng 1,22 đến 1,29 lần xảy ra khi mọi khách vẫn tranh một dòng tồn. Khi cả hai cụm cùng có 27 slot, thêm máy đạt 2,51 đến 2,64 lần. Kết quả 3,44 đến 3,80 lần gồm cả thêm máy và đổi thiết kế. Vì vậy, chỉ nên thêm máy sau khi kiểm tra phân bố tải ghi.

### Slide 21. Hiệu quả chia slot phụ thuộc vào lượng tồn

*NHÓM 1 · Giới hạn của chia slot khi sắp hết hàng và cách kiểm chứng lợi ích của nhúng tài liệu.*

Khuyến nghị chia slot chỉ áp dụng cho pha còn dồi dào hàng và nhiều người tranh mua cùng một món. Các lượt tồn 10⁹ đo khả năng xử lý khi còn hàng. Với tồn 1.000 và 9 slot, các đơn mua thành công tập trung trong lúc khởi động. Trong 60 giây đo chính, số đơn mới thành công bằng 0. TPS lúc này không đại diện cho tốc độ bán hàng.

Sau khi cạn, cách trừ có điều kiện kiểm tra một dòng, còn cách chia slot có thể dò cả 9 slot. Trên MySQL, phép đo ghi nhận 11.553–11.753 deadlock trong 60 giây. Các giao dịch dò vòng từ điểm khác nhau có thể giữ khóa theo thứ tự ngược nhau. Đây là giả thuyết cần xác nhận bằng nhật ký khóa. Nên đo từ đơn đầu tiên, thử gom theo thứ tự cố định khi gần cạn và ngừng dò sau khi xác nhận hết hàng.

**Nếu có câu hỏi thêm về MongoDB nhúng**

Mức 9,9 lần là chênh lệch TPS giữa hai cấu hình đồng thời thay đổi cách lưu đơn và phạm vi giao dịch. Số liệu này chưa tách được phần đóng góp của từng yếu tố. Khi ứng dụng chết sau lúc trừ kho và trước lúc ghi đơn, bản nhúng không có giao dịch đa tài liệu đã vi phạm luật khớp sổ.

Để tách tác động, cần thêm bản nhúng vẫn giữ giao dịch đa tài liệu. So với bản lưu dòng đơn riêng có giao dịch, ta đo ảnh hưởng của nhúng. So với bản nhúng bỏ giao dịch, ta đo ảnh hưởng của việc bỏ giao dịch trên cùng mô hình. Cả ba phải chạy cùng tải và cùng kịch bản ngắt ứng dụng.

### Slide 22. Giới hạn của số liệu về tồn kho phân mảnh

*NHÓM 19 · Mức độ phân mảnh tồn kho và cách đo số lần từ chối nhầm.*

Chưa đo trực tiếp lượng hàng bị kẹt tại từng lần từ chối và chưa có bằng chứng mức tăng 5,9–8,5 lần còn giữ được với tồn nhỏ. Mức này thuộc cấu hình 27 slot kèm cấp mã đơn theo lô khi tồn lớn. Lượt tồn 1.000 chỉ thử 9 slot. Sổ cuối khớp vẫn có thể che khuất việc từ chối nhầm giữa đợt bán.

Ví dụ còn [2, 1, 1], khách mua 3 sẽ bị từ chối dù tổng còn 4. Với q = 10, nếu không slot nào đủ thì 27 slot còn tối đa 243 chiếc, còn 9 slot tối đa 81 chiếc. Đó là cận lý thuyết cho yêu cầu cụ thể, không phải lượng tồn kẹt đã đo. Khách mua ít hơn vẫn có thể lấy số hàng đó.

Bước tiếp theo là so sánh 3, 9 và 27 slot với cách trừ có điều kiện trên một dòng, ghi số dư nhất quán lúc từ chối, đếm đơn bị từ chối giả và thử trừ nhiều slot trong cùng giao dịch.
