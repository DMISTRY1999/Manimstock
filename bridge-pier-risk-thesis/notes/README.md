# Lecture notes (bridge pier thesis)

Written notes that go with each chapter video, so you can read the lecture as well as watch it.

| Chapter | Notes | Thesis pages |
|---|---|---|
| 1 Introduction | [Ch01.md](Ch01.md) | 1–10 |
| 2 Literature review | [Ch02.md](Ch02.md) | 11–80 |
| 3 Damage identification | [Ch03.md](Ch03.md) | 81–128 |
| 4 Risk evaluation | [Ch04.md](Ch04.md) | 129–172 |
| 5 Uniform risk-based design | [Ch05.md](Ch05.md) | 173–208 |
| 6 Summary and conclusions | [Ch06.md](Ch06.md) | 209–214 |

## How the citations work

Every equation, figure, table and key claim carries a citation such as
**(Chandra 2025, Eq. 3.12, p. 87)**: the thesis's own equation, figure or table number, and the
**printed thesis page** it appears on. Chapter 1 starts on printed page 1. These are not PDF page
counts.

The page numbers were found with `tools/thesis_index.py`, which reads the page headers in the
thesis text and was checked against the thesis's table of contents (112 section headings matched
exactly). To look one up yourself:

```bash
python tools/thesis_index.py path/to/thesis.txt --find "Eq 3.1"
python tools/thesis_index.py path/to/thesis.txt --find "Figure 1.4"
```

Paragraphs marked **Added explanation** go beyond the thesis (standard textbook background, or the
illustrative numbers used in the video). They are there to help you follow the argument and are not
claims made by the thesis author. A textbook is cited with a page only where the page is certain.

Each note ends with a reference list. Quotes from the thesis are kept short; everything else is
written in our own words.
