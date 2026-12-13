"""Client experience pages: what a bride receives between booking and the wedding day.

Four guides plus a hub, sent by link after the agreement is signed. They are noindex,
kept out of the menu and the sitemap, and numbered /01 to /04 like a little series:

  bride.html                 hub: "Your True Artistry experience"
  bride-preview.html         /01 Preview (trial) preparation + questionnaire
  bride-final-details.html   /02 Final details form (venue, times, vendors, party)
  bride-party.html           /03 Bridal party guide (forward to bridesmaids)
  bride-morning.html         /04 Wedding morning prep & schedule

The two forms go to GoHighLevel: paste each GHL form's ID into GHL_FORMS below and rebuild.
The page then shows the GHL form (answers land on the bride's contact and GHL emails the
studio); the printed/PDF version keeps the branded paper form. With no ID, the page shows
the branded form, which opens an email to the studio. Setup steps: docs/ghl-guide-forms.md.
Facts come from the bridal page and FAQ. Items marked TODO need Iliana's confirmation.
"""

GUIDES = [
    ("bride-preview.html", "01", "Preview preparation"),
    ("bride-final-details.html", "02", "Final details"),
    ("bride-party.html", "03", "Bridal party guide"),
    ("bride-morning.html", "04", "Wedding morning"),
]


def _guide_nav(current):
    items = "".join(
        f'<li><a href="{f}"{" aria-current=page" if f == current else ""}><span>/{n}</span>{t}</a></li>'
        for f, n, t in GUIDES)
    return f'<nav class="guide-nav" aria-label="Your bridal guides"><ul><li><a href="bride.html"{" aria-current=page" if current == "bride.html" else ""}><span>&#8962;</span>Overview</a></li>{items}</ul></nav>'


def _next(current):
    files = [g[0] for g in GUIDES]
    i = files.index(current)
    if i + 1 < len(files):
        f, n, t = GUIDES[i + 1]
        return f'<a class="guide-next" href="{f}"><span class="label">Next · /{n}</span><span class="h-md">{t}</span></a>'
    return '<a class="guide-next" href="bride.html"><span class="label">All done</span><span class="h-md">Back to your guides</span></a>'


def _hero(pic, photo, alt, num, title, sub):
    return f"""<section class="page-hero guide-hero">
  {pic(photo, alt, w=2000, eager=True)}
  <div class="inner wrap"><span class="label">Your True Artistry experience · /{num}</span><h1>{title}</h1><p>{sub}</p></div>
</section>"""


def _field(label, name, kind="text", full=False, req=False, hint="", opts=None, ph=""):
    star = ' <span class="req">*</span>' if req else ""
    r = " required" if req else ""
    fid = "f-" + "".join(c if c.isalnum() else "-" for c in name.lower()).strip("-")
    h = f'<span class="hint">{hint}</span>' if hint else ""
    p = f' placeholder="{ph}"' if ph else ""
    if kind == "textarea":
        ctl = f'<textarea id="{fid}" name="{name}"{r}{p}></textarea>'
    elif kind == "select":
        ctl = f'<select id="{fid}" name="{name}"{r}><option value="">Choose one</option>' + "".join(f"<option>{o}</option>" for o in opts) + "</select>"
    else:
        ctl = f'<input id="{fid}" name="{name}" type="{kind}"{r}{p}>'
    return f'<div class="field{" full" if full else ""}"><label for="{fid}">{label}{star}</label>{h}{ctl}</div>'


def _fieldset(legend, fields):
    return f'<fieldset class="form-set"><legend class="h-md">{legend}</legend><div class="form-grid">{"".join(fields)}</div></fieldset>'


# GoHighLevel form IDs (Sites > Forms > the form > Integrate: the ID in the embed URL).
GHL_FORMS = {
    "preview-form": "rICOHu3E1hhdXc0OvwdY",   # "True Artistry Preview Questionnaire"
    "details-form": "jQnfcR1AEg1KoeTVdPSg",   # "True Artistry Final Details"
}


def _ghl_embed(form_id, name):
    """GHL inline form embed, same setup as the inquiry form in build.py."""
    return (f'<div class="ghl-embed ghl-guide"><iframe src="https://api.leadconnectorhq.com/widget/form/{form_id}" '
            f'style="width:100%;height:100%;border:none;border-radius:3px" id="inline-{form_id}" '
            'data-layout="{\'id\':\'INLINE\'}" data-trigger-type="alwaysShow" data-trigger-value="" '
            'data-activation-type="alwaysActivated" data-activation-value="" '
            'data-deactivation-type="neverDeactivate" data-deactivation-value="" '
            f'data-form-name="{name}" data-layout-iframe-id="inline-{form_id}" '
            f'data-form-id="{form_id}" title="{name}"></iframe>'
            '<script src="https://link.msgsndr.com/js/form_embed.js" defer></script>'
            '<noscript><p>This form needs JavaScript. Email <a href="mailto:info@true-artistry.com">info@true-artistry.com</a> or text 407-738-1155.</p></noscript></div>')


def _form(fid, subject, thanks, sets, button):
    ghl = GHL_FORMS.get(fid)
    embed = _ghl_embed(ghl, subject) if ghl else ""
    cls = "client-form has-ghl" if ghl else "client-form"
    return embed + f"""<form class="{cls}" id="{fid}" data-subject="{subject}" data-thanks="{thanks}" novalidate>
  {"".join(sets)}
  <div class="actions mt-m"><button class="btn" type="submit">{button}</button></div>
  <p class="form-status" role="status" aria-live="polite"></p>
</form>"""


def hub(pic, img, ARROW, TEXT):
    cards = "".join(f"""<a class="guide-card" href="{f}"><span class="guide-num">/{n}</span><h3>{t}</h3><p>{d}</p><span class="text-link">{c}</span></a>"""
                    for (f, n, t), d, c in zip(GUIDES, [
                        "How to arrive at your preview and the questions that help us understand the look you love.",
                        "Every detail of your day in one place: venue, times, vendors and your party.",
                        "Forward this to your bridesmaids and moms. What to bring, how to prep and when they're in the chair.",
                        "Your countdown, how to set up the getting-ready room, and what happens on the morning.",
                    ], ["Get ready", "Fill it in", "Share with your party", "Read your morning guide"]))
    return f"""
<section class="page-hero">
  {pic(11, "Bride smiling into the mirror after her makeup", w=2000, eager=True)}
  <div class="inner wrap"><span class="label">Welcome to True Artistry</span><h1>Your bridal<br><em>experience</em></h1><p>You're booked. From here to your wedding morning, everything you need is in these four guides, so you always know what comes next.</p></div>
</section>
<section class="sheet" aria-labelledby="hub-title">
  <div class="wrap">
    <span class="label eyebrow">From booking to "I do"</span>
    <h2 id="hub-title" class="statement h-xl">Thought <em>of</em> everything</h2>
    <div class="guide-grid">{cards}</div>
  </div>
</section>
<section class="band paper" aria-labelledby="when-title">
  <div class="wrap">
    <span class="label eyebrow">What happens when</span>
    <h2 id="when-title" class="h-lg">Your <em>timeline</em> with us</h2>
    <ol class="steps">
      <li><h3>Booked</h3><p>Your signed agreement and reservation fee secure your date.</p></li>
      <li><h3>Preview</h3><p>Your trial with your wedding-day artist. One look per trial.</p></li>
      <li><h3>Final details</h3><p>Send us your venue, times, vendors and party list.</p></li>
      <li><h3>Your schedule</h3><p>Arrives 3 to 4 weeks before the wedding for your approval.</p></li>
      <li><h3>7 days out</h3><p>Your balance is due. Then you relax; we've got the morning.</p></li>
    </ol>
  </div>
</section>
{_help()}
"""


def _help():
    return f"""<section class="band blush" aria-labelledby="help-title">
  <div class="narrow center">
    <span class="label eyebrow">Questions?</span>
    <h2 id="help-title" class="h-lg">We're <em>here</em></h2>
    <p class="mt-s">Text or call <a href="tel:+14077381155">407-738-1155</a>, or email <a href="mailto:info@true-artistry.com">info@true-artistry.com</a>. We reply within 1 business day.</p>
  </div>
</section>"""


def preview(pic, img, ARROW, TEXT):
    f = "bride-preview.html"
    form = _form("preview-form", "Preview questionnaire", "Thank you. Your artist will read this before your preview.", [
        _fieldset("About you", [
            _field("Your name", "Name", req=True), _field("Wedding date", "Wedding date", "date", req=True),
            _field("Email", "Email", "email", req=True), _field("Phone", "Phone", "tel"),
            _field("Preview date", "Preview date", "date", hint="If it's booked already."),
            _field("Services at your preview", "Preview services", "select", opts=["Hair and makeup", "Makeup only", "Hair only"]),
        ]),
        _fieldset("The look you love", [
            _field("Describe your dream look in a few words", "Dream look", full=True, ph="e.g. soft and glowing, a little sculpted, nude lip"),
            _field("How do you usually wear makeup?", "Everyday makeup", "select", opts=["Little to none", "Natural, every day", "Full glam, often", "It depends"]),
            _field("Glam level for the wedding", "Glam level", "select", opts=["Natural, just me glowing", "Soft glam", "Full glam", "Not sure yet, help me decide"]),
            _field("Hair: up, half-up or down?", "Hair style", "select", opts=["Updo", "Half-up", "Down", "Not sure yet"]),
            _field("Lashes", "Lashes", "select", opts=["Wispy and natural", "Full and fluttery", "Dramatic", "No strip lashes"]),
            _field("Links to inspiration photos", "Inspiration links", "textarea", full=True, hint="Pinterest board, Instagram posts or screenshots you'll bring. 3 to 5 is perfect."),
            _field("Anything you never want", "Never want", "textarea", full=True, ph="e.g. heavy contour, glitter, a dark lip"),
        ]),
        _fieldset("Your skin and hair", [
            _field("Skin type", "Skin type", "select", opts=["Dry", "Oily", "Combination", "Normal", "Sensitive"]),
            _field("Allergies or sensitivities", "Allergies", hint="Products, ingredients, latex, lash glue."),
            _field("Hair length and texture", "Hair texture", ph="e.g. shoulder length, fine, wavy"),
            _field("Extensions or clip-ins?", "Extensions", "select", opts=["No", "Yes, I'll bring them", "Thinking about it"]),
        ]),
        _fieldset("Your wedding style", [
            _field("Dress neckline and style", "Dress", full=True, hint="A photo of your dress helps us balance hair and makeup."),
            _field("Veil, hairpiece or accessories", "Accessories", full=True, hint="Please bring them to your preview."),
            _field("Wedding colors and season", "Colors"),
            _field("Indoor or outdoor ceremony?", "Ceremony setting", "select", opts=["Indoor", "Outdoor", "Both"]),
        ]),
    ], "Send to my artist")
    return f"""
{_hero(pic, 10, "Artist applying lip color to a bride in her robe", "01", "Preview<br><em>preparation</em>", "Before you sit in our chair, you'll know exactly what to expect. Less time in the consultation, more time creating your look.")}
<section class="sheet" aria-labelledby="pv-title">
  <div class="wrap">{_guide_nav(f)}
    <div class="split mt-m">
      <div>
        <span class="label eyebrow">Your preview</span>
        <h2 id="pv-title" class="h-lg">Arrive <em>ready</em></h2>
        <p class="mt-s">Your preview (trial) is done by the same artist who will style you on your wedding morning. It's where we find your look together, so a little prep goes a long way.</p>
        <ul class="checklist">
          <li>Arrive with a freshly cleansed face: no makeup, no heavy moisturizer.</li>
          <li>Arrive with clean, dry hair. If your hair is naturally textured and you won't wear your natural curl, come relaxed or blown out.</li>
          <li>Wear a button-front or zip top so you can change without touching your hair or makeup.</li>
          <li>Bring your veil, hairpiece or accessories, and a photo of your dress.</li>
          <li>Bring 3 to 5 inspiration photos of looks you love, and any you don't.</li>
          <li>Bring your favorite lipstick if you want us to work it into the look.</li>
          <li>Plan to take photos in natural light and in flash before you leave.</li>
        </ul>
      </div>
      <figure>{pic(107, "Bride laughing in the makeup chair while getting ready")}</figure>
    </div>
  </div>
</section>
<section class="band paper" aria-labelledby="pvk-title">
  <div class="wrap">
    <span class="label eyebrow">Good to know</span>
    <h2 id="pvk-title" class="h-lg">How <em>it</em> works</h2>
    <ol class="steps three">
      <li><h3>One look</h3><p>Each preview is one look. Want to compare two? We can book back-to-back trial looks, each at the trial price.</p></li>
      <li><h3>Timing</h3><p>Most brides book their preview 1 to 3 months before the wedding, once the dress and hair color are decided.</p></li>
      <li><h3>Same artist</h3><p>The artist at your preview is the artist on your wedding morning. Nothing is left to chance.</p></li>
    </ol>
    <!-- TODO: confirm the preview timing guidance and preview length with Iliana. -->
  </div>
</section>
<section class="band" aria-labelledby="pq-title">
  <div class="narrow">
    <span class="label eyebrow">Before your preview</span>
    <h2 id="pq-title" class="h-lg">Tell us <em>about</em> you</h2>
    <p class="mt-s">Fill this in at least 3 days before your preview. Your artist reads it ahead of time, so you walk in already understood.</p>
    {form}
    {_next(f)}
  </div>
</section>
{_help()}
"""


def final_details(pic, img, ARROW, TEXT):
    f = "bride-final-details.html"
    form = _form("details-form", "Final wedding details", "Thank you. We have everything we need to build your schedule.", [
        _fieldset("The couple", [
            _field("Bride's name", "Bride", req=True), _field("Partner's name", "Partner"),
            _field("Email", "Email", "email", req=True), _field("Phone", "Phone", "tel", req=True),
            _field("Wedding date", "Wedding date", "date", req=True, full=True),
        ]),
        _fieldset("Where we're getting ready", [
            _field("Getting-ready location name", "Getting ready location", req=True, ph="Hotel, home or venue suite"),
            _field("Room or suite number", "Room"),
            _field("Getting-ready address", "Getting ready address", full=True, req=True),
            _field("Parking and access notes", "Parking", "textarea", full=True, hint="Where should artists park? Gate code, valet, loading area?"),
            _field("Day-of contact (not the bride)", "Day-of contact", hint="Name and phone of a bridesmaid, mom or planner."),
        ]),
        _fieldset("Times", [
            _field("Photographer arrives", "Photographer arrival", "time"),
            _field("First look (if any)", "First look", "time"),
            _field("Ceremony starts", "Ceremony time", "time", req=True),
            _field("Time you need to be dressed", "Dressed by", "time", hint="We'll work backward from this."),
            _field("Ceremony venue", "Ceremony venue"), _field("Reception venue", "Reception venue"),
        ]),
        _fieldset("Your vendors", [
            _field("Photographer (name and Instagram)", "Photographer"), _field("Videographer", "Videographer"),
            _field("Planner or coordinator", "Planner"), _field("Planner phone", "Planner phone", "tel"),
        ]),
        _fieldset("Your party", [
            _field("Number of people for hair", "Hair count", "number"),
            _field("Number of people for makeup", "Makeup count", "number"),
            _field("Who's getting ready with you?", "Party list", "textarea", full=True,
                   hint="One person per line: name, role (bridesmaid, mom, flower girl), and hair, makeup or both."),
            _field("Anyone who needs to be done first or last?", "Order notes", "textarea", full=True,
                   hint="e.g. Mom has to leave early, flower girl last, the bride is always last."),
            _field("Anything else we should know", "Notes", "textarea", full=True),
        ]),
    ], "Send my details")
    return f"""
{_hero(pic, 12, "Artist placing a bride's veil by the window", "02", "Final<br><em>details</em>", "Every detail of your day, in one beautiful place. No more digging through emails for the venue address or the photographer's name.")}
<section class="sheet" aria-labelledby="fd-title">
  <div class="narrow">{_guide_nav(f)}
    <span class="label eyebrow mt-m">Fill it in once</span>
    <h2 id="fd-title" class="h-lg">Your wedding <em>day</em> details</h2>
    <p class="mt-s">Please send this <strong>6 weeks before the wedding</strong>. Our scheduling team uses it to build your timeline, which you'll receive 3 to 4 weeks before the day for approval. Headcount changes are welcome up to 90 days out; after that a 30% fee applies to dropped services.</p>
    <!-- TODO: confirm the 6-week deadline with Iliana. -->
    {form}
    {_next(f)}
  </div>
</section>
{_help()}
"""


def party(pic, img, ARROW, TEXT):
    f = "bride-party.html"
    return f"""
{_hero(pic, 46, "Bride and bridesmaids in green robes laughing while getting ready", "03", "Bridal party<br><em>guide</em>", "For everyone getting ready with you. Forward this page to your bridesmaids, moms and anyone in the chair, so you don't have to pass on a single message.")}
<section class="sheet" aria-labelledby="bp-title">
  <div class="wrap">{_guide_nav(f)}
    <div class="split mt-m">
      <div>
        <span class="label eyebrow">Hello, bridal party</span>
        <h2 id="bp-title" class="h-lg">You're <em>in</em> good hands</h2>
        <p class="mt-s">We're so happy to be part of this day with you. Everyone getting ready with the bride gets the same high-end experience, and a few small things from you make the whole morning run on time.</p>
        <p>Plan on about <strong>45 minutes for hair</strong> and <strong>45 minutes for makeup</strong> per person. Every adult makeup application includes complimentary lashes.</p>
      </div>
      <figure>{pic(49, "Bridal party getting hair and makeup done in the studio")}</figure>
    </div>
  </div>
</section>
<section class="band paper" aria-labelledby="bring-title">
  <div class="wrap">
    <div class="two-lists">
      <div>
        <span class="label eyebrow">Please do</span>
        <h2 id="bring-title" class="h-lg">Come <em>ready</em></h2>
        <ul class="checklist">
          <li><strong>Clean, completely dry hair.</strong> Washed the day before or that morning and fully dried. Wet or damp hair can't be styled.</li>
          <li><strong>A freshly cleansed face,</strong> with a light moisturizer only.</li>
          <li><strong>A button-front or zip top</strong> so nothing goes over your head after.</li>
          <li><strong>Your lip color</strong> for touch-ups through the day.</li>
          <li>Any hair accessories you're wearing.</li>
          <li>Be ready <strong>15 minutes before</strong> your time in the chair.</li>
        </ul>
      </div>
      <div>
        <span class="label eyebrow">Please skip</span>
        <h2 class="h-lg">Myths <em>to</em> leave home</h2>
        <ul class="checklist no">
          <li><strong>"Dirty hair styles better."</strong> Not with us. Clean, dry hair holds curl and shine best; we add the grip.</li>
          <li><strong>Oils, serums or leave-ins</strong> on the morning. They stop curls from holding.</li>
          <li><strong>Steamers near styled hair.</strong> Steam the dresses in another room; humidity drops curls in minutes.</li>
          <li>New skincare, peels or a facial in the last week.</li>
          <li>Heavy self-tan the night before. It can transfer onto the gown.</li>
        </ul>
      </div>
    </div>
  </div>
</section>
<section class="band" aria-labelledby="skin-title">
  <div class="wrap">
    <span class="label eyebrow">Skin prep</span>
    <h2 id="skin-title" class="h-lg">The <em>week</em> before</h2>
    <ol class="steps three">
      <li><h3>Hydrate</h3><p>Water and sleep do more for your skin than any product in the last week.</p></li>
      <li><h3>Brows &amp; waxing</h3><p>Have brows groomed and any waxing done 5 to 7 days before, not the day before.</p></li>
      <li><h3>Keep it simple</h3><p>Stick to your usual routine. The wedding week is not the time to try a new mask.</p></li>
    </ol>
  </div>
</section>
<section class="band blush" aria-labelledby="order-title">
  <div class="narrow">
    <span class="label eyebrow">On the morning</span>
    <h2 id="order-title" class="h-lg">Who goes <em>when</em></h2>
    <p class="mt-s">Your time in the chair is on the schedule the bride approves 3 to 4 weeks before. We keep everyone on time, so please stay close and be ready when it's your turn. The bride is usually styled last so she's freshest for photos.</p>
    <p>Moms and anyone with an early commitment: tell the bride so we can put you first.</p>
    {_next(f)}
  </div>
</section>
{_help()}
"""


def morning(pic, img, ARROW, TEXT):
    f = "bride-morning.html"
    countdown = [
        ("3 months", "Try a facial", "If you want a facial, try one now to see how your skin reacts."),
        ("6 weeks", "Final details", 'Send your <a href="bride-final-details.html">final details</a> so we can build your schedule.'),
        ("3 to 4 weeks", "Your schedule", "Our scheduling team sends your personalized timeline for approval."),
        ("7 days", "Balance & brows", "Your balance is due. Brows and waxing done. Last facial, if any."),
        ("The night before", "Wash & rest", "Wash and fully dry your hair. Hydrate, lay out your button-front top, sleep."),
        ("The morning", "Breathe", "Clean face, dry hair, a real breakfast. We'll take it from here."),
    ]
    cd = "".join(f'<li><span class="label">{w}</span><h3>{t}</h3><p>{d}</p></li>' for w, t, d in countdown)
    return f"""
{_hero(pic, 9, "Mother of the bride helping her daughter into her lace gown", "04", "Your wedding<br><em>morning</em>", "Your morning, mapped out and calm. A personalized schedule, a countdown of skin and prep tips, and how to set up your space before we arrive.")}
<section class="sheet" aria-labelledby="cd-title">
  <div class="wrap">{_guide_nav(f)}
    <span class="label eyebrow mt-m">The countdown</span>
    <h2 id="cd-title" class="statement h-xl">Your morning <em>at a</em> glance</h2>
    <ol class="countdown">{cd}</ol>
  </div>
</section>
<section class="band dark" aria-labelledby="room-title">
  <div class="wrap split">
    <div>
      <span class="label eyebrow">Set up your space</span>
      <h2 id="room-title" class="h-lg">Before <em>we</em> arrive</h2>
      <ul class="checklist">
        <li>A table and a chair for each artist, close to a <strong>window with natural light</strong>.</li>
        <li>A power outlet within reach of each station.</li>
        <li>Clear space for setup, away from food, drinks and flowers.</li>
        <li>Dress steaming in a <strong>different room</strong> from hair.</li>
        <li>Room temperature cool. Heat and humidity are the enemies of a long-lasting look.</li>
        <li>A clean, tidy corner for photos of you getting ready.</li>
      </ul>
    </div>
    <figure>{pic(48, "Bridal party in matching pajamas, getting ready together")}</figure>
  </div>
</section>
<section class="band" aria-labelledby="flow-title">
  <div class="wrap">
    <span class="label eyebrow">On the day</span>
    <h2 id="flow-title" class="h-lg">What happens <em>next</em></h2>
    <ol class="steps">
      <li><h3>Arrival</h3><p>Your artists arrive at the time on your schedule and set up where you're getting ready.</p></li>
      <li><h3>Your party</h3><p>Everyone goes in the order on the schedule. Hair or makeup first, whatever suits your day.</p></li>
      <li><h3>You</h3><p>You're usually styled last, so you're freshest when the photographer arrives.</p></li>
      <li><h3>Into the dress</h3><p>We help with the final touches: veil, hairpiece, a last powder.</p></li>
      <li><h3>Touch-ups</h3><p>Depending on your package, your artist stays for touch-ups. Your touch-up kit goes with you.</p></li>
    </ol>
  </div>
</section>
<section class="band paper" aria-labelledby="sched-title">
  <div class="narrow">
    <span class="label eyebrow">Your schedule</span>
    <h2 id="sched-title" class="h-lg">Timed <em>to</em> the minute</h2>
    <p class="mt-s">Your personalized schedule arrives 3 to 4 weeks before the wedding. Here's how a morning can look for a 4:00 PM ceremony and a party of six (four bridesmaids, mom and the bride), with one hair artist and one makeup artist:</p>
    <table class="schedule">
      <caption class="sr-only">Sample wedding morning schedule</caption>
      <thead><tr><th scope="col">Time</th><th scope="col">What's happening</th></tr></thead>
      <tbody>
        <tr><td>9:00 AM</td><td>Artists arrive and set up</td></tr>
        <tr><td>9:15 AM</td><td>Bridesmaids begin, one in hair and one in makeup, rotating every 45 minutes</td></tr>
        <tr><td>12:15 PM</td><td>Mother of the bride</td></tr>
        <tr><td>1:00 PM</td><td>Bride: hair, then makeup at 1:45</td></tr>
        <tr><td>2:00 PM</td><td>Photographer arrives for detail shots</td></tr>
        <tr><td>2:30 PM</td><td>Into the dress, veil and final touches</td></tr>
        <tr><td>3:00 PM</td><td>First look and portraits</td></tr>
        <tr><td>4:00 PM</td><td>Ceremony</td></tr>
      </tbody>
    </table>
    <p class="muted mt-s">An example only. Your real times depend on your party, services and artists.</p>
    {_next(f)}
  </div>
</section>
{_help()}
"""


_COMMON = {"light": False, "no_closing": True, "no_bar": True, "noindex": True}
CLIENT_PAGES = [dict(_COMMON, **p) for p in [
    {"file": "bride.html", "title": "Your Bridal Experience | True Artistry", "body": hub,
     "description": "Your guides from booking to your wedding morning with True Artistry."},
    {"file": "bride-preview.html", "title": "Preview Preparation | True Artistry", "body": preview,
     "description": "How to prepare for your bridal hair and makeup preview with True Artistry."},
    {"file": "bride-final-details.html", "title": "Final Details | True Artistry", "body": final_details,
     "description": "Send True Artistry the final details of your wedding day."},
    {"file": "bride-party.html", "title": "Bridal Party Guide | True Artistry", "body": party,
     "description": "What your bridal party should bring and how to prepare for hair and makeup."},
    {"file": "bride-morning.html", "title": "Your Wedding Morning | True Artistry", "body": morning,
     "description": "Your wedding morning countdown, room setup and schedule with True Artistry."},
]]
