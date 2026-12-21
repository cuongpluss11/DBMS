#!/usr/bin/env bash
# Ma trận đo bổ sung (cải tiến Phần 2 sau bảo vệ). Chạy trên VM loadgen (chế độ remote) cho MỘT hệ.
# Dùng:  scripts/run-matrix-improve.sh <mysql|mongo|tidb> [--tier s|q|m|all] [--dry-run]
#   s: đợt flash-sale tồn nhỏ (tồn 1.000, một món, 64 client; đợt bán nằm trong warmup, 60 giây đo là pha hết hàng), cả ba hệ:
#        s1 trừ có điều kiện (P1) | s2 chia 9 slot | s3 chia 27 slot | s4 9 slot + chặn sớm
#        s5 9 slot linh hoạt (gộp slot) | s6 9 slot + chặn sớm + gộp slot
#   q: điều tiết dưới tải vòng mở, θ=0,9, 256 client, 9 slot, lô mã 50. Cần RATES (yêu cầu/giây, cách nhau bằng dấu cách;
#        mặc định mysql "2200"; mongo "3100 3700"; tidb phải đặt RATES). Mỗi mức tải: P2 | P3 mặc định (500 ms, /2, +1) |
#        P3 dịu (x0,8, +4) | P3 dịu + sàn 16. TiDB chỉ chạy P2 và P3 mặc định (để lấp ô trống bảng 2.4.3) trừ khi GENTLE=1.
#   m: chỉ MongoDB, tách 9,9×: thiết kế (a) giao dịch | b_txn (nhúng, VẪN có giao dịch) | (b) nhúng, không giao dịch;
#        P1, một món, 128 client.
# Mỗi điểm: reset dataset, rồi chạy 3 lần với --reset-between. Không xóa dữ liệu, không dừng DBMS, không đụng hạ tầng AWS.
# Biến môi trường: FLASHSALE_BIN, FLASHSALE_IOSTAT_SSH, MATRIX_START_POINT, MATRIX_END_POINT, MATRIX_LOG_DIR,
#   MATRIX_MAIN_DATASET (dataset 10^9 cho q và m), MATRIX_SMALL_DATASET (dataset tồn nhỏ cho s), B (lô mã, mặc định 50),
#   MATRIX_SMALL_CONFIG, MATRIX_HOTSPOT_CONFIG, HOT_ITEMS (mặc định 100), RATES, T3_QUEUE (mặc định 64), GENTLE.
set -euo pipefail
cd -- "$(dirname -- "$0")/.."

ENGINE="${1:?Thiếu engine: mysql|mongo|tidb}"
shift || true
TIER=all
DRY=0
while (($#)); do
    case "$1" in
        --tier) TIER="${2:?}"; shift 2 ;;
        --dry-run) DRY=1; shift ;;
        *) echo "Tùy chọn lạ: $1" >&2; exit 2 ;;
    esac
done
case "$ENGINE" in mysql | mongo | tidb) ;; *) echo "engine không hợp lệ: $ENGINE" >&2; exit 2 ;; esac
case "$TIER" in s | q | m | all) ;; *) echo "--tier phải là s, q, m hoặc all" >&2; exit 2 ;; esac

FS="${FLASHSALE_BIN:-flashsale}"
LOG="${MATRIX_LOG_DIR:-results/matrix-improve-$ENGINE-$(date -u +%Y%m%dT%H%M%SZ)}"
BATCH="${B:-50}"
HOT_ITEMS="${HOT_ITEMS:-100}"
mkdir -p "$LOG"
POINT_NO=0

say() { printf '%s %s\n' "$(date -u +%H:%M:%S)" "$*" | tee -a "$LOG/matrix.log" >&2; }
run_cmd() { if ((DRY)); then say "DRY-RUN: $*"; else "$@"; fi; }
dataset_of() { python3 -c 'import json,sys; print(json.load(sys.stdin)["database"])'; }

load_dataset() {
    local config="$1" name
    if ((DRY)); then echo "flashsale_00000000000000000000000000000000"; return; fi
    name="$("$FS" load "$ENGINE" --config "$config" | tee -a "$LOG/load.json" | dataset_of)"
    say "Đã nạp dataset $name từ $config"
    echo "$name"
}

# point <dataset> <label> <config> [tùy chọn run...]
point() {
    local dataset="$1" label="$2" config="$3"
    shift 3
    POINT_NO=$((POINT_NO + 1))
    if ((POINT_NO < ${MATRIX_START_POINT:-1})); then say "Bỏ qua điểm $POINT_NO ($label): MATRIX_START_POINT"; return; fi
    if ((POINT_NO > ${MATRIX_END_POINT:-1000})); then say "Bỏ qua điểm $POINT_NO ($label): MATRIX_END_POINT"; return; fi
    local out="$LOG/point-$(printf '%02d' "$POINT_NO")-$label"
    mkdir -p "$out"
    say "Điểm $POINT_NO: $label ($config $*)"
    local reset_status=0
    run_cmd "$FS" reset "$ENGINE" --config "$config" --dataset "$dataset" --confirm "$dataset" \
        >"$out/reset.json" 2>"$out/reset.err" || reset_status=$?
    if ((reset_status)); then say "LỖI reset ở điểm $POINT_NO ($label), mã $reset_status. Xem $out/reset.err"; exit "$reset_status"; fi
    local iostat_pid=""
    if [[ -n "${FLASHSALE_IOSTAT_SSH:-}" ]] && ((!DRY)); then
        ssh -o BatchMode=yes "$FLASHSALE_IOSTAT_SSH" "iostat -x -d -t 1" >"$out/iostat.txt" 2>&1 &
        iostat_pid=$!
    fi
    local status=0
    run_cmd "$FS" run "$ENGINE" --config "$config" --dataset "$dataset" --reset-between "$@" \
        >"$out/run.json" 2>"$out/run.err" || status=$?
    [[ -n "$iostat_pid" ]] && { kill "$iostat_pid" 2>/dev/null || true; wait "$iostat_pid" 2>/dev/null || true; }
    if ((status)); then
        say "LỖI hoặc INVALID ở điểm $POINT_NO ($label), mã $status. Xem $out/run.err và run.json"
        exit "$status"
    fi
}

say "Bắt đầu ma trận cải tiến: engine=$ENGINE tier=$TIER dry=$DRY B=$BATCH hot_items=$HOT_ITEMS log=$LOG"
SMALL="${MATRIX_SMALL_CONFIG:-configs/small-stock.toml}"
H="${MATRIX_HOTSPOT_CONFIG:-configs/hotspot.toml}"

if [[ "$TIER" == s || "$TIER" == all ]]; then
    DS="${MATRIX_SMALL_DATASET:-$(load_dataset "$SMALL")}"
    S=(--hot-items "$HOT_ITEMS" --order-id-batch "$BATCH")
    point "$DS" "s1-cond"            "$SMALL" --variant p1 --order-id-batch "$BATCH"
    point "$DS" "s2-slots9"          "$SMALL" --variant p2 --slots 9 "${S[@]}"
    point "$DS" "s3-slots27"         "$SMALL" --variant p2 --slots 27 "${S[@]}"
    point "$DS" "s4-slots9-early"    "$SMALL" --variant p2 --slots 9 "${S[@]}" --early-exit
    point "$DS" "s5-slots9-merge"    "$SMALL" --variant p2 --slots 9 "${S[@]}" --merge-slots
    point "$DS" "s6-slots9-both"     "$SMALL" --variant p2 --slots 9 "${S[@]}" --early-exit --merge-slots
fi

if [[ "$TIER" == q || "$TIER" == all ]]; then
    case "$ENGINE" in mysql) default_rates="2200" ;; mongo) default_rates="3100 3700" ;; tidb) default_rates="" ;; esac
    RATES="${RATES:-$default_rates}"
    if [[ -z "$RATES" ]]; then
        say "Bỏ qua q: chưa đặt RATES (TiDB: đặt theo ~100% và ~120% đỉnh của chia slot ở 256 client)"
    else
        MAIN="${MATRIX_MAIN_DATASET:-$(load_dataset "$H")}"
        Q=(--slots 9 --hot-items "$HOT_ITEMS" --order-id-batch "$BATCH" --theta 0.9 --no-hot-item
           --concurrency 256 --queue-size "${T3_QUEUE:-64}")
        for rate in $RATES; do
            point "$MAIN" "q-p2-r$rate"        "$H" --variant p2 "${Q[@]}" --arrival-rate "$rate"
            point "$MAIN" "q-p3-default-r$rate" "$H" --variant p3 "${Q[@]}" --arrival-rate "$rate"
            if [[ "$ENGINE" != tidb || "${GENTLE:-0}" == 1 ]]; then
                point "$MAIN" "q-p3-gentle-r$rate" "$H" --variant p3 "${Q[@]}" --arrival-rate "$rate" \
                    --limit-decrease-factor 0.8 --limit-increase-step 4
                point "$MAIN" "q-p3-gentle-floor16-r$rate" "$H" --variant p3 "${Q[@]}" --arrival-rate "$rate" \
                    --limit-decrease-factor 0.8 --limit-increase-step 4 --limit-min 16
            fi
        done
    fi
fi

if [[ "$TIER" == m || "$TIER" == all ]]; then
    if [[ "$ENGINE" != mongo ]]; then
        say "Bỏ qua m: chỉ MongoDB"
    else
        MAIN="${MATRIX_MAIN_DATASET:-$(load_dataset "$H")}"
        M=(--variant p1 --theta 0 --hot-item --concurrency 128)
        point "$MAIN" "m-a-txn"   "$H" "${M[@]}" --mongo-design a
        point "$MAIN" "m-b-txn"   "$H" "${M[@]}" --mongo-design b_txn
        point "$MAIN" "m-b-notxn" "$H" "${M[@]}" --mongo-design b
    fi
fi

say "Xong $POINT_NO điểm. Tổng hợp: $FS report --results-dir results --out $LOG/report"
((DRY)) || "$FS" report --results-dir results --out "$LOG/report" | tee -a "$LOG/matrix.log"
