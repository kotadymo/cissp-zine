#!/usr/bin/env python3
"""Validate plan identifiers and 2024/2027 primary-objective maps, not article content."""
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
for version in ("2024", "2027"):
    mapped = {r["objective"] for r in mapping if r["version"] == version}
    assert mapped == expected, (version, sorted(expected - mapped), sorted(mapped - expected))
    assert all(r["episode"] in {n for n,_ in rows} for r in mapping if r["version"] == version)
assert all(r["episode"] in {n for n,_ in rows} for r in mapping)
outline = (root/"docs/article-outline.md").read_text(encoding="utf-8")
assert re.findall(r"^## (\d{3}) ",outline,re.M) == [n for n,_ in rows]
posts = root / "blog/posts"
assert all((posts / f).is_file() for _,f in rows)
print("PASS: 70 sequential plan/plot/article files; 62 primary objectives mapped for both 2024 and 2027; not proof of article-content coverage")
