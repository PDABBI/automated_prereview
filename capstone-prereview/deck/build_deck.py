#!/usr/bin/env python3
"""Build the 3-slide Day 8 deck (guidelines section 3). Requires python-pptx.

Usage: python deck/build_deck.py   (run from the capstone-prereview folder)
Output: deck/automated-pre-review.pptx
"""
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "deck" / "automated-pre-review.pptx"

# Placeholders to replace before Day 8.
VIDEO_LINK = "[insert demo video link, 2 minutes or less]"
REPO_LINK = "[insert GitHub repository link]"

SLIDES = [
    {
        "title": "Automated pre-review for technical drafts",
        "bullets": [
            "Problem: first drafts go to editors with avoidable issues (unclear steps, missing prerequisites, no success check).",
            "Who it affects: technical writers before review; editors who receive drafts.",
            "Input: one Markdown how-to draft (synthetic sample).",
            "Output: a readiness verdict, combined score, and a reviewer checklist with line numbers.",
            "Good looks like: fewer editor round-trips, and every issue traced to a rule.",
        ],
    },
    {
        "title": "Demo: draft in, readiness report out",
        "bullets": [
            "Shows the proof-of-concept running on two synthetic samples (before and after the fix).",
            "Demo video: " + VIDEO_LINK,
            "Captions: input draft, then report, with the score change after the fix.",
        ],
    },
    {
        "title": "Workshop learnings applied, and repository",
        "bullets": [
            "Skills: three SKILL.md files (style-review, completeness-check, readiness-report) with trigger descriptions and fixed output formats.",
            "Rules as data: style and completeness rules live in reference files, so they can be edited without changing the procedure.",
            "Validation: prototype checked against hand-derived expected outputs; mismatches reported, not hidden.",
            "Techniques used: " + "[add the workshop techniques covered, e.g. prompts, subagents, MCP]",
            "Repository: " + REPO_LINK,
        ],
    },
]


def build():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    layout = prs.slide_layouts[1]  # title and content
    for spec in SLIDES:
        slide = prs.slides.add_slide(layout)
        slide.shapes.title.text = spec["title"]
        body = slide.placeholders[1].text_frame
        body.clear()
        for i, text in enumerate(spec["bullets"]):
            p = body.paragraphs[0] if i == 0 else body.add_paragraph()
            p.text = text
            p.font.size = Pt(20)
    OUT.parent.mkdir(exist_ok=True)
    prs.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
