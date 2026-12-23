# Tổng hợp thí nghiệm E1 – Đổi lược đồ gốc dưới tải & kẹt Metadata Lock

| Hệ DBMS | Kịch bản E1 | Lượt VALID | TPS nền (warmup) | TPS đo (median) | p99 toàn pha (ms) | Đỉnh p99 1s (ms) | Thời gian DDL (s) | Đóng băng lâu nhất (s) | DDL thành công / timeout |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| mongo | `create_index` | 3/3 | 1957.33 | **2137.2** | 201.43 | 480.43 | 8.94 | **0** | 3/3 (timeout: 0) |
| mongo | `create_index_long_txn` | 3/3 | 2170.97 | **635.94** | 185.95 | 363.39 | 66.59 | **0** | 3/3 (timeout: 0) |
