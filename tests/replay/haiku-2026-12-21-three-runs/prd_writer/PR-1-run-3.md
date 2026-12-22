I can help with that. Before I draft the PRD, I need some details so the document doesn't rest on guesses. Answer what you can. Anything you're unsure about, I'll mark as TBD and list as an open question.

**Problem and users**
1. What problem does dark mode solve for your users? Is it mainly eye strain in low light, battery life on OLED screens, personal preference, accessibility, or something else?
2. Which product or platforms is this for: web app, iOS, Android, desktop, or several? Is it one product or several?
3. Who are the target users, and do you have any data on how many have asked for it or how many use the product in low-light settings?

**Success**
4. What does success look like? Examples: adoption of the setting, reduced support tickets, higher session length, positive feedback. Do you have baseline numbers, or do we need to define them?
5. How will you measure it, and what target would make you call it a success?

**Scope and behavior**
6. Should users be able to choose light, dark, and "follow system setting," or is a simple on/off toggle enough?
7. Where does the setting live: in-app settings, account profile, the OS setting only, or several places? Should it sync across devices?
8. Do you need a default for new users (system, light, or dark)?
9. Which surfaces must support dark mode at launch? Consider user-generated content such as images, embedded media, PDFs, charts, third-party widgets, emails, and exports.
10. Are there brand or design constraints, such as an existing dark palette, brand colors that must stay fixed, or a design system that already has tokens?

**Accessibility**
11. Must the dark theme meet a specific contrast standard (for example WCAG AA)? Are there known accessibility requirements or open audit findings to address?

**Constraints**
12. What technical constraints apply: existing theming system, a legacy codebase with hard-coded colors, performance budgets, or framework limits?
13. What's the timeline and team? Is there a target launch date, or a phased rollout plan?
14. Are there any rollout requirements, such as a feature flag, beta group, or staged percentage?

**Out of scope**
15. What is explicitly not included in this release? For example: custom themes, scheduled dark mode by time of day, per-page theming, or dark mode for marketing pages.

Once I have answers to the essentials (1–2, 4–6, 9, 11, and 15 matter most), I'll draft the full PRD and save it to a file.