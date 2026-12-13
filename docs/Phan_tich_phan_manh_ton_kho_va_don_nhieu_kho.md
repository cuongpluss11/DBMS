# Phân mảnh tồn kho và chi phí đơn nhiều kho
Nhóm 16 · Flash-sale | Đề xuất thực nghiệm từ MRVs và Chiller

**Ưu tiên sửa cách trừ tồn trước khi đổi cách đặt dữ liệu.** Giữ đường xử lý một slot khi còn nhiều hàng. Nếu slot được chọn không đủ, cho phép lấy phần còn thiếu từ các slot khác của cùng mặt hàng tại đúng kho cấp. Chỉ xác nhận đơn khi tất cả các dòng đều đủ. Sau đó đo xem việc chạm thêm slot có làm tăng chờ khóa và độ trễ liên phân vùng hay không.

Đề xuất này mở rộng P2 trong [báo cáo Nhóm 16, mục 2.4 và 2.5.2](https://docs.google.com/document/d/1tU7gd3bcrGCv_arTL-rF3N7Vuae5saAEt27wZFua1y8/edit). Các số đo AWS dưới đây thuộc thí nghiệm gốc. Phương án kết hợp chưa được kiểm thử trên DBMS trong phân tích này.

## 1. Vì sao đơn bị từ chối dù còn hàng?

Kho W1 còn bốn chiếc A trong ba slot [2, 1, 1]. Khách mua ba chiếc. [Hàm take_stock ở bản a054071](https://github.com/cuongpluss11/DBMS/blob/a054071a18e2bcdacc1577394c139ecce09ac7f5/src/flashsale/transactions/core.py#L108-L143) chọn ngẫu nhiên một slot rồi thử lần lượt theo vòng. Mỗi lần thử đều yêu cầu một slot tự cấp đủ ba chiếc. Cả ba lần đều thất bại. Đổi điểm bắt đầu hoặc thử lại cùng thuật toán vẫn cho cùng kết quả nếu tồn không đổi.

**Điều kiện hết hàng giả** tại một trạng thái nhất quán là `max(s) < q ≤ sum(s)`, với s là các số dư của cùng cặp kho và mã hàng, q là số lượng cần mua. Nếu số lượng nguyên, N slot có thể còn tới N × (q − 1) chiếc khi không slot nào đủ. Với q = 1, hiện tượng này không xảy ra. Đây là cận tại thời điểm xét, không phải lượng hàng chắc chắn bị bỏ lại cuối đợt bán.

Đơn bị từ chối không làm âm kho, không gây lệch sổ và không tạo đơn trùng. Vì vậy cả ba luật của nhóm vẫn có thể đạt VALID dù khách mất cơ hội mua hàng. Cần đo riêng khả năng cấp đủ hàng.

### Ba cấp độ cần phân biệt

**Slot** là phần số dư logic trong một kho. Gộp lượng từ nhiều slot vẫn tạo một dòng hàng và một kho cấp.

**Kho cấp** là nơi thực hiện nghĩa vụ giao hàng. Nếu kho W1 thiếu thật, việc lấy thêm từ W2 đòi hỏi quy tắc phân bổ, phí giao và thời hạn giao riêng. Mặc định giữ kho đã chỉ định cho mỗi dòng.

**Region và TiKV** mô tả nơi lưu và xử lý các khóa. Một kho có thể ghi nhiều Region do các bảng và chỉ mục khác nhau. Nhiều Region có thể có leader trên cùng một TiKV. Do đó cần đếm riêng số kho, Region và máy tham gia.

## 2. MRVs giải quyết phần tồn bị chia nhỏ thế nào?

Nuno Faria và José Pereira, [MRVs: Enforcing Numeric Invariants in Parallel Updates to Hotspots with Randomized Splitting](https://doi.org/10.1145/3588723), 2023, mục 2.3–2.6, Hình 1 và mục 5.3–5.4. Tác giả biểu diễn một giá trị bằng tổng của nhiều bản ghi. Mỗi bản ghi giữ một phần số dư không âm. Các giao dịch chọn các phần khác nhau có thể cập nhật song song.

### Điểm khác biệt quyết định so với P2

MRV đặt các bản ghi trên một vòng khóa thưa. Giao dịch sinh khóa ngẫu nhiên, tìm khóa hiện hữu đầu tiên bằng hoặc lớn hơn nó và quay về đầu nếu cần. Cách này cho phép thêm hoặc bớt bản ghi mà không phải đọc bộ đếm số slot dùng chung trên mỗi lần mua.

Phép `sub` trừ tối đa phần hiện có rồi chuyển phần còn thiếu sang bản ghi kế tiếp. Với [2, 1, 1] và q = 3, lấy 2 ở slot đầu, lấy 1 ở slot thứ hai, dừng tại [0, 0, 1]. Nếu đi hết vòng vẫn thiếu thì hủy toàn bộ giao dịch. Tính đúng đắn dựa vào DBMS phát hiện xung đột ghi và hoàn tác các thay đổi dở dang. Một lần đọc tổng rồi ghi đè từ dữ liệu cũ có thể làm mất cập nhật.

**Chi phí phát sinh.** Khi số dư nhỏ, một lần trừ có thể phải duyệt N slot. Đọc tổng cũng tốn công hơn đọc một dòng. Trong TPC-C ở Hình 12b, thông lượng MRV vào khoảng 0,9 lần bản gốc khi ít xung đột và đạt tới khoảng 3 lần khi cạnh tranh cao. Các tỷ lệ này thuộc môi trường bài báo, không dùng để dự báo TPS của nhóm.

### Khi nào cần cân bằng hoặc thu gọn?

Bài báo dùng một tác vụ điều chỉnh số bản ghi theo xung đột và một tác vụ phân phối lại số dư. Cách minmax chuyển bớt lượng từ nhóm nhiều nhất sang nhóm ít nhất trong cùng giao dịch. Cân bằng có thể giảm số slot rỗng nhưng vẫn để lại [1, 1, 1, 1] khi khách cần 3. Vì vậy phép trừ nhiều slot mới trực tiếp xử lý trường hợp này.

**Bản thử đầu tiên nên giữ N cố định.** Tận dụng khóa slot liên tiếp đang có. Khi số dư thấp, thử gom phần còn lại vào ít slot hơn giữa các lượt đo. Chỉ thử thay đổi N trực tuyến sau khi có cơ chế đồng bộ phiên bản bố trí với người mua, bảo toàn tổng và không bỏ sót slot vừa chuyển. Đo riêng chi phí ghi và tranh chấp của tác vụ nền.

## 3. Quy trình xử lý một đơn nhiều kho

Ví dụ minh họa dùng bốn slot đóng góp theo thứ tự tăng dần. Đơn R có kho nhà W1. Dòng A cần 3 chiếc từ W1 với [2, 1, 1]. Dòng B cần 2 chiếc từ W2 với [1, 1]. Khi thành công, W1 còn 1 A, W2 còn 0 B. Hệ thống ghi đúng một đơn, hai dòng hàng và bốn lần trừ slot. Nếu W2 chỉ có [1, 0], toàn bộ thay đổi ở W1 và W2 phải được hoàn tác.

### Luồng đề xuất cho P2

**Chuẩn bị đơn.** Giữ nguyên `request_id` và ánh xạ `Request.supply` qua các lần thử. Gom nhu cầu theo cặp kho cấp và mã hàng để phân bổ, giữ lại các dòng gốc để ghi sổ. Chuẩn bị giá và dữ liệu ít tranh chấp trước khi giữ khóa nóng, trong phạm vi nhất quán của giao dịch. Giữ cơ chế cấp lô mã đơn hiện có.

**Thử một slot.** Trong `db.atomic()`, kiểm tra yêu cầu đã xử lý và giữ ràng buộc duy nhất trên `request_id`. Duyệt các cặp theo thứ tự kho cấp rồi mã hàng. Với món thường, dùng phép giảm có điều kiện P1. Với món nóng, chọn một slot ngẫu nhiên và thử giảm đủ q bằng một cập nhật có điều kiện. Nếu một dòng không đủ ở slot đã chọn, hủy lần thử này và chạy lại cả đơn theo đường nhiều slot. Phân biệt lần chuyển này với lỗi DBMS.

**Gom có thứ tự.** Mở giao dịch mới, kiểm tra lại mã yêu cầu, đọc lại số dư và xử lý theo thứ tự cố định `(supply_w_id, item_id, slot_id)`. Mỗi bước lấy `d = min(số dư hiện tại, lượng còn thiếu)`. Bỏ qua d = 0. Khóa dòng trước khi tính và ghi trên đường SQL, hoặc dùng cập nhật có điều kiện trong giao dịch nhiều tài liệu và xử lý xung đột ghi trên MongoDB. Đường này có thể dừng sớm khi đã cấp đủ cho từng món. Cách bắt đầu lại tránh giữ khóa ở slot lớn rồi quay về slot nhỏ. Đổi lại, đơn có thể phải làm lại các dòng trước đó.

**Phân loại thất bại.** Chỉ báo thiếu hàng khi đã xét đủ tập slot hợp lệ trong trạng thái nhất quán mà vẫn thiếu. Khi xung đột, hết thời gian chờ hoặc bản ghi thay đổi làm điều kiện ghi thất bại, hủy và thử lại theo chính sách hiện có. Hết lượt thử là lỗi kỹ thuật. Không suy ra hết hàng từ những dòng bị bỏ qua vì đang khóa.

**Ghi sổ và xác nhận.** Giảm `ss_quantity` và tăng `ss_ytd` theo d. Với mỗi dòng hàng, chỉ tăng `ss_order_cnt` một lần tại slot đầu tiên đóng góp cho dòng đó. Ghi `orders`, `new_order` và `order_line` trong cùng giao dịch. Dùng `ol_supply_w_id` cho kho thực cấp và `o_all_local = 0` khi có dòng ngoài kho nhà. Nếu mất phản hồi commit, tra cứu mã yêu cầu và xác minh kết quả trước khi thử lại.

### Vì sao giao dịch này bảo toàn tồn?

Mỗi phép trừ thỏa 0 < d ≤ số dư đang được bảo vệ, nên không slot nào âm. Khi thành công, tổng d của một dòng đúng bằng q. Khi thất bại, rollback đưa phần trừ của cả đơn về 0. Sau mỗi lượt, đối chiếu tồn đầu trừ tổng tồn cuối với tổng số bán từ các dòng đơn đã commit theo kho cấp và mã hàng. Kiểm tra riêng số đơn trên mỗi mã yêu cầu.

Nếu nghiệp vụ cho phép một dòng lấy từ hai kho, cần thêm bản ghi phân bổ theo dòng, kho và số lượng. Ví dụ W1 cấp 2 và W2 cấp 1 cho dòng 3 chiếc thì sổ kho phải ghi 2 và 1. Không ghi 3 vào cả hai kho. Đây là phần mở rộng ngoài mô hình [bộ sinh đơn hiện tại](https://github.com/cuongpluss11/DBMS/blob/a054071a18e2bcdacc1577394c139ecce09ac7f5/src/flashsale/workload/generator.py).

## 4. Chiller giảm thời gian giữ khóa nóng ra sao?

Erfan Zamanian, Julian Shun, Carsten Binnig và Tim Kraska, [Chiller: Contention-centric Transaction Execution and Data Partitioning for Modern Networks](https://arxiv.org/abs/1811.12204v2), mục 3–5, Hình 3–5 và mục 7.4.2. Trên mạng RDMA nhanh, tác giả nhận thấy thời gian một bản ghi nóng bị giữ khóa có thể chi phối thông lượng. Nếu khóa A trước rồi chờ phản hồi từ W2, mọi khách tranh mua A đều có thể phải chờ thêm.

**Cách thực thi.** Chiller phân tích phụ thuộc khóa chính và giá trị để sắp xếp lại thao tác. Phần ngoài lấy khóa và đọc dữ liệu cần thiết trước. Phần trong gom các thao tác nóng đủ điều kiện trên tối đa một phân vùng, kiểm tra ràng buộc, sao chép và quyết định commit. Khi phần trong đã commit, phần ngoài bắt buộc hoàn tất. Giao thức phục hồi riêng bảo đảm quyết định đó sau sự cố. Nếu các khóa nóng nằm ở nhiều máy, chỉ một máy được chọn cho phần trong.

**Cách phân vùng.** Đồ thị của bài báo nối mỗi giao dịch với các bản ghi mà nó truy cập. Cạnh tới bản ghi dễ tranh chấp có trọng số lớn hơn. Cắt ít cạnh nặng giúp các khóa nóng thường dùng cùng nhau nằm gần nhau, ngay cả khi vẫn còn truy cập dữ liệu lạnh từ xa. Trong Hình 7c, khi tăng tỷ lệ giao dịch phân tán với New-Order và Payment chia đều, thông lượng Chiller giảm khoảng 26%, so với gần 50% ở NO_WAIT và WAIT_DIE. Đây là mức giảm trong thí nghiệm của tác giả.

### Phần áp dụng được trên TiDB

**Giảm việc làm sau khi chạm tồn nóng.** Tải giá theo lô trước vòng trừ kho, chuẩn bị sẵn dữ liệu ghi đơn và giữ thứ tự khóa thống nhất. So sánh với cách hiện tại đọc giá ngay sau từng lần trừ. Nếu thay đổi thứ tự ưu tiên nóng và lạnh, mọi giao dịch phải dùng cùng quy tắc để tránh tạo chu trình chờ mới.

**Chọn vị trí theo đơn đã quan sát.** Từ một tập đơn huấn luyện, đếm các cặp kho và mặt hàng thường xuất hiện cùng nhau, ưu tiên cặp có thời gian chờ cao. Thử đặt leader các Region liên quan trên cùng máy nếu tải CPU cho phép. Đánh giá trên tập đơn khác. Giữ các slot độc lập phân tán khi việc gom làm một TiKV quá tải. Nếu A và B luôn đi cùng nhau, có thể thử đặt các cặp slot A và B cùng chỉ số trên cùng máy rồi phân đều các cặp qua ba máy.

**Giữ một lần commit cho toàn đơn.** Phần trong của Chiller là một giai đoạn thực thi, khác với Region lưu dữ liệu của TiKV. Gom leader không biến nhiều Region thành một Region. Ứng dụng không được commit W1 trước rồi chờ W2. Nếu W2 thiếu hàng hoặc ứng dụng chết, cách làm đó có thể để lại tồn đã trừ mà không có đơn. Giữ cơ chế commit nguyên tử của DBMS.

## 5. Chi phí liên phân vùng trong số đo của nhóm

[Bộ thí nghiệm E.a trong kho mã](https://github.com/cuongpluss11/DBMS/blob/a054071a18e2bcdacc1577394c139ecce09ac7f5/docs/experiment-2.3.md) tương ứng Bảng 2.5.2 trong báo cáo. Cụm có 3 TiKV, 12 kho, 64 client, tải đều θ = 0 và ba lần lặp mỗi điểm. Mỗi ô ghi TPS trung vị và p99 tính bằng mili giây trong ngoặc.

| Vị trí leader | 1 kho | 2 kho | 3–4 kho |
| --- | --- | --- | --- |
| PD tự chọn | 1.569 (163) | 1.746 (135) | 1.487 (158) |
| Tách | 1.459 (209) | 1.562 (189) | 1.539 (183) |
| Gom theo nhóm | 2.022 (133) | 1.455 (202) | 1.462 (203) |

**Một kho.** Gom theo nhóm có trung vị cao hơn PD khoảng 29%, nhưng khoảng dao động 1.664–2.158 và 1.343–1.829 TPS vẫn chồng nhau. Với đơn 2–4 kho, chưa quan sát được chênh lệch vượt nhiễu giữa các cách đặt leader. Chưa đủ bằng chứng để chọn gom toàn bộ hoặc kết luận truy cập liên phân vùng miễn phí.

**Yếu tố gây nhiễu.** Bộ sinh chọn số lượt rút mã hàng từ số kho yêu cầu đến 5 rồi gộp món trùng. Đơn nhiều kho có thể đồng thời nhiều dòng hơn, và số kho thực tế có thể thấp hơn cấu hình. Tải đều cũng chưa kiểm tra giả thuyết của Chiller về các khóa nóng thường bị truy cập cùng nhau.

### Đo phần chi phí tăng thêm

Với cùng bốn dòng hàng, cùng lượng mua và cùng kho nhà, chỉ đổi kho cấp của một số dòng. Tính chênh lệch p99 giữa hai cấu hình theo từng cặp lượt đo. Đây là tác động tổng hợp của việc đổi kho cấp. Để ước lượng phần do vị trí máy, giữ nguyên cả kho cấp rồi so sánh tách và gom với cùng tập khóa.

Một giao dịch có thể mất thời gian ở khâu đọc từ xa, chờ khóa, ghi trước khi commit, xác nhận quyết định và thử lại. Trong commit hai pha (2PC), nhiều bên phải tham gia chuẩn bị và xác nhận. Các yêu cầu chạy song song có thể phải chờ bên chậm nhất. Không thể suy ra độ trễ bằng phép nhân số kho với một lần truyền mạng hoặc cộng các p99 của từng pha.

Ghi số Region ghi thực tế, số TiKV chứa leader liên quan, số lần gọi từ xa, thời gian chờ khóa, thời gian prewrite và commit, số lần thử lại và đường commit thực tế của từng mẫu nếu truy vết được. Tách 1PC, Async Commit và 2PC thông thường. Khi chỉ biết cờ cấu hình, ghi đường thực thi là chưa xác định. Giữ hệ số sao chép cố định để tránh lẫn chi phí Raft.

## 6. Kiểm chứng trước khi triển khai

### Kiểm tra logic trên tập trạng thái nhỏ

Đã duyệt toàn bộ 625 cách phân bố bốn slot, mỗi slot từ 0 đến 4, với q từ 1 đến 10. Trong 6.250 trường hợp, tổng tồn đủ ở 4.752 trường hợp. Quy tắc một slot chấp nhận 2.146 trường hợp. Phép trừ nhiều slot chấp nhận đủ 4.752, trong đó 2.606 trường hợp bị quy tắc cũ từ chối. Tất cả kết quả đều giữ số dư không âm và bảo toàn tổng sau thành công hoặc hoàn tác.

Đây là kiểm tra mô hình tuần tự. Các trạng thái có trọng số bằng nhau nên tỷ lệ trên không đại diện cho khách hàng thực, cũng chưa kiểm chứng khóa, lỗi mạng hay hiệu năng DBMS.

### Thử nghiệm cần chạy trên hệ quản trị

**Tính đúng đắn.** Kiểm tra [2, 1, 1] mua 3, mua đúng 4 và mua 5. Cho hai khách cùng mua 3 từ tổng 4, tối đa một đơn được xác nhận. Buộc dòng cuối ở W2 thiếu, ngắt ứng dụng trước commit và làm mất phản hồi sau commit. Gửi lại cùng mã yêu cầu. Đối soát từng kho, từng dòng và số đơn, kể cả khi thử lại sau lỗi.

**Giá phải trả cho việc gom slot.** So sánh P1, P2 cũ và P2 có gom với N = 3, 9, 27 cho hai bản P2. Dùng tồn nhỏ để tạo giai đoạn sát hết hàng và tồn lớn để đo thông lượng. Đo tỷ lệ phải gom, số slot đọc và ghi, đơn thành công mỗi giây, p95/p99 từ lúc gửi đến kết quả cuối cùng, tỷ lệ hủy và số lần thử lại. Tách đơn thực sự cần gom khỏi đơn có thể đổi sang một slot khác đã đủ hàng.

**Cách đếm hết hàng giả.** Trong lượt kiểm tra có kiểm soát, giữ trạng thái nhất quán tại quyết định từ chối và kiểm tra tất cả các dòng của đơn. Tử số là số đơn bị từ chối do phân mảnh dù mọi cặp kho và mã hàng đều đủ tổng. Mẫu số là số đơn có đủ tổng đã xác minh. Loại riêng trường hợp không quan sát được trạng thái. Đọc tồn sau khi thả khóa có thể phản ánh giao dịch khác.

**Chi phí nhiều kho.** Giữ bốn mã hàng khác nhau, thử lần lượt 1, 2, 3 và 4 kho thực cấp. So sánh PD tự chọn, tách, gom theo nhóm và gom theo lịch sử truy cập. Chạy tải đều rồi tải lệch θ = 0,9. Dùng cùng chuỗi yêu cầu, phục hồi dữ liệu trước mỗi lượt, đảo thứ tự cấu hình, giữ 64 client, khởi động 30 giây và đo 60 giây. Lặp ít nhất ba lần và tăng số lần khi khoảng dao động chồng nhau. Xác minh vị trí leader trước và sau lượt đo.

### Tiêu chí quyết định

Chỉ nhận bản gom slot khi ba luật đều đạt, không còn từ chối giả trong các ca xác định và không có đơn dở dang khi thử lỗi. Chọn N theo số đơn thành công và p99 ở cả đầu lẫn cuối đợt bán. Chỉ đổi vị trí leader nếu lợi ích lặp lại trên tập đơn độc lập, không dồn tải quá mức vào một máy. Nếu chênh lệch còn nằm trong nhiễu, giữ PD tự chọn và báo cáo giới hạn đo.

## Phụ lục kỹ thuật · Tái hiện phép kiểm tra tuần tự

Chạy bằng Python 3 với thư viện chuẩn. Bốn số in ra lần lượt là tổng số trường hợp, số trường hợp đủ tổng, số trường hợp một slot tự cấp đủ và số trường hợp cần gom. Kết quả mong đợi là `6250 4752 2146 2606`.

```python
from itertools import product

enough = single = rescued = cases = 0
for s in product(range(5), repeat=4):
    for q in range(1, 11):
        cases += 1
        left, after = q, list(s)
        for i, v in enumerate(s):
            take = min(v, left)
            after[i] -= take
            left -= take
            if not left:
                break
        if left:
            after = list(s)  # rollback
        ok = left == 0
        assert ok == (sum(s) >= q)
        assert min(after) >= 0 and sum(s) - sum(after) == (q if ok else 0)
        enough += ok
        single += max(s) >= q
        rescued += ok and max(s) < q
print(cases, enough, single, rescued)
```
