"""
product/items.py
What a chain asks a writer for when part of the answer is for readers and part is for tracing: items with fields.

A chain used to ask for one document with the tracing inside it (a label on each note, a citation on each line) and
take the tracing out afterwards. Twice, on a real model, a label reached the file a person was about to approve: once
as "N1:" at the start of a note, once as "(N1)" at its end. Each form was met after it had got through. Three outside
reviews said the same thing: don't take tracing out of reader text, never put it there.

So a writer now returns one JSON object. The text a reader gets is in fields of its own, the ids are in other fields,
and what the writer wants to tell the editor is a list of its own. Code puts the readers' file together from the text
fields alone. This module reads that object and checks a text field. It decides nothing about content.

Plain code, standard library only. It is not an agent and no model reads it.
"""
from __future__ import annotations

import json
import re
from typing import Any

FENCE = re.compile(r"```[ \t]*(?:json)?[ \t]*\n(.*?)\n[ \t]*```", re.S | re.I)
# an id of any kind a chain traces with: FR-1, NFR-02, REQ-3, R-1, US-12, N4, F-ALD-ORDERS. Looked for in reader text
# with nothing assumed about what stands next to it, so "-US-1", "US-1-3" and "(N1)" are all found.
ID = re.compile(r"(?<![A-Za-z0-9])((?:FR|NFR|REQ|US|R|N)[-_]?\d{1,4}|F-[A-Z0-9]+(?:-[A-Z0-9]+)+)(?![A-Za-z0-9])", re.I)
MARKUP = re.compile(r"[*`|]|^[ \t]*(?:#|>|[-+][ \t]|\d+[.)][ \t])", re.M)


def read(answer: str) -> tuple[dict[str, Any] | None, str, str]:
    """(the object, why there is none, what the answer says outside it). The object may stand alone or inside one
    code fence. Text outside it is never used for anything a reader gets; it is handed back so the trace can show it."""
    text = answer.strip()
    fenced = FENCE.findall(text)
    if len(fenced) > 1:
        return None, "the answer has more than one fenced block, and only one object was asked for", ""
    body = fenced[0] if fenced else text
    start, end = body.find("{"), body.rfind("}")
    if start < 0 or end < start:
        return None, "the answer is not the JSON object that was asked for", ""
    try:
        obj = json.loads(body[start:end + 1])
    except ValueError as e:
        return None, f"the answer's JSON can't be read: {e}", ""
    if not isinstance(obj, dict):
        return None, "the answer's JSON is not an object", ""
    outside = (FENCE.sub("", text) if fenced else body[:start] + body[end + 1:]).strip()
    return obj, "", outside


def keys(obj: dict[str, Any], required: tuple[str, ...], optional: tuple[str, ...] = ()) -> str:
    """Why this object's keys are not the ones asked for, or ''. A key nobody asked for is refused, not ignored:
    ignoring it is how text ends up somewhere nobody looks."""
    missing = [k for k in required if k not in obj]
    extra = sorted(k for k in obj if k not in required + optional)
    if missing:
        return f"it lacks {', '.join(missing)}"
    if extra:
        return f"it has fields nobody asked for: {', '.join(extra)}"
    return ""


def strings(value: Any) -> list[str] | None:
    """A list of non-empty strings, or None when it is anything else."""
    if not isinstance(value, list) or not all(isinstance(v, str) and v.strip() for v in value):
        return None
    return [v.strip() for v in value]


def reader_text(value: Any, what: str, *, paragraphs: bool = False) -> tuple[str, str]:
    """(the text, why it can't go to a reader). Reader text is plain words: one paragraph unless more are allowed,
    no Markdown of its own (code lays the file out), and no id of the kinds a chain traces with."""
    if not isinstance(value, str) or not value.strip():
        return "", f"{what} is empty or not text"
    text = value.strip()
    if "\n" in text and not paragraphs:
        return "", f"{what} has more than one line"
    if MARKUP.search(text):
        return "", f"{what} has Markdown or list marks of its own"
    found = ids(text)
    if found:
        return "", f"{what} names internal ids: {', '.join(found)}"
    return text, ""


def ids(text: str) -> list[str]:
    """The internal ids in a text, once each, as written."""
    seen: dict[str, None] = {}
    for m in ID.finditer(text):
        seen.setdefault(m.group(1))
    return list(seen)
