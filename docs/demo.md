# Chạy lại các kịch bản demo

Các kịch bản dưới đây minh họa cơ chế của DBMS trên Docker ở quy mô nhỏ. Đây **không phải số đo hiệu năng**; số đo nằm trong [`results/official/`](../results/official/).

## Chuẩn bị

Chạy lệnh PowerShell tại thư mục gốc của repo, mỗi lúc chỉ bật **một** hệ quản trị. Đổi `up -d` thành `stop` để dừng.

| Hệ | Lệnh khởi động | Kết nối |
| --- | --- | --- |
| MySQL 8.4.8 | `docker compose -f docker/compose.mysql.yml up -d` | MySQL Workbench, `127.0.0.1:13306`, user `root`, mật khẩu trống |
| TiDB v8.5.7 | `docker compose -f docker/compose.tidb.yml up -d` | MySQL Workbench, `127.0.0.1:14000`, user `root`, mật khẩu trống; Dashboard `http://127.0.0.1:12379/dashboard` |
| MongoDB 8.0.20 | `docker compose -f docker/compose.mongo.yml up -d` | Compass hoặc `mongosh`, `mongodb://127.0.0.1:27018/?directConnection=true` |

Trong MySQL Workbench, đặt `DBMS connection read time out` bằng `300` giây. Mỗi "Kết nối" dưới đây là một kết nối mở riêng từ màn hình Home; các tab SQL mở bằng `Ctrl+T` dùng chung một phiên nên không tạo được chờ khóa.

## Mục 1.4: chức năng cơ bản (Phụ lục A, B)

- MongoDB: [`scripts/demo/demo_mongo_1.4.js`](../scripts/demo/demo_mongo_1.4.js)
- TiDB: [`scripts/demo/demo_tidb_1.4.sql`](../scripts/demo/demo_tidb_1.4.sql) (các bước hai kết nối nằm trong phần chú thích của file)

## Mục 2.1 đến 2.4: cơ chế giao dịch (Phụ lục C.7)

Dùng database riêng `demo_p2`.

### C.7.1. `EXPLAIN` trên TiDB

Tạo bảng mẫu:

```sql
CREATE DATABASE IF NOT EXISTS demo_p2;
USE demo_p2;
DROP TABLE IF EXISTS orders, district, stock_slot, stock;

CREATE TABLE stock (
  s_w_id INT NOT NULL, s_i_id INT NOT NULL,
  s_quantity BIGINT NOT NULL, s_ytd BIGINT NOT NULL DEFAULT 0, s_order_cnt INT NOT NULL DEFAULT 0,
  PRIMARY KEY (s_w_id, s_i_id)
);
CREATE TABLE stock_slot (
  ss_w_id INT NOT NULL, ss_i_id INT NOT NULL, ss_slot INT NOT NULL,
  ss_quantity BIGINT NOT NULL, ss_ytd BIGINT NOT NULL DEFAULT 0, ss_order_cnt INT NOT NULL DEFAULT 0,
  PRIMARY KEY (ss_w_id, ss_i_id, ss_slot)
);
CREATE TABLE district (
  d_w_id INT NOT NULL, d_id INT NOT NULL, d_next_o_id INT NOT NULL,
  PRIMARY KEY (d_w_id, d_id)
);
CREATE TABLE orders (
  o_id BIGINT PRIMARY KEY /*T![auto_rand] AUTO_RANDOM */,
  request_id VARCHAR(64) NOT NULL, o_w_id INT NOT NULL, o_d_id INT NOT NULL,
  UNIQUE KEY uq_request_id (request_id)
);

INSERT INTO stock VALUES (1, 101, 100, 0, 0);
INSERT INTO stock_slot VALUES (1, 101, 0, 50, 0, 0), (1, 101, 1, 50, 0, 0);
INSERT INTO district VALUES (1, 1, 3001);
INSERT INTO orders (request_id, o_w_id, o_d_id) VALUES ('req-001', 1, 1);
```

Chạy bốn câu `EXPLAIN`:

```sql
USE demo_p2;

-- (1) Trừ tồn kho có điều kiện trên bảng stock
EXPLAIN FORMAT='brief'
UPDATE stock SET s_quantity = s_quantity - 4
WHERE s_w_id = 1 AND s_i_id = 101 AND s_quantity >= 4;

-- (2) Trừ tồn kho trên bảng chia slot stock_slot
EXPLAIN FORMAT='brief'
UPDATE stock_slot SET ss_quantity = ss_quantity - 4
WHERE ss_w_id = 1 AND ss_i_id = 101 AND ss_slot = 0 AND ss_quantity >= 4;

-- (3) Đọc khóa bộ đếm mã đơn hàng trên bảng district
EXPLAIN FORMAT='brief'
SELECT d_next_o_id FROM district WHERE d_w_id = 1 AND d_id = 1 FOR UPDATE;

-- (4) Tra cứu chống trùng đơn theo chỉ mục duy nhất uq_request_id
EXPLAIN FORMAT='brief'
SELECT o_id FROM orders WHERE request_id = 'req-001';
```

Cần thấy: cả bốn kế hoạch dùng `Point_Get`, `estRows = 1.00`.

### C.7.3. Xung đột ghi trên MongoDB

Dán vào `mongosh`:

```javascript
db = db.getSiblingDB("demo_p2");
db.stock.drop();
db.stock.insertOne({ s_w_id: 1, s_i_id: 101, s_quantity: 5 });

const s1 = db.getMongo().startSession();
const s2 = db.getMongo().startSession();
s1.startTransaction({ readConcern: { level: "snapshot" }, writeConcern: { w: "majority", j: true } });
s2.startTransaction({ readConcern: { level: "snapshot" }, writeConcern: { w: "majority", j: true } });

// (1) Phiên s1 trừ 2 sản phẩm trên mặt hàng nóng (1, 101) nhưng chưa commit
s1.getDatabase("demo_p2").stock.updateOne(
  { s_w_id: 1, s_i_id: 101, s_quantity: { $gte: 2 } },
  { $inc: { s_quantity: -2 } }
);

// (2) Phiên s2 đồng thời cập nhật cùng tài liệu (1, 101) -> WiredTiger hủy ngay với lỗi WriteConflict
let conflictInfo = null;
try {
  s2.getDatabase("demo_p2").stock.updateOne(
    { s_w_id: 1, s_i_id: 101, s_quantity: { $gte: 3 } },
    { $inc: { s_quantity: -3 } }
  );
} catch (err) {
  conflictInfo = { code: err.code, codeName: err.codeName, errorLabels: err.errorLabels };
  s2.abortTransaction();
}

// (3) Phiên s1 commit (tồn 5 -> 3); Phiên s2 thử lại (retry) giao dịch mới thành công (tồn 3 -> 0)
s1.commitTransaction();
s2.startTransaction({ readConcern: { level: "snapshot" }, writeConcern: { w: "majority", j: true } });
const retryRes = s2.getDatabase("demo_p2").stock.updateOne(
  { s_w_id: 1, s_i_id: 101, s_quantity: { $gte: 3 } },
  { $inc: { s_quantity: -3 } }
);
s2.commitTransaction();
s1.endSession(); s2.endSession();

printjson({
  step1_conflict_caught: conflictInfo,
  step2_retry_modifiedCount: retryRes.modifiedCount,
  final_stock: db.stock.findOne({ s_w_id: 1, s_i_id: 101 }, { _id: 0 })
});
```

Cần thấy: phiên thứ hai nhận `WriteConflict` (mã 112); sau khi thử lại, tồn kho giảm đúng `5 → 3 → 0`.

### Bảng mẫu cho các kịch bản MySQL

Chạy ở Kết nối 1:

```sql
SET SQL_SAFE_UPDATES = 0;
CREATE DATABASE IF NOT EXISTS demo_p2;
USE demo_p2;
DROP TABLE IF EXISTS order_line_p0, orders, stock_slot, stock;

CREATE TABLE stock (
  s_w_id INT NOT NULL, s_i_id INT NOT NULL, s_quantity INT NOT NULL,
  PRIMARY KEY (s_w_id, s_i_id)
);
CREATE TABLE stock_slot (
  ss_w_id INT NOT NULL, ss_i_id INT NOT NULL, ss_slot INT NOT NULL, ss_quantity INT NOT NULL,
  PRIMARY KEY (ss_w_id, ss_i_id, ss_slot)
);
CREATE TABLE orders (
  o_id INT PRIMARY KEY,
  request_id VARCHAR(64) NOT NULL,
  o_w_id INT NOT NULL, o_d_id INT NOT NULL,
  UNIQUE KEY uq_request_id (request_id)
);
CREATE TABLE order_line_p0 (
  ol_o_id INT PRIMARY KEY, ol_i_id INT NOT NULL, ol_quantity INT NOT NULL
);

INSERT INTO stock VALUES (1, 101, 5);
INSERT INTO stock_slot VALUES (1, 101, 0, 5), (1, 101, 1, 5);
```

### C.7.2. Chờ khóa dòng trên mặt hàng nóng

Kết nối 1 (giữ khóa, chưa `COMMIT`):

```sql
USE demo_p2;
BEGIN;
UPDATE stock SET s_quantity = s_quantity - 3
WHERE s_w_id = 1 AND s_i_id = 101 AND s_quantity >= 3;
-- KHÔNG CHẠY COMMIT! (Đang giữ khóa độc quyền trên dòng (1, 101))
```

Kết nối 2 (phải chờ):

```sql
USE demo_p2;
BEGIN;
UPDATE stock SET s_quantity = s_quantity - 3
WHERE s_w_id = 1 AND s_i_id = 101 AND s_quantity >= 3;
```

Kết nối 3 (quan sát hàng chờ):

```sql
SELECT
  dl.OBJECT_NAME AS table_name,
  dl.INDEX_NAME AS index_name,
  dl.LOCK_MODE AS lock_mode,
  dl.LOCK_DATA AS hot_sku_key,
  w.BLOCKING_ENGINE_TRANSACTION_ID AS blocking_trx,
  w.REQUESTING_ENGINE_TRANSACTION_ID AS waiting_trx,
  r.trx_query AS waiting_sql
FROM performance_schema.data_lock_waits w
JOIN performance_schema.data_locks dl
  ON dl.ENGINE_LOCK_ID = w.REQUESTING_ENGINE_LOCK_ID
JOIN information_schema.innodb_trx r
  ON r.trx_id = w.REQUESTING_ENGINE_TRANSACTION_ID;
```

Cần thấy: `waiting_trx` chờ khóa `X,REC_NOT_GAP` trên `(1, 101)`. Sau đó `COMMIT` ở Kết nối 1 (Kết nối 2 sửa 0 dòng vì không đủ hàng) và `ROLLBACK` ở Kết nối 2.

### C.7.4. Đọc rồi ghi đè gây mất cập nhật

1. Kết nối 1 đọc tồn kho:

```sql
USE demo_p2;
TRUNCATE TABLE order_line_p0;
UPDATE stock SET s_quantity = 5 WHERE s_w_id = 1 AND s_i_id = 101;

BEGIN;
SELECT s_quantity FROM stock WHERE s_w_id = 1 AND s_i_id = 101;
-- Kết quả đọc = 5 -> Ứng dụng khách 1 tự tính: 5 - 3 = 2 (chưa ghi)
```

2. Kết nối 2 đọc cùng giá trị:

```sql
USE demo_p2;
BEGIN;
SELECT s_quantity FROM stock WHERE s_w_id = 1 AND s_i_id = 101;
-- Kết quả đọc cũng = 5 -> Ứng dụng khách 2 cũng tự tính: 5 - 3 = 2
```

3. Kết nối 1 ghi đè và chốt:

```sql
UPDATE stock SET s_quantity = 2 WHERE s_w_id = 1 AND s_i_id = 101;
INSERT INTO order_line_p0 VALUES (1001, 101, 3);
COMMIT;
```

4. Kết nối 2 ghi đè, chốt và đối soát:

```sql
UPDATE stock SET s_quantity = 2 WHERE s_w_id = 1 AND s_i_id = 101;
INSERT INTO order_line_p0 VALUES (1002, 101, 3);
COMMIT;

-- Truy vấn đối soát Luật 2 (Khớp sổ tồn kho vs Tổng lượng hàng đã bán trong đơn)
SELECT 5 AS initial_stock,
       s.s_quantity AS final_stock,
       (5 - s.s_quantity) AS stock_deducted,
       SUM(ol.ol_quantity) AS total_sold_in_orders,
       CASE WHEN (5 - s.s_quantity) = SUM(ol.ol_quantity)
            THEN 'VALID' ELSE 'INVALID (LOST UPDATE!)' END AS reconciliation_status
FROM stock s
JOIN order_line_p0 ol ON ol.ol_i_id = s.s_i_id
WHERE s.s_w_id = 1 AND s_i_id = 101
GROUP BY s.s_quantity;
```

Cần thấy: bán `6` nhưng tồn chỉ giảm `3`, trạng thái `INVALID (LOST UPDATE!)`.

### C.7.5. Chống trùng đơn khi thử lại

Câu `INSERT` thứ hai cố ý lỗi; sau đó chạy riêng câu `SELECT`.

```sql
USE demo_p2;
TRUNCATE TABLE orders;

-- (1) Lần gửi đầu: giao dịch đã COMMIT lưu đơn 5001 nhưng giả sử mất mạng trước khi trả ACK
INSERT INTO orders (o_id, request_id, o_w_id, o_d_id)
VALUES (5001, 'req-flashsale-001', 1, 1);

-- (2) Nếu thử chèn lại cùng request_id: ràng buộc UNIQUE chặn ngay bằng lỗi 1062
INSERT INTO orders (o_id, request_id, o_w_id, o_d_id)
VALUES (5002, 'req-flashsale-001', 1, 1);

-- (3) Worker thay thế đọc đối chiếu theo request_id -> nhận lại đúng đơn 5001, không ghi trùng
SELECT o_id, request_id, o_w_id, o_d_id,
       COUNT(*) OVER () AS committed_orders_count
FROM orders
WHERE request_id = 'req-flashsale-001';
```

Cần thấy: lỗi `1062` ở lần chèn lặp và chỉ một đơn đã chốt.

### C.7.6. Chia slot tồn kho

Kết nối 1 (giữ khóa slot 0):

```sql
USE demo_p2;
UPDATE stock_slot SET ss_quantity = 5 WHERE ss_w_id = 1 AND ss_i_id = 101;

BEGIN;
UPDATE stock_slot SET ss_quantity = ss_quantity - 3
WHERE ss_w_id = 1 AND ss_i_id = 101 AND ss_slot = 0 AND ss_quantity >= 3;
-- KHÔNG CHẠY COMMIT! (Chỉ khóa dòng slot 0)
```

Kết nối 2 (trừ ở slot 1, không phải chờ):

```sql
USE demo_p2;
BEGIN;
UPDATE stock_slot SET ss_quantity = ss_quantity - 4
WHERE ss_w_id = 1 AND ss_i_id = 101 AND ss_slot = 1 AND ss_quantity >= 4;
COMMIT;
```

`COMMIT` ở Kết nối 1, rồi kiểm tổng ở Kết nối 2:

```sql
SELECT ss_w_id, ss_i_id, ss_slot, ss_quantity,
       SUM(ss_quantity) OVER () AS total_remaining_stock
FROM stock_slot
WHERE ss_w_id = 1 AND ss_i_id = 101
ORDER BY ss_slot;
```

Cần thấy: tổng tồn còn `3`.

### C.7.7. `FOR UPDATE NOWAIT`

Kết nối 1:

```sql
USE demo_p2;
UPDATE stock SET s_quantity = 5 WHERE s_w_id = 1 AND s_i_id = 101;
BEGIN;
SELECT * FROM stock WHERE s_w_id = 1 AND s_i_id = 101 FOR UPDATE;
-- KHÔNG CHẠY COMMIT!
```

Kết nối 2:

```sql
USE demo_p2;
BEGIN;
SELECT * FROM stock WHERE s_w_id = 1 AND s_i_id = 101 FOR UPDATE NOWAIT;
```

Cần thấy: lỗi `3572` trả về ngay. `ROLLBACK` ở cả hai kết nối.

## Mục 2.5: tách Region trên cụm 3 TiKV

Chạy trên TiDB. Tạo bảng 6 slot:

```sql
CREATE DATABASE IF NOT EXISTS demo_scale;
USE demo_scale;

DROP TABLE IF EXISTS stock_slot;
CREATE TABLE stock_slot (
  ss_w_id INT NOT NULL,
  ss_i_id INT NOT NULL,
  ss_slot INT NOT NULL,
  ss_quantity INT NOT NULL,
  PRIMARY KEY (ss_w_id, ss_i_id, ss_slot)
);

INSERT INTO stock_slot VALUES
  (1, 101, 0, 100), (1, 101, 1, 100), (1, 101, 2, 100),
  (1, 101, 3, 100), (1, 101, 4, 100), (1, 101, 5, 100);
```

Xem Region trước khi tách (cần thấy 1 Region):

```sql
SELECT DISTINCT
  r.TABLE_NAME,
  r.REGION_ID,
  p.STORE_ID AS LEADER_STORE_ID,
  r.START_KEY,
  r.END_KEY
FROM information_schema.TIKV_REGION_STATUS r
JOIN information_schema.TIKV_REGION_PEERS p
  ON r.REGION_ID = p.REGION_ID AND p.IS_LEADER = 1
WHERE r.DB_NAME = 'demo_scale'
  AND r.TABLE_NAME = 'stock_slot'
  AND r.IS_INDEX = 0
ORDER BY r.START_KEY;
```

Tách theo ranh giới slot:

```sql
SPLIT TABLE demo_scale.stock_slot BY (1, 101, 2), (1, 101, 4);
```

Chạy lại câu xem Region (cần thấy 3 Region), rồi đối chiếu `LEADER_STORE_ID` với địa chỉ TiKV:

```sql
SELECT STORE_ID, ADDRESS, STORE_STATE_NAME
FROM information_schema.TIKV_STORE_STATUS
ORDER BY STORE_ID;
```

Nếu các Leader dồn vào một nút, có thể chuyển bằng PD API (thay các số theo kết quả vừa xem). Nếu vẫn không rải được thì không kết luận tải đã được rải đều.

```powershell
Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:12379/pd/api/v1/operators' -ContentType 'application/json' -Body '{"name":"transfer-peer","region_id":<REGION_ID_2>,"from_store_id":<STORE_CU>,"to_store_id":<STORE_MOI_2>}'
Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:12379/pd/api/v1/operators' -ContentType 'application/json' -Body '{"name":"transfer-peer","region_id":<REGION_ID_3>,"from_store_id":<STORE_CU>,"to_store_id":<STORE_MOI_3>}'
```

Dọn dẹp:

```sql
DROP DATABASE IF EXISTS demo_scale;
```

## Mục 2.6: đổi lược đồ khi đang chạy (Phụ lục D.5.3)

Dùng database riêng `demo_ose`.

### D1. Metadata lock trên MySQL (Hình D.6, D.7)

Mở bốn kết nối. Tạo dữ liệu mẫu ở Kết nối 1:

```sql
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
  (1, 1, 1001, 1, 1, 2),  -- đơn cũ 1001 (chiết khấu đúng = 1200)
  (1, 1, 1002, 1, 2, 3),  -- đơn cũ 1002 (chiết khấu đúng = 450)
  (1, 1, 1003, 1, 3, 4);  -- đơn cũ 1003 (chiết khấu đúng = 0)
```

Kết nối 1 (đọc và giữ giao dịch mở):

```sql
USE demo_ose;
BEGIN;
SELECT * FROM order_line LIMIT 1;
-- DỪNG LẠI TẠI ĐÂY: KHÔNG CHẠY COMMIT!
```

Kết nối 2 (`ALTER` bị chờ):

```sql
USE demo_ose;
ALTER TABLE order_line
  ADD COLUMN ol_discount BIGINT NULL,
  ADD COLUMN ol_mig_state VARCHAR(16) NOT NULL DEFAULT 'UNMIGRATED',
  ALGORITHM=INSTANT;
```

Kết nối 3 (đọc mới cũng bị chặn):

```sql
USE demo_ose;
SELECT * FROM order_line WHERE ol_o_id = 1001;
```

Kết nối 4 (xem khóa):

```sql
SELECT OBJECT_SCHEMA, OBJECT_NAME, LOCK_TYPE, LOCK_STATUS, OWNER_THREAD_ID
FROM performance_schema.metadata_locks
WHERE OBJECT_SCHEMA = 'demo_ose' AND OBJECT_NAME = 'order_line';
```

Cần thấy: một `SHARED_READ GRANTED`, một `EXCLUSIVE PENDING` và một `SHARED_READ PENDING`.

Hủy câu `ALTER` đang chờ ở Kết nối 2, rồi chạy lại với thời gian chờ ngắn:

```sql
USE demo_ose;
SET SESSION lock_wait_timeout = 3;

ALTER TABLE order_line
  ADD COLUMN ol_discount BIGINT NULL,
  ADD COLUMN ol_mig_state VARCHAR(16) NOT NULL DEFAULT 'UNMIGRATED',
  ALGORITHM=INSTANT;
```

Cần thấy: lỗi `1205` sau khoảng 3 giây. `COMMIT` ở Kết nối 1, chạy lại câu `ALTER` ở Kết nối 2 thì thành công.

### D3. Lazy, Batch và đối soát trên MySQL (Hình D.9)

Chạy ngay sau D1:

```sql
SET SQL_SAFE_UPDATES = 0;
USE demo_ose;

-- (1) Đơn hàng mới (ol_o_id > 3000) ghi sẵn chiết khấu và trạng thái MIGRATED
INSERT INTO order_line VALUES (1, 1, 3002, 1, 1, 2, 1200, 'MIGRATED');

-- (2a) Chuyển lười (Lazy) lần 1 khi khách xem đơn 1001 -> cập nhật 1 dòng
UPDATE order_line ol JOIN item i ON i.i_id = ol.ol_i_id
SET ol.ol_discount = (ol.ol_quantity * i.i_price *
      CASE WHEN i.i_price >= 5000 THEN 10 WHEN i.i_price >= 2500 THEN 5 ELSE 0 END) DIV 100,
    ol.ol_mig_state = 'MIGRATED'
WHERE ol.ol_w_id = 1 AND ol.ol_d_id = 1 AND ol.ol_o_id = 1001
  AND ol.ol_mig_state = 'UNMIGRATED';

-- (2b) Chạy lặp lại đúng câu Lazy cho đơn 1001 lần 2 -> 0 dòng bị sửa (chứng minh lũy đẳng)
UPDATE order_line ol JOIN item i ON i.i_id = ol.ol_i_id
SET ol.ol_discount = (ol.ol_quantity * i.i_price *
      CASE WHEN i.i_price >= 5000 THEN 10 WHEN i.i_price >= 2500 THEN 5 ELSE 0 END) DIV 100,
    ol.ol_mig_state = 'MIGRATED'
WHERE ol.ol_w_id = 1 AND ol.ol_d_id = 1 AND ol.ol_o_id = 1001
  AND ol.ol_mig_state = 'UNMIGRATED';

-- (3) Batch nền: quét dải khóa chính chuyển nốt các đơn còn UNMIGRATED (1002, 1003)
UPDATE order_line ol JOIN item i ON i.i_id = ol.ol_i_id
SET ol.ol_discount = (ol.ol_quantity * i.i_price *
      CASE WHEN i.i_price >= 5000 THEN 10 WHEN i.i_price >= 2500 THEN 5 ELSE 0 END) DIV 100,
    ol.ol_mig_state = 'MIGRATED'
WHERE ol.ol_w_id = 1 AND ol.ol_d_id = 1 AND ol.ol_o_id BETWEEN 1001 AND 3000
  AND ol.ol_mig_state = 'UNMIGRATED';

-- (4) Kiểm tra trạng thái dữ liệu cuối cùng kèm đối soát công thức trong cùng 1 bảng
SELECT ol.*,
       (SELECT COUNT(*) FROM order_line ol2 JOIN item i2 ON i2.i_id = ol2.ol_i_id
        WHERE ol2.ol_mig_state <> 'MIGRATED' OR ol2.ol_discount IS NULL
           OR ol2.ol_discount <> (ol2.ol_quantity * i2.i_price *
              CASE WHEN i2.i_price >= 5000 THEN 10 WHEN i2.i_price >= 2500 THEN 5 ELSE 0 END) DIV 100
       ) AS invalid_rows
FROM order_line ol
ORDER BY ol.ol_o_id;
```

Cần thấy: số dòng sửa lần lượt `1`, `1`, `0`, `2`; `invalid_rows = 0`.

### D2. Online DDL trên TiDB (Hình D.8)

Chạy lại khối tạo dữ liệu mẫu của D1 trên TiDB. Kết nối 1:

```sql
USE demo_ose;
BEGIN;
SELECT * FROM order_line LIMIT 1;
-- KHÔNG CHẠY COMMIT!
```

Kết nối 2:

```sql
USE demo_ose;
ALTER TABLE order_line
  ADD COLUMN ol_discount BIGINT NULL,
  ADD COLUMN ol_mig_state VARCHAR(16) NOT NULL DEFAULT 'UNMIGRATED';
```

Kết nối 3, trong lúc Kết nối 2 đang chờ:

```sql
USE demo_ose;
SELECT * FROM order_line WHERE ol_o_id = 1001;
INSERT INTO order_line VALUES (1, 1, 3001, 1, 1, 1);
```

`COMMIT` ở Kết nối 1, rồi kiểm công việc DDL:

```sql
SELECT JOB_ID, TABLE_NAME, JOB_TYPE, SCHEMA_STATE, STATE
FROM information_schema.DDL_JOBS
WHERE DB_NAME = 'demo_ose' AND TABLE_NAME = 'order_line'
ORDER BY JOB_ID DESC LIMIT 1;
```

Cần thấy: đọc và ghi ở Kết nối 3 không bị chặn; DDL đạt `synced`.

### D4. MongoDB (Hình D.10)

Tạo tài liệu cũ và mới:

```javascript
db = db.getSiblingDB("demo_ose");
db.item.drop(); db.order_line.drop();
db.item.insertMany([{ i_id: 1, i_price: 6000 }, { i_id: 2, i_price: 3000 }]);
db.order_line.insertMany([
  { ol_w_id: 1, ol_d_id: 1, ol_o_id: 1001, ol_number: 1, ol_i_id: 1, ol_quantity: 2 },
  { ol_w_id: 1, ol_d_id: 1, ol_o_id: 1002, ol_number: 1, ol_i_id: 2, ol_quantity: 3 }
]);
db.order_line.insertOne({
  ol_w_id: 1, ol_d_id: 1, ol_o_id: 3001, ol_number: 1, ol_i_id: 1, ol_quantity: 2,
  ol_discount: 1200, ol_mig_state: "MIGRATED"
});
db.order_line.createIndex({ ol_w_id: 1, ol_i_id: 1 }, { name: "idx_ol_w_i" });
```

Chuyển đổi có điều kiện và đối soát:

```javascript
const prices = { 1: 6000, 2: 3000 };
const calc = (q, id) => Math.floor(q * prices[id] * (prices[id] >= 5000 ? 10 : 5) / 100);
const ops = db.order_line.find({ ol_mig_state: { $ne: "MIGRATED" } }).toArray().map(d => ({
  updateOne: {
    filter: { _id: d._id, ol_mig_state: { $ne: "MIGRATED" } },
    update: { $set: { ol_discount: calc(d.ol_quantity, d.ol_i_id), ol_mig_state: "MIGRATED" } }
  }
}));
db.order_line.bulkWrite(ops, { ordered: false, writeConcern: { w: "majority", j: true } });
printjson({
  unmigrated: db.order_line.countDocuments({ ol_mig_state: { $ne: "MIGRATED" } }),
  docs: db.order_line.find({}, { _id: 0, ol_o_id: 1, ol_discount: 1, ol_mig_state: 1 }).toArray()
});
```

Cần thấy: `unmigrated: 0`, giá trị `ol_discount` là `1200, 450, 1200`.
