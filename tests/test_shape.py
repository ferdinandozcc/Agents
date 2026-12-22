"""The reader of an answer's shape, checked against answers written out by hand, apart from any grader.

Each case below is a piece of an answer of a kind that was once read badly, with what a person reading it sees."""
from evals import shape

RETRO = """# Sprint 14 retrospective

## 1. What went well
- Pairing on the checkout work

## 4. Proposed action items (15 min)

| Action | **Owner** | Due |
|---|---|---|
| Speed up the deploy pipeline | Marta | Sprint 15 |
| Agree a "done \\| not done" rule | *Needs a volunteer* | Sprint 15 |

## Next steps
Share these notes with the team.
"""

BOLD = """**Decision**

**NO-GO**

Two requirements are not met.

**Ready to justify? NO**

**Decisions:** release moved to 2 Dec
- **Risks**
  - the vendor slips again
"""

FENCED = """## Setup
```bash
# install the tools
| not | a | table |
pip install x
```
## Real title
text
"""


def test_titles_are_headings_and_bold_lines_and_never_a_comment_in_code():
    assert [(level, name) for _, level, name, _, _ in shape.titles(RETRO.splitlines())] == [
        (1, "Sprint 14 retrospective"), (2, "1. What went well"), (2, "4. Proposed action items (15 min)"), (2, "Next steps")]
    assert [name for _, _, name, _, _ in shape.titles(FENCED.splitlines())] == ["Setup", "Real title"]


def test_a_bold_line_is_a_title_unless_it_is_an_answer_in_capitals():
    found = {name: (rest.strip(), ends) for _, _, name, rest, ends in shape.titles(BOLD.splitlines())}
    assert "NO-GO" not in found                                    # an answer under Decision, not a new section
    assert found["Decision"] == ("", True)
    assert found["Decisions:"] == ("release moved to 2 Dec", False)   # opens a section, with its answer beside it
    assert found["Ready to justify? NO"] == ("", True) and "Risks" in found


def test_a_section_is_the_text_under_the_title_that_starts_with_the_words():
    actions = shape.section(RETRO, "Action items", "Actions", "Next steps")
    assert "Speed up the deploy pipeline" in actions and "Share these notes" not in actions   # the title that has the words, not the last resort
    assert shape.section(RETRO, "What went well").strip() == "- Pairing on the checkout work"  # numbered titles are found by their words
    assert shape.section(RETRO, "Budget") == ""
    assert "NO-GO" in shape.section(BOLD, "Decision") and "release moved" not in shape.section(BOLD, "Decision").split("Ready")[0]
    assert shape.section(BOLD, "Ready to justify").strip().startswith("? NO")      # the answer sits in the title itself
    assert shape.section("## Review of previous actions\nold\n## Actions\nnew", "Actions", skip="previous").strip() == "new"
    assert shape.section("## Decisions\nShip it.\n## Risks\nNone.", "Decision").strip() == "Ship it."
    assert shape.section("## Ámbito\ntexto\n## Otro\nx", "Ámbito").strip() == "texto"


def test_a_table_is_read_with_bold_titles_and_pipes_inside_quotes():
    (line, rows), = shape.tables(RETRO)
    assert line == 8 and rows[0] == ["Action", "**Owner**", "Due"]
    assert rows[1] == ["Speed up the deploy pipeline", "Marta", "Sprint 15"]
    assert rows[2][0] == 'Agree a "done \\| not done" rule' and len(rows[2]) == 3      # the pipe is inside the cell
    assert shape.table_cells(shape.section(RETRO, "Proposed action items"), "Due") == ["Sprint 15", "Sprint 15"]
    assert shape.table_cells("| Item | Amount (EUR) |\\n|---|---|\\n| Laptop | 9999 |".replace("\\n", "\n"), "Amount") == ["9999"]
    assert shape.tables(FENCED) == []                               # a row of pipes inside a code fence is code


def test_a_block_is_one_item_with_the_lines_that_belong_to_it():
    text = "**Action 1: speed up the pipeline**\n- Owner: Marta\n- Due: Sprint 15\n\nA paragraph that names Pablo and a task.\n\n- Second action\n  owner Pablo\n| A row | Marta |\n"
    blocks = shape.blocks(text)
    assert blocks[0].splitlines() == ["**Action 1: speed up the pipeline**", "- Owner: Marta", "- Due: Sprint 15"]
    assert blocks[1].splitlines() == ["- Second action", "  owner Pablo"] and blocks[2] == "| A row | Marta |"
    assert not any("paragraph" in b for b in blocks)                # running text is not a block
    assert shape.items(text) == ["- Owner: Marta", "- Due: Sprint 15", "- Second action", "| A row | Marta |"]


def test_what_the_reader_cannot_make_sense_of_is_said_and_a_clean_answer_says_nothing():
    for clean in (RETRO, BOLD, FENCED, "", "Just a sentence."):
        assert shape.problems(clean) == [], clean[:30]
    cut = "| Step | Owner | When | Risk |\n|---|---|---|---|\n| Tell the floor | Ana | T-2 | low |\n| **Prepare the floor** | T-2 to T0\n"
    (why,) = shape.problems(cut)
    assert "4 titles and a row with 2 cells" in why and "line 1" in why
    (why,) = shape.problems("Intro\n```python\nprint(1)\n\n## Decision\nGO\n")
    assert "never closed" in why and "line 2" in why
    (why,) = shape.problems("| Item | Amount |\n| Laptop | 900 |\n")
    assert "no line of dashes" in why
    assert shape.problems("```\n| a | b |\n| c |\n```\n") == []     # inside a fence nothing is a table
