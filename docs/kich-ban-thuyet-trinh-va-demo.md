# Kịch bản thuyết trình (12–15 phút), nội dung slide và hướng dẫn chỉnh sửa Canva

Tài liệu này xây dựng lại bộ slide và kịch bản thuyết trình 12–15 phút cho buổi bảo vệ Bài tập lớn môn Hệ quản trị cơ sở dữ liệu của Nhóm 16 (đề tài: *Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB*).

So với bản mẫu 21 slide Canva ban đầu, bản này lược bỏ toàn bộ 3 slide chèn video demo (Slide 11, 13, 17 cũ), thu gọn phần phụ Đổi lược đồ khi đang bán hàng về đúng 1 slide ngắn kèm demo nhẹ (tổng 1–1,5 phút), và dồn trọng tâm thời lượng (~8,5–9 phút) để phân tích sâu cơ chế nội tại cùng bằng chứng thực nghiệm của Mục 2.2–2.5.

## 1. Cấu trúc 18 slide và phân bổ thời lượng (mục tiêu 14 phút, dự phòng 1 phút)

| Chặng | Slide mới | Ánh xạ từ 21 slide Canva cũ | Nội dung trọng tâm | Thời lượng |
| :--- | :--- | :--- | :--- | :---: |
| 1. Mở đầu & bài toán | Slide 1–4 | Giữ Slide 1–4 (bổ sung 11-11 & Mục 2.7.4 vào Slide 3) | Dẫn chứng 0h00 ngày 11-11, 3 rủi ro trên 1 dòng tồn kho, liên hệ Shopify/Shopee/Alibaba Cloud, 4 mục tiêu | 2,0 phút |
| 2. Ba DBMS & phương pháp đo | Slide 5–8 | Giữ Slide 5–8 (bổ sung lý do chọn 3 hệ, lý do tùy biến TPC-C, Pilot & QC) | Kiến trúc 3 hệ, 3 luật tồn kho, 5 tùy biến TPC-C, hạ tầng AWS `24 vCPU / 60 GiB / 3 GiB / 3.000 IOPS`, quy mô 839 + 159 lượt | 2,5 phút |
| 3. Thực nghiệm 1 (Mục 2.2) | Slide 9 | Nâng cấp Slide 9 | Chẩn đoán điểm nghẽn Hot SKU: vì sao `θ ≤ 0,7` đi ngang (`73%` chờ khóa nền), sụp `2,8–3,7×` ở "một món", `p99 ~345 ms` MongoDB và bẫy TPS ảo 256 client | 1,5 phút |
| 4. Thực nghiệm 2 (Mục 2.3) | Slide 10–11 | Nâng cấp Slide 10 & 12 (**xóa Slide 11 & 13 video**) | Chứng minh không bán vượt (`p0` tồn không âm nhưng bán vượt `7,6×`, TiDB Pessimistic vs MongoDB Snapshot), chịu lỗi `SIGKILL` (76 & 95 lần + đối chứng âm 51 đơn trùng), khoảng hở nguyên tử Thiết kế (b) | 2,25 phút |
| 5. Thực nghiệm 3 (Mục 2.4) | Slide 12–13 | Nâng cấp Slide 14 & 15 | Chứng minh chia slot `5,9–8,5×` + tách biến cấp mã theo lô `1,2–2,5×` (dịch chuyển nút cổ chai) + xử lý pha cạn kho; phân tích độ nhạy ngưỡng `p3` (`500` vs `1.000–2.000 ms`) và cơ chế riêng (`SP +69%` thật vs `NOWAIT −10%` đơn ảo, Thiết kế b `9,9×`, TiDB Optimistic sụp `−91%`) | 2,75 phút |
| 6. Thực nghiệm 4 (Mục 2.5) | Slide 14–15 | Nâng cấp Slide 16 & **thay Slide 17 video bằng Slide 15 mới** | Ma trận tương tác 2×2 lặp 2 lần dựng cụm (`1,22–1,29×` vs `1,37–1,44×` vs `3,44–3,80×`), `AUTO_RANDOM` (`2,20× → 2,82×`), chu trình đảo thứ tự ABA `rf=3 → rf=1 → rf=3` (`−25–47%`, bằng chứng CPU Raft `200%` vs đĩa `39–48%`) | 2,0 phút |
| 7. Mở rộng (Mục 2.6, phần phụ) | Slide 16 | Giữ gọn Slide 18 | 1 slide ngắn: bài toán 3 triệu dòng `order_line`, bẫy MDL `57 s → 2 s` vs TiDB `0 s`, Batch `1.000` vs Eager/Lazy, quy trình 4 bước và demo nhẹ 30–40 giây | 1,25 phút |
| 8. Khuyến nghị & kết luận | Slide 17–18 | Gộp Slide 19–20 thành Slide 17, giữ Slide 21 làm Slide 18 | Ma trận quyết định gắn Mục 2.7.4, 4 giới hạn trung thực, 3 ý đọng lại | 1,25 phút |
| **Tổng cộng** | **18 slide** | **Xóa 3 slide video, gộp 19–20, thêm 1 slide phân tích `rf=3`** | **Trọng tâm 8,5 phút vào phân tích cơ chế và chứng minh thực nghiệm 2.2–2.5** | **14,0 phút** |

## 2. Danh sách thao tác sửa trực tiếp trên Canva

1. **Xóa 3 slide chèn video demo cũ:** Xóa Slide 11 (`Demo A`), Slide 13 (`Demo B`) và thay Slide 17 (`Demo: thêm TiKV và chia slot`) bằng slide phân tích sâu chi phí sao chép `rf=3` và đơn nhiều kho (Slide 15 mới).
2. **Bổ sung bối cảnh và lý do thiết kế (Slide 3, 5, 7):** Thêm 1 dòng dẫn chứng ngày sale 11-11 cùng hộp liên hệ thực tiễn Mục 2.7.4 ở Slide 3; ghi rõ lý do chọn 3 DBMS ở Slide 5; ghi rõ lý do tùy biến TPC-C, thông số `3 GiB cache / 3.000 IOPS` và 2 bước kiểm soát chất lượng (`nofile 64.000`, `20↔24 vCPU`) ở Slide 7.
3. **Đào sâu giải thích cơ chế và chứng minh giải pháp (Slide 9–15):** Mỗi slide thực nghiệm trình bày đủ 3 lớp gồm *số liệu đo chính -> giải thích cơ chế nội bộ DBMS -> bằng chứng tách biến hoặc đối chứng âm*.
4. **Thu gọn Mục 2.6 về đúng 1 slide (Slide 16):** Giữ biểu đồ/số liệu gọn gàng, quy trình 4 bước và 1 hộp nhỏ cho demo nhẹ (chỉ mở nhanh MySQL Workbench 30–40 giây hoặc ảnh chụp `metadata_locks`).
5. **Gộp Slide 19 và Slide 20 cũ thành Slide 17:** Đưa ma trận khuyến nghị đặt cạnh 4 giới hạn phạm vi để kết bài sắc gọn trong 1 phút.

## 3. Nội dung chi tiết 18 slide và lời dẫn (Speaker Notes)

Phần trong khối trích dẫn là chữ đặt trên slide (ngắn gọn, sẵn sàng chép vào Canva). Phần "Lời dẫn" là gợi ý trình bày tự nhiên, giữ đúng nhịp 14 phút.

### Slide 1: Trang bìa (15 giây)

> **Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB**
> Nhóm 16: Nguyễn Mạnh Cường (`24020052`), Hoàng Xuân Lực (`24020214`), Tạ Duy Anh (`24020025`)
> GVHD: TS. Nguyễn Thị Cẩm Vân · Khoa CNTT, Trường ĐH Công nghệ – ĐHQGHN

Lời dẫn: Kính chào cô và các bạn. Nhóm 16 trình bày đề tài *Phân tích và tối ưu hiệu năng giao dịch Flash-sale trên MySQL, MongoDB và TiDB*. Bài trình bày tập trung vào cơ chế gây nghẽn, bằng chứng thực nghiệm kiểm chứng tính đúng đắn, các giải pháp tối ưu trên ba hệ quản trị và phần mở rộng đổi lược đồ dưới tải.

### Slide 2: Mục lục trình bày (15 giây)

> 1. Bài toán Flash-sale 11-11 và liên hệ thực tiễn
> 2. Ba DBMS lựa chọn, benchmark TPC-C tùy biến và thiết lập công bằng
> 3. Chẩn đoán nghẽn Hot SKU (Mục 2.2)
> 4. Chứng minh không bán vượt và không trùng đơn (Mục 2.3)
> 5. Chứng minh giải pháp giảm nghẽn và mở rộng ngang TiDB (Mục 2.4–2.5)
> 6. Mở rộng đổi lược đồ dưới tải (Mục 2.6) và khuyến nghị triển khai

Lời dẫn: Bài thuyết trình đi qua 6 phần, dành hơn một nửa thời lượng cho việc giải thích cơ chế và chứng minh giải pháp từ dữ liệu thực nghiệm.

### Slide 3: Bài toán ngày sale 11-11 và liên hệ thực tiễn (1 phút)

> **Bối cảnh 0h00 ngày 11-11:** Hàng nghìn người mua cùng cập nhật chung một bản ghi tồn kho `stock(w, i)` và ghi đơn hàng trong cùng giao dịch.
>
> **Ba rủi ro xảy ra đồng thời:**
> - Nghẽn ghi: giao dịch xếp hàng chờ khóa hoặc bị hủy rồi thử lại liên tục.
> - Bán vượt tồn kho (oversell): ghi đè làm tổng hàng bán vượt lượng kho bị trừ.
> - Trùng đơn: ứng dụng đứt kết nối sau khi DB đã chốt, gửi lại tạo đơn thứ hai.
>
> **Cách các nền tảng lớn giải quyết (Mục 2.7.4):**
> - Shopify: bỏ Redis quay về MySQL ACID cho giữ hàng, tách tồn kho thành pool tối đa 1.000 dòng kèm `SKIP LOCKED` và điều tiết biên Nginx/Lua.
> - Shopee: vận hành >20 cụm TiDB (>400 nút) cho tải lớn và Online DDL, nhưng phải tối ưu lại mô hình dữ liệu khi chuyển từ MySQL.
> - Alibaba Cloud: dùng Tair/Redis Lua trong RAM (>100.000 QPS) và hàng đợi bất đồng bộ, đòi hỏi cơ chế đối soát xuyên hàng đợi để tránh lệch kho.

Lời dẫn: Đúng 0 giờ ngày sale 11-11, hàng nghìn khách hàng cùng bấm mua một mặt hàng giảm sâu. Tải bán hàng ngày thường trải đều trên hàng trăm nghìn mã hàng, còn Flash-sale dồn toàn bộ giao dịch ghi vào đúng một dòng tồn kho. Nếu xử lý kém, hệ thống sẽ nghẽn, bán vượt kho hoặc sinh đơn trùng khi mạng lỗi. Đối chiếu thực tế ở Mục 2.7.4, các hãng lớn đi theo những hướng khác nhau: Shopify tách dòng tồn kho ngay trên MySQL ACID, Shopee chạy TiDB phân tán nhưng vẫn phải sửa mô hình dữ liệu, còn Alibaba Cloud trừ kho trong RAM bằng Tair nhưng phải giải bài toán đối soát giữa lớp đệm và CSDL đơn hàng. Nhóm cô lập đúng tầng giao dịch CSDL bền vững để đo và lý giải tận gốc các cơ chế này.

### Slide 4: Bốn câu hỏi nghiên cứu trọng tâm (30 giây)

> **Mục tiêu:** Chứng minh giải pháp giảm nghẽn mà vẫn đúng từng đơn bằng số liệu thực nghiệm và đối chứng cơ chế.
> 1. Nghẽn do đâu khi nhiều người cùng mua một món? (Mục 2.2)
> 2. Làm sao không bán vượt, không trùng đơn kể cả khi ứng dụng bị giết đột ngột? (Mục 2.3)
> 3. Tối ưu nào thực sự giảm nghẽn và khi nào chi phí vượt lợi ích? (Mục 2.4)
> 4. Thêm TiKV và bật `rf=3` trên TiDB giúp gì, tốn gì? (Mục 2.5) · Mở rộng: Đổi lược đồ khi đang bán hàng (Mục 2.6)

Lời dẫn: Bốn trục nghiên cứu chính đi từ chẩn đoán nghẽn, chứng minh tính đúng đắn, tách hiệu quả từng giải pháp tối ưu đến mở rộng ngang và chi phí sao chép trên TiDB, kèm phần mở rộng đổi lược đồ.

### Slide 5: Ba DBMS lựa chọn và lý do đối chiếu (45 giây)

> | Tiêu chí | MySQL 8.4.8 (InnoDB) | MongoDB 8.0.20 (WiredTiger) | TiDB v8.5.7 (TiDB/PD/TiKV) |
> | :--- | :--- | :--- | :--- |
> | Lý do lựa chọn | Hệ đối chứng RDBMS đơn nút quen thuộc | Đại diện NoSQL tài liệu; đối chiếu Thiết kế (a) đa giao dịch và (b) nhúng bỏ đa giao dịch | Đại diện NewSQL phân tán, tương thích SQL/ACID, có Multi-Raft và Online DDL |
> | Kiểm soát xung đột ghi–ghi | MVCC + khóa dòng bi quan 2PL (xếp hàng chờ) | MVCC + phát hiện xung đột ghi mức tài liệu (hủy và thử lại) | MVCC (TSO) + khóa bi quan hoặc lạc quan + Percolator 2PC |
> | Nút thắt dự kiến | Hàng chờ khóa `X,REC_NOT_GAP` | Bão `WriteConflict` và backoff | Region nóng trên 1 TiKV Leader, chi phí 2PC/Raft |

Lời dẫn: Nhóm chọn ba đại diện cho ba trường phái kiến trúc: MySQL 8.4 làm hệ đối chứng RDBMS đơn nút, MongoDB 8.0 đại diện NoSQL hướng tài liệu với hai cách thiết kế có và không giao dịch đa tài liệu, và TiDB 8.5 đại diện NewSQL phân tán. Cả ba đều dùng MVCC, nhưng MVCC chỉ ngăn đọc chặn ghi, còn Flash-sale là xung đột ghi với ghi trên cùng bản ghi nên ba hệ phải chọn hai triết lý trái ngược: xếp hàng chờ khóa (2PL) hoặc hủy và thử lại (WriteConflict).

### Slide 6: Ba luật bất biến và 4 biến thể trừ tồn kho (45 giây)

> **Ba luật kiểm định độc lập sau mỗi lượt (2 lớp: Python validator + truy vấn `doc_reconciliation` trên DB):**
> 1. Không âm kho (`INV1`): mọi `s_quantity >= 0` và mọi `ss_quantity >= 0`.
> 2. Khớp sổ sách (`INV2`): `tồn đầu - tồn cuối = tổng ol_quantity` cộng trực tiếp từ `order_line` (kiểm đủ `1..o_ol_cnt`, không có dòng mồ côi).
> 3. Không trùng đơn (`INV3`): tập `request_id` ứng dụng nhận `ACK` khớp 1-1 với `orders` (`UNIQUE(request_id)`).
>
> **Bốn phương pháp trừ kho đối chiếu:**
> - `p0` Đọc rồi ghi đè: đọc không khóa rồi ghi hằng số (đối chứng lỗi mất cập nhật).
> - `p1` Trừ có điều kiện: `UPDATE ... SET s_quantity = s_quantity - q WHERE ... AND s_quantity >= q`.
> - `p2` Chia slot: tách dòng nóng thành `N` dòng `stock_slot` (`N = 1, 3, 9, 27`) kèm cấp mã đơn theo lô `50`.
> - `p3` Chia slot + điều tiết tải vòng mở: AIMD hạ mức đồng thời khi `p99` hoặc tỉ lệ hủy vượt ngưỡng.

Lời dẫn: Mọi con số hiệu năng chỉ được chấp nhận khi đạt cả 3 luật bất biến sau mỗi lượt chạy, kiểm chéo độc lập bằng cả Python validator lẫn truy vấn trực tiếp trên DBMS. Sai bất kỳ luật nào, lượt đo bị gắn nhãn `INVALID` và loại khỏi bảng hiệu năng.

### Slide 7: Benchmark TPC-C tùy biến, môi trường AWS và kiểm soát nhiễu (1 phút)

> **Vì sao tùy biến TPC-C?** TPC-C chuẩn chọn món theo `NURand` trên 100.000 mặt hàng quá loãng và tự bù `+91` khi tồn `< 10` nên không tạo được điểm nóng hay hết hàng. Nhóm giữ 9 bảng TPC-C (`W=10` ở 2.2–2.4 & 2.6; `W=12` ở 2.5) và chỉnh 5 điểm:
> - `New-Order` 1–5 món (tỉ lệ 1:1 với `Payment`); tách chế độ đo tốc độ (tồn `10^9`) và kiểm hết hàng (tồn `1.000`); bỏ cập nhật `w_ytd/d_ytd`; tắt FK + thêm `UNIQUE(request_id)`; phân phối Zipf `θ ∈ {0; 0,5; 0,7; 0,9}` qua hoán vị theo seed + chế độ "một món".
>
> **Thiết lập công bằng trên AWS đa VM (Mục 2.2–2.5):**
> - Cùng ngân sách `24 vCPU / 60 GiB RAM` (TiDB: `16` SQL + `2` PD + `3×2` TiKV), máy tải Python riêng `16 vCPU` (`CPU < 80%`).
> - Cùng bộ nhớ đệm `3 GiB` (nâng từ 128 MiB sau Pilot cho thấy MySQL mặc định nghẽn đĩa +60% TPS khi lên 3 GiB); đĩa EBS gp3 cố định `3.000 IOPS` (dưới baseline `3.600 IOPS` của nút TiKV để tránh tụt tín chỉ burst).
> - Cùng ghi bền đồng bộ (`flush=1, sync_binlog=1` / `{w: majority, j: true}` / Raft sync); 3 lần lặp (`30 s` warmup + `60 s` đo), báo cáo trung vị + `min–max`.
> - **Tự phát hiện & sửa lỗi đo:** nâng `nofile` MongoDB `1.024 → 64.000` (đo lại 27 lượt ở 256c, lỗi giảm `23.613 → 0`); chạy đảo thứ tự MySQL `20 → 24 → 20 vCPU` loại biến nhiễu buffer pool.

Lời dẫn: Nhóm kế thừa 9 bảng TPC-C để giữ độ phức tạp nghiệp vụ nhưng tùy biến 5 điểm để ép tranh chấp cực đoan và tái lập chính xác dãy yêu cầu giữa ba hệ. Ba quyết định hạ tầng quan trọng đều rút từ các thí nghiệm Pilot: cấp đồng bộ `3 GiB` cache cho cả ba hệ thay vì để MySQL ở mặc định `128 MiB`; giữ đĩa `3.000 IOPS` vì nút TiKV chỉ duy trì bền vững `3.600 IOPS`, đặt `10.000 IOPS` sẽ tụt burst sau 30 phút làm mất khả năng tái lập; và chủ động sửa triệt để lỗi `nofile` ở 256 client MongoDB cùng phép đo kiểm soát `20 → 24 → 20 vCPU` trên MySQL.

### Slide 8: Chuyển tiếp, quy mô bằng chứng thực nghiệm (15 giây)

> - **839** lượt đo chính thức AWS (`825 VALID`, `14 INVALID` rơi duy nhất vào đối chứng sai `p0`)
> - **285 / 285** ô số liệu đối chiếu tự động từ CSV/JSON gốc: **0 sai lệch** (`verify_doc_numbers.py`)
> - **6 / 6** kịch bản tiêm lỗi xác định đạt + kiểm chứng `SIGKILL` có đối chứng âm
> - **159 / 159** lượt `VALID` cho mở rộng đổi lược đồ trên Docker (gắn nhãn *sơ bộ*)

Lời dẫn: Toàn bộ các kết luận tiếp theo đều dựa trên 839 lượt đo chính thức trên AWS, 159 lượt sơ bộ đổi lược đồ và được kiểm chéo tự động 285 ô số liệu không có sai lệch.

### Slide 9: Thực nghiệm 1 (Mục 2.2), chẩn đoán nghẽn Hot SKU và bẫy "TPS ảo" (1,5 phút)

> **Biểu đồ TPS ở 64 client (giảm `2,8–3,7×` khi dồn vào "một món"):**
> - `θ = 0 → 0,7` gần như đi ngang: MySQL `1.416 → 1.392`, MongoDB `1.884 → 1.867`, TiDB `956 → 983`.
> - Chế độ "một món": MySQL **`426`** (`↓3,3×`), MongoDB **`673`** (`↓2,8×`), TiDB **`255`** (`↓3,7×`).
>
> **Ba phát hiện cơ chế đằng sau con số:**
> 1. Vì sao `θ ≤ 0,7` đi ngang? Ở 1 kho, mọi `New-Order` tranh 10 bộ đếm `district.d_next_o_id` (chờ khóa nền MySQL đã là **`73%`** ngay tại `θ = 0`), che khuất tranh chấp nhẹ trên `stock`. Đến "một món", 1 dòng `stock` tuần tự hóa hệ thống, đẩy chờ khóa dòng lên **`97%`** (`0%` abort).
> 2. Vì sao `p99` MongoDB luôn dừng quanh `~345 ms`? WiredTiger ném **`75.207` lỗi `write_conflict`/lượt** (`40,4%` retry). Năm bậc backoff lũy thừa (`10+20+40+80+160 = 310 ms`) cộng thời gian thực thi ghìm chặt `p99` ở `338–354 ms`.
> 3. Bẫy "TPS ảo" ở 256 client: MongoDB tăng TPS tổng `673 → 1.153`, nhưng **số đơn đặt hàng thành công giảm từ `16.385` xuống `15.096`** (`72%` yêu cầu đặt hàng thất bại sau 5 lần retry; phần TPS tăng hoàn toàn do `Payment` không đụng món nóng tăng `23.977 → 54.052`).

Lời dẫn: Nhìn vào biểu đồ, điểm đáng chú ý đầu tiên là từ `θ = 0` đến `0,7`, thông lượng cả ba hệ hầu như không giảm. Nguyên nhân nằm ở cấu hình một kho: mọi đơn hàng phải khóa 10 dòng `district` để lấy mã đơn, tạo nền chờ khóa sẵn 73% trên MySQL ngay ở tải đều, che khuất tranh chấp nhỏ trên `stock`. Chỉ khi tất cả 64 client đâm vào đúng một mặt hàng, hàng chờ khóa trên dòng `stock` mới hoàn toàn tuần tự hóa hệ thống: MySQL dành 97% thời gian client để chờ khóa nhưng không hủy đơn nào; TiDB đi ngang tuyệt đối ở ~255 TPS và đẩy `p99` lên 2,27 giây; còn MongoDB rơi vào bão `75.207` lỗi `write_conflict` mỗi phút với `p99` bị ghìm bởi chính tổng thời gian 5 bậc backoff `310 ms`. Đặc biệt ở 256 client, TPS tổng của MongoDB trông tăng lên `1.153`, nhưng tách riêng giao dịch mới thấy số đơn đặt thành công lại giảm từ `16.385` xuống `15.096` vì 72% yêu cầu đặt hàng thất bại, còn `Payment` chạy bù kéo TPS tổng lên. Đây là bằng chứng đầu tiên cho thấy đo Flash-sale bằng TPS tổng rất dễ ngộ nhận.

### Slide 10: Thực nghiệm 2a (Mục 2.3.1), không bán vượt và cơ chế trái ngược TiDB vs MongoDB (1,25 phút)

> **Kết quả đối chứng đọc rồi ghi đè (`p0`) và các cách có bảo vệ:**
> | Hệ DBMS | Lượt `p0` sai | Dòng lệch INV2 | Ở tồn `1.000`: tồn cuối / tổng đã bán | Các cách có bảo vệ (`p1`, `p2`, `p3`) |
> | :--- | :---: | :---: | :--- | :---: |
> | MySQL 8.4 | **7 / 7 `INVALID`** | `1.328` | Tồn cuối = `0` (**INV1 PASS**), bán **`7.629`** (**vượt 7,63×**) | `100% VALID` (27/27 hết hàng thực) |
> | TiDB 8.5 (`pessimistic`) | **7 / 7 `INVALID`** | `1.031` | Tồn cuối = `0` (**INV1 PASS**), bán **`7.586`** (**vượt 7,59×**) | `100% VALID` |
> | MongoDB 8.0 (`snapshot`) | **0 / 21 `INVALID`** | `0` | Khớp đúng `1.000` (`179–189` đơn) | `100% VALID` |
>
> **Giải thích hai câu hỏi cốt lõi:**
> - Vì sao `s_quantity` không âm mà vẫn bán vượt gấp 7,6 lần? Do ứng dụng kiểm `current >= qty` trước khi ghi hằng `current - qty` (luôn `>= 0`), nhưng 8 client cùng đọc `500` và lần lượt ghi đè `495` làm 8 đơn cùng chốt mà kho chỉ giảm 1 lần. Do đó Luật 1 (`>= 0`) là chưa đủ; bắt buộc có Luật 2 cộng trực tiếp từ `order_line`.
> - Vì sao TiDB và MongoDB cùng đọc snapshot nhưng kết quả trái ngược? TiDB chế độ `pessimistic` giữ đúng ngữ nghĩa MySQL: `SELECT` đọc snapshot cũ (`start_ts`), còn `UPDATE` chuyển sang *current read* mà không kiểm xung đột với `start_ts` nên ghi đè mất cập nhật. Ngược lại, WiredTiger áp dụng *First-Updater-Wins* so với `read_timestamp`, hủy ngay giao dịch đến sau bằng `WriteConflict` (`3.075–78.699` lỗi/lượt). *(Không dựa vào cơ chế ngầm để viết `p0`; luôn dùng cập nhật nguyên tử có điều kiện `p1`.)*

Lời dẫn: Sang Mục 2.3, nhóm kiểm chứng tính đúng đắn bằng cách chủ động chạy cả mẫu viết sai `p0` (đọc rồi ghi đè). Kết quả cho thấy hai điểm rõ ràng. Thứ nhất, trên lượt tồn nhỏ 1.000 sản phẩm, cả MySQL và TiDB đều kết thúc với tồn kho bằng 0 (tức Luật 1 không âm kho vẫn đạt), nhưng cộng trực tiếp từ bảng `order_line` lại ghi nhận hơn 7.580 sản phẩm đã bán, tức bán vượt gấp 7,6 lần tồn kho thực. Điều này chứng minh nếu chỉ kiểm tra tồn kho không âm sẽ bỏ lọt hoàn toàn lỗi bán vượt. Thứ hai, dù TiDB và MongoDB đều dùng snapshot isolation, TiDB chế độ bi quan giữ đúng hành vi MySQL là cho phép `UPDATE` đọc hiện tại mà không so xung đột với snapshot cũ, trong khi MongoDB WiredTiger hủy ngay giao dịch đến sau bằng `WriteConflict`. Dùng lệnh cập nhật có điều kiện `p1` gộp kiểm tra và trừ kho làm một thao tác nguyên tử xử lý triệt để lỗi này trên cả ba hệ.

### Slide 11: Thực nghiệm 2b (Mục 2.3.2–2.3.3), chịu lỗi `SIGKILL`, đối chứng âm và khoảng hở nguyên tử (1,25 phút)

> **Giao thức chống trùng khi commit mơ hồ (`retry.py`):**
> `Gửi đơn kèm request_id` → `Giao dịch nguyên tử` → `Mất phản hồi (ambiguous)` → **Bắt buộc `lookup(request_id)` trên DB** → `Đã có: trả ACK / Chưa có: mới gửi lại` (+ chốt chặn `UNIQUE(request_id)`).
>
> **Kết quả giết tiến trình thật `SIGKILL` trên TiDB AWS `rf=3` (kèm cửa sổ trễ sau `COMMIT` để ép đánh trúng):**
> | Chế độ kiểm thử | Số lần `SIGKILL` | Trúng cửa sổ "đã commit, chưa ACK" | Đơn trong DB / Đã nhận ACK | Kết quả |
> | :--- | :---: | :---: | :---: | :--- |
> | Bảo vệ đầy đủ (tồn 30, có hết hàng) | 92 | **76** | `119 / 119` | **`VALID`** *(Rule of Three ≤ 3,9%)* |
> | Bảo vệ đầy đủ (tồn 2.000, nhiều đơn) | 128 | **95** | `3.000 / 3.000` | **`VALID`** *(Rule of Three ≤ 3,2%)* |
> | **Đối chứng âm (`--idempotency-off`)** | 129 | 107 | **`3.051 / 3.000`** | **`INVALID` (51 đơn trùng, 56 payment trùng)** |
>
> *(MySQL và MongoDB trên Docker sơ bộ cho kết quả tương đồng: có bảo vệ `VALID`, tắt bảo vệ sinh 12 và 2 đơn trùng. Cả 3 hệ vượt 6/6 kịch bản tiêm lỗi xác định `FaultyAdapter`.)*
>
> **Khoảng hở nguyên tử của MongoDB Thiết kế (b) (nhúng + bỏ giao dịch đa tài liệu):**
> - Trừ kho bằng `updateOne` rồi mới chèn `orders`: nếu `SIGKILL` đánh trúng giữa 2 bước, khối hoàn kho không bao giờ chạy, khiến kho mất hàng vĩnh viễn mà không có đơn (vi phạm INV2), cùng bản chất khoảng hở của kiến trúc Redis/Tair + hàng đợi bất đồng bộ nếu thiếu đối soát.

Lời dẫn: Để chứng minh hệ thống không sinh đơn trùng khi ứng dụng sập đúng lúc DB vừa `COMMIT` nhưng chưa kịp trả `ACK`, nhóm thiết kế kiểm thử 3 tầng, trong đó dùng `CommitWindowAdapter` chèn trễ ngay sau `COMMIT` (không đổi ngữ nghĩa giao dịch) để `SIGKILL` đánh trúng trực tiếp cửa sổ nguy hiểm tới 76 và 95 lần trên TiDB AWS `rf=3`. Kết quả thu được 0 đơn trùng. Ở phép đối chứng âm, khi tắt cờ chống trùng, bộ kiểm thử lập tức bắt được 51 đơn trùng và 56 thanh toán trùng, khẳng định quy trình kiểm định thực sự phát hiện được lỗi chứ không báo đạt giả. Cùng bài test này cũng phơi bày rõ đánh đổi của MongoDB Thiết kế (b): bỏ giao dịch đa tài liệu làm khối hoàn kho không kịp chạy khi dính `SIGKILL`, gây lệch kho vĩnh viễn.

### Slide 12: Thực nghiệm 3a (Mục 2.4.1–2.4.2), chứng minh Chia slot và tách biến Cấp mã theo lô (1,5 phút)

> **Biểu đồ TPS ở 64 client, chế độ "một món" (chia `N = 1 → 27` slot + lô mã `50`):**
> - MySQL: `426 → 2.741 TPS` (**6,4×** TPS và đơn đặt: `12.756 → 82.228` đơn).
> - MongoDB (a): `673 → 3.955 TPS` (**5,9×** TPS, **7,2×** đơn đặt: `16.385 → 118.443` đơn; `p99` giảm `338 → 114 ms`, abort giảm `15,8% → 0,2%`).
> - TiDB: `255 → 2.157 TPS` (**8,5×** TPS và đơn đặt: `7.646 → 64.694` đơn; `p99` giảm `605 → 161 ms`).
> - Toàn bộ lượt đo đều **`100% VALID`** cả 3 luật (vẫn nằm trong cùng giao dịch ACID).
>
> **Chứng minh nguyên lý Dịch chuyển nút cổ chai qua tách biến Cấp mã đơn theo lô (`B = 50`):**
> | Hệ DBMS | Khi chưa chia slot (`N=1`, một món) | Khi đã chia `N=9` (một món) | Khi đã chia `N=9` (`θ=0,9`) |
> | :--- | :---: | :---: | :---: |
> | MySQL 8.4 | `425 → 397` *(không giúp)* | `1.504 → 1.847` (**1,23×**) | `1.423 → 1.786` (**1,26×**) |
> | MongoDB (a) | `668 → 808` *(+21%)* | `1.893 → 2.854` (**1,51×**) | `1.874 → 3.060` (**1,63×**) |
> | TiDB 8.5 | `246 → 229` *(không giúp)* | `958 → 1.286` (**1,34×**) | `912 → 2.276` (**2,50×**) |
>
> **Kiểm soát đánh đổi ở pha cạn kho và hết hàng:**
> - Chọn `N` thích ứng theo tỉ số `S / q_max` (tránh chia 27 slot khi tồn nhỏ); với pha đuôi/hết hàng, dò slot dự phòng theo thứ tự tăng dần (`0..N-1`) hoặc dùng `READ COMMITTED` / `SKIP LOCKED` kiểu Shopify kèm cờ `sold_out` để triệt tiêu deadlock vòng tròn.

Lời dẫn: Để giảm nghẽn mà giữ nguyên ACID, nhóm chia dòng tồn kho nóng thành `N` dòng con trong `stock_slot` kết hợp cấp mã đơn theo lô 50. Tại `N = 27`, số đơn đặt thành công tăng từ 6,4 đến 8,5 lần trên cả ba hệ, `p99` MongoDB giảm 3 lần và tỉ lệ hủy rơi từ 15,8% xuống 0,2%, trong khi toàn bộ lượt chạy vẫn 100% hợp lệ. Khi nhóm tách riêng biến cấp mã đơn theo lô, quy luật dịch chuyển nút cổ chai lộ rất rõ: ở `N = 1`, cấp mã theo lô không giúp MySQL hay TiDB vì nút thắt vẫn nằm chết ở 1 dòng `stock`. Ngay khi chia 9 slot giải tỏa `stock`, bộ đếm `district.d_next_o_id` trở thành nút thắt kế tiếp và cấp mã theo lô kéo TPS tăng thêm từ 1,23 đến 2,50 lần (mạnh nhất trên TiDB ở `θ=0,9`). Nhóm cũng chỉ rõ đánh đổi ở pha gần hết hàng là phân mảnh cục bộ và deadlock khi dò vòng tròn ở mức `REPEATABLE READ`, đồng thời đề xuất chọn `N` thích ứng theo quy mô tồn kho và dò theo thứ tự tăng dần hoặc `SKIP LOCKED` như Shopify cho sản xuất.

### Slide 13: Thực nghiệm 3b (Mục 2.4.3–2.4.4), khi nào chi phí vượt lợi ích (1,5 phút)

> **1. Điều tiết tải thích ứng (`p3`, tải vòng mở `256 client`, `θ=0,9`, `N=9`) và phân tích độ nhạy ngưỡng:**
> - MongoDB (`p99` nền `< 500 ms`): `p3` cắt mạnh `p99` từ `315 → 96 ms` (ở `3.100/s`) và `327 → 67 ms` (ở `3.700/s`, `0%` từ chối).
> - MySQL (chứng minh hiệu ứng ngưỡng bằng `mysql-p3sens`): ngưỡng đặc tả `500 ms` thấp hơn `p99` tự nhiên của MySQL (`555 ms` ở `1.800/s`, `1.736 ms` ở `2.200/s`) khiến AIMD liên tục cắt đôi giới hạn `L` xuống `1–2`, làm **TPS tụt `22–48%`**, từ chối `21–51%` và đẩy `p99` lên `4,7–5,2 s`. Nới ngưỡng lên **`1.000–2.000 ms`** khôi phục hoàn toàn về **`1.800` và `2.034 TPS`** (ngang `p2`).
>
> **2. Cơ chế đặc thù từng DBMS (`128 client`, "một món"): phân biệt tối ưu thật và đánh đổi:**
> | Hệ và cơ chế | TPS | Đơn `New-Order` (60s) | `p99` (ms) | Bản chất kỹ thuật |
> | :--- | :---: | :---: | :---: | :--- |
> | MySQL `Stored Procedure` (vs `legacy 375`) | **633 (+69%)** | **18.962 (+69%)** | 563 *(vs 907)* | Tối ưu thật: bỏ RTT mạng khi giữ khóa, rút ngắn thời gian giữ khóa |
> | MySQL `FOR UPDATE NOWAIT` | **644 (+72%)** | **10.052 (−10%)** | 340 | Bẫy TPS ảo: `65%` New-Order hủy tức thì (`Error 3572`), TPS tăng do `Payment` |
> | MongoDB Thiết kế (b) *(nhúng + bỏ đa txn)* | **≥ 8.354 (9,9×)** | **250.616 (15,2×)** | **30** *(vs 341)* | Tốc độ cao nhất nhờ bỏ đa txn (cận dưới, loadgen 78% CPU), đánh đổi lệch kho khi sập |
> | TiDB `optimistic` (vs `pessimistic 250`) | **22 (−91%)** | **63 (−99,2%)** | 3.790 | Sụp đổ: gần 100% đơn xung đột ở pha Prewrite |

Lời dẫn: Không phải kỹ thuật tối ưu nào cũng luôn có lợi. Với điều tiết thích ứng ở tải vòng mở, khi giữ nguyên ngưỡng đặc tả `500 ms`, MySQL tụt tới 22–48% TPS và `p99` vọt lên gần 5 giây. Nhóm đo thêm thí nghiệm độ nhạy ngưỡng để tìm nguyên nhân: vì `p99` tự nhiên của MySQL đã là `555 ms`, ngưỡng `500 ms` khiến AIMD liên tục cắt đôi giới hạn đồng thời xuống còn 1–2 luồng. Khi nới ngưỡng lên `1.000–2.000 ms`, hiệu năng khôi phục hoàn toàn ngang bằng `p2`, còn trên MongoDB vốn có độ trễ nền thấp hơn 500 ms thì cùng thuật toán đó hạ `p99` từ `327` xuống `67 ms`. Ở các cơ chế riêng của từng hệ, bảng so sánh làm nổi bật ba quy luật: trên MySQL, `Stored Procedure` tăng thực 69% số đơn đặt nhờ rút ngắn thời gian giữ khóa, trong khi `NOWAIT` tăng 72% TPS tổng nhưng lại giảm 10% đơn đặt hàng; trên MongoDB, Thiết kế (b) đạt gần 10 lần TPS và hơn 15 lần đơn đặt chủ yếu nhờ bỏ giao dịch đa tài liệu nhưng phải trả giá bằng khoảng hở nguyên tử; còn trên TiDB, chế độ lạc quan gần như tê liệt dưới tranh chấp cao, chỉ chốt được 63 đơn trong 60 giây.

### Slide 14: Thực nghiệm 4a (Mục 2.5.1), mở rộng ngang TiDB qua ma trận tương tác 2×2 (1,25 phút)

> **Lặp kiểm chứng qua 2 lần dựng cụm độc lập (`W=12`, `θ=0,9`, 64 client, lô mã `50`, rải Region chủ động qua PD API):**
> | Thiết kế tồn kho | 1 TiKV (Lần 1 / Lần 2) | 3 TiKV (Lần 1 / Lần 2) | Hệ số mở rộng `1 → 3 TiKV` | CPU từng TiKV *(trần `200%`/nút)* |
> | :--- | :---: | :---: | :---: | :--- |
> | Trừ có điều kiện (`p1`, 1 dòng) | `616 / 631` TPS | `751 / 812` TPS | **1,22× / 1,29×** | `66% / 123% / 63%` *(lệch 1 store, không chạm trần)* |
> | Chia slot (`p2`, `N=27` slot) | `845 / 908` TPS | **`2.121 / 2.397` TPS** | **2,51× / 2,64×** | 1 TiKV: **`200%`** → 3 TiKV: **`138% / 199% / 190%`** *(46/45/45 Region)* |
> | Hệ số riêng của chia slot | `1,37× / 1,44×` | `2,82× / 2,95×` | **Tương tác tổng: 3,44× / 3,80×** | TiDB Server chỉ dùng `844% / 1.600%` (không nghẽn SQL) |
>
> **Khóa chính bảng `orders` (Nhóm D, `θ=0`, 64 client):**
> - Khóa tự tăng `AUTO_INCREMENT`: `766 → 1.682 TPS` (**2,20×**).
> - Khóa phân tán **`AUTO_RANDOM`**: `788 → 2.222 TPS` (**2,82×**) nhờ xóa điểm nóng chèn cuối dải khóa (đổi lại tốn chi phí chỉ mục phụ `UNIQUE(o_w_id, o_d_id, o_id)` so với khóa ghép TPC-C).

Lời dẫn: Với TiDB, câu hỏi thực tế nhất là thêm nút TiKV có tự cứu được Hot SKU không. Ma trận 2×2 lặp trên hai lần dựng cụm độc lập cho câu trả lời rõ ràng. Nếu giữ nguyên 1 dòng tồn kho, thêm từ 1 lên 3 TiKV chỉ tăng 1,22 đến 1,29 lần; biểu đồ CPU chứng minh nguyên nhân: không nút TiKV nào chạm trần 200%, toàn bộ tải bị khóa cứng trên đúng 1 Region Leader ở `tikv2`. Ngược lại, chỉ chia 27 slot trên 1 TiKV cũng chỉ tăng 1,37 đến 1,44 lần vì 136 Region vẫn dồn vào 1 nút duy nhất chạm trần 200% CPU. Chỉ khi kết hợp cả hai (chia 27 slot và rải đều 46/45/45 Region sang 3 TiKV), hệ số mở rộng ngang nhảy lên 2,51–2,64 lần và hiệu ứng tương tác tổng đạt 3,44–3,80 lần. Tương tự trên bảng `orders`, `AUTO_RANDOM` bộc lộ lợi thế khi mở rộng lên 3 TiKV, đẩy hệ số mở rộng từ 2,20 lên 2,82 lần.

### Slide 15: Thực nghiệm 4b (Mục 2.5.2–2.5.3), chi phí chịu lỗi `rf=3` và kiểm soát thứ tự ABA (1 phút)

> **1. Đo chi phí sao chép `rf=3` vs `rf=1` bằng chu trình đảo thứ tự ABA (`rf=3 → rf=1 → rf=3`, 45 lượt `VALID`):**
> - Vì sao phải đo đảo thứ tự R2? Đo một chiều `rf=1 → rf=3` dễ lẫn với trôi hiệu năng theo thời gian của cụm.
> - Xác nhận nhất quán (8/8 phép so sánh): ở tải đều (A) và chia slot (`N = 3, 9, 27`), `rf=3` giảm **`25–47%` TPS** (ví dụ `N=9`: `1.280 → 2.391 → 1.365 TPS`, giảm `46%` và `43%`).
> - Kỷ luật khoa học: ở cấu hình hot SKU `p1` (B), kết quả đảo chiều (`667 → 535 → 519 TPS`) do PD dịch chuyển Region nóng khi đổi replica (`tikv2` CPU nhảy `85% → 23% → 176%`), nên nhóm chủ động rút con số `−33%` từ lượt đo 1 chiều trước đó.
>
> **2. Bằng chứng nút thắt của `rf=3` nằm ở CPU Raft (không phải ổ đĩa):**
> - Prometheus `raft commit_log`: tăng **`+39% đến +61%`** (`3,50 ms → 4,87–5,62 ms`).
> - CPU cả 3 nút TiKV (`2 vCPU/nút`): **chạm trần `197% / 200% / 199%`**.
> - Đĩa EBS `iostat`: `%util` chỉ **`39–48%`**, `w_await` chỉ `1,1–1,5 ms`.
>
> **3. Đơn nhiều kho 2PC (`1` vs `2` vs `3–4` kho, Nhóm E.a):**
> - Khoảng `min–max` chồng nhau (`1.455–1.746 TPS`) nên chưa thấy chi phí liên kho vượt nhiễu trong 3 lần lặp, vì ngay cả đơn 1 kho `New-Order` đã ghi 5 bảng (vốn đã là 2PC đa Region) và RTT nội bộ 1 AZ chỉ `0,14–0,15 ms`.

Lời dẫn: Để định lượng đúng chi phí của khả năng chịu lỗi `rf=3`, nhóm chạy chu trình đảo thứ tự `rf=3 → rf=1 → rf=3` trong cùng một phiên. Thiết kế này mang lại hai kết quả rõ ràng: nó xác nhận ở cả 8/8 phép so sánh trên tải ghi lan rộng rằng `rf=3` tốn `25–47%` thông lượng, đồng thời giúp nhóm kịp thời phát hiện và rút lại con số `−33%` ở cấu hình hot SKU `p1` vì bị nhiễu do đổi vị trí Region nóng. Số liệu Prometheus và `iostat` chỉ rõ nguyên nhân: mỗi lệnh ghi ở `rf=3` nhân ba công việc xử lý Raft/apply khiến CPU cả 3 nút TiKV chạm trần 200%, trong khi ổ đĩa mới dùng chưa tới một nửa. Với đơn nhiều kho, nhóm chưa ghi nhận chi phí vượt nhiễu do ngay cả đơn 1 kho đã phải qua 2PC trên 5 bảng trong cùng một AZ độ trễ mạng 0,15 ms.

### Slide 16: Mở rộng (Mục 2.6, phần phụ), đổi lược đồ khi đang bán hàng và demo nhẹ (1–1,5 phút)

> **Bài toán:** Thêm `ol_discount`, `ol_mig_state` và chuyển dữ liệu bảng `order_line` (**2.998.678 dòng**) ngay lúc đang bán hàng (`159/159 VALID`, sơ bộ Docker `8 vCPU / 16 GiB / 3 GiB cache`).
>
> **Hai kết quả chính (E1 và E2/E3):**
> - Bẫy Metadata Lock (E1): MySQL `ALGORITHM=INSTANT` bình thường chỉ `0,05 s`, nhưng gặp 1 giao dịch đọc mở `60 s` bị **treo cứng `57 s`** (`47–52` phiên kẹt MDL); đặt `lock_wait_timeout = 3` + retry giảm còn **`2 s`** (`28,5×`). TiDB Online DDL: **`0 s` đóng băng** (`1.042 TPS`). MongoDB: `0 s` nhưng giảm `66,8%` TPS do ghim snapshot.
> - Chuyển dữ liệu (`q = 25%`): **Batch `1.000` (nghỉ `20 ms`)** giữ TPS cao nhất cả 3 hệ (MySQL `-16,3%`, TiDB `-8,7%`, MongoDB `-0,6%`), cắt **`25,5×`** đỉnh `p99` Eager trên MySQL (`22,2 s → 869 ms`). Lazy tầng ứng dụng làm đọc đơn cũ chậm **`35–51×`** trên MySQL (`16,5 → 575–739,5 ms`).
>
> **Quy trình 4 bước khuyến nghị:** `lock_wait_timeout = 3` (MySQL) → `INSTANT` / Online DDL → Batch `1.000` nghỉ `20 ms` → Đối soát & thu gọn.
>
> **Demo nhẹ (30–40 giây):** Minh họa nhanh trên MySQL 8.4 cảnh 1 giao dịch đọc giữ mở chặn `ALTER ... INSTANT` và phiên mua mới (`performance_schema.metadata_locks`), sau đó `lock_wait_timeout = 3` tự thoát sau 3 s trả luồng ngay.

Lời dẫn: Phần mở rộng Mục 2.6 giải quyết tình huống cần thêm cột chiết khấu lên bảng `order_line` gần 3 triệu dòng ngay lúc đang bán hàng. Kết quả nổi bật nhất là bẫy Metadata Lock trên MySQL: dù dùng `ALGORITHM=INSTANT`, chỉ một giao dịch đọc giữ mở 60 giây đủ làm treo cứng toàn bảng 57 giây; chỉ cần đặt `lock_wait_timeout = 3` kèm retry, thời gian đóng băng giảm xuống 2 giây. Ở pha chuyển dữ liệu cũ, Batch lô 1.000 nghỉ 20 ms giữ TPS cao nhất trên cả ba hệ, tránh cú sụt 53–63% của Eager và tránh biến lệnh đọc thành `fsync` chậm 35–51 lần như Lazy ở tầng ứng dụng. *(Chuyển nhanh sang MySQL Workbench chạy demo nhẹ 30 giây nếu đủ thời gian, hoặc chỉ vào bảng chụp `metadata_locks` ngay trên slide.)*

### Slide 17: Ma trận khuyến nghị, liên hệ thực tiễn và giới hạn (1 phút)

> **Ma trận quyết định triển khai (Bảng 2.7.2 và Mục 2.7.4):**
> | Kịch bản vận hành | Khuyến nghị kiến trúc | Đánh đổi cần chấp nhận |
> | :--- | :--- | :--- |
> | Hot SKU cần đúng tuyệt đối | Trừ có điều kiện + chia slot (`N` thích ứng) + cấp mã theo lô + `UNIQUE(request_id)` | Phân mảnh cục bộ gần hết hàng; khoảng trống mã đơn |
> | Ưu tiên tốc độ cao nhất trên MongoDB | Thiết kế (b) (nhúng + bỏ đa txn) chỉ khi có tầng đối soát và phục hồi đã kiểm chứng | Mất nguyên tử giữa kho và đơn nếu ứng dụng chết giữa chừng |
> | Mở rộng ngang TiDB | Tối ưu mô hình dữ liệu trước (chia slot, lô mã, `AUTO_RANDOM`), rồi mới thêm TiKV | Bật `rf=3` tốn `25–47%` TPS ghi trên cấu hình `2 vCPU/TiKV` |
> | Đổi lược đồ bảng lớn dưới tải | `lock_wait_timeout=3` (MySQL) → `INSTANT`/Online DDL → Batch `1.000` → Đối soát | Hoàn tất chậm hơn Eager `1,3–1,6×`, cần mã tương thích 2 phiên bản |
>
> **Bốn giới hạn công bố thẳng thắn:**
> 1. Mô hình lỗi mới bao phủ chết tiến trình ứng dụng, chưa mô phỏng sập nút DBMS (failover) hoặc chia cắt mạng.
> 2. Mục 2.6 và giết tiến trình MySQL/MongoDB là số đo sơ bộ trên 1 VM Docker; lượt chính TiDB chạy `rf=1` để cô lập biến.
> 3. Chưa mô hình hóa giữ hàng theo thời hạn (TTL), thanh toán bên thứ ba và các lớp đệm CDN/Redis ngoài CSDL.
> 4. Tương quan tuyệt đối giữa 3 hệ phụ thuộc cách chia ngân sách `24 vCPU` (`16` TiDB Server, `2` PD, `6` cho 3 TiKV).

Lời dẫn: Đối chiếu với Shopify, Shopee và Alibaba Cloud ở Mục 2.7.4, ma trận này tóm tắt lựa chọn phù hợp cho từng bối cảnh cùng đúng phần đánh đổi kỹ thuật. Nhóm cũng nêu thẳng 4 giới hạn phạm vi để không ngoại suy quá dữ liệu đã đo.

### Slide 18: Ba ý đọng lại và Hỏi đáp (30 giây)

> **Ba kết luận chính của Nhóm 16:**
> 1. Tối ưu điểm nóng dữ liệu trước khi nâng phần cứng: chia slot + cấp mã theo lô tăng `5,9–8,5×` (trên TiDB kết hợp 3 TiKV đạt `3,44–3,80×`), trong khi thêm máy đơn lẻ chỉ tăng `1,22–1,29×`.
> 2. Đo bằng kết quả nghiệp vụ và kiểm định 2 chiều: tách số đơn đặt thành công khỏi TPS tổng để tránh bẫy TPS ảo; bắt buộc kiểm đối soát từ `order_line` (INV2) và có đối chứng âm khi kiểm thử chịu lỗi.
> 3. Mọi tối ưu đều có biên đánh đổi định lượng được: từ ngưỡng điều tiết `500` vs `1.000–2.000 ms`, khoảng hở nguyên tử của Thiết kế (b), thuế CPU `25–47%` của `rf=3`, đến bẫy MDL `57 s → 2 s` khi đổi lược đồ.
>
> **Cảm ơn cô và các bạn đã lắng nghe · Mời hội đồng đặt câu hỏi**

Lời dẫn: Nhóm chốt lại ba điểm chính: phá điểm nóng dữ liệu trước khi thêm máy, đánh giá bằng số đơn thành công kèm kiểm định 3 luật và đối chứng âm thay vì nhìn TPS tổng, và luôn định lượng rõ phần đánh đổi của từng kỹ thuật. Cảm ơn cô và các bạn đã lắng nghe, nhóm sẵn sàng trả lời các câu hỏi phản biện.

## 4. Hướng dẫn demo nhẹ cho Slide 16 (30–40 giây, tùy chọn)

Chỉ chạy phần này trên **1 hệ duy nhất (MySQL 8.4)** để chứng minh trực quan bẫy Metadata Lock trong dưới 40 giây (nếu sát mốc 14 phút, dùng ngay ảnh chụp `metadata_locks` trên slide và giữ kịch bản này cho phần Q&A).

1. **Chuẩn bị trước khi lên bục:** Bật sẵn `docker compose -f docker/compose.mysql.yml up -d`, mở sẵn 4 kết nối độc lập từ màn hình Home trong MySQL Workbench (`127.0.0.1:13306`, `read time out = 300s`, cỡ chữ `16 pt`) và chạy trước khối tạo bảng `demo_ose` (xem mục D1 trong [`docs/demo.md`](demo.md)).
2. **Thao tác 4 bước (35 giây):**
   - Kết nối 1: `USE demo_ose; BEGIN; SELECT * FROM order_line LIMIT 1;` (không commit).
   - Kết nối 2: `USE demo_ose; ALTER TABLE order_line ADD COLUMN ol_discount BIGINT NULL, ADD COLUMN ol_mig_state VARCHAR(16) NOT NULL DEFAULT 'UNMIGRATED', ALGORITHM=INSTANT;` -> cho khán giả thấy lệnh bị treo.
   - Kết nối 3: `USE demo_ose; SELECT * FROM order_line WHERE ol_o_id = 1001;` -> khách đọc đơn cũng treo theo.
   - Kết nối 4: chạy truy vấn `performance_schema.metadata_locks` chỉ rõ 3 trạng thái `SHARED_READ GRANTED`, `EXCLUSIVE PENDING`, `SHARED_READ PENDING`.
   - Hủy lệnh ở Kết nối 2 (Kết nối 3 lập tức trả kết quả), rồi chạy lại với `SET SESSION lock_wait_timeout = 3;` -> báo `Error 1205` sau đúng 3 giây và tự giải phóng hàng đợi.
3. **Dọn dẹp sau buổi bảo vệ:** `DROP DATABASE IF EXISTS demo_ose;` và `docker compose -f docker/compose.mysql.yml stop`.
