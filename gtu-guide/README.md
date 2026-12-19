# GTU Diploma Mechanical · Semester 3 — Manufacturing Engineering-I (DI03000161)
## Gujarati exam guide (2026-27 syllabus)

Final PDF: `output/GTU_ME1_DI03000161_Gujarati_Guide.pdf` (89 pages, A4, print-ready).

### What is inside
| Page | Chapter |
|---|---|
| 1 | Cover |
| 2 | Contents (auto page numbers) |
| 3–4 | Exam pattern, answer framework, 2-month plan, revision method |
| 5 | Verified GTU papers (7 sessions) + how-often-asked chart |
| 6–7 | Master repeat-frequency table (38 topics, TIER 1–3) |
| 8–29 | Unit 1 — Metal Casting (35 questions) |
| 30–51 | Unit 2 — Metal Joining (34 questions) |
| 52–68 | Unit 3 — Metal Forming (26 questions) |
| 69–79 | Unit 4 — Plastic Moulding (16 questions) |
| 80–83 | Bonus 1 — 4 solved numericals, step by step |
| 84–85 | Bonus 2 — all-in-one formula sheet + unit conversions + common mistakes |
| 86–88 | Bonus 3 — 12 GTU comparison tables |
| 89 | Bonus 4 — last-7-days plan + paper strategy |

Every question carries its repeat tags (`[Code: M-23, D-24, M-26]` = March 2023,
December 2024, May 2026) taken only from the verified papers in
`assets/source/GTU_DI03000161_ME1_Syllabus_and_Papers_16Pages.pdf`.
Answers follow the fixed mark-wise frame and each one ends with an exam trick;
all figures are hand-drawable line art with English labels plus a pencil tip.

### Build
```bash
pip3 install --break-system-packages pymupdf fpdf2 uharfbuzz fonttools brotli
cd build
python3 build_pdf.py          # writes ../output/GTU_ME1_DI03000161_Gujarati_Guide.pdf
```
The driver renders the book up to 4 times so the TOC can resolve real page
numbers, then writes the final file and prints the page count.

### Source layout
```
build/book.py            PDF engine: palette, rich text (Gujarati + Latin runs), tables,
                         question banners, tier bars, trick/note boxes, figure frames
build/textutil.py        Gujarati/Latin run splitting, measuring, baseline drawing
build/figures.py         29 labelled line-art figures (FIGURES registry)
build/build_pdf.py       driver + TOC multi-pass loop
build/content/front.py   cover, TOC, exam pattern, papers, master table
build/content/unit1..4.py  the four units, TIER 1 -> TIER 3
build/content/extras.py  numericals, formula sheet, comparison tables, final plan
assets/fonts/            Noto Sans Gujarati (400/700) + Noto Sans (400/700)
assets/source/           the original GTU syllabus + past-paper PDF (16 pages, scanned)
```

### Notes
* Fonts are subset-embedded by fpdf2; `→`, `⇒`, `√`, `≈`, `π`, `ρ`, `θ` are **not**
  in the fonts — use `»`, `લગભગ`, `3.1416/4`, `ઘનતા`, `કોણ` instead (a coverage
  check is documented in the build notes).
* Only six-mark text is auto-measured; tables measure row heights before drawing,
  so nothing overlaps.
