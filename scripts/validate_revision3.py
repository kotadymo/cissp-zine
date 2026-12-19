#!/usr/bin/env python3
"""Revision 3 checks for recaps, protected questions/metadata, and article status."""
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import csv
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "blog/posts"
QUESTION_CHANGES = ROOT / "docs/review/revision-3-question-changes.csv"
QUALITY_SCORES = ROOT / "docs/review/revision-3-quality-scores.csv"
ARTICLE_AUDIT = ROOT / "docs/review/revision-3-article-audit.csv"
EXPECTED = set(range(1, 71))
SUMMARY_HEADING = "<h2>まきと支援ナビゲーターの振り返り</h2>"
STATUS = "制作ステータス: 第3稿・校閲完了・Blogger未投稿"
REVISION_2_BASELINE = "395a41f"
MAKI_ICON = "https://raw.githubusercontent.com/kotadymo/blog-img/main/cissp/icon/icon-maki.webp"
NAVI_ICON = "https://raw.githubusercontent.com/kotadymo/blog-img/main/cissp/icon/icon-navi.webp"
ERRORS = []


def visible(markup):
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]*>", " ", markup))).strip()


def baseline(rel):
    return subprocess.run(
        ["git", "show", f"{REVISION_2_BASELINE}:{rel}"], cwd=ROOT,
        check=True, capture_output=True, text=True,
    ).stdout


def metadata(markup):
    match = re.match(r"\s*<!--(.*?)-->", markup, re.S)
    if not match:
        return None
    editable_status = ("制作ステータス:", "アイキャッチ予定:", "アイキャッチ制作状況:")
    return "\n".join(
        line for line in match.group(1).splitlines()
        if not line.strip().startswith(editable_status)
    )


def normalize_eyecatch(markup):
    markup = re.sub(
        r'<!-- アイキャッチ挿入位置 -->\s*<div class="separator"[^>]*>.*?</div>',
        '<!-- アイキャッチ挿入位置 -->', markup, count=1, flags=re.S,
    )
    markup = re.sub(r"^アイキャッチ予定:.*(?:\r?\n)?", "", markup, flags=re.M)
    markup = re.sub(r"^アイキャッチ制作状況:.*(?:\r?\n)?", "", markup, flags=re.M)
    return markup


def quiz_items(markup):
    start = re.search(r"<h2\b[^>]*>[^<]*(?:理解度チェック|模擬試験)[^<]*</h2>", markup, re.I)
    if not start:
        return []
    tail = markup[start.end():]
    heads = list(re.finditer(r"<h3\b[^>]*>.*?</h3>", tail, re.I | re.S))
    result = []
    for idx, head in enumerate(heads):
        end = heads[idx + 1].start() if idx + 1 < len(heads) else len(tail)
        block = tail[head.start():end]
        details_end = re.search(r"</details\s*>", block, re.I)
        if details_end:
            block = block[:details_end.end()]
        result.append(block.strip())
    return result


def answer_key(block):
    match = re.search(r"正答\s*[:：]?\s*([ABCD])", visible(block), re.I)
    return match.group(1).upper() if match else None


def choice_items(block):
    match = re.search(r'<ol\b[^>]*type=["\']A["\'][^>]*>(.*?)</ol\s*>', block, re.I | re.S)
    return [item.strip() for item in re.findall(r"<li\b[^>]*>(.*?)</li\s*>", match.group(1), re.I | re.S)] if match else []


def question_prompt(block):
    match = re.search(r'<ol\b[^>]*type=["\']A["\']', block, re.I)
    prompt = block[:match.start()] if match else block
    return re.sub(r"<h3\b[^>]*>.*?</h3>", "", prompt, flags=re.I | re.S)


def rationale_text(block):
    match = re.search(r"<details\b[^>]*>(.*?)</details\s*>", block, re.I | re.S)
    return visible(match.group(1)) if match else ""


def approved_changes():
    rows = {}
    if not QUESTION_CHANGES.exists():
        return rows
    with QUESTION_CHANGES.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            qid = row.get("question_id", "").strip()
            option = row.get("option_id", "").strip().upper()
            if qid and option:
                if option in rows.setdefault(qid, {}):
                    ERRORS.append(f"{qid}: duplicate change log row for {option}")
                else:
                    rows[qid][option] = row
    return rows


APPROVED_QUESTION_CHANGES = approved_changes()
SEEN_QUESTION_CHANGES = set()


def dialogue_lines(markup):
    return re.findall(r'<div\s+class="dialogue-line\b.*?</div>\s*</div>', markup, re.I | re.S)


class Structure(HTMLParser):
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    def __init__(self, name):
        super().__init__(convert_charrefs=True)
        self.name = name
        self.stack = []
        self.ids = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "p" and "p" in self.stack:
            ERRORS.append(f"{self.name}: nested <p>")
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])

    def handle_endtag(self, tag):
        if tag not in self.stack:
            ERRORS.append(f"{self.name}: unmatched </{tag}>")
        elif self.stack[-1] != tag:
            ERRORS.append(f"{self.name}: unexpected </{tag}> while <{self.stack[-1]}> is open")
            while self.stack and self.stack[-1] != tag:
                self.stack.pop()
            if self.stack:
                self.stack.pop()
        else:
            self.stack.pop()


paths = sorted(POSTS.glob("*.html"))
numbers = set()
for path in paths:
    match = re.match(r"(\d{3})-cissp-.*\.html$", path.name)
    if match:
        numbers.add(int(match.group(1)))
if len(paths) != 70 or numbers != EXPECTED:
    ERRORS.append(f"Expected all 70 numbered articles; found {len(paths)} files and {len(numbers)} article numbers")

for path in paths:
    rel = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8")
    number = int(path.name[:3])
    if STATUS not in text.split("-->", 1)[0]:
        ERRORS.append(f"{path.name}: missing completed Revision 3 status")
    try:
        old = baseline(rel)
    except subprocess.CalledProcessError:
        ERRORS.append(f"{path.name}: no origin/main baseline; cannot compare protected content")
        continue
    if metadata(text) != metadata(old):
        ERRORS.append(f"{path.name}: Blogger metadata other than status changed")
    current_questions = quiz_items(text)
    old_questions = quiz_items(old)
    if len(current_questions) != len(old_questions):
        ERRORS.append(f"{path.name}: question count differs from baseline")
    else:
        for qidx, (current_q, old_q) in enumerate(zip(current_questions, old_questions), start=1):
            qid = f"{number:03d}-Q{qidx}"
            approved = APPROVED_QUESTION_CHANGES.get(qid, {})
            if current_q == old_q:
                if approved:
                    ERRORS.append(f"{path.name} {qid}: change log lists a question with no changed content")
                continue
            if not approved:
                ERRORS.append(f"{path.name} {qid}: unlogged question content change")
                continue
            SEEN_QUESTION_CHANGES.add(qid)
            if answer_key(current_q) != answer_key(old_q):
                ERRORS.append(f"{path.name} {qid}: answer key changed from {answer_key(old_q)} to {answer_key(current_q)}")
            old_prompt = visible(question_prompt(old_q))
            new_prompt = visible(question_prompt(current_q))
            stem_changed = old_prompt != new_prompt
            stem_log = approved.get("STEM")
            if stem_changed:
                if not stem_log:
                    ERRORS.append(f"{path.name} {qid}: question stem changed without a STEM log row")
                elif stem_log.get("original_text", "").strip() != old_prompt or stem_log.get("revised_text", "").strip() != new_prompt:
                    ERRORS.append(f"{path.name} {qid}: stem change does not match revision-3-question-changes.csv")
            elif stem_log:
                ERRORS.append(f"{path.name} {qid}: STEM change is logged but the stem is unchanged")
            old_choices = choice_items(old_q)
            new_choices = choice_items(current_q)
            if len(old_choices) != 4 or len(new_choices) != 4:
                ERRORS.append(f"{path.name} {qid}: expected four original and revised choices")
                continue
            actual = {}
            for opt_idx, (old_option, new_option) in enumerate(zip(old_choices, new_choices)):
                if old_option != new_option:
                    actual[chr(ord("A") + opt_idx)] = (unescape(re.sub(r"<[^>]*>", "", old_option)).strip(), unescape(re.sub(r"<[^>]*>", "", new_option)).strip())
            expected = {
                opt: (row.get("original_text", "").strip(), row.get("revised_text", "").strip())
                for opt, row in approved.items()
                if opt != "STEM"
            }
            if actual != expected:
                ERRORS.append(f"{path.name} {qid}: option changes do not match revision-3-question-changes.csv")
            if not all(row.get("reason", "").strip() and row.get("editor", "").strip() and row.get("initial_reviewer", "").strip() and row.get("reevaluator", "").strip() and row.get("recheck_result", "").strip() for row in approved.values()):
                ERRORS.append(f"{path.name} {qid}: change log lacks reason/editor/reviewer/recheck result")
            if not all(row.get("answer_key_before", "").strip() == answer_key(old_q) and row.get("answer_key_after", "").strip() == answer_key(current_q) for row in approved.values()):
                ERRORS.append(f"{path.name} {qid}: change log answer key does not match the preserved key")
            old_rationale = rationale_text(old_q)
            new_rationale = rationale_text(current_q)
            if old_rationale != new_rationale:
                if not all(row.get("original_rationale", "").strip() == old_rationale and row.get("revised_rationale", "").strip() == new_rationale for row in approved.values()):
                    ERRORS.append(f"{path.name} {qid}: rationale change does not match the change log")
            elif any(row.get("original_rationale", "").strip() or row.get("revised_rationale", "").strip() for row in approved.values()):
                if not all(not row.get("original_rationale", "").strip() and not row.get("revised_rationale", "").strip() for row in approved.values()):
                    ERRORS.append(f"{path.name} {qid}: change log contains stale rationale text")
    parser = Structure(path.name)
    parser.feed(text)
    if parser.stack:
        ERRORS.append(f"{path.name}: unclosed tags {parser.stack[-5:]}")
    duplicates = sorted({item for item in parser.ids if parser.ids.count(item) > 1})
    if duplicates:
        ERRORS.append(f"{path.name}: duplicate ids {duplicates}")
    images = re.findall(r"<img\b[^>]*>", text, re.I)
    roles = re.findall(r'<div class="dialogue-line dialogue-line--(maki|ai)"', text)
    pairs = re.findall(r'<div class="dialogue-line dialogue-line--(maki|ai)">\s*(<img\b[^>]*>)', text, re.I)
    eyecatch_tags = [tag for tag in images if re.search(r'class=["\'][^"\']*\bseries-eyecatch\b', tag)]
    expected_eyecatch = f"https://raw.githubusercontent.com/kotadymo/blog-img/main/cissp/images/cissp-{number:03}.webp"
    if len(eyecatch_tags) != 1:
        ERRORS.append(f"{path.name}: expected exactly one series eyecatch")
    elif (f'src="{expected_eyecatch}"' not in eyecatch_tags[0]
          or f'data-original-width="1672"' not in eyecatch_tags[0]
          or f'data-original-height="941"' not in eyecatch_tags[0]
          or 'width="600"' not in eyecatch_tags[0]
          or not re.search(r'alt=["\'][^"\']+["\']', eyecatch_tags[0])
          or f'<a href="{expected_eyecatch}"' not in text):
        ERRORS.append(f"{path.name}: eyecatch URL, alt text, or dimensions are incorrect")
    marker_pos = text.find('<!-- アイキャッチ挿入位置 -->')
    eye_pos = text.find('class="series-eyecatch"')
    first_h2 = re.search(r'<h2\b', text, re.I)
    if text.count('<!-- アイキャッチ挿入位置 -->') != 1 or not first_h2 or not (marker_pos < eye_pos < first_h2.start()):
        ERRORS.append(f"{path.name}: eyecatch is not at the single marked position before the first h2")
    if len(images) != len(roles) + 1 or len(pairs) != len(roles):
        ERRORS.append(f"{path.name}: expected one eyecatch plus one registered icon per dialogue turn")
    if number == 69:
        if SUMMARY_HEADING in text or "dialogue-line" in text:
            ERRORS.append("069: mock exam must not contain added dialogue or recap")
        text_without_status = normalize_eyecatch(re.sub(r"制作ステータス:[^\r\n]*", "制作ステータス: STATUS", text, count=1))
        old_without_status = normalize_eyecatch(re.sub(r"制作ステータス:[^\r\n]*", "制作ステータス: STATUS", old, count=1))
        if text_without_status != old_without_status:
            ERRORS.append("069: mock exam changed from Revision 2 baseline")
        continue
    if text.count(SUMMARY_HEADING) != 1:
        ERRORS.append(f"{path.name}: expected exactly one Revision 3 recap heading")
        continue
    summary_start = text.index(SUMMARY_HEADING) + len(SUMMARY_HEADING)
    quiz = re.search(r"<h2\b[^>]*>\s*理解度チェック\s*</h2>", text[summary_start:], re.I)
    if not quiz:
        ERRORS.append(f"{path.name}: recap must precede 理解度チェック")
        continue
    recap = text[summary_start:summary_start + quiz.start()]
    turns = dialogue_lines(recap)
    if not 2 <= len(turns) <= 4:
        ERRORS.append(f"{path.name}: recap has {len(turns)} dialogue turns, expected 2–4")
    chars = len(visible(recap))
    if not 150 <= chars <= 300:
        ERRORS.append(f"{path.name}: recap is {chars} visible characters, expected about 150–300")
    if "dialogue-line--maki" not in recap or "dialogue-line--ai" not in recap:
        ERRORS.append(f"{path.name}: recap must include both speakers")
    for img_src in re.findall(r'<img\b[^>]*class="dialogue-avatar[^>]*\bsrc="([^"]+)"', recap, re.I):
        if img_src not in {MAKI_ICON, NAVI_ICON}:
            ERRORS.append(f"{path.name}: unregistered recap icon URL {img_src}")
    if not any(MAKI_ICON in line for line in turns) or not any(NAVI_ICON in line for line in turns):
        ERRORS.append(f"{path.name}: recap is missing one or both registered avatar images")
    body = text.split("<article", 1)[-1]
    chars_total = len(visible(body))
    if not 3000 <= chars_total <= 6000:
        ERRORS.append(f"{path.name}: visible body is {chars_total} characters, expected 3000–6000")
    if "今日決めた条件と、次の課題の接点を確かめよう。" in text:
        ERRORS.append(f"{path.name}: generic legacy transition phrase remains")

for qid in sorted(set(APPROVED_QUESTION_CHANGES) - SEEN_QUESTION_CHANGES):
    ERRORS.append(f"{qid}: change log entry has no matching changed question")


def ledger_rows(path, label):
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))
    except OSError as exc:
        ERRORS.append(f"{label}: cannot read {path.name}: {exc}")
        return []


score_rows = ledger_rows(QUALITY_SCORES, "quality score ledger")
audit_rows = ledger_rows(ARTICLE_AUDIT, "article audit ledger")
expected_ids = {f"{n:03}" for n in EXPECTED}
score_ids = [row.get("article_no", "").strip() for row in score_rows]
if len(score_rows) != 70 or set(score_ids) != expected_ids or len(set(score_ids)) != 70:
    ERRORS.append("quality score ledger must contain one row for each article 001–070")
score_map = {}
for row in score_rows:
    article_no = row.get("article_no", "").strip()
    try:
        values = [int(row[name]) for name in ("technical_25", "coverage_15", "clarity_15", "story_20", "character_10", "exercises_10", "html_sources_5", "final_total")]
    except (KeyError, ValueError):
        ERRORS.append(f"{article_no or '?'}: quality score ledger has missing or nonnumeric scores")
        continue
    total = sum(values[:7])
    if total != values[7]:
        ERRORS.append(f"{article_no}: score components sum to {total}, ledger says {values[7]}")
    if total < 95:
        ERRORS.append(f"{article_no}: final independent score {total} is below 95")
    if not row.get("final_scorer", "").strip():
        ERRORS.append(f"{article_no}: quality score ledger has no final scorer")
    score_map[article_no] = str(total)
audit_ids = [row.get("article_no", "").strip() for row in audit_rows]
if len(audit_rows) != 70 or set(audit_ids) != expected_ids or len(set(audit_ids)) != 70:
    ERRORS.append("article audit ledger must contain one row for each article 001–070")
for row in audit_rows:
    article_no = row.get("article_no", "").strip()
    if score_map.get(article_no) != row.get("final_score", "").strip():
        ERRORS.append(f"{article_no}: article audit score does not match quality score ledger")
    if not row.get("final_reviewer", "").strip() or not row.get("completed_action", "").strip():
        ERRORS.append(f"{article_no}: article audit ledger lacks final reviewer or action record")

if ERRORS:
    print("FAIL: Revision 3 checks")
    for error in ERRORS:
        print("-", error)
    sys.exit(1)
print("PASS: 70 articles, 69 pre-quiz recaps, mock exam unchanged, metadata/questions protected and logged, all scores >=95, article audit ledgers complete, status, icons, lengths, HTML IDs/tags, and legacy transition phrase")
