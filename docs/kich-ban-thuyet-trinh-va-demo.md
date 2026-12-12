# Kịch bản thuyết trình (12–15 phút), nội dung slide và kịch bản demo bảo vệ

Tài liệu này phục vụ buổi bảo vệ Bài tập lớn môn Hệ quản trị cơ sở dữ liệu của Nhóm 16 (đề tài: *Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB*). Nội dung bám sát bản mẫu 21 slide Canva hiện có, bổ sung các điểm còn thiếu (dẫn chứng ngày sale 11-11, liên hệ thực tiễn Mục 2.7.4, lý do chọn 3 DBMS, lý do tùy biến TPC-C và slide demo đổi lược đồ) và tuân thủ quy tắc văn phong trực diện, ngắn gọn.

## 1. Phân bổ thời lượng tổng thể (mục tiêu 13,5 phút, dự phòng 1,5 phút)

| Chặng | Slide Canva tương ứng | Nội dung trọng tâm | Thời lượng |
| :--- | :--- | :--- | :---: |
| 1. Mở đầu & bài toán | Slide 1–4 *(bổ sung 11-11 & Mục 2.7.4)* | Dẫn nhập từ đợt sale 11-11, 3 rủi ro trên 1 dòng tồn kho, liên hệ Shopify/Shopee/Alibaba Cloud, 4 mục tiêu | 2,0 phút |
| 2. Ba DBMS & lý do chọn | Slide 5 | So sánh nhanh MySQL 8.4, MongoDB 8.0, TiDB 8.5 và lý do chọn 3 đại diện kiến trúc | 1,0 phút |
| 3. TPC-C tùy biến & môi trường | Slide 6–8 | Lý do tùy biến TPC-C, 3 luật tồn kho, hạ tầng AWS `24 vCPU / 60 GiB / 3 GiB cache / 3.000 IOPS`, quy mô 839 + 159 lượt | 1,5 phút |
| 4. Kết quả thực nghiệm nổi bật | Slide 9–17 *(rút gọn video cũ)* | Chẩn đoán nghẽn (2.2), kiểm chứng không bán vượt & chịu lỗi (2.3), chia slot & đánh đổi (2.4), mở rộng TiDB & `rf=3` (2.5) | 4,5 phút |
| 5. Đổi lược đồ & Demo trực tiếp | Slide 18 + *Slide Demo 18b (mới)* | Kết quả E1/E2/E3 (Mục 2.6) và chạy demo trực tiếp bẫy MDL trên MySQL, gỡ bẫy, Lazy/Batch đối soát, đối chiếu TiDB Online DDL | 3,0 phút |
| 6. Khuyến nghị & kết luận | Slide 19–21 | Ma trận khuyến nghị gắn với thực tiễn 2.7.4, 4 giới hạn trung thực, 3 ý đọng lại | 1,5 phút |
| **Tổng cộng** | **21 slide (+1 slide Demo 18b)** | **Đủ thời gian cho demo trực tiếp mà không vượt trần 15 phút** | **13,5 phút** |

## 2. Chỉnh sửa nhanh cần cập nhật trên bản mẫu Canva hiện tại

Bản mẫu Canva 21 slide đã có bố cục sáng rõ và số liệu khớp với báo cáo chính thức. Để khớp hoàn toàn với kịch bản 12–15 phút, chỉ cần điều chỉnh 5 điểm nhỏ:

1. **Slide 3 (`Bài toán: nhiều người, một món hàng`):** Thêm một dòng bối cảnh đầu slide về đợt sale 11-11 (ví dụ lúc 0h00 ngày 11-11, hàng nghìn người cùng bấm mua một mặt hàng giới hạn tồn kho) và một hộp nhỏ liên hệ thực tiễn Mục 2.7.4 (Shopify tách pool tồn kho trên MySQL ACID, Shopee tối ưu mô hình dữ liệu trên >20 cụm TiDB, Alibaba Cloud dùng Tair/Lua kèm hàng đợi bất đồng bộ).
2. **Slide 5 (`Ba hệ, ba cách xử lý tranh chấp`):** Thêm một dòng ngắn nêu lý do chọn: MySQL 8.4 làm hệ đối chứng RDBMS đơn nút, MongoDB 8.0 đại diện NoSQL tài liệu (so hai thiết kế có và không giao dịch đa tài liệu), TiDB 8.5 đại diện NewSQL phân tán (Multi-Raft, Online DDL).
3. **Slide 7 (`Đo thế nào để so sánh công bằng`):** Ghi cụ thể lý do tùy biến TPC-C (TPC-C chuẩn dùng phân phối `NURand` quá loãng và tự bù `+91` nên không tạo được điểm nóng hay hết hàng thực) cùng thông số `cache 3 GiB` và `EBS gp3 3.000 IOPS`.
4. **Slide 11, 13, 17 (các khung chèn video):** Nếu đã trình diễn trực tiếp phần đổi lược đồ (~3 phút), nên chỉ chiếu ảnh chụp kết quả hoặc phát nhanh 15–20 giây ở Slide 11/13/17 (hoặc bỏ qua khi đang thuyết trình, giữ lại để mở khi hội đồng hỏi) để tổng thời gian không vượt 15 phút.
5. **Slide 15 & Slide 18b (mới):** Trên Slide 15, đổi nhãn "MongoDB nhúng" thành "MongoDB nhúng (bỏ giao dịch đa tài liệu)" để tránh hiểu lầm về tách biến; sau Slide 18, chèn thêm 1 slide `Demo trực tiếp: Đổi lược đồ khi đang bán hàng` liệt kê 3 cảnh sẽ chạy trên màn hình.

## 3. Nội dung trình bày ngắn gọn trên từng slide và lời dẫn (Speaker Notes)

Phần chữ trong khối trích dẫn là nội dung đặt trực tiếp trên slide (ngắn gọn, tối đa 3–5 ý/slide). Phần "Lời dẫn" là gợi ý cách nói tự nhiên theo đúng thời lượng.

### Slide 1: Trang bìa (15 giây)

> **Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB**
> Nhóm 16: Nguyễn Mạnh Cường, Hoàng Xuân Lực, Tạ Duy Anh
> GVHD: TS. Nguyễn Thị Cẩm Vân · Khoa CNTT, UET–VNU

Lời dẫn: Kính chào cô và các bạn. Nhóm 16 trình bày đề tài *Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB*. Trong khoảng 13 đến 14 phút tới, nhóm đi từ bài toán ngày sale 11-11, cách thiết kế benchmark công bằng, các kết quả đo nổi bật, phần demo trực tiếp đổi lược đồ khi đang bán hàng và khuyến nghị triển khai.

### Slide 2: Mục lục trình bày (15 giây)

> 1. Bài toán Flash-sale 11-11 và liên hệ thực tiễn
> 2. Ba DBMS lựa chọn và lý do đối chiếu
> 3. Benchmark TPC-C tùy biến và môi trường đo
> 4. Kết quả thực nghiệm nổi bật (nghẽn, chống bán vượt, tối ưu, mở rộng TiDB)
> 5. Đổi lược đồ khi đang bán hàng và Demo trực tiếp
> 6. Khuyến nghị triển khai và giới hạn

Lời dẫn: Bài trình bày gồm 6 phần theo mạch đặt vấn đề, thực nghiệm, demo trực tiếp và khuyến nghị.

### Slide 3: Bài toán ngày sale 11-11 và liên hệ thực tiễn (1 phút)

> **Bối cảnh 0h00 ngày 11-11:** Hàng nghìn người mua đồng thời cập nhật chung một dòng tồn kho `stock(w, i)` và ghi đơn hàng trong cùng giao dịch.
>
> **Ba rủi ro xảy ra cùng lúc:**
> - Nghẽn ghi: giao dịch xếp hàng chờ khóa hoặc bị hủy rồi thử lại liên tục.
> - Lệch tồn kho (oversell): hai giao dịch ghi đè lên nhau làm số hàng đã bán lớn hơn số kho bị trừ.
> - Trùng đơn: ứng dụng ngắt kết nối sau khi DB đã chốt, gửi lại tạo đơn thứ hai.
>
> **Cách các nền tảng lớn xử lý (Mục 2.7.4):**
> - Shopify: quay về MySQL ACID cho giữ hàng, tách tồn kho thành pool tối đa 1.000 dòng kèm `SKIP LOCKED` và đặt điều tiết biên Nginx/Lua.
> - Shopee: chạy hơn 20 cụm TiDB (>400 nút) cho tải lớn và Online DDL, nhưng vẫn phải sửa mô hình dữ liệu khi chuyển từ MySQL.
> - Alibaba Cloud: dùng Tair/Redis Lua trong RAM (>100.000 QPS) và hàng đợi bất đồng bộ, nhưng phải đối soát ranh giới để tránh lệch kho.

Lời dẫn: Đúng 0 giờ ngày sale 11-11, hàng nghìn khách hàng cùng bấm mua một mẫu điện thoại hoặc voucher giảm sâu. Khác với tải bán hàng ngày thường trải đều trên hàng trăm nghìn mã hàng, Flash-sale dồn toàn bộ giao dịch ghi vào đúng một bản ghi tồn kho. Nếu xử lý kém, hệ thống sẽ nghẽn, bán vượt tồn kho hoặc tạo đơn trùng khi mạng chập chờn. Nhìn ra thực tế ở Mục 2.7.4, các nền tảng lớn chọn những hướng khác nhau: Shopify tách dòng tồn kho ngay trên MySQL ACID, Shopee dùng TiDB cho mở rộng ngang và đổi lược đồ nhưng vẫn phải chỉnh mô hình dữ liệu, còn Alibaba Cloud đẩy trừ kho lên RAM với Tair nhưng phải giải quyết bài toán đối soát xuyên hàng đợi. Đề tài này cô lập đúng tầng giao dịch CSDL bền vững để đo và đối chiếu trực tiếp những cơ chế đó.

### Slide 4: Bốn nhóm câu hỏi nghiên cứu (30 giây)

> **Mục tiêu:** Giảm nghẽn mà vẫn đúng từng đơn, kết luận bằng số đo thực nghiệm.
> 1. Nghẽn do đâu? (Mục 2.2) Tải lệch tới mức nào thì sụp và mỗi hệ nghẽn theo cơ chế gì.
> 2. Giảm nghẽn mà vẫn đúng? (Mục 2.3–2.4) Không bán vượt, không trùng đơn kể cả khi tiến trình ứng dụng bị giết đột ngột.
> 3. Mở rộng ngang TiDB giúp gì, tốn gì? (Mục 2.5) Thêm từ 1 lên 3 TiKV và bật sao chép `rf=3`.
> 4. Đổi lược đồ khi đang bán hàng? (Mục 2.6) Thêm cột và chuyển dữ liệu 3 triệu dòng với mức gián đoạn thấp nhất.

Lời dẫn: Toàn bộ thực nghiệm xoay quanh 4 trục câu hỏi: chẩn đoán nghẽn, tối ưu mà vẫn bảo toàn tính đúng đắn, định lượng mở rộng ngang và chi phí sao chép trên TiDB, cuối cùng là đổi lược đồ trực tuyến ngay khi đang có tải.

### Slide 5: Ba DBMS lựa chọn và lý do sử dụng (1 phút)

> | Tiêu chí | MySQL 8.4.8 (InnoDB) | MongoDB 8.0.20 (WiredTiger) | TiDB v8.5.7 (TiDB/PD/TiKV) |
> | :--- | :--- | :--- | :--- |
> | Vai trò và lý do chọn | Hệ đối chứng RDBMS đơn nút, phổ biến trong thương mại điện tử | Đại diện NoSQL tài liệu; đo cả hai thiết kế: đa tài liệu (a) và nhúng bỏ đa giao dịch (b) | Đại diện NewSQL phân tán, tương thích SQL/ACID, có Multi-Raft và Online DDL |
> | Kiểm soát đồng thời | MVCC + khóa dòng 2PL (xếp hàng chờ) | MVCC + phát hiện xung đột ghi (hủy và thử lại) | MVCC (TSO) + khóa bi quan hoặc lạc quan + 2PC |
> | Điểm nghẽn dự kiến | Hàng chờ khóa trên dòng nóng | Bão `WriteConflict` và backoff | Region nóng trên 1 nút TiKV, chi phí phối hợp |

Lời dẫn: Nhóm chọn 3 hệ đại diện cho 3 trường phái kiến trúc để đặt lên cùng một bàn cân. MySQL 8.4 InnoDB là hệ đối chứng quen thuộc, dùng khóa dòng bi quan 2PL. MongoDB 8.0 đại diện NoSQL hướng tài liệu, cho phép so sánh trực tiếp giữa giao dịch đa tài liệu (giữ đủ ACID) và thiết kế nhúng bỏ giao dịch đa tài liệu (ưu tiên tốc độ). TiDB 8.5 đại diện NewSQL phân tán với tầng SQL tách khỏi lưu trữ TiKV chạy Multi-Raft và Online DDL. Cả ba đều dùng MVCC, nhưng MVCC chỉ giúp đọc không chặn ghi, còn Flash-sale là xung đột ghi với ghi nên mỗi hệ phản ứng rất khác nhau.

### Slide 6: Ba luật bất biến và 4 phương pháp trừ tồn kho (45 giây)

> **Ba luật kiểm tra tự động sau mỗi lượt (sai 1 luật là loại `INVALID`):**
> 1. Không âm kho (INV1): `s_quantity >= 0` (và mọi slot `>= 0`).
> 2. Khớp sổ sách (INV2): `tồn đầu - tồn cuối = tổng ol_quantity` cộng trực tiếp từ bảng `order_line`.
> 3. Không trùng đơn (INV3): tập `request_id` nhận `ACK` khớp 1-1 với `orders` (`UNIQUE(request_id)`).
>
> **Các cách trừ kho đem so sánh:**
> - `p0` Đọc rồi ghi đè (không khóa, dùng làm đối chứng lỗi).
> - `p1` Trừ có điều kiện (`UPDATE ... WHERE s_quantity >= q`).
> - `p2` Chia tồn kho thành `N` slot (`1, 3, 9, 27`) kèm cấp mã đơn theo lô `50`.
> - `p3` Chia slot kèm điều tiết tải thích ứng theo `p99` ở tầng ứng dụng.

Lời dẫn: Để kết quả tốc độ có ý nghĩa, mọi lượt đo đều phải vượt qua 3 luật kiểm tra tự động: không âm kho, khớp sổ cộng trực tiếp từ chi tiết đơn hàng `order_line`, và không trùng `request_id`. Bốn phương pháp trừ kho đi từ cách làm sai để đối chứng (`p0`), mốc an toàn (`p1`), đến chia slot (`p2`) và chia slot kèm điều tiết (`p3`).

### Slide 7: Benchmark TPC-C tùy biến và thiết lập môi trường công bằng (1 phút)

> **Vì sao kế thừa nhưng phải tùy biến TPC-C?**
> - TPC-C chuẩn chọn mặt hàng quá loãng (`NURand` trên 100.000 món) và tự bù `+91` khi tồn `< 10`, nên không tạo được điểm nóng hay hết hàng thực.
> - Nhóm giữ lược đồ 9 bảng TPC-C (`W=10` ở 2.2–2.4 và 2.6; `W=12` ở 2.5) và chỉnh 5 điểm: `New-Order` 1–5 món (tỉ lệ 1:1 với `Payment`), tách chế độ đo tốc độ (tồn `10^9`) và kiểm hết hàng (tồn `1.000`), bỏ cập nhật `w_ytd/d_ytd`, tắt FK + thêm `UNIQUE(request_id)`, chọn món theo Zipf `θ ∈ {0; 0,5; 0,7; 0,9}` qua hoán vị cố định và chế độ "một món".
>
> **Môi trường AWS công bằng (Mục 2.2–2.5):**
> - Cùng ngân sách `24 vCPU / 60 GiB RAM` mỗi hệ (TiDB: `16` SQL + `2` PD + `3×2` TiKV), máy tải Python riêng `16 vCPU`.
> - Cùng bộ nhớ đệm `3 GiB` (buffer pool / WiredTiger / 3×1 GiB block cache), đĩa EBS gp3 `3.000 IOPS` (dưới mức cơ bản 3.600 IOPS của nút nhỏ để tránh tụt tín chỉ burst).
> - Cùng độ bền ghi đĩa đồng bộ (`flush=1, sync_binlog=1` / `{w: majority, j: true}` / Raft sync); mỗi điểm lặp 3 lần (`30 s` khởi động + `60 s` đo), báo cáo trung vị.

Lời dẫn: Nhóm kế thừa lược đồ 9 bảng của TPC-C để giữ độ phức tạp nghiệp vụ, nhưng phải tùy biến vì TPC-C chuẩn phân tán mặt hàng quá đều và tự cộng bù tồn kho `+91` nên không tái hiện được cảnh tranh mua hay hết hàng. Trên AWS, cả ba hệ được khóa chung ngân sách 24 vCPU, 60 GiB RAM, 3 GiB cache, ổ đĩa 3.000 IOPS và bắt buộc ghi nhật ký xuống đĩa trước khi xác nhận đơn. Kết quả chính gồm 839 lượt đo trên AWS, 159 lượt sơ bộ đổi lược đồ trên Docker, và toàn bộ 285 ô số liệu trong tài liệu đã được script kiểm chéo tự động với 0 sai lệch.

### Slide 8: Chuyển tiếp sang phần thực nghiệm (10 giây)

> **839** lượt đo chính thức AWS · **3** DBMS cùng ngân sách · **6/6** kịch bản tiêm lỗi đạt · **159/159** lượt đổi lược đồ hợp lệ (sơ bộ)

Lời dẫn: Sau đây là 5 nhóm kết quả thực nghiệm chính.

### Slide 9: Thực nghiệm 1 (Mục 2.2) chẩn đoán điểm nghẽn Hot SKU (1 phút)

> **TPS ở 64 client (giảm `2,8–3,7×` khi dồn vào 1 món):**
> - MySQL: `1.416` (`θ=0`) → `426` (một món), **97%** thời gian client là chờ khóa dòng, `0%` hủy.
> - MongoDB (a): `1.884` → `673`, **`75.207`** lỗi `write_conflict`/lượt, `40,4%` phải thử lại, `p99 ~345 ms`.
> - TiDB: `956` → `255`, xếp hàng tại 1 Region nóng, `0%` hủy.
>
> **Cảnh báo "TPS ảo" ở 256 client (chế độ một món):**
> - MongoDB tăng TPS tổng từ `673` lên `1.153`, nhưng **số đơn đặt hàng thành công giảm từ `16.385` xuống `15.096`** (`72%` yêu cầu đặt hàng thất bại sau 5 lần thử lại; phần tăng đến từ `Payment`).

Lời dẫn: Khi tăng độ lệch Zipf từ `0` đến `0,7`, TPS cả ba hệ gần như đi ngang vì tranh chấp nhẹ trên kho bị che bởi điểm nóng phụ là 10 bộ đếm quận `district`. Điểm gãy chỉ lộ rõ ở chế độ "một món", làm TPS sụt từ 2,8 đến 3,7 lần. Mỗi hệ nghẽn theo đúng cơ chế nội tại: MySQL xếp hàng chờ khóa chiếm tới 97% thời gian client nhưng không hủy đơn; MongoDB vấp hơn 75 nghìn lỗi `write_conflict` mỗi phút, đến 256 client thì 72% yêu cầu đặt hàng bị hủy dù TPS tổng trông tăng nhờ giao dịch `Payment` không đụng món nóng. Vì vậy không thể đánh giá Flash-sale chỉ bằng TPS tổng.

### Slide 10 và Slide 12: Thực nghiệm 2 (Mục 2.3) không bán vượt và không trùng đơn khi có sự cố (1 phút)

*(Lướt nhanh Slide 11 và 13 hoặc mở ảnh tĩnh 10 giây để giữ thời lượng cho Demo đổi lược đồ)*

> **Kiểm chứng đọc rồi ghi đè (`p0`):**
> - MySQL: **7/7 lượt `INVALID`** (`1.328` dòng lệch sổ).
> - TiDB: **7/7 lượt `INVALID`** (`1.031` dòng lệch sổ).
> - Ở tồn `1.000`, `s_quantity` cuối vẫn bằng `0` (INV1 vẫn đạt) nhưng bán vượt tới `~7.600` món (gấp **7,6×** tồn thực).
> - MongoDB giao dịch: **0/21 `INVALID`** nhờ phát hiện xung đột ghi trên snapshot (`WriteConflict`).
> - Các cách có bảo vệ: **100% `VALID`** (gồm `27/27` lượt bán đến hết hàng thực).
>
> **Giết tiến trình ứng dụng (`SIGKILL`, TiDB AWS `rf=3`):**
> - Có bảo vệ (`UNIQUE(request_id)` + tra cứu DB trước khi thử lại): **0 vi phạm** qua **76** và **95** lần bị giết ngay sau `COMMIT`.
> - Đối chứng âm (tắt chống trùng): sinh ngay **51 đơn trùng** và **56 thanh toán trùng**.
> - MongoDB nhúng (bỏ đa giao dịch): vi phạm INV2 nếu tiến trình chết giữa bước trừ kho và chèn đơn.

Lời dẫn: Ở Mục 2.3, nhóm kiểm chứng cả cách viết sai lẫn sự cố thật. Khi đọc rồi ghi đè (`p0`), MySQL và TiDB đều sai 100% vì `SELECT` đọc snapshot cũ còn `UPDATE` ghi đè trực tiếp. Ở tồn 1.000, tồn kho cuối vẫn bằng 0 nhưng bán vượt tới gấp 7,6 lần, cho thấy Luật 1 không âm kho là chưa đủ nếu thiếu Luật 2 đối soát từ `order_line`. Khi giết tiến trình đột ngột ngay sau lúc DB đã commit, cơ chế `UNIQUE(request_id)` kết hợp đọc đối chiếu giữ 0 đơn trùng qua 76 và 95 lần đánh trúng cửa sổ lỗi, trong khi tắt lớp bảo vệ này lập tức làm xuất hiện 51 đơn trùng.

### Slide 14 và Slide 15: Thực nghiệm 3 (Mục 2.4) giảm nghẽn và các đánh đổi (1,5 phút)

> **Chia 27 slot tồn kho + cấp mã đơn theo lô 50 (`64 client`, một món):**
> - MySQL: `426 → 2.741 TPS` (**6,4×** TPS và đơn đặt).
> - MongoDB (a): `673 → 3.955 TPS` (**5,9×** TPS, **7,2×** đơn đặt; `p99` giảm `338 → 114 ms`, tỉ lệ hủy giảm `15,8% → 0,2%`).
> - TiDB: `255 → 2.157 TPS` (**8,5×** TPS và đơn đặt; `p99` giảm `605 → 161 ms`).
> - Toàn bộ lượt đo đều `VALID`.
>
> **Tách riêng từng yếu tố và điểm chi phí vượt lợi ích:**
> - Cấp mã đơn theo lô 50: khi chưa chia slot (`N=1`) không giúp MySQL/TiDB; khi đã chia 9 slot tăng thêm **1,2–2,5×** (nút thắt dịch chuyển sang `d_next_o_id`).
> - Điều tiết thích ứng (`p3`): hạ `p99` MongoDB từ `327 → 67 ms` (`3.700/s`, `315 → 96 ms` ở `3.100/s`), nhưng trên MySQL ngưỡng `500 ms` thấp hơn `p99` tự nhiên (`555 ms`) làm TPS sụt **22–48%**; nới lên `1.000–2.000 ms` mới về ngang `p2`.
> - Cơ chế riêng từng hệ: MySQL `Stored Procedure` tăng thực **+69%** cả đơn đặt, còn `NOWAIT` tăng 72% TPS nhưng giảm **10%** đơn đặt; MongoDB nhúng (bỏ giao dịch đa tài liệu) đạt **≥ 8.354 TPS (`9,9×` / `15,2×` đơn)** nhưng lệch kho khi sập giữa chừng; TiDB lạc quan sụp từ `250 → 22 TPS`.

Lời dẫn: Giải pháp hiệu quả nhất mà vẫn giữ đủ 3 luật là chia dòng tồn kho nóng thành 27 slot độc lập kèm cấp mã đơn theo lô 50: số đơn đặt thành công tăng từ 6,4 đến 8,5 lần trên cả 3 hệ. Khi tách riêng từng biến, nhóm thấy rõ quy luật dịch chuyển nút cổ chai: cấp mã theo lô chỉ phát huy thêm 1,2 đến 2,5 lần sau khi đã chia slot. Với điều tiết thích ứng, ngưỡng cứng 500 ms hoạt động tốt trên MongoDB nhưng phản tác dụng trên MySQL vì thấp hơn độ trễ tự nhiên 555 ms của hệ thống. Ở các cơ chế riêng, `Stored Procedure` giúp MySQL tăng thực 69% nhờ rút ngắn thời gian giữ khóa, `NOWAIT` lại rơi vào bẫy TPS ảo, còn Thiết kế (b) trên MongoDB đạt gần 10 lần tốc độ nhờ bỏ giao dịch đa tài liệu nhưng chịu rủi ro lệch kho nếu ứng dụng chết giữa chừng.

### Slide 16: Thực nghiệm 4 (Mục 2.5) mở rộng ngang TiDB và chi phí sao chép `rf=3` (1 phút)

*(Bỏ qua hoặc mở nhanh 10 giây Slide 17 để giữ quỹ thời gian cho Demo đổi lược đồ)*

> **Ma trận 2×2 trên TiDB (`θ=0,9`, 64 client, lặp qua 2 lần dựng cụm):**
> - Chỉ thêm máy (`1 → 3 TiKV`, giữ 1 dòng tồn): chỉ tăng **1,22–1,29×** (tải kẹt trên 1 Region Leader, CPU lệch `66% / 123% / 63%`).
> - Chỉ chia 27 slot (giữ `1 TiKV`): tăng **1,37–1,44×** (1 nút chạm trần `200% CPU`).
> - Kết hợp chia 27 slot + rải Region trên 3 TiKV: đạt **3,44–3,80×** (`616 → 2.121` và `631 → 2.397 TPS`; riêng hệ số mở rộng `1 → 3` nhảy lên `2,51–2,64×`).
> - Khóa `AUTO_RANDOM` trên `orders` đẩy hệ số mở rộng từ `2,20×` (`AUTO_INCREMENT`) lên **2,82×**.
>
> **Chi phí sao chép `rf=3` (đo đảo thứ tự `rf=3 → rf=1 → rf=3`):**
> - Tải ghi lan rộng giảm **25–47% TPS** trên cấu hình `2 vCPU/TiKV`.
> - Nguyên nhân đo được: CPU 3 TiKV chạm trần `197–200%` do nhân ba công việc Raft (`commit_log` tăng `39–61%`), trong khi đĩa EBS mới dùng `39–48%`.

Lời dẫn: Sang câu hỏi mở rộng ngang trên TiDB, kết quả ma trận 2×2 lặp lại trên 2 lần dựng cụm độc lập cho thấy: thêm 2 nút TiKV mà giữ nguyên 1 dòng tồn kho chỉ tăng được 1,22 đến 1,29 lần vì mọi ghi đều dồn vào 1 Region Leader duy nhất. Chỉ khi chia 27 slot và rải Region sang 3 nút, hệ số tăng tổng mới đạt 3,44 đến 3,80 lần. Khi bật chịu lỗi 3 bản sao `rf=3`, thí nghiệm đảo thứ tự xác nhận thông lượng ghi giảm 25 đến 47% do nút thắt CPU Raft trên mỗi TiKV 2 vCPU (trong khi đĩa EBS mới dùng 39–48%).

### Slide 18: Thực nghiệm 5 (Mục 2.6) đổi lược đồ khi đang bán hàng (45 giây)

> **Bối cảnh:** Thêm 2 cột `ol_discount`, `ol_mig_state` và chuyển dữ liệu bảng `order_line` (**2.998.678 dòng**), đo sơ bộ `159/159 VALID` trên 1 VM AWS Docker (`8 vCPU / 16 GiB / 3 GiB cache`).
>
> **Pha 1 (E1): DDL cấu trúc gặp 1 giao dịch đọc mở `60 s`:**
> - MySQL `ALGORITHM=INSTANT`: bình thường `0,05 s`, nhưng gặp 1 đọc dài `60 s` bị **treo cứng `57 s`** (`47–52` phiên Flash-sale kẹt Metadata Lock). Đặt `lock_wait_timeout = 3` kèm retry giảm còn **`2 s`** (`28,5×`), tăng TPS cả pha `2,54×`.
> - TiDB Online DDL: **`0 s` đóng băng**, giữ nguyên `1.042 TPS`.
> - MongoDB `createIndex`: `0 s` đóng băng nhưng TPS giảm `66,8%` do ghim snapshot trong cache 3 GiB.
>
> **Pha 2 (E2 và E3): Chuyển 3 triệu dòng cũ (`q = 25%`):**
> - Batch lô `1.000` (nghỉ `20 ms`) giữ TPS cao nhất trên cả 3 hệ (MySQL `-16,3%`, TiDB `-8,7%`, MongoDB `-0,6%`), cắt **25,5×** gai `p99` của Eager ở tải cao trên MySQL (`22,2 s → 869 ms`).
> - Eager xong nhanh nhất nhưng kéo MySQL tụt `-53,0%` (`-62,8%` tải cao) và TiDB tụt `-42,0%`.
> - Lazy tầng ứng dụng biến đọc thành `UPDATE + fsync`, làm chính lệnh đọc đơn cũ trên MySQL chậm **35–51×** (`16,5 → 575–739,5 ms`).

Lời dẫn: Trong vận hành thực tế, nhiều khi cần thêm trường mới lên bảng triệu dòng ngay lúc đang mở bán. Thí nghiệm E1 phát hiện một bẫy nguy hiểm trên MySQL: ngay cả `ALGORITHM=INSTANT` bình thường chỉ mất 0,05 giây vẫn làm treo cứng cả bảng 57 giây nếu đụng đúng 1 truy vấn báo cáo mở 60 giây, do hàng đợi Metadata Lock. Đặt `lock_wait_timeout = 3` giây kèm retry cắt thời gian đóng băng xuống còn 2 giây. Trái lại, TiDB Online DDL không chặn các giao dịch mới (0 giây đóng băng). Ở pha chuyển gần 3 triệu dòng cũ, Batch lô 1.000 dòng nghỉ 20 ms giữ TPS cao nhất trên cả 3 hệ ở `q >= 25%`, còn Lazy ở tầng ứng dụng làm chính thao tác đọc chậm tới 35–51 lần trên MySQL. Ngay sau đây nhóm sẽ demo trực tiếp cơ chế này.

### Slide 18b (thêm mới): Demo trực tiếp đổi lược đồ khi đang bán hàng (2,5–3 phút)

> **Kịch bản demo trực tiếp (dữ liệu `demo_ose` trên Docker):**
> 1. MySQL 8.4 (Bẫy Metadata Lock): 1 phiên đọc giữ mở làm `ALTER ... INSTANT` và phiên mua hàng mới treo cứng (`performance_schema.metadata_locks`).
> 2. MySQL 8.4 (Gỡ bẫy và chuyển dữ liệu): Đặt `lock_wait_timeout = 3` (tự nhả sau 3 s), chạy Lazy (chứng minh lũy đẳng), chạy Batch nền và đối soát `invalid_rows = 0`.
> 3. TiDB v8.5.7 (Đối chiếu Online DDL): Phiên đọc vẫn giữ mở nhưng `SELECT` và `INSERT` đơn mới không bị chặn (`0 s` đóng băng), `DDL_JOBS` đạt `synced`.

*(Chi tiết thao tác, câu lệnh và lời thoại nằm ở Mục 4 bên dưới.)*

### Slide 19–21: Khuyến nghị, giới hạn và tổng kết (1,5 phút)

> **Ma trận khuyến nghị triển khai (Bảng 2.7.2 và Mục 2.7.4):**
> | Kịch bản | Khuyến nghị | Đánh đổi cần chấp nhận |
> | :--- | :--- | :--- |
> | Hot SKU cần đúng tuyệt đối | Trừ có điều kiện + chia slot (`N` thích ứng) + cấp mã theo lô + `UNIQUE(request_id)` | Phân mảnh cục bộ gần hết hàng; khoảng trống mã đơn |
> | Ưu tiên tốc độ cao nhất trên MongoDB | Chỉ dùng thiết kế nhúng (bỏ đa txn) khi có tầng đối soát và phục hồi đã kiểm chứng | Mất nguyên tử giữa kho và đơn nếu ứng dụng chết giữa chừng |
> | Mở rộng ngang TiDB | Tối ưu mô hình dữ liệu trước (chia slot, lô mã, `AUTO_RANDOM`), rồi mới thêm TiKV | Bật `rf=3` tốn `25–47%` TPS ghi trên nút `2 vCPU/TiKV` |
> | Đổi lược đồ bảng lớn dưới tải | Quy trình 4 bước: `lock_wait_timeout=3` (MySQL) → `INSTANT`/Online DDL → Batch `1.000` → Đối soát | Hoàn tất chậm hơn Eager `1,3–1,6×`, cần mã ứng dụng tương thích 2 phiên bản |
>
> **Bốn giới hạn công bố thẳng thắn:**
> 1. Chưa kiểm chứng máy chủ DBMS chết (failover) hoặc chia cắt mạng (mới kiểm chứng chết tiến trình ứng dụng).
> 2. Mục 2.6 và giết tiến trình trên MySQL/MongoDB chạy sơ bộ trên 1 VM Docker; lượt chính TiDB dùng `rf=1` để cô lập biến.
> 3. Chưa mô hình hóa giữ hàng có thời hạn (TTL), thanh toán bên thứ ba và các lớp đệm CDN/Redis ngoài DB.
> 4. Kết quả tuyệt đối giữa 3 hệ phụ thuộc cách chia `24 vCPU` (TiDB Server giữ `16 vCPU`, 3 TiKV còn `6 vCPU`).
>
> **Ba ý đọng lại:**
> 1. Tối ưu điểm nóng dữ liệu trước khi nâng phần cứng.
> 2. Đánh giá Flash-sale bằng số đơn thành công, độ trễ đuôi và 3 luật tồn kho thay vì nhìn TPS tổng.
> 3. Đổi lược đồ dưới tải cần bảo vệ Metadata Lock và chuyển dữ liệu theo lô nhỏ có kiểm soát.

Lời dẫn: Tổng hợp từ thực nghiệm và đối chiếu thực tế với Shopify, Shopee, Alibaba Cloud, nhóm rút ra 4 khuyến nghị kèm đúng phần đánh đổi của từng lựa chọn. Nhóm cũng nêu rõ 4 giới hạn phạm vi để không ngoại suy quá phần đã đo, đặc biệt là chưa mô phỏng sập nút DBMS và Mục 2.6 mới là số đo sơ bộ trên Docker. Ba ý nhóm muốn đọng lại là: phá điểm nóng dữ liệu trước khi thêm máy, đánh giá bằng số đơn thành công kèm 3 luật tồn kho thay vì nhìn TPS tổng, và luôn đặt thời gian chờ khóa ngắn cùng chuyển lô nhỏ khi đổi lược đồ dưới tải. Cảm ơn cô và các bạn đã lắng nghe, nhóm sẵn sàng trả lời câu hỏi phản biện.

## 4. Kịch bản demo trực tiếp hoàn chỉnh: Đổi lược đồ khi đang bán hàng

Kịch bản này kéo dài **2,5 đến 3 phút**, trình diễn 3 cảnh chính của Mục 2.6 (đồng bộ câu lệnh với [`docs/demo.md`](demo.md)). Nếu thời gian còn dưới 2 phút, có thể bỏ Cảnh 2B (Lazy/Batch) và chỉ giữ Cảnh 1, 2A và 3 để giữ đúng trọng tâm đối chiếu MySQL với TiDB.

### 4.1. Danh mục chuẩn bị trước khi lên bục thuyết trình (làm trước 15 phút)

1. **Khởi động sẵn cả MySQL và TiDB (hoặc chỉ bật 1 hệ tại một thời điểm nếu RAM máy dưới 16 GiB):**
   - Nếu máy thuyết trình có `>= 16 GiB RAM`, có thể bật sẵn đồng thời cả hai cụm Docker để chuyển cửa sổ tức thì không tốn 30 giây khởi động TiDB:
     ```bash
     docker compose -f docker/compose.mysql.yml up -d
     docker compose -f docker/compose.tidb.yml up -d
     ```
   - Nếu máy `8–12 GiB RAM`, chỉ bật MySQL trước; dùng video quay sẵn Cảnh 3 (TiDB) làm dự phòng.
2. **Cấu hình MySQL Workbench để nhìn rõ trên máy chiếu:**
   - Tăng cỡ chữ SQL Editor lên `15–16 pt` (`Edit -> Preferences -> Fonts & Colors`).
   - Đặt `DBMS connection read time out = 300` giây (`Edit -> Preferences -> SQL Editor`) để phiên bị treo không tự ngắt trước khi khán giả kịp thấy.
   - Mở **từng kết nối độc lập từ màn hình Home** (không dùng `Ctrl+T` trong cùng một kết nối vì `Ctrl+T` dùng chung phiên SQL nên sẽ không tạo được chờ khóa).
3. **Mở sẵn 7 kết nối (đặt tên và thứ tự rõ ràng trên thanh tab của Workbench):**
   - Nhóm MySQL (`127.0.0.1:13306`, user `root`, mật khẩu trống):
     - `MySQL-1 (Đọc dài)`
     - `MySQL-2 (DDL ALTER)`
     - `MySQL-3 (Khách mua hàng)`
     - `MySQL-4 (Giám sát MDL + Migration)`
   - Nhóm TiDB (`127.0.0.1:14000`, user `root`, mật khẩu trống):
     - `TiDB-1 (Đọc dài)`
     - `TiDB-2 (Online DDL)`
     - `TiDB-3 (Khách mua + DDL_JOBS)`
4. **Dán sẵn khối SQL của từng cảnh vào đúng từng tab trước giờ thuyết trình**, lúc lên bục chỉ bôi đen và bấm `Ctrl+Enter` theo thứ tự.
5. **Chạy sẵn khối khởi tạo dữ liệu mẫu trên cả MySQL (`MySQL-1`) và TiDB (`TiDB-1`) trước khi lên bục** để lúc demo không mất thời gian tạo bảng:

```sql
-- Chạy sẵn 1 lần ở MySQL-1 và 1 lần ở TiDB-1 trước khi lên thuyết trình
SET SQL_SAFE_UPDATES = 0;
CREATE DATABASE IF NOT EXISTS demo_ose;
USE demo_ose;
DROP TABLE IF EXISTS order_line, item;

CREATE TABLE item (i_id INT PRIMARY KEY, i_price INT NOT NULL);
CREATE TABLE order_line (
  ol_w_id INT NOT NULL, ol_d_id INT NOT NULL,
  ol_o_id INT NOT NULL, ol_number INT NOT NULL,
  ol_i_id INT NOT NULL, ol_quantity INT NOT NULL,
  PRIMARY KEY (ol_w_id, ol_d_id, ol_o_id, ol_number)
);

INSERT INTO item VALUES (1, 6000), (2, 3000), (3, 1500);
INSERT INTO order_line VALUES
  (1, 1, 1001, 1, 1, 2),  -- đơn cũ 1001 (i_price=6000 -> r=10% -> discount = 1200)
  (1, 1, 1002, 1, 2, 3),  -- đơn cũ 1002 (i_price=3000 -> r=5%  -> discount = 450)
  (1, 1, 1003, 1, 3, 4);  -- đơn cũ 1003 (i_price=1500 -> r=0%  -> discount = 0)
```

### 4.2. Cảnh 1: Tái hiện bẫy Metadata Lock trên MySQL 8.4 (45 giây)

Mục tiêu khán giả phải thấy: dù dùng `ALGORITHM=INSTANT`, chỉ 1 giao dịch đọc mở cũng khóa chặt cả bảng `order_line`, làm giao dịch đến sau đứng yên hoàn toàn.

| Bước | Tab thực hiện | Lệnh chạy (`Ctrl+Enter`) | Kết quả hiện trên màn hình | Lời thuyết minh trực tiếp |
| :---: | :--- | :--- | :--- | :--- |
| **1** | `MySQL-1` | `USE demo_ose; BEGIN; SELECT * FROM order_line LIMIT 1;` *(KHÔNG COMMIT)* | Trả về 1 dòng, giữ giao dịch mở | "Ở kết nối 1, một truy vấn báo cáo mở giao dịch đọc bảng `order_line` và chưa commit." |
| **2** | `MySQL-2` | `USE demo_ose; ALTER TABLE order_line ADD COLUMN ol_discount BIGINT NULL, ADD COLUMN ol_mig_state VARCHAR(16) NOT NULL DEFAULT 'UNMIGRATED', ALGORITHM=INSTANT;` | Vòng xoay chờ (treo) | "Ở kết nối 2, kỹ sư chạy `ALTER TABLE ... ALGORITHM=INSTANT`. Thay vì xong trong 0,05 giây, lệnh bị treo ngay." |
| **3** | `MySQL-3` | `USE demo_ose; SELECT * FROM order_line WHERE ol_o_id = 1001;` | Vòng xoay chờ (treo theo) | "Cùng lúc đó ở kết nối 3, một khách hàng bình thường chỉ đọc đơn 1001 cũng bị treo cứng theo." |
| **4** | `MySQL-4` | Xem câu lệnh truy vấn `metadata_locks` bên dưới | 3 dòng: `SHARED_READ GRANTED`, `EXCLUSIVE PENDING`, `SHARED_READ PENDING` | "Truy vấn `performance_schema.metadata_locks` cho thấy nguyên nhân: kết nối 1 giữ `SHARED_READ GRANTED`, lệnh `ALTER` xếp hàng `EXCLUSIVE PENDING` và chặn luôn mọi kết nối đến sau ở `PENDING`. Đây là cơ chế tạo ra 57 giây đóng băng ở Mục 2.6." |

Câu lệnh cho Bước 4 (`MySQL-4`):
```sql
SELECT OBJECT_SCHEMA, OBJECT_NAME, LOCK_TYPE, LOCK_STATUS, OWNER_THREAD_ID
FROM performance_schema.metadata_locks
WHERE OBJECT_SCHEMA = 'demo_ose' AND OBJECT_NAME = 'order_line';
```

### 4.3. Cảnh 2: Gỡ bẫy bằng `lock_wait_timeout = 3`, chuyển dữ liệu Lazy/Batch và đối soát trên MySQL (60 giây)

Mục tiêu khán giả phải thấy: (2A) `ALTER` tự thoát sau 3 giây, trả luồng cho khách hàng ngay; (2B) Lazy chạy lặp 2 lần chứng minh tính lũy đẳng (`1` rồi `0` dòng), Batch quét nốt phần còn lại, đối soát `invalid_rows = 0`.

#### Phần 2A: Gỡ bẫy MDL (25 giây)

1. Bấm nút **Stop (hủy câu lệnh đang chạy)** trên `MySQL-2`. Chỉ cho khán giả thấy tab `MySQL-3` lập tức chạy xong và trả về đơn `1001`.
2. Trên `MySQL-2`, chạy lại lệnh `ALTER` với giới hạn chờ khóa 3 giây:
   ```sql
   USE demo_ose;
   SET SESSION lock_wait_timeout = 3;
   ALTER TABLE order_line
     ADD COLUMN ol_discount BIGINT NULL,
     ADD COLUMN ol_mig_state VARCHAR(16) NOT NULL DEFAULT 'UNMIGRATED',
     ALGORITHM=INSTANT;
   ```
   - Kết quả phải thấy: sau đúng 3 giây, MySQL báo `Error Code: 1205. Lock wait timeout exceeded` và tự giải phóng hàng đợi.
   - Lời thuyết minh: "Khi đặt `lock_wait_timeout = 3`, lệnh `ALTER` tự rút sau 3 giây thay vì khóa chết toàn hệ thống."
3. Sang `MySQL-1`, chạy `COMMIT;` (kết thúc truy vấn báo cáo).
4. Quay lại `MySQL-2`, chạy lại đúng câu `ALTER TABLE ... ALGORITHM=INSTANT;` trên.
   - Kết quả phải thấy: hoàn tất ngay trong `< 0,1 s`.

#### Phần 2B: Mô phỏng Expand, Migrate (Lazy + Batch) và đối soát (35 giây)

Chạy từng câu (hoặc chạy khối 4 bước) trên `MySQL-4`:

```sql
SET SQL_SAFE_UPDATES = 0;
USE demo_ose;

-- (1) Đơn hàng mới (ol_o_id > 3000) ghi sẵn ol_discount và MIGRATED
INSERT INTO order_line VALUES (1, 1, 3002, 1, 1, 2, 1200, 'MIGRATED');

-- (2a) Lazy lần 1 khi khách xem đơn cũ 1001 -> 1 row affected
UPDATE order_line ol JOIN item i ON i.i_id = ol.ol_i_id
SET ol.ol_discount = (ol.ol_quantity * i.i_price *
      CASE WHEN i.i_price >= 5000 THEN 10 WHEN i.i_price >= 2500 THEN 5 ELSE 0 END) DIV 100,
    ol.ol_mig_state = 'MIGRATED'
WHERE ol.ol_w_id = 1 AND ol.ol_d_id = 1 AND ol.ol_o_id = 1001
  AND ol.ol_mig_state = 'UNMIGRATED';

-- (2b) Lazy lần 2 cho chính đơn 1001 -> 0 rows affected (chứng minh lũy đẳng)
UPDATE order_line ol JOIN item i ON i.i_id = ol.ol_i_id
SET ol.ol_discount = (ol.ol_quantity * i.i_price *
      CASE WHEN i.i_price >= 5000 THEN 10 WHEN i.i_price >= 2500 THEN 5 ELSE 0 END) DIV 100,
    ol.ol_mig_state = 'MIGRATED'
WHERE ol.ol_w_id = 1 AND ol.ol_d_id = 1 AND ol.ol_o_id = 1001
  AND ol.ol_mig_state = 'UNMIGRATED';

-- (3) Batch nền quét theo tiền tố khóa chính cho các đơn cũ còn lại (1002, 1003) -> 2 rows affected
UPDATE order_line ol JOIN item i ON i.i_id = ol.ol_i_id
SET ol.ol_discount = (ol.ol_quantity * i.i_price *
      CASE WHEN i.i_price >= 5000 THEN 10 WHEN i.i_price >= 2500 THEN 5 ELSE 0 END) DIV 100,
    ol.ol_mig_state = 'MIGRATED'
WHERE ol.ol_w_id = 1 AND ol.ol_d_id = 1 AND ol.ol_o_id BETWEEN 1001 AND 3000
  AND ol.ol_mig_state = 'UNMIGRATED';

-- (4) Đối soát toàn bảng: invalid_rows phải bằng 0
SELECT ol.ol_o_id, ol.ol_quantity, ol.ol_discount, ol.ol_mig_state,
       (SELECT COUNT(*) FROM order_line ol2 JOIN item i2 ON i2.i_id = ol2.ol_i_id
        WHERE ol2.ol_mig_state <> 'MIGRATED' OR ol2.ol_discount IS NULL
           OR ol2.ol_discount <> (ol2.ol_quantity * i2.i_price *
              CASE WHEN i2.i_price >= 5000 THEN 10 WHEN i2.i_price >= 2500 THEN 5 ELSE 0 END) DIV 100
       ) AS invalid_rows
FROM order_line ol
ORDER BY ol.ol_o_id;
```

- Kết quả phải thấy: bốn câu ghi lần lượt sửa `1`, `1`, `0`, `2` dòng; bảng đối soát cuối có đủ 4 đơn (`1001 -> 1200`, `1002 -> 450`, `1003 -> 0`, `3002 -> 1200`), toàn bộ `'MIGRATED'` và `invalid_rows = 0`.
- Lời thuyết minh: "Sau khi thêm cột, đơn mới `3002` ghi sẵn chiết khấu. Nếu chuyển lười trên đơn `1001`, lần đầu sửa 1 dòng, chạy lại lần hai sửa 0 dòng chứng minh tính lũy đẳng. Sau đó luồng Batch nền quét nốt các đơn `1002`, `1003` theo dải khóa chính. Câu truy vấn cuối xác nhận `invalid_rows = 0`."

### 4.4. Cảnh 3: Đối chiếu Online DDL không chặn trên TiDB v8.5.7 (45 giây)

Mục tiêu khán giả phải thấy: kịch bản giống hệt MySQL (1 phiên đọc giữ mở), nhưng giao dịch đọc và chèn đơn hàng mới vẫn chạy bình thường với `0 s` đóng băng.

| Bước | Tab thực hiện | Lệnh chạy (`Ctrl+Enter`) | Kết quả hiện trên màn hình | Lời thuyết minh trực tiếp |
| :---: | :--- | :--- | :--- | :--- |
| **1** | `TiDB-1` | `USE demo_ose; BEGIN; SELECT * FROM order_line LIMIT 1;` *(KHÔNG COMMIT)* | Trả về 1 dòng, giữ giao dịch mở | "Chuyển sang TiDB với đúng kịch bản đó: kết nối 1 mở giao dịch đọc dài." |
| **2** | `TiDB-2` | `USE demo_ose; ALTER TABLE order_line ADD COLUMN ol_discount BIGINT NULL, ADD COLUMN ol_mig_state VARCHAR(16) NOT NULL DEFAULT 'UNMIGRATED';` | Đang chờ phiên đọc cũ kết thúc | "Kết nối 2 phát lệnh `ALTER TABLE ADD COLUMN`. DDL của TiDB cũng tự đợi phiên đọc cũ kết thúc để tránh lỗi đổi lược đồ." |
| **3** | `TiDB-3` | `USE demo_ose; SELECT * FROM order_line WHERE ol_o_id = 1001; INSERT INTO order_line VALUES (1, 1, 3001, 1, 1, 1);` | Chạy xong ngay, không bị treo | "Nhưng ở kết nối 3, khách hàng đọc đơn `1001` và chèn đơn mới `3001` đều hoàn tất ngay lập tức. Đây là khác biệt của Online DDL đa phiên bản trên TiDB: `0 s` đóng băng." |
| **4** | `TiDB-1` rồi `TiDB-3` | Chạy `COMMIT;` ở `TiDB-1`, sau đó chạy truy vấn `DDL_JOBS` ở `TiDB-3` | `SCHEMA_STATE = public`, `STATE = synced` | "Khi kết nối 1 `COMMIT`, công việc DDL hoàn tất trạng thái `synced`." |

Câu lệnh kiểm tra công việc DDL ở Bước 4 (`TiDB-3`):
```sql
SELECT JOB_ID, TABLE_NAME, JOB_TYPE, SCHEMA_STATE, STATE
FROM information_schema.DDL_JOBS
WHERE DB_NAME = 'demo_ose' AND TABLE_NAME = 'order_line'
ORDER BY JOB_ID DESC LIMIT 1;
```

*(Tùy chọn khi hội đồng hỏi thêm về MongoDB trong phần Q&A: mở nhanh `mongosh` chạy khối mục D4 trong [`docs/demo.md`](demo.md) để cho thấy tài liệu cũ không có trường `ol_discount` vẫn sống chung với tài liệu mới và được chuyển đổi bằng `bulkWrite` với `writeConcern: {w: "majority", j: true}`.)*

### 4.5. Phương án xử lý sự cố và dọn dẹp nhanh

1. **Nếu cần chạy lại từ đầu trong 5 giây (khi chạy nháp hoặc lỡ tay bấm nhầm):**
   - Bấm Stop các câu đang chờ, chạy `ROLLBACK;` ở `MySQL-1` và `TiDB-1`, sau đó chạy lại khối khởi tạo bảng `DROP TABLE IF EXISTS order_line, item; ...` ở Mục 4.1.
2. **Nếu máy chiếu hoặc Docker gặp trục trặc bất ngờ tại phòng bảo vệ (Kế hoạch B):**
   - Quay sẵn 1 đoạn video màn hình không tiếng dài ~90 giây ghi lại Cảnh 1, 2A và 3 rồi lưu trong cùng thư mục với file slide, kèm ảnh chụp 3 biểu đồ [`fig6_e1_mdl_freeze.png`](figures/2.4/fig6_e1_mdl_freeze.png), [`fig6_e2_strategies.png`](figures/2.4/fig6_e2_strategies.png) và [`fig6b_e3_q_sweep.png`](figures/2.4/fig6b_e3_q_sweep.png) để chuyển sang thuyết minh ngay không mất nhịp.
3. **Dọn dẹp sau khi bảo vệ xong:**
   ```sql
   DROP DATABASE IF EXISTS demo_ose;
   ```
   ```bash
   docker compose -f docker/compose.mysql.yml stop
   docker compose -f docker/compose.tidb.yml stop
   ```
