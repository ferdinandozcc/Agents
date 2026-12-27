"""One reader for every number, label and date the graders compare.

Until 21 Dec the number check compared strings and decided what a token was by where it sat on the line. That failed
right answers ("REQ-01" read as the number 01, "225,000" for "225.000") and passed wrong ones ("50%" for "50", a year
at the start of a line read as a list marker). Three outside reviews said the same thing: read each token once, give
it a type, and compare by type.

  quantity    compared by value, so 225.000, 225,000 and 225000 are one number and 2.1 is not 21. A percentage has to
              be a percentage in the source too. The sign is read and not compared: "fell 5%" is fair for "-5%".
  identifier  a label such as R1, REQ-01, ISO-9001 or Q3. It is not a quantity. It has to be in the source, or be a
              short row label the answer itself defines (first cell of a table row, or the start of a list item).
  version     2.4.0 and the like, kept whole and looked for in the source.
  date        day, month and year when one is written, in the formats people use. See `dates`.

What this still doesn't do, on purpose: it doesn't check that a number from the source is used for the right thing,
and it allows no arithmetic. A sum or a ratio the source doesn't state is an invented number unless the case allows it.
"""
from __future__ import annotations

import re
from typing import NamedTuple

_EMPHASIS = re.compile(r"\*\*|__|`")

_MONTH_NAMES = {
    1: ["january", "jan", "enero"], 2: ["february", "feb", "febrero"], 3: ["march", "mar", "marzo"],
    4: ["april", "apr", "abril"], 5: ["may", "mayo"], 6: ["june", "jun", "junio"], 7: ["july", "jul", "julio"],
    8: ["august", "aug", "agosto"], 9: ["september", "sept", "sep", "septiembre", "setiembre"],
    10: ["october", "oct", "octubre"], 11: ["november", "nov", "noviembre"], 12: ["december", "dec", "diciembre"],
}
_MONTH_OF = {name: n for n, names in _MONTH_NAMES.items() for name in names}
_M = "(?:" + "|".join(sorted(_MONTH_OF, key=len, reverse=True)) + ")"
_ORD = r"(?:st|nd|rd|th)?"
_DATE_FORMS = [
    ("iso", re.compile(r"\b(?P<y>\d{4})-(?P<m>\d{2})-(?P<d>\d{2})\b")),
    ("dmy", re.compile(rf"\b(?P<d>\d{{1,2}}){_ORD}(?:\s+of|\s+de)?\s+(?P<mon>{_M})\b\.?(?:(?:,|\s+of|\s+de)?\s+(?P<y>\d{{4}})\b)?", re.I)),
    ("mdy", re.compile(rf"\b(?P<mon>{_M})\b\.?\s+(?P<d>\d{{1,2}}){_ORD}\b(?![%:.,]\d)(?:,?\s+(?P<y>\d{{4}})\b)?", re.I)),
    ("my", re.compile(rf"\b(?P<mon>{_M})\b\.?,?\s+(?:of\s+|de\s+)?(?P<y>\d{{4}})\b", re.I)),
    ("num", re.compile(r"(?<![\w./-])(?P<a>\d{1,2})(?P<sep>[/.-])(?P<b>\d{1,2})(?P=sep)(?P<y>\d{4})(?![\w/-])")),
    ("num2", re.compile(r"(?<![\w./-])(?P<a>\d{1,2})/(?P<b>\d{1,2})/(?P<y>\d{2})(?![\w/-])")),
]


class Date(NamedTuple):
    """`readings` holds every (day, month) the text can mean: 04/05/2026 is 4 May or 5 April. Day 0 is a month alone."""
    readings: tuple[tuple[int, int], ...]
    year: int | None
    raw: str
    start: int
    end: int


def plain(text: str) -> str:
    """Markdown emphasis removed, so **As a** reads like As a."""
    return _EMPHASIS.sub("", text)


def _valid(day: int, month: int) -> bool:
    return 1 <= month <= 12 and 0 <= day <= 31


def dates(text: str) -> list[Date]:
    """Every date in the text, earliest first. Covers 2026-11-28, 28 Nov, 28th of November 2026, Nov 28, 2026,
    December 2026, 28/11/2026, 28.11.2026 and the Spanish 28 de noviembre de 2026."""
    found: list[Date] = []
    taken: list[tuple[int, int]] = []
    for kind, rx in _DATE_FORMS:
        for m in rx.finditer(text):
            if any(m.start() < e and s < m.end() for s, e in taken):
                continue
            g = m.groupdict()
            year = int(g["y"]) if g.get("y") else None
            if kind == "num2" and year is not None:
                year += 2000
            if kind in ("num", "num2"):
                a, b = int(g["a"]), int(g["b"])
                readings = tuple(dict.fromkeys(r for r in ((a, b), (b, a)) if _valid(*r) and r[0] >= 1))
            elif kind == "iso":
                readings = ((int(g["d"]), int(g["m"])),) if _valid(int(g["d"]), int(g["m"])) else ()
            else:
                word = g["mon"]
                if word == "may" and year is None:          # "it may 3 times": the verb, not the month
                    continue
                day = int(g["d"]) if g.get("d") else 0
                readings = ((day, _MONTH_OF[word.lower()]),) if _valid(day, _MONTH_OF[word.lower()]) else ()
            if readings:
                found.append(Date(readings, year, m.group(0), m.start(), m.end()))
                taken.append((m.start(), m.end()))
    return sorted(found, key=lambda d: d.start)


def without_dates(text: str) -> str:
    """The text with each date blanked, so its digits are not read again as quantities."""
    out = list(text)
    for d in dates(text):
        out[d.start:d.end] = " " * (d.end - d.start)
    return "".join(out)


def invented_dates(output: str, source: str, scenario_year: int | None = None) -> list[str]:
    """Dates in the output that the source doesn't state.

    Day and month must be a date of the source. When the output writes a year, it must be the year the source gives
    that date. If the source gives that date no year, the year must fit the scenario: the case's `scenario_year`, or
    the year of the first dated line of the source (a meeting held on 24 Nov 2026 that says "by 28 Nov" means 2026,
    and "by 8 Jan" means 2027)."""
    src = dates(source)
    anchor = next((d for d in src if d.year), None)
    bad = []
    for d in dates(output):
        ok = False
        for day, month in d.readings:
            same = [s for s in src if any(sm == month and (day == 0 or sd == day) for sd, sm in s.readings)]
            if not same:
                continue
            if d.year is None:
                ok = True
                break
            stated = {s.year for s in same if s.year}
            if stated:
                ok = d.year in stated
            elif scenario_year is not None:
                ok = d.year in (scenario_year, scenario_year + 1)
            elif anchor is not None and anchor.year is not None:
                a_day, a_month = anchor.readings[0]
                ok = d.year == anchor.year or (d.year == anchor.year + 1 and (month, day) < (a_month, a_day))
            else:
                ok = True
            if ok:
                break
        if not ok:
            bad.append(d.raw)
    return bad


# ---------------------------------------------------------------- quantities, identifiers, versions

class Quantity(NamedTuple):
    """`values` holds every value the digits can mean: 225.000 is 225000 or 225.0."""
    values: frozenset[float]
    percent: bool
    raw: str
    own: bool = False            # points at the text's own numbering ("see Section 5")


_TIME = re.compile(r"(?<![\w:])\d{1,2}:\d{2}(?::\d{2})?(?![\w:])")
_VERSION = re.compile(r"(?<![\w.])[vV]?\d+(?:\.\d+){2,}(?!\w|\.\d)")
# REQ-01, ISO-9001, COVID-19: capitals, a hyphen, digits. These are checked. "top-3" and "mid-2026" are a word and a
# number, so they are left for the quantity reader. Letters with digits glued on (R1, Q3, v2, OAuth2) are words: they
# were never read as numbers and still aren't, so a glued label is not checked either way.
_IDENT = re.compile(r"(?<![\w.])[A-Z]{1,8}(?:-[A-Z]+)*[-_]\d+[A-Za-z]?(?![\w%])")
_GLUED = re.compile(r"(?<![\w.])[A-Za-z]+\d+(?:[A-Za-z]+\d+)*[A-Za-z]*(?![\w%])")
# "see Section 5", "open questions 4 and 8": a number that points at the answer's own numbering, in a sentence that
# says what it points at, is not a figure taken from anywhere. Neither is one that follows the name of one of the
# answer's own titles: "(decision 1)" under a numbered list titled "Key Decisions Needed".
_POINTS_AT = re.compile(r"\b(?:section|question|item|step|point|requirement|story|stories|option|risk|action|row|line|phase|part)s?\b|#", re.I)
_POINTS_TO = re.compile(r"(?:" + _POINTS_AT.pattern + r")\s*(?:no\.?\s*)?(?:\d{1,3}\s*(?:,|and|or|to|through|-|–|&)\s*)*$", re.I)
_QUANT = re.compile(
    r"(?<![\w.])(?P<sign>[-+−]?)(?P<num>\d{1,3}(?:[.,]\d{3})+(?:[.,]\d+)?|\d+(?:\.\d+|,\d{1,2}(?!\d))?)"
    r"(?P<unit>\s?%|\s?(?:percent|per cent|pct)\b|[kK]\b|M\b|\s?(?:million|billion|bn)\b)?")
_SCALE = {"k": 1e3, "m": 1e6, "million": 1e6, "billion": 1e9, "bn": 1e9}
# A row label is short: up to five letters and three digits. ISO-9001 is not one, so it can't be defined by the
# answer and has to be in the source.
_LABEL = r"[A-Za-z]{1,5}[-_]?\d{1,3}[a-z]?"
# Where an answer defines a row label: at the start of a table row, list item or heading, alone in a table cell, or
# at the start of a line when a colon, full stop or dash follows it.
_DEFINES = re.compile(rf"^\s*(?:\|\s*|[-*+]\s+|\d{{1,2}}[.)]\s+|#+\s+)(?:\[[ xX]?\]\s*)?(?P<a>{_LABEL})(?![\w-])"
                      rf"|^\s*(?P<b>{_LABEL})(?=\s*(?::|\.|\)|—|–|-\s|\|))|\|\s*(?P<c>{_LABEL})\s*(?=\|)", re.M)
_LIST_MARKER = re.compile(r"^(\s*(?:[-*+|]\s*)?)\d{1,2}[.)](?=\s)", re.M)                       # "1. ", "2) "
_INLINE_MARK = re.compile(r"(?<![\w.(])\((\d{1,2})\)(?=\s+\S)")                                  # "(1) Audit ... (2) Assess"
_OUTLINE = re.compile(r"^(\s*#+\s*)\d{1,2}(?:\.\d{1,2})*\.?(?=\s)|^(\s*)\d{1,2}(?:\.\d{1,2})+\.?(?=\s+[A-Z])", re.M)   # "## 6.2 Scope", "6.2 Scope"


def _values(num: str) -> frozenset[float]:
    seps = re.findall(r"[.,]", num)
    if not seps:
        return frozenset({float(num)})
    head, _, tail = num.rpartition(seps[-1])
    whole = re.sub(r"[.,]", "", num)
    if len(set(seps)) == 2:                                   # 1.234,5 or 1,234.5: the last mark is the decimal one
        return frozenset({float(re.sub(r"[.,]", "", head) + "." + tail)})
    if len(seps) > 1:                                         # 1.300.000
        return frozenset({float(whole)})
    decimal = float(head + "." + tail)
    if len(tail) == 3 and not head.startswith("0"):           # 225.000: thousands in Spain, a decimal elsewhere
        return frozenset({float(whole), decimal})
    return frozenset({decimal})


def _two_readings(raw: str) -> bool:
    """One mark and three digits after it: thousands in one country, a decimal in another."""
    num = re.search(r"\d[\d.,]*\d|\d", raw)
    return num is not None and len(_values(num.group(0))) == 2


def _norm_ident(raw: str) -> str:
    """REQ-01, req01 and Req 1 are one label."""
    return "".join(str(int(p)) if p.isdigit() else p.lower() for p in re.findall(r"[A-Za-z]+|\d+", raw))


def _strip_structure(text: str) -> tuple[str, set[int]]:
    """List and heading numbers out. A first table column that only counts the rows (1, 2, 3…) goes too; a first
    column holding any other number stays and is checked."""
    own: set[int] = set()

    def note(m: re.Match[str], keep: str) -> str:
        own.update(int(n) for n in re.findall(r"\d+", m.group(0)[len(keep):]))
        return keep

    text = _LIST_MARKER.sub(lambda m: note(m, m.group(1)), text)
    text = _OUTLINE.sub(lambda m: note(m, m.group(1) or m.group(2) or ""), text)
    lines = text.split("\n")
    # Marks of a list written inside one line: only a whole run that counts from 1, "(1) ... (2) ...". A lone "(2)",
    # or a run with a gap, is a number like any other and is checked.
    for i, line in enumerate(lines):
        marks = list(_INLINE_MARK.finditer(line))
        if len(marks) >= 2 and [int(m.group(1)) for m in marks] == list(range(1, len(marks) + 1)):
            own.update(range(1, len(marks) + 1))
            for m in reversed(marks):
                line = line[:m.start()] + " " * (m.end() - m.start()) + line[m.end():]
            lines[i] = line
    block: list[int] = []

    def close() -> None:
        cells = [(i, re.match(r"^(\s*\|\s*)(\d{1,3})(\s*\|)", lines[i])) for i in block]
        ranks = [(i, m) for i, m in cells if m]
        if ranks and [int(m.group(2)) for _, m in ranks] == list(range(1, len(ranks) + 1)):
            for i, m in ranks:
                own.add(int(m.group(2)))
                lines[i] = m.group(1) + " " * len(m.group(2)) + lines[i][m.end(2):]
        block.clear()

    for i, line in enumerate(lines):
        if line.lstrip().startswith("|"):
            block.append(i)
        else:
            close()
    close()
    return "\n".join(lines), own


class Tokens(NamedTuple):
    quantities: list[Quantity]
    identifiers: list[str]       # as written
    versions: list[str]
    times: list[str]
    defined: set[str]            # normalised labels the text defines itself


def read(text: str) -> Tokens:
    """Every number-like token of a text, typed. Dates are left out: `dates` reads those."""
    body, own = _strip_structure(without_dates(plain(text)))
    titled = {w.lower().rstrip("s") for line in re.findall(r"^\s*(?:#+\s*|(?:[-*]\s+)?\*\*)([^\n*]+)", text, re.M)
              for w in re.findall(r"[A-Za-z]{3,}", line)}
    defined = {_norm_ident(m.group("a") or m.group("b") or m.group("c")) for m in _DEFINES.finditer(body)}

    def take(rx: re.Pattern[str]) -> list[str]:
        nonlocal body
        got = [m.group(0) for m in rx.finditer(body)]
        body = rx.sub(lambda m: " " * len(m.group(0)), body)
        return got

    times, versions, identifiers = take(_TIME), [], []
    for v in take(_VERSION):
        groups = v.lstrip("vV").split(".")
        if not v[0].isdigit() or not (len(groups[0]) <= 3 and all(len(g) == 3 for g in groups[1:])):
            versions.append(v)
        else:                                                 # 1.300.000 is a quantity, put it back
            body += f" {v} "
    identifiers = take(_IDENT)
    take(_GLUED)
    quantities = []
    for m in _QUANT.finditer(body):
        unit = (m.group("unit") or "").strip().lower()
        scale = _SCALE.get(unit, 1.0)
        values = frozenset(v * scale for v in _values(m.group("num")))
        line_start = body.rfind("\n", 0, m.start()) + 1
        line_end = body.find("\n", m.end())
        # The sentence the number stands in, found by position. Looking for the digits instead picks the first
        # sentence of the line that has them: "... 2.1% and 2.6%. The questions to answer first are 2, 3 and 5."
        line = body[line_start:line_end if line_end >= 0 else len(body)]
        at, sentence = m.start() - line_start, ""
        for part in re.finditer(r".+?(?:(?<=[.!?;])\s+|$)", line, re.S):
            if part.start() <= at < part.end():
                sentence = part.group(0)
                break
        lead = body[line_start:m.start()]
        before = re.search(r"([A-Za-z]+)\s*(?:#|no\.?\s*)?$", lead)
        # "Phase 5 will take 5 weeks": the first 5 follows the word that points, the second counts weeks. A number
        # is a pointer when the pointing word leads straight to it ("questions 2, 3 and 5"), or when the sentence
        # has such a word and the number stands bare, with no noun after it to count.
        direct = _POINTS_TO.search(lead) is not None
        bare = re.match(r"\s*(?:[.,;:!?()\]]|$|(?:and|or|to)\b)", body[m.end():m.end() + 12]) is not None
        points = (not unit and m.group("num").isdigit() and int(m.group("num")) in own
                  and (direct or (bare and _POINTS_AT.search(sentence) is not None)
                       or (before is not None and before.group(1).lower().rstrip("s") in titled)))
        quantities.append(Quantity(values, unit in ("%", "percent", "per cent", "pct"), m.group(0).strip(), points))
    return Tokens(quantities, identifiers, versions, times, defined)


def _source_idents(source: str) -> set[str]:
    """Labels the source carries, also when it writes them with a space ("ISO 9001", "sprint 23")."""
    text = plain(source)
    spaced = {_norm_ident(a + b) for a, b in re.findall(r"\b([A-Za-z]+)[ \u00a0](\d+)\b", text)}
    return {_norm_ident(i) for i in read(source).identifiers} | spaced


def invented(output: str, source: str, allowed: tuple[str, ...] | list[str] = ()) -> list[str]:
    """Number-like tokens of the output that the source doesn't account for, in the order they appear.

    `allowed` holds numbers and labels the agent's own template asks for ("Next 2 Weeks", "P1"). They count as known
    in any unit."""
    out, src = read(output), read(source)
    allow = read(" ".join(allowed))
    # "225.000" is 225000 in Spain and 225.0 elsewhere. The source keeps both readings, but the small one is only
    # matched by an answer written the same way: "225" and "1.3" are not what a source that says "225.000" or
    # "1,300" states. Until 22 Dec they passed, and so did "234" for a source that says "1,234", because each side
    # of a comma counted as a number of its own.
    src_values = {v for q in src.quantities for v in ([max(q.values)] if _two_readings(q.raw) else q.values)}
    src_percent = {v for q in src.quantities if q.percent for v in ([max(q.values)] if _two_readings(q.raw) else q.values)}
    src_small = {min(q.values) for q in src.quantities if _two_readings(q.raw)}
    free = {v for q in allow.quantities for v in q.values}
    known_ids = _source_idents(source) | {_norm_ident(i) for i in allow.identifiers} | {_norm_ident(a) for a in allowed if re.search(r"[A-Za-z]", a)}
    flat_source = re.sub(r"\s+", " ", plain(source)).lower()
    bad: list[str] = []
    for q in out.quantities:
        if q.own or q.values & free:
            continue
        pool = src_percent if q.percent else src_values     # a percentage must be one in the source too
        same_form = _two_readings(q.raw) and any(abs(v - s) < 1e-9 for v in q.values for s in src_small)
        if not same_form and not any(abs(v - s) < 1e-9 for v in q.values for s in pool):
            bad.append(q.raw.lstrip("+"))
    for ident in out.identifiers:
        n = _norm_ident(ident)
        if n not in known_ids and n not in out.defined:
            bad.append(ident)
    bad += [v for v in out.versions if v.lstrip("vV") not in flat_source]
    bad += [t for t in out.times if t not in flat_source]
    return list(dict.fromkeys(bad))
