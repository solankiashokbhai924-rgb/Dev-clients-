# -*- coding: utf-8 -*-
"""Build the GTU ME-I Gujarati study guide PDF."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from book import Book, CONTENT_W, MARGIN_L, PAGE_W, MARGIN_R, NAVY, NAVY_D, SAFFRON, GREY_T, INK
from figures import FIGURES, G
import content.unit1 as unit1
import content.front as front
import content.unit2 as unit2
import content.unit3 as unit3
import content.unit4 as unit4
import content.extras as extras

OUT = os.path.join(os.path.dirname(HERE), "output", "GTU_ME1_DI03000161_Gujarati_Guide.pdf")


def build_all(b, toc_data=None, pages=None):
    front.cover(b)
    front.toc(b, toc_data or [])
    front.exam_pattern(b)
    front.papers(b)
    front.master_table(b)
    unit1.build(b)
    unit2.build(b)
    unit3.build(b)
    unit4.build(b)
    extras.numericals(b)
    extras.formulas(b)
    extras.comparisons(b)
    extras.plan(b)
    if pages is not None:
        pages.extend([(t, b.toc_map.get(t)) for t in b.toc_order])


def main(only=None):
    toc_data = []
    prev = None
    b = None
    for _ in range(4):
        b = Book()
        build_all(b, toc_data)
        new = [(t, b.toc_map.get(t, 0)) for t in b.toc_order]
        if new == prev:
            break
        prev = new
        toc_data = new
    b = Book()
    build_all(b, toc_data)
    b.set_title("Manufacturing Engineering-I (DI03000161) — Gujarati Exam Guide")
    b.set_author("GTU ME-I Guide")
    b.set_subject("GTU Diploma Mechanical Semester 3 — Theory ESE 70 + PA 30")
    b.set_creator("gtu-guide build/build_pdf.py")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    b.output(OUT)
    print("pages:", b.page_no())
    print("written:", OUT)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
