#!/usr/bin/env bash
# Đo TiDB theo cách chia vCPU giữa TiDB Server và TiKV (Phụ lục C, Bảng C.4.5). Chạy trên máy tải của cụm AWS.
# Cần env.sh chứa các biến FLASHSALE_* của cụm; mỗi lần đổi loại máy chạy lại một lần với nhãn khác, cùng tập dữ liệu:
#   LBL=a16-2 PLAN="1:cond 1:slots9 3:slots9 3:cond" scripts/run-verify-tidb-split.sh
#   LBL=b8-4 PLAN="3:cond 3:slots9 1:slots9 1:cond" ...   LBL=a16-2-lai PLAN="1:cond 1:slots9" ...
# Đổi máy: terraform apply -var tidb_instance_type=c6i.2xlarge -var tikv_instance_type=m6i.xlarge (dừng và bật lại cụm bằng tiup).
: "${LBL:?}" "${PLAN:?}"
ulimit -n 65535 2>/dev/null
. .venv/bin/activate; . ./env.sh
C=configs/scaling.toml; O=results/split/$LBL; mkdir -p $O
PD="http://$(python3 -c 'import os,json;print(json.loads(os.environ["FLASHSALE_REMOTE_NODES"])["pd"]["host"])'):2379/pd/api/v1"
cnt() { curl -s "$PD/regions/check/$1" | python3 -c 'import json,sys;print(json.load(sys.stdin).get("count",0))'; }
setrf() {
    curl -s -X POST "$PD/config/replicate" -d "{\"max-replicas\":$1}" >/dev/null; export FLASHSALE_TIDB_REPLICAS=$1
    local ok=0 i
    for i in $(seq 1 90); do
        local a; a=$(( $(cnt miss-peer) + $(cnt extra-peer) + $(cnt pending-peer) ))
        if ((a == 0)); then ok=$((ok+1)); else ok=0; fi
        ((ok >= 3)) && break; sleep 5
    done
    echo "== rf=$1 sau $((i*5))s, còn lệch $a"
}
export FLASHSALE_RUN_NOTE="split-$LBL"
if [[ ! -s results/split/db.txt ]]; then
    flashsale load tidb --config $C | tee $O/load.json | python3 -c 'import json,sys;print(json.load(sys.stdin)["database"])' > results/split/db.txt
fi
D=$(cat results/split/db.txt); echo "ds $D"
prev=
n=0
for x in $PLAN; do
    rf=${x%%:*}; k=${x##*:}; n=$((n+1))
    [[ $rf != "$prev" ]] && setrf $rf; prev=$rf
    if [[ $k == cond ]]; then V=(--variant p1); else V=(--variant p2 --slots 9 --hot-items 100); fi
    f=$O/$n-rf$rf-$k; echo "== Điểm $LBL rf=$rf $k"
    flashsale reset tidb --config $C --dataset $D --confirm $D > $f-reset.json 2>&1 || echo "LỖI reset $f"
    flashsale run tidb --config $C --dataset $D --reset-between --repetitions 3 "${V[@]}" --theta 0.9 --no-hot-item --warehouse-mode single-warehouse --order-id-batch 50 > $f.json 2> $f.err || echo "LỖI run $f"
done
echo "== HẾT JOB"
