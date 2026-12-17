#!/usr/bin/env python3
"""Validate synthetic case fixtures. Run from any directory."""
import csv
import json
from pathlib import Path
from datetime import datetime
from decimal import Decimal as D

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
expected = json.loads((DATA / "expected_results.json").read_text())
tables = {}
for name, count in expected["expected_counts"].items():
    with (DATA / (name + ".csv")).open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == count, name
    key = next(iter(rows[0]))
    assert all(r[key] for r in rows) and len({r[key] for r in rows}) == count, name
    tables[name] = {r[key]: r for r in rows}
for child, col, parent in [
    ("assets","service_id","services"), ("access_requests","identity_id","identities"),
    ("access_requests","asset_id","assets"), ("risks","asset_id","assets"),
    ("controls","risk_id","risks"), ("bia","service_id","services"),
    ("events","service_id","services"), ("evidence","event_id","events"),
    ("test_results","control_id","controls"), ("test_results","evidence_id","evidence"),
    ("suppliers","service_id","services"), ("suppliers","risk_id","risks"),
    ("changes","service_id","services")]:
    assert all(r[col] in tables[parent] for r in tables[child].values()), (child,col)
for r in tables["services"].values():
    assert not r["dependencies"] or r["dependencies"] in tables["services"]
for r in tables["bia"].values():
    assert D(r["mtpd_hours"]) >= D(r["rto_hours"]) > 0 and D(r["rpo_hours"]) >= 0
r = expected["risk"]
sle = D(str(r["asset_value"])) * D(str(r["loss_fraction"]))
before = sle * D(str(r["aro_before"]))
after = sle * D(str(r["aro_after"]))
assert (sle,before,after,before-after-D(str(r["annual_control_cost"]))) == tuple(D(str(r[k])) for k in ("sle","ale_before","ale_after","net_benefit"))
assert D(tables["risks"]["R01"]["impact"]) == sle
rec = expected["recovery"]
b = tables["bia"][rec["service_id"]]
assert (D(str(rec["actual_rto_hours"])) <= D(b["rto_hours"])) == rec["rto_met"]
assert (D(str(rec["actual_rpo_hours"])) <= D(b["rpo_hours"])) == rec["rpo_met"]
for e in tables["evidence"].values():
    event = tables["events"][e["event_id"]]
    assert datetime.fromisoformat(e["collected_at"].replace("Z","+00:00")) >= datetime.fromisoformat(event["synthetic_time"].replace("Z","+00:00"))
assert tables["assets"]["A03"]["lifecycle_status"] == "legal_hold"
assert tables["events"]["EV03"]["evidence_status"] == "unconfirmed"
assert tables["access_requests"]["AR01"]["approval_status"] == "stale"
assert tables["access_requests"]["AR02"]["approval_status"] == "approved"
assert int(tables["access_requests"]["AR01"]["episode"]) < int(tables["access_requests"]["AR02"]["episode"])
assert tables["suppliers"]["SUP01"]["review_status"] == "pending"
assert tables["test_results"]["T02"]["result"] == "partial"
print("PASS: fixture counts, keys, references, time ordering, risk calculations, recovery and selected states")
