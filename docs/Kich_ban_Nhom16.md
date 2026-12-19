# Kịch bản thuyết trình Nhóm 16 — DBMS

Thời lượng: **20:00** (29 slide trình bày). 6 slide hỏi đáp để dự phòng, không tính vào thời lượng. Các mốc là phân bổ dự kiến; nên tập thử một lượt với đồng hồ.

Nguồn: Báo cáo chính Nhóm 16 (mục 2.2–2.7); tài liệu cải tiến MRVs/Chiller chỉ dùng cho nội dung đề xuất chưa thực nghiệm.

## Slide 01. Mở đầu và giới thiệu đề tài
**00:00–00:15 (15 giây)**

Kính thưa cô và các bạn, bài toán khó nhất của Flash-sale là chốt đơn thật nhanh nhưng tuyệt đối không sai tồn kho.

Em đại diện nhóm 16 trình bày đề tài tối ưu giao dịch Flash-sale trên ba kiến trúc: MySQL (RDBMS), MongoDB (NoSQL) và TiDB (NewSQL).

## Slide 02. Nội dung trình bày
**00:15–00:30 (15 giây)**

Bài trình bày đi theo mạch từ bài toán thực tế đến cơ chế nội tại của từng DBMS.

Từ thiết kế đo công bằng, nhóm chẩn đoán nghẽn, kiểm chứng tính đúng đắn ACID, các giải pháp giảm nghẽn, kiến trúc phân tán TiDB, đổi lược đồ trực tuyến rồi chốt khuyến nghị.

## Slide 03. Bài toán Flash-sale lúc 0 giờ ngày 11/11
**00:30–01:10 (40 giây)**

Hãy hình dung 0 giờ ngày 11/11: hàng nghìn người cùng bấm mua một mặt hàng giới hạn.

Xung đột ghi cực đoan này tạo ra ba bài toán rất thật về DBMS. Một là nghẽn cổ chai: hàng trăm giao dịch tranh sửa cùng một dòng tồn kho làm TPS sập mạnh, độ trễ tăng vọt. Hai là bán vượt kho và trùng đơn: kho còn 10 nhưng chốt 12, hoặc ứng dụng dừng đúng lúc DB vừa commit khiến khách bấm lại thành hai đơn trùng. Ba là vận hành: thêm server có tự nhanh hơn không, bật bản sao chịu lỗi tốn bao nhiêu tốc độ, và thêm cột cho bảng gần ba triệu dòng sao cho không treo web? Nhóm đặt MySQL, MongoDB và TiDB lên cùng bàn cân tài nguyên để kiểm chứng.

## Slide 04. Mục tiêu và câu hỏi nghiên cứu
**01:10–01:35 (25 giây)**

Ba bài toán đó dẫn tới bốn câu hỏi gắn trực tiếp với các cơ chế cốt lõi của DBMS.

Một, vì sao chậm khi cùng mua một món? Hai, làm sao phá nghẽn để chốt thêm đơn mà vẫn trừ đúng kho, không trùng đơn? Ba, trên TiDB, thêm máy TiKV, giao dịch liên phân vùng và thêm bản sao chịu lỗi tác động ra sao đến tốc độ ghi? Bốn, đổi lược đồ khi đang bán hàng thế nào để ít chặn nhất?

## Slide 05. So sánh kiến trúc MySQL, MongoDB và TiDB
**01:35–02:25 (50 giây)**

Cả ba hệ đều dùng MVCC để đọc không chặn ghi, nhưng Flash-sale là xung đột ghi với ghi nên cơ chế bên trong phản ứng hoàn toàn khác nhau.

MySQL 8.4 dùng InnoDB dạng B+Tree đơn nút: khi tranh sửa một dòng, khóa hai pha 2PL cấp dòng buộc giao dịch đến sau xếp hàng chờ. MongoDB 8.0 dùng WiredTiger lưu tài liệu BSON: thay vì xếp hàng dài, nó phát hiện xung đột ghi ở cấp tài liệu bằng WriteConflict, hủy giao dịch đến sau bắt thử lại. TiDB 8.5 tách tầng SQL khỏi tầng lưu trữ TiKV, dùng PD cấp dấu thời gian toàn cục TSO, Multi-Raft quản lý từng Region và giao dịch phân tán Percolator 2PC — nên hiệu năng phụ thuộc tải ghi có rải đều nhiều Region hay dồn một điểm nóng.

## Slide 06. Thiết kế tải giao dịch tùy biến từ TPC-C
**02:25–03:10 (45 giây)**

Để so sánh công bằng ba kiến trúc, nhóm xây dựng bộ sinh tải chung kế thừa chín bảng của chuẩn TPC-C.

Tải gồm 50% đặt đơn từ một đến năm món và 50% thanh toán; nhóm tắt tự bù hàng để đo được lúc kho cạn. Độ tập trung quét từ mua đều, mua lệch Zipf, đến tất cả cùng mua một món.

Bảng dưới chỉ hai nút thắt ghi tự nhiên: cột stock.s_quantity khi nhiều đơn tranh mua cùng một món, và bộ đếm mã đơn district.d_next_o_id khi mọi đơn cùng khu vực phải xin số thứ tự từ chung một dòng.

## Slide 07. Hạ tầng thực nghiệm và quy trình đo
**03:10–03:55 (45 giây)**

Để không hệ nào có lợi thế ảo, cả ba được khóa chặt cùng ngân sách tài nguyên và cùng độ bền dữ liệu.

Trên AWS, máy tạo tải 16 vCPU chạy tách riêng. Mỗi hệ có 24 vCPU, 60 GiB RAM và tổng 3 GiB bộ đệm — gồm 3 GiB InnoDB buffer pool, 3 GiB WiredTiger cache, hoặc 3 TiKV mỗi nút 1 GiB (kèm TiDB Server 16 vCPU để tầng SQL không nghẽn).

Quan trọng nhất, cả ba đều ép ghi bền xuống đĩa trước khi báo commit: MySQL đồng bộ redo log và binlog; MongoDB bật majority và journal; TiKV đồng bộ nhật ký Raft. Mỗi lượt khôi phục sạch dữ liệu, làm nóng 30 giây, đo 60 giây, lặp ba lần lấy trung vị TPS và đếm riêng số đơn thành công.

## Slide 08. Ba luật tồn kho kiểm định tính đúng đắn
**03:55–04:40 (45 giây)**

Với cơ sở dữ liệu giao dịch, nhanh mà sai sổ là vô nghĩa — mọi lượt đo đều phải vượt qua ba luật tồn kho tự động.

Luật một là tồn kho không âm trên từng dòng hoặc từng slot, nhưng riêng luật này chưa đủ. Luật hai là khớp sổ: tổng bán trên chi tiết đơn phải bằng đúng lượng kho giảm — đây là luật bắt sống mất cập nhật. Luật ba là không trùng đơn hay trùng thanh toán khi gửi lại cùng request_id.

Nhóm tách tồn đầu 10^9 để đo thuần tốc độ và tồn 1.000 để quan sát lúc kho cạn. Trong 839 lượt AWS, 825 lượt đạt tuyệt đối; cả 14 lượt sai đều là mẫu đọc rồi ghi đè cố tình tái hiện lỗi.

## Slide 09. Chẩn đoán nghẽn khi cùng mua một mặt hàng
**04:40–05:35 (55 giây)**

Trở lại câu hỏi một: khi 64 khách cùng mua một món, hệ thống nghẽn do cơ chế nội bộ nào?

Biểu đồ trái cho thấy TPS cả ba hệ tụt chỉ còn 27 đến 36% so với mua đều, nhưng bản chất ở bảng dưới hoàn toàn khác nhau. MySQL giữ tỷ lệ hủy 0% nhưng xếp hàng im lặng: khóa dòng 2PL khiến 97% thời gian khách là chờ khóa. MongoDB rơi vào bão WriteConflict với 75.207 lỗi mỗi lượt, 40,4% phải thử lại; cộng backoff lũy thừa kéo p99 quanh 340 mili giây. TiDB dùng khóa bi quan nên 0% hủy; tải ghi dồn vào một Region Leader nóng (nhóm ghi chú thời gian chờ riêng tại từng Region chưa đo trực tiếp).

Bảng phải lộ ra bẫy TPS ảo: trên MongoDB từ 64 lên 256 khách, TPS tăng 71,3% nhưng đơn mua thật giảm 7,9%, vì Payment không tranh kho chen vào kéo tổng TPS lên.

## Slide 10. Đọc rồi ghi đè: nguy cơ Lost Update
**05:35–06:20 (45 giây)**

Đầu tiên, nhóm xét mẫu đọc rồi ghi đè. Kho có 5 sản phẩm, hai khách đều muốn mua 4. Hai lệnh SELECT thường không khóa dòng để bảo vệ giá trị đã đọc, nên cả A và B đều thấy 5 và tính ra 1. Khi A UPDATE, DB xin khóa dòng rồi ghi 1. B đến sau phải chờ. Khi A commit, B lấy khóa nhưng vẫn ghi con số 1 đã tính từ snapshot cũ. Khóa chỉ tuần tự hóa hai lần ghi, chứ không làm phép tính của B trở lại đúng. Hai đơn đã bán 8 sản phẩm, trong khi tồn chỉ giảm 4. Đây là Lost Update. Luật tồn không âm vẫn đạt, nhưng luật khớp sổ thất bại.

## Slide 11. Lost Update: kết quả kiểm chứng
**06:20–06:55 (35 giây)**

Kết quả trên AWS với tồn 1.000 cho thấy vấn đề rất rõ: MySQL ghi bán 7.629 chiếc, còn TiDB ghi bán 7.586, trong khi cả hai đều báo tồn cuối 0. MongoDB có giao dịch ghi đúng 1.000 vì khi tài liệu bị sửa bởi giao dịch khác, giao dịch đến sau có thể bị hủy và phải đọc lại. Cách sửa chung là trừ tồn có điều kiện trong một câu lệnh nguyên tử, hoặc lấy khóa từ lúc đọc. Không thể chỉ kiểm tra kho âm để kết luận không oversell.

## Slide 12. Mất ACK sau COMMIT: nguy cơ trùng đơn
**06:55–07:35 (40 giây)**

Tiếp theo là trường hợp cơ sở dữ liệu thực hiện đúng nhưng phản hồi bị mất. Khách gửi yêu cầu R, ứng dụng trừ kho, ghi đơn rồi gửi COMMIT. DB chốt bền vững và xác nhận về ứng dụng. Ngay sau đó tiến trình có thể chết, nên khách không nhận được ACK. Từ góc nhìn khách hàng, không thể biết R đã thành công hay chưa. Khách gửi lại cùng R. Nếu xử lý như một đơn mới thì có khả năng trừ thêm kho hoặc ghi thêm thanh toán. Luồng an toàn phải truy vấn lại R trong DB và trả kết quả đã có, không tạo đơn thứ hai.

## Slide 13. Chống trùng đơn: cơ chế và kết quả
**07:35–08:15 (40 giây)**

Nhóm sử dụng ba lớp bảo vệ: giao dịch nguyên tử cho kho và đơn, ràng buộc duy nhất trên request_id, và tra cứu request_id trước khi retry. Kết quả TiDB trên AWS: trong 76 và 95 lần dừng đúng cửa sổ sau ghi, không có đơn hay thanh toán trùng. Khi tắt UNIQUE và tra cứu, 107 lần dừng sinh 51 đơn trùng và 56 thanh toán trùng. Đối chứng âm này cho thấy bộ kiểm tra có thể phát hiện lỗi. Kết quả không phải bằng chứng rằng hệ thống chịu mọi loại sự cố; nhóm mới tiêm lỗi tiến trình ứng dụng, chưa đo failover DB.

## Slide 14. Kỹ thuật chia slot tồn kho
**08:15–09:00 (45 giây)**

Bước sang nhóm giải pháp giảm nghẽn ở Mục 2.4 — mở đầu là kỹ thuật chia slot tồn kho.

Như hình bên phải, thay vì dồn 100 chiếc vào một bản ghi khiến hàng trăm luồng tranh chung một khóa dòng, một tài liệu hay một khóa Region, ta phân mảnh tồn kho thành N dòng độc lập gọi là slot, ví dụ 4 slot mỗi slot 25 chiếc. Khách A trừ ở slot 1, khách B trừ ở slot 2 chạy song song không chặn khóa nhau, tổng kho vẫn giảm chính xác còn 98.

Biểu đồ trái ở 64 khách mua một món lúc còn nhiều hàng: đối chứng 1 slot không nhanh hơn vì vẫn một khóa; lên 27 slot kèm lô 50 mã giúp TPS tăng 5,9 đến 8,5 lần và số đơn thành công gấp 6,4 đến 8,5 lần trên cả ba hệ, 100% đạt ba luật.

## Slide 15. Cấp mã đơn theo lô: dịch chuyển nút thắt
**09:00–09:40 (40 giây)**

Khi chia slot đã giải tỏa tranh khóa tồn kho, mọi đơn thuộc cùng quận vẫn phải lấy mã từ bộ đếm d_next_o_id. Bên trái, mỗi worker tăng bộ đếm một đơn vị để xin một mã; do đó nhiều worker xếp hàng trên cùng một dòng district. Bên phải, mỗi worker xin trước một lô 50 mã rồi cấp cục bộ, ví dụ worker một nhận 1 đến 50, worker hai nhận 51 đến 100. Số lần truy cập bộ đếm giảm tối đa 50 lần. Nếu worker dừng hoặc giao dịch hủy, có thể bỏ trống vài mã. Đây là đánh đổi chấp nhận được nếu nghiệp vụ chỉ yêu cầu duy nhất, không yêu cầu liên tiếp.

## Slide 16. Cấp mã theo lô: số liệu thực nghiệm
**09:40–10:15 (35 giây)**

Bảng này tách riêng tác dụng cấp lô. Khi còn một slot, MySQL và TiDB gần như không tăng TPS, vì vẫn kẹt ở dòng tồn kho chính; MongoDB tăng 21 phần trăm. Khi có 9 slot, cấp lô tăng thêm từ khoảng 1,2 đến 2,5 lần. Điểm rõ nhất là TiDB tải Zipf 0,9, tăng từ 912 lên 2.276 TPS. Đây là dịch chuyển nút thắt: khi giải quyết tài nguyên nóng thứ nhất, tài nguyên nóng thứ hai mới chi phối hiệu năng. Mọi lượt dùng lô vẫn đạt ba luật tồn kho.

## Slide 17. Tải vòng mở và bộ điều tiết AIMD
**10:15–10:55 (40 giây)**

Vòng đóng khiến client phải đợi yêu cầu trước xong mới gửi tiếp, nên khi DB chậm, tải đầu vào tự giảm. Vòng mở phát yêu cầu theo lịch cố định với 50 đến 120 phần trăm tải đỉnh. Yêu cầu đi vào hàng đợi hữu hạn, tối đa 64 trên một tiến trình. Nếu hàng đợi đầy, hệ thống trả busy ngay. Bộ AIMD giới hạn số giao dịch đồng thời vào điểm nóng. Mỗi giây, nếu p99 dịch vụ vượt 500 mili giây hoặc tỷ lệ hủy vượt 10 phần trăm, L giảm một nửa; nếu không thì tăng thêm một. Độ trễ kết quả tính cả chờ tại ứng dụng, nên thấy được chi phí dồn hàng đợi.

## Slide 18. Điều tiết AIMD: số liệu theo ngưỡng
**10:55–11:40 (45 giây)**

MongoDB tại tải 3.700 yêu cầu mỗi giây vẫn giữ xấp xỉ 3.700 TPS, nhưng p99 từ 327 giảm còn 67 mili giây, không từ chối yêu cầu. MySQL lại có p99 tự nhiên đã trên 500 mili giây. Ở tải 2.200 yêu cầu, ngưỡng thấp khiến bộ điều tiết liên tục cắt một nửa mà chỉ hồi thêm một mỗi giây, sinh hàng đợi, từ chối tới 50,5 phần trăm và TPS giảm 48 phần trăm. Khi nới ngưỡng 2 giây thì TPS phục hồi gần bằng không điều tiết. Vì vậy phải hiệu chỉnh theo độ trễ tự nhiên; chưa thấy lợi ích rõ trên MySQL và chưa đo trên TiDB.

## Slide 19. Cơ chế đặc thù của các DBMS
**11:40–13:05 (85 giây)**

Khép lại Mục 2.4, nhóm đo độc lập các cơ chế đặc thù từng động cơ lưu trữ ở 128 khách một món.

Trên MySQL (mốc legacy 375 TPS): thủ tục lưu sẵn chạy trong một lệnh CALL bỏ vòng mạng khi giữ khóa dòng, tăng thật 69% cả TPS lẫn đơn đặt (18.962 đơn), đổi lại logic dính DB. Ngược lại, NOWAIT là bẫy TPS ảo: 65% New-Order hủy tức thì Error 3572 làm đơn giảm 10% (10.052), TPS tăng 72% chỉ nhờ Payment. Khóa theo i_id không đổi ở đơn một món, tác dụng là tránh deadlock cho đơn nhiều món.

Trên MongoDB: mô hình nhúng bỏ giao dịch đa tài liệu đạt 8.354 TPS (×9,9), đơn chốt ×15,2 và p99 còn 30 mili giây nhờ tỷ lệ thử lại giảm 44,3% về 0%. Nhưng đánh đổi lớn: mất nguyên tử xuyên tài liệu, chết giữa trừ kho và ghi đơn lập tức làm lệch sổ.

Trên TiDB: khóa bi quan giữ 250 TPS (7.486 đơn, 0% hủy), còn lạc quan sụp xuống 22 TPS (chỉ 63 đơn) vì kiểm tra xung đột muộn ở pha Prewrite 2PC — kể cả tải nhẹ 32 khách vẫn thua hơn 5 lần (152 vs 798 TPS).

## Slide 20. Kiến trúc phân tán TiDB
**13:05–13:45 (40 giây)**

TiDB gồm ba tầng. Client gửi SQL tới TiDB Server, thành phần xử lý SQL không trực tiếp giữ dữ liệu. Placement Driver cấp timestamp TSO để giao dịch xác định thứ tự phiên bản và cung cấp thông tin vị trí Region. Dữ liệu thực nằm tại TiKV, được chia thành các Region. Mỗi Region có một leader nhận ghi và dùng Raft khi có nhiều bản sao. Một khóa tồn kho duy nhất chỉ thuộc một Region tại một thời điểm, do đó thêm máy không giúp hai giao dịch cùng ghi khóa đó song song. Muốn mở rộng phải thiết kế khóa để tải ghi thực sự rải ra nhiều leader.

## Slide 21. Mở rộng TiKV: cần phân tán tải ghi
**13:45–14:30 (45 giây)**

Số liệu tách ba tác động. Chỉ thêm máy khi vẫn giữ một dòng tồn, TPS chỉ tăng 1,22 đến 1,29 lần, CPU lệch giữa các store. Chỉ chia thành 27 slot trên một nút, TPS tăng 1,37 đến 1,44 lần nhưng CPU nút đã chạm trần. Khi đã chia slot, bổ sung từ một lên ba TiKV tăng thêm 2,51 đến 2,64 lần. Gộp cả hai, TPS tăng 3,44 đến 3,80 lần, với CPU cả ba nút cao. Thí nghiệm khóa chính orders cũng cho thấy AUTO_RANDOM giảm điểm nóng chèn cuối bảng ở tải đều. Bài học là tối ưu bố trí dữ liệu trước, rồi mới mua thêm máy.

## Slide 22. Giao dịch 2PC liên Region và kết quả
**14:30–15:30 (60 giây)**

Giao dịch nhiều Region sử dụng 2PC kiểu Percolator. Pha prewrite, TiDB lấy start_ts từ PD, gửi thay đổi tới khóa primary và secondary, kiểm tra xung đột, đặt khóa và ghi dữ liệu chưa chốt. Pha commit, lấy commit_ts, chốt primary để xác lập quyết định rồi hoàn tất secondary. Nếu chưa có quyết định commit, giao dịch có thể rollback. Đây là đường 2PC cơ bản, thực tế TiDB có Async Commit và 1PC khi đủ điều kiện. Bảng đo cho một kho thấy gom leader tốt hơn tách, 2.022 so với 1.459 TPS; chưa kết luận hơn PD tự quyết vì khoảng dao động chồng nhau. Với 2–4 kho, chưa quan sát chi phí liên phân vùng vượt nhiễu. Đơn một kho vẫn có thể ghi nhiều bảng và nhiều Region; chưa cô lập đường commit, nên không được coi bảng này là chi phí thuần 2PC.

## Slide 23. Đánh đổi 1–3 bản sao trên TiDB: hiệu năng và chịu lỗi
**15:30–16:25 (55 giây)**

Khép lại phần TiDB: bật 3 bản sao chịu lỗi rf=3 đánh đổi bao nhiêu tốc độ và bảo vệ được gì?

Nhóm đo đảo thứ tự rf=3 → rf=1 → rf=3 trên cùng cụm 3 TiKV (45 lượt hợp lệ) để loại nhiễu trôi hiệu năng. Cả 8/8 phép so sánh tải ghi phân tán đều cho thấy rf=3 giảm 25–47% TPS (còn 1 dòng nóng đảo chiều nên chưa kết luận).

Góc trái dưới chứng minh nút thắt nằm ở CPU TiKV chứ không phải đĩa: đĩa EBS chỉ bận 39–48%, còn Multi-Raft ở rf=3 nhân ba công việc ghi, đẩy commit_log tăng 39–61% (3,50 lên 4,87–5,62 ms) và CPU cả ba TiKV 2 vCPU chạm trần 197–200%.

Đánh đổi rất rõ: rf=1 chỉ làm mốc đo không dự phòng; rf=3 giảm 25–47% tốc độ để khi một bản sao hỏng, hai bản sao còn lại đủ đa số Raft 2/3 bầu Leader thay thế.

Đặc biệt lưu ý khung cảnh báo góc phải dưới: chịu lỗi sao chép rf=3 không phải sao lưu Backup. rf=3 chỉ thay thế khi một bản sao/nút gặp sự cố vật lý; nó không khắc phục được dữ liệu sai (lỗi logic hay xóa nhầm) vì dữ liệu sai lập tức đồng bộ sang cả ba bản sao — vẫn bắt buộc có sao lưu Backup / PITR riêng.

## Slide 24. Đổi lược đồ khi đang bán hàng
**16:25–17:05 (40 giây)**

Cuối cùng là bài toán đổi lược đồ: thêm trường giảm giá cho gần ba triệu dòng order_line khi khách vẫn mua hàng. MySQL hỗ trợ INSTANT, nhưng cần khóa metadata độc quyền. Khi có giao dịch đọc giữ 60 giây, ALTER chờ khóa và kéo theo chặn giao dịch mới, khiến đóng băng 57 giây. Đặt timeout 3 giây và retry giảm còn 2 giây. MongoDB linh hoạt schema, không cần ALTER để thêm field, nhưng createIndex với snapshot dài gây suy giảm TPS. TiDB Online DDL dùng trạng thái lược đồ trung gian và không làm đóng băng giao dịch mới trong phép đo này. Sau khi mở rộng schema, vẫn còn nhiệm vụ chuyển dữ liệu lịch sử.

## Slide 25. Chuyển dữ liệu cũ: so sánh và khuyến nghị
**17:05–18:00 (55 giây)**

Có ba chiến lược. Eager chạy liên tục nên hoàn thành nhanh nhất, nhưng giành khóa và I/O với mua hàng, khiến TPS MySQL giảm 53 phần trăm và TiDB giảm 42 phần trăm ở tải chuẩn. Batch 1.000 dòng, nghỉ 20 mili giây, giữ TPS trung vị cao nhất ở q bằng 25 phần trăm. Lazy cập nhật khi khách đọc bản ghi cũ, giữ p99 gần nền trên MongoDB và TiDB nhưng biến lần đọc đầu thành ghi; khi q cao chi phí tăng. Khuyến nghị là giới hạn chờ khóa, mở rộng online, chuyển theo batch nhỏ mặc định rồi đối soát và thu gọn. Số liệu này mới là thử sơ bộ Docker, không suy rộng thành bảo đảm production.

## Slide 26. Khuyến nghị triển khai và giới hạn nghiên cứu
**18:00–18:45 (45 giây)**

Hiệu quả chia slot gắn chặt với pha còn hàng — khi kho cạn dần cần chú ý hai mặt trái.

Một là phân mảnh cục bộ: ba slot còn 2, 1 và 1, tổng còn 4 nhưng đơn mua 3 vẫn bị từ chối oan. Hai là khi hết sạch hàng, phải dò nhiều slot nên từ chối chậm hơn cách một dòng. Vì vậy cần đo tỉ lệ từ chối nhầm, gom slot khi gần cạn và chặn sớm khi hết hàng. Hai giới hạn nghiên cứu là đơn 1–4 kho chưa tách khỏi nhiễu và tiêm lỗi mới dừng ở chết ứng dụng.

## Slide 27. Đóng góp và liên hệ thực tiễn
**18:45–19:15 (30 giây)**

Các quy luật đo được khớp rõ với kiến trúc thực tế của những sàn thương mại điện tử lớn.

Đề tài đóng góp bộ sinh tải công bằng cho ba hệ, chương trình đối soát ba luật tồn kho và kịch bản tiêm lỗi mất cập nhật cùng trùng đơn sau commit.

Đối chiếu thực tiễn: Shopify tách tồn kho nhiều dòng trên MySQL — cùng nguyên lý chia slot. Shopee mở rộng TiDB, khớp bài học phân tán khóa trước khi thêm TiKV. Còn Alibaba Cloud tách trừ kho Tair khỏi ghi đơn bất đồng bộ, phản ánh đúng đánh đổi bỏ đa giao dịch: rất nhanh nhưng bắt buộc có đối soát bù khi sự cố xảy ra.

## Slide 28. Tổng hợp kết quả theo câu hỏi nghiên cứu
**19:15–19:50 (35 giây)**

Em xin chốt lại bốn câu hỏi nghiên cứu đầu bài.

Một, nghẽn do tranh ghi một dòng nóng: MySQL chờ khóa 2PL, MongoDB bão WriteConflict, TiDB dồn một Region Leader nóng.

Hai, 27 slot kèm lô 50 mã tăng 6,4–8,5 lần đơn khi còn hàng; AIMD giảm mạnh p99 trên MongoDB nhưng nhạy ngưỡng trên MySQL; đúng kho nhờ trừ nguyên tử và UNIQUE(request_id).

Ba, trên TiDB cần phân tán khóa trước khi thêm TiKV (27 slot tăng 2,51–2,64×, gộp hai bước 3,44–3,80×), đơn nhiều kho chưa tách khỏi nhiễu 2PC, và phải tính chi phí 25–47% của 3 bản sao kèm Backup riêng cho lỗi dữ liệu sai.

Bốn, đổi lược đồ khi bán: TiDB không treo, MongoDB chịu áp lực ghim snapshot, MySQL giới hạn chờ MDL (57 xuống 2 giây), rồi chuyển dữ liệu lô 1.000 dòng nghỉ 20 mili giây.

## Slide 29. Cảm ơn cô và các bạn!
**19:50–20:00 (10 giây)**

Cảm ơn cô và các bạn đã lắng nghe phần trình bày của nhóm 16! Em xin mời cô và các bạn đặt câu hỏi ạ.

## Phản biện (ngoài 20 phút)

### Slide 30. Tồn kho không âm vẫn có thể bán vượt

NHÓM 11
Mục 2.3.1 · Hỏi đáp 1/6 · Chỉ cột Tồn cuối (đều bằng 0) đối chiếu ngay với hai cột Đã bán và Vượt tồn.
Có bán vượt: tồn kho không âm chưa đồng nghĩa với việc không bán vượt tồn.
Trên bảng đối soát với tồn đầu 1.000 sản phẩm, cả ba hệ đều kết thúc ở tồn cuối bằng 0. Nhưng cộng từ sổ đơn đã chốt, MySQL đã bán 7.629 sản phẩm và TiDB bán 7.586 sản phẩm — vượt hơn 6.500 sản phẩm.
Hãy hình dung kho còn 10, khách A mua 3 và khách B mua 5 cùng đọc thấy 10 do bước đọc không đặt khóa độc quyền lên bản ghi: dù lúc UPDATE có khóa dòng, A ghi 7 rồi B ghi đè 5, sổ bán ghi 8 nhưng kho chỉ giảm 5 thay vì còn 2. TiDB và MongoDB cùng đọc snapshot nhưng khác nhau ở lúc ghi: MongoDB phát hiện xung đột ghi, hủy giao dịch đến sau để đọc lại, còn MySQL và TiDB bi quan vẫn cho ghi đè. Cách sửa triệt để là trừ kho bằng một lệnh UPDATE có điều kiện.

### Slide 31. Chia slot: khuyến nghị cho pha còn hàng

NHÓM 1
Mục 2.4.1 và 2.7.3 · Hỏi đáp 2/6 · Đối chiếu cột Còn hàng bên trái (tăng 5,9–8,5 lần) với cột Hết hàng bên phải (số lượt từ chối giảm trên cả ba hệ).
Khuyến nghị chia slot dựa trên pha còn hàng, còn khi kho đã hết thì hành vi sẽ đảo ngược.
Khi còn hàng (64 khách, một món nóng), chia 27 slot kèm cấp mã đơn theo lô tăng tốc 5,9 đến 8,5 lần so với trừ có điều kiện.
Ngược lại, trong lượt tồn nhỏ 1.000 với 9 slot, khi kho đã cạn thì chia slot xử lý từ chối chậm hơn trên cả ba hệ — ví dụ TiDB giảm từ 21.000 xuống 2.400 lượt từ chối mỗi phút — vì mỗi yêu cầu phải dò hết cả 9 slot. Riêng MySQL phát sinh thêm khoảng 11.600 deadlock mỗi phút vì ở mức REPEATABLE READ vẫn giữ khóa trên slot không đủ hàng. Vì vậy thực tế nên chia slot lúc còn hàng và chặn sớm khi hết hàng; cơ chế chặn sớm này nhóm chưa đo.

### Slide 32. 9,9 lần: hai thay đổi cùng lúc

NHÓM 1
Mục 2.4.4 và 2.3.3 · Hỏi đáp 3/6 · Chỉ thẳng vào hàng Tỷ lệ thử lại (44,3% tụt xuống 0%) để giải thích nguyên nhân chính.
Mức tăng 9,9 lần trên MongoDB là kết quả của hai thay đổi cùng lúc: nhúng tài liệu và bỏ giao dịch nhiều tài liệu.
Nhóm chưa đo tách riêng từng yếu tố, nhưng bảng số liệu cho thấy nhiều khả năng phần lớn mức tăng đến từ việc bỏ giao dịch nhiều tài liệu, vì tỷ lệ yêu cầu phải thử lại giảm hẳn từ 44,3% xuống 0%, kéo số đơn thành công trong 60 giây từ 16.446 lên 250.616 đơn.
Tuy nhiên đánh đổi rất rõ: khi bỏ giao dịch đa tài liệu, nếu ứng dụng chết giữa bước trừ kho và bước ghi đơn thì kho đã giảm mà không có đơn tương ứng, vi phạm luật khớp sổ.

### Slide 33. Hàng kẹt trong slot và tồn kho nhỏ

NHÓM 19
Mục 2.4.1 và 2.7.3 · Hỏi đáp 4/6 · Nhấn mạnh rõ phần chưa đo thực tế trên DBMS, chỉ ví dụ [2, 1, 1] trước rồi đọc bảng cận lý thuyết.
Nhóm chưa đo lượng hàng kẹt thực tế và chưa chạy 27 slot với tồn kho nhỏ, nên không khẳng định mức tăng 5,9 đến 8,5 lần vẫn giữ nguyên.
Các lượt tồn 1.000 với 9 slot đều đúng cả ba luật, nhưng sau khi hết hàng thì chậm hơn trừ có điều kiện. Về phân mảnh, ví dụ ba slot còn 2, 1 và 1: tổng còn 4 nhưng khách mua 3 vẫn bị từ chối oan.
Bảng trên là cận trên lý thuyết N × (q − 1): khách cần mua 10 chiếc chỉ bị từ chối khi mọi slot đều còn tối đa 9 chiếc, tức tối đa 81 chiếc với 9 slot và 243 chiếc với 27 slot. Mô phỏng riêng (chưa chạy trên DBMS) cho trung vị lần từ chối oan đầu tiên xuất hiện khi kho còn 12 sản phẩm ở 9 slot và 40 sản phẩm ở 27 slot. Lưu ý hàng không bị kẹt vĩnh viễn vì các đơn nhỏ hơn vẫn mua được bình thường.

### Slide 34. Khả năng mở rộng TiDB khi thêm TiKV

NHÓM 18
Mục 2.5.1 · Hỏi đáp 5/6 · Đi theo ba hàng bảng từ trên xuống, kết hợp nêu chỉ số CPU ba TiKV để chứng minh tải đã trải đều.
Không hẳn là TiDB mở rộng kém — TiDB mở rộng được, với điều kiện thiết kế dữ liệu để trải đều tải ghi.
Nếu giữ một dòng tồn kho, toàn bộ lệnh ghi đi qua một Region và một Leader duy nhất nên CPU ba nút TiKV lệch rõ (66%, 123%, 63%) và thêm từ một lên ba TiKV chỉ tăng 1,22 đến 1,29 lần (616 lên 751 TPS).
Khi chia thành 27 slot, tải ghi dàn đều giúp cả ba nút TiKV cùng hoạt động sát trần (138%, 199%, 190% trên trần 200%), lúc này thêm từ một lên ba TiKV tăng 2,51 đến 2,64 lần (845 lên 2.121 TPS). Còn mức 3,44 đến 3,80 lần là hiệu ứng gộp khi thay đổi cả thiết kế dữ liệu lẫn số máy.

### Slide 35. Ngưỡng điều tiết trên MySQL

NHÓM 18
Mục 2.4.3 · Hỏi đáp 6/6 · Chỉ thẳng vào hàng Không áp dụng (p99 = 1.736 ms) so với hàng ngưỡng 500 ms (TPS giảm 48%, từ chối 50,5%).
Nhận định này đúng một phần: ngưỡng 500 mili giây không phù hợp với MySQL, chứ không hẳn thuật toán vô tác dụng trên mọi hệ.
Ở mức tải đặt 2.200 yêu cầu mỗi giây, ngay khi chưa điều tiết thì độ trễ p99 tự nhiên của MySQL đã là 1.736 mili giây. Do đó ngưỡng 500 mili giây liên tục bị vượt; mỗi lần vượt bộ điều tiết lại cắt một nửa số giao dịch đồng thời nhưng chỉ hồi phục cộng 1 mỗi giây, khiến giới hạn rơi sâu, từ chối 50,5% yêu cầu và làm TPS giảm 48%.
Khi nới ngưỡng lên 1.000 đến 2.000 mili giây, TPS phục hồi về gần mức chia slot (2.034 so với 2.041) chủ yếu vì bộ điều tiết ít can thiệp. Trong khi đó trên MongoDB ở 3.100 yêu cầu mỗi giây, cùng thuật toán này giảm rõ p99 từ 315 xuống 96 mili giây.
