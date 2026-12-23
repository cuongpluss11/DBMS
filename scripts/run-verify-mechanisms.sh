#!/usr/bin/env bash
# Đo kiểm chứng cơ chế (Phụ lục C.3.4 và D.2): deadlock InnoDB khi dò slot lúc hết hàng, và khóa của createIndex trên MongoDB.
# Chạy ở gốc repo trên máy có Docker (8 vCPU / 16 GiB cho DBMS) và .venv; kết quả ở results/mech.
set -uo pipefail
ulimit -n 65535 2>/dev/null
. .venv/bin/activate
export FLASHSALE_MYSQL_BUFFER_POOL_BYTES=3221225472 FLASHSALE_MYSQL_MAX_CONNECTIONS=400
O=results/mech; mkdir -p $O
db() { python3 -c 'import json,sys;print(json.load(sys.stdin)["database"])'; }
sql() { docker exec flashsale-mysql-mysql-1 mysql -uroot "$@"; }
pt() { # pt <db> <nhãn> <config> [tùy chọn]
    local d=$1 l=$2 c=$3; shift 3; echo "== Điểm $l"
    flashsale reset mysql --config $c --dataset $d --confirm $d > $O/$l-reset.json 2>&1 || echo "LỖI reset $l"
    flashsale run mysql --config $c --dataset $d --reset-between --repetitions 3 "$@" > $O/$l.json 2> $O/$l.err || echo "LỖI run $l"
}
echo "== MySQL"; flashsale start mysql || echo "LỖI start mysql"
S=$(flashsale load mysql --config configs/small-stock.toml | db); echo "ds $S"
P="--variant p2 --slots 9 --hot-items 100 --order-id-batch 50"
( while true; do echo "#### $(date -u +%FT%TZ)"; sql -e 'SHOW ENGINE INNODB STATUS\G' | sed -n '/LATEST DETECTED DEADLOCK/,/^TRANSACTIONS/p'; sleep 7; done > $O/innodb-status.txt 2>&1 ) & W=$!
pt $S m-out8-slots9 configs/small-stock.toml $P
kill $W
( while true; do echo "#### $(date -u +%FT%TZ)"; sql -e "SELECT NAME,COUNT FROM information_schema.INNODB_METRICS WHERE NAME='lock_deadlocks'"; sleep 7; done > $O/ordered-deadlocks.txt 2>&1 ) & W=$!
pt $S m-out8-ordered configs/small-stock.toml $P --slot-probe ordered
kill $W
I=$(flashsale load mysql --config configs/clients-one.toml | db)
pt $I m-in64-slots9 configs/clients-one.toml $P --concurrency 64
pt $I m-in64-ordered configs/clients-one.toml $P --concurrency 64 --slot-probe ordered
flashsale stop mysql
echo "== MongoDB"; flashsale start mongo || echo "LỖI start mongo"
M=$(flashsale load mongo --config configs/migration.toml | db); echo "ds $M"
python scripts/sample-mongo-locks.py $O/mongo-currentop.jsonl 2> $O/mongo-sample.err & W=$!
python -m flashsale.e1_ddl mongo --dataset $M --scenarios create_index_long_txn create_index --repetitions 3 --out-dir $O/e1-mongo > $O/e1-mongo.json 2> $O/e1-mongo.err || echo "LỖI e1"
kill $W
docker logs flashsale-mongo-mongo-1 2>&1 | grep -iE "index build|INDEX" | tail -200 > $O/mongod-index.log
flashsale stop mongo
echo "== HẾT JOB"
