# Project Charter: Automated Pre-Review for Technical Drafts

**Track:** 2 — Document Intelligence Platform
**Flow:** Automated pre-review (style, completeness, readiness)

## Problem statement

Technical writers spend review cycles catching avoidable issues in first drafts: inconsistent terminology, passive or unclear steps, missing prerequisites, and procedures with no way to confirm success. These issues are mechanical, but they are found late, by editors, which slows every draft down.

## Users

- Technical writers who need a fast self-check before sending a draft to editorial review.
- Editors who want drafts to arrive with the basic issues already listed.

## Inputs

- One draft document in Markdown, for example a how-to on exporting content from a fictional product.
- Optional: a style rules file. The default is a generic starter set.

Sample inputs are synthetic and generic. No internal names, URLs, or real content.

## Expected output

A readiness report with:
- a verdict: Not ready, Ready with fixes, or Ready for review
- a combined score from a style check and a completeness check
- a reviewer checklist with line references and the action needed

## What is automated

- Terminology, formatting, and code-block rules that can be checked by pattern (e.g., banned words, fence languages, sentence-case headings).
- Presence checks for common procedure elements (prerequisites, numbered steps, success confirmation, troubleshooting).
- Scoring and verdict, using fixed rules.

## What still needs human review

- Judgment rules, such as whether a heading acronym is acceptable or whether the audience is clear.
- Technical accuracy of the content. The tool does not check whether the steps work.
- Final editorial decisions.

## Exclusions

- Rewriting or fixing the draft. The tool reports; it does not edit.
- Checking technical accuracy or running the procedures.
- Other document types (API references, concept pages) beyond the starter requirements.
- Cross-track features such as format conversion or rebranding.
- A full platform. This is one flow.

## Success criteria

1. Runs end to end on at least two synthetic samples, with no manual edits to the tool's output.
2. Matches the expected verdict on each sample.
3. Every error and warning in the report traces to a rule ID and a line number.
4. A reviewer can reproduce the run from the README in under 10 minutes.
5. The validation notes state honestly what the tool misses.

## Risks and assumptions

- Pattern-based checks miss meaning. A passive sentence the pattern misses will not be flagged.
- Scores are only as good as the rules. The starter rules are generic and need tuning against a real style guide.
- The demo must use synthetic data only, since videos are published publicly.
