"""
shared/data_block.py
The DATA block that ends an answer, read one way by everything that reads it.

Some agents end their answer with a short block for a program:

    ## DATA
    R1: MEETS
    R2: BLOCKING GAP
    decision: NO-GO

The graders read it to check an answer, and the tender chain reads it to pass one agent's result to the next.
Both use this function, so they can't disagree about what an answer said.
"""
from __future__ import annotations

import re

_TITLE = re.compile(r"^[ \t]*(?:#+[ \t]*)?(?:\*\*)?DATA(?:\*\*)?:?[ \t]*$", re.M | re.I)
_EMPHASIS = re.compile(r"\*+|`+")      # underscores stay: they are part of keys such as quick_win


def read(output: str) -> dict[str, str] | None:
    """The last DATA block of the answer as a dict, or None when there is none.

    One "key: value" per line. A code fence or list dashes around the lines are fine. The block ends at the first
    empty line after its fields, at a title or at a line that isn't a field, so a closing remark
    ("Note: I can save this to a file") is not read as data. A key given twice keeps its first value.
    """
    blocks = list(_TITLE.finditer(output))
    if not blocks:
        return None
    data: dict[str, str] = {}
    for line in output[blocks[-1].end():].splitlines():
        line = _EMPHASIS.sub("", line).strip().lstrip("-+ ").strip()
        if line.startswith("```"):
            if data:
                break                                   # the fence closes
            continue
        if not line:
            if data:
                break                                   # an empty line after the fields ends the block
            continue
        key, colon, value = line.partition(":")
        if line.startswith("#") or not colon or len(key.split()) > 3:
            break                                       # a title or a sentence: the block is over
        data.setdefault(key.strip().lower().replace(" ", "_"), value.strip())
    return data
