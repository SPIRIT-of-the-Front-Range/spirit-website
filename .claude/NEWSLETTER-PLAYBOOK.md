# SPIRIT newsletter playbook

How to turn a Google Doc into an EmailOctopus-ready HTML email that matches the earlier sends.
Worked example: `.claude/newsletter-kit/issues/2026-11-followup.py` (Solidarity Supper follow-up, Nov 30 2026).

## The loop

1. **Read the copy** from the Google Doc (Drive connector `read_file_content`). Keep the wording as written.
   ALL-CAPS linked lines (`JOIN US`, `DONATE`) are buttons; bold lines are section headings.
2. **Prepare images** into `public/images/newsletter/<YYYY-MM-slug>/` (see Images).
3. **Write an issue script** in `.claude/newsletter-kit/issues/` that composes `nl.py` components and calls `build()`.
   Copy the latest issue script and replace the body.
4. **Run it**: `python3 .claude/newsletter-kit/issues/<issue>.py`. It writes two files in `.claude/`:
   - `<name>.html` is what gets pasted into EmailOctopus (images point at the hosted URLs).
   - `<name>.preview.html` is the same email with images inlined as base64, so it renders before anything is pushed.
   It also prints every unique link. Check each one against the doc.
5. **Look at it** at desktop and phone width (see Checking). Fix, rebuild, look again.
6. **Push the images** (`public/images/newsletter/...` and any `public/calendar-files/*.ics`) to `main`. They go live a minute or two later. Confirm one image URL returns 200 before handing off.
7. **Hand off** the `.html` path plus a suggested subject line and preview text. Benjamin pastes it into EmailOctopus himself. There is no EmailOctopus connector, and the Resend connector is not the SPIRIT list.

## Rules that made the earlier sends look right

- **Image host**: use `https://spirit-of-the-front-range.github.io/spirit-website/images/...`.
  `https://spiritofthefrontrange.org/images/...` is a 404 because the custom domain is served by OpenSpace, not this repo. `nl.img_url()` builds the right URL and fails if the file is missing.
- **Inline styles only.** Every element carries its full `style`. The `<style>` block in `shell.html` holds only web-font loading, resets and the phone media query, all of which may be stripped without breaking the layout.
- **Tables for layout**, `role="presentation"`, one 600px page table. No flex, grid, or background images that carry meaning.
- **Fonts**: Bricolage Grotesque (display), Fraunces italic (salutations, names), Public Sans (body), JetBrains Mono (labels, buttons). Each has a system fallback in its stack. Only Apple Mail loads the web fonts, so check that the fallback still reads well.
- **Text in images is rendered, not typed.** Banners are JPGs rendered at 2x (1200px wide, shown at 600) so headline type looks the same in every client. Always give them real `alt` text; the `<img>` style sets a display-font alt fallback for image-blocked clients.
- **Photos next to each other are one image.** Compose pairs into a single JPG (see `long-table-pair.jpg`) instead of two columns, which stack or misalign across clients.
- **Buttons** use `nl.button()`: VML roundrect for Outlook and a padded `<a>` elsewhere.
- **Phone**: the `.px` class drops side padding to 24px and `.stack` stacks date-card columns under 600px. Keep phone numbers and short links from wrapping with `&nbsp;` and `&#8209;`.
- **Light only**: the `color-scheme: light only` meta tags stay, so dark-mode clients do not invert the paper palette.
- **EmailOctopus tags** must survive intact: `{{PreviewText}}`, `{{SenderInfo}}`, `{{UnsubscribeURL}}`, `{{RewardsURL}}`. `build()` asserts all four are present. Preview text is set in the campaign settings, not in the HTML.
- **Palette**: ink `#1F1E1B`, paper `#FBF8F0`, outer `#F4F0E6`, clay `#7E4226`, sand `#B8A878`, creek `#2F4F5C`, sage `#4F6B4D`.

## Images

- Event photos: crop with PIL `ImageOps.fit` to 1200x800 (3:2), JPEG quality 82, progressive. Inset photos display at 512px with a 1px ink border via `nl.photo()`.
- Banners: `.claude/newsletter-kit/render-banner.sh OUT.jpg 1200x640 "img=/abs/photo.jpg&eyebrow=...&title=...&italic=...&pos=center 55%&dim=.3"`.
  Header banners are 1200x640; section banners 1200x460. `italic` is the optional Fraunces second line.
  It needs Google Chrome and network access for the fonts.
- Keep each file under about 200 KB.
- Describe people in alt text by what is happening, not by guessing who they are. Use names only when the doc or Benjamin supplies them.

## Checking

Headless Chrome will not render narrower than about 500px, so phone checks go through the iframe wrapper:

```bash
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CH" --headless=new --hide-scrollbars --window-size=760,7600 --virtual-time-budget=6000 \
  --screenshot=desk.png "file://$PWD/.claude/<name>.preview.html"
"$CH" --headless=new --hide-scrollbars --allow-file-access-from-files --window-size=600,8600 --virtual-time-budget=6000 \
  --screenshot=phone.png "file://$PWD/.claude/newsletter-kit/phone-frame.html?src=../<name>.preview.html&h=8600"
```

Crop `phone.png` to its left 390px. Slice tall screenshots into pieces of about 1900px before viewing them.
Link checks with curl: every.org returns 429 and facebook.com returns 400 to scripts; both are fine in a browser.

## Calendar links

`nl.gcal()` builds the Google link. Apple/Outlook uses an `.ics` in `public/calendar-files/`. Times are UTC: 5 PM Mountain is `T000000Z` the next day in winter, `T230000Z` the same day in summer. Bump `SEQUENCE` when changing an existing file.

## Git

Pushes to this repo are rejected if the commit carries a private email. Commit with the GitHub no-reply address:
`git -c user.email="$(gh api user --jq '"\(.id)+\(.login)"')@users.noreply.github.com" commit ...`
