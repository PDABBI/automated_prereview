---
name: readiness-report
description: Combines a style review and a completeness check into one readiness verdict for a draft document, with a reviewer checklist of what must be fixed before editorial review. Use when the user asks whether a document is ready for review or publication, wants a pre-review summary, or wants the results of style and completeness checks combined.
---

# Readiness Report

Combine the results of `style-review` and `completeness-check` into one verdict and a reviewer checklist. This skill reads and summarizes results. It does not re-check the draft itself, and it does not rewrite it.

## Inputs

- **Style review result:** the report produced by `style-review`. Required.
- **Completeness check result:** the report produced by `completeness-check`. Required.
- **Draft title (optional):** used in the report heading.

If either input report is missing, stop and ask for it. Do not run the checks from this skill. Each check is run by its own skill so the results stay comparable.

## Procedure

1. **Read both reports.** Collect each finding with its source skill, rule or requirement ID, line number, severity, and status.
2. **Compute the combined score.** Average the two scores, weighted 50/50. Show both component scores too.
3. **Apply the verdict rules, in order:**
   - **Not ready:** any error from either report, or the combined score is below 70.
   - **Ready with fixes:** no errors, but any warning, or the combined score is 70–89.
   - **Ready for review:** no errors or warnings, and the combined score is 90 or above. Suggestions do not block this verdict.
   - Items marked "needs review" never change the verdict. List them for a human decision.
4. **Build the reviewer checklist.** One line per error and per warning, ordered: errors first, then warnings, then needs-review items. Each line names the source skill, the ID, the line, and the action needed, in one sentence.
5. **Note what passed.** List the rule and requirement IDs that passed, so the reviewer can see what was checked.

## Output format

Return exactly these sections, in this order:

```
## Readiness report: <draft title or "Untitled">

**Verdict:** <Not ready | Ready with fixes | Ready for review>
**Combined score:** <n>/100  (style <n>, completeness <n>)

### Reviewer checklist
- [ ] [error] <source> <ID> line <n>: <action needed>
- [ ] [warning] <source> <ID> line <n>: <action needed>
- [ ] [needs review] <source> <ID>: <question for the reviewer>

### Passed
<comma-separated IDs that passed in either check>

### Suggestions (not blocking)
- <source> <ID>: <one-line suggestion>
```

If there are no checklist items, write "Nothing to fix before review." under the checklist heading.

## HTML output (always)

Every readiness report is saved as a standalone HTML file. Produce the content using the sections above, then write it as HTML.

- **Output folder:** `\capstone-prereview\report\`. Create it if it does not exist.
- **File name:** `<draft-file-name-without-extension>-readiness-report.html`, e.g. `03-vx500-datasheet-rev3-readiness-report.html`.
- **Structure:** one self-contained file with inline CSS, no external assets. Use the report sections as `<h2>`/`<h3>` headings, the checklist as `<ul>` with checkbox inputs, and a colored verdict badge (red = Not ready, amber = Ready with fixes, green = Ready for review).
- **Format:** open in chrome browser.
- **Reply:** give the full absolute path of the saved file, then the verdict and combined score.

## Constraints

- Use only the two input reports. Do not add findings of your own.
- Keep the verdict rules exactly as written above. Do not soften a verdict because the score looks high.
- Keep each checklist line to one sentence.
- Do not include draft text in the report beyond short quotes from the input reports.
