#!/usr/bin/env python3
"""Lint a solution brief written as markdown.

Usage:
    python -I check_brief.py solution-brief.md

Layout (see references/brief-template.md):
    # Title
    ## Page N: <page title>
    ### <Section>            (Problem, Who it is for, How it works, Architecture,
                              Outcomes, Deployment, Security, Next steps, Sources)

Checks, one category each: title, page count, page numbering, required sections
present and in order, sections not empty, word count per page, outcome figures
present, outcome figures tagged, unsourced claims outside Outcomes, source list
defined and used, certification claims without evidence, next steps count,
placeholders left, em and en dashes, hype words.

Each category prints one summary line (OK, WARN or FAIL). Violations print under
it with the page and the line text. Exit code is always 0.
Score: categories with OK count 1, WARN counts 0.5, FAIL counts 0, divided by the
number of categories, times 100.
"""
import argparse
import re
import sys

REQUIRED = [
    ("problem", "Problem"),
    ("who", "Who it is for"),
    ("how", "How it works"),
    ("architecture", "Architecture"),
    ("outcomes", "Outcomes"),
    ("deployment", "Deployment"),
    ("security", "Security"),
    ("next", "Next steps"),
]
PAGE_MIN, PAGE_MAX = 6, 9
WORDS_WARN_LOW, WORDS_WARN_HIGH, WORDS_FAIL_HIGH, WORDS_FAIL_LOW = 150, 420, 550, 60
MIN_SECTION_WORDS = 20
MIN_OUTCOME_FIGURES = 3
MIN_NEXT_ITEMS = 2

PAGE_RE = re.compile(r"^##\s+Page\s+(\d+)\s*:\s*(.+?)\s*$")
SECTION_RE = re.compile(r"^###\s+(.+?)\s*$")
TAG_RE = re.compile(r"\[S\d+\]|\((?:target|assumption)[^)]*\)", re.IGNORECASE)
SOURCE_DEF_RE = re.compile(r"^\s*-\s*\[S(\d+)\]")
SOURCE_USE_RE = re.compile(r"\[S(\d+)\]")
DASH_RE = re.compile("[\u2013\u2014]")
PLACEHOLDER_RE = re.compile(
    r"\[(insert|add|tbd|name|role|figure|action|date|range|basis|description|solution)[^\]]*\]"
    r"|\bTBD\b|\bTODO\b|\bLorem\b|\bXXX\b",
    re.IGNORECASE,
)
SUPERLATIVE_RE = re.compile(
    r"(?i)\b(fastest|first|only|best|leading|most|all|every|zero|never|always|guaranteed|"
    r"up to|at least|unprecedented|industry-leading)\b"
)
CERT_RE = re.compile(
    r"(?i)\b(ISO ?27001|SOC ?2|certified|GDPR compliant|HIPAA|audited|pen[- ]tested|"
    r"fully compliant|compliant with)\b"
)
HYPE = [
    "seamless", "robust", "leverage", "unlock", "elevate", "game-changer", "cutting-edge",
    "best-in-class", "world-class", "revolutionary", "delve",
]
LIST_PREFIX_RE = re.compile(r"^\s*(\d+\.|[-*])\s+")


class Result:
    def __init__(self, name, status, summary, details=None):
        self.name = name
        self.status = status
        self.summary = summary
        self.details = details or []


def words_of(lines):
    text = " ".join(lines)
    text = re.sub(r"\|[-: |]+\|", " ", text)
    return len([w for w in text.replace("|", " ").split() if re.search(r"\w", w)])


def parse(text):
    """Return title, pages (list of dicts), and the raw lines."""
    title = ""
    pages = []
    cur_page = None
    cur_section = None
    lines = text.splitlines()
    for raw in lines:
        line = raw.rstrip()
        if line.startswith("# ") and not line.startswith("## ") and not title:
            title = line[2:].strip()
            continue
        m = PAGE_RE.match(line)
        if m:
            cur_page = {"num": int(m.group(1)), "title": m.group(2), "sections": [], "lines": []}
            pages.append(cur_page)
            cur_section = None
            continue
        if line.startswith("## "):
            # A level-two heading that is not a page closes the current page for parsing.
            cur_page = {"num": None, "title": line[3:].strip(), "sections": [], "lines": []}
            pages.append(cur_page)
            cur_section = None
            continue
        if cur_page is None:
            continue
        m = SECTION_RE.match(line)
        if m:
            cur_section = {"name": m.group(1), "lines": []}
            cur_page["sections"].append(cur_section)
            continue
        cur_page["lines"].append(line)
        if cur_section is not None:
            cur_section["lines"].append(line)
    return title, pages, lines


def section_key(name):
    low = name.lower()
    for key, label in REQUIRED:
        if key == "problem" and "problem" in low:
            return key
        if key == "who" and "who it is for" in low:
            return key
        if key == "how" and "how it works" in low:
            return key
        if key == "architecture" and "architecture" in low:
            return key
        if key == "outcomes" and "outcome" in low:
            return key
        if key == "deployment" and "deploy" in low:
            return key
        if key == "security" and "security" in low:
            return key
        if key == "next" and "next steps" in low:
            return key
    return None


def all_sections(pages):
    for page in pages:
        for sec in page["sections"]:
            yield page, sec


def check_title(title):
    if title:
        return Result("title", "OK", f"H1 present: {title[:60]}")
    return Result("title", "FAIL", "no H1 title line at the top")


def check_page_count(pages):
    numbered = [p for p in pages if p["num"] is not None]
    n = len(numbered)
    if PAGE_MIN <= n <= PAGE_MAX:
        return Result("page count", "OK", f"{n} pages (allowed {PAGE_MIN} to {PAGE_MAX})")
    return Result("page count", "FAIL", f"{n} pages, allowed {PAGE_MIN} to {PAGE_MAX}")


def check_numbering(pages):
    nums = [p["num"] for p in pages if p["num"] is not None]
    if nums == list(range(1, len(nums) + 1)):
        return Result("page numbering", "OK", "pages numbered 1 to N in order")
    return Result("page numbering", "WARN", f"page numbers are {nums}, expected 1 to {len(nums)}")


def check_sections(pages):
    found = []
    details = []
    for page, sec in all_sections(pages):
        key = section_key(sec["name"])
        if key:
            found.append((key, page["num"]))
    keys_found = [k for k, _ in found]
    missing = [label for key, label in REQUIRED if key not in keys_found]
    dupes = [label for key, label in REQUIRED if keys_found.count(key) > 1]
    for label in missing:
        details.append(f"missing section: {label}")
    for label in dupes:
        details.append(f"section appears more than once: {label}")
    order = [k for k, _ in REQUIRED if k in keys_found]
    if [k for k in keys_found if k in order] != order:
        details.append("sections are out of the required order")
    if missing:
        return Result("required sections", "FAIL", f"{len(missing)} required section(s) missing", details)
    if dupes or any("order" in d for d in details):
        return Result("required sections", "WARN", "sections present but duplicated or out of order", details)
    return Result("required sections", "OK", "all 8 required sections present in order")


def check_empty_sections(pages):
    details = []
    for page, sec in all_sections(pages):
        key = section_key(sec["name"])
        if key is None:
            continue
        n = words_of(sec["lines"])
        if n < MIN_SECTION_WORDS:
            details.append(f"page {page['num']}, {sec['name']}: {n} words, need {MIN_SECTION_WORDS}")
    if details:
        return Result("sections not empty", "WARN", f"{len(details)} thin section(s)", details)
    return Result("sections not empty", "OK", f"every section has at least {MIN_SECTION_WORDS} words")


def check_page_words(pages):
    fails, warns = [], []
    for page in pages:
        if page["num"] is None:
            continue
        n = words_of(page["lines"])
        label = f"page {page['num']} ({page['title']}): {n} words"
        if n > WORDS_FAIL_HIGH or n < WORDS_FAIL_LOW:
            fails.append(label + f", allowed {WORDS_FAIL_LOW} to {WORDS_FAIL_HIGH}")
        elif n > WORDS_WARN_HIGH or n < WORDS_WARN_LOW:
            warns.append(label + f", target {WORDS_WARN_LOW} to {WORDS_WARN_HIGH}")
    if fails:
        return Result("words per page", "FAIL", f"{len(fails)} page(s) outside the hard range", fails + warns)
    if warns:
        return Result("words per page", "WARN", f"{len(warns)} page(s) outside the target range", warns)
    return Result("words per page", "OK", f"every page between {WORDS_WARN_LOW} and {WORDS_WARN_HIGH} words")


def outcome_lines(pages):
    out = []
    for page, sec in all_sections(pages):
        if section_key(sec["name"]) != "outcomes":
            continue
        for line in sec["lines"]:
            if line.strip() and re.search(r"\d", line):
                out.append((page["num"], line.strip()))
    return out


def check_outcome_figures(pages):
    figs = outcome_lines(pages)
    if len(figs) >= MIN_OUTCOME_FIGURES:
        return Result("outcome figures", "OK", f"{len(figs)} numeric outcome line(s)")
    if figs:
        return Result("outcome figures", "WARN",
                      f"{len(figs)} numeric outcome line(s), need at least {MIN_OUTCOME_FIGURES}")
    return Result("outcome figures", "FAIL", "no numbers in Outcomes")


def check_outcome_tags(pages):
    bad = [f"page {num}: '{line[:90]}' has no [Sn], (target) or (assumption) tag"
           for num, line in outcome_lines(pages) if not TAG_RE.search(line)]
    if bad:
        return Result("outcome tags", "FAIL", f"{len(bad)} outcome figure(s) without a tag", bad)
    return Result("outcome tags", "OK", "every outcome figure is tagged")


def body_sentences(pages):
    """Yield (page number, sentence) for prose outside Outcomes and Sources."""
    for page, sec in all_sections(pages):
        key = section_key(sec["name"])
        if key == "outcomes" or sec["name"].lower().startswith("sources"):
            continue
        for line in sec["lines"]:
            if not line.strip() or line.lstrip().startswith("|"):
                continue
            clean = LIST_PREFIX_RE.sub("", line.strip())
            for sent in re.split(r"(?<=[.!?])\s+", clean):
                if sent.strip():
                    yield page["num"], sent.strip()


def check_unsourced(pages):
    details = []
    for num, sent in body_sentences(pages):
        has_number = bool(re.search(r"\d", sent))
        has_superlative = bool(SUPERLATIVE_RE.search(sent))
        if (has_number or has_superlative) and not TAG_RE.search(sent):
            details.append(f"page {num}: '{sent[:90]}'")
    if details:
        return Result("unsourced claims", "WARN", f"{len(details)} claim(s) with a number or absolute and no tag", details)
    return Result("unsourced claims", "OK", "every number or absolute outside Outcomes carries a tag")


def check_sources(pages, lines):
    defined, used = set(), set()
    in_sources = False
    for line in lines:
        if line.startswith("### "):
            in_sources = line[4:].strip().lower().startswith("sources")
            continue
        if in_sources:
            m = SOURCE_DEF_RE.match(line)
            if m:
                defined.add(int(m.group(1)))
        else:
            for m in SOURCE_USE_RE.finditer(line):
                used.add(int(m.group(1)))
    details = []
    undefined = sorted(used - defined)
    unused = sorted(defined - used)
    for n in undefined:
        details.append(f"[S{n}] is used but not defined in Sources")
    for n in unused:
        details.append(f"[S{n}] is defined but never used")
    if not defined and not used:
        return Result("sources", "WARN", "no sources list and no source tags", details)
    if undefined:
        return Result("sources", "FAIL", f"{len(undefined)} undefined source tag(s)", details)
    if unused:
        return Result("sources", "WARN", f"{len(unused)} unused source(s)", details)
    return Result("sources", "OK", f"{len(defined)} source(s), all defined and used")


def check_certs(pages):
    details = []
    for page, sec in all_sections(pages):
        for line in sec["lines"]:
            if CERT_RE.search(line) and not re.search(r"\[S\d+\]", line):
                details.append(f"page {page['num']}: '{line.strip()[:90]}' claims a standard without a source")
    if details:
        return Result("certification claims", "FAIL", f"{len(details)} claim(s) without evidence", details)
    return Result("certification claims", "OK", "no certification claim without evidence")


def check_next_steps(pages):
    count = 0
    for page, sec in all_sections(pages):
        if section_key(sec["name"]) == "next":
            count = sum(1 for l in sec["lines"] if re.match(r"^\s*(\d+\.|[-*])\s+", l))
    if count >= MIN_NEXT_ITEMS:
        return Result("next steps", "OK", f"{count} next step item(s)")
    return Result("next steps", "WARN", f"{count} next step item(s), need at least {MIN_NEXT_ITEMS}")


def check_placeholders(lines):
    hits = [f"line {i}: {l.strip()[:90]}" for i, l in enumerate(lines, 1) if PLACEHOLDER_RE.search(l)]
    if hits:
        return Result("placeholders", "FAIL", f"{len(hits)} placeholder line(s)", hits)
    return Result("placeholders", "OK", "no placeholders left")


def check_dashes(lines):
    hits = [f"line {i}: {l.strip()[:90]}" for i, l in enumerate(lines, 1) if DASH_RE.search(l)]
    if hits:
        return Result("dashes", "FAIL", f"{len(hits)} line(s) with an em or en dash", hits)
    return Result("dashes", "OK", "no em or en dashes")


def check_hype(lines):
    hits = []
    for i, l in enumerate(lines, 1):
        low = l.lower()
        for word in HYPE:
            if re.search(r"\b" + re.escape(word) + r"\b", low):
                hits.append(f"line {i}: '{word}'")
    if hits:
        return Result("hype words", "WARN", f"{len(hits)} hype word(s)", hits)
    return Result("hype words", "OK", "no hype words")


def run(text):
    title, pages, lines = parse(text)
    return [
        check_title(title),
        check_page_count(pages),
        check_numbering(pages),
        check_sections(pages),
        check_empty_sections(pages),
        check_page_words(pages),
        check_outcome_figures(pages),
        check_outcome_tags(pages),
        check_unsourced(pages),
        check_sources(pages, lines),
        check_certs(pages),
        check_next_steps(pages),
        check_placeholders(lines),
        check_dashes(lines),
        check_hype(lines),
    ]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="Lint a solution brief (markdown).")
    parser.add_argument("path", help="solution-brief.md")
    args = parser.parse_args()
    try:
        with open(args.path, encoding="utf-8") as fh:
            text = fh.read()
        results = run(text)
    except (OSError, UnicodeDecodeError) as exc:
        results = [Result("input", "FAIL", f"could not read brief: {exc}")]

    for res in results:
        print(f"{res.status:<5} {res.name}: {res.summary}")
        for line in res.details:
            print(f"      {line}")

    total = len(results)
    ok = sum(1 for r in results if r.status == "OK")
    warn = sum(1 for r in results if r.status == "WARN")
    fail = sum(1 for r in results if r.status == "FAIL")
    score = round(100 * (ok + 0.5 * warn) / total) if total else 0
    print(f"\nScore: {score}/100  (OK {ok}, WARN {warn}, FAIL {fail})")
    sys.exit(0)


if __name__ == "__main__":
    main()
