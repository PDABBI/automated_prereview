---
name: style-review
description: Reviews a draft technical document against a documentation style guide and reports rule violations with line references and suggested fixes. Use when the user asks to check, review, lint, or pre-review a document for style, terminology, voice, or formatting, or before a draft goes to editorial review.
---

# Style Review

Check one draft document against the rules in `references/style-rules.md` and produce a scored violation report. This skill only reports and suggests. It never rewrites the document.

## Inputs

- **Draft:** the document text (Markdown, plain text, or pasted content). Required.
- **Rules file (optional):** defaults to `references/style-rules.md`. Use another file if the user names one.
- **Audience (optional):** e.g. "end users" or "developers". Affects only the voice rules marked as audience-dependent.

If the draft is missing or under 50 words, stop and ask for the document.

## Procedure

1. **Load the rules.** Read the rules file. Note each rule's ID, severity, and whether it is audience-dependent.
2. **Segment the draft.** Split it into headings, body paragraphs, numbered steps, code blocks, and tables. Skip code blocks for prose rules, but check them for the code-specific rules.
3. **Check each rule.** For every rule, scan the segments it applies to. Record each violation with:
   - rule ID
   - line number (1-based, counting from the draft's first line)
   - the exact offending text (quote up to 15 words)
   - a suggested replacement, or a note if a human decision is needed
4. **Deduplicate.** Report a repeated term once per occurrence, but group identical rule violations in the summary.
5. **Score.** Start at 100. Subtract 5 per error, 2 per warning, and 0.5 per suggestion. Floor at 0. Show the score and the counts.
6. **Mark uncertain findings.** If a rule needs judgment (e.g. "avoid jargon" for the stated audience), mark the finding "needs review" instead of "violation".

## Output format

Always return exactly these sections, in this order:

```
## Style review: <document title or "Untitled">

**Score:** <n>/100  |  Errors: <n>  Warnings: <n>  Suggestions: <n>  Needs review: <n>

### Violations
| # | Rule | Line | Found | Suggested fix | Severity |
|---|------|------|-------|---------------|----------|

### Needs human review
- <rule ID> line <n>: <one-sentence reason>

### Rules passed
<comma-separated rule IDs with no findings>
```

If there are no violations, keep the table with a single row reading "No violations found" and still list the rules passed.

## Constraints

- Do not invent rules that are not in the rules file.
- Do not comment on content accuracy, only on style, terminology, voice, and formatting. Content checks belong to `completeness-check`.
- Do not include any text from outside the draft in the report, such as the rules file's examples, unless it explains a rule.
- Keep quotes short. Never quote more than 15 words from the draft in one finding.
- If the draft contains names of real people, companies, or internal systems, do not repeat them in the output beyond the quoted text. Mention once that they were found.
