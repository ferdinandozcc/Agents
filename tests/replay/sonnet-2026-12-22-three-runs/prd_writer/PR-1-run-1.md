Before I draft the dark mode PRD, I need some details from you. A few questions in each area:

**1. Problem and users**
- What problem is dark mode meant to solve? Examples are eye strain, battery life, user requests, competitor parity, and accessibility. Do you have evidence, such as support tickets, survey results, or app reviews?
- Who asks for it most: all users, power users, or users in certain settings such as night-time use?
- Which platforms does it cover: web, iOS, Android, desktop, or others?

**2. Success metrics**
- How will we know it worked? Possible measures are adoption rate, retention or session length among users who enable it, fewer support requests, and app store ratings.
- Do you have baseline numbers or target values for any of these? I'll only use figures you give me. Otherwise I'll mark them TBD.

**3. Key user flows**
- How should users turn it on? Options are a manual toggle, following the system setting, or a schedule. Which of these do you want?
- Where should the setting live, and should it sync across devices?
- Should it default to light, dark, or "system"?

**4. Scope and design**
- Which surfaces are included? Examples are all screens, emails, marketing pages, embedded content, and charts or images.
- Do you already have a design system or color tokens, or does a dark palette still need to be created?
- Are there accessibility requirements, such as WCAG contrast levels?
- Are there brand constraints, such as logos or user-generated content that won't adapt well?

**5. Constraints**
- What are the technical constraints, such as the CSS architecture, theming support, or legacy components?
- What are the timeline, team, and resource constraints? I won't invent dates, so tell me any that are fixed.
- Are there dependencies, such as a design system refresh or an API for saving preferences?

**6. Out of scope**
- What should we explicitly not do in this release? Examples are custom themes, per-screen themes, and high-contrast mode.

Answer whatever you can, and short answers are fine. For anything you don't know, I'll mark it TBD and list it under open questions.