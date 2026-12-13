# Nhóm 16 • Giao dịch Flash-sale trên MySQL, MongoDB và TiDB

**Kịch bản v4 cho 19 slide chính, 12 phút 30 giây.** Năm slide tiếp theo dành cho hỏi đáp. Lời thoại có khoảng 1.616 đơn vị tách bằng khoảng trắng, chưa quy đổi chữ số và từ viết tắt sang tiếng đọc. Dùng đồng hồ khi tập để điều chỉnh tốc độ. Các dòng in nghiêng chỉ hướng dẫn người nói.

## Phân bổ thời gian

| Phần | Slide | Mốc bắt đầu và kết thúc | Thời lượng |
|---|---|---|---|
| Flash-sale, liên hệ thương mại điện tử và ví dụ bán vượt | 1–4 | 00:00–02:10 | 2:10 |
| Lý do chọn ba hệ quản trị và cách xây dựng benchmark | 5–8 | 02:10–05:10 | 3:00 |
| Điểm nóng, khớp sổ và thử lỗi | 9–11 | 05:10–07:05 | 1:55 |
| Chia tồn, phân mảnh và điều tiết | 12–14 | 07:05–09:05 | 2:00 |
| Mở rộng và chi phí phân tán trên TiDB | 15–16 | 09:05–10:35 | 1:30 |
| Thay đổi lược đồ | 17 | 10:35–11:15 | 0:40 |
| Liên hệ ứng dụng và kết luận | 18–19 | 11:15–12:30 | 1:15 |

**Nếu chia ba người**, chuyển sau slide 8 và slide 14. Người tiếp theo đi thẳng vào lời thoại. Nếu bắt đầu slide 15 sau 09:25, rút slide 16 xuống còn hai kết luận về sao chép và đơn nhiều kho, sau đó dùng một câu cho mỗi quyết định ở slide 18. Nếu sớm 20 giây, giải thích thêm ở slide 13 rằng khách mua một chiếc vẫn có thể mua được dù đơn ba chiếc vừa bị từ chối.

## 1. Giao dịch Flash-sale trên MySQL, MongoDB và TiDB

**00:00–00:20 (20 giây)**

*Dừng một nhịp sau câu hỏi mở đầu.*

Kính thưa cô và các bạn, chúng em là nhóm 16. Nhóm nghiên cứu giao dịch Flash-sale trên MySQL, MongoDB và TiDB. Làm sao để cửa hàng xác nhận được nhiều đơn hơn mà vẫn có đủ hàng để giao?

## 2. Điều gì xảy ra lúc mở bán Flash-sale?

**00:20–00:55 (35 giây)**

*Chỉ từ nhóm khách ở bên trái đến dòng tồn kho ở giữa. Đọc tên ba rủi ro bên phải.*

Đúng không giờ ngày mười một tháng mười một, một sản phẩm bắt đầu giảm giá. Hàng nghìn khách có thể xem cùng một trang. Nhưng khi bấm mua, họ đều yêu cầu thay đổi cùng một số dư. Dòng tồn kho trở thành điểm nóng. Nhóm nghiên cứu từ lúc nhận yêu cầu đến lúc cơ sở dữ liệu ghi nhận đơn, nơi việc chờ nhau hoặc ghi sai đều ảnh hưởng trực tiếp đến khách.

## 3. Các nền tảng xử lý đợt bán lớn ra sao?

**00:55–01:40 (45 giây)**

*Mỗi hàng tương ứng một quyết định kỹ thuật. Phân biệt nền tảng bán hàng với kiến trúc tham khảo của nhà cung cấp đám mây.*

Ba ví dụ giúp nhóm chọn câu hỏi thực nghiệm. Shopify dùng nhiều dòng trong MySQL để giữ hàng. Mỗi dòng đại diện cho một đơn vị, nên hai khách có thể giữ hai dòng khác nhau. Nhóm thử nguyên lý tương tự bằng cách chia số dư. Shopee dùng TiDB cho một số nhu cầu mở rộng dữ liệu. Nhóm muốn biết thêm máy có giúp khi tất cả cùng mua một món hay không. Alibaba Cloud mô tả cách trừ tồn rồi ghi đơn qua hàng đợi. Nếu ứng dụng dừng giữa hai bước, làm sao phát hiện lệch sổ?

## 4. Vì sao kho vẫn còn một chiếc dù đã bán tám?

**01:40–02:10 (30 giây)**

*Đọc theo hai cột A và B. Dừng sau con số tám để đối chiếu với năm chiếc ban đầu.*

Ta thử kiểm tra bằng một ví dụ. Kho còn năm chiếc. Hai khách mỗi người mua bốn chiếc. Cả hai cùng đọc thấy năm rồi lần lượt ghi một. Lần ghi sau che mất tác động của lần trước. Hai đơn đã bán tám chiếc, trong khi kho chỉ giảm bốn. Đây là lỗi mất cập nhật. Chỉ kiểm tra tồn không âm sẽ bỏ sót lỗi này.

## 5. Vì sao nhóm chọn ba hệ quản trị này?

**02:10–02:55 (45 giây)**

*Chỉ tên hệ, cách lưu dữ liệu rồi đến đại lượng đo màu đỏ. Đọc TiKV là “Ti-kây-vi”.*

Vì sao nhóm chọn ba hệ này? MySQL là hệ quan hệ chạy trên một máy trong thí nghiệm. Với InnoDB, nhóm đo thời gian chờ khóa khi các giao dịch cùng sửa một dòng. MongoDB lưu dữ liệu dưới dạng tài liệu. Hai giao dịch ghi cùng tài liệu có thể xung đột, khiến một giao dịch bị hủy rồi chạy lại. TiDB cho phép dùng SQL nhưng phân phối dữ liệu qua các nút lưu trữ gọi là TiKV. Đây là nơi nhóm kiểm tra hiệu quả khi thêm máy.

## 6. Nhóm xây dựng benchmark từ TPC-C ra sao?

**02:55–03:50 (55 giây)**

*Giải thích điểm khác giữa tải tự nhiên và tình huống cố ý cho tất cả khách mua một món. Không cần đọc hết các con số.*

Benchmark là một kịch bản tạo tải có thể chạy lại. TPC-C mô phỏng việc xử lý đơn hàng, từ khách hàng đến kho và từng dòng chi tiết. Nhóm giữ chín bảng logic, mỗi kho có một trăm nghìn mặt hàng. Tuy nhiên, nếu sức mua trải đều và hệ thống tự bù hàng thì khó tái hiện cảnh tranh mua đến cạn kho. Nhóm tắt tự bù, dành một nửa yêu cầu cho đặt đơn và một nửa cho thanh toán. Để tạo điểm nóng, nhóm dùng phân phối Zipf. Khi tăng tham số thê-ta, một số ít mặt hàng được chọn nhiều hơn. Ở mức cực đoan, tất cả cùng mua một món.

## 7. Nhóm so sánh ba hệ trên AWS như thế nào?

**03:50–04:40 (50 giây)**

*Chỉ lần lượt điều kiện giữ cố định và biến thay đổi. Đọc 10⁹ là một tỷ.*

Nhóm viết một bộ sinh yêu cầu chung bằng Python. Ba bộ kết nối chuyển cùng nghiệp vụ thành thao tác trên từng hệ. Máy tạo tải chạy riêng. Mỗi hệ có tổng ngân sách hai mươi bốn CPU ảo và sáu mươi GiB bộ nhớ. Cả ba đều phải ghi bền trước khi xác nhận. Nhóm thay đổi số khách đồng thời từ tám đến hai trăm năm mươi sáu. Mỗi lượt khởi động ba mươi giây rồi đo một phút. Nhóm tách hai bài thử. Tồn một tỷ giúp đo liên tục mà không cạn hàng. Tồn một nghìn giúp kiểm tra phần mềm lúc hết hàng.

## 8. Một lượt đo phải vượt qua ba phép kiểm tra

**04:40–05:10 (30 giây)**

*Dừng ở chữ khớp sổ. Giải thích rằng 839 lượt gồm cả các lượt cố tình gây lỗi.*

Mỗi lượt phải thỏa ba điều kiện. Tồn kho không âm. Lượng giảm phải bằng lượng bán trên các đơn đã xác nhận. Mỗi mã yêu cầu thành công chỉ tạo một đơn. Nhóm đối chiếu bằng chương trình riêng và truy vấn trực tiếp. Trong tám trăm ba mươi chín lượt trên AWS, cả mười bốn lượt sai đều do đọc rồi ghi đè.

## 9. Cùng mua một món làm tốc độ giảm bao nhiêu?

**05:10–05:50 (40 giây)**

*Chỉ cột xanh dương đầu và cuối trong Hình 1. Nói rõ tăng θ là tăng độ tập trung.*

Nhóm giữ cố định sáu mươi tư khách đồng thời. Trục đứng là TPS, số giao dịch thành công mỗi giây, gồm cả thanh toán. Theo dõi cột xanh dương từ trái sang phải, MySQL giảm từ hơn một nghìn bốn trăm xuống còn bốn trăm hai mươi sáu. Khi khách cùng mua một món, cả ba hệ chỉ còn khoảng một phần ba tốc độ ban đầu. Trên MySQL, khách phải chờ khóa lâu. Trên MongoDB, ứng dụng phải thử lại nhiều hơn.

## 10. Tồn cuối bằng 0 vẫn có thể bán vượt

**05:50–06:30 (40 giây)**

*Đọc cột tồn cuối trước rồi mới chỉ tổng đã bán. Mỗi số là số sản phẩm, không phải số đơn.*

Quay lại ví dụ mở đầu với dữ liệu thật. Mỗi hệ có một nghìn sản phẩm ban đầu và đều báo tồn cuối bằng không. Nhưng sổ MySQL xác nhận bán hơn bảy nghìn sáu trăm chiếc. TiDB cũng xấp xỉ mức đó. MongoDB có giao dịch vẫn khớp sổ, phù hợp với cơ chế phát hiện xung đột ghi. Nhóm phòng lỗi bằng cách kiểm tra đủ hàng và trừ trên số dư hiện tại trong cùng một lệnh. Nếu thiếu một món thì hủy cả đơn.

## 11. Mất phản hồi có tạo đơn thứ hai không?

**06:30–07:05 (35 giây)**

*Nhấn vào kết quả bỏ bảo vệ và phạm vi thử lỗi.*

Khi khách mất phản hồi và bấm mua lại, nhóm dùng cùng mã yêu cầu. Nếu đơn đã tồn tại, ứng dụng trả lại kết quả cũ. Nhóm thử tắt ứng dụng ngay sau khi cơ sở dữ liệu chốt đơn. Có bảo vệ, nhóm không thấy đơn trùng. Bỏ bảo vệ, nhóm ghi nhận năm mươi mốt đơn trùng. Thử nghiệm này kiểm tra lỗi ứng dụng, chưa bao gồm lỗi máy chủ dữ liệu.

## 12. Chia tồn kho giúp nhiều khách mua song song

**07:05–07:50 (45 giây)**

*So cột đầu và cuối của mỗi màu ở Hình 2. Hai biện pháp được dùng cùng nhau.*

Từ ví dụ Shopify, nhóm tách một dòng tồn thành nhiều phần gọi là slot. Khác với cách giữ từng chiếc, mỗi slot của nhóm chứa một số lượng hàng. Hai khách chọn hai slot khác nhau có thể mua song song. Khi giảm được chờ ở kho, bộ đếm mã đơn lại có thể gây nghẽn. Nhóm cho mỗi tiến trình xin trước năm mươi mã. So cột đầu và cuối của mỗi màu, kết hợp hai thay đổi giúp số đơn thành công tăng từ sáu phẩy bốn đến tám phẩy năm lần khi còn nhiều hàng.

## 13. Khi sắp hết hàng, chia tồn có thể từ chối nhầm

**07:50–08:25 (35 giây)**

*Đọc ba số dư rồi chỉ phần đề xuất ở dòng cuối.*

Nếu ba ngăn còn hai, một và một chiếc thì điều gì xảy ra khi khách cần ba? Thuật toán thử từng ngăn và từ chối dù tổng còn bốn. Sổ vẫn đúng vì chưa ghi đơn. Trong lượt tồn nhỏ, hàng đã cạn lúc khởi động. Nhóm đề xuất đo từ đơn đầu tiên và thử gom nhiều ngăn trong một giao dịch. Hiệu quả khi tồn nhỏ vẫn cần kiểm chứng.

## 14. Điều tiết tải có giúp khách chờ ít hơn?

**08:25–09:05 (40 giây)**

*Chỉ mức từ chối khi ngưỡng 500 ms và so với hàng đầu tiên.*

Nhóm cũng thử giảm số giao dịch được nhận khi hệ thống phản hồi chậm. Chỉ số p99 là thời gian mà chín mươi chín phần trăm giao dịch hoàn tất trong khoảng đó hoặc sớm hơn. Trên MySQL, ngưỡng nửa giây thấp hơn nhiều so với độ trễ ban đầu. Hệ thống từ chối một nửa yêu cầu mà p99 vẫn vượt năm giây. Nới lên hai giây mới đưa tốc độ về gần mức cũ. Vì vậy phải xem cả tỷ lệ từ chối khi đánh giá điều tiết.

## 15. Thêm máy có giải quyết được điểm nóng?

**09:05–09:50 (45 giây)**

*Ở Hình 3, so hai nhóm cột đầu, sau đó hai nhóm cột cuối. Không trộn hai lần dựng.*

Vậy thêm máy có giải quyết được điểm nóng không? Mỗi màu là một lần dựng cụm. Nhìn hai nhóm cột đầu, khi giữ nguyên một dòng tồn, tăng từ một lên ba TiKV chỉ giúp thông lượng tăng khoảng một phần tư. Nhìn hai nhóm cột sau, nếu cả hai cụm đều có hai mươi bảy slot, cùng thay đổi ấy cho tốc độ gấp hơn hai lần rưỡi. Các máy mới có thể chia sẻ công việc vì nhiều khóa độc lập đã thay thế một khóa mà mọi khách cùng tranh nhau.

## 16. Chi phí sao chép và chi phí đơn nhiều kho

**09:50–10:35 (45 giây)**

*Ở Hình 4, chỉ ba cột tải đều. Dấu sao đánh dấu trường hợp một dòng nóng có kết quả không ổn định.*

Cần phân biệt hai loại chi phí. Đầu tiên là lưu nhiều bản sao để dự phòng. Nhóm chạy ba bản, giảm xuống một rồi trở về ba để kiểm soát ảnh hưởng của thứ tự đo. Trên tải ghi phân tán, ba bản làm thông lượng giảm từ hai mươi lăm đến bốn mươi bảy phần trăm. Thứ hai là phối hợp giữa các kho trong một đơn. Một kho đã có thể ghi nhiều vùng dữ liệu. Với ba lần lặp, nhóm chưa tách được chi phí liên vùng khỏi dao động giữa các lượt.

## 17. Đổi lược đồ khi cửa hàng vẫn nhận đơn

**10:35–11:15 (40 giây)**

*Nói gọn bài toán, ba cách chuyển dữ liệu và khuyến nghị có điều kiện.*

Cửa hàng muốn thêm thông tin giảm giá cho gần ba triệu dòng đơn cũ mà vẫn nhận đơn mới. Nhóm thử ba cách. Chuyển toàn bộ một lần dồn tải vào một khoảng. Chuyển theo lô cho phép nghỉ giữa các đợt. Chuyển khi đọc khiến người mở đơn cũ phải làm thêm việc. Trong thử nghiệm sơ bộ trên Docker với một phần tư tải đọc đơn cũ, nhóm khuyến nghị bắt đầu với lô một nghìn dòng, nghỉ hai mươi mili giây rồi điều chỉnh theo độ trễ thực tế.

## 18. Áp dụng kết quả vào hệ thống bán hàng

**11:15–11:55 (40 giây)**

*Quay lại ba câu hỏi ở slide 3. Hàng đợi là tình huống liên hệ, nhóm chỉ thử lỗi giữa hai bước ghi.*

Trở lại ba ví dụ thực tế, nhóm đề xuất chia tồn khi còn nhiều hàng và có tranh chấp. Với TiDB, hãy kiểm tra khả năng phân bố khóa trước khi thêm máy. Nếu tách trừ tồn và ghi đơn qua hàng đợi, cần đối soát khi có lỗi. Trong thử nghiệm MongoDB bỏ giao dịch nhiều tài liệu, nhóm đã thấy mất hàng mà không có đơn khi ứng dụng dừng giữa hai bước.

## 19. Cảm ơn cô và các bạn!

**11:55–12:30 (35 giây)**

*Dừng ở đây để nhận câu hỏi. Chỉ mở các slide sau khi có phản biện.*

Với năm chiếc và hai khách cùng mua bốn, chỉ một đơn được xác nhận và sổ phải giải thích được chiếc còn lại. Từ đó, nhóm đề xuất kiểm tra tính đúng trước khi so tốc độ. Khi nhiều người tranh mua, hãy xác định dữ liệu nào gây chờ và có thể chia nhỏ đến đâu trước khi đầu tư thêm máy. Nhóm em xin cảm ơn cô và các bạn.

## Hỏi đáp sau trang cảm ơn

Các câu hỏi nằm ngoài 12 phút 30 giây. Trong chế độ trình chiếu PowerPoint, gõ số slide rồi nhấn Enter để đến đúng bảng minh chứng.

### Slide 20. NHÓM 11 — Kho không âm, vì sao vẫn bán vượt?

**Câu hỏi gốc**

Câu hỏi nhóm 11 (Chính): Tại mục 2.3.1, nhóm cho biết đọc rồi ghi đè làm MySQL và TiDB mất cập nhật, nhưng luật tồn kho không âm vẫn đúng. Tuy nhiên, TiDB và MongoDB đều đọc theo snapshot, mà cùng một cách làm đó MongoDB lại không mất cập nhật. Vậy khi tồn kho chưa hề âm thì hệ thống có thực sự bán vượt không, và vì sao TiDB và MongoDB cho kết quả trái ngược?

*Chỉ Bảng 1, so tồn cuối với cột đã bán.*

Có bán vượt trong hai lượt kiểm tồn nhỏ. Với 1.000 sản phẩm ban đầu và tồn cuối bằng 0, sổ đơn ghi nhận MySQL bán 7.629 sản phẩm, vượt 6.629, còn TiDB bán 7.586, vượt 6.586. Đây là số sản phẩm, không phải số đơn. Ở lượt tồn lớn, lệch sổ tự nó chưa chứng minh đã bán vượt tổng tồn.
Ví dụ, hai khách cùng đọc còn 5, mỗi người mua 4 rồi cùng ghi 1. Kho vẫn dương nhưng đã xác nhận bán 8. Snapshot quyết định phiên bản được đọc. Cách hệ thống xử lý hai lần ghi lên cùng bản ghi mới giải thích khác biệt. Với TiDB ở chế độ khóa bi quan, lệnh ghi có thể chờ khóa rồi ghi giá trị tuyệt đối đã tính từ lần đọc cũ. MongoDB trong giao dịch nhiều tài liệu có thể hủy giao dịch gặp xung đột ghi để ứng dụng thử lại từ đầu. Cả 21 lượt MongoDB đều khớp sổ. Số lỗi xung đột ủng hộ cách giải thích này, nhưng nhóm chưa thử tắt cơ chế đó để đối chứng.
Nhóm đề xuất kiểm tra đủ hàng và trừ trực tiếp trên số dư hiện hành trong cùng lệnh, kiểm tra số dòng cập nhật và ghi đơn trong cùng giao dịch.

### Slide 21. NHÓM 18 — Điều tiết có phù hợp với MySQL không?

**Câu hỏi gốc**

Nhóm 18: 1.Về lý thuyết, điều tiết thích ứng được sử dụng để giảm quá tải. Tuy nhiên, tại Bảng 2.4.4, khi sử dụng điều tiết trên MySQL, thông lượng lại giảm tới 48% và p99 tăng mạnh. Liệu điều này cho thấy thuật toán điều tiết của nhóm chưa phù hợp với bài toán Flash-sale?

*Chỉ Bảng 2, so p99 với tỷ lệ từ chối ở cùng mức tải.*

Đúng với cấu hình 500 ms trên MySQL. Khi tải đặt là 2.200 yêu cầu/giây, chia slot đã có p99 là 1.736 ms. Bộ điều tiết coi mức này là quá tải và giảm số giao dịch được nhận. Kết quả cho thấy TPS giảm từ 2.041 xuống 1.071, tỷ lệ từ chối tăng từ 5,7% lên 50,5% và p99 tăng lên 5.172 ms. Cấu hình này thất bại ở cả thông lượng lẫn độ trễ.
Khi nâng ngưỡng lên 2.000 ms, nhóm đo được 2.034 TPS và p99 là 1.634 ms, gần mức chia slot. Kết quả cho thấy độ nhạy với ngưỡng, chưa chứng minh điều tiết tốt hơn. Nếu dịch vụ bắt buộc đáp ứng 500 ms, nâng ngưỡng không giải quyết yêu cầu đó. Nhóm sẽ đo số đơn hoàn tất trong hạn trên toàn bộ yêu cầu gửi đến, tính cả thời gian xếp hàng và công bố tỷ lệ từ chối.

### Slide 22. NHÓM 18 — Thêm TiKV có thực sự hiệu quả?

**Câu hỏi gốc**

2. TiDB được thiết kế để mở rộng theo chiều ngang. Tuy nhiên, kết quả của nhóm cho thấy khi tăng từ một lên ba TiKV, thông lượng ở tải tập trung chỉ tăng 1,22–1,29 lần. Phải chăng khả năng mở rộng ngang của TiDB không thực sự hiệu quả đối với Flash-sale?

*Dùng Bảng 3 và Hình 3 ở slide 15. Chỉ hai cặp cột trong cùng lần dựng.*

Thêm máy ít giúp khi mọi giao dịch vẫn tranh nhau ghi một dòng tồn. Tại θ = 0,9 và 64 client, tăng từ một lên ba TiKV với cách trừ một dòng chỉ đạt 1,22–1,29 lần. Khi giữ cùng thiết kế 27 slot ở cả hai cụm, tăng số TiKV đạt 2,51–2,64 lần. Việc tách khóa ghi giúp nhiều máy xử lý song song hơn.
Mức 3,44–3,80 lần so sánh một TiKV chưa chia slot với ba TiKV đã chia slot. Con số này gồm cả hai thay đổi. Nhóm chỉ khuyến nghị thêm máy sau khi kiểm tra phân bố tải và vị trí leader. Cần đo lại với mức sao chép thực tế và tồn nhỏ trước khi suy rộng sang cả đợt bán.

### Slide 23. NHÓM 1 — Nên chia slot ở giai đoạn nào của đợt bán?

**Câu hỏi gốc**

Câu hỏi: 336 lượt đo tốc độ có chia slot đều chạy với kho 10⁹ món, nên chưa lần nào phải dò sang slot khác. Với kho 1.000 món, hàng hết ngay giây đầu, và sau đó chia slot lại chậm hơn trừ có điều kiện ở cả ba hệ; riêng MySQL còn khoảng 11.600 deadlock mỗi phút. Vậy khuyến nghị chia slot cho flash sale dựa trên pha nào?

Nhận xét: Thực nghiệm lớn và kỹ (839 lượt đo trên AWS, có kiểm tính đúng sau mỗi lượt), nhưng kết luận đi xa hơn cái đã đo. Khuyến nghị cho flash sale mà chưa đo lúc hết hàng. Con số 9,9 lần được gán cho mô hình nhúng, trong khi phần lớn đến từ việc bỏ giao dịch.

*Đối chiếu Bảng 4 với Hình 2 ở slide 12. Mỗi phép đo trả lời cho một pha khác nhau.*

Khuyến nghị chia slot chỉ áp dụng cho pha còn dồi dào hàng và nhiều người tranh mua cùng một món. Các lượt tồn 10⁹ đo khả năng xử lý khi còn hàng. Với tồn 1.000 và 9 slot, các đơn mua thành công tập trung trong lúc khởi động. Trong 60 giây đo chính, số đơn mới thành công bằng 0. TPS lúc này không đại diện cho tốc độ bán hàng.
Sau khi cạn, cách trừ có điều kiện kiểm tra một dòng, còn cách chia slot có thể dò cả 9 slot. Trên MySQL, nhóm ghi nhận 11.553–11.753 deadlock trong 60 giây. Các giao dịch dò vòng từ điểm khác nhau có thể giữ khóa theo thứ tự ngược nhau. Đây là giả thuyết cần xác nhận bằng nhật ký khóa. Nhóm đề xuất đo từ đơn đầu tiên, thử gom theo thứ tự cố định khi gần cạn và ngừng dò sau khi xác nhận hết hàng.
Nhóm xin thu hẹp kết luận. Mức 9,9 lần là chênh lệch TPS giữa hai cấu hình đồng thời thay đổi cách lưu đơn và phạm vi giao dịch. Số liệu này chưa tách được phần đóng góp của từng yếu tố. Khi ứng dụng chết sau lúc trừ kho và trước lúc ghi đơn, bản nhúng không có giao dịch đa tài liệu đã vi phạm luật khớp sổ.
Để tách tác động, nhóm đề xuất thêm bản nhúng vẫn giữ giao dịch đa tài liệu. So với bản lưu dòng đơn riêng có giao dịch, ta đo ảnh hưởng của nhúng. So với bản nhúng bỏ giao dịch, ta đo ảnh hưởng của việc bỏ giao dịch trên cùng mô hình. Cả ba phải chạy cùng tải và cùng kịch bản ngắt ứng dụng.

### Slide 24. NHÓM 19 — Có bao nhiêu hàng bị kẹt giữa các slot?

**Câu hỏi gốc**

Câu hỏi nhóm 19 (phụ): Ở Mục 2.4, chia slot (N = 27) giúp thông lượng tăng 5,9–8,5 lần, nhưng nhóm cũng nêu rằng gần hết hàng có thể báo hết hàng dù tổng các slot vẫn đủ. Các lượt đo tốc độ dùng tồn 10⁹, còn lượt kiểm hết hàng chỉ dùng N = 9. Vậy nhóm có đo lượng hàng bị kẹt trong các slot không, và với tồn kho nhỏ như Flash-sale thực tế thì mức tăng này còn giữ được không?

*Dùng Bảng 5 với ví dụ ở slide 13. Phân biệt số dư có thể có và lượng hàng thực sự bị kẹt.*

Chưa đo trực tiếp lượng hàng bị kẹt tại từng lần từ chối và chưa có bằng chứng mức tăng 5,9–8,5 lần còn giữ được với tồn nhỏ. Mức này thuộc cấu hình 27 slot kèm cấp mã đơn theo lô khi tồn lớn. Lượt tồn 1.000 chỉ thử 9 slot. Sổ cuối khớp vẫn có thể che khuất việc từ chối nhầm giữa đợt bán.
Ví dụ còn [2, 1, 1], khách mua 3 sẽ bị từ chối dù tổng còn 4. Với q = 10, nếu không slot nào đủ thì 27 slot còn tối đa 243 chiếc, còn 9 slot tối đa 81 chiếc. Đó là cận lý thuyết cho yêu cầu cụ thể, không phải lượng tồn kẹt đã đo. Khách mua ít hơn vẫn có thể lấy số hàng đó.
Nhóm đề xuất so sánh 3, 9 và 27 slot với cách trừ có điều kiện trên một dòng, ghi số dư nhất quán lúc từ chối, đếm đơn bị từ chối giả và thử trừ nhiều slot trong cùng giao dịch.

## Ghi chú để trả lời khi được hỏi thêm về ví dụ thực tế

- **Shopify Engineering, Emilie Noel, 2026.** Trong hệ thống giữ hàng, Shopify dành mỗi dòng trong nhóm hàng khả dụng cho một đơn vị hàng và bỏ qua dòng đang bị khóa. Nhóm 16 dùng nhiều dòng số dư để giảm tranh chấp. Một dòng có thể chứa nhiều đơn vị. Hai thiết kế cùng phân tán thao tác ghi nhưng khác cách giữ hàng.
- **Shopee, C. Liu và C. Hong, PingCAP, 2020.** Đây là kinh nghiệm lựa chọn cơ sở dữ liệu cho các ứng dụng có nhu cầu khác nhau tại thời điểm công bố. Nhóm chỉ kiểm tra câu hỏi mở rộng dưới tải ghi tập trung. Kết quả không mô tả tốc độ vận hành thực tế của Shopee.
- **Alibaba Cloud, kiến trúc tham khảo Flash-sale với Tair.** Trừ tồn trong bộ nhớ và ghi đơn qua hàng đợi là hai bước. Tính nguyên tử của bước đầu không tự bảo đảm bước sau thành công. Nhóm kiểm tra một tình huống tương tự trên MongoDB khi bỏ giao dịch nhiều tài liệu, không chạy Tair.
