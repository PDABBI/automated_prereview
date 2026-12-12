---
name: completeness-check
description: Checks a draft document for required content and reports what is missing or underspecified. Covers how-to procedures (prerequisites, numbered steps, expected results, troubleshooting), reference, concept, and hardware or product datasheets (ratings, electrical characteristics, ordering, pin descriptions, thermal data). Use when the user asks whether a document is complete, asks what is missing, or wants a readiness check on content before editorial review.
---

# Completeness Check

Check one draft document against the requirements in `references/completeness-requirements.md` and report what is missing or underspecified. This skill reports only. It never writes the missing content.

It checks structure and presence of content, not whether the content is accurate. Accuracy needs a subject-matter reviewer.

## Inputs

- **Draft:** the document text. Required. If it is missing or under 50 words, stop and ask for it.
- **Document type (optional):** `how-to`, `reference`, `concept`, or `datasheet`. If not given, infer it from the title and structure (see the inference cues in the requirements file), and state the inference in the report.
- **Requirements file (optional):** defaults to `references/completeness-requirements.md`.

## Procedure

1. **Identify the type.** Use the given type, or infer it. Record which requirements apply to that type. Requirements marked "all" apply to every type.
2. **Check each requirement.** For each applicable requirement ID, search the draft for evidence. Record one of:
   - **present:** the content is there and clear
   - **underspecified:** the section exists but is missing a required element, such as a step with no expected result
   - **missing:** no evidence in the draft
3. **Record evidence.** For each finding, give the line number and a short quote (up to 15 words). For missing items, give the nearest heading where the content would belong.
4. **Assign severity** from the requirements file: a missing requirement takes its listed severity (usually **error**), an underspecified requirement is always a **warning**, and a suggestion stays a **suggestion**.
5. **Score.** Start at 100. Subtract 10 per error, 4 per warning, and 1 per suggestion. Floor at 0.
6. **Flag judgment calls.** If whether an element is present depends on context, mark it "needs review" instead of a finding.

## Output format

Return exactly these sections, in this order:

```
## Completeness check: <document title or "Untitled">

**Document type:** <type> (<given | inferred>)
**Score:** <n>/100  |  Errors: <n>  Warnings: <n>  Suggestions: <n>  Needs review: <n>

### Findings
| # | Requirement | Status | Line | Evidence or location | Suggested addition | Severity |
|---|-------------|--------|------|----------------------|--------------------|----------|

### Needs human review
- <requirement ID>: <one-sentence reason>

### Requirements met
<comma-separated requirement IDs marked present>
```

If there are no findings, keep the table with one row reading "No gaps found".

## Constraints

- Do not judge whether the instructions are technically correct.
- Do not write the missing content. Suggest only what kind of content is needed, in one sentence.
- Do not check style or wording. Those belong to `style-review`.
- Do not invent requirements that are not in the requirements file.
- If the draft contains real names, internal system names, or URLs, do not repeat them beyond short quotes. Note once that they appeared.
