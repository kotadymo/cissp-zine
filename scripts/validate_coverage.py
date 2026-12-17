#!/usr/bin/env python3
"""Validate plan identifiers and 2024 primary-objective mapping, not article content."""
import csv
import re
from pathlib import Path
root = Path(__file__).resolve().parents[1]
plan = (root / "PLAN.md").read_text(encoding="utf-8")
rows = re.findall(r"^\| (\d{3}) \|.*? \| (\d{3}-cissp-[a-z-]+\.html) \|$", plan, re.M)
assert [int(n) for n,_ in rows] == list(range(1,71))
assert len({f for _,f in rows}) == 70 and all(f.startswith(n+"-") for n,f in rows)
with (root/"docs/syllabus-mapping.csv").open(newline="",encoding="utf-8") as f:
    mapping = list(csv.DictReader(f))
expected = {f"{d}.{k}" for d,m in enumerate([12,6,10,3,6,5,15,5],1) for k in range(1,m+1)}
assert {r["objective"] for r in mapping if r["version"]=="2024"} == expected
assert all(r["episode"] in {n for n,_ in rows} for r in mapping)
outline = (root/"docs/article-outline.md").read_text(encoding="utf-8")
assert re.findall(r"^## (\d{3}) ",outline,re.M) == [n for n,_ in rows]
print("PASS: 70 sequential plan and plot entries, 62 primary objectives mapped; not proof of full syllabus coverage")
