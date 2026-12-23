"""Lấy mẫu currentOp và serverStatus của MongoDB mỗi giây trong lúc đo createIndex. Dùng: sample-mongo-locks.py <file.jsonl>"""
import json, sys, time
from collections import Counter
from flashsale.adapters.base import open_adapter
from flashsale.infra import endpoint
c = open_adapter(endpoint("mongo"), timeout=30).client
out = open(sys.argv[1], "a", encoding="utf8", buffering=1)
KEEP = ("op", "ns", "desc", "active", "secs_running", "microsecs_running", "waitingForLock", "waitingForFlowControl",
        "locks", "lockStats", "msg", "progress", "planSummary", "transaction", "currentQueue", "queues", "numYields")
while True:
    t = time.time(); rec = {"t": t}
    try:
        ops = list(c.admin.aggregate([{"$currentOp": {"allUsers": True, "idleSessions": True, "idleConnections": False}}]))
        app = [o for o in ops if o.get("ns", "").startswith("flashsale") or o.get("transaction") or "IndexBuild" in str(o.get("desc"))]
        def kind(o):
            k = o.get("command") or {}
            return next(iter(k), "?") if isinstance(k, dict) else "?"
        rec["wait_by_cmd"] = dict(Counter(kind(o) for o in app if o.get("waitingForLock")))
        rec["active_by_cmd"] = dict(Counter(kind(o) for o in app if o.get("active")))
        idx = [o for o in ops if "createIndexes" in str(o.get("command", "")) or "IndexBuild" in str(o.get("desc")) or "Index Build" in str(o.get("msg"))]
        rec["index_ops"] = [{k: o[k] for k in KEEP if k in o} for o in idx][:6]
        rec["waiting_sample"] = [{**{k: o[k] for k in KEEP if k in o}, "cmd": kind(o)} for o in app if o.get("waitingForLock")][:3]
        old = [o for o in ops if (o.get("transaction") or {}).get("timeOpenMicros", 0) > 2_000_000]
        rec["long_txn"] = [{k: o[k] for k in KEEP if k in o} for o in old][:2]
        s = c.admin.command("serverStatus")
        rec["globalLock"] = s["globalLock"]; rec["locks_collection"] = s["locks"].get("Collection")
        rec["queues"] = s.get("queues", {}).get("execution"); rec["txn"] = {k: s["transactions"].get(k) for k in ("totalAborted", "totalCommitted", "currentOpen", "currentActive", "currentInactive")}
        rec["ops"] = s["opcounters"]
    except Exception as e:
        rec["error"] = repr(e)
    out.write(json.dumps(rec, default=str) + "\n")
    time.sleep(max(0, 1 - (time.time() - t)))
