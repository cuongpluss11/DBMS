#!/usr/bin/env bash
# Độ nhạy ổ đĩa khi bán một món: trừ có điều kiện, chia 9 slot và 27 slot (64 client, lô mã 50 khi chia slot),
# cấu hình như Bảng 2.4.1. Chạy trên VM loadgen, mỗi mức IOPS gọi một lần; việc đổi IOPS của ổ làm ở ngoài.
# Dùng: scripts/run-verify-disk.sh <mysql|mongo> <dataset> <thư mục kết quả>
set -uo pipefail
cd -- "$(dirname -- "$0")/.."
ENGINE="${1:?}"; DS="${2:?}"; OUT="${3:?}"
CFG=configs/hotspot.toml
mkdir -p "$OUT"
point() { # point <nhãn> [tùy chọn run...]
    local label="$1"; shift
    echo "$(date -u +%H:%M:%S) Điểm $label"
    flashsale reset "$ENGINE" --config "$CFG" --dataset "$DS" --confirm "$DS" > "$OUT/$label.reset.json" 2> "$OUT/$label.err" \
        || { echo "LỖI reset $label"; return; }
    flashsale run "$ENGINE" --config "$CFG" --dataset "$DS" --reset-between --theta 0 --hot-item --concurrency 64 \
        --repetitions 3 "$@" > "$OUT/$label.json" 2>> "$OUT/$label.err" || echo "LỖI run $label"
}
point cond    --variant p1
point slots9  --variant p2 --slots 9  --hot-items 100 --order-id-batch 50
point slots27 --variant p2 --slots 27 --hot-items 100 --order-id-batch 50
