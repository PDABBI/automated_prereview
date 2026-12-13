# Validation Notes

Run: `python prototype/validate.py`. Expected values were written from the skill rules before the prototype was run.

## Results

| Sample | Verdict | Style | Completeness | Checks |
|--------|---------|-------|--------------|--------|
| sample-draft-01 | Not ready (match) | 82 (match) | 76 (match) | all match |
| sample-draft-02 | Ready with fixes (match) | 98 (match) | 94 (match) | all match |
| 03-vx500-datasheet (vision processor) | completeness only | — | 57 (match) | all match |
| 04-pm1200-datasheet (power IC) | completeness only | — | 100 (match) | all match |

Every compared field matches on all four samples. They cover both document types (how-to, datasheet) and two different-product datasheets: the VX-500 scores 57 with three completeness errors; the PM1200, a complete datasheet, scores 100 with only its figure placeholder flagged for review. Datasheet expectations assert completeness only, because the style rules are how-to-tuned (see the limitation in the README).

## What worked

- Verdicts matched on all four samples.
- Completeness scores matched on all four samples.
- Sample 02: the style score, both warnings, and the needs-review item on the title's acronym all matched.
- The "PDF in a heading" rule fired on the right line.
- Sample 01: the sentence-case error, passive voice, the unspelled acronym (API), and the missing fence language were all caught.

## What failed

None. All compared fields match on every sample.

## Resolved

1. **F4 (bold UI labels).** The prototype now checks for a UI label after an action verb (click, select, press, tap, choose) that is not in bold. Sample 01 flags "Export" on the opening line, so the style score is 82 and the warning count is 6, matching the expectation.
2. **C-ALL-2 (opening addresses the reader).** The hand run had marked sample 02 "needs review" because the opening uses "you" without an explicit audience statement. The rule was ambiguous. Decision (now in the rules file): for how-to and concept documents, second person satisfies the audience clause, so the prototype's "present" is correct and the expectation was updated. Datasheets still require an explicit audience statement.

## Risks and open questions

- **Pattern checks miss meaning.** Passive voice is detected by a pattern (a form of "to be" followed by a past participle). It can produce false positives on phrases like "is designed to" and miss passives it does not match.
- **Scores depend on rule weights.** The 5/2/0.5 and 10/4/1 deductions are starter values. They have not been calibrated against editor judgments.
- **Four samples are not enough.** Agreement on four documents shows the flow works across both types and two different-product datasheets, not that the rules are reliable. A larger set of real-style drafts would be needed, and they must be anonymized.
- **Hand expectations can be biased.** The expected values were written by the same process that wrote the rules, so they test consistency, not correctness.
