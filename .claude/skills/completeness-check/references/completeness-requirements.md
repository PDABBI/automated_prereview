# Completeness Requirements (generic starter set)

Severity: **error** = required element missing; **warning** = element present but underspecified; **suggestion** = optional improvement.

For an underspecified requirement, the finding is always a warning, whatever the listed severity. For a missing requirement, the listed severity applies.

Document types: `how-to` (task-based procedure), `reference` (lookup information), `concept` (explanation), `datasheet` (hardware or product specification).

Inferring the type: a title containing "Data Sheet" or "Datasheet", or electrical characteristics tables, indicates `datasheet`. A numbered procedure indicates `how-to`. A list of commands, methods, or fields indicates `reference`. Otherwise `concept`.

Requirements marked "all" apply to every type.

## All types

| ID | Severity | Requirement |
|----|----------|-------------|
| C-ALL-1 | error | The document has a title that states what it covers. |
| C-ALL-2 | error | The opening paragraph says what the document helps the reader do and addresses the reader. Second person ("you"/"your") in the opening satisfies the audience clause for how-to and concept documents; a datasheet still needs an explicit audience statement (e.g. "for hardware engineers"). |
| C-ALL-3 | suggestion | The document links to related topics or next steps. |

## How-to

| ID | Severity | Requirement |
|----|----------|-------------|
| C-HT-1 | error | A "Before you begin" or prerequisites section lists required accounts, permissions, versions, or prior steps. If there are none, the section says so. |
| C-HT-2 | error | The procedure is a numbered list, and each step names one action. |
| C-HT-3 | warning | Each step that changes state has a stated result, or the document gives a single expected result at the end of the procedure. |
| C-HT-4 | warning | The procedure ends with a way to confirm success. |
| C-HT-5 | warning | Failure handling is described, either in a troubleshooting section or as conditional notes. |
| C-HT-6 | suggestion | A worked example is included for any command or input format that has parameters. |
| C-HT-7 | suggestion | The document states its limitations or what the procedure does not cover. |

## Reference

| ID | Severity | Requirement |
|----|----------|-------------|
| C-RF-1 | error | Every parameter, field, or option is listed with its type or allowed values and whether it is required. |
| C-RF-2 | warning | Each parameter has a description and a default value, or states that none exists. |
| C-RF-3 | warning | At least one example per documented command, method, or endpoint. |
| C-RF-4 | suggestion | Error codes or messages are listed with meaning and a fix. |
| C-RF-5 | error | Figures and tables referenced in the text are included, or marked as not included in this copy. |

## Datasheet

| ID | Severity | Requirement |
|----|----------|-------------|
| C-DS-1 | error | Product name, part numbers, document revision, and release date appear on the document. |
| C-DS-2 | error | A feature summary or overview lists the main subsystems and capabilities. |
| C-DS-3 | error | Ordering information maps each orderable part number to its temperature grade, package, and any revision or availability note. |
| C-DS-4 | error | Absolute maximum ratings are stated, with a warning that exceeding them can permanently damage the device. |
| C-DS-5 | error | Recommended operating conditions state the supply voltage ranges and the operating temperature range (Ta and/or Tj). |
| C-DS-6 | error | Electrical characteristics are in tables with symbol, description, min, typ, max, unit, and condition columns. |
| C-DS-7 | warning | Each electrical value states its test condition, or the condition column shows "—" to mean no condition applies. |
| C-DS-8 | warning | Power-up and reset timing are stated wherever the device has a sequencing or reset requirement. |
| C-DS-9 | warning | Thermal characteristics (junction-to-ambient and/or junction-to-case thermal resistance, maximum Tj) are given for each package. |
| C-DS-10 | error | A pin, ball, or signal description lists each external interface with its pin or ball group and function. |
| C-DS-11 | warning | Package information gives the package type, body size, and ball or lead pitch. |
| C-DS-12 | error | Figures referenced in the text are included, or marked as not included in this copy. A placeholder marker is flagged as needs review, not missing. |
| C-DS-13 | warning | The revision history lists each version with its date and a description of the changes. |
| C-DS-14 | suggestion | The table of contents matches the document's headings. |

## Concept

| ID | Severity | Requirement |
|----|----------|-------------|
| C-CN-1 | error | The document defines each new term on first use, or links to a glossary entry. |
| C-CN-2 | warning | The document explains why the concept matters for the reader's task. |
| C-CN-3 | warning | At least one concrete example illustrates the concept. |
| C-CN-4 | suggestion | A summary or key points section appears at the end. |
