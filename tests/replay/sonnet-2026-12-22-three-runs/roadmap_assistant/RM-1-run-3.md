## Prioritised roadmap (RICE, next quarter)

| Priority | Item | Score | Rationale | Quarter |
|---|---|---|---|---|
| 1 | Saved carts | 1600 | It has the highest score by a wide margin. Reach is solid (2000), impact is medium, confidence is 80%, and it takes only 2 person-months. | Next quarter |
| 2 | AI search | 450 | It has the largest reach (5000) and top impact. Confidence is only 30% and effort is 10 person-months, so the score is fragile. | Next quarter: validation only. Commit to the build later. |
| 3 | Bulk import | 400 | It's very cheap (1 person-month), but impact is low and confidence is 50%. It's worth doing if capacity is spare. | Next quarter, as a filler |
| 4 | SSO login | 270 | It has the highest impact (3) and 90% confidence. Reach is small (500) and effort is 5 person-months, so it ranks last. | Next quarter if it's contractually needed, otherwise later |

## Reasoning

- **Saved carts** is the clear first pick. Its score is about 3.5x the next item's, and the estimates behind it are credible.
- **AI search** ranks second, but I wouldn't commit to it as scored. A 30% confidence figure means the 450 could easily be much higher or lower. It would also use 10 of the 18 person-months in this list. I'd spend a small slice of effort on a prototype, a fake-door test or user interviews. That would raise confidence before you commit the full build.
- **Bulk import** and **AI search** are close (400 vs 450). Bulk import risks far less, since it costs a tenth of the effort. If you're choosing between them for limited capacity, bulk import is the safer use of it.
- **SSO login** scores lowest because of its small reach. RICE doesn't capture that SSO often gates enterprise deals or renewals. If a signed customer or a pipeline deal depends on it, move it up. The score alone doesn't justify that, so check it with sales.

## Strategic flags

- **Quick win:** Saved carts has high impact for low effort.
- **Big bet:** AI search has high impact and high effort, and it needs confidence work before you commit. SSO login is a smaller, safer bet because its confidence is 90%.
- **Traps:** None are clear-cut. Bulk import has low impact, but its effort is small enough that it isn't a trap. Descope AI search to a prototype if it doesn't validate.
- **Capacity:** The four items total 18 person-months. You didn't give me team capacity, so I haven't forced a quarter split. A sensible sequence is saved carts, then bulk import, then an AI search discovery spike. SSO login fits in if capacity allows or a deal requires it.

## DATA
ranked: Saved carts; AI search; Bulk import; SSO login
scores: Saved carts 1600; AI search 450; Bulk import 400; SSO login 270
quick_win: Saved carts
needs_confidence: AI search