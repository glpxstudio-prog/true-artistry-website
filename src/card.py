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
LINKS = [
    ("Bridal hair & makeup", "Packages, trials and the wedding day", "bridal-hair-makeup-orlando.html", "heart"),
    ("Events & editorial", "Quinceañeras, sweet sixteens, corporate, shoots", "special-events-makeup-orlando.html", "star"),
    ("Private makeup classes", "Learn the pro techniques", "makeup-classes-orlando.html", "brush"),
    ("Portfolio", "See recent work", "portfolio.html", "image"),
    ("Google reviews", "5.0 stars from 37 clients", GOOGLE_URL, "google"),
    ("Leave us a review", "Tell others about your experience", "https://tinyurl.com/4m4t6wkm", "star"),
    ("Media kit", "For brands, press and collaborations", "https://www.canva.com/design/DAGNNsyvPAI/w_22oXaMgIOX8kQpsadFSQ/view", "image"),
    ("Instagram @trueartistryteam", "Daily looks and behind the scenes", "https://www.instagram.com/trueartistryteam/", "ig"),
    ("Facebook", "True Artistry Team", "https://www.facebook.com/trueartistryteam", "fb"),
    ("WhatsApp", "Message 407-738-1155", "https://wa.me/14077381155", "sms"),
    ("The Pretty Parlor on WeddingWire", "5.0 stars from 36 couples", WW_URL, "ww"),
    ("The Pretty Parlor on Instagram", "@yourprettyparlor", "https://www.instagram.com/yourprettyparlor/", "ig"),
    ("Book salon services", "The Pretty Parlor", "https://theprettyparlor.glossgenius.com/about", "brush"),
    ("Join our team", "Freelance artist application", "https://docs.google.com/forms/d/e/1FAIpQLScO1sPAwRC1tJ_zk8r0sSVV8SbskvlzhquYDFmuGDCuFMhlDg/viewform", "heart"),
    ("Shop my Amazon favorites", "Products we use and love", "https://www.amazon.com/shop/trueartistryteam", "bag"),
    ("Must-haves on ShopMy", "shopmy.us/trueartistry", "https://shopmy.us/trueartistry", "bag"),
    ("Website", "true-artistry.com", "./", "globe"),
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


def card_page(file, cover_src, cover_srcset):
    links = "".join(
        f'<a class="lk" href="{h}"{" rel=\"noopener\"" if h.startswith("http") else ""}>'
        f'<span class="lk-ic">{icon(i)}</span><span class="lk-tx"><b>{t}</b><small>{s}</small></span>'
        f'<span class="lk-go" aria-hidden="true">›</span></a>'
        for t, s, h, i in LINKS)
    quick = "".join(
        f'<a class="qk" href="{h}"{" rel=\"noopener\"" if h.startswith("http") else ""}><span>{icon(i)}</span>{t}</a>'
        for t, h, i in [("Call", f"tel:{PHONE}", "phone"), ("Text", SMS, "sms"), ("Email", f"mailto:{EMAIL}", "mail"), ("Directions", MAPS, "pin")])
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
:root{{--red:#dd1d13;--ox:#5a0d09;--blush:#f3ebe6;--paper:#faf7f4;--ink:#1b1b1b;--soft:#5e5e5e}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--ox);font:16px/1.5 Inter,system-ui,sans-serif;color:var(--ink);-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}
.card{{max-width:480px;margin:0 auto;background:var(--paper);min-height:100vh;padding-bottom:40px;box-shadow:0 0 80px rgba(0,0,0,.35)}}
.cover{{position:relative;height:230px;overflow:hidden}} .cover img{{width:100%;height:100%;object-fit:cover;object-position:50% 30%;display:block}}
.cover::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(90,13,9,0) 40%,rgba(90,13,9,.55))}}
.mark{{width:150px;height:150px;border-radius:50%;background:#fff;margin:-78px auto 0;position:relative;z-index:2;display:grid;place-items:center;box-shadow:0 10px 30px -10px rgba(90,13,9,.5);border:4px solid var(--paper)}}
.mark img{{width:80%;height:auto}}
.who{{text-align:center;padding:16px 24px 0}} .who h1{{font:400 34px/1.1 "Playfair Display",serif;margin:0}} .who h1 em{{color:var(--red)}}
.who p{{margin:6px 0 0;color:var(--soft);font-size:14.5px}} .who .role{{color:var(--ox);font-weight:600;letter-spacing:.12em;text-transform:uppercase;font-size:11.5px;margin-top:10px}}
.stars{{display:inline-flex;gap:6px;align-items:center;margin-top:12px;font-size:13px;color:var(--ink);background:#fff;border-radius:99px;padding:6px 14px}} .stars b{{color:var(--red);letter-spacing:2px}}
.actions{{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:22px 20px 0}}
.btn{{display:flex;align-items:center;justify-content:center;gap:8px;height:52px;border-radius:99px;font-weight:600;font-size:15px;border:1.5px solid var(--ink)}}
.btn svg{{width:18px;height:18px}} .btn.primary{{background:var(--red);border-color:var(--red);color:#fff}} .btn.full{{grid-column:1/-1}}
.quick{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;padding:18px 20px 0}}
.qk{{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:12.5px;font-weight:500}}
.qk span{{width:56px;height:56px;border-radius:18px;background:#fff;display:grid;place-items:center;color:var(--ox);box-shadow:0 6px 18px -12px rgba(90,13,9,.6)}} .qk svg{{width:24px;height:24px}}
h2{{font:600 11.5px/1 Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--red);margin:30px 24px 12px}}
.links{{display:grid;gap:10px;padding:0 20px}}
.lk{{display:flex;align-items:center;gap:14px;background:#fff;border-radius:16px;padding:14px 16px;box-shadow:0 6px 18px -14px rgba(90,13,9,.6);transition:transform .15s}} .lk:active{{transform:scale(.98)}}
.lk-ic{{width:42px;height:42px;flex:none;border-radius:12px;background:var(--blush);color:var(--ox);display:grid;place-items:center}} .lk-ic svg{{width:21px;height:21px}}
.lk-tx{{flex:1;min-width:0}} .lk-tx b{{display:block;font-weight:600;font-size:15px}} .lk-tx small{{display:block;color:var(--soft);font-size:13px}}
.lk-go{{font-size:24px;color:var(--red);line-height:1}}
.pay{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;padding:0 20px}} .py{{background:#fff;border-radius:16px;padding:14px 8px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:4px;box-shadow:0 6px 18px -14px rgba(90,13,9,.6)}} .py b{{font-size:14px}} .py small{{font-size:11px;color:var(--soft);word-break:break-all}}
.paybox{{margin:22px 20px 0;background:var(--ox);border-radius:20px;padding:6px 14px 14px;color:#fff}} .paybox h2{{color:#f3c9c3;margin:16px 6px 12px}}
.payrow{{display:grid;gap:8px}} .pm{{display:flex;align-items:center;gap:14px;background:#fff;color:var(--ink);border-radius:14px;padding:12px 14px}}
.pm-b{{width:40px;height:40px;flex:none;border-radius:12px;background:var(--c);color:#fff;display:grid;place-items:center;font:700 19px/1 Inter,sans-serif}} .pm .lk-go{{color:var(--c)}}
.addr{{margin:26px 20px 0;padding:18px;background:var(--blush);border-radius:16px;font-size:14px;text-align:center}} .addr a{{text-decoration:underline;text-underline-offset:3px}}
.qr{{text-align:center;margin:26px 20px 0}} .qr img{{width:168px;height:168px;background:#fff;padding:10px;border-radius:16px}} .qr p{{font-size:13px;color:var(--soft);margin:8px 0 0}}
footer{{text-align:center;font-size:12px;color:var(--soft);margin-top:26px}}
@media (min-width:520px){{body{{padding:24px 0}} .card{{border-radius:28px;overflow:hidden;min-height:0}}}}
</style>
</head>
<body>
<main class="card">
  <div class="cover"><img src="{cover_src}" srcset="{cover_srcset}" sizes="480px" alt="Bride and bridesmaids styled by True Artistry"></div>
  <div class="mark"><img src="assets/img/logo-wordmark-dark.svg" alt="True Artistry" width="3532" height="1384"></div>
  <div class="who">
    <h1>Iliana <em>Rivera</em></h1>
    <p class="role">Owner &amp; lead artist · True Artistry</p>
    <p>Luxury bridal &amp; event hair and makeup in Orlando and across Central Florida</p>
    <a class="stars" href="{GOOGLE_URL}" rel="noopener"><b>★★★★★</b> 5.0 on Google · 37 reviews</a>
  </div>
  <div class="actions">
    <a class="btn primary full" href="inquire.html">{icon("cal")}Book your consultation</a>
    <a class="btn" href="assets/true-artistry.vcf" download="Iliana-Rivera-True-Artistry.vcf">{icon("save")}Save contact</a>
    <button class="btn" type="button" id="share" style="background:none;font:inherit;font-weight:600;cursor:pointer">{icon("share")}Share</button>
  </div>
  <section class="paybox" aria-labelledby="pay-title">
    <h2 id="pay-title">Pay your deposit or balance</h2>
    <div class="payrow">{"".join(f'<a class="pm" href="{h}" rel="noopener" style="--c:{c}"><span class="pm-b">{m}</span><span class="lk-tx"><b>Pay with {n}</b><small>{t}</small></span><span class="lk-go" aria-hidden="true">›</span></a>' for n, t, h, c, m in PAYMENTS)}</div>
  </section>
  <div class="quick">{quick}</div>
  <h2>Links</h2>
  <nav class="links" aria-label="Links">{links}</nav>
  <div class="addr"><b>Studio (by appointment)</b><br><a href="{MAPS}" rel="noopener">{ADDRESS}</a><br><a href="tel:{PHONE}">{PHONE_TXT}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></div>
  <div class="qr"><img src="assets/img/qr-links.svg" alt="QR code for true-artistry.com/links" width="168" height="168"><p>Scan to open this card</p></div>
  <footer>© True-Artistry LLC</footer>
</main>
<script>
document.getElementById('share').addEventListener('click', async () => {{
  const data = {{title: 'Iliana Rivera · True Artistry', text: 'Luxury bridal & event hair and makeup in Orlando', url: '{SITE}/links'}};
  if (navigator.share) {{ try {{ await navigator.share(data); }} catch (e) {{}} }}
  else {{ await navigator.clipboard.writeText(data.url); document.getElementById('share').lastChild.textContent = 'Link copied'; }}
}});
</script>
</body>
</html>
"""
