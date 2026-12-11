"""Index the thesis text: which printed page each line is on, and where every numbered
equation, figure and table appears. Used to put page numbers in the lecture notes.

The text file (a PDF-to-text copy of the thesis) starts every page with a running header
("Chapter 3", "Introduction", ...) on one line and the printed page number on the next.
A chapter's first page has no header. Page numbers are the ones printed on the thesis
pages (Chapter 1 starts on page 1), not PDF page counts.

usage: python tools/thesis_index.py <thesis.txt> [--json out.json] [--find "Eq 3.12"]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path


def page_map(lines: list[str]) -> list[int | None]:
    """Printed page number for every line (None in the front matter before page 1)."""
    from collections import Counter
    cand = []   # (line index of the number, page, header text)
    for i in range(1, len(lines)):
        s = lines[i].strip()
        h = lines[i - 1].strip()
        if re.fullmatch(r"\d{1,3}", s) and 0 < len(h) < 60:
            cand.append((i, int(s), h))
    # a running header repeats on many pages ("Chapter 3", "Evaluation of Risk", ...);
    # a stray number inside an equation or table does not
    common = {h for h, n in Counter(h for _, _, h in cand).items()
              if n >= 4 or (n >= 2 and re.fullmatch(r"[A-Z][A-Za-z0-9 -]{7,}", h))}
    ends = [(i, p) for i, p, h in cand if h in common]
    # the main text starts at the first page 2 ("Chapter 1" header); pages only go up,
    # and full-page figures can skip a number, so allow gaps of up to 3
    first = next(k for k, (i, p) in enumerate(ends) if p == 2)
    run, last = [], 1
    for i, p in ends[first:]:
        if last < p <= last + 3:
            run.append((i, p))
            last = p
    # The header and page number print at the TOP of each page, so the pair at line i
    # opens page p. A chapter's first page has no header: the lines from its
    # "CHAPTER n" heading up to the next header belong to the page before that header.
    pages: list[int | None] = [None] * len(lines)
    heads = [k for k, l in enumerate(lines) if re.fullmatch(r"(CHAPTER \d+|ANNEX(URE)? [A-Z]|REFERENCES)", l.strip())]
    ch1 = next(k for k in heads if lines[k].strip() == "CHAPTER 1")
    marks = [(i - 1, p) for i, p in run]           # first line of each page
    prev_start = ch1
    for n, (st, p) in enumerate(marks):
        nxt = marks[n + 1][0] if n + 1 < len(marks) else len(lines)
        for k in range(st, nxt):
            pages[k] = p
        # a chapter heading inside this page's span opens the page just before the next
        # header (chapters start on odd pages, so a blank page may sit in between)
        for h in heads:
            if st < h < nxt and h > ch1:
                np_ = marks[n + 1][1] - 1 if n + 1 < len(marks) else p + 1
                for k in range(h, nxt):
                    pages[k] = np_
    for k in range(ch1, marks[0][0]):
        pages[k] = marks[0][1] - 1
    return pages


LABEL = re.compile(r"(Figure|Table)\s+([1-6A-Z]\.\d{1,2})\s*:|\(([1-6]\.\d{1,2}(?:\.\d{1,2})?)\)\s*$")


def labels(lines, pages):
    out = {}
    for i, l in enumerate(lines):
        for m in LABEL.finditer(l.rstrip()):
            if m.group(1):
                key = f"{'Fig' if m.group(1) == 'Figure' else 'Table'} {m.group(2)}"
            else:
                key = f"Eq {m.group(3)}"
            out.setdefault(key, {"page": pages[i], "line": i + 1, "text": l.strip()[:120]})
    return out


def main():
    p = Path(sys.argv[1])
    lines = p.read_text(errors="replace").splitlines()
    pages = page_map(lines)
    idx = labels(lines, pages)
    if "--json" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--json") + 1])
        out.write_text(json.dumps({"pages": pages, "labels": idx}, indent=1))
    if "--find" in sys.argv:
        k = sys.argv[sys.argv.index("--find") + 1]
        print(k, idx.get(k))
    if "--json" not in sys.argv and "--find" not in sys.argv:
        for k, v in idx.items():
            print(f"{k:12s} p.{v['page']}  line {v['line']}")


if __name__ == "__main__":
    main()
