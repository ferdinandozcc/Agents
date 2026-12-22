I can help with that. Before I draft anything, I need some details so the PRD doesn't make assumptions that engineering or design would have to undo later. Answer what you can. If you don't know something yet, say so and I'll list it as an open question.

**Problem and users**
1. What problem does dark mode solve for users? Is it eye strain, battery life on OLED screens, low-light use, personal preference, or something else?
2. Which product or platform is this for: web app, iOS, Android, desktop, or several? Is it one product or multiple?
3. Who are the target users? Do you have data on how many people have asked for it or how often they use the product in low-light settings?

**Success and measurement**
4. What does success look like? Examples: fewer support tickets about readability, higher usage in evening hours, more daily active users, or a satisfaction score.
5. What metrics will you track, and what are your current baselines? I'll use only the figures you give me and mark anything else TBD.

**Scope and behavior**
6. Should the app follow the operating system's light/dark setting, or should users pick it manually inside the product? Both is also an option. Do you want a three-way choice (Light / Dark / System)?
7. Which surfaces are included? For example, all screens, only the main navigation and content, or also emails, exported files, PDFs, and embedded content.
8. Do user-generated or third-party assets (images, charts, logos, uploaded documents) need special handling in dark mode?
9. Does the choice need to persist across sessions and devices, or only on the current device?
10. Are there accessibility requirements, such as WCAG contrast ratios or a high-contrast variant?

**Key user flows**
11. Walk me through the main flow. Where does a user find the setting, and what do they see right after switching?
12. Is there a first-run prompt, or a scheduled switch (e.g., dark mode after sunset)?

**Constraints**
13. Are there technical constraints? Examples: an existing theming system, a design token library, legacy screens that would be hard to restyle, or third-party components that don't support dark themes.
14. What are the timeline and team constraints? Is there a target launch date, and who is on design and engineering?
15. Is there a phased rollout or feature flag plan?

**Explicitly out of scope**
16. What should this PRD not cover? For example, a full brand redesign, custom user themes, or per-screen theme overrides.

Once you answer these, or tell me to proceed with reasonable assumptions and mark them as such, I'll pull the standard PRD template, write the full document, save it to a file, and return it here.