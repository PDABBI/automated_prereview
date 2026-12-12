# Automated Pre-Review for Technical Drafts

A proof-of-concept that checks a how-to draft for style and completeness, then gives a readiness verdict and a reviewer checklist. Track 2: Document Intelligence Platform. See [CHARTER.md](CHARTER.md) for scope.

All sample content is synthetic and generic (a fictional product, "Acme Notes").

## What is here

| Path | Purpose |
|------|---------|
| `CHARTER.md` | Problem, users, inputs, outputs, exclusions, success criteria |
| `/.claude/skills/style-review/` | Skill: checks terminology, voice, formatting, code blocks |
| `/.claude/skills/completeness-check/` | Skill: checks how-to requirements (prerequisites, steps, success check, troubleshooting) |
| `/.claude/skills/readiness-report/` | Skill: combines the two results into a verdict and checklist |
| `prototype/prereview.py` | Runnable prototype: deterministic versions of the rules |
| `prototype/validate.py` | Compares the prototype with hand-derived expected outputs |
| `prototype/test_prereview.py` | Unit tests for the score deductions and verdict boundaries |
| `samples/` | Two synthetic how-to drafts and two datasheets (one with gaps, one complete) for different products |
| `expected/` | Expected results for each sample, written before running the prototype |
| `deck/build_deck.py` | Builds the 3-slide Day 8 deck |

## Setup

Requirements: Python 3.10 or later. The prototype uses only the standard library. The deck needs `python-pptx`.

```powershell
cd capstone-prereview
python prototype/prereview.py samples/sample-draft-02.md
```

To check the prototype against the expected outputs:

```powershell
python prototype/validate.py
```

To run the unit tests (score deductions and verdict boundaries):

```powershell
python prototype/test_prereview.py
```

To build the deck:

```powershell
python -m pip install python-pptx
python deck/build_deck.py
```

## How to review it

1. Run `prototype/prereview.py` on each sample. Each run prints a verdict, two scores, and a checklist with line numbers.
2. Compare the output with `expected/`. Run `validate.py` to see the differences.
3. Read the rule files in `.claude/skills/*/references/` to see what each rule checks.

## How the verdict works

- **Not ready:** any error, or a combined score below 70.
- **Ready with fixes:** no errors, but a warning, or a combined score of 70–89.
- **Ready for review:** no errors or warnings, and a combined score of 90 or above.
- The combined score is the average of the style score and the completeness score.
- "Needs review" items never change the verdict.

## Known limitations

- **Pattern-based.** The prototype uses patterns, not meaning. For example, it can flag a passive voice that is not in a step, or miss one that is written in a way the pattern does not match.
- **Judgment-heavy rules are shallow.** F4 (bold UI labels) is checked only after an action verb (click, select, press, tap, choose); it does not use a UI-label list, so labels in other positions are missed.
- **Judgment items are not scored.** Whether an opening addresses the reader is checked by pattern and may differ from a human reading.
- **No accuracy check.** Neither the prototype nor the skills test whether the steps work.
- **Generic rules.** The rules are a starter set and need tuning against a real style guide.
- **Few samples.** Four samples exercise both document types and an incomplete-versus-complete datasheet pair (different products), not enough to measure reliability.
- **Style rules are how-to-tuned.** On datasheets the style checks (sentence-case headings, spell-out-acronym) over-flag section titles and symbols, so datasheet evaluation relies on the completeness engine (C-DS-1 to C-DS-14). This is why the datasheet expectations assert completeness only.

See [VALIDATION.md](VALIDATION.md) for the full results.

## How the workshop learnings were applied

- **Skills:** each check is a `SKILL.md` with a trigger description, a fixed procedure, and a fixed report format.
- **Rules as data:** style and completeness rules live in reference files, separate from the procedures.
- **Separation of checks:** `readiness-report` only combines results and never re-checks the draft, so each check stays comparable.
- **Validation:** expected outputs were written before the prototype ran, and mismatches are reported rather than tuned away.

## Recommendation

Continue, with the scope limited to this flow. The rule-based prototype is useful for catching the mechanical issues. It should not replace human review, and the rules need a real style guide before the scores mean much.
