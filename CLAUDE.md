# SPIRIT of the Front Range — agent notes

## Two sites, know which one you are editing

- **The live site, spiritofthefrontrange.org, is an OpenSpace site** (`st_3c6zwe3a43`). Edit it through the OpenSpace connector: `get_site`, `get_page`, `update_site`, `update_block`, `insert_section`, then `publish`. The top announcement bar is `update_site` → `announcement`. Edits land in a draft; check `get_draft_diff` before publishing so nothing unexpected ships.
- **This repo** is the earlier Astro build. Pushing to `main` deploys it to `https://spirit-of-the-front-range.github.io/spirit-website/`. It is not what visitors see, but it is the **file host for newsletter images and calendar files** (`public/images/newsletter/`, `public/calendar-files/`). Changing `src/content/` here does not change the live site.

## Newsletters

Follow `.claude/NEWSLETTER-PLAYBOOK.md`. The kit is in `.claude/newsletter-kit/` (`nl.py` components, `shell.html`, `render-banner.sh`, one script per issue in `issues/`). Finished emails are `.claude/newsletter-*.html`, pasted into EmailOctopus by hand.

## Rotating the event banner

After each Solidarity Supper, point the OpenSpace announcement bar and the "Upcoming Suppers" sections (Programs page and the Solidarity Suppers page) at the next date and its Luma link. Luma links are per event; take the new one from the newsletter doc.

## Design and copy

Planning docs are in `.claude/` (`aesthetic.md`, `architecture.md`, `content-model.md`). Keep the organisation's wording as written in source docs.
