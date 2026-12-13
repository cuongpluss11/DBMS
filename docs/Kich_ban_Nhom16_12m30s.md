# Nhóm 16 • Kịch bản bảo vệ Flash-sale

**16 slide chính trong 12 phút 30 giây và 5 slide hỏi đáp riêng.** Khoảng thời gian này tính cả nhịp dừng và chuyển slide, chưa gồm hỏi đáp. Lời nói có khoảng 1.790 đơn vị tách bằng khoảng trắng. Mốc thời gian giả định nói khoảng 150–160 tiếng/phút, có tính thêm thời gian đọc số và tên kỹ thuật. Chỉ đọc các đoạn lời thoại. Dòng in nghiêng là chỉ dẫn khi tập.

## Mốc kiểm soát thời gian

| Phần | Slide | Đồng hồ | Thời lượng |
|---|---|---|---|
| Ví dụ mở đầu, tiêu chí và phương pháp | 1–5 | 00:00–03:30 | 3:30 |
| Nghẽn ghi, bán vượt và thử lỗi | 6–8 | 03:30–06:00 | 2:30 |
| Chia tồn, hết hàng và điều tiết | 9–11 | 06:00–08:35 | 2:35 |
| Mở rộng, sao chép và đơn nhiều kho | 12–13 | 08:35–10:20 | 1:45 |
| Đổi lược đồ | 14 | 10:20–11:00 | 0:40 |
| Khuyến nghị và kết luận | 15–16 | 11:00–12:30 | 1:30 |

Nếu chia ba người, có thể đổi người ở đầu slide 6 và 12. Người tiếp theo đi thẳng vào lời thoại. Không cần chào lại.

**Khi tập có bấm giờ.** Nếu hết slide 8 sau 06:20, rút phần ví dụ MongoDB ở cuối slide 11 và câu so cột đầu với cột cuối ở slide 12 để tiết kiệm khoảng 25 giây. Nếu đến slide 10 sớm hơn 20 giây, giải thích thêm rằng khách mua một chiếc vẫn có thể được phục vụ, nên không thể coi một lần từ chối đơn lớn là bằng chứng hết hàng. Nếu tới slide 15 sau 11:30, chỉ nói hai câu đầu của slide 15 rồi chuyển sang kết luận.

## 1. Giao dịch Flash-sale trên MySQL, MongoDB và TiDB

**00:00–00:25 (25 giây)**

*Nhìn về phía người nghe và dừng hai giây sau câu hỏi.*

Kính thưa cô và các bạn, chúng em là nhóm 16. Xin mời cô hình dung một cửa hàng còn đúng năm sản phẩm. Hai người cùng bấm mua, mỗi người đặt bốn chiếc. Nếu cả hai điện thoại đều báo thành công, cửa hàng phải giao tám chiếc. Vậy cơ sở dữ liệu sẽ ghi nhận còn bao nhiêu hàng?

## 2. Vì sao kho vẫn còn một chiếc dù đã bán tám?

**00:25–01:10 (45 giây)**

*Chỉ từng hàng rồi dừng ở hai ô cùng ghi 1.*

Điều bất ngờ là màn hình quản lý vẫn có thể hiện còn một chiếc. Ta đọc bảng theo chiều từ trên xuống. Hai yêu cầu cùng nhìn thấy năm chiếc trước khi bên nào kịp ghi. Mỗi bên tính năm trừ bốn bằng một. Người thứ nhất ghi một. Người thứ hai cũng ghi một, nên lần ghi sau che mất tác động của lần trước. Hiện tượng này gọi là mất cập nhật. Nếu chỉ kiểm tra xem kho có âm hay không, chúng ta sẽ bỏ qua sai sót. Muốn phát hiện, phải cộng số lượng trên những đơn đã xác nhận rồi đối chiếu với lượng hàng thực sự giảm đi.

## 3. Một đơn hàng đúng cần thỏa điều kiện nào?

**01:10–01:55 (45 giây)**

*Nhấn vào phép đối chiếu giữa tồn kho và đơn hàng.*

Từ ví dụ trên, nhóm đặt ra ba điều kiện cho mỗi lượt chạy. Thứ nhất, số dư phải không âm, kể cả khi một mặt hàng nằm trên nhiều dòng. Thứ hai, với từng mặt hàng ở từng kho, tồn đầu trừ tồn cuối phải bằng tổng lượng bán trong các đơn đã ghi thành công. Thứ ba, nếu khách gửi lại cùng một yêu cầu sau khi mất mạng, hệ thống chỉ được tạo một đơn. Nhóm kiểm tra bằng chương trình riêng và đối chiếu bằng truy vấn trực tiếp. Chỉ khi vượt qua các kiểm tra đó, một kết quả tốc độ mới có ý nghĩa.

## 4. Ba hệ xử lý các lần ghi đồng thời ra sao?

**01:55–02:40 (45 giây)**

*Nói chậm tên TiKV và giải thích đây là máy lưu dữ liệu.*

Khi nhiều khách cùng cập nhật một mặt hàng, hệ thống phải giải quyết việc ai được ghi trước. Nhóm chọn ba hệ để quan sát ba khía cạnh. Với MySQL, một giao dịch giữ khóa trên dòng tồn có thể khiến giao dịch khác phải chờ. Với MongoDB, giao dịch gặp xung đột trên cùng tài liệu có thể bị hủy rồi chạy lại. Còn TiDB phân phối dữ liệu qua các nút lưu trữ gọi là TiKV. Ta có thể thêm nút, nhưng nếu mọi người vẫn ghi đúng một khóa, liệu máy mới có chia sẻ được việc không? Đó là câu hỏi nhóm sẽ kiểm tra ở phần mở rộng.

## 5. Nhóm mô phỏng một đợt bán như thế nào?

**02:40–03:30 (50 giây)**

*Nhấn mạnh hai mức tồn được dùng cho hai mục đích khác nhau.*

Nhóm dùng cấu trúc dữ liệu của bài kiểm thử bán hàng TPC-C và điều chỉnh cho Flash-sale. Một nửa yêu cầu là đặt đơn, nửa còn lại là thanh toán. Nhóm thay đổi cách chọn hàng, từ mua đều trên nhiều sản phẩm đến tất cả cùng mua một món, đồng thời tắt tự động bù kho. Khi so sánh ba hệ, nhóm dùng máy tạo tải riêng và kiểm soát ngân sách tài nguyên. Phần lớn phép đo có ba lần lặp. Có hai loại thí nghiệm cần phân biệt. Tồn rất lớn giúp đo tốc độ liên tục. Tồn một nghìn giúp kiểm tra lúc cạn hàng. Hai loại này trả lời hai câu hỏi khác nhau.

## 6. Cùng mua một món làm tốc độ giảm bao nhiêu?

**03:30–04:20 (50 giây)**

*Chỉ cột xanh dương đầu và cuối, sau đó nhìn sang hai màu còn lại.*

Trục đứng biểu diễn TPS, tức số giao dịch thành công mỗi giây, gồm cả thanh toán. Mỗi màu là một hệ. Ta theo dõi cùng một màu từ trái sang phải khi sức mua tập trung dần. Chẳng hạn, cột MySQL từ hơn một nghìn bốn trăm giảm còn bốn trăm hai mươi sáu. Cả ba hệ đều chỉ còn khoảng một phần ba tốc độ ban đầu. Ở đây số khách đồng thời vẫn là sáu mươi tư. Yếu tố thay đổi là họ mua mặt hàng nào. Khi cùng tranh một dòng, thời gian chờ khóa hoặc làm lại giao dịch tăng lên. Vậy nếu bỏ bước bảo vệ dòng đó thì hậu quả ra sao?

## 7. Tồn cuối bằng 0 vẫn có thể bán vượt

**04:20–05:10 (50 giây)**

*Chỉ cột tồn cuối trước, sau đó mới chỉ số đã bán.*

Ta quay lại tình huống mở đầu, lần này với dữ liệu thật. Nhóm cố ý đọc tồn, tính số dư ở ứng dụng rồi ghi đè. Với một nghìn sản phẩm, MySQL xác nhận bán hơn bảy nghìn sáu trăm chiếc. TiDB cũng xấp xỉ mức đó. Cả hai đều báo tồn cuối bằng không. Trong các lượt MongoDB có giao dịch, sổ vẫn khớp, phù hợp với việc hệ thống phát hiện xung đột ghi và buộc thử lại. Để tránh phụ thuộc vào cách từng hệ xử lý xung đột, nhóm gộp kiểm tra đủ hàng và trừ trên số dư hiện tại vào cùng một lệnh. Nếu lệnh thất bại, cả đơn được hủy.

## 8. Mất phản hồi có tạo đơn thứ hai không?

**05:10–06:00 (50 giây)**

*Dừng một nhịp giữa kết quả có và không có bảo vệ.*

Giả sử cơ sở dữ liệu đã chốt đơn nhưng ứng dụng dừng trước lúc báo cho khách. Khách bấm lại là hoàn toàn hợp lý. Nhóm cấp một mã duy nhất cho yêu cầu và dùng lại chính mã đó khi gửi lại. Nếu đơn đã tồn tại, hệ thống trả kết quả cũ. Để kiểm tra, nhóm kéo dài khoảng chờ sau khi chốt và chủ động tắt ứng dụng. Khi có bảo vệ, nhóm không thấy đơn trùng. Khi bỏ bảo vệ, nhóm ghi nhận năm mươi mốt đơn trùng. Phép đối chứng này cho thấy bài kiểm tra phát hiện được lỗi. Phạm vi ở đây là lỗi ứng dụng, còn lỗi máy chủ dữ liệu cần thử riêng.

## 9. Chia tồn kho giúp nhiều khách mua song song

**06:00–06:50 (50 giây)**

*Chỉ hai đầu biểu đồ. Một dòng là mốc trừ có điều kiện, các cấu hình slot có cấp mã theo lô.*

Khi đã có cách trừ tồn an toàn, ta giải quyết việc phải xếp hàng. Hãy hình dung một quầy có nhiều ngăn, mỗi ngăn giữ một phần hàng. Mỗi ngăn tương ứng với một dòng tồn độc lập, gọi là slot. Hai khách chọn hai ngăn khác nhau có thể mua song song. Nhưng khi việc trừ kho nhanh hơn, mọi đơn lại phải chờ chung bộ đếm cấp mã. Vì vậy nhóm cấp trước từng lô năm mươi mã. Trên biểu đồ, hãy so cột đầu và cột cuối của từng màu. Khi kết hợp hai thay đổi, số đơn thành công tăng từ hơn sáu đến tám lần. Kết quả này đo khi hàng còn rất nhiều.

## 10. Khi sắp hết hàng, chia tồn có thể từ chối nhầm

**06:50–07:40 (50 giây)**

*Đếm 2 + 1 + 1. Nhấn mạnh hàng cuối chỉ là đề xuất.*

Giả sử ba ngăn lần lượt còn hai, một và một chiếc. Khách muốn mua ba. Thuật toán hiện tại thử từng ngăn, nhưng yêu cầu một ngăn phải đủ cả ba. Vì vậy khách nhận thông báo hết hàng dù vẫn còn bốn chiếc. Ba điều kiện đúng lúc đầu vẫn đạt vì đơn chưa được ghi. Đây là lý do cần đo thêm cơ hội bán bị bỏ lỡ. Trong lượt tồn nhỏ, hàng đã cạn từ lúc khởi động nên giai đoạn đo chủ yếu phản ánh chi phí từ chối. Cải tiến nhóm đề xuất là gom nhiều ngăn trong cùng giao dịch và đo từ đơn đầu tiên. Hiệu quả trên cơ sở dữ liệu vẫn cần kiểm chứng.

## 11. Tại sao cần đo cả số đơn lẫn độ trễ?

**07:40–08:35 (55 giây)**

*Chỉ hàng 500 ms rồi hàng 2.000 ms. Phần MongoDB là ví dụ bổ sung bằng lời.*

Một cách giảm tải là hạn chế số giao dịch chạy cùng lúc khi độ trễ vượt ngưỡng. Ở đây, p99 là thời gian mà chín mươi chín phần trăm giao dịch hoàn tất trong khoảng đó hoặc nhanh hơn. Nhìn dòng giữa, đặt ngưỡng nửa giây khiến MySQL từ chối một nửa số yêu cầu, trong khi độ trễ lại vượt năm giây. Nới ngưỡng lên hai giây chỉ đưa tốc độ về gần ban đầu. Với MongoDB, bản nhúng nhanh gần mười lần nhưng đồng thời bỏ giao dịch nhiều tài liệu. Nếu ứng dụng dừng giữa trừ hàng và ghi đơn, sổ có thể lệch. Ta chưa thể quy toàn bộ lợi ích cho cách nhúng.

## 12. Thêm máy có giải quyết được điểm nóng?

**08:35–09:25 (50 giây)**

*So hai nhóm cột đầu với nhau, rồi hai nhóm cột cuối với nhau.*

Tiếp theo, nếu cửa hàng có kinh phí mua thêm máy, có nên tăng ngay số nút lưu trữ? Mỗi màu trên biểu đồ là một lần dựng cụm. Với một dòng tồn, chuyển từ một lên ba TiKV chỉ tăng thông lượng khoảng một phần tư. Khi cả hai cụm cùng chia tồn thành hai mươi bảy phần, cùng phép tăng máy ấy cho tốc độ gấp hơn hai lần rưỡi. Lý do là các khóa độc lập có thể phân bố sang nhiều máy. Nếu so cột đầu với cột cuối, ta thấy mức tăng hơn ba lần, nhưng lúc này cả cách tổ chức dữ liệu và số máy đều đã thay đổi.

## 13. Chi phí sao chép và chi phí đơn nhiều kho

**09:25–10:20 (55 giây)**

*Chỉ ba cột của tải đều. Dấu sao đánh dấu trường hợp chưa đủ căn cứ kết luận.*

Có hai loại chi phí cần tách riêng. Thứ nhất là sao chép cùng dữ liệu để dự phòng. Nhóm đo ba bản, giảm xuống một rồi trở về ba để kiểm tra ảnh hưởng của thứ tự đo. Với tải ghi phân tán, giữ ba bản làm thông lượng giảm từ hai mươi lăm đến bốn mươi bảy phần trăm. Thứ hai là phối hợp khi một đơn lấy hàng ở nhiều kho. Ngay cả đơn một kho cũng ghi vào nhiều bảng, có thể chạm nhiều vùng dữ liệu. Trong ba lần lặp, chênh lệch giữa các cách đặt dữ liệu vẫn nằm trong dao động. Muốn tách chi phí này cần ghi lại số vùng thực sự tham gia từng đơn.

## 14. Đổi lược đồ khi cửa hàng vẫn nhận đơn

**10:20–11:00 (40 giây)**

*Giữ đúng 40 giây, không đi sâu vào cú pháp hay từng hệ.*

Cửa hàng muốn thêm thông tin giảm giá cho gần ba triệu dòng đơn cũ mà vẫn nhận đơn mới. Nhóm thử ba cách. Chuyển toàn bộ một lần dồn tải vào một khoảng. Chuyển theo lô cho phép nghỉ giữa các đợt. Chuyển khi đọc khiến người mở đơn cũ phải làm thêm việc. Trong thử nghiệm sơ bộ trên Docker với một phần tư tải đọc đơn cũ, nhóm khuyến nghị bắt đầu với lô một nghìn dòng, nghỉ hai mươi mili giây rồi điều chỉnh theo độ trễ thực tế.

## 15. Nên áp dụng kết quả trong điều kiện nào?

**11:00–11:45 (45 giây)**

*Nói như đang tư vấn cho cửa hàng trong ví dụ mở đầu.*

Nếu áp dụng cho một cửa hàng, nhóm sẽ bắt đầu từ cách trừ có điều kiện và mã yêu cầu duy nhất. Sau đó, dùng dữ liệu bán hàng để xác định mặt hàng nào thực sự gây chờ. Với sản phẩm còn nhiều hàng và lượng mua tập trung, nhóm sẽ thử chia tồn và cấp mã theo lô. Với sản phẩm chỉ có vài chục chiếc, ưu tiên là bán hết chính xác và trả lời sớm khi đã cạn. Thí nghiệm tiếp theo cần giữ cùng chuỗi yêu cầu, đo từ lúc mở bán đến khi hết hàng và ghi cả những đơn đủ hàng nhưng bị từ chối.

## 16. Kết luận

**11:45–12:30 (45 giây)**

*Trở lại con số 5, 4 và 1. Dừng sau câu cảm ơn.*

Xin trở lại câu hỏi đầu tiên. Với năm chiếc và hai khách cùng mua bốn, chỉ một đơn có thể thành công. Hệ thống phải giải thích được chiếc còn lại bằng chính sổ đơn. Đó là tiêu chuẩn đầu tiên. Tiếp theo, muốn bán nhanh hơn, cần biết khách đang chờ cùng một dòng dữ liệu hay cả cụm đã hết tài nguyên. Cuối cùng, khi đánh giá một giải pháp, hãy đếm số đơn đúng mà khách nhận được trong thời gian cho phép. Nhóm em xin cảm ơn cô và các bạn. Chúng em xin lắng nghe câu hỏi.

## Hỏi đáp sau trang cảm ơn

Năm trang sau nằm ngoài thời lượng 12 phút 30 giây. Khi có câu hỏi, nhập số slide rồi nhấn Enter ở chế độ trình chiếu. Các bảng và hình nằm ngay trong bài.

### Slide 17. NHÓM 11 — Kho không âm, vì sao vẫn bán vượt?

**Câu hỏi gốc**

Câu hỏi nhóm 11 (Chính): Tại mục 2.3.1, nhóm cho biết đọc rồi ghi đè làm MySQL và TiDB mất cập nhật, nhưng luật tồn kho không âm vẫn đúng. Tuy nhiên, TiDB và MongoDB đều đọc theo snapshot, mà cùng một cách làm đó MongoDB lại không mất cập nhật. Vậy khi tồn kho chưa hề âm thì hệ thống có thực sự bán vượt không, và vì sao TiDB và MongoDB cho kết quả trái ngược?

*Chỉ Bảng 1, so tồn cuối với cột đã bán.*

Có bán vượt trong hai lượt kiểm tồn nhỏ. Với 1.000 sản phẩm ban đầu và tồn cuối bằng 0, sổ đơn ghi nhận MySQL bán 7.629 sản phẩm, vượt 6.629, còn TiDB bán 7.586, vượt 6.586. Đây là số sản phẩm, không phải số đơn. Ở lượt tồn lớn, lệch sổ tự nó chưa chứng minh đã bán vượt tổng tồn.
Ví dụ, hai khách cùng đọc còn 5, mỗi người mua 4 rồi cùng ghi 1. Kho vẫn dương nhưng đã xác nhận bán 8. Snapshot quyết định phiên bản được đọc. Cách hệ thống xử lý hai lần ghi lên cùng bản ghi mới giải thích khác biệt. Với TiDB ở chế độ khóa bi quan, lệnh ghi có thể chờ khóa rồi ghi giá trị tuyệt đối đã tính từ lần đọc cũ. MongoDB trong giao dịch nhiều tài liệu có thể hủy giao dịch gặp xung đột ghi để ứng dụng thử lại từ đầu. Cả 21 lượt MongoDB đều khớp sổ. Số lỗi xung đột ủng hộ cách giải thích này, nhưng nhóm chưa thử tắt cơ chế đó để đối chứng.
Nhóm đề xuất kiểm tra đủ hàng và trừ trực tiếp trên số dư hiện hành trong cùng lệnh, kiểm tra số dòng cập nhật và ghi đơn trong cùng giao dịch.

### Slide 18. NHÓM 18 — Điều tiết có phù hợp với MySQL không?

**Câu hỏi gốc**

Nhóm 18: 1.Về lý thuyết, điều tiết thích ứng được sử dụng để giảm quá tải. Tuy nhiên, tại Bảng 2.4.4, khi sử dụng điều tiết trên MySQL, thông lượng lại giảm tới 48% và p99 tăng mạnh. Liệu điều này cho thấy thuật toán điều tiết của nhóm chưa phù hợp với bài toán Flash-sale?

*Chỉ Bảng 2, so p99 với tỷ lệ từ chối ở cùng mức tải.*

Đúng với cấu hình 500 ms trên MySQL. Khi tải đặt là 2.200 yêu cầu/giây, chia slot đã có p99 là 1.736 ms. Bộ điều tiết coi mức này là quá tải và giảm số giao dịch được nhận. Kết quả cho thấy TPS giảm từ 2.041 xuống 1.071, tỷ lệ từ chối tăng từ 5,7% lên 50,5% và p99 tăng lên 5.172 ms. Cấu hình này thất bại ở cả thông lượng lẫn độ trễ.
Khi nâng ngưỡng lên 2.000 ms, nhóm đo được 2.034 TPS và p99 là 1.634 ms, gần mức chia slot. Kết quả cho thấy độ nhạy với ngưỡng, chưa chứng minh điều tiết tốt hơn. Nếu dịch vụ bắt buộc đáp ứng 500 ms, nâng ngưỡng không giải quyết yêu cầu đó. Nhóm sẽ đo số đơn hoàn tất trong hạn trên toàn bộ yêu cầu gửi đến, tính cả thời gian xếp hàng và công bố tỷ lệ từ chối.

### Slide 19. NHÓM 18 — Thêm TiKV có thực sự hiệu quả?

**Câu hỏi gốc**

2. TiDB được thiết kế để mở rộng theo chiều ngang. Tuy nhiên, kết quả của nhóm cho thấy khi tăng từ một lên ba TiKV, thông lượng ở tải tập trung chỉ tăng 1,22–1,29 lần. Phải chăng khả năng mở rộng ngang của TiDB không thực sự hiệu quả đối với Flash-sale?

*Dùng Bảng 3 và Hình 3 ở slide 12. Chỉ hai cặp cột trong cùng lần dựng.*

Thêm máy ít giúp khi mọi giao dịch vẫn tranh nhau ghi một dòng tồn. Tại θ = 0,9 và 64 client, tăng từ một lên ba TiKV với cách trừ một dòng chỉ đạt 1,22–1,29 lần. Khi giữ cùng thiết kế 27 slot ở cả hai cụm, tăng số TiKV đạt 2,51–2,64 lần. Việc tách khóa ghi giúp nhiều máy xử lý song song hơn.
Mức 3,44–3,80 lần so sánh một TiKV chưa chia slot với ba TiKV đã chia slot. Con số này gồm cả hai thay đổi. Nhóm chỉ khuyến nghị thêm máy sau khi kiểm tra phân bố tải và vị trí leader. Cần đo lại với mức sao chép thực tế và tồn nhỏ trước khi suy rộng sang cả đợt bán.

### Slide 20. NHÓM 1 — Nên chia slot ở giai đoạn nào của đợt bán?

**Câu hỏi gốc**

Câu hỏi: 336 lượt đo tốc độ có chia slot đều chạy với kho 10⁹ món, nên chưa lần nào phải dò sang slot khác. Với kho 1.000 món, hàng hết ngay giây đầu, và sau đó chia slot lại chậm hơn trừ có điều kiện ở cả ba hệ; riêng MySQL còn khoảng 11.600 deadlock mỗi phút. Vậy khuyến nghị chia slot cho flash sale dựa trên pha nào?

Nhận xét: Thực nghiệm lớn và kỹ (839 lượt đo trên AWS, có kiểm tính đúng sau mỗi lượt), nhưng kết luận đi xa hơn cái đã đo. Khuyến nghị cho flash sale mà chưa đo lúc hết hàng. Con số 9,9 lần được gán cho mô hình nhúng, trong khi phần lớn đến từ việc bỏ giao dịch.

*Đối chiếu Bảng 4 với Hình 2 ở slide 9. Mỗi hình trả lời cho một pha khác nhau.*

Khuyến nghị chia slot chỉ áp dụng cho pha còn dồi dào hàng và nhiều người tranh mua cùng một món. Các lượt tồn 10⁹ đo khả năng xử lý khi còn hàng. Với tồn 1.000 và 9 slot, các đơn mua thành công tập trung trong lúc khởi động. Trong 60 giây đo chính, số đơn mới thành công bằng 0. TPS lúc này không đại diện cho tốc độ bán hàng.
Sau khi cạn, P1 kiểm tra một dòng, còn P2 có thể dò cả 9 slot. Trên MySQL, nhóm ghi nhận 11.553–11.753 deadlock trong 60 giây. Các giao dịch dò vòng từ điểm khác nhau có thể giữ khóa theo thứ tự ngược nhau. Đây là giả thuyết cần xác nhận bằng nhật ký khóa. Nhóm đề xuất đo từ đơn đầu tiên, thử gom theo thứ tự cố định khi gần cạn và ngừng dò sau khi xác nhận hết hàng.
Nhóm xin thu hẹp kết luận. Mức 9,9 lần là chênh lệch TPS giữa hai cấu hình đồng thời thay đổi cách lưu đơn và phạm vi giao dịch. Số liệu này chưa tách được phần đóng góp của từng yếu tố. Khi ứng dụng chết sau lúc trừ kho và trước lúc ghi đơn, bản nhúng không có giao dịch đa tài liệu đã vi phạm luật khớp sổ.
Để tách tác động, nhóm đề xuất thêm bản nhúng vẫn giữ giao dịch đa tài liệu. So với bản lưu dòng đơn riêng có giao dịch, ta đo ảnh hưởng của nhúng. So với bản nhúng bỏ giao dịch, ta đo ảnh hưởng của việc bỏ giao dịch trên cùng mô hình. Cả ba phải chạy cùng tải và cùng kịch bản ngắt ứng dụng.

### Slide 21. NHÓM 19 — Có bao nhiêu hàng bị kẹt giữa các slot?

**Câu hỏi gốc**

Câu hỏi nhóm 19 (phụ): Ở Mục 2.4, chia slot (N = 27) giúp thông lượng tăng 5,9–8,5 lần, nhưng nhóm cũng nêu rằng gần hết hàng có thể báo hết hàng dù tổng các slot vẫn đủ. Các lượt đo tốc độ dùng tồn 10⁹, còn lượt kiểm hết hàng chỉ dùng N = 9. Vậy nhóm có đo lượng hàng bị kẹt trong các slot không, và với tồn kho nhỏ như Flash-sale thực tế thì mức tăng này còn giữ được không?

*Dùng Bảng 5 với ví dụ ở slide 10. Phân biệt số dư có thể có và số hàng thực tế bị từ chối.*

Chưa đo trực tiếp lượng hàng bị kẹt tại từng lần từ chối và chưa có bằng chứng mức tăng 5,9–8,5 lần còn giữ được với tồn nhỏ. Mức này thuộc cấu hình 27 slot kèm cấp mã đơn theo lô khi tồn lớn. Lượt tồn 1.000 chỉ thử 9 slot. Sổ cuối khớp vẫn có thể che khuất việc từ chối nhầm giữa đợt bán.
Ví dụ còn [2, 1, 1], khách mua 3 sẽ bị từ chối dù tổng còn 4. Với q = 10, nếu không slot nào đủ thì 27 slot còn tối đa 243 chiếc, còn 9 slot tối đa 81 chiếc. Đó là cận lý thuyết cho yêu cầu cụ thể, không phải lượng tồn kẹt đã đo. Khách mua ít hơn vẫn có thể lấy số hàng đó.
Nhóm đề xuất so sánh 3, 9 và 27 slot với P1, ghi số dư nhất quán lúc từ chối, đếm đơn bị từ chối giả và thử trừ nhiều slot trong cùng giao dịch.

