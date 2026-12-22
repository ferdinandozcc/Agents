## Prioritised roadmap (RICE)

| Priority | Item | Score | Rationale | Quarter |
|---|---|---|---|---|
| 1 | Saved carts | 1600 | It has the highest score by a wide margin. Reach is broad (2000), impact is solid, confidence is 80% and effort is only 2 person-months. | Next quarter |
| 2 | AI search | 450 | It has the largest reach (5000) and top impact, but confidence is 30% and effort is 10 person-months. The score depends on a shaky estimate. | Next quarter: discovery or prototype only. Build decision later. |
| 3 | Bulk import | 400 | It is the cheapest item (1 person-month), but impact is low (1) and confidence is 50%. It's a cheap add-on if there is spare capacity. | Next quarter, if capacity allows |
| 4 | SSO login | 270 | Impact is high (3) and confidence is 90%, but reach is small (500) and effort is 5 person-months. | Next quarter or the one after, depending on capacity and commitments |

## Reasoning

- **Saved carts is the clear first pick.** It scores about 3.5 times the next item. It combines good reach, good impact and high confidence at low cost.
- **AI search ranks second, but I wouldn't commit to it as scored.** Its score is 5000 × 3 × 0.3 ÷ 10. If confidence rose to 60%, the score would double to 900. If it fell further, the score would drop below Bulk import. Spend a small slice of the quarter on evidence first, such as search-failure data, a prototype or user tests. Then re-score it.
- **Bulk import and AI search are close (400 vs 450).** Bulk import needs one-tenth of the effort, so it's the better use of leftover capacity. Its 50% confidence is also worth a quick check.
- **SSO login ranks last on RICE, but it's the most certain estimate.** Its score is low mainly because reach is small. RICE doesn't capture things like enterprise deals that need SSO or security requirements. If either applies, that could justify moving it up. I haven't assumed either, so tell me if they apply.
- **Capacity:** the four items total 18 person-months. I don't know your team's capacity. Saved carts, Bulk import and SSO come to 8 person-months, and AI search discovery would be on top of that.

## Categories

- **Quick wins:** Saved carts (high impact, 2 person-months). Bulk import is cheap but low impact, so it's a minor win.
- **Big bets:** AI search (impact 3, effort 10). It needs more confidence before you commit. SSO login is a smaller, safer bet because its confidence is 90%.
- **Traps:** None at the moment. AI search becomes a trap if discovery doesn't raise confidence, because it would cost 10 person-months on a speculative payoff.

## DATA
ranked: Saved carts; AI search; Bulk import; SSO login
scores: Saved carts 1600; AI search 450; Bulk import 400; SSO login 270
quick_win: Saved carts
needs_confidence: AI search