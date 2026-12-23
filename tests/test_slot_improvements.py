"""Cải tiến chia slot (chặn sớm, gộp slot) và điều tiết có hệ số: kiểm bằng adapter trong bộ nhớ."""
import random

import pytest

from flashsale.adapters.base import DBError
from flashsale.config import Dataset, Settings
from flashsale.data.loader import prepare_slots
from flashsale.transactions import core
from flashsale.transactions.core import TxnContext, execute
from flashsale.validation.checks import check
from flashsale.workload.throttle import next_limit
from test_hotspot import MemDB, lookup_free, order


def slots_db(quantities):
    db = MemDB(inventory=sum(quantities))
    db.tables["stock_slot"] = [dict(ss_w_id=1, ss_i_id=1, ss_slot=i, ss_quantity=q, ss_ytd=0, ss_order_cnt=0)
                               for i, q in enumerate(quantities)]
    db.tables["stock"][0]["s_quantity"] = 0
    return db


def slot_quantities_of(db):
    return [row["ss_quantity"] for row in sorted(db.tables["stock_slot"], key=lambda r: r["ss_slot"])]


def make_ctx(slots, **kw):
    return TxnContext("p2", slots, frozenset({1}), rng=random.Random(1), **kw)


def test_defaults_keep_the_old_behaviour(monkeypatch):
    lookup_free(monkeypatch)
    db = slots_db([2, 1, 1])
    ctx = make_ctx(3)
    with pytest.raises(DBError):
        execute(db, order([(1, 3)]), ctx)  # từ chối oan: tổng 4 nhưng không slot nào đủ 3
    assert slot_quantities_of(db) == [2, 1, 1]
    assert ctx.early_exits == ctx.merges == ctx.false_rejects == 0 and ctx.merge_pending is None


def test_early_exit_skips_the_scan_after_one_full_scan_failed(monkeypatch):
    lookup_free(monkeypatch)
    db = slots_db([0, 0, 0])
    ctx = make_ctx(3, early_exit=True, early_exit_ttl=60.0)
    with pytest.raises(DBError):
        execute(db, order([(1, 2)], 1), ctx)
    attempts = ctx.slot_attempts
    assert attempts == 3 and ctx.early_exits == 0
    for n in range(2, 6):
        with pytest.raises(DBError) as error:
            execute(db, order([(1, 2 + n % 3)], n), ctx)  # số lượng >= 2: bị chặn không chạm slot
        assert error.value.category == "out_of_stock"
    assert ctx.slot_attempts == attempts and ctx.early_exits == 4 and ctx.slot_items == 5


def test_early_exit_does_not_block_a_smaller_quantity(monkeypatch):
    lookup_free(monkeypatch)
    db = slots_db([2, 0, 0])
    ctx = make_ctx(3, early_exit=True, early_exit_ttl=60.0)
    with pytest.raises(DBError):
        execute(db, order([(1, 3)], 1), ctx)  # slot 0 chỉ còn 2: số lượng 3 bị từ chối thật
    execute(db, order([(1, 2)], 2), ctx)      # số lượng 2 nhỏ hơn mức đã bị từ chối: vẫn chạm DB và thành công
    assert slot_quantities_of(db) == [0, 0, 0] and ctx.early_exits == 0


def test_early_exit_expires_and_rechecks(monkeypatch):
    lookup_free(monkeypatch)
    clock = [100.0]
    monkeypatch.setattr(core.time, "monotonic", lambda: clock[0])
    db = slots_db([0, 0])
    ctx = make_ctx(2, early_exit=True, early_exit_ttl=1.0)
    with pytest.raises(DBError):
        execute(db, order([(1, 1)], 1), ctx)
    with pytest.raises(DBError):
        execute(db, order([(1, 1)], 2), ctx)
    assert ctx.early_exits == 1
    db.tables["stock_slot"][1]["ss_quantity"] = 5   # hàng được hoàn lại (ví dụ giao dịch khác rollback)
    clock[0] += 2.0                                 # quá hạn: dò lại thay vì tin kết quả cũ
    execute(db, order([(1, 1)], 3), ctx)
    assert slot_quantities_of(db) == [0, 4] and ctx.early_exits == 1


def test_merge_moves_stranded_stock_to_slot_0_and_keeps_the_total(monkeypatch):
    lookup_free(monkeypatch)
    db = slots_db([2, 1, 1])
    ctx = make_ctx(3, merge_slots=True)
    before = sum(slot_quantities_of(db))
    with pytest.raises(DBError) as error:
        execute(db, order([(1, 3)], 1), ctx)  # từ chối oan (đơn này vẫn bị từ chối)
    assert error.value.category == "out_of_stock"
    assert slot_quantities_of(db) == [4, 0, 0] and sum(slot_quantities_of(db)) == before
    assert ctx.false_rejects == 1 and ctx.merges == 1 and (1, 1) in ctx.merged
    attempts = ctx.slot_attempts
    execute(db, order([(1, 3)], 2), ctx)      # sau gộp: chỉ dò slot 0 và mua được
    assert slot_quantities_of(db) == [1, 0, 0] and ctx.slot_attempts == attempts + 1
    with pytest.raises(DBError):
        execute(db, order([(1, 5)], 3), ctx)  # hết thật: tổng 1 < 5, không tính là từ chối oan
    assert ctx.false_rejects == 1


def test_merge_does_nothing_when_the_total_is_really_insufficient(monkeypatch):
    lookup_free(monkeypatch)
    db = slots_db([1, 1, 0])
    ctx = make_ctx(3, merge_slots=True)
    with pytest.raises(DBError):
        execute(db, order([(1, 3)], 1), ctx)  # tổng 2 < 3
    assert slot_quantities_of(db) == [1, 1, 0] and ctx.false_rejects == 0 and ctx.merges == 0
    assert (1, 1) not in ctx.merged            # còn hàng ở slot 1: chưa được coi là đã gộp


def test_merge_marks_item_merged_when_other_slots_are_already_empty(monkeypatch):
    lookup_free(monkeypatch)
    db = slots_db([3, 0, 0])
    ctx = make_ctx(3, merge_slots=True)
    with pytest.raises(DBError):
        execute(db, order([(1, 5)], 1), ctx)  # tổng 3 < 5, các slot khác trống sẵn
    assert (1, 1) in ctx.merged and ctx.false_rejects == 0


def test_merge_with_early_exit_and_validator_still_reconcile(monkeypatch):
    """Chạy một đợt bán cho đến khi hết: gộp + chặn sớm không làm sai luật khớp sổ."""
    lookup_free(monkeypatch)
    inventory = 40
    db = MemDB(inventory=inventory)
    prepare_slots(db, Dataset(1, 1, 5, 1, 1, inventory), [1], 8)
    ctx = make_ctx(8, merge_slots=True, early_exit=True, early_exit_ttl=60.0)
    rng = random.Random(7)
    sold = 0
    for n in range(300):
        quantity = rng.randint(1, 10)
        try:
            execute(db, order([(1, quantity)], n), ctx)
            sold += quantity
        except DBError as error:
            assert error.category == "out_of_stock"
    left = sum(slot_quantities_of(db))
    assert sold + left == inventory and left >= 0
    assert all(q >= 0 for q in slot_quantities_of(db))
    assert ctx.early_exits > 0
    report = check(Dataset(1, 1, 5, 1, 1, inventory), "run", [f"run-{n}" for n in range(0)],
                   db.tables["stock"], [], [], db.tables["stock_slot"])
    assert report["rules"]["nonnegative"]


def test_merge_clears_the_early_exit_memory(monkeypatch):
    lookup_free(monkeypatch)
    db = slots_db([3, 4])
    ctx = make_ctx(2, merge_slots=True, early_exit=True, early_exit_ttl=60.0)
    with pytest.raises(DBError):
        execute(db, order([(1, 5)], 1), ctx)  # tổng 7 nhưng không slot nào đủ 5: từ chối rồi gộp
    assert slot_quantities_of(db) == [7, 0]
    execute(db, order([(1, 5)], 2), ctx)      # trong hạn chặn sớm vẫn phải mua được
    assert slot_quantities_of(db) == [2, 0] and ctx.early_exits == 0


def test_next_limit_with_gentler_factor_and_larger_step():
    rule = dict(lowest=4, highest=64, p99_limit_ms=100.0, abort_limit_pct=10.0)
    assert next_limit(40, 500.0, 0.0, **rule) == 20                           # mặc định: giảm một nửa
    assert next_limit(40, 500.0, 0.0, decrease_factor=0.8, **rule) == 32     # giảm dịu
    assert next_limit(5, 500.0, 0.0, decrease_factor=0.5, **rule) == 4       # sàn
    assert next_limit(10, 10.0, 0.0, increase_step=4, **rule) == 14
    assert next_limit(63, 10.0, 0.0, increase_step=4, **rule) == 64          # trần
    assert next_limit(7, None, None, decrease_factor=0.8, increase_step=4, **rule) == 7


def base_settings(**kw):
    values = dict(label="t", seed=1, workers_per_process=1, concurrency=1, warehouse_mode="uniform", theta=0.9,
                  hot_item=True, warmup_seconds=0, measurement_seconds=1, repetitions=1, payment_ytd=False,
                  jitter=False, dataset=Dataset(1, 1, 5, 1, 1, 10))
    values.update(kw)
    return Settings(**values)


def test_settings_validate_new_fields():
    assert base_settings(variant="p2", slots=9, early_exit=True, merge_slots=True)
    for bad in (dict(variant="p1", early_exit=True), dict(variant="p1", merge_slots=True),
                dict(variant="p2", early_exit_ttl_seconds=0), dict(variant="p3", limit_decrease_factor=1.0),
                dict(variant="p3", limit_decrease_factor=0.0), dict(variant="p3", limit_increase_step=0)):
        with pytest.raises(ValueError):
            base_settings(**bad)


def test_mongo_design_b_txn_is_p1_only_and_validated():
    assert base_settings(variant="p1", mongo_design="b_txn").mongo_design == "b_txn"
    with pytest.raises(ValueError):
        base_settings(variant="p2", mongo_design="b_txn")
    with pytest.raises(ValueError):
        base_settings(variant="p1", mongo_design="c")


class PeekDB(type(slots_db([1]))):
    def many(self, table, key):
        return [dict(row) for row in self.match(table, key)]


def test_peek_takes_no_row_lock_when_sold_out(monkeypatch):
    lookup_free(monkeypatch)
    db = slots_db([1, 0, 2])
    db.__class__ = PeekDB
    ctx = make_ctx(3, slot_probe="peek")
    with pytest.raises(DBError) as error:
        execute(db, order([(1, 3)]), ctx)
    assert error.value.category == "out_of_stock" and ctx.slot_attempts == 0
    assert ("change", "stock_slot", True, False) not in db.calls
    execute(db, order([(1, 2)], 2), ctx)
    assert slot_quantities_of(db) == [1, 0, 0] and ctx.slot_attempts == 1


def test_ordered_probe_always_starts_at_slot_zero(monkeypatch):
    lookup_free(monkeypatch)
    db = slots_db([4, 4, 4])
    ctx = make_ctx(3, slot_probe="ordered")
    for n in range(1, 4):
        execute(db, order([(1, 3)], n), ctx)
    assert slot_quantities_of(db) == [1, 1, 1] and ctx.slot_attempts == 1 + 2 + 3
