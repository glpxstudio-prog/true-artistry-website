"""Page content for the True Artistry site. Each page: file, title, description, body().

body(pic, img, ARROW, TEXT) returns the page's HTML between header and closing band.
Facts here come from the current true-artistry.com. Items marked TODO need Iliana's
confirmation before launch (see README).
"""
import json, pathlib

IMAGES = json.loads((pathlib.Path(__file__).parent / "images.json").read_text())


PACKAGES = """    <div class="packages">
      <article class="package">
        <div><h3>The O'Natural</h3><span class="label tag">For the bride who wants to look like herself, glowing</span></div>
        <div><p>You, with a subtle radiance and a gentle glow.</p><ul><li>Consultation and timeline coordination</li><li>Airbrush or traditional foundation, with lashes</li><li>Bridal hairstyling</li><li>Touch-up kit</li></ul><a class="text-link" href="inquire.html">Check your date</a></div>
      </article>
      <article class="package">
        <div><h3>A Touch of Glam</h3><span class="label tag">Soft glam for you and your "I do" crew</span></div>
        <div><p>Sculpted, highlighted and timeless, so you look flawless in every photo.</p><ul><li>Consultation and timeline coordination</li><li>Airbrush or traditional foundation, with lashes</li><li>Bridal hairstyling</li><li>Touch-up and aftercare kit</li><li>Artist touch-ups for 1 hour after services</li></ul><a class="text-link" href="inquire.html">Check your date</a></div>
      </article>
      <article class="package">
        <div><h3>Make a Statement</h3><span class="label tag">Full glam for the confident, extravagant bride</span></div>
        <div><p>Stand out from the crowd, with an artist on hand through your ceremony.</p><ul><li>Consultation and timeline coordination</li><li>Airbrush or traditional foundation, lashes and a makeup punch-up</li><li>Bridal hairstyling, 2 looks</li><li>Touch-up and aftercare kit</li><li>Artist stays for touch-ups until the end of the ceremony</li></ul><a class="text-link" href="inquire.html">Check your date</a></div>
      </article>
    </div>
    <p class="terms"><strong>Booking terms.</strong> A signed agreement and reservation fee secure your date. The balance is due 7 days before. 20% gratuity is included. No hidden fees. <a href="faq.html#policies">Full policies</a></p>"""


def home(pic, img, ARROW, TEXT):
    from src.reviews import block as REVIEWS
    return f"""
<section class="hero" aria-label="True Artistry">
  <div class="hero-stage">
    <figure>{pic(1, "Bride in a pearl-edged veil with radiant soft glam and a blush rose bouquet", w=1000, eager=True, sizes="(max-width: 700px) 100vw, 34vw")}<figcaption class="label">Bridal</figcaption></figure>
    <figure>{pic(53, "Quinceañera in a teal and gold gown with a tiara and soft glam", w=1000, eager=True, sizes="(max-width: 700px) 100vw, 34vw")}<figcaption class="label">Quinceañeras</figcaption></figure>
    <figure>{pic(89, "Editorial portrait with a classic red lip and long waves in dramatic light", w=1000, eager=True, sizes="(max-width: 700px) 100vw, 34vw")}<figcaption class="label">Editorial</figcaption></figure>
    <div class="hero-copy">
      <h1 class="hero-mark"><img src="assets/img/logo-wordmark-light.svg" alt="True Artistry" width="1100" height="471"><span class="visually-hidden"> Luxury Bridal Hair &amp; Makeup in Orlando</span></h1>
      <p class="hero-tag label">Bridal hair &amp; makeup · Orlando &amp; Central Florida</p>
      <div class="actions hero-cta"><a class="btn light" href="inquire.html">Check your date</a><a class="btn ghost" href="portfolio.html">See the work</a></div>
    </div>
  </div>
</section>

<section class="sheet" aria-labelledby="intro-title">
  <div class="wrap center">
    <span class="label eyebrow">Hello, beauties</span>
    <h2 id="intro-title" class="statement reveal">You, at your<br>most <em>radiant</em></h2>
    <p class="intro reveal">Getting ready for a wedding can be stressful. We make it calm. Our artists design hair and makeup around <strong>your</strong> features, then make it last from the first look to the last dance, in studio or wherever you are getting ready.</p>
    <div class="values" aria-label="Our values"><span>TRUE</span><span>AUTHENTIC</span><span>ARTISTRY</span></div>
    <div class="float-pair">
      <figure>{pic(2, "Bride with a sleek updo, glowing skin and a calla lily bouquet")}</figure>
      <figure>{pic(10, "Artist applying lip color to a bride in her robe")}</figure>
    </div>
  </div>
</section>

<section class="band" aria-labelledby="links-title">
  <div class="wrap">
    <h2 id="links-title" class="label">Start here</h2>
    <div class="link-rows">
      <a class="link-row" href="bridal-hair-makeup-orlando.html"><div><h3>Bridal</h3><span class="sub">Packages, your bridal party and your trial</span></div>{ARROW}</a>
      <a class="link-row" href="special-events-makeup-orlando.html"><div><h3>Events &amp; Editorial</h3><span class="sub">Quinceañeras, sweet sixteens, special occasions, corporate and editorial</span></div>{ARROW}</a>
      <a class="link-row" href="makeup-classes-orlando.html"><div><h3>Private Classes</h3><span class="sub">Learn pro techniques with the products you own</span></div>{ARROW}</a>
      <a class="link-row" href="portfolio.html"><div><h3>The Portfolio</h3><span class="sub">Bridal, beauty, editorial and SFX work</span></div>{ARROW}</a>
    </div>
  </div>
</section>

<section class="photo-band" aria-labelledby="band-title">
  {pic(41, "Bride with her bridesmaids in emerald gowns", w=2000)}
  <div class="inner wrap">
    <h2 id="band-title" class="stagger"><span>Flawless</span><span>from vows</span><span>to last dance</span></h2>
    <p>Long-wear, HD-ready makeup and hair that holds through Florida heat. Airbrush or traditional, with lashes included on every adult makeup application.</p>
  </div>
</section>

<section class="band" aria-label="Recent brides">
  <div class="wrap strip">
    <figure>{pic(33, "Bride with natural curls and a lace veil beside her groom")}<figcaption>Natural glam</figcaption></figure>
    <figure>{pic(6, "Bride with crystal hair pins, a shimmering lid and a red lip")}<figcaption>Classic red lip</figcaption></figure>
    <figure>{pic(17, "Bride with a lace train and veil, soft updo and bouquet")}<figcaption>Soft glam</figcaption></figure>
  </div>
</section>

<section class="band paper" aria-labelledby="pk-title">
  <div class="wrap">
    <span class="label eyebrow">Bridal packages</span>
    <h2 id="pk-title" class="statement h-xl">Choose <em>your</em> look</h2>
    {PACKAGES}
  </div>
</section>

<section class="work-band" aria-labelledby="work-title">
  <h2 id="work-title" class="giant">Our<br>work</h2>
  <figure>{pic(28, "Bride in a red and pink lehenga surrounded by her bridal party")}</figure>
  <div class="after"><p class="narrow" style="margin-bottom:26px">Every skin tone, every hair texture, every age. Our portfolio is real clients, styled by our team.</p><a class="btn light" href="portfolio.html">View the portfolio</a></div>
</section>

<section class="band" aria-labelledby="founder-title">
  <div class="wrap">
    <div class="center"><span class="label eyebrow">Hello, I'm Iliana Rivera</span><h2 id="founder-title" class="founder-title">Meet <em>the</em><br>artist</h2></div>
    <div class="split">
      <div>
        <p class="lede">Owner, lead artist and a firm believer that your wedding look should feel like <em>you</em>.</p>
        <p>I started in cosmetology at Paul Mitchell Orlando in 2005, then trained in makeup artistry and special effects at Joe Blasco Orlando in 2009, under Emmy and Academy Award-winning artists.</p>
        <p>I approach hair and makeup as an art form, and I built a team of artists whose skill and care match my own. Soft natural glam or full glam, our goal is the same: you, feeling beautiful and empowered.</p>
        <a class="text-link" href="about.html">Meet the team</a>
      </div>
      <figure>{pic(109, "Iliana Rivera in a pink blazer, holding a makeup brush")}</figure>
    </div>
  </div>
</section>

<section class="band dark rounded-top" aria-labelledby="steps-title">
  <div class="wrap">
    <span class="label eyebrow">How it works</span>
    <h2 id="steps-title" class="statement h-xl">Calm, <em>start</em> to finish</h2>
    <ol class="steps">
      <li><h3>Inquire</h3><p>Share your date, venue and party size.</p></li>
      <li><h3>Quote &amp; agreement</h3><p>We confirm availability. Your agreement and reservation fee hold the date.</p></li>
      <li><h3>Your trial</h3><p>With the same artist who styles you on the day.</p></li>
      <li><h3>Your schedule</h3><p>We build and send it 3 to 4 weeks before the wedding.</p></li>
      <li><h3>Wedding morning</h3><p>We arrive, set up and keep everyone on time.</p></li>
    </ol>
  </div>
</section>

{REVIEWS("home", 6, heading="Kind <em>words</em>")}

<section class="band" aria-labelledby="faq-title">
  <div class="narrow">
    <span class="label eyebrow">Questions brides ask first</span>
    <h2 id="faq-title" class="statement">Good <em>to</em> know</h2>
    <div class="faq">
      <details><summary>Will my trial artist be my wedding-day artist?</summary><div class="answer">Yes. The artist who does your trial is the same artist who styles you on your wedding day.</div></details>
      <details><summary>How much time do you need per person?</summary><div class="answer">Brides: 1 hour for hair and 1 hour for makeup. Bridesmaids and mothers: 45 minutes for hair and 45 minutes for makeup.</div></details>
      <details><summary>Do you come to us?</summary><div class="answer">Yes. We style you on location anywhere in Central Florida, or in our Orlando studio.</div></details>
      <details><summary>How do I book my date?</summary><div class="answer">A signed bridal service agreement and a reservation payment secure your wedding date. Start with the inquiry form and we'll send availability and a quote.</div></details>
      <details><summary>Are there hidden fees?</summary><div class="answer">No. Standard 20% gratuity is included, and every additional fee is listed on your quote.</div></details>
    </div>
    <p class="mt-m"><a class="text-link" href="faq.html">All questions</a></p>
  </div>
</section>
"""


def bridal(pic, img, ARROW, TEXT):
    from src.reviews import block as REVIEWS
    from src.local import CITIES, SVC, file_for
    SVC_B = SVC['bridal']
    return f"""
<section class="page-hero">
  {pic(5, "Bride and groom kissing under her veil at golden hour", w=2000, eager=True)}
  <div class="inner wrap"><span class="label">Bridal hair &amp; makeup · Orlando, FL</span><h1>Bridal hair<br>&amp; makeup</h1><p>Long-wear, photo-ready beauty for you and your bridal party, in our Orlando studio or wherever you are getting ready.</p><div class="actions mt-m"><a class="btn light" href="inquire.html">Check your date</a><a class="btn ghost" href="portfolio.html#bridal">See bridal work</a></div></div>
</section>

<section class="sheet" aria-labelledby="g-title">
  <div class="wrap">
    <h2 id="g-title" class="label">Recent brides</h2>
    <div class="masonry">
      <figure>{pic(20, "Bride with a deep red and white bouquet and soft glam")}</figure>
      <figure>{pic(4, "Bride with long soft waves and natural glam, kissed by her groom")}</figure>
      <figure>{pic(27, "Bride with a pearl-trimmed veil and soft, glowing makeup")}</figure>
      <figure>{pic(35, "Bride with long blonde waves nose to nose with her groom")}</figure>
      <figure>{pic(15, "Bride on a garden swing with a soft updo and blush bouquet")}</figure>
      <figure>{pic(37, "Bride with a curly updo and glowing skin beside her groom")}</figure>
    </div>
  </div>
</section>

<section class="band paper" aria-labelledby="bpk-title">
  <div class="wrap">
    <span class="label eyebrow">Bridal packages</span>
    <h2 id="bpk-title" class="statement h-xl">Three ways <em>to</em> glow</h2>
    {PACKAGES}
  </div>
</section>

<section class="photo-band" aria-labelledby="bb-title">
  {pic(9, "Mother of the bride helping her daughter into her lace gown", w=2000)}
  <div class="inner wrap">
    <h2 id="bb-title" class="stagger"><span>Same artist</span><span>trial to</span><span>wedding day</span></h2>
    <p>The artist who does your trial is the artist who styles you on the morning, so nothing is left to chance.</p>
  </div>
</section>

<section class="band" aria-labelledby="morning-title">
  <div class="wrap">
    <span class="label eyebrow">Your wedding morning</span>
    <h2 id="morning-title" class="statement h-xl">Step <em>by</em> step</h2>
    <ol class="steps">
      <li><h3>Your trial</h3><p>One look per trial, with your wedding-day artist. Extra looks can be booked back to back.</p></li>
      <li><h3>Your schedule</h3><p>Our scheduling team sends it 3 to 4 weeks out for your approval.</p></li>
      <li><h3>Arrival</h3><p>Your artists arrive and set up where you are getting ready.</p></li>
      <li><h3>Services</h3><p>Hair or makeup first, whatever suits your day. We keep everyone on time.</p></li>
      <li><h3>Touch-ups</h3><p>Depending on your package, your artist stays for touch-ups.</p></li>
    </ol>
  </div>
</section>

<section class="band" aria-labelledby="party-title">
  <div class="wrap split reverse">
    <div>
      <span class="label eyebrow">Your bridal party</span>
      <h2 id="party-title" class="h-lg">Everyone, <em>camera-ready</em></h2>
      <p class="mt-s">We style bridesmaids, mothers and the rest of your party. Plan on 45 minutes per person for hair and 45 minutes for makeup. Every adult makeup application includes complimentary lashes.</p>
      <p>Our scheduling team builds your timeline and sends it 3 to 4 weeks before the wedding for your approval.</p>
      <a class="btn" href="inquire.html">Check your date</a>
    </div>
    <figure>{pic(43, "Bride with her bridesmaids in pastel gowns under an oak tree")}</figure>
  </div>
</section>

<section class="band blush" aria-labelledby="prep-title">
  <div class="narrow">
    <span class="label eyebrow">Getting ready</span>
    <h2 id="prep-title" class="h-lg">How to <em>prepare</em></h2>
    <ul class="contact-list">
      <li>Book your last facial at least 1 week before the wedding, and try one a few months ahead to see how your skin reacts.</li>
      <li>Have brows professionally groomed and any waxing done 5 to 7 days before.</li>
      <li>Arrive with a freshly cleansed face and clean, dry hair.</li>
      <li>If your hair is naturally textured and you are not wearing your natural curl, come with it relaxed or blown out.</li>
      <li>Bring your lip color for touch-ups through the day.</li>
      <li>Planning a spray tan? Go to a professional and test it in the months before.</li>
    </ul>
  </div>
</section>

<section class="band" aria-labelledby="price-title">
  <div class="narrow">
    <span class="label eyebrow">Pricing</span>
    <h2 id="price-title" class="h-lg">A quote <em>for</em> your day</h2>
    <p class="mt-s">Every wedding is quoted for its party size, location, foundation choice (airbrush or traditional) and touch-up time. Send your details and we'll reply with availability and a quote within 1 business day.</p>
    <!-- TODO: add "from $X" per package if Iliana approves. -->
    <p class="terms" id="terms"><strong>Booking terms.</strong> A signed bridal service agreement and reservation fee secure your date; the reservation fee is non-refundable. Balance due 7 days before your event. Cancellations in writing up to 90 days before; after that a 30% fee applies. 20% gratuity included. No hidden fees.</p>
    <div class="actions mt-m"><a class="btn" href="inquire.html">Check your date</a><a class="text-link" href="faq.html">Read the FAQ</a></div>
  </div>
</section>

<section class="band paper" aria-labelledby="bfaq-title">
  <div class="narrow">
    <span class="label eyebrow">Bridal questions</span>
    <h2 id="bfaq-title" class="statement h-xl">Good <em>to</em> know</h2>
    <div class="faq">
      <details><summary>How many looks does a trial include?</summary><div class="answer">One look per trial. We can book back-to-back trial looks, each at the trial price.</div></details>
      <details><summary>When is the balance due?</summary><div class="answer">7 days before your event date.</div></details>
      <details><summary>Can our headcount change?</summary><div class="answer">Yes, up to 90 days before the wedding. After that, a 30% fee applies to dropped services. You can add services later, subject to artist availability.</div></details>
      <details><summary>Will I get a schedule?</summary><div class="answer">Yes. Our scheduling team sends a detailed schedule 3 to 4 weeks before the wedding for your approval.</div></details>
      <details><summary>Do you travel to our venue?</summary><div class="answer">Yes, across Central Florida. See <a href="areas-we-serve.html">areas we serve</a>.</div></details>
    </div>
  </div>
</section>
{REVIEWS("bridal", 6, heading="From <em>our</em> brides")}
<section class="band" aria-labelledby="bnear-title">
  <div class="wrap">
    <h2 id="bnear-title" class="label">Bridal hair &amp; makeup near you</h2>
    <ul class="near-list">{"".join(f'<li><a href="{file_for(SVC_B, c)}">{c["name"]}</a></li>' for c in CITIES if c["key"] != "orlando")}</ul>
  </div>
</section>
"""


def events(pic, img, ARROW, TEXT):
    from src.reviews import block as REVIEWS
    jump = "".join(f'<a href="#{k}">{t}</a>' for k, t in [
        ("quinceaneras", "Quinceañeras"), ("sweet-sixteens", "Sweet sixteens"), ("special-occasions", "Special occasions"),
        ("corporate", "Corporate"), ("editorial", "Editorial"), ("film-sfx", "Film, TV &amp; SFX")])
    return f"""
<section class="page-hero">
  {pic(53, "Quinceañera in a teal and gold gown with a tiara and soft glam", w=2000, eager=True)}
  <div class="inner wrap"><span class="label">Events &amp; editorial · Orlando</span><h1>Events &amp;<br>editorial</h1><p>Camera-ready hair and makeup for quinceañeras, sweet sixteens, special occasions, corporate events and editorial shoots, in studio or on location.</p><nav class="svc-jump" aria-label="Services on this page">{jump}</nav><div class="actions mt-m"><a class="btn light" href="inquire.html">Check your date</a></div></div>
</section>

<section class="sheet" aria-labelledby="ev-title">
  <div class="wrap">
    <h2 id="ev-title" class="label">What we do</h2>
    <div class="cards two">
      <article class="card" id="quinceaneras">{pic(50, "Quinceañera in a lilac ball gown and crown, laughing at sunset")}<div class="body"><h3>Quinceañeras</h3><p>Glam for the quinceañera and her court, styled to hold up from the ceremony to the last dance.</p><a class="text-link meta" href="quinceanera-hair-makeup-orlando.html">Learn more</a> <a class="text-link meta2" href="inquire.html?type=quince">Check your date</a></div></article>
      <article class="card" id="sweet-sixteens">{pic(60, "Birthday glam with lilac shimmer and long Hollywood waves")}<div class="body"><h3>Sweet sixteens</h3><p>Age-appropriate glam and hair for the guest of honor and her friends.</p><a class="text-link meta" href="sweet-sixteen-hair-makeup-orlando.html">Learn more</a> <a class="text-link meta2" href="inquire.html?type=sweet">Check your date</a></div></article>
      <article class="card" id="special-occasions">{pic(73, "Engaged couple, with soft glam and a blush dress")}<div class="body"><h3>Special occasions</h3><p>Engagements, galas, proms, milestone birthdays, anniversaries and maternity sessions.</p><a class="text-link meta" href="special-occasion-hair-makeup-orlando.html">Learn more</a> <a class="text-link meta2" href="inquire.html?type=special">Check your date</a></div></article>
      <article class="card" id="corporate">{pic(81, "Headshot with polished makeup, a deep red lip and natural curls")}<div class="body"><h3>Corporate</h3><p>Headshot days, conferences and company events, so your whole team looks polished and consistent.</p><a class="text-link meta" href="corporate-hair-makeup-orlando.html">Learn more</a> <a class="text-link meta2" href="inquire.html?type=corporate">Check your date</a></div></article>
      <article class="card" id="editorial">{pic(125, "Beauty editorial with a silver-green smoky eye, berry lip and pink lily")}<div class="body"><h3>Editorial</h3><p>Fashion stories, campaigns, lookbooks, runway and product shoots, with on-set touch-ups.</p><a class="text-link meta" href="editorial-hair-makeup-orlando.html">Learn more</a> <a class="text-link meta2" href="inquire.html?type=editorial">Check your date</a></div></article>
      <article class="card" id="film-sfx">{pic(104, "Beauty shot with orchids over one eye and long auburn waves")}<div class="body"><h3>Film, TV &amp; SFX</h3><p>Music videos, theatrical and television work, headshots and comp cards, plus creative SFX from an artist trained at Joe Blasco Orlando.</p><a class="text-link meta" href="inquire.html?type=photo">Check your date</a></div></article>
    </div>
  </div>
</section>

{REVIEWS("occasion", 3, heading="Kind <em>words</em>")}
<section class="photo-band" aria-labelledby="eb-title">
  {pic(56, "Quinceañera with her court in gold satin dresses", w=2000)}
  <div class="inner wrap"><h2 id="eb-title" class="stagger"><span>Ready</span><span>for every</span><span>close-up</span></h2><p>Long-wear, camera-ready work for celebrations, stills and video.</p></div>
</section>

<section class="band dark" aria-labelledby="prod-title">
  <div class="wrap">
    <span class="label eyebrow">How booking works</span>
    <h2 id="prod-title" class="statement h-xl">On time, <em>every time</em></h2>
    <ol class="steps three">
      <li><h3>Share the details</h3><p>Tell us the date, location, number of looks and your start or call time.</p></li>
      <li><h3>Get a quote</h3><p>We confirm artists and send a quote.</p></li>
      <li><h3>The day</h3><p>Your artists arrive on time, set up and camera-ready.</p></li>
    </ol>
  </div>
</section>
"""


def classes(pic, img, ARROW, TEXT):
    items = [
        ("Beauty Basics", "Skip the guesswork in your daily routine.", ["Skin care", "Color theory", "Hygiene and sanitation", "Product selection", "Application techniques"]),
        ("Elevated Artistry", "For enthusiasts ready to take their skills further.", ["Skin preparation and aftercare", "Professional makeup application", "Cleanup and sanitization", "In-depth product explanation"]),
        ("Retail Therapy", "A personal shopping session, tailored to your lifestyle and budget.", ["Pro guidance at the counter", "Only what you need", "Picks for your skin and style"]),
        ("Makeup Bag Revamp", "In the privacy of your home, we edit your collection.", ["Clean out what you own", "Keep what works for you", "A lesson using your own products"]),
        ("Full Makeup Remedy", "Makeup 911: Retail Therapy and Makeup Bag Revamp together, at a lower rate.", ["Both sessions in one package", "Can be scheduled on two days"]),
    ]
    cards = "".join(
        f'<article class="package"><div><h3>{n}</h3><span class="label tag">Price on request</span></div><div><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in pts)}</ul><a class="text-link" href="inquire.html?type=private">Check your date</a></div></article>'
        for n, d, pts in items)
    return f"""
<section class="page-hero">
  {pic(79, "Beauty portrait of three women with bronzed, dewy skin", w=2000, eager=True)}
  <div class="inner wrap"><span class="label">Private makeup classes · Orlando</span><h1>Private<br>classes</h1><p>Learn the techniques pros use, with the products and tools you already love.</p><div class="actions mt-m"><a class="btn light" href="inquire.html?type=private">Check your date</a></div></div>
</section>
<section class="sheet paper" aria-labelledby="cl-title">
  <div class="wrap">
    <span class="label eyebrow">Choose your class</span>
    <h2 id="cl-title" class="statement h-xl">Learn <em>from</em> a pro</h2>
    <div class="packages">{cards}</div>
    <p class="terms">Also available: everyday natural looks, day-to-night looks, full glam, camera-ready and HD makeup, special effects, and group classes. For beginners, enthusiasts and working professionals.</p>
  </div>
</section>
"""


def portfolio(pic, img, ARROW, TEXT):
    cats = {}
    for x in IMAGES:
        cats.setdefault(x["cat"], []).append(x["i"])
    groups = [
        ("bridal", "Bridal", "Brides styled in studio and on location across Central Florida.", cats["bridal"]),
        ("bridal-party", "Bridal parties", "Bridesmaids, mothers and the whole getting-ready crew.", cats["party"]),
        ("events", "Quinceañeras & celebrations", "Quinceañeras, birthdays and engagements that call for camera-ready glam.", cats["events"]),
        ("maternity", "Maternity", "Soft, glowing looks for maternity sessions.", cats["maternity"]),
        ("beauty", "Beauty & headshots", "Natural to full glam on every skin tone and hair texture.", cats["beauty"]),
        ("editorial", "Editorial & fashion", "Campaigns, shoots and fashion stories.", cats["editorial"]),
        ("creative", "Creative", "Color, florals and fantasy work.", cats["creative"]),
    ]
    alt = {x["i"]: x["alt"].replace("&", "&amp;") for x in IMAGES}
    jump = "".join(f'<a href="#{k}">{t}</a>' for k, t, _, _ in groups)
    secs = "".join(
        f'<section class="gallery-section" id="{k}" aria-labelledby="{k}-t"><h2 id="{k}-t">{t}</h2><p class="note">{n}</p>'
        f'<div class="masonry">{"".join(f"<figure>{pic(i, alt[i], w=1000, sizes='(max-width: 600px) 50vw, 33vw')}</figure>" for i in ids)}</div>'
        f'<div class="gallery-cta"><p>Love this look?</p><a class="btn" href="inquire.html">Check your date</a></div></section>'
        for k, t, n, ids in groups)
    return f"""
<section class="page-hero plain">
  <div class="inner wrap"><span class="label">Portfolio</span><h1>Bridal &amp;<br>beauty portfolio</h1><p class="muted">Real clients, real skin, every tone and texture. Browse by category.</p><nav class="jump" aria-label="Portfolio sections">{jump}</nav></div>
</section>
<div class="wrap" style="padding-bottom:80px">{secs}</div>
"""


def about(pic, img, ARROW, TEXT):
    return f"""
<section class="page-hero">
  {pic(14, "Artist finishing a bride's braided half-up style", w=2000, eager=True)}
  <div class="inner wrap"><span class="label">About True Artistry</span><h1>The woman<br>behind the chair</h1></div>
</section>
<section class="sheet" aria-labelledby="ab-title">
  <div class="wrap split">
    <div>
      <span class="label eyebrow">Iliana Rivera, owner &amp; lead artist</span>
      <h2 id="ab-title" class="sr-only">Iliana's story</h2>
      <p class="lede">Hello, beauties. I'm Iliana, and beauty has been my creative outlet since <em>an early age</em>.</p>
      <p>It has always given me a space for self-expression, and it feeds my need to be technical and meticulous. In 2005 I started in cosmetology at Paul Mitchell Orlando. In 2009 I trained in makeup artistry and special effects at Joe Blasco Orlando, under Emmy and Academy Award-winning makeup artists.</p>
      <p>Today I specialize in everything from soft natural glam to full glam. Beyond weddings, my work appears in commercial campaigns, photo shoots, film and production.</p>
      <p>I see a bare face as a canvas, and every look as a collaboration that builds on your best features. It took years to build a team of artists whose passion, skill and drive mirror my own.</p>
    </div>
    <figure>{pic(110, "Iliana Rivera, owner and lead artist of True Artistry, smiling with a red lipstick in hand")}<figcaption>Iliana Rivera, owner &amp; lead artist</figcaption></figure>
  </div>
</section>
<section class="band paper" aria-labelledby="tl-title">
  <div class="wrap">
    <span class="label eyebrow">Training</span>
    <h2 id="tl-title" class="statement h-xl">Built <em>on</em> craft</h2>
    <ol class="steps three">
      <li><h3>2005</h3><p>Cosmetology at Paul Mitchell Orlando.</p></li>
      <li><h3>2009</h3><p>Makeup artistry and special effects at Joe Blasco Orlando.</p></li>
      <li><h3>Today</h3><p>A team of artists serving brides across Central Florida.</p></li>
    </ol>
  </div>
</section>
<section class="band" aria-labelledby="studio-title">
  <div class="wrap split reverse">
    <div>
      <span class="label eyebrow">The studio</span>
      <h2 id="studio-title" class="h-lg">Visit <em>us</em> in Orlando</h2>
      <ul class="contact-list">
        <li>7350 Futures Dr, Ste 22, Studio 10, Orlando, FL 32819</li>
        <li>Studio hours by appointment, 10 AM to 5 PM</li>
        <li><a href="tel:+14077381155">407-738-1155</a> · <a href="mailto:info@true-artistry.com">info@true-artistry.com</a></li>
      </ul>
      <p class="mt-s">Prefer us to come to you? We style on location across Central Florida.</p>
      <a class="btn" href="https://maps.google.com/?q=7350+Futures+Drive+Ste+22+Orlando+FL+32819">Get directions</a>
    </div>
    <figure>{pic(85, "Beauty portrait with braids, a warm glow and pearl earrings")}</figure>
  </div>
</section>
"""


FAQ_GROUPS = []


def faq(pic, img, ARROW, TEXT):
    def qa(q, a):
        return f'<details><summary>{q}</summary><div class="answer">{a}</div></details>'
    groups = [
        ("booking", "Booking &amp; payments", [
            ("How do I book my wedding date?", "A signed bridal service agreement with a reservation payment is required to book your date."),
            ("When is my final payment due?", "Your final payment is due 7 days before your event date."),
            ("Is the reservation fee refundable?", "No. The reservation fee is non-refundable. It covers our coordination and scheduling."),
            ("Are there hidden fees?", "No. Every additional fee is listed on our price menu and your quote."),
            ("Is gratuity included?", "Yes. Standard 20% gratuity is included. You are welcome to tip your artist directly for outstanding service.")]),
        ("trial", "Your trial", [
            ("Will my trial artist be my wedding-day artist?", "Yes. The artist who does your trial travels to you on your wedding day."),
            ("Can I choose my artist?", "Your artist is matched by location and availability. All of our artists are trained professionals."),
            ("How do I set up my trial?", "Email us when you are ready and we'll send your artist's availability. We handle all coordination and send a confirmation with your artist's contact details."),
            ("Where does the trial happen?", "Some of our artists work from studios and others on location. We share the details when you book your trial."),
            ("Can I try more than one look?", "Each trial is one look. We can schedule back-to-back trial looks, each at the trial price.")]),
        ("day", "Wedding day", [
            ("How much time do you schedule per person?", "Brides: 1 hour for hair and 1 hour for makeup. Bridesmaids and mothers: 45 minutes for hair and 45 minutes for makeup."),
            ("Will I get a schedule?", "Yes. Our scheduling team sends a detailed schedule 3 to 4 weeks before your wedding for you to approve, then shares the final version with your artists."),
            ("Hair or makeup first?", "It doesn't matter. We follow whatever works best for your day."),
            ("Will I need to reapply lipstick?", "Our lip products are long-wearing, but lipstick is the one thing you'll touch up. Bring your own, or ask your artist where to get the shade from your trial."),
            ("What lashes do you use?", "Strip lashes, from natural to dramatic, are included with every makeup application.")]),
        ("prep", "Getting ready", [
            ("How should I prepare?", "Arrive with a freshly cleansed face and clean, dry hair. If your hair is naturally textured and you are not wearing your natural curl, come with it relaxed or blown out."),
            ("Should I get a facial?", "Yes, with the last one at least a week before the wedding. One a few months ahead shows how your skin reacts."),
            ("Should I get my brows done?", "Yes. Groomed brows help makeup sit properly. Book waxing 5 to 7 days before your event."),
            ("What about spray tans?", "Go to a professional, test it in the months before, and exfoliate well beforehand.")]),
        ("policies", "Policies", [
            ("What if I need to cancel?", "Reservations can be cancelled up to 90 days before the wedding with a written request. After that, a 30% cancellation fee of the full reservation is charged to the card on file."),
            ("What if my headcount changes?", "Counts can change up to 90 days before the wedding. After that, a 30% fee applies to dropped services, paid to the artist for lost work. You can add services after 90 days; if that needs another artist, we'll check availability right away.")]),
    ]
    FAQ_GROUPS[:] = groups
    jump = "".join(f'<a href="#{k}">{t}</a>' for k, t, _ in groups)
    body = "".join(f'<div class="faq-group" id="{k}"><h2>{t}</h2><div class="faq">{"".join(qa(q, a) for q, a in items)}</div></div>' for k, t, items in groups)
    return f"""
<section class="page-hero plain">
  <div class="inner wrap"><span class="label">FAQ</span><h1>Questions,<br>answered</h1><p class="muted">Can't find what you need? Email info@true-artistry.com or text 407-738-1155.</p><nav class="jump" aria-label="FAQ sections">{jump}</nav></div>
</section>
<div class="narrow" style="padding-bottom:100px">{body}</div>
"""


def inquire(pic, img, ARROW, TEXT):
    from build import FORM_EMBED
    return f"""
<section class="page-hero plain">
  <div class="inner wrap"><span class="label">Check your date</span><h1>Tell us<br>about your day</h1><p class="muted">We reply with availability and a quote within 1 business day. Weekend inquiries are answered Monday.</p></div>
</section>
<section class="band inq-photos" aria-label="Recent work">
  <div class="wrap strip">
    <figure>{pic(43, "Bride with her bridesmaids in pastel gowns under an oak tree", w=700, eager=True, sizes="(max-width: 700px) 50vw, 30vw")}<figcaption>Weddings</figcaption></figure>
    <figure>{pic(1, "Bride in a pearl-edged veil with radiant soft glam and a blush rose bouquet", w=900, eager=True, sizes="(max-width: 700px) 50vw, 38vw")}<figcaption>Bridal hair &amp; makeup</figcaption></figure>
    <figure>{pic(53, "Quinceañera in a teal and gold gown with a tiara and soft glam", w=700, sizes="30vw")}<figcaption>Quinceañeras &amp; events</figcaption></figure>
  </div>
</section>
<section class="band inq-steps" aria-label="What happens next">
  <div class="wrap">
    <ol class="steps three">
      <li><h3>Availability &amp; quote</h3><p>Within 1 business day.</p></li>
      <li><h3>Hold your date</h3><p>Sign your agreement and pay the reservation fee.</p></li>
      <li><h3>Trial, schedule, wedding day</h3><p>With the same artist throughout.</p></li>
    </ol>
  </div>
</section>
<section class="band inq-form" aria-labelledby="inq-form-title">
  <div class="wrap">
    <span class="label eyebrow">Inquiry form</span>
    <h2 id="inq-form-title" class="statement">Start <em>here</em></h2>
    <div class="inq-layout">
      <figure class="inq-side">{pic(13, "Bride in long lace sleeves with soft waves and a veil, by the window", w=600, sizes="20vw")}</figure>
      <div class="form-card">{FORM_EMBED}</div>
      <figure class="inq-side">{pic(86, "Campaign portrait with curls and a fresh, glowing face", w=600, sizes="20vw")}</figure>
    </div>
    <p class="terms center">Balance due 7 days before. 20% gratuity included. No hidden fees. <a href="faq.html#policies">Policies</a></p>
    <ul class="contact-row">
      <li><a href="{TEXT}">Text 407-738-1155</a></li>
      <li><a href="tel:+14077381155">Call 407-738-1155</a></li>
      <li><a href="mailto:info@true-artistry.com">info@true-artistry.com</a></li>
      <li><a href="https://www.instagram.com/trueartistryteam/">DM @trueartistryteam</a></li>
    </ul>
  </div>
</section>
"""


def areas(pic, img, ARROW, TEXT):
    from src.local import CITIES, hub_file
    HUBS = {c['name']: hub_file(c) for c in CITIES}
    towns = [c["name"] for c in CITIES]
    return f"""
<section class="page-hero">
  {pic(26, "Bride by the water with a low updo and white bouquet", w=2000, eager=True)}
  <div class="inner wrap"><span class="label">Areas &amp; venues</span><h1>Central<br>Florida</h1><p>Our studio is in Orlando, and our artists travel to you across Central Florida. Pick your town to see services there.</p></div>
</section>
<section class="sheet" aria-labelledby="ar-title">
  <div class="wrap">
    <h2 id="ar-title" class="label">Where we style</h2>
    <ul class="town-list">{"".join(f'<li><a href="{HUBS[t]}">{t}</a></li>' if t in HUBS else f'<li>{t}</li>' for t in towns)}</ul>
    <!-- TODO: add a "Venues we've worked" grid with real venue names and photos, and the travel fee. -->
    <p class="terms">Don't see your town? <a href="inquire.html">Ask us</a>. Travel details and any travel fee are included in your quote.</p>
  </div>
</section>
"""


def join(pic, img, ARROW, TEXT):
    return f"""
<section class="page-hero">
  {pic(108, "The True Artistry team styling a bridal party", w=2000, eager=True)}
  <div class="inner wrap"><span class="label">Careers</span><h1>Join<br>the team</h1><p>Are you a talented, true artist? We work with freelance hair and makeup artists across Central Florida.</p></div>
</section>
<section class="sheet" aria-labelledby="jt-title">
  <div class="narrow">
    <h2 id="jt-title" class="h-lg">Who we're <em>looking</em> for</h2>
    <!-- TODO: confirm requirements with Iliana (e.g. licensing, experience). -->
    <p class="mt-m">We're interested in freelance hair and makeup artists whose passion, skill and drive match ours. Email your portfolio and Instagram to <a href="mailto:info@true-artistry.com">info@true-artistry.com</a> and we'll share our freelance agreement.</p>
    <!-- TODO: link the Independent Contractor agreement PDF. -->
  </div>
</section>
"""


VENDORS = [
    # (name, role, tagline, description, website, extra links)
    ("GLPX Studio", "Photographer", "Editorial, branding and event photography",
     "GLPX Studio is the photographer we trust to capture our work. From bridal details to branding shoots, "
     "they know how to light hair and makeup so every look reads true on camera.",
     "https://www.glpxstudio.com/", [("Instagram", "https://www.instagram.com/glpxstudio/")]),
    ("MindSync", "Website &amp; systems", "Websites, automation and booking systems",
     "MindSync built this website and the systems behind it, from our inquiry form to the follow-up that "
     "gets you an answer within 1 business day.",
     "https://gomindsync.com/", []),
]


def vendors(pic, img, ARROW, TEXT):
    def card(v):
        name, role, tag, text, site, extra = v
        links = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in extra)
        host = site.split("//")[1].strip("/").removeprefix("www.")
        return f"""      <article class="package">
        <div><span class="label">{role}</span><h3>{name}</h3><span class="label tag">{tag}</span></div>
        <div><p>{text}</p>{f'<ul>{links}</ul>' if links else ''}<a class="text-link" href="{site}" target="_blank" rel="noopener">Visit {host}</a></div>
      </article>"""
    return f"""
<section class="page-hero">
  {pic(121, "Branding portrait in a pink blazer with soft waves on a pink backdrop", w=2000, eager=True)}
  <div class="inner wrap"><span class="label">Preferred vendors</span><h1>Our<br>creative team</h1><p>The people we trust behind the camera and behind the scenes. Mention True Artistry when you reach out.</p></div>
</section>
<section class="sheet" aria-labelledby="vd-title">
  <div class="wrap">
    <h2 id="vd-title" class="h-lg">Vendors we <em>love</em> working with</h2>
    <div class="packages vendors">
{chr(10).join(card(v) for v in VENDORS)}
    </div>
    <p class="terms">Are you a wedding or event vendor in Central Florida? <a href="mailto:info@true-artistry.com">Email us</a> to collaborate.</p>
  </div>
</section>
"""


def privacy(pic, img, ARROW, TEXT):
    return """
<section class="page-hero plain"><div class="inner wrap"><span class="label">Privacy</span><h1>Privacy</h1></div></section>
<section class="band" style="padding-top:20px"><div class="narrow">
<p>We use the details you send through our inquiry form only to reply to you and plan your services. We do not sell your information.</p>
<p>Questions? Email info@true-artistry.com.</p>
<!-- TODO: replace with the business's full privacy policy before launch. -->
</div></section>
"""


PAGES = [
    {"file": "index.html", "title": "Hair & Makeup Artists in Orlando, FL | True Artistry", "body": home,
     "description": "Luxury bridal and special-event hair and makeup in Orlando and Central Florida. Studio or on location. Check your date with True Artistry."},
    {"file": "bridal-hair-makeup-orlando.html", "title": "Bridal Hair & Makeup in Orlando, FL | True Artistry", "body": bridal,
     "description": "Bridal hair and makeup in Orlando for brides and bridal parties: packages, trials and on-location styling. Get availability and a quote in 1 business day."},
    {"file": "special-events-makeup-orlando.html", "title": "Event & Editorial Hair & Makeup in Orlando | True Artistry", "body": events, "closing": {"eyebrow": "Events, shoots and celebrations", "text": "Share your date, location and number of looks. We reply with availability and a quote within 1 business day.", "href": "inquire.html"},
     "description": "Hair and makeup for quinceañeras, sweet sixteens, special occasions, corporate events and editorial shoots in Orlando and Central Florida."},
    {"file": "makeup-classes-orlando.html", "title": "Makeup Classes & Lessons in Orlando | True Artistry", "body": classes, "closing": {"eyebrow": "Private classes", "text": "Tell us what you want to learn and when. We reply with availability and pricing within 1 business day.", "href": "inquire.html?type=private"},
     "description": "Private makeup classes in Orlando: Beauty Basics, Elevated Artistry, personal shopping and makeup bag revamps with a pro artist."},
    {"file": "portfolio.html", "title": "Bridal & Beauty Makeup Portfolio | True Artistry", "body": portfolio, "light": True, 
     "description": "Browse True Artistry's bridal, quinceañera, beauty, editorial and special-effects hair and makeup work from Orlando and Central Florida."},
    {"file": "about.html", "title": "About Iliana Rivera & Our Artists | True Artistry", "body": about,
     "description": "Meet Iliana Rivera, owner and lead artist of True Artistry, trained at Paul Mitchell (2005) and Joe Blasco (2009), and our Orlando studio."},
    {"file": "faq.html", "title": "Bridal Hair & Makeup FAQ | True Artistry Orlando", "body": faq, "light": True,
     "description": "Answers about booking, trials, wedding-day timing, preparation and policies for True Artistry bridal hair and makeup in Orlando."},
    {"file": "inquire.html", "title": "Check Your Wedding Date | True Artistry Orlando", "body": inquire, "light": True, "no_closing": True, "no_bar": True,
     "description": "Tell us your date and venue. True Artistry replies with availability and a quote for bridal hair and makeup within 1 business day."},
    {"file": "areas-we-serve.html", "title": "Areas & Venues We Serve in Central Florida | True Artistry", "body": areas,
     "description": "True Artistry styles brides on location across Central Florida, from Orlando and Winter Park to Lake Nona, Windermere and Kissimmee."},
    {"file": "join-the-team.html", "title": "Join Our Hair & Makeup Team | True Artistry", "body": join, "no_closing": True,
     "description": "Freelance hair and makeup artist opportunities with True Artistry in Orlando and Central Florida."},
    {"file": "vendors.html", "title": "Preferred Vendors | True Artistry Orlando", "body": vendors,
     "description": "True Artistry's preferred vendors in Orlando: GLPX Studio for photography and MindSync for websites and systems."},
    {"file": "privacy.html", "title": "Privacy | True Artistry", "body": privacy, "light": True, "no_closing": True, "noindex": True,
     "description": "How True Artistry uses the information you share with us."},
]


def _faq_schema():
    import json
    import re
    faq(None, None, None, None)
    items = [{"@type": "Question", "name": q,
              "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
             for _, _, qs in FAQ_GROUPS for q, a in qs]
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": items}) + '</script>'


for _p in PAGES:
    if _p["file"] == "faq.html":
        _p["extra_head"] = _faq_schema()

