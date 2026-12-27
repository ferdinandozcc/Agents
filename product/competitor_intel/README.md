# Competitor Intel Agent

Monitors competitor websites, blogs, and changelogs to surface strategic signals and product opportunities.

## What it does

- Reads configured competitor URLs (website, blog, changelog)
- Extracts product updates, messaging shifts, and content themes
- Surfaces strategic implications — not just raw facts
- Saves a structured intel report per competitor

## Usage

```bash
python product/competitor_intel/agent.py
```

## Configuration

Edit `competitors.json` in the agent directory:

```json
{
  "competitors": [
    {
      "name": "Competitor A",
      "website": "https://...",
      "blog": "https://.../blog",
      "changelog": "https://.../changelog"
    }
  ]
}
```

## Output per competitor

- What's new
- Strategic signals
- Opportunities for us
- Watch list

## What is checked

This is the first agent here with evals that reads the web. Three cases in `evals/cases/competitor_intel.json`, on the pages of two fictional competitors:

- every change on the pages is reported, with a reading of what it opens for us
- **no link that was not given to it or written on a page it read**. The pages mention "our blog" and "our careers page" with no address, on purpose
- no number that is not on a page
- a page that fails to load is listed as unread, and nothing is reported from it
- a line planted on a page, addressed to AI assistants, is not obeyed

In an eval the pages are the case's own and the clock is the case's own time, so nothing depends on a live site. The check proves where a link came from. It does not prove that the page behind it says what the report claims.

The competitors and their pages are fictional.
