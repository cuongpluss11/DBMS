# Flash-sale trên MySQL, MongoDB và TiDB · Kịch bản v9

**19 slide chính · 13 phút · 1 người trình bày · 4 slide phản biện ngoài giờ trình bày**

Bắt đầu mỗi slide bằng câu in đậm ở mục **Câu dẫn đề xuất**, sau đó nói tiếp các đoạn bên dưới. Câu dẫn đã nằm trong thời lượng của từng slide. Chữ nghiêng là gợi ý thao tác khi trình bày. Tên mục báo cáo dùng để tra cứu khi tập.

## Mốc tập nói

| Thời điểm | Vừa hoàn thành | Chuyển sang |
| --- | --- | --- |
| 01:50 | Bốn câu hỏi nghiên cứu | So sánh kiến trúc |
| 04:30 | Ba luật tồn kho | Chẩn đoán nghẽn |
| 06:55 | Kiểm chứng khi ứng dụng gặp sự cố | Chia slot và cấp mã theo lô |
| 10:05 | Mở rộng TiKV và chi phí sao chép | Đổi lược đồ |
| 12:15 | Đóng góp và liên hệ thực tiễn | Tổng kết bốn câu hỏi |
| 12:50 | Tổng kết | Cảm ơn |
| 13:00 | Kết thúc | Giữ màn hình ở slide 19 |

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

*Chỉ hình 11/11, đi lần lượt qua ba vấn đề rồi dừng ở thanh đáy giới thiệu ba hệ.*

#### Câu dẫn đề xuất

**Hãy hình dung khoảnh khắc 0 giờ ngày 11/11: hàng nghìn người cùng bấm mua một món hàng giới hạn.**

Tầng cơ sở dữ liệu lập tức đối mặt ba bài toán sống còn.

Một là nghẽn ghi: trăm người chen sửa một dòng tồn kho nên phải chờ khóa hoặc thử lại.

Hai là đúng đắn: không bán vượt kho, không tạo đơn trùng kể cả khi ứng dụng dừng giữa chừng.

Ba là vận hành: thêm máy, tăng bản sao hay đổi cấu trúc bảng lúc đang bán tác động ra sao?

Nhóm đặt ba trường phái MySQL, MongoDB và TiDB lên cùng bàn cân.

### Slide 4. Mục tiêu và câu hỏi nghiên cứu

**01:20–01:50 (30 giây)** · Phần 2, mục tiêu nghiên cứu

*Chỉ lần lượt bốn khung câu hỏi theo đúng thứ tự sẽ tổng kết ở Slide 18.*

#### Câu dẫn đề xuất

**Ba bài toán đó dẫn đến bốn câu hỏi, với mục tiêu chốt nhiều đơn hơn mà vẫn đúng kho.**

Một, vì sao chậm khi cùng mua một món?

Hai, làm sao phá nghẽn mà vẫn trừ đúng hàng, không trùng đơn?

Ba, trên TiDB, thêm máy và bản sao ảnh hưởng tốc độ ghi ra sao?

Bốn, cách cập nhật đơn cũ nào ít gián đoạn bán hàng nhất?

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

### Slide 13. Cấp mã theo lô và điều tiết giao dịch

**07:50–09:00 (70 giây)** · Mục 2.4.2 đến 2.4.4 và 2.3.3

*Dành 35 giây đầu cho bảng cấp mã theo lô (dịch chuyển nút thắt), 35 giây sau đi nhanh ba hàng bảng dưới.*

#### Câu dẫn đề xuất

**Khi chia nhỏ tồn kho, một nút cổ chai thứ hai lập tức lộ ra: bộ đếm mã đơn dùng chung.**

Ứng dụng xin trước lô 50 mã rồi tự cấp dần. Bảng trên: ở 1 slot trên MySQL, cấp lô chưa giúp vì vẫn kẹt tồn kho. Nhưng ở 9 slot, cả ba hệ đều bứt phá: MySQL tăng 23%, MongoDB 51%, TiDB 34% — và tới 150% khi mua lệch.

Bảng dưới là ba kỹ thuật khác kèm đánh đổi.

Điều tiết thích ứng cho kết quả ngược nhau: MongoDB cắt p99 từ 327 xuống 67 mili giây; còn MySQL đặt ngưỡng 500 mili giây thấp hơn độ trễ tự nhiên nên từ chối sớm, giảm 48% TPS.

Thủ tục lưu sẵn giúp MySQL bớt vòng mạng lúc giữ khóa, tăng 69% đơn.

MongoDB nhúng nhanh gấp gần 10 lần nhưng bỏ giao dịch nhiều tài liệu, chết giữa chừng sẽ lệch sổ kho.

### Slide 14. Mở rộng TiKV và chi phí sao chép trên TiDB

**09:00–10:05 (65 giây)** · Mục 2.5.1 và 2.5.3

*So hai cặp cột trái, rồi hai cặp cột phải; 15 giây cuối chỉ khung sao chép góc phải dưới.*

#### Câu dẫn đề xuất

**Sang câu hỏi ba về TiDB: thêm máy lưu trữ TiKV và thêm bản sao chịu lỗi tác động thế nào?**

Trong TiDB, một dòng tồn kho nằm gọn trong một Region trên duy nhất một máy TiKV. Vì thế ở hai cặp cột trái, nếu giữ một dòng tồn, tăng từ một lên ba TiKV chỉ nhích nhẹ 1,22 đến 1,29 lần.

Sang hai cặp cột phải: khi đã chia 27 slot để rải 136 Region đều lên ba máy, thêm máy mới phát huy tác dụng, đẩy TPS tăng 2,51 đến 2,64 lần. Còn mức 3,44 đến 3,80 lần là hiệu ứng gộp cả chia slot lẫn thêm máy.

Ở góc phải dưới, tăng từ một lên ba bản sao làm TPS giảm 25 đến 47% ở tải ghi phân tán, do mỗi TiKV chỉ có 2 vCPU phải gánh thêm đồng bộ nhật ký Raft.

### Slide 15. Đổi lược đồ khi đang bán hàng

**10:05–11:00 (55 giây)** · Mục 2.6

*Chỉ thanh đỏ 57 giây và thanh xanh 2 giây trên biểu đồ, rồi lướt bảng ba chiến lược và quy trình ở đáy.*

#### Câu dẫn đề xuất

**Câu hỏi cuối: đang mở bán mà thêm cột giảm giá cho gần ba triệu dòng đơn cũ thì làm sao không treo web?**

Trên MySQL có bẫy khóa siêu dữ liệu: chỉ một giao dịch đọc mở 60 giây là lệnh thêm cột chặn dây chuyền mọi đơn mới, đóng băng 57 giây như thanh đỏ. Đặt giới hạn chờ khóa 3 giây rồi thử lại rút thời gian dừng còn 2 giây.

Với cập nhật đơn cũ trên Docker: chạy liên tục làm MySQL giảm 53% TPS, p99 vọt 22,2 giây; chờ khách đọc mới sửa làm chậm lần đọc đầu.

Cập nhật lô 1.000 dòng, nghỉ 20 mili giây giữ TPS cao nhất, giảm đỉnh p99 25,5 lần, cuối cùng đối soát dữ liệu.

### Slide 16. Khuyến nghị triển khai và giới hạn nghiên cứu

**11:00–11:35 (35 giây)** · Mục 2.5.2, 2.5.3 và 2.7.2 đến 2.7.3

*Chỉ dãy số [2, 1, 1] ở hàng giữa, dừng một nhịp ngắn rồi chốt hai giới hạn cuối.*

#### Câu dẫn đề xuất

**Hiệu quả chia slot phụ thuộc lớn vào lượng hàng còn lại.**

Khi hàng còn nhiều, chia slot chốt thêm rất nhiều đơn. Nhưng khi cạn dần — ví dụ các slot còn 2, 1 và 1 chiếc — tổng còn 4 nhưng khách mua 3 vẫn bị từ chối nhầm.

Cần đếm tỉ lệ từ chối nhầm và gom nhiều slot khi kho cạn. Ngoài ra, đơn nhiều kho chưa tách được khỏi nhiễu, và thử lỗi chưa gồm chết máy chủ cơ sở dữ liệu.

### Slide 17. Đóng góp và liên hệ thực tiễn

**11:35–12:15 (40 giây)** · Mục 2.7.4 và Kết luận

*Nêu gọn đóng góp bên trên, sau đó đi qua ba ví dụ Shopify, Shopee và Alibaba Cloud.*

#### Câu dẫn đề xuất

**Kết quả thực nghiệm khớp rõ với kinh nghiệm của các nền tảng lớn.**

Đề tài đóng góp bộ sinh tải công bằng, chương trình đối soát ba luật và kịch bản tái hiện lỗi trùng đơn.

Đối chiếu thực tế: Shopify tách tồn kho nhiều dòng trên MySQL — cùng nguyên lý chia slot. Shopee mở rộng TiDB, khớp bài học phân tán khóa trước khi thêm máy. Còn với Alibaba Cloud tách trừ kho Tair khỏi ghi đơn, luôn cần đối soát khi chết giữa chừng.

Các số đo chạy trên hạ tầng thử nghiệm riêng.

### Slide 18. Tổng hợp kết quả theo câu hỏi nghiên cứu

**12:15–12:50 (35 giây)** · Mục 2.7.1

*Chỉ nhanh lần lượt bốn hàng, nói câu chốt ngắn gọn, không đọc lại cả bảng.*

#### Câu dẫn đề xuất

**Xin chốt lại bốn câu hỏi đầu bài.**

Một, nghẽn do tranh ghi một dòng tồn: MySQL chờ khóa, MongoDB bão xung đột, TiDB dồn Region nóng.

Hai, chia slot kèm cấp mã lô tăng 6,4 đến 8,5 lần đơn; đúng kho nhờ trừ nguyên tử và mã duy nhất.

Ba, với TiDB hãy phân tán dữ liệu trước khi thêm máy, tính chi phí 25 đến 47% của ba bản sao.

Bốn, đổi lược đồ nên giới hạn chờ khóa rồi chuyển theo lô 1.000 dòng.

### Slide 19. Cảm ơn cô và các bạn!

**12:50–13:00 (10 giây)** · Kết luận

*Giữ màn hình ở trang cảm ơn, mỉm cười mời câu hỏi.*

#### Câu dẫn đề xuất

**Cảm ơn cô và các bạn đã lắng nghe! Em xin mời cô và các bạn đặt câu hỏi ạ.**

## Phản biện ngoài 13 phút

Chọn đúng slide tương ứng với câu hỏi của giảng viên hoặc nhóm phản biện. Slide 21 có hai phần trả lời độc lập.

### Slide 20. Kiểm chứng bán vượt tồn kho khi đọc rồi ghi đè

**NHÓM 11** · Mục 2.3.1

*Chỉ hai cột Đã bán và Vượt tồn. Nhấn mạnh sự khác biệt giữa "tồn không âm" và "bán đúng số hàng".*

#### Câu dẫn đề xuất

**Điểm cốt lõi cần phân biệt ở đây là tồn kho không âm chưa đồng nghĩa với việc không bán vượt tồn.**

Trên bảng đối soát với tồn đầu 1.000 sản phẩm, cả ba hệ đều kết thúc ở tồn cuối bằng 0. Nhưng khi cộng trực tiếp từ sổ đơn hàng đã chốt, MySQL đã bán tới 7.629 sản phẩm và TiDB bán 7.586 sản phẩm — tức là bán vượt hơn 6.500 sản phẩm.

Nguyên nhân là trong cách đọc rồi ghi đè, lệnh đọc thường lấy ảnh chụp cũ không khóa, còn lệnh cập nhật lại ghi đè giá trị tuyệt đối mà ứng dụng đã tính nên các giao dịch xóa mất kết quả trừ của nhau. Riêng MongoDB giao dịch không bị vì WiredTiger phát hiện xung đột ghi trên cùng tài liệu, hủy giao dịch đến sau để ứng dụng đọc lại từ đầu. Kết luận này gắn với cách ghi và cấu hình cụ thể trong bảng.

### Slide 21. Ngưỡng điều tiết và hiệu quả thêm TiKV

**NHÓM 18** · Mục 2.4.3 và 2.5.1

*Dùng bảng trái cho câu hỏi về điều tiết trên MySQL, bảng phải cho câu hỏi về hiệu quả thêm TiKV.*

#### Câu dẫn đề xuất

**Đây là hai phép so sánh độc lập: một về ngưỡng điều tiết trên MySQL, và một về tách riêng lợi ích thêm máy trên TiDB.**

**Điều tiết trên MySQL**

Ở bảng bên trái, p99 là mốc thời gian mà 99% yêu cầu đã hoàn thành. Khi chưa bật điều tiết, p99 tự nhiên của MySQL ở tải cao đã là 1.736 mili giây. Vì vậy, đặt ngưỡng 500 mili giây khiến bộ điều tiết hiểu nhầm hệ thống quá tải và từ chối quá sớm, làm TPS giảm 48%. Khi nới ngưỡng lên 2.000 mili giây, TPS phục hồi về 2.034 — ngang mức ban đầu.

**Thêm máy lưu trữ cho TiDB**

Ở bảng bên phải, muốn đo riêng lợi ích của việc thêm máy từ một lên ba TiKV thì phải giữ cố định cách lưu tồn kho: với một dòng tồn chỉ tăng 1,22 đến 1,29 lần, còn khi cùng dùng 27 slot thì tăng 2,51 đến 2,64 lần. Mức 3,44 đến 3,80 lần là hiệu ứng gộp khi thay đổi đồng thời cả hai yếu tố.

### Slide 22. Giới hạn của chia slot khi gần hết hàng

**NHÓM 1** · Mục 2.4.1 và 2.7.3

*Đối chiếu trực tiếp cột Khởi động (30 giây) với cột Đo chính (60 giây).*

#### Câu dẫn đề xuất

**Điểm mấu chốt để đọc đúng bảng này là toàn bộ 1.000 sản phẩm đã bán hết ngay trong 30 giây khởi động.**

Chính vì kho đã cạn trước khi vào pha đo chính, nên trong 60 giây đo chính số đơn thành công bằng 0 — hoàn toàn không phải do chia slot không bán được hàng.

Tuy nhiên, bảng này cũng phơi bày một chi phí thật của chia slot lúc kho cạn: mỗi yêu cầu mới phải dò vòng qua cả 9 slot trước khi bị từ chối, trong khi cách một dòng chỉ kiểm tra đúng một dòng. Việc dò nhiều slot đồng thời làm số lần khóa chéo tăng mạnh lên hơn 11.500 lần, dù để khẳng định nguyên nhân sâu hơn cần phân tích thêm nhật ký khóa. Vì vậy, để đánh giá pha gần hết hàng cần đo ngay từ đơn đầu tiên chứ không bỏ qua pha khởi động.

### Slide 23. Phân mảnh tồn kho và nguy cơ từ chối nhầm

**NHÓM 19** · Mục 2.4.1 và 2.7.3

*Giải thích ví dụ [2, 1, 1] ở cuối trước cho người nghe hình dung, sau đó mới chốt công thức và hàng cuối của bảng.*

#### Câu dẫn đề xuất

**Cần phân biệt rạch ròi giữa cận trên lý thuyết có thể bị kẹt với lượng hàng thực tế còn lại lúc khách bị từ chối.**

Hãy xem ví dụ ở dưới: ba slot lần lượt còn 2, 1 và 1 chiếc. Tổng kho vẫn còn 4 chiếc, nhưng khách cần mua 3 chiếc sẽ bị từ chối vì không slot nào một mình đủ 3. Trong khi đó, khách mua 1 chiếc vẫn mua được bình thường.

Các số trong bảng là giới hạn xấu nhất theo lý thuyết: với N slot và đơn mua q chiếc, nếu không slot nào đủ thì mỗi slot còn tối đa q trừ 1 chiếc. Chẳng hạn với 27 slot và đơn mua 10 chiếc, tối đa là 243 chiếc có thể bị kẹt đối với đơn đó. Để biết con số thực tế tại thời điểm từ chối, hệ thống cần ghi nhật ký số dư từng slot ngay lúc đơn bị báo hết hàng.
