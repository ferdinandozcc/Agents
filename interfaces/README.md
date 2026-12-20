# Browser interfaces

Early prototypes, kept for local use. They are not the demo: the hosted demo is [ferdinandozcc.github.io/Agents](https://ferdinandozcc.github.io/Agents/), built from the repo by `tools/build_demo.py`, and it calls no model.

Three single-file pages that run an agent in the browser: `prd_agent`, `weekly_pulse` and `activation_intelligence`.

**They are for local, single-user use.** Open the file from disk or from `python -m http.server`, paste your own key, use it, close the tab.

What the pages do with keys, and why:

| Decision | Why |
|---|---|
| Keys are held in memory only, never in `localStorage` | A stored key outlives the session and can be read by any script on the same origin. Reloading the page forgets every key, on purpose. |
| Calls go straight from the browser to the provider (`anthropic-dangerous-direct-browser-access`) | Fine on your own machine with your own key. **Never host these pages for other people with a shared key**: anyone can read it in DevTools. |
| Use restricted, read-only keys for Stripe, Amplitude, Mixpanel and HubSpot | The pages only read metrics; a leaked read-only key does far less damage. |

To share one of these with a team, put a small server between the page and the APIs that holds the keys and enforces who can call it. The Python agents in this repo are the better starting point for that.
