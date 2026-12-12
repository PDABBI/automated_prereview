#!/usr/bin/env python3
"""Automated pre-review prototype.

Deterministic versions of the rules in the style-review and completeness-check
skills, combined by the readiness-report verdict rules.

Usage:
    python prototype/prereview.py <draft.md>            # Markdown report
    python prototype/prereview.py <draft.md> --json     # machine-readable summary

Judgment-based rules are not scored. They are listed as "needs review".
Standard library only; no installs needed.
"""
import json
import re
import sys
from pathlib import Path

PRODUCT_TOKENS = {"Acme"}  # capitalised product tokens allowed in headings
STEP_STOPWORDS = {"Then", "The", "You", "A", "An", "It", "This", "Next",
                  "After", "Once", "Your", "Now"}  # not imperative verbs
RESULT_WORDS = re.compile(r"\b(appears|opens|shows|displays|is saved|is set|you see|confirm)\b", re.I)
CONFIRM_WORDS = re.compile(r"\b(to confirm|confirm that|verify|you should see)\b", re.I)
FAILURE_WORDS = re.compile(r"\b(fails?|troubleshoot|error)\b", re.I)
LIMIT_WORDS = re.compile(r"(does not cover|not covered|limitation|out of scope)", re.I)
PASSIVE = re.compile(r"\b(is|are|was|were|be|been|being)\s+\w+(ed|en)\b", re.I)
FILLER = re.compile(r"\b(simply|just|easily)\b", re.I)
# F4: UI label after an action verb; group 1 is the bold marker (** if already bold)
UI_LABEL = re.compile(r"\b(?:click|select|choose|press|tap)\s+(?:the\s+)?(\*{0,2})([A-Z]\w+)")


def parse(text):
    """Split a Markdown draft into rows with a kind and 1-based line number."""
    rows, in_code = [], False
    for no, raw in enumerate(text.splitlines(), 1):
        s = raw.rstrip()
        if s.lstrip().startswith("```"):
            if not in_code:
                in_code = True
                rows.append({"no": no, "kind": "fence", "lang": s.strip()[3:].strip(), "text": s})
            else:
                in_code = False
            continue
        if in_code:
            rows.append({"no": no, "kind": "code", "text": s})
        elif not s.strip():
            continue
        elif s.startswith("#"):
            level = len(s) - len(s.lstrip("#"))
            rows.append({"no": no, "kind": "heading", "level": level, "text": s.lstrip("#").strip()})
        elif re.match(r"^\s*\d+\.\s+", s):
            rows.append({"no": no, "kind": "step", "text": re.sub(r"^\s*\d+\.\s+", "", s)})
        else:
            rows.append({"no": no, "kind": "body", "text": s})
    return rows


def strip_code(text):
    return re.sub(r"`[^`]*`", " ", text)


def finding(skill, rule, severity, line, note):
    return {"skill": skill, "id": rule, "severity": severity, "line": line, "note": note}


def style_checks(rows):
    out = []
    prose = [r for r in rows if r["kind"] in ("heading", "body", "step")]
    for r in prose:
        t = strip_code(r["text"])
        if re.search(r"(?<![@\w.])(AcmeNotes|acme notes)(?![\w@.])", t):
            out.append(finding("style-review", "T1", "error", r["no"], "Product name not in approved form"))
        for m in FILLER.finditer(t):
            out.append(finding("style-review", "T4", "suggestion", r["no"], f"Filler word '{m.group()}'"))
        for m in UI_LABEL.finditer(t):
            if m.group(1) != "**":
                out.append(finding("style-review", "F4", "warning", r["no"],
                                   f"UI label '{m.group(2)}' not in bold"))
    for r in rows:
        if r["kind"] == "heading":
            words = r["text"].split()
            bad = bool(words) and words[0][0].isalpha() and not words[0][0].isupper()
            for w in words[1:]:
                clean = re.sub(r"[^A-Za-z]", "", w)
                if clean and clean[0].isupper() and not clean.isupper() and clean not in PRODUCT_TOKENS:
                    bad = True
            if bad:
                out.append(finding("style-review", "F1", "error", r["no"], "Heading is not sentence case"))
    # T3: first use of each acronym, headings and inline code excluded from body count
    body_text = " ".join(strip_code(r["text"]) for r in rows if r["kind"] in ("body", "step"))
    first_seen = {}
    for r in rows:
        if r["kind"] in ("heading", "body", "step"):
            for m in re.finditer(r"\b[A-Z]{2,6}\b", strip_code(r["text"])):
                first_seen.setdefault(m.group(), (r["kind"], r["no"]))
    for acr, (kind, line) in first_seen.items():
        defined = re.search(rf"[a-z][a-z\s-]*\(\s*{acr}\s*\)", body_text) is not None
        if kind == "heading":
            out.append(finding("style-review", "T3", "needs review", line,
                               f"'{acr}' first appears in a heading"))
        elif not defined:
            out.append(finding("style-review", "T3", "warning", line,
                               f"'{acr}' not spelled out on first use"))
    for r in rows:
        if r["kind"] == "step":
            first = r["text"].split()[0].strip(".,*")
            if first in STEP_STOPWORDS:
                out.append(finding("style-review", "F3", "warning", r["no"],
                                   f"Step starts with '{first}', not an imperative verb"))
            if PASSIVE.search(strip_code(r["text"])):
                out.append(finding("style-review", "V2", "warning", r["no"], "Passive voice in a step"))
        if r["kind"] == "fence" and not r["lang"]:
            out.append(finding("style-review", "C1", "warning", r["no"], "Code block has no language"))
        if r["kind"] == "code" and re.search(r"(api[_-]?key|token|password|secret)\s*[:=]\s*\S{8,}", r["text"], re.I):
            out.append(finding("style-review", "C2", "error", r["no"], "Possible credential in code"))
    return out


def has_result(text):
    sentences = [x for x in re.split(r"(?<=[.!?])\s+", text) if x.strip()]
    return len(sentences) > 1 or bool(RESULT_WORDS.search(text))


def completeness_checks(rows):
    out = []
    headings = [r for r in rows if r["kind"] == "heading"]
    steps = [r for r in rows if r["kind"] == "step"]
    body = [r for r in rows if r["kind"] in ("heading", "body", "step")]
    body_text = " ".join(r["text"] for r in body)
    raw_links = any("](" in r["text"] for r in body)
    code_has_flags = any(r["kind"] == "code" and " --" in r["text"] for r in rows)

    def add(rid, status, severity, line, note):
        out.append({"skill": "completeness-check", "id": rid, "status": status,
                    "severity": severity, "line": line, "note": note})

    add("C-ALL-1", "present" if headings else "missing", "error" if not headings else None,
        None, "Title")
    first_body = next((r for r in rows if r["kind"] == "body"), None)
    if first_body and re.search(r"\b(you|your|for)\b", first_body["text"], re.I):
        add("C-ALL-2", "present", None, first_body["no"], "Opening addresses the reader")
    else:
        add("C-ALL-2", "needs review", "needs review", first_body["no"] if first_body else None,
            "Opening does not address the reader")
    add("C-ALL-3", "present" if raw_links else "missing", None if raw_links else "suggestion",
        None, "Related links")
    has_prereq = any(re.search(r"before you begin|prerequisite", h["text"], re.I) for h in headings)
    add("C-HT-1", "present" if has_prereq else "missing", None if has_prereq else "error",
        None, "Prerequisites section")
    add("C-HT-2", "present" if steps else "missing", None if steps else "error", None, "Numbered steps")
    if steps:
        lacking = [s for s in steps if not has_result(s["text"])]
        if lacking:
            add("C-HT-3", "underspecified", "warning", lacking[0]["no"],
                f"{len(lacking)} step(s) have no stated result")
        else:
            add("C-HT-3", "present", None, None, "Every step has a result")
    confirm = bool(CONFIRM_WORDS.search(body_text))
    add("C-HT-4", "present" if confirm else "missing", None if confirm else "warning",
        None, "Success confirmation")
    fail = bool(FAILURE_WORDS.search(body_text))
    add("C-HT-5", "present" if fail else "missing", None if fail else "warning", None, "Failure handling")
    if code_has_flags:
        add("C-HT-6", "present", None, None, "Command example")
    limits = bool(LIMIT_WORDS.search(body_text))
    add("C-HT-7", "present" if limits else "missing", None if limits else "suggestion",
        None, "Limitations stated")
    return out


def cells(text):
    return [c.strip() for c in text.strip().strip("|").split("|")]


def pipe_tables(rows):
    """Return (header_line, header_cells, [(line, cells), ...]) for each pipe table."""
    out, i = [], 0
    while i < len(rows):
        r = rows[i]
        is_header = (r["kind"] == "body" and r["text"].lstrip().startswith("|") and i + 1 < len(rows)
                     and rows[i + 1]["kind"] == "body" and re.match(r"^\s*\|\s*-", rows[i + 1]["text"]))
        if not is_header:
            i += 1
            continue
        data, j = [], i + 2
        while j < len(rows) and rows[j]["kind"] == "body" and rows[j]["text"].lstrip().startswith("|"):
            data.append((rows[j]["no"], cells(rows[j]["text"])))
            j += 1
        out.append((r["no"], cells(r["text"]), data))
        i = j
    return out


def section_text(rows, heading_pattern):
    """Text of the body rows under the first heading matching the pattern, up to the next peer heading."""
    for idx, r in enumerate(rows):
        if r["kind"] == "heading" and re.search(heading_pattern, r["text"], re.I):
            out = []
            for s in rows[idx + 1:]:
                if s["kind"] == "heading" and s["level"] <= r["level"]:
                    break
                out.append(s["text"])
            return out
    return None


def detect_type(rows):
    title = next((r["text"] for r in rows if r["kind"] == "heading"), "")
    if re.search(r"data ?sheet", title, re.I):
        return "datasheet"
    for _, header, _ in pipe_tables(rows):
        if "Min" in header and "Max" in header:
            return "datasheet"
    return "how-to"


ELECTRICAL_COLS = ["Symbol", "Description", "Min", "Typ", "Max", "Unit", "Condition"]


def datasheet_checks(rows):
    out = []
    headings = [r for r in rows if r["kind"] == "heading"]
    body = [r for r in rows if r["kind"] in ("heading", "body", "step")]
    body_text = " ".join(r["text"] for r in body)
    tables = pipe_tables(rows)

    def add(rid, status, severity, line, note):
        out.append({"skill": "completeness-check", "id": rid, "status": status,
                    "severity": severity, "line": line, "note": note})

    # C-ALL-1: title
    add("C-ALL-1", "present" if headings else "missing", None if headings else "error", None, "Title")

    # C-ALL-2: audience stated before the first level-2 heading (the introduction)
    intro = []
    for r in rows:
        if r["kind"] == "heading" and r["level"] == 2:
            break
        if r["kind"] == "body" and not r["text"].startswith((">", "<!--", "|")):
            intro.append(r)
    audience = re.compile(r"\b(for (hardware|firmware|software|engineers?|developers?|designers?|integrators?"
                          r"|evaluators?|buyers?|customers?|users?)|intended for|designed for|audience)\b", re.I)
    if any(audience.search(r["text"]) for r in intro):
        add("C-ALL-2", "present", None, None, "Audience stated")
    else:
        add("C-ALL-2", "missing", "error", intro[-1]["no"] if intro else None,
            "No statement of who the datasheet is for")

    # C-ALL-3: related links
    links = any("](" in r["text"] for r in body)
    add("C-ALL-3", "present" if links else "missing", None if links else "suggestion", None, "Related links")

    # C-DS-1: product name, part numbers, revision, release date
    has_part = any("Part number" in h for _, h, _ in tables)
    has_rev = re.search(r"Rev(ision)?\.?:?\s*\d", body_text, re.I) is not None
    has_date = re.search(r"\b\d{1,2} [A-Z][a-z]+ \d{4}\b", body_text) is not None
    if has_part and has_rev and has_date:
        add("C-DS-1", "present", None, None, "Product, part numbers, revision, and date")
    else:
        missing = [n for n, ok in [("part numbers", has_part), ("revision", has_rev), ("release date", has_date)] if not ok]
        add("C-DS-1", "missing", "error", None, "Missing: " + ", ".join(missing))

    # C-DS-2: feature summary or overview
    feat = any(re.search(r"introduction|overview|feature", h["text"], re.I) for h in headings) or \
        any(any("Feature" in c for c in h) for _, h, _ in tables)
    add("C-DS-2", "present" if feat else "missing", None if feat else "error", None, "Feature summary")

    # C-DS-3: ordering information
    order_tables = [h for _, h, _ in tables if "Part number" in h]
    if order_tables:
        h = order_tables[0]
        if "Temperature grade" in h and "Package" in h:
            add("C-DS-3", "present", None, None, "Ordering table with grade and package")
        else:
            add("C-DS-3", "underspecified", "warning", None, "Ordering table lacks grade or package column")
    else:
        add("C-DS-3", "missing", "error", None, "No ordering information")

    # C-DS-4: absolute maximum ratings
    amr = re.search(r"absolute maximum", body_text, re.I) is not None
    add("C-DS-4", "present" if amr else "missing", None if amr else "error", None,
        "Absolute maximum ratings")

    # C-DS-5: recommended operating conditions, supply and temperature in the same section
    section = section_text(rows, r"operating (ranges|conditions)")
    if section is None:
        add("C-DS-5", "missing", "error", None, "No operating conditions section")
    elif re.search(r"°C|degrees", " ".join(section)):
        add("C-DS-5", "present", None, None, "Operating section includes temperature")
    else:
        add("C-DS-5", "underspecified", "warning", None,
            "Operating conditions section has supply ranges but no temperature range")

    # C-DS-6: electrical tables with the seven standard columns
    elec = [(no, h, d) for no, h, d in tables if "Min" in h and "Max" in h]
    if not elec:
        add("C-DS-6", "missing", "error", None, "No electrical characteristics tables")
    else:
        bad = [(no, [c for c in ELECTRICAL_COLS if c not in h]) for no, h, _ in elec
               if any(c not in h for c in ELECTRICAL_COLS)]
        if bad:
            add("C-DS-6", "underspecified", "warning", bad[0][0],
                f"Table lacks columns: {', '.join(bad[0][1])}")
        else:
            add("C-DS-6", "present", None, None, "Electrical tables have all standard columns")

    # C-DS-7: every electrical row has a condition cell (— counts as stated)
    empty = []
    for no, h, d in elec:
        if "Condition" not in h:
            continue
        idx = h.index("Condition")
        for line, c in d:
            if len(c) > idx and c[idx] == "":
                empty.append(line)
    if empty:
        add("C-DS-7", "underspecified", "warning", empty[0], f"{len(empty)} row(s) have an empty condition cell")
    elif elec:
        add("C-DS-7", "present", None, None, "Every electrical row states a condition")

    # C-DS-8: power-up and reset timing
    timing = re.search(r"reset|power-up|power-down|sequenc", body_text, re.I) is not None
    add("C-DS-8", "present" if timing else "missing", None if timing else "warning", None,
        "Power-up and reset timing")

    # C-DS-9: thermal characteristics
    thermal = re.search(r"θ|theta|thermal resistance|junction-to-(ambient|case)", body_text, re.I) is not None
    add("C-DS-9", "present" if thermal else "missing", None if thermal else "warning", None,
        "Thermal characteristics")

    # C-DS-10: pin, ball, or signal description
    pins = any(re.search(r"\b(pins?|balls?|signals?)\b", h["text"], re.I) for h in headings) or \
        any(any(re.match(r"(pin|ball|signal)", c, re.I) for c in h) for _, h, _ in tables)
    add("C-DS-10", "present" if pins else "missing", None if pins else "error", None,
        "Pin, ball, or signal description")

    # C-DS-11: package type, body size, and pitch
    pkg = re.search(r"\bBGA\b|\bpackage\b", body_text, re.I) is not None
    dims = re.search(r"\d+\s*x\s*\d+\s*mm", body_text, re.I) is not None
    pitch = re.search(r"pitch", body_text, re.I) is not None
    if pkg and dims and pitch:
        add("C-DS-11", "present", None, None, "Package type, size, and pitch")
    elif pkg or dims:
        add("C-DS-11", "underspecified", "warning", None, "Package information incomplete")
    else:
        add("C-DS-11", "missing", "warning", None, "No package information")

    # C-DS-12: figures. Placeholder markers are needs review, not missing.
    placeholders = [r["no"] for r in rows if "[Graphic:" in r["text"]]
    figure_refs = [r for r in rows if re.search(r"Figure \d+", r["text"])]
    if placeholders:
        add("C-DS-12", "needs review", "needs review", placeholders[0],
            f"{len(placeholders)} figure(s) are placeholders; confirm they are intentionally omitted")
    elif figure_refs:
        add("C-DS-12", "missing", "error", figure_refs[0]["no"], "Figures referenced but not included")
    else:
        add("C-DS-12", "present", None, None, "No figures referenced")

    # C-DS-13: revision history
    rev_table = any("Description" in h and any(x in h for x in ("Release date", "Date")) for _, h, _ in tables)
    add("C-DS-13", "present" if rev_table else "missing", None if rev_table else "warning", None,
        "Revision history")

    # C-DS-14: table of contents matches headings
    toc = next((r for r in rows if re.match(r"^Contents:", r["text"])), None)
    if toc is None:
        add("C-DS-14", "missing", "suggestion", None, "No table of contents")
    else:
        toc_ids = set(re.findall(r"(\d+(?:\.\d+)*) [A-Z]", toc["text"]))
        heading_ids = set()
        for h in headings:
            m = re.match(r"(\d+(?:\.\d+)*) ", h["text"])
            if m:
                heading_ids.add(m.group(1))
        missing_ids = sorted(heading_ids - toc_ids, key=lambda x: [int(p) for p in x.split(".")])
        if missing_ids:
            add("C-DS-14", "underspecified", "warning", toc["no"],
                f"Contents omits {len(missing_ids)} heading(s): {', '.join(missing_ids)}")
        else:
            add("C-DS-14", "present", None, None, "Contents matches headings")
    return out


def score(findings, deductions):
    s = 100.0
    for f in findings:
        sev = f["severity"]
        if sev in deductions:
            s -= deductions[sev]
    return max(0.0, s)


def verdict(style_score, comp_score, all_findings):
    combined = (style_score + comp_score) / 2
    errors = any(f["severity"] == "error" for f in all_findings)
    warnings = any(f["severity"] == "warning" for f in all_findings)
    if errors or combined < 70:
        v = "Not ready"
    elif warnings or combined < 90:
        v = "Ready with fixes"
    else:
        v = "Ready for review"
    return v, combined


def run(text):
    rows = parse(text)
    doc_type = detect_type(rows)
    style = style_checks(rows)
    comp = datasheet_checks(rows) if doc_type == "datasheet" else completeness_checks(rows)
    style_score = score(style, {"error": 5, "warning": 2, "suggestion": 0.5})
    comp_score = score(comp, {"error": 10, "warning": 4, "suggestion": 1})
    v, combined = verdict(style_score, comp_score, style + comp)
    def counts(items):
        c = {"error": 0, "warning": 0, "suggestion": 0, "needs review": 0}
        for i in items:
            if i["severity"] in c:
                c[i["severity"]] += 1
        return c
    return {
        "doc_type": doc_type,
        "verdict": v,
        "combined_score": round(combined, 1),
        "style_score": round(style_score, 1),
        "completeness_score": round(comp_score, 1),
        "style_counts": counts(style),
        "completeness_counts": counts(comp),
        "style_findings": style,
        "completeness_findings": comp,
    }


def to_markdown(result, title):
    lines = [f"## Readiness report: {title}", "",
             f"**Verdict:** {result['verdict']}",
             f"**Combined score:** {result['combined_score']}/100 "
             f"(style {result['style_score']}, completeness {result['completeness_score']})", "",
             "### Reviewer checklist"]
    items = [f for f in result["style_findings"] + result["completeness_findings"]
             if f["severity"] in ("error", "warning", "needs review")]
    order = {"error": 0, "warning": 1, "needs review": 2}
    items.sort(key=lambda f: order[f["severity"]])
    for f in items:
        line = f"- [ ] **[{f['severity']}]** {f['skill']} {f['id']}"
        if f.get("line"):
            line += f" line {f['line']}"
        lines.append(f"{line}: {f['note']}")
    if not items:
        lines.append("Nothing to fix before review.")
    return "\n".join(lines) + "\n"


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    path = Path(argv[1])
    result = run(path.read_text(encoding="utf-8"))
    if "--json" in argv:
        print(json.dumps(result, indent=2))
    else:
        print(to_markdown(result, path.stem))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
