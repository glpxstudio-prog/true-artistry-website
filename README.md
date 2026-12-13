# True Artistry website

A static website for True Artistry, luxury bridal hair and makeup in Orlando and Central Florida. Its structure follows the website outline. The look is an original editorial design inspired by the Martini Showit template: oversized serif type over full-bleed photography, a split menu with the TA monogram in the middle, rounded content sheets and bold color bands.

## Pages

| File | Page |
| --- | --- |
| `index.html` | Home |
| `bridal-hair-makeup-orlando.html` | Bridal |
| `special-events-makeup-orlando.html` | Events & Production |
| `makeup-classes-orlando.html` | Private classes |
| `portfolio.html` | Portfolio (106 images in 7 sections) |
| `about.html` | About Iliana and the studio |
| `faq.html` | FAQ and policies |
| `inquire.html` | Check your date (inquiry form) |
| `areas-we-serve.html` | Areas and venues |
| `join-the-team.html` | Join the team |
| `privacy.html` | Privacy (placeholder) |

**Client guides** (private, noindex, not in the menu or sitemap; send the link after booking). Content in `src/client.py`:

| File | Guide |
| --- | --- |
| `bride.html` | Hub: your bridal experience |
| `bride-preview.html` | /01 Preview preparation + questionnaire form |
| `bride-final-details.html` | /02 Final details form |
| `bride-party.html` | /03 Bridal party guide |
| `bride-morning.html` | /04 Wedding morning prep & schedule |

**PDF versions** live in `assets/guides/` (one per guide, plus `true-artistry-bridal-guides.pdf` with all of them). Rebuild them after any change with `python3.12 build.py && python3.12 scripts/make_guide_pdfs.py` (needs Google Chrome). On paper, dropdowns become tick boxes.

The two forms open an email to the studio until `data-endpoint` is set on the `<form>` (for example a GoHighLevel webhook).

## Editing

The HTML pages are generated. Change content in `src/pages.py`, and change the shared header, footer and head in `build.py`. Then run:

```
python3 build.py
```

Styles live in `assets/css/style.css`, and behavior (header, menu, form) lives in `assets/js/main.js`.

## Brand

- **Logo:** `assets/img/logo-wordmark*.svg` (editorial wordmark) and `logo-monogram.svg` (TA monogram), vector-traced from `logo-source.png`.
- **Fonts:** Playfair Display (display) and Inter (text and labels), both free Google Fonts.
- **Colors:**
  - Near-black `#1B1B1B`, paper `#FAF7F4`, cream `#F3EBE6`, oxblood `#5A0D09` for dark bands.
  - Signature red `#DD1D13` for buttons, the closing band and big accents (4.9:1 with white).
  - Deep red `#C41810` for small red text on paper or cream (5.1:1 or better).
  - Soft red `#F39A92` for small text on dark bands.

## Licensing note

No Martini template code, fonts or stock images are used. Tonic's license limits those to the Showit template. Every photo is True Artistry's own portfolio work.

## Before launch

1. **Images:** done. Photos come from the "True Artistry Wedding Pictures Website" Dropbox folder. `src/images.json` lists each one (id, Dropbox file, category, alt text); `python3 scripts/import_photos.py` rebuilds the WebP files in `assets/img/photos`.
2. **Inquiry form:** set `data-endpoint` on `#inquiry-form` in `src/pages.py` to a form service (e.g. Formspree). Until then, the form opens the visitor's email app.
3. **Reviews:** add 4 to 6 real reviews (TODO in `home()`), with permission.
4. **Facts to confirm:**
   - Years in business
   - Rating and review counts
   - "From" prices
   - Trial price
   - Travel fee
   - Whether 407-738-1155 receives texts
   - Spanish-language service
5. **Join the team:** link the Independent Contractor agreement PDF.
6. **Privacy:** replace the placeholder page with the full privacy policy.
7. **Iliana's photo:** add a portrait of Iliana to the About page and the "Meet the artist" block. Those spots use portfolio work for now.

## Hosting

Works on any static host: GitHub Pages, Netlify, Cloudflare Pages or Vercel. Point true-artistry.com at the host when ready.

## City pages

`src/local.py` generates a page for each service in each city (Orlando, Winter Park, Lake Nona,
Windermere, Kissimmee, Winter Garden, Lake Mary, Sanford) plus a hub page per city, and `build.py`
writes `sitemap.xml` and `robots.txt`. To add a city, add an entry to `CITIES` with its own intro,
planning tip, photo spots and one line per service. Keep the copy specific to the town: near-identical
city pages can be treated as doorway pages by Google. Real reviews and photos from each town make them stronger.
