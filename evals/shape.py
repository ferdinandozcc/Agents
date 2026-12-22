"""One reader for the shape of an answer: its titles, sections, tables, list items and code fences.

Every grader used to find these for itself, and five of the six grader faults of 21 and 22 December were a right
answer read badly: a section taken from the wrong title, a bold "Owner" not seen as a table title, a list read past
its end. They are read here, once, and tests/test_shape.py checks the reading itself against answers written out by
hand, apart from any grader.

`problems()` lists what the reader could not make sense of (a table row with the wrong number of cells, a code fence
never closed, a table whose title row is missing). A grader can't tell those from a wrong answer, so the run summary
and the replay verdicts show them next to the checks.
"""
from __future__ import annotations

import re

from evals.tokens import plain as _plain

LEAD = re.compile(r"^[\W\d_]+")     # what stands before a title's first letter: "3. ", "⚠ ". "Ámbito" keeps its Á


def titles(lines):
    """(line, level, title, rest of the line, ends a section) for each title. Headings have their own level. A line
    in bold on its own is a title below every heading, unless it is in capitals: "**NO-GO**" under Decision and
    "**YES**" under Ready to justify are answers. A bold label with its answer beside it ("**Decisions:** release
    moved to 2 Dec") opens a section and doesn't end the one it sits in."""
    found = []
    fenced = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):      # a "# comment" in a code block is not a title
            fenced = not fenced
            continue
        if fenced:
            continue
        m = re.match(r"\s*(#+)\s*(.*?)\s*$", line)
        if m:
            found.append((i, len(m.group(1)), _plain(m.group(2)), "", True))
            continue
        m = re.match(r"\s*(?:[-*]\s+)?\*\*([^*\n]+)\*\*(.*)$", line)
        if m:
            alone = m.group(2).strip() in ("", ":")
            if not alone or re.search(r"[a-z]", m.group(1)):
                found.append((i, 7, m.group(1), m.group(2), alone))
    return found


def section(text, *wanted, skip=None):
    """The text under the first of these titles that the answer has, up to the next title of its level or above.

    A title that starts with the wanted words wins ("## 4. Action items (15 min)"). Failing that, one that has them
    anywhere does ("## Proposed action items"), unless it matches `skip` ("## Review of previous actions")."""
    lines = text.splitlines()
    heads = titles(lines)

    def body(k, after_title):
        i, level, _, rest, _ = heads[k]
        end = next((j for j, lv, _, _, ends in heads[k + 1:] if ends and lv <= level), len(lines))
        return "\n".join([after_title + rest, *lines[i + 1:end]])     # "**Ready to justify? NO**" answers in its title

    # The wanted titles are in order of preference, so each is tried both ways before the next one: an answer with
    # "## Proposed action items" and a closing "## Next steps" is read from its action items. Until 22 Dec a title that
    # started with a later word won over one that had an earlier word inside it.
    for title in wanted:
        for anywhere in (False, True):
            for k, (_, _, name, _, _) in enumerate(heads):
                name = LEAD.sub("", name)
                at = name.lower().find(title.lower())
                if (at == 0 or (anywhere and at > 0)) and not (skip and re.search(skip, name, re.I)):
                    return body(k, re.sub(r"^\w+", "", name[at + len(title):]))   # asked "Decision", found "Decisions"
    return ""


def blocks(text):
    """One thing each: a table row, or a list item or bold line together with the lines under it. An action written
    as "**Action 1: speed up the pipeline**" with "- Owner: Marta" on the next line is one block. Running text is
    not a block, so a paragraph that happens to name a person and a task is not an action."""
    blocks: list[str] = []
    cur: list[str] = []
    opener = None

    def flush():
        if cur:
            blocks.append("\n".join(cur))
            cur.clear()

    for line in text.splitlines():
        if not line.strip() or is_rule(line):
            continue
        item = re.match(r"\s*(?:[-*+] |\d{1,2}[.)] )", line) is not None
        if line.lstrip().startswith("|"):
            flush()
            blocks.append(line)
            opener = None
        elif re.match(r"\s*\*\*[^*\n]+\*\*:?\s*$", line):
            flush()
            cur.append(line)
            opener = "bold"
        elif item and not line[:1].isspace() and opener != "bold":
            flush()
            cur.append(line)
            opener = "item"
        elif cur and (line[:1].isspace() or (item and opener == "bold")):
            cur.append(line)
        else:
            flush()
            opener = None
    flush()
    return blocks


def items(text):
    """Table rows and list items: the lines that carry one thing each."""
    return [l for l in text.splitlines() if re.match(r"\s*(\||[-*+] |\d{1,2}[.)] )", l)]


_PAIRS = {'"': '"', "“": "”", "«": "»", "`": "`"}


def cells(row):
    """The cells of a table row. A pipe inside a quotation or a code span, or written as \\|, is part of its cell:
    a tender can say "precio | plazo". A row whose quotation marks don't pair up is split at every pipe, as before."""
    row = row.strip()
    row = row[1:] if row.startswith("|") else row
    row = row[:-1] if row.endswith("|") and not row.endswith("\\|") else row
    cells: list[str] = []
    cur: list[str] = []
    closing = None
    for k, ch in enumerate(row):
        if closing:
            closing = None if ch == closing else closing
        elif ch in _PAIRS:
            closing = _PAIRS[ch]
        elif ch == "|" and row[k - 1:k] != "\\":
            cells.append("".join(cur))
            cur = []
            continue
        cur.append(ch)
    if closing:
        return [c.strip() for c in row.split("|")]
    return [c.strip() for c in [*cells, "".join(cur)]]


def is_rule(row):
    return set(row.strip()) <= set("|-: ")


def table_cells(section_text, header):
    """Cells of one column in the first markdown table of a section, by header name. The line of dashes under the
    header is skipped when there is one, so a table written without it keeps its first row."""
    rows = [r for r in section_text.splitlines() if r.strip().startswith("|")]
    if not rows:
        return []
    # "Amount (EUR)" is the Amount column. An exact header wins, then one that opens with the word.
    head = [_plain(c).lower() for c in cells(rows[0])]
    want = header.lower()
    i = next((k for k, h in enumerate(head) if h == want), None)
    if i is None:
        i = next((k for k, h in enumerate(head) if re.match(rf"{re.escape(want)}(?![a-z])", h)), None)
    if i is None:
        return []
    return [row[i] for r in rows[1:] if not is_rule(r) for row in [cells(r)] if len(row) > i]


def tables(text):
    """Each table as (line of its first row, rows as lists of cells), the line of dashes left out. A table inside a
    code fence is not a table."""
    found: list[tuple[int, list[list[str]]]] = []
    fenced, start = False, 0
    cur: list[list[str]] | None = None
    for i, line in enumerate([*text.splitlines(), ""]):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        row = not fenced and line.strip().startswith("|")
        if row and cur is None:
            cur, start = [], i
        if row and cur is not None and not is_rule(line):
            cur.append(cells(line))
        if not row and cur is not None:
            found.append((start + 1, cur))
            cur = None
    return found


def problems(text):
    """What the reader could not make sense of, in words a person can check against the answer. Empty when the
    answer's shape was read cleanly. None of these is a verdict on the answer: they say where a check may have read
    it badly, so that a failed check on such an answer is looked at before it is believed."""
    found = []
    lines = text.splitlines()
    fences = [i + 1 for i, line in enumerate(lines) if line.lstrip().startswith("```")]
    if len(fences) % 2:
        found.append(f"a code fence opened on line {fences[-1]} is never closed, so everything after it is read as code")
    fenced = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        first_row = (not fenced and line.strip().startswith("|")
                     and not (i and lines[i - 1].strip().startswith("|")))
        if first_row and not is_rule(line):
            under = lines[i + 1] if i + 1 < len(lines) else ""
            if under.strip().startswith("|") and not is_rule(under):
                found.append(f"the table on line {i + 1} has no line of dashes under its titles, so its first row is read as titles")
    for start, rows in tables(text):
        if not rows:
            continue
        want = len(rows[0])
        for k, row in enumerate(rows[1:], 1):
            if len(row) != want:
                found.append(f"the table on line {start} has {want} titles and a row with {len(row)} cells "
                             f"(row {k}: {' | '.join(row)[:60]})")
    return found
