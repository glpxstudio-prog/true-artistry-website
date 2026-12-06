"""Real client reviews, copied word for word from True Artistry's Google Business Profile
(5.0 stars, 37 reviews) and Iliana's WeddingWire listing under The Pretty Parlor (5.0, 36 reviews),
both read 2026-12-06. Excerpts keep the reviewer's own words; "…" marks a cut.
Names are shortened to first name and last initial. Do not edit wording."""

GOOGLE_URL = "https://maps.google.com/?cid=6950850715816606555"
RATING, COUNT = "5.0", 37
WW_URL = "https://www.weddingwire.com/reviews/the-pretty-parlor/84950b07e9135379.html"
WW = "WeddingWire"

R = {
    "gina": ("Gina F.", "Wedding · mother of the bride",
             "Iliana did my mom’s makeup for my wedding and did a wonderful job! She looked gorgeous and spoke very highly of her experience with Iliana. She said she was incredibly kind, sweet and thoughtful during the process and listened to her! … I am truly grateful for Iliana, it was hard to find a Spanish speaking artist for my mom."),
    "harley": ("Harley", "Wedding",
               "Iliana was AMAZING! I gave her an image in my head and reference photos and she came up with the perfect look for my wedding makeup! I look forward to calling her for my next event!!!!"),
    "stephanie": ("Stephanie M.", "Special event",
                  "Their attention to detail, professionalism, and talent truly stand out. They have a way of enhancing your natural beauty while still making you feel completely like yourself."),
    "julissa": ("Julissa C.", "Wedding",
                "She was professional, loving and cared about how you felt while in the chair. She made sure I loved every aspect of my hair and makeup throughout the process. Her attention to detail makes you feel transformed when the process is all over."),
    "jessica": ("Jessica C.", "Actor headshots",
                "Had an actor headshot session with Iliana as my HMU and, WOW!! I felt so cool and powerful and beautiful! She really matched the vibe of each of the different looks I was going for. Highly recommended!"),
    "jodelle": ("Jodelle H.", "Wedding",
                "Iliana Rivera was my makeup artist for my wedding. What a beautiful flawless look I received. Makeup never melted or smudged. I showed Iliana a photo for my wedding hair style and she captured it beautifully."),
    "kendall": ("Kendall D.", "Bachelorette",
                "Iliana is so talented and such a fun vibe! She made me and my best friend feel so beautiful! She glammed us for my bachelorette night out!"),
    "kari": ("Kari O.", "Sweet 16",
             "She did hair and make-up for my daughters and myself for my daughter’s Sweet 16, and it was absolutely gorgeous. We all had a different look for both hair and make-up, and she nailed each look to perfection."),
    "joceline": ("Joceline V.", "Engagement photos",
                 "Iliana did my makeup and hair for my engagement photos and she did such an amazing job. I loved everything!! … she is very considerate to always ask if there’s anything you would like to change after she’s done."),
    "nichole": ("Nichole A.", "Black-tie event",
                "Amazing experience for a black tie event in Orlando with this team. I was able to book a concierge appointment at my hotel. Iliana accommodated my changing work schedule between meetings like a pro. She and her team had us ready on time and looking fabulous!"),
    "michelle": ("Michelle A.", "Prom",
                 "Iliana did my prom makeup so beautifully, she was super kind and easy to talk to and I received so many compliments on my makeup!"),
    "brianne": ("Brianne J.", "Wedding",
                "I did a trial with her and loved it but had a vision change on the actual day and she not only went with it but rocked it. I’ve never felt more beautiful than I did after Iliana was done."),
    "adri": ("Adri M.", "Wedding",
             "it was so humid but my hair and makeup stayed on point alll day and night. Everyone was loving my look, super natural 😍 Iliana was super professional and gave me a touch up kit for the night."),
    "kristina": ("Kristina W.", "Sweet 16",
                 "I always go to True Artistry whenever I need my hair and makeup done for events because they never disappoint. Thank you so much for doing my hair and makeup for my sweet 16!"),
    "koco": ("Koco G.", "Photo shoot",
             "I was referred to Iliana after my makeup artist had a schedule conflict and she killed it!! My make up was flawless and lasted for my photo shoot!"),
    "chantelle": ("Chantelle E.", "Event",
                  "My hair did too even when it got sweaty it still looked pretty! Everyone was obsessed and it looked so good in photos. I was sweating and my makeup didn’t move."),
    "trinity": ("Trinity C.", "Wedding · bridal party of nine",
                "She was communicative throughout the entire planning process and made styling hair for myself and eight others on the day of our wedding feel like an absolute breeze. … I also really appreciated her versatility and ability to accommodate the different hair lengths and textures within my bridal party"),
    "teomaris": ("Teomaris J.", "Wedding",
                 "She has done by wedding makeup and hair as well as my bridal parties makeup and hair and everyone loved it. Recommend 1000%"),
    "jakettcha": ("Jakettcha S.", "Wedding",
                  "You didn’t just create a style—you brought my wedding day Glow Up vision to life. … My wedding party and I couldn’t be more grateful, and my mom absolutely loved you and your team!"),
}

R.update({
    "amanda": ("Amanda", "Wedding", "She made me feel like an absolute princess on my Disney wedding day. … My hair and makeup lasted all day (even through happy tears!) and looked stunning in every photo.", WW),
    "glory": ("Glory", "Wedding · bridesmaid", "Our makeup lasted flawlessly through Florida’s heat, humidity, and rain, where our hair stayed perfectly styled from morning photos all the way to the last dances.", WW),
    "jeanette": ("Jeanette", "Quinceañera", "Thank you for making my daughter event special. She looks beautiful.", WW),
    "anaise": ("Anaise", "Wedding", "I had a trial with her a couple of months before the big day and she really took the time to understand how I wanted my hair and makeup to look. On the day of the wedding, everything turned out exactly how I wanted.", WW),
    "danni": ("Danni", "Wedding", "I cried, danced for hours, and had wine poured down my face... MY MAKEUP WAS STILL THERE!!", WW),
    "endrina": ("Endrina", "Wedding · party of nine", "Hair and makeup came out great for 9 girls, we were all ready on time, and had a lot of fun in the process.", WW),
    "kamryn": ("Kamryn", "Rehearsal dinner & wedding", "We had Iliana come for hair/makeup services for both our rehearsal dinner and wedding day. We're SO glad she was there for both.", WW),
    "nadia": ("Nadia", "Prom, events & wedding", "Very professional and is always able to capture any vision you may have for any occasion. From prom, special events, weddings etc.", WW),
    "amy": ("Amy", "Bridal makeup", "Iliana took great care of me, she messaged me quick, was able to accommodate my shorter than usual time to book for bridal makeup and she was there and ready to go when i arrived! Loved the look!", WW),
})

BY_SERVICE = {
    "home": ["trinity", "glory", "gina", "jessica", "kari", "danni"],
    "bridal": ["trinity", "glory", "jodelle", "anaise", "brianne", "amanda", "adri", "danni", "gina", "endrina", "harley", "amy", "julissa", "kamryn", "teomaris", "jakettcha"],
    "quince": ["jeanette", "kari", "glory", "nadia", "stephanie", "chantelle"],
    "sweet16": ["kari", "kristina", "michelle", "nadia", "chantelle"],
    "occasion": ["joceline", "nichole", "michelle", "kendall", "kamryn", "nadia", "stephanie"],
    "corporate": ["nichole", "jessica", "stephanie"],
    "editorial": ["jessica", "koco", "stephanie"],
}


def cards(keys):
    out = []
    for k in keys:
        name, tag, text, *src = R[k]
        src = src[0] if src else "Google"
        out.append(f'<figure class="quote-card"><blockquote>“{text}”</blockquote>'
                   f'<figcaption><strong>{name}</strong><span>{tag} · {src} review</span></figcaption></figure>')
    return "".join(out)


def block(service, n=3, offset=0, heading="Kind <em>words</em>", eyebrow=None):
    keys = BY_SERVICE[service]
    picked = [keys[(offset + i) % len(keys)] for i in range(min(n, len(keys)))]
    eyebrow = eyebrow or f"{RATING} stars on Google and WeddingWire"
    return f"""<section class="band paper" aria-labelledby="rv-{service}">
  <div class="wrap">
    <div class="review-head"><div><span class="label eyebrow">{eyebrow}</span><h2 id="rv-{service}" class="statement h-xl">{heading}</h2></div>
    <div class="review-links-inline"><a class="text-link" href="{GOOGLE_URL}" rel="noopener">Google reviews ({COUNT})</a><a class="text-link" href="{WW_URL}" rel="noopener">WeddingWire reviews (36)</a></div></div>
    <div class="quotes">{cards(picked)}</div>
  </div>
</section>"""
