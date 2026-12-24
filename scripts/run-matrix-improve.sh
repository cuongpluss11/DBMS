#!/usr/bin/env bash
# Ma trận đo bổ sung (cải tiến Phần 2, tháng 12/2026). Chạy trên VM loadgen (chế độ remote) cho MỘT hệ.
# Dùng:  scripts/run-matrix-improve.sh <mysql|mongo|tidb> [--tier s|q|m|w|c|cs|p|all] [--dry-run]
#   s: đợt flash-sale tồn nhỏ (tồn 1.000, một món, 8 client; đợt bán nằm trong warmup, 60 giây đo là pha hết hàng), cả ba hệ:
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
case "$TIER" in s | q | m | w | c | cs | p | all) ;; *) echo "--tier phải là s, q, m, w, c, cs, p hoặc all" >&2; exit 2 ;; esac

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
        # KEEP_GOING=1: ghi lỗi rồi đo tiếp (mức client cao có thể lỗi mà các điểm khác vẫn dùng được).
        [[ "${KEEP_GOING:-0}" == 1 ]] || exit "$status"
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

if [[ "$TIER" == w || "$TIER" == all ]]; then
    # w: đợt bán tồn nhỏ trên 10 kho (θ=0,9, 64 client), một kho mỗi đơn và đơn 1 đến 3 kho.
    MULTI="${MATRIX_MULTI_CONFIG:-configs/small-stock-multi.toml}"
    WS="${MATRIX_MULTI_DATASET:-$(load_dataset "$MULTI")}"
    WP=(--hot-items "$HOT_ITEMS" --order-id-batch "$BATCH")
    point "$WS" "w1-cond"          "$MULTI" --variant p1
    point "$WS" "w2-slots9"        "$MULTI" --variant p2 --slots 9 "${WP[@]}"
    point "$WS" "w3-slots9-both"   "$MULTI" --variant p2 --slots 9 "${WP[@]}" --early-exit --merge-slots
    point "$WS" "w4-cross-cond"    "$MULTI" --variant p1 --order-warehouses-min 1 --order-warehouses-max 3
    point "$WS" "w5-cross-slots9"  "$MULTI" --variant p2 --slots 9 "${WP[@]}" --order-warehouses-min 1 --order-warehouses-max 3
    point "$WS" "w6-cross-both"    "$MULTI" --variant p2 --slots 9 "${WP[@]}" --early-exit --merge-slots \
        --order-warehouses-min 1 --order-warehouses-max 3
fi

# c: tăng số client khi còn hàng (θ=0,9, một kho); cs: khi hết hàng (một món, tồn 1.000). Không nằm trong "all".
# LEVELS (mặc định "256 512 1024 2048"; cs mặc định "512 1024 2048"), REPS (mặc định 3).
if [[ "$TIER" == c ]]; then
    C="${MATRIX_CLIENTS_CONFIG:-configs/clients.toml}"
    MAIN="${MATRIX_MAIN_DATASET:-$(load_dataset "$C")}"
    CP=(--hot-items "$HOT_ITEMS" --order-id-batch "$BATCH")
    for n in ${LEVELS:-256 512 1024 2048}; do
        N=(--concurrency "$n" --repetitions "${REPS:-3}")
        point "$MAIN" "c$n-cond"      "$C" --variant p1 --order-id-batch "$BATCH" "${N[@]}"
        point "$MAIN" "c$n-slots9"    "$C" --variant p2 --slots 9 "${CP[@]}" "${N[@]}"
        point "$MAIN" "c$n-p3"        "$C" --variant p3 --slots 9 "${CP[@]}" "${N[@]}"
        point "$MAIN" "c$n-p3-gentle" "$C" --variant p3 --slots 9 "${CP[@]}" "${N[@]}" \
            --limit-decrease-factor 0.8 --limit-increase-step 4 --limit-min 16
    done
fi

if [[ "$TIER" == cs ]]; then
    CS="${MATRIX_CLIENTS_SMALL_CONFIG:-configs/small-stock-clients.toml}"
    SDS="${MATRIX_SMALL_DATASET:-$(load_dataset "$CS")}"
    CP=(--hot-items "$HOT_ITEMS" --order-id-batch "$BATCH")
    for n in ${LEVELS:-512 1024 2048}; do
        N=(--concurrency "$n" --repetitions "${REPS:-3}")
        point "$SDS" "cs$n-cond"        "$CS" --variant p1 --order-id-batch "$BATCH" "${N[@]}"
        point "$SDS" "cs$n-slots9"      "$CS" --variant p2 --slots 9 "${CP[@]}" "${N[@]}"
        point "$SDS" "cs$n-slots9-both" "$CS" --variant p2 --slots 9 "${CP[@]}" --early-exit --merge-slots "${N[@]}"
    done
fi

# p: cách dò slot tránh deadlock (đọc tồn các slot không khóa trước rồi mới UPDATE). Hết hàng ở 8 và 512 client, còn hàng ở
# 64 và 512 client. Không nằm trong "all".
if [[ "$TIER" == p ]]; then
    CS="${MATRIX_CLIENTS_SMALL_CONFIG:-configs/small-stock-clients.toml}"
    C="${MATRIX_CLIENTS_CONFIG:-configs/clients-one.toml}"
    SDS="${MATRIX_SMALL_DATASET:-$(load_dataset "$CS")}"
    CP=(--slots 9 --hot-items "$HOT_ITEMS" --order-id-batch "$BATCH" --repetitions "${REPS:-3}")
    for n in 8 512; do
        F="$CS"; if ((n == 8)); then F="$SMALL"; fi
        N=(--concurrency "$n")
        point "$SDS" "p-out$n-cond"  "$F" --variant p1 --order-id-batch "$BATCH" --repetitions "${REPS:-3}" "${N[@]}"
        point "$SDS" "p-out$n-slots9" "$F" --variant p2 "${CP[@]}" "${N[@]}"
        point "$SDS" "p-out$n-peek"  "$F" --variant p2 "${CP[@]}" --slot-probe peek "${N[@]}"
        point "$SDS" "p-out$n-both"  "$F" --variant p2 "${CP[@]}" --early-exit --merge-slots "${N[@]}"
    done
    MAIN="${MATRIX_MAIN_DATASET:-$(load_dataset "$C")}"
    for n in 64 512; do
        point "$MAIN" "p-in$n-slots9" "$C" --variant p2 "${CP[@]}" --concurrency "$n"
        point "$MAIN" "p-in$n-peek"   "$C" --variant p2 "${CP[@]}" --slot-probe peek --concurrency "$n"
    done
fi

say "Xong $POINT_NO điểm. Tổng hợp: $FS report --results-dir results --out $LOG/report"
((DRY)) || "$FS" report --results-dir results --out "$LOG/report" | tee -a "$LOG/matrix.log"
