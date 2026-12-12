# Style Rules (generic starter set)

Replace or extend these rules with your own style guide. Keep the rule IDs stable so reports stay comparable across runs.

Severity: **error** = must fix before review; **warning** = should fix; **suggestion** = optional improvement.

## Terminology

| ID | Severity | Rule | Example |
|----|----------|------|---------|
| T1 | error | Use the product name exactly as defined in the glossary (see T1 glossary below). | "PM1200" not "PM-1200" or "pm1200" |
| T2 | warning | Use one term per concept. Do not alternate between synonyms such as "delete" and "remove" for the same action. | Pick "delete" and use it throughout |
| T3 | warning | Spell out an acronym on its first use in the body text, then use the short form. Headings and titles do not count as a first use; if an acronym appears in a heading before the body, flag it once as "needs review" on the heading line. Acronyms in code, file names, and UI labels are exempt. | "application programming interface (API)" |
| T4 | suggestion | Avoid the word "simply", "just", or "easily" when describing steps. | "Select Save" not "Simply select Save" |

T1 glossary (fill in for your product): `Product name = PM1200`

## Voice and tone

| ID | Severity | Rule | Audience-dependent |
|----|----------|------|--------------------|
| V1 | warning | Use second person ("you") for instructions. Do not use "the user" or "we" in task steps. | No |
| V2 | warning | Use active voice in procedural steps. | No |
| V3 | suggestion | Keep sentences under 25 words where possible. | Yes |
| V4 | suggestion | Avoid unexplained internal jargon. Define terms on first use. | Yes |

## Formatting

| ID | Severity | Rule |
|----|----------|------|
| F1 | error | Use sentence case for headings. |
| F2 | error | Each procedure is a numbered list, with one action per step. |
| F3 | warning | Start every step with an imperative verb. |
| F4 | warning | Put UI labels in bold. |
| F5 | warning | Put code, commands, file names, and parameters in code format. |
| F6 | suggestion | Keep headings under 8 words. |

## Code blocks

| ID | Severity | Rule |
|----|----------|------|
| C1 | warning | Every code block declares a language. |
| C2 | warning | Code examples must not contain real credentials, tokens, or internal URLs. Use placeholders such as `<your-api-key>`. |
