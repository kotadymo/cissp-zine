#!/usr/bin/env python3
"""Run focused structural, question, metadata, and case checks for CISSP draft 2."""
from collections import Counter
import csv
from html import unescape
from html.parser import HTMLParser
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "blog/posts"
EXPECTED_MOCK_DIFFICULTY = {"基礎": 20, "標準": 45, "応用": 35}
EXPECTED_MOCK_FORM = {"知識": 20, "比較": 30, "状況判断": 50}
EXPECTED_DOMAINS = {"1": 14, "2": 12, "3": 13, "4": 13, "5": 13, "6": 11, "7": 13, "8": 11}
ERRORS = []
WARNINGS = []


def visible(markup):
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]*>", " ", markup))).strip()


def list_items(markup):
    return [m.group(1) for m in re.finditer(r"<li\b[^>]*>(.*?)</li\s*>", markup, re.I | re.S)]


class Structure(HTMLParser):
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    def __init__(self, name):
        super().__init__(convert_charrefs=True)
        self.name = name
        self.stack = []
        self.ids = []

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "p" and "p" in self.stack:
            ERRORS.append(f"{self.name}: nested <p> element is invalid HTML")
        if attr.get("id"):
            self.ids.append(attr["id"])
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        attr = dict(attrs)
        if attr.get("id"):
            self.ids.append(attr["id"])

    def handle_endtag(self, tag):
        if tag not in self.stack:
            ERRORS.append(f"{self.name}: closing tag without open tag </{tag}>")
        elif self.stack[-1] != tag:
            ERRORS.append(f"{self.name}: unexpected </{tag}> while <{self.stack[-1]}> is open")
            while self.stack and self.stack[-1] != tag:
                self.stack.pop()
            if self.stack:
                self.stack.pop()
        else:
            self.stack.pop()


def parse_question(key_text, choices_markup, explanations_markup, filename, question_id, mock=False):
    key_match = re.search(r"正答\s*[:：]?\s*([ABCD])", visible(key_text), re.I)
    options = list_items(choices_markup)
    explanations = list_items(explanations_markup)
    if not key_match:
        ERRORS.append(f"{filename} {question_id}: answer key not found")
        return None
    key = key_match.group(1).upper()
    if len(options) != 4:
        ERRORS.append(f"{filename} {question_id}: {len(options)} choices, expected 4")
    if len(explanations) != 4:
        ERRORS.append(f"{filename} {question_id}: {len(explanations)} choice explanations, expected 4")
    right=[]
    if mock:
        for idx, item in enumerate(explanations):
            plain=visible(item)
            if re.match(r"\s*[ABCD]\s*[—–-]\s*正しい", plain): right.append(idx)
    else:
        for idx, item in enumerate(explanations):
            if re.search(r"<strong>\s*正しい\s*[:：]?\s*</strong>", item): right.append(idx)
    if right != [ord(key)-ord("A")]:
        ERRORS.append(f"{filename} {question_id}: correct rationale indexes {right} do not match key {key}")
    if mock:
        en_lengths=[]
        ja_lengths=[]
        for option in options:
            en=re.sub(r"<span\b[^>]*>.*?</span\s*>", " ", option, flags=re.I|re.S)
            ja=" ".join(re.findall(r"日本語訳\s*[:：]\s*(.*?)</span\s*>", option, re.I|re.S))
            en_lengths.append(len(visible(en)))
            ja_lengths.append(len(visible(ja)))
        for idx, option in enumerate(options):
            if "日本語訳" not in option:
                ERRORS.append(f"{filename} {question_id}: option {chr(65+idx)} has no Japanese translation")
        return {"key":key,"lengths":en_lengths,"ja_lengths":ja_lengths}
    lengths=[len(visible(option)) for option in options]
    return {"key":key,"lengths":lengths}


def source_head(path):
    rel=path.relative_to(ROOT).as_posix()
    try:
        return subprocess.check_output(["git","show",f"HEAD:{rel}"],cwd=ROOT,text=True)
    except subprocess.CalledProcessError:
        return ""


files=sorted(POSTS.glob("*.html"))
if len(files) != 70:
    ERRORS.append(f"found {len(files)} article files, expected 70")
if {p.name[:3] for p in files} != {f"{i:03}" for i in range(1,71)}:
    ERRORS.append("article filenames do not cover 001–070 exactly")

regular=[]
mock=[]
body_lengths=[]
story_lengths=[]
regular_positions=Counter()
mock_positions=Counter()
mock_domains=Counter()
mock_forms=Counter()
mock_difficulty=Counter()
mock_order=[]
final_keys={}

for path in files:
    src=path.read_text(encoding="utf-8")
    number=int(path.name[:3])
    parser=Structure(path.name)
    parser.feed(src)
    if parser.stack:
        ERRORS.append(f"{path.name}: unclosed tags {parser.stack[-8:]}")
    duplicates=[v for v,n in Counter(parser.ids).items() if n>1]
    if duplicates:
        ERRORS.append(f"{path.name}: duplicate ids {duplicates}")
    if src.count('<article class="cissp-series-article">') != 1:
        ERRORS.append(f"{path.name}: expected one CISSP article wrapper")
    if re.search(r"<script\b",src,re.I):
        ERRORS.append(f"{path.name}: JavaScript element found")
    images=re.findall(r"<img\b[^>]*>",src,re.I)
    roles=re.findall(r'<div class="dialogue-line dialogue-line--(maki|ai)"',src)
    pairs=re.findall(r'<div class="dialogue-line dialogue-line--(maki|ai)">\s*(<img\b[^>]*>)',src,re.I)
    if len(images)!=len(roles) or len(pairs)!=len(roles):
        ERRORS.append(f"{path.name}: every dialogue must have one registered avatar and no unrelated images")
    for role,tag in pairs:
        expected=f"https://raw.githubusercontent.com/kotadymo/blog-img/main/cissp/icon/icon-{'maki' if role=='maki' else 'navi'}.webp"
        if f'class="dialogue-avatar dialogue-avatar--{role}"' not in tag or f'src="{expected}"' not in tag or 'alt=""' not in tag or 'aria-hidden="true"' not in tag:
            ERRORS.append(f"{path.name}: incorrect avatar for {role}")
        if re.search(r"\son\w+\s*=",tag,re.I):
            ERRORS.append(f"{path.name}: inline image event handler")
    if re.search(r'<div class="dialogue-avatar\b',src):
        ERRORS.append(f"{path.name}: obsolete text avatar")
    if (number==69 and images) or (number!=69 and not images):
        ERRORS.append(f"{path.name}: unexpected avatar presence or absence")
    if "Bloggerタイトル: 【CISSP】" not in src:
        ERRORS.append(f"{path.name}: Blogger title metadata is missing CISSP prefix")
    production_status = re.search(r"^制作ステータス:.*$", src, re.M)
    if not production_status or "第2稿" not in production_status.group(0) or "独立校閲完了" not in production_status.group(0):
        ERRORS.append(f"{path.name}: production status is not finalized draft 2")
    old=source_head(path)
    for field in ("記事番号", "Bloggerタイトル", "ファイル名", "パーマリンク", "ラベル"):
        before=re.search(rf"^{field}:.*$",old,re.M)
        after=re.search(rf"^{field}:.*$",src,re.M)
        if before and after and before.group(0) != after.group(0):
            ERRORS.append(f"{path.name}: changed protected metadata field {field}")
    ids=set(parser.ids)
    for target in re.findall(r'href=["\']#([^"\']+)',src,re.I):
        if target not in ids:
            ERRORS.append(f"{path.name}: broken internal anchor #{target}")

    body=visible(re.sub(r"<!--.*?-->"," ",src,flags=re.S))
    if number != 69:
        body_lengths.append((number,len(body)))
        if len(body)<3000 or len(body)>6000:
            ERRORS.append(f"{path.name}: body length {len(body)} outside 3000–6000")
        first=re.search(r"<article\b.*?<h2[^>]*>(.*?)</h2>(.*?)(?=<h2\b)",src,re.I|re.S)
        if first:
            story_lengths.append((number,len(visible(first.group(2)))))
        quiz=re.search(r"<h2[^>]*>\s*理解度チェック\s*</h2>(.*?)(?=<h2\b|</article>)",src,re.I|re.S)
        if not quiz:
            ERRORS.append(f"{path.name}: comprehension section missing")
            continue
        questions=list(re.finditer(r"<h3\b[^>]*>(.*?)</h3>.*?<ol\b[^>]*type=[\"']A[\"'][^>]*>(.*?)</ol\s*>\s*<details\b[^>]*>(.*?)</details\s*>",quiz.group(1),re.I|re.S))
        if len(questions)!=3:
            ERRORS.append(f"{path.name}: found {len(questions)} regular questions, expected 3")
        for i,q in enumerate(questions,1):
            row=parse_question(q.group(3),q.group(2),re.search(r"<ol\b[^>]*type=[\"']A[\"'][^>]*>(.*?)</ol\s*>",q.group(3),re.I|re.S).group(1) if re.search(r"<ol\b[^>]*type=[\"']A[\"'][^>]*>(.*?)</ol\s*>",q.group(3),re.I|re.S) else "",path.name,f"{number:03}-{i}")
            if row:
                regular.append((number,row))
                regular_positions[row["key"]]+=1
                final_keys[f"{number:03}-{i}"]=row["key"]
    else:
        sections=list(re.finditer(r"<section\b[^>]*class=[\"'][^\"']*mock-question[^\"']*[\"'][^>]*>(.*?)</section\s*>",src,re.I|re.S))
        if len(sections)!=100:
            ERRORS.append(f"{path.name}: found {len(sections)} mock questions, expected 100")
        for display_index,q in enumerate(sections,1):
            part=q.group(1)
            qid=re.search(r"id=[\"']q(\d+)[\"']",q.group(0),re.I)
            om=re.search(r"<ol\b[^>]*type=[\"']A[\"'][^>]*>(.*?)</ol\s*>",part,re.I|re.S)
            detail=re.search(r"<details\b[^>]*>(.*?)</details\s*>",part,re.I|re.S)
            key_text=detail.group(1) if detail else ""
            ex=re.search(r"<ul\b[^>]*>(.*?)</ul\s*>",detail.group(1),re.I|re.S) if detail else None
            if not (qid and om and detail and ex):
                ERRORS.append(f"{path.name}: malformed mock section {qid.group(1) if qid else '?'}")
                continue
            row=parse_question(key_text,om.group(1),ex.group(1),path.name,f"Q{qid.group(1)}",mock=True)
            if row:
                mock.append((int(qid.group(1)),row))
                mock_positions[row["key"]]+=1
                final_keys[f"069-Q{qid.group(1)}"]=row["key"]
            meta=visible(detail.group(1))
            dm=re.search(r"難易度\s*[:：]\s*(基礎|標準|応用)",meta)
            fm=re.search(r"出題形式\s*[:：]\s*(知識|比較|状況判断)",meta)
            dom=re.search(r"対応ドメイン\s*[:：]\s*D([1-8])",meta)
            if dm: mock_difficulty[dm.group(1)]+=1
            else: ERRORS.append(f"{path.name} Q{qid.group(1)}: difficulty label missing from answer")
            if fm: mock_forms[fm.group(1)]+=1
            else: ERRORS.append(f"{path.name} Q{qid.group(1)}: form label missing from answer")
            if dom:
                mock_domains[dom.group(1)]+=1
                mock_order.append((display_index, qid.group(1), dom.group(1)))
                if not re.search(rf"<h3>Question {display_index:03}</h3>",part):
                    ERRORS.append(f"mock display number mismatch at {display_index}")
                if f"設問ID:</strong> Q{qid.group(1)}" not in key_text:
                    ERRORS.append(f"mock stable ID missing from explanation Q{qid.group(1)}")
            else: ERRORS.append(f"{path.name} Q{qid.group(1)}: domain label missing from answer")

if {x[1] for x in mock_order} != {f"{i:03}" for i in range(1,101)}:
    ERRORS.append("mock stable IDs do not cover Q001–Q100")
if any(a[2]==b[2] for a,b in zip(mock_order,mock_order[1:])):
    ERRORS.append("adjacent mock questions have the same domain")
if any(a[1]["key"]==b[1]["key"]==c[1]["key"] for a,b,c in zip(mock,mock[1:],mock[2:])):
    ERRORS.append("mock answer positions repeat more than twice")
review=ROOT/"docs/review"
with (review/"revision-2-mock-display-order.csv").open(newline="",encoding="utf-8") as f:
    mapping=list(csv.DictReader(f))
actual_order=[{"display_number":f"{n:03}", "stable_question_id":f"069-Q{qid}", "domain":f"D{dom}"} for n,qid,dom in mock_order]
if mapping != actual_order:
    ERRORS.append("mock display-order mapping differs from HTML")
with (review/"revision-2-final-independent-answer-ledger.csv").open(newline="",encoding="utf-8") as f:
    ledger=list(csv.DictReader(f))
if len(ledger)!=307 or {r["question_id"]:r["independent_answer"] for r in ledger}!=final_keys:
    ERRORS.append("independent answer ledger differs from final HTML keys")
with (review/"revision-2-quality-comparison.csv").open(newline="",encoding="utf-8") as f:
    scores=list(csv.DictReader(f))
fields=("technical","coverage","clarity","story","questions","html_sources_safety")
if len(scores)!=70 or {r["episode"] for r in scores}!={f"{i:03}" for i in range(1,71)}:
    ERRORS.append("quality scores do not cover all 70 articles")
for r in scores:
    if sum(int(r[k]) for k in fields)!=int(r["draft2_total"]):
        ERRORS.append(f"score arithmetic mismatch: {r['episode']}")

if len(regular)!=207:
    ERRORS.append(f"collected {len(regular)} regular questions, expected 207")
if len(mock)!=100:
    ERRORS.append(f"collected {len(mock)} mock questions, expected 100")


def unique_longest(rows, field="lengths"):
    n=0
    ties=0
    for _,row in rows:
        arr=row[field]
        ci=ord(row["key"])-ord("A")
        mx=max(arr)
        if arr[ci]==mx and arr.count(mx)==1: n+=1
        elif arr[ci]==mx: ties+=1
    return n,ties


if regular:
    n,t=unique_longest(regular)
    print(f"Regular: {len(regular)}; answer positions {dict(sorted(regular_positions.items()))}; unique-longest {n}/{len(regular)} ({n/len(regular):.1%}); ties {t}")
    if n/len(regular) > 0.40:
        ERRORS.append(f"regular uniquely-longest answer rate exceeds 40%: {n}/{len(regular)}")
    if not 0.25 <= n/len(regular) <= 0.35:
        WARNINGS.append(f"regular unique-longest rate is outside the 25–35% target: {n}/{len(regular)}")
if mock:
    mock_rows=[(qid,row) for qid,row in mock]
    en,et=unique_longest(mock_rows)
    ja,jt=unique_longest(mock_rows,"ja_lengths")
    print(f"Mock: {len(mock)}; answer positions {dict(sorted(mock_positions.items()))}; unique-longest EN {en}/100 ({en/100:.0%}), JP {ja}/100 ({ja/100:.0%}); ties EN {et}, JP {jt}")
    print(f"Mock difficulty {dict(mock_difficulty)}; form {dict(mock_forms)}; domains {dict(sorted(mock_domains.items()))}")
    if mock_difficulty != EXPECTED_MOCK_DIFFICULTY: ERRORS.append(f"mock difficulty distribution is {dict(mock_difficulty)}")
    if mock_forms != EXPECTED_MOCK_FORM: ERRORS.append(f"mock form distribution is {dict(mock_forms)}")
    if mock_domains != EXPECTED_DOMAINS: ERRORS.append(f"mock domain distribution is {dict(mock_domains)}")
    if mock_positions != Counter({"A":25,"B":25,"C":25,"D":25}): ERRORS.append(f"mock answer position distribution is not balanced: {dict(mock_positions)}")
    if en/100 > 0.40 or ja/100 > 0.40:
        ERRORS.append(f"mock uniquely-longest answer rate exceeds 40%: EN {en}/100, JP {ja}/100")
    if not 0.25 <= en/100 <= 0.35 or not 0.25 <= ja/100 <= 0.35:
        WARNINGS.append(f"mock unique-longest rate is outside the 25–35% target: EN {en}/100, JP {ja}/100")

if body_lengths:
    print(f"Regular body visible characters: min {min(x[1] for x in body_lengths)}, max {max(x[1] for x in body_lengths)}")
if story_lengths:
    print(f"Story visible characters: min {min(x[1] for x in story_lengths)}, max {max(x[1] for x in story_lengths)}")
    short=[x for x in story_lengths if x[1]<500]
    if short: ERRORS.append(f"story scenes below 500 visible characters: {short}")

if ERRORS:
    print(f"FAIL: {len(ERRORS)} finding(s)")
    for item in ERRORS:
        print("-",item)
    raise SystemExit(1)
print("PASS: 70 articles, metadata, HTML nesting/IDs, 307 four-choice questions and rationales, length metrics, mock distributions")
for warning in WARNINGS:
    print("TARGET REVIEW:", warning)
