#!/usr/bin/env python3
"""Builds the static True Artistry site.

Edit page content in src/pages.py, shared header/footer here, then run:
    python3 build.py
Every page is written to the repository root as plain HTML (works on GitHub Pages,
Netlify, or any static host).
"""
import json
import pathlib

from src.pages import PAGES
from src.local import local_pages, CITIES, SERVICES, file_for, hub_file
from src.client import CLIENT_PAGES  # private guides for booked brides (noindex, not in sitemap)

ROOT = pathlib.Path(__file__).parent
IMAGES = json.loads((ROOT / "src" / "images.json").read_text())
MONOGRAM = (ROOT / "assets" / "img" / "logo-monogram.svg").read_text().replace(
    'aria-label="True Artistry"', 'aria-hidden="true" focusable="false"')
SITE = "https://true-artistry.com"
import hashlib
def _v(p):  # short content hash so browsers pick up new CSS/JS after each deploy
    return hashlib.md5((ROOT / p).read_bytes()).hexdigest()[:8]

NAV_LEFT = [("bridal-hair-makeup-orlando.html", "Bridal"),
            ("special-events-makeup-orlando.html", "Events & Editorial"),
            ("makeup-classes-orlando.html", "Classes"),
            ("portfolio.html", "Portfolio")]
NAV_RIGHT = [("about.html", "About"), ("faq.html", "FAQ")]

ARROW = ('<svg class="arrow" viewBox="0 0 56 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">'
         '<path d="M0 10h54M45 1l9 9-9 9"/></svg>')
CHAT = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">'
        '<path d="M4 5h16v11H9l-5 4z"/></svg>')
TEXT_HREF = "sms:+14077381155?&body=Hi%20True%20Artistry!%20My%20wedding%20is%20on%20___%20at%20___."


SIZES = json.loads((ROOT / "assets" / "img" / "photos" / "sizes.json").read_text())
# Version tag on photo URLs: browsers cache photos for hours, so a changed photo set needs new URLs.
PHOTO_V = hashlib.sha1((ROOT / "src" / "images.json").read_bytes()).hexdigest()[:8]


def img(i, w=1400):
    """Path of portfolio photo i at the closest stored width (600, 1000 or 1600)."""
    step = next((x for x in (600, 1000, 1600) if x >= w), 1600)
    return f"assets/img/photos/{i}-{step}.webp?v={PHOTO_V}"


def pic(i, alt, cls="", w=1400, eager=False, sizes="(max-width: 700px) 100vw, 60vw"):
    ow, oh = SIZES[str(i)]
    widths = {}
    for x in (600, 1000, 1600):
        widths.setdefault(min(x, ow), x)  # files wider than the original are the original size
    srcset = ", ".join(f"assets/img/photos/{i}-{x}.webp?v={PHOTO_V} {real}w" for real, x in widths.items())
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{img(i, w)}" srcset="{srcset}" sizes="{sizes}" alt="{alt}" '
            f'width="{ow}" height="{oh}" {load} decoding="async">')


def nav_items(items, current):
    return "".join(
        f'<li><a href="{h}"{" aria-current=page" if h == current else ""}>{t}</a></li>' for h, t in items)


def header(current, light):
    cls = "site-header light" if light else "site-header"
    mobile = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in
                     [("index.html", "Home")] + NAV_LEFT + NAV_RIGHT + [("inquire.html", "Check your date")])
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="{cls}">
  <nav class="nav" aria-label="Main">
    <ul>{nav_items(NAV_LEFT, current)}</ul>
    <a class="brand" href="index.html" aria-label="True Artistry home">{MONOGRAM}</a>
    <ul class="right">{nav_items(NAV_RIGHT, current)}<li><a class="btn-nav" href="inquire.html">Check your date</a></li></ul>
    <button class="menu-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu"><span></span><span></span></button>
  </nav>
</header>
<div class="mobile-menu" id="mobile-menu" aria-hidden="true" inert>
  <button class="close" type="button">Close</button>
  <ul>{mobile}</ul>
  <p class="label">407-738-1155 · info@true-artistry.com</p>
</div>"""


GHL_FORM_ID = "W8WzKOdFdFHzjn9HNEV5"
# True Artistry inquiry form in GoHighLevel (sub-account "True Artistry"). Submissions create contacts in GHL.
# Fields are edited in GHL (Sites > Forms > True Artistry Inquiry); the embed picks up changes without a rebuild.
FORM_EMBED = (f'<div class="ghl-embed"><iframe src="https://api.leadconnectorhq.com/widget/form/{GHL_FORM_ID}" '
              f'style="width:100%;height:100%;border:none;border-radius:3px" id="inline-{GHL_FORM_ID}" '
              'data-layout="{\'id\':\'INLINE\'}" data-trigger-type="alwaysShow" data-trigger-value="" '
              'data-activation-type="alwaysActivated" data-activation-value="" '
              'data-deactivation-type="neverDeactivate" data-deactivation-value="" '
              f'data-form-name="True Artistry Inquiry" data-layout-iframe-id="inline-{GHL_FORM_ID}" '
              f'data-form-id="{GHL_FORM_ID}" title="True Artistry Inquiry"></iframe>'
              '<script src="https://link.msgsndr.com/js/form_embed.js" defer></script>'
              '<noscript><p>Our inquiry form needs JavaScript. Email <a href="mailto:info@true-artistry.com">info@true-artistry.com</a> or text 407-738-1155.</p></noscript></div>')


def closing(c=None):
    c = c or {}
    eyebrow = c.get('eyebrow', 'Now booking weddings across Central Florida')
    text = c.get('text', 'Tell us your date and venue. We reply with availability and a quote within 1 business day; weekend inquiries are answered Monday.')
    return f"""<section class="band closing rounded-top" id="contact" aria-labelledby="closing-title">
  <div class="wrap">
    <span class="label eyebrow">{eyebrow}</span>
    <h2 id="closing-title">Let's check <em>your</em> date</h2>
    <p>{text}</p>
    <div class="form-card">{FORM_EMBED}</div>
    <p class="closing-alt">Prefer to text? <a href="{TEXT_HREF}">Text 407-738-1155</a></p>
  </div>
</section>"""


def footer():
    links = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV_LEFT + NAV_RIGHT + [("inquire.html", "Check your date")])
    ev = "special-events-makeup-orlando.html"
    services = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in [
        ("bridal-hair-makeup-orlando.html", "Bridal"), ("quinceanera-hair-makeup-orlando.html", "Quinceañeras"),
        ("sweet-sixteen-hair-makeup-orlando.html", "Sweet sixteens"), ("special-occasion-hair-makeup-orlando.html", "Special occasions"),
        ("corporate-hair-makeup-orlando.html", "Corporate"), ("editorial-hair-makeup-orlando.html", "Editorial"),
        ("makeup-classes-orlando.html", "Private classes")])
    more = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in [
        ("areas-we-serve.html", "Areas & venues we serve"), ("vendors.html", "Preferred vendors"),
        ("join-the-team.html", "Join the team"),
        ("privacy.html", "Privacy")])
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div>
        <img class="footer-mark" src="assets/img/logo-wordmark-light.svg" alt="True Artistry" width="320" height="137">
        <p class="footer-note">Luxury bridal hair and makeup in Orlando and across Central Florida. In studio or on location.</p>
      </div>
      <div><p class="label fh">Services</p><ul>{services}</ul></div>
      <div><p class="label fh">Explore</p><ul>{links}{more}</ul></div>
      <div><p class="label fh">Visit &amp; contact</p><ul>
        <li>7350 Futures Dr, Ste 22, Studio 10<br>Orlando, FL 32819</li>
        <li><a href="tel:+14077381155">407-738-1155</a></li>
        <li><a href="mailto:info@true-artistry.com">info@true-artistry.com</a></li>
        <li><a href="https://www.instagram.com/trueartistryteam/">Instagram @trueartistryteam</a></li>
        <li>Studio hours by appointment, 10 AM to 5 PM</li>
      </ul></div>
    </div>
    <div class="footer-bottom"><span>© <span data-year>2026</span> True-Artistry LLC. All rights reserved.</span><span>Bridal hair &amp; makeup · Orlando, FL</span></div>
  </div>
</footer>
<a class="float-text" href="{TEXT_HREF}">{CHAT}Text us</a>
<div class="mobile-bar"><a class="btn ghost" href="{TEXT_HREF}">Text me</a><a class="btn" href="inquire.html">Book your consultation</a></div>"""


BIZ_ID = f"{SITE}/#business"
_town_names = [c["name"] for c in CITIES]
SCHEMA = json.dumps([{
    "@context": "https://schema.org", "@type": "BeautySalon", "@id": BIZ_ID, "name": "True Artistry",
    "legalName": "True-Artistry LLC", "url": f"{SITE}/", "telephone": "+1-407-738-1155", "email": "info@true-artistry.com",
    "image": f"{SITE}/assets/img/og-logo.png?v=2", "logo": f"{SITE}/assets/img/og-logo.png?v=2", "priceRange": "$$",
    "address": {"@type": "PostalAddress", "streetAddress": "7350 Futures Dr, Ste 22, Studio 10",
                "addressLocality": "Orlando", "addressRegion": "FL", "postalCode": "32819", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": 28.4393782, "longitude": -81.428671},
    # Hours as shown on the Google Business Profile (by appointment). TODO: confirm with Iliana.
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "10:00", "closes": "17:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "20:30"}],
    "areaServed": [{"@type": "City", "name": n} for n in _town_names],
    "founder": {"@type": "Person", "@id": f"{SITE}/about#iliana", "name": "Iliana Rivera", "jobTitle": "Owner and lead artist"},
    "sameAs": ["https://www.instagram.com/trueartistryteam/", "https://maps.google.com/?cid=6950850715816606555",
               "https://www.weddingwire.com/reviews/the-pretty-parlor/84950b07e9135379.html",
               "https://www.theknot.com/marketplace/the-pretty-parlor-orlando-fl-2057668"]},
    {"@context": "https://schema.org", "@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/",
     "name": "True Artistry", "publisher": {"@id": BIZ_ID}}])


def service_schema(name, file, crumb):
    url = f"{SITE}/{file[:-5]}"
    return (f'\n<script type="application/ld+json">' + json.dumps([
        {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": name, "url": url,
         "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "State", "name": "Florida"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]}]) + '</script>')


def page(p):
    light = p.get("light", False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p['title']}</title>
<meta name="description" content="{p['description']}">
<link rel="canonical" href="{SITE}/{'' if p['file'] == 'index.html' else p['file']}">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{p['description']}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/{'' if p['file'] == 'index.html' else p['file']}">
<meta property="og:image" content="{SITE}/assets/img/og-logo.png?v=2">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={_v('assets/css/style.css')}">
{f'<script type="application/ld+json">{SCHEMA}</script>' if p['file'] == 'index.html' else ''}{p.get("extra_head", "")}{'<meta name="robots" content="noindex">' if p.get('noindex') else ''}
</head>
<body{' class="no-bar"' if p.get('no_bar') else ''}>
{header(p['file'], light)}
<main id="main">
{p['body'](pic, img, ARROW, TEXT_HREF)}
{'' if p.get('no_closing') else closing(p.get('closing'))}
</main>
{footer()}
<script src="assets/js/main.js?v={_v('assets/js/main.js')}" defer></script>
</body>
</html>
"""


import re as _re


def clean_urls(html):
    """Drop .html from every internal link and URL: /about instead of /about.html, ./ for home."""
    html = _re.sub(r'(href|content)="index\.html([?#][^"]*)?"', lambda m: f'{m.group(1)}="./{m.group(2) or ""}"', html)
    html = _re.sub(r'(href="(?![a-z]+:)[^"#?]+?)\.html(?=[?#"])', r"\1", html)
    html = html.replace(f"{SITE}/index.html", f"{SITE}/")
    html = _re.sub(_re.escape(SITE) + r'/([A-Za-z0-9-]+)\.html', SITE + r'/\1', html)
    return html


REDIRECTS = {  # old GoDaddy addresses -> new pages
    "portfolio-1": "portfolio", "services": "bridal-hair-makeup-orlando", "inquiry": "inquire", "blog-1": "./"}


def redirect_page(target):
    url = f"{SITE}/" if target == "./" else f"{SITE}/{target}"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Moved | True Artistry</title>
<link rel="canonical" href="{url}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace("{target}" + location.hash)</script></head>
<body><p>This page has moved. <a href="{target}">Continue to True Artistry</a>.</p></body></html>
"""


def not_found(base):
    html = page({"file": "404.html", "title": "Page not found | True Artistry", "light": True, "no_closing": False, "noindex": True,
                 "description": "This page could not be found.",
                 "body": lambda *a: '<section class="page-hero plain"><div class="inner wrap"><span class="label">404</span>'
                                    '<h1>Page not<br>found</h1><p class="muted">The page you were looking for has moved or no longer exists.</p>'
                                    '<div class="actions mt-m"><a class="btn" href="index.html">Go to the home page</a>'
                                    '<a class="btn ghost" href="areas-we-serve.html">Find your town</a></div></div></section>'})
    html = clean_urls(html).replace('<link rel="canonical" href="https://true-artistry.com/404">', "")
    # 404 can be served at any depth, so make local links absolute to the site root.
    return re.sub(r'(href|src)="(?![a-z]+:|#|/)([^"]*)"', lambda m: f'{m.group(1)}="{base}{m.group(2).lstrip("./")}"', html)


if __name__ == "__main__":
    import datetime, re, sys
    domain = "--domain" in sys.argv  # run with --domain on switch day: writes CNAME and root paths
    base = "/" if domain else "/true-artistry-website/"
    svc_schema = {"bridal-hair-makeup-orlando.html": ("Bridal hair and makeup", "Bridal"),
                  "special-events-makeup-orlando.html": ("Event and editorial hair and makeup", "Events & Editorial"),
                  "makeup-classes-orlando.html": ("Private makeup classes", "Classes")}
    for p in PAGES:
        if p["file"] in svc_schema:
            n, c = svc_schema[p["file"]]
            p["extra_head"] = p.get("extra_head", "") + service_schema(n, p["file"], c)
    all_pages = PAGES + local_pages()
    for p in all_pages:
        (ROOT / p["file"]).write_text(clean_urls(page(p)))
    for p in CLIENT_PAGES:
        (ROOT / p["file"]).write_text(clean_urls(page(p)))
    print("built", len(all_pages), "pages +", len(CLIENT_PAGES), "client guides")
    from src.card import card_page, vcard
    cover = card_page("links.html", img(1, 1000), f"{img(1, 600)} 600w, {img(1, 1000)} 1000w")
    for f in ("links.html", "card.html"):
        (ROOT / f).write_text(clean_urls(cover))
    (ROOT / "assets" / "true-artistry.vcf").write_text(vcard(), newline="")
    for old, new in REDIRECTS.items():
        (ROOT / f"{old}.html").write_text(redirect_page(new))
    (ROOT / "404.html").write_text(not_found(base))
    if domain:
        (ROOT / "CNAME").write_text("true-artistry.com\n")
    today = datetime.date.today().isoformat()
    skip = {"privacy.html"}
    urls = "".join(f"<url><loc>{SITE}/{'' if p['file'] == 'index.html' else p['file'][:-5]}</loc><lastmod>{today}</lastmod></url>"
                   for p in all_pages if p["file"] not in skip)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                      f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
