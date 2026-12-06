"""Digital business card + link-in-bio page (replaces Popl and Linktree).

Builds links.html (for the Instagram bio: true-artistry.com/links), card.html (same page,
for NFC/QR cards: true-artistry.com/card) and assets/true-artistry.vcf (Save Contact).
To add or change a button, edit LINKS below and rebuild.
"""
from src.reviews import GOOGLE_URL, WW_URL

SITE = "https://true-artistry.com"
PHONE = "+14077381155"
PHONE_TXT = "407-738-1155"
EMAIL = "info@true-artistry.com"
ADDRESS = "7350 Futures Dr, Ste 22, Studio 10, Orlando, FL 32819"
MAPS = "https://maps.google.com/?cid=6950850715816606555"
SMS = "sms:+14077381155?&body=Hi%20True%20Artistry!%20"

# (label, sub-label, href, icon key). Handles copied from Iliana's Popl card and Linktree (linktr.ee/true_art), 2026-12-06.
KEY_LINKS = [  # (label, href): the main buttons
    ("Bridal hair & makeup", "bridal-hair-makeup-orlando.html"),
    ("Events & editorial", "special-events-makeup-orlando.html"),
    ("Portfolio", "portfolio.html"),
    ("Google reviews", GOOGLE_URL),
    ("Instagram", "https://www.instagram.com/trueartistryteam/"),
]
MORE_LINKS = [  # behind the "More links" toggle
    ("Private makeup classes", "makeup-classes-orlando.html"),
    ("Leave us a review", "https://tinyurl.com/4m4t6wkm"),
    ("Media kit", "https://www.canva.com/design/DAGNNsyvPAI/w_22oXaMgIOX8kQpsadFSQ/view"),
    ("Book salon services · The Pretty Parlor", "https://theprettyparlor.glossgenius.com/about"),
    ("The Pretty Parlor on WeddingWire", WW_URL),
    ("The Pretty Parlor on Instagram", "https://www.instagram.com/yourprettyparlor/"),
    ("Facebook", "https://www.facebook.com/trueartistryteam"),
    ("WhatsApp", "https://wa.me/14077381155"),
    ("Shop my Amazon favorites", "https://www.amazon.com/shop/trueartistryteam"),
    ("Must-haves on ShopMy", "https://shopmy.us/trueartistry"),
    ("Join our team", "https://docs.google.com/forms/d/e/1FAIpQLScO1sPAwRC1tJ_zk8r0sSVV8SbskvlzhquYDFmuGDCuFMhlDg/viewform"),
    ("Website", "./"),
]

# Payments: (name, handle shown, href). Copied exactly from the Popl card.
PAYMENTS = [
    ("Venmo", "@WhosYourStylista", "https://venmo.com/WhosYourStylista", "#008CFF", "V"),
    ("Cash App", "$WhosYourStylista", "https://cash.app/$WhosYourStylista", "#00C244", "$"),
    ("PayPal", "TrueArtistryTeam", "https://www.paypal.me/TrueArtistryTeam", "#003087", "P"),
]

ICONS = {
    "bag": '<path d="M6 7h12l1 14H5zM9 7a3 3 0 0 1 6 0"/>',
    "fb": '<path d="M15 3h-2a4 4 0 0 0-4 4v3H7v4h2v7h4v-7h3l1-4h-4V7a1 1 0 0 1 1-1h2z"/>',
    "pay": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "sms": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 11h18"/>',
    "heart": '<path d="M20.8 5.6a5.5 5.5 0 0 0-7.8 0L12 6.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 22l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "brush": '<path d="M18 3 9 12l3 3 9-9a2.1 2.1 0 0 0-3-3zM9 12c-3 0-5 2-5 5 0 1.5-1 2.5-2 3 4 1 9 0 10-5"/>',
    "image": '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-5-5L5 21"/>',
    "google": '<path d="M20.5 12.2c0-.6-.1-1.2-.2-1.8H12v3.4h4.8a4.1 4.1 0 0 1-1.8 2.7v2.2h2.9c1.7-1.6 2.6-3.9 2.6-6.5z"/><path d="M12 21c2.4 0 4.5-.8 5.9-2.2L15 16.6c-.8.6-1.8.9-3 .9-2.3 0-4.3-1.6-5-3.7H4v2.3A9 9 0 0 0 12 21z"/><path d="M7 13.8a5.4 5.4 0 0 1 0-3.6V7.9H4a9 9 0 0 0 0 8.2z"/><path d="M12 6.6c1.3 0 2.5.5 3.4 1.3l2.6-2.6A9 9 0 0 0 4 7.9l3 2.3c.7-2.1 2.7-3.6 5-3.6z"/>',
    "ig": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6"/>',
    "ww": '<path d="M12 21s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.6-7 10-7 10z"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "save": '<path d="M12 3v12m0 0-4-4m4 4 4-4M5 21h14"/>',
    "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/>',
}


def icon(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'


def vcard():
    return "\r\n".join([
        "BEGIN:VCARD", "VERSION:3.0",
        "N:Rivera;Iliana;;;", "FN:Iliana Rivera",
        "ORG:True Artistry", "TITLE:Owner & Lead Artist, Hair & Makeup",
        f"TEL;TYPE=CELL,VOICE:{PHONE}", f"EMAIL;TYPE=WORK:{EMAIL}",
        "ADR;TYPE=WORK:;Ste 22, Studio 10;7350 Futures Dr;Orlando;FL;32819;USA",
        f"URL:{SITE}/", "X-SOCIALPROFILE;TYPE=instagram:https://www.instagram.com/trueartistryteam/",
        "NOTE:Luxury bridal and event hair & makeup in Orlando and Central Florida. Book: https://true-artistry.com/inquire",
        "END:VCARD", ""])


def _rel(h):
    return ' rel="noopener"' if h.startswith("http") else ""


def card_page(file, cover_src, cover_srcset):
    key = "".join(f'<a class="lk" href="{h}"{_rel(h)}>{t}</a>' for t, h in KEY_LINKS)
    more = "".join(f'<a class="mk" href="{h}"{_rel(h)}>{t}</a>' for t, h in MORE_LINKS)
    icons = "".join(
        f'<a class="ic" href="{h}"{_rel(h)} aria-label="{t}" title="{t}"{d}>{icon(i)}</a>'
        for t, h, i, d in [("Call", f"tel:{PHONE}", "phone", ""), ("Text", SMS, "sms", ""), ("Email", f"mailto:{EMAIL}", "mail", ""),
                           ("Directions", MAPS, "pin", ""), ("Save contact", "assets/true-artistry.vcf", "save", ' download="Iliana-Rivera-True-Artistry.vcf"')])
    pay = "".join(f'<a class="pm" href="{h}" rel="noopener" style="--c:{c}"><span class="pm-b">{m}</span><b>{n}</b><small>{t}</small></a>' for n, t, h, c, m in PAYMENTS)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Iliana Rivera · True Artistry | Hair &amp; Makeup, Orlando</title>
<meta name="description" content="Iliana Rivera, owner and lead artist of True Artistry. Call, text, save the contact, book a consultation and see reviews.">
<meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}/links">
<meta property="og:title" content="Iliana Rivera · True Artistry">
<meta property="og:description" content="Luxury bridal and event hair &amp; makeup in Orlando. Save my contact or book your consultation.">
<meta property="og:image" content="{SITE}/assets/img/og-logo.png">
<meta name="theme-color" content="#5a0d09">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Playfair+Display:ital,wght@0,400;1,400&display=swap" rel="stylesheet">
<style>
:root{{--red:#dd1d13;--ox:#5a0d09;--blush:#f3ebe6;--paper:#faf7f4;--ink:#1b1b1b;--soft:#6b6b6b}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--ox);font:16px/1.5 Inter,system-ui,sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}
.card{{max-width:460px;margin:0 auto;background:var(--paper);min-height:100vh;padding-bottom:36px}}
.cover{{height:170px;overflow:hidden}} .cover img{{width:100%;height:100%;object-fit:cover;object-position:50% 25%;display:block}}
.mark{{width:132px;height:132px;border-radius:50%;background:#fff;margin:-66px auto 0;position:relative;display:grid;place-items:center;border:4px solid var(--paper);box-shadow:0 10px 30px -14px rgba(90,13,9,.5)}} .mark img{{width:80%;height:auto}}
.who{{text-align:center;padding:12px 24px 0}} .who h1{{font:400 30px/1.1 "Playfair Display",serif;margin:0}} .who h1 em{{color:var(--red)}}
.who p{{margin:6px 0 0;color:var(--ox);font-weight:600;letter-spacing:.12em;text-transform:uppercase;font-size:11px}}
.who .stars{{display:inline-block;margin-top:8px;font-size:13px;color:var(--soft)}} .who .stars b{{color:var(--red);letter-spacing:1px}}
.icons{{display:flex;justify-content:center;gap:12px;margin:18px 0 0}}
.ic{{width:46px;height:46px;border-radius:50%;border:1.5px solid var(--ink);display:grid;place-items:center}} .ic svg{{width:20px;height:20px}}
.wrap{{padding:0 22px}}
.book{{display:flex;align-items:center;justify-content:center;height:54px;border-radius:99px;background:var(--red);color:#fff;font-weight:600;margin-top:20px}}
h2{{font:600 11px/1 Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--soft);text-align:center;margin:26px 0 10px}}
.pay{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}
.pm{{display:flex;flex-direction:column;align-items:center;gap:4px;background:#fff;border-radius:14px;padding:12px 2px 10px;border:1px solid #ece4df;min-width:0}}
.pm-b{{width:34px;height:34px;border-radius:10px;background:var(--c);color:#fff;display:grid;place-items:center;font:700 16px/1 Inter,sans-serif}}
.pm b{{font-size:13.5px}} .pm small{{font-size:10px;letter-spacing:-.01em;color:var(--soft);max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;padding:0 2px}}
.links{{display:grid;gap:10px}}
.lk{{display:block;text-align:center;padding:15px;border-radius:99px;border:1.5px solid var(--ink);font-weight:500;font-size:15px;background:#fff}}
details{{margin-top:12px}} summary{{list-style:none;cursor:pointer;text-align:center;font-size:14px;font-weight:600;color:var(--ox);padding:10px}} summary::-webkit-details-marker{{display:none}}
summary::after{{content:" +"}} details[open] summary::after{{content:" –"}}
.more{{display:grid;gap:2px;background:#fff;border-radius:16px;padding:6px 16px;border:1px solid #ece4df}}
.mk{{display:block;padding:12px 0;font-size:14.5px;border-bottom:1px solid #f0e9e5}} .mk:last-child{{border-bottom:0}}
.qr{{text-align:center;margin-top:14px}} .qr img{{width:132px;height:132px}} .qr p{{font-size:12px;color:var(--soft);margin:2px 0 0}}
footer{{text-align:center;font-size:12px;color:var(--soft);margin-top:24px;line-height:1.6}} footer a{{text-decoration:underline;text-underline-offset:2px}}
@media (min-width:500px){{body{{padding:24px 0}} .card{{border-radius:28px;overflow:hidden;min-height:0}}}}
</style>
</head>
<body>
<main class="card">
  <div class="cover"><img src="{cover_src}" srcset="{cover_srcset}" sizes="460px" alt="Bride and bridesmaids styled by True Artistry"></div>
  <div class="mark"><img src="assets/img/logo-wordmark-dark.svg" alt="True Artistry" width="3532" height="1384"></div>
  <div class="who">
    <h1>Iliana <em>Rivera</em></h1>
    <p>Owner &amp; lead artist · Orlando</p>
    <a class="stars" href="{GOOGLE_URL}" rel="noopener"><b>★★★★★</b> 5.0 · 37 Google reviews</a>
  </div>
  <div class="icons">{icons}</div>
  <div class="wrap">
    <a class="book" href="inquire.html">Book your consultation</a>
    <h2>Pay deposit or balance</h2>
    <div class="pay">{pay}</div>
    <h2>Links</h2>
    <nav class="links" aria-label="Links">{key}</nav>
    <details><summary>More links</summary><nav class="more" aria-label="More links">{more}</nav>
      <div class="qr"><img src="assets/img/qr-links.svg" alt="QR code for true-artistry.com/links" width="132" height="132"><p>Scan to open this page</p></div>
    </details>
  </div>
  <footer>{ADDRESS}<br><a href="tel:{PHONE}">{PHONE_TXT}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="#" id="share">Share</a></footer>
</main>
<script>
document.getElementById('share').addEventListener('click', async (e) => {{ e.preventDefault();
  const data = {{title: 'Iliana Rivera · True Artistry', text: 'Luxury bridal & event hair and makeup in Orlando', url: '{SITE}/links'}};
  if (navigator.share) {{ try {{ await navigator.share(data); }} catch (e) {{}} }}
  else {{ await navigator.clipboard.writeText(data.url); document.getElementById('share').textContent = 'Link copied'; }}
}});
</script>
</body>
</html>
"""
