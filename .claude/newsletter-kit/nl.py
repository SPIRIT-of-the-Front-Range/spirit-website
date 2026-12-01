"""SPIRIT newsletter kit: email-safe components + build/preview writer.

Every component returns one or more <tr> rows for the 600px page table in shell.html.
All styling is INLINE (Gmail strips <style> in many contexts); the only classes used
are the mobile hooks defined in shell.html: .px (side padding), .stack (column stacking).
See ../NEWSLETTER-PLAYBOOK.md for the why behind each rule.
"""
import base64, html, mimetypes, pathlib, re, urllib.parse

KIT = pathlib.Path(__file__).resolve().parent
REPO = KIT.parent.parent
IMG_BASE = "https://spirit-of-the-front-range.github.io/spirit-website/"  # NOT spiritofthefrontrange.org

INK, PAPER, CLAY, SAND, MUTED = "#1F1E1B", "#FBF8F0", "#7E4226", "#B8A878", "#4A4A45"
SANS = "'Public Sans',Helvetica,Arial,sans-serif"
DISPLAY = "'Bricolage Grotesque','Helvetica Neue',Arial,sans-serif"
SERIF = "'Fraunces',Georgia,'Times New Roman',serif"
MONO = "'JetBrains Mono','Courier New',monospace"
P = f"margin:0; font-family:{SANS}; font-size:17px; line-height:1.62; color:{INK};"
A = f"color:{CLAY}; text-decoration:underline;"

def a(text, href):
    """Inline text link. Use for every link inside body copy."""
    return f'<a href="{html.escape(href, quote=True)}" style="{A}">{text}</a>'

def img_url(path):
    """path is relative to public/, e.g. images/newsletter/2026-11-followup/header.jpg"""
    assert (REPO / "public" / path).exists(), f"missing image: public/{path}"
    return IMG_BASE + path

def row(inner, pad="18px 44px 0", cls="px", align=None):
    al = f' align="{align}"' if align else ""
    return f'<tr><td class="{cls}"{al} style="padding:{pad};">{inner}</td></tr>\n'

def p(inner, top=18):
    return row(f'<p style="{P}">{inner}</p>', f"{top}px 44px 0")

def lead(text, top=34):
    return row(f'<p style="{P}"><span style="font-family:{SERIF}; font-style:italic; font-size:25px; line-height:1.25; letter-spacing:-0.01em;">{text}</span></p>', f"{top}px 44px 0")

def banner(path, alt, w=600, h=320, top=0):
    """Full-bleed banner (rendered at 2x by render-banner.sh; w/h are the 1x display size)."""
    return (f'<tr><td style="padding:{top}px 0 0; font-size:0; line-height:0;">'
            f'<img src="{img_url(path)}" width="{w}" height="{h}" alt="{html.escape(alt)}" '
            f'style="width:100%; max-width:{w}px; height:auto; display:block; border:0; font-family:{DISPLAY}; font-size:28px; font-weight:700; line-height:1.2; color:{INK}; background-color:#E5D9BF;"></td></tr>\n')

def photo(path, alt, h, caption=None, top=28, href=None):
    """Inset photo, 512px wide with the hairline ink border. h = 1x display height."""
    im = (f'<img src="{img_url(path)}" width="512" height="{h}" alt="{html.escape(alt)}" '
          f'style="width:100%; max-width:512px; height:auto; display:block; border:1px solid {INK}; font-family:{SANS}; font-size:15px; color:{INK};">')
    if href: im = f'<a href="{html.escape(href, quote=True)}" style="text-decoration:none;">{im}</a>'
    cap = (f'<p style="margin:10px 0 0; font-family:{MONO}; font-size:10px; font-weight:700; letter-spacing:0.16em; text-transform:uppercase; color:{MUTED}; line-height:1.6;">{caption}</p>' if caption else "")
    return row(im + cap, f"{top}px 44px 0")

def rule(label, top=40):
    """Section divider: clay mono label + ink rule."""
    return row(f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
<td style="font-family:{MONO}; font-size:11px; font-weight:700; letter-spacing:0.22em; text-transform:uppercase; color:{CLAY}; white-space:nowrap; padding-right:14px;">{label}</td>
<td width="100%" style="font-size:0; line-height:0;"><div style="height:2px; background-color:{INK}; font-size:0; line-height:0;">&nbsp;</div></td>
</tr></table>''', f"{top}px 44px 0")

def people(items, top=20):
    """items: [(name, detail_html)] — Fraunces italic name over small grey detail."""
    rows = ""
    for i, (name, detail) in enumerate(items):
        bt = "" if i == 0 else f"border-top:1px solid {SAND};"
        rows += (f'<tr><td style="padding:13px 0; {bt}"><p style="margin:0; font-family:{SERIF}; font-style:italic; font-size:20px; line-height:1.2; color:{INK};">{name}</p>'
                 f'<p style="margin:5px 0 0; font-family:{SANS}; font-size:15px; line-height:1.5; color:{MUTED};">{detail}</p></td></tr>\n')
    return row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table>', f"{top}px 44px 0")

def group_label(text, top=30):
    """Dark chip sub-heading used inside a section (e.g. a jurisdiction)."""
    return row(f'<span style="display:inline-block; background-color:{INK}; color:{PAPER}; font-family:{MONO}; font-size:11px; font-weight:700; letter-spacing:0.2em; text-transform:uppercase; padding:7px 12px;">{text}</span>', f"{top}px 44px 0")

def items(entries, top=14):
    """entries: [(title, href, body_html or None, [sub-bullets] or None)] with ◆ markers."""
    rows = ""
    for title, href, body, subs in entries:
        t = f'<a href="{html.escape(href, quote=True)}" style="font-family:{DISPLAY}; font-weight:700; font-size:18px; line-height:1.25; letter-spacing:-0.01em; color:{INK}; text-decoration:underline; text-decoration-color:{CLAY};">{title}</a>'
        b = f'<p style="margin:6px 0 0; font-family:{SANS}; font-size:16px; line-height:1.58; color:{INK};">{body}</p>' if body else ""
        s = ""
        if subs:
            s = '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:6px;">' + "".join(
                f'<tr><td valign="top" width="18" style="font-family:{SANS}; font-size:16px; line-height:1.5; color:{CLAY};">–</td><td valign="top" style="padding:0 0 4px; font-family:{SANS}; font-size:15px; line-height:1.5; color:{MUTED};">{x}</td></tr>' for x in subs) + "</table>"
        rows += (f'<tr><td valign="top" width="22" style="font-family:{MONO}; font-size:12px; color:#B8704D; padding:5px 0 0 0;">◆</td>'
                 f'<td valign="top" style="padding:0 0 16px 0;">{t}{b}{s}</td></tr>\n')
    return row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table>', f"{top}px 44px 0")

def button(label, href, top=26, width=300):
    """Bulletproof button: VML for Outlook, padded <a> elsewhere. label is shown uppercase."""
    h = html.escape(href, quote=True)
    return row(f'''<!--[if mso]>
<v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="{h}" style="height:48px;v-text-anchor:middle;width:{width}px;" arcsize="0%" strokecolor="{INK}" fillcolor="{INK}">
<w:anchorlock/><center style="color:#F4F0E6;font-family:Arial,sans-serif;font-size:12px;font-weight:bold;letter-spacing:1px;">✦  {label.upper()}</center>
</v:roundrect>
<![endif]-->
<!--[if !mso]><!-- -->
<a class="btn" href="{h}" style="display:inline-block; background-color:{INK}; color:#F4F0E6; border:1px solid {INK}; font-family:{MONO}; font-size:12px; font-weight:700; letter-spacing:0.2em; text-transform:uppercase; text-decoration:none; padding:16px 30px;">✦&nbsp;&nbsp;{label}</a>
<!--<![endif]-->''', f"{top}px 44px 0", align="center")

def gcal(title, start_utc, end_utc, details, location):
    q = urllib.parse.urlencode({"action": "TEMPLATE", "text": title, "dates": f"{start_utc}/{end_utc}", "details": details, "location": location}, quote_via=urllib.parse.quote)
    return "https://calendar.google.com/calendar/render?" + q

def datecard(mon, day, eyebrow, title, when, where, cal_google=None, cal_ics=None, color="#2F4F5C", top=24):
    """Calendar-tile event row. Stacks on mobile via .stack."""
    cal = ""
    if cal_google:
        ls = f"font-family:{MONO}; font-size:11px; font-weight:700; letter-spacing:0.16em; text-transform:uppercase; color:{CLAY}; text-decoration:underline;"
        cal = (f'<p style="margin:12px 0 0; font-family:{MONO}; font-size:11px; font-weight:700; letter-spacing:0.16em; text-transform:uppercase; color:{MUTED}; line-height:2;">Add to calendar '
               f'<a href="{html.escape(cal_google, quote=True)}" style="{ls}">Google</a>' + (f' · <a href="{IMG_BASE}{cal_ics}" style="{ls}">Apple&nbsp;/&nbsp;Outlook</a>' if cal_ics else "") + "</p>")
    return row(f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
<tr><td colspan="2" style="height:1px; font-size:0; line-height:0; background-color:{INK};" bgcolor="{INK}">&nbsp;</td></tr>
<tr>
<td class="stack" valign="top" width="120" style="padding:22px 22px 22px 0;">
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="98" bgcolor="{color}" style="background-color:{color};">
<tr><td align="center" style="padding:12px 0 0; font-family:{MONO}; font-size:11px; font-weight:700; letter-spacing:0.2em; text-transform:uppercase; color:#E8B58A;">{mon}</td></tr>
<tr><td align="center" style="padding:2px 0 14px; font-family:{DISPLAY}; font-weight:700; font-size:54px; line-height:1; letter-spacing:-0.04em; color:{PAPER};">{day}</td></tr>
</table></td>
<td class="stack" valign="top" style="padding:22px 0;">
<p style="margin:0 0 8px; font-family:{MONO}; font-size:11px; font-weight:700; letter-spacing:0.2em; text-transform:uppercase; color:{CLAY};">{eyebrow}</p>
<p style="margin:0; font-family:{DISPLAY}; font-weight:700; font-size:20px; line-height:1.15; letter-spacing:-0.02em; color:{INK};">{title}</p>
<p style="margin:6px 0 0; font-family:{SERIF}; font-style:italic; font-size:17px; line-height:1.4; color:{INK};">{when}</p>
<p style="margin:8px 0 0; font-family:{SANS}; font-size:15px; line-height:1.5; color:{MUTED};">{where}</p>{cal}
</td></tr>
<tr><td colspan="2" style="height:1px; font-size:0; line-height:0; background-color:{SAND};" bgcolor="{SAND}">&nbsp;</td></tr>
</table>''', f"{top}px 44px 0")

def signoff(closing, names, role_html, top=30):
    return row(f'<p style="margin:0; font-family:{SERIF}; font-style:italic; font-size:20px; line-height:1.4; color:{INK};">{closing}</p>'
               f'<p style="margin:14px 0 0; font-family:{DISPLAY}; font-weight:700; font-size:22px; line-height:1.2; letter-spacing:-0.02em; color:{INK};">{names}</p>'
               f'<p style="margin:6px 0 0; font-family:{MONO}; font-size:12px; font-weight:700; letter-spacing:0.06em; color:{CLAY}; line-height:1.8;">{role_html}</p>', f"{top}px 44px 0")

def note(label, inner, top=34):
    """Boxed aside (PS, callout)."""
    return row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#F4F0E6" style="border:1px solid {INK}; background-color:#F4F0E6;"><tr><td style="padding:18px 20px;">'
               f'<p style="margin:0 0 6px; font-family:{MONO}; font-size:11px; font-weight:700; letter-spacing:0.22em; text-transform:uppercase; color:{CLAY};">{label}</p>'
               f'<p style="margin:0; font-family:{SANS}; font-size:16px; line-height:1.58; color:{INK};">{inner}</p></td></tr></table>', f"{top}px 44px 0")

def build(name, title, body, reason="You're receiving this because you subscribed at spiritofthefrontrange.org"):
    """Writes .claude/<name>.html (paste into EmailOctopus) and .claude/<name>.preview.html
    (same file with images inlined as base64, so it renders before the images are pushed)."""
    out = (KIT / "shell.html").read_text().replace("%%TITLE%%", title).replace("%%REASON%%", reason).replace("%%BODY%%", body)
    for tag in ("{{UnsubscribeURL}}", "{{SenderInfo}}", "{{RewardsURL}}", "{{PreviewText}}"):
        assert tag in out, f"EmailOctopus tag missing: {tag}"
    (REPO / ".claude" / f"{name}.html").write_text(out)
    def inline(m):
        f = REPO / "public" / m.group(1)
        return f'src="data:{mimetypes.guess_type(f.name)[0]};base64,{base64.b64encode(f.read_bytes()).decode()}"'
    prev = re.sub(r'src="' + re.escape(IMG_BASE) + r'([^"]+)"', inline, out)
    for tag, demo in (("{{PreviewText}}", ""), ("{{SenderInfo}}", "SPIRIT of the Front Range · mailing address prints here"), ("{{UnsubscribeURL}}", "#"), ("{{RewardsURL}}", "#")):
        prev = prev.replace(tag, demo)
    (REPO / ".claude" / f"{name}.preview.html").write_text(prev)
    links = sorted(set(re.findall(r'href="([^"#{][^"]*)"', out)))
    print(f"wrote .claude/{name}.html ({len(out)//1024} KB) + preview; {len(links)} unique links")
    return links
