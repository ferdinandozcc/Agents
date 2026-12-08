# 3. Graders are code, not a second model

**Status:** accepted · **Date:** 2026-11-29

## Context
The failure that matters most in reporting agents is a confident number or date that isn't in the input. A model judging another model's output can miss the same thing for the same reason, and its verdict changes between runs.

## Decision
Graders in `evals/graders.py` are plain Python: every number and date in the output must appear in the input, RICE and risk scores are recomputed, required items are matched. Two of these checks are critical: any invented number or date fails the gate regardless of the overall pass rate (90%).

## Consequences
- Deterministic: the same output always gets the same grade, so a regression is a real regression.
- Cheap to run on every pull request.
- Some qualities (tone, clarity) can't be checked this way. If a model judge is added for those, it should be a different model from the one under test and never decide numbers or dates.
