"""Service x city landing pages.

Each page combines:
  - a service block (what the service is, what's included, how booking works),
  - a city block written for that town (where people get ready, local character),
  - a line written for that exact service in that exact town,
  - FAQs that mention the town, and photos picked per page,
so no two pages share the same body copy. Only facts about the towns
themselves are stated; nothing claims past work at a named venue.
TODO: add real reviews, venue photos and travel fees per town as they come in.
"""
import json

from src.reviews import block as REVIEWS

SITE = "https://true-artistry.com"

# ---------------------------------------------------------------- services
SERVICES = [
    {
        "key": "bridal", "name": "Bridal hair & makeup", "short": "Bridal", "type": "", "noun": "wedding",
        "h1": "Bridal hair<br>&amp; makeup", "title": "Bridal Hair & Makeup",
        "tshort": "Bridal Hair & Makeup", "orlando_file": "bridal-hair-makeup-orlando.html", "slug": "bridal-hair-makeup",
        "lede": "Long-wear, photo-ready beauty for you and your bridal party, with the same artist from trial to wedding day.",
        "includes": ["Consultation and timeline coordination", "Airbrush or traditional foundation, with strip lashes",
                     "Bridal hairstyling, from soft waves to sleek updos", "Bridesmaids, mothers and flower girls",
                     "Touch-up kit, or an artist who stays for touch-ups"],
        "steps": [("Check your date", "Send your date, where you're getting ready and how many people need hair and makeup."),
                  ("Your trial", "One look per trial with your wedding-day artist."),
                  ("Your schedule", "Our scheduling team sends a timeline 3 to 4 weeks out for your approval."),
                  ("The morning", "Your artists arrive, set up and keep everyone on time.")],
        "photos": list(range(1, 41)) + [122],
        "faq": [("How early should I book?", "Popular Saturdays in Central Florida fill months ahead, so reach out as soon as you have your date and venue."),
                ("Do you style the whole bridal party?", "Yes. We bring as many artists as your headcount and timeline need.")],
    },
    {
        "key": "quince", "name": "Quinceañera hair & makeup", "short": "Quinceañeras", "type": "quince", "noun": "quinceañera",
        "h1": "Quinceañera<br>glam", "title": "Quinceañera Hair & Makeup",
        "tshort": "Quinceañera Hair & Makeup", "orlando_file": "quinceanera-hair-makeup-orlando.html", "slug": "quinceanera-hair-makeup",
        "lede": "Glam for the quinceañera and her court, styled to hold up from the Mass or ceremony to the last dance.",
        "includes": ["Age-appropriate glam that still photographs beautifully", "Hairstyles built to hold a crown or tiara",
                     "Hair and makeup for damas, mom and family", "Long-wear products for a full day and night",
                     "Touch-ups before the grand entrance, on request"],
        "steps": [("Check your date", "Tell us the date, where she's getting ready and the size of the court."),
                  ("Plan the look", "Share the dress, colors and crown, and we suggest a look to match."),
                  ("The schedule", "We time hair and makeup around photos, the ceremony and the entrance."),
                  ("The day", "Your artists arrive on time and finish everyone camera-ready.")],
        "photos": [50, 51, 52, 53, 54, 55, 56, 57, 58, 59],
        "faq": [("Can you work around the crown or tiara?", "Yes. Bring it, and we build the hairstyle to hold it securely all night."),
                ("Do you do the court and family too?", "Yes. Let us know how many damas and family members need hair or makeup so we can plan artists.")],
    },
    {
        "key": "sweet16", "name": "Sweet sixteen hair & makeup", "short": "Sweet sixteens", "type": "sweet", "noun": "sweet sixteen",
        "h1": "Sweet sixteen<br>glam", "title": "Sweet Sixteen Hair & Makeup",
        "tshort": "Sweet 16 Hair & Makeup", "orlando_file": "sweet-sixteen-hair-makeup-orlando.html", "slug": "sweet-sixteen-hair-makeup",
        "lede": "Fresh, age-appropriate glam and hair for the guest of honor and her friends.",
        "includes": ["Soft glam that looks like her, only more polished", "Hairstyles that last through photos and dancing",
                     "Group bookings for friends and family", "Lashes on request", "On-location service wherever she's getting ready"],
        "steps": [("Check your date", "Share the party date, the location and how many girls need hair or makeup."),
                  ("Pick the vibe", "Send inspiration photos and the outfit, and we plan the look."),
                  ("The schedule", "We set start times so everyone is ready before guests arrive."),
                  ("Party time", "Your artists arrive, style the group and leave everyone photo-ready.")],
        "photos": [60, 61, 62, 63, 64, 65, 52, 50],
        "faq": [("Is the makeup age-appropriate?", "Yes. We keep looks fresh and polished, and we always follow the parent's lead."),
                ("Can her friends book too?", "Yes. Group bookings are easy; just tell us the headcount so we can bring enough artists.")],
    },
    {
        "key": "occasion", "name": "Special occasion hair & makeup", "short": "Special occasions", "type": "special", "noun": "event",
        "h1": "Special<br>occasions", "title": "Special Occasion Hair & Makeup",
        "tshort": "Event Hair & Makeup", "orlando_file": "special-occasion-hair-makeup-orlando.html", "slug": "special-occasion-hair-makeup",
        "lede": "Engagements, galas, proms, milestone birthdays, anniversaries and maternity sessions, styled by a pro.",
        "includes": ["Natural to full glam, matched to the occasion", "Hairstyling, from blowouts to formal updos",
                     "Engagement and maternity photo sessions", "Galas, proms, birthdays and date nights",
                     "Studio appointments or on-location service"],
        "steps": [("Check your date", "Tell us the occasion, date, location and how many people."),
                  ("Plan the look", "Share your outfit and inspiration."),
                  ("Confirm", "We confirm your artist and start time."),
                  ("Enjoy", "Your artist gets you ready so you can enjoy every minute.")],
        "photos": [73, 74, 75, 76, 77, 66, 67, 68, 69, 70, 71, 72],
        "faq": [("Can I come to your studio?", "Yes. Studio appointments are available at our Orlando studio, or we come to you."),
                ("Do you do maternity sessions?", "Yes. Soft, glowing makeup and hair for maternity shoots is one of our favorite bookings.")],
    },
    {
        "key": "corporate", "name": "Corporate hair & makeup", "short": "Corporate", "type": "corporate", "noun": "corporate event",
        "h1": "Corporate<br>hair &amp; makeup", "title": "Corporate Event & Headshot Makeup",
        "tshort": "Corporate Makeup & Headshots", "orlando_file": "corporate-hair-makeup-orlando.html", "slug": "corporate-hair-makeup",
        "lede": "Headshot days, conferences, speakers and company events, so your whole team looks polished and consistent.",
        "includes": ["Headshot days for teams of any size", "Natural, camera-ready grooming for every skin tone",
                     "Speaker and on-stage makeup", "On-set touch-ups for photo and video", "Invoicing for companies and agencies"],
        "steps": [("Brief", "Share the date, location, headcount and schedule."),
                  ("Quote", "We confirm artists and send a quote."),
                  ("Schedule", "We build time slots so the photographer never waits."),
                  ("The day", "Artists arrive early, set up and keep the line moving.")],
        "photos": [116, 117, 123, 81, 83, 84, 85, 86, 87, 88, 78],
        "faq": [("Can you keep up with a headshot photographer?", "Yes. We plan time slots per person and add artists for larger teams so the line keeps moving."),
                ("Do you work with men and women?", "Yes. We do natural grooming, shine control and hair touch-ups for everyone on camera.")],
    },
    {
        "key": "editorial", "name": "Editorial hair & makeup", "short": "Editorial", "type": "editorial", "noun": "shoot",
        "h1": "Editorial<br>hair &amp; makeup", "title": "Editorial & Photoshoot Hair & Makeup",
        "tshort": "Editorial Hair & Makeup", "orlando_file": "editorial-hair-makeup-orlando.html", "slug": "editorial-hair-makeup",
        "lede": "Fashion stories, campaigns, lookbooks, runway, music videos and product shoots, with on-set touch-ups.",
        "includes": ["Concept and look development with your team", "Clean beauty to bold, creative looks",
                     "Creative and SFX makeup", "Hair for fashion, beauty and product work", "On-set touch-ups all day"],
        "steps": [("Brief", "Send the concept, mood board, talent count and call time."),
                  ("Quote", "We confirm artists and send a quote."),
                  ("Prep", "We plan looks and kit for each change."),
                  ("Shoot day", "Your artists arrive camera-ready for your call time.")],
        "photos": [125, 126, 114, 121, 119, 120, 115, 118, 124] + list(range(89, 107)),
        "faq": [("Do you do creative and SFX looks?", "Yes. Our lead artist trained in special effects at Joe Blasco Orlando."),
                ("Can you stay on set all day?", "Yes. Full-day and half-day bookings include touch-ups between looks.")],
    },
]

# ---------------------------------------------------------------- cities
# Facts here are about the towns themselves. "spot" lines are written per service.
CITIES = [
    {
        "key": "orlando", "spot_short": 'Lake Eola', "tip": 'Plan around I-4 and downtown event traffic, especially on game and concert nights. Getting ready close to your venue saves time and keeps the schedule calm.', "photo_spots": ['Lake Eola Park and its swan boats', 'The brick streets of Thornton Park', "Leu Gardens' rose garden and oaks", "Downtown's skyline and rooftops"], "name": "Orlando", "county": "Orange County", "file_suffix": "orlando",
        "intro": "Our studio is in southwest Orlando, so the whole city is home turf, from downtown and Lake Eola to College Park, Thornton Park, Baldwin Park, Dr. Phillips and the resort hotels along International Drive.",
        "ready": "a downtown hotel suite, a home in College Park or a resort along International Drive",
        "near": ["Winter Park", "Windermere", "Lake Nona", "Kissimmee"],
        "spot": {
            "bridal": "Orlando weddings range from downtown ballrooms to lakeside gardens, and the Florida humidity is the constant, so every look is built to last.",
            "quince": "Orlando has a big, proud quinceañera tradition, and we love being part of the morning before the entrance.",
            "sweet16": "From downtown rooftops to backyard parties, Orlando sweet sixteens get glam that keeps up with the dance floor.",
            "occasion": "Galas downtown, proms across Orange County and engagement shoots by Lake Eola all start with getting ready.",
            "corporate": "Orlando hosts conferences year-round, and the convention hotels along International Drive keep speakers and teams in front of cameras.",
            "editorial": "Orlando's studios, murals and city streets make it a busy place for fashion, product and music-video shoots.",
        },
    },
    {
        "key": "winter-park", "spot_short": 'Central Park on Park Avenue', "tip": 'Park Avenue gets busy on weekends, so we plan arrival and parking ahead and build a little buffer into your timeline.', "photo_spots": ['Central Park on Park Avenue', 'Oak-lined brick streets', "Rollins College's Spanish-style campus", 'Lakeside views on the Chain of Lakes'], "name": "Winter Park", "county": "Orange County", "file_suffix": "winter-park-fl",
        "intro": "Winter Park is known for Park Avenue's boutiques and cafés, brick streets shaded by oaks, Central Park, Rollins College and the Winter Park Chain of Lakes.",
        "ready": "a home near Park Avenue, a boutique hotel or a lakeside house on the Chain of Lakes",
        "near": ["Maitland", "Baldwin Park", "Orlando", "Altamonte Springs"],
        "spot": {
            "bridal": "Winter Park brides often take photos under the oaks and along the brick streets, so we keep hair and makeup soft, classic and humidity-proof.",
            "quince": "For Winter Park quinceañeras, we schedule around photos in the park and a long night of dancing.",
            "sweet16": "Winter Park sweet sixteens get fresh, polished looks that feel right for a garden party or a night out on Park Avenue.",
            "occasion": "Engagement shoots on Park Avenue and the lakes, plus galas and milestone dinners, are classic Winter Park bookings.",
            "corporate": "Winter Park's offices, Rollins College events and nearby Maitland businesses are a short drive for team headshot days.",
            "editorial": "Brick streets, Mediterranean-style buildings and lakefront light give Winter Park shoots an editorial feel.",
        },
    },
    {
        "key": "lake-nona", "spot_short": 'Lake Nona Town Center', "tip": 'With Orlando International Airport minutes away, Lake Nona is easy for out-of-town family and friends. We can schedule around arrivals so everyone gets ready together.', "photo_spots": ["Lake Nona Town Center's public art", 'Modern architecture around Medical City', 'Lakeside paths and boardwalks', 'Open skies at golden hour'], "name": "Lake Nona", "county": "Orlando, Orange County", "file_suffix": "lake-nona-fl",
        "intro": "Lake Nona is Orlando's master-planned community in the southeast, home to Lake Nona Town Center, Medical City and the USTA National Campus, minutes from Orlando International Airport.",
        "ready": "a home in one of Lake Nona's neighborhoods, a Town Center hotel or a rental near the airport",
        "near": ["Narcoossee", "St. Cloud", "Orlando", "Kissimmee"],
        "spot": {
            "bridal": "Lake Nona weddings mix modern design with lakeside settings, and we often get ready alongside out-of-town guests flying into Orlando International.",
            "quince": "Lake Nona families hosting a quinceañera can have the whole court styled at home before heading to the venue.",
            "sweet16": "For a Lake Nona sweet sixteen, we bring the glam to you so the party starts the moment everyone is ready.",
            "occasion": "Lake Nona's modern architecture and lakes make a striking backdrop for engagement and maternity sessions.",
            "corporate": "Medical City, the USTA campus and Lake Nona's growing business community make it a natural fit for headshot days and corporate events.",
            "editorial": "Clean, modern architecture and public art around Lake Nona Town Center suit fashion and product shoots.",
        },
    },
    {
        "key": "windermere", "spot_short": 'the lake', "tip": 'Many Windermere homes sit on private, gated streets, so share gate details with us ahead of time and we arrive right on schedule.', "photo_spots": ['Lakefront docks on the Butler Chain', "Windermere's small-town center", 'Oak canopies over quiet streets', 'Golden hour over the lakes'], "name": "Windermere", "county": "Orange County", "file_suffix": "windermere-fl",
        "intro": "Windermere is a small town on the Butler Chain of Lakes in west Orange County, known for lakefront homes, quiet streets and its neighbors Dr. Phillips and Horizon West, a short drive from our studio.",
        "ready": "a lakefront home on the Butler Chain, a family home in Windermere or a nearby resort",
        "near": ["Dr. Phillips", "Horizon West", "Winter Garden", "Ocoee"],
        "spot": {
            "bridal": "Windermere weddings often happen at private lakefront homes, and we set up right where you're getting ready.",
            "quince": "Windermere quinceañeras often start with getting ready at home with family, and we style the whole court there.",
            "sweet16": "For Windermere sweet sixteens, we come to the house so friends can get ready together.",
            "occasion": "Lake views and golden-hour light on the Butler Chain make Windermere a favorite for engagement and maternity sessions.",
            "corporate": "Windermere and Dr. Phillips are close to our studio, which makes quick headshot sessions and executive appointments easy.",
            "editorial": "Lakefront estates and lush landscaping give Windermere shoots a luxe, natural look.",
        },
    },
    {
        "key": "kissimmee", "spot_short": 'Lakefront Park', "tip": 'US 192 and the roads near the theme parks get heavy traffic, especially in peak travel seasons, so we plan travel time generously.', "photo_spots": ['Lakefront Park on Lake Tohopekaliga', 'Historic downtown Kissimmee', 'Resort pools and gardens', 'Sunsets over Lake Toho'], "name": "Kissimmee", "county": "Osceola County", "file_suffix": "kissimmee-fl",
        "intro": "Kissimmee, in Osceola County, sits on Lake Tohopekaliga with a historic downtown, a lakefront park and the resorts and vacation homes along US 192 near the theme parks.",
        "ready": "a vacation home, a resort suite along US 192 or a family home near downtown Kissimmee",
        "near": ["Celebration", "St. Cloud", "Poinciana", "Lake Buena Vista"],
        "spot": {
            "bridal": "Many Kissimmee weddings bring families in from out of town who stay in vacation homes, so we often style the whole party in one big house.",
            "quince": "Kissimmee has a vibrant Hispanic community and a strong quinceañera tradition, and our artists love being part of these celebrations.",
            "sweet16": "Kissimmee sweet sixteens get glam that holds up through photos by the lake and a full night of dancing.",
            "occasion": "Lakefront sunsets on Lake Toho and the resorts nearby make Kissimmee a great setting for engagement shoots and celebrations.",
            "corporate": "Resorts near the theme parks host meetings and incentive trips year-round, and we style speakers and teams on site.",
            "editorial": "Resort pools, lakefront scenery and Old Florida character give Kissimmee shoots plenty of variety.",
        },
    },
    {
        "key": "winter-garden", "spot_short": 'Plant Street', "tip": "Downtown's Saturday farmers market brings crowds to Plant Street, so we plan Saturday-morning arrivals with extra time.", "photo_spots": ['Historic Plant Street storefronts', 'The West Orange Trail', 'Lake Apopka sunsets', "Downtown's pavilion and fountains"], "name": "Winter Garden", "county": "Orange County", "file_suffix": "winter-garden-fl",
        "intro": "Winter Garden is known for historic Plant Street, its downtown farmers market, the West Orange Trail and fast-growing neighborhoods in Horizon West near Lake Apopka.",
        "ready": "a home in Horizon West, a downtown loft near Plant Street or a family home in west Orange County",
        "near": ["Windermere", "Oakland", "Ocoee", "Clermont"],
        "spot": {
            "bridal": "Winter Garden weddings often lean rustic or garden-style, so we pair soft, romantic looks with long-wear products for outdoor heat.",
            "quince": "For Winter Garden quinceañeras, we style the court at home before photos downtown and the big entrance.",
            "sweet16": "A Winter Garden sweet sixteen calls for fresh glam that looks great in photos on Plant Street and on the dance floor.",
            "occasion": "Historic downtown Winter Garden is a charming backdrop for engagement photos, birthdays and anniversaries.",
            "corporate": "Growing businesses across west Orange County book us for team headshots and company events.",
            "editorial": "Plant Street's historic storefronts and nearby open land give Winter Garden shoots small-town character.",
        },
    },
    {
        "key": "lake-mary", "spot_short": 'Colonial TownPark', "tip": 'Traffic on I-4 through Seminole County can slow things down at rush hour, so weekday bookings are timed around the commute.', "photo_spots": ["Colonial TownPark's walkable streets", 'Central Park in Lake Mary', 'Tree-lined Heathrow neighborhoods', 'Modern office campuses'], "name": "Lake Mary", "county": "Seminole County", "file_suffix": "lake-mary-fl",
        "intro": "Lake Mary, in Seminole County along I-4, is home to corporate offices, Colonial TownPark and quiet residential neighborhoods like Heathrow.",
        "ready": "a home in Heathrow, a hotel near Colonial TownPark or a family home in Seminole County",
        "near": ["Sanford", "Heathrow", "Longwood", "Winter Springs"],
        "spot": {
            "bridal": "Lake Mary brides often get ready at home or at a nearby hotel before heading to venues across Seminole County, and we travel to wherever that is.",
            "quince": "For Lake Mary quinceañeras, we bring the team to the house so the whole court is ready before photos.",
            "sweet16": "Lake Mary sweet sixteens get fresh, polished glam for the guest of honor and her friends.",
            "occasion": "Colonial TownPark and Lake Mary's parks are easy spots for engagement photos and celebrations.",
            "corporate": "Lake Mary is one of Central Florida's busiest office hubs, which makes it a natural home for team headshot days and corporate events.",
            "editorial": "Modern office campuses and green parks around Lake Mary work well for corporate and lifestyle shoots.",
        },
    },
    {
        "key": "sanford", "spot_short": 'the Riverwalk', "tip": 'Downtown Sanford is popular on weekend evenings, so we schedule hair and makeup to finish before photos on the Riverwalk.', "photo_spots": ['The Riverwalk on Lake Monroe', 'Historic First Street storefronts', 'Brick streets and restored buildings', 'Sunset over Lake Monroe'], "name": "Sanford", "county": "Seminole County", "file_suffix": "sanford-fl",
        "intro": "Sanford sits on Lake Monroe in Seminole County, with a historic downtown of brick streets and restored buildings, a lakefront Riverwalk and Orlando Sanford International Airport.",
        "ready": "a home near historic downtown, a hotel by the airport or a house near Lake Monroe",
        "near": ["Lake Mary", "DeBary", "Heathrow", "Winter Springs"],
        "spot": {
            "bridal": "Historic downtown Sanford and the Lake Monroe waterfront make for beautiful wedding photos, and we keep looks fresh for the lakeside breeze and heat.",
            "quince": "Sanford quinceañeras can take photos on the brick streets downtown, and we style the court beforehand.",
            "sweet16": "For Sanford sweet sixteens, we bring glam to the house so the group is ready together.",
            "occasion": "The Riverwalk and downtown's restored buildings make Sanford a favorite for engagement and anniversary photos.",
            "corporate": "We style teams across Seminole County, from downtown Sanford businesses to offices near the airport.",
            "editorial": "Brick streets, historic storefronts and Lake Monroe views give Sanford shoots a timeless look.",
        },
    },
    {
        "key": "dr-phillips", "name": "Dr. Phillips", "county": "Southwest Orlando, Orange County", "file_suffix": "dr-phillips-fl",
        "spot_short": "Turkey Lake", "tip": "Sand Lake Road's Restaurant Row gets busy in the evenings, so we time evening bookings to beat the dinner rush.",
        "photo_spots": ["Bill Frederick Park at Turkey Lake", "Restaurant Row on Sand Lake Road", "Lakefront streets around Bay Hill", "Oak-shaded neighborhood streets"],
        "intro": "Dr. Phillips is the southwest Orlando community around Sand Lake Road's Restaurant Row, Bay Hill and a string of lakes, and it's right next to our studio.",
        "ready": "a home near Bay Hill, a lakefront house or a hotel near Sand Lake Road",
        "near": ["Windermere", "Bay Hill", "International Drive", "Orlando"],
        "spot": {
            "bridal": "Dr. Phillips brides are minutes from our studio, so you can choose a studio appointment or have us come to the house with no long drive.",
            "quince": "For Dr. Phillips quinceañeras, the court can get ready at home or at our nearby studio before photos and the entrance.",
            "sweet16": "Dr. Phillips sweet sixteens are close to home for us, which makes group glam at the house easy to schedule.",
            "occasion": "With Restaurant Row nearby, Dr. Phillips is a favorite for date nights, birthday dinners and anniversaries, and we can get you ready first.",
            "corporate": "Dr. Phillips offices and the convention hotels on nearby International Drive are a short drive for headshots and speaker makeup.",
            "editorial": "Lakefront homes and modern dining spaces in Dr. Phillips make easy, close-by locations for lifestyle and brand shoots.",
        },
    },
    {
        "key": "celebration", "name": "Celebration", "county": "Osceola County", "file_suffix": "celebration-fl",
        "spot_short": "the lakefront downtown", "tip": "Downtown Celebration hosts seasonal events that draw crowds, so we check the town calendar and plan parking ahead.",
        "photo_spots": ["The lakefront promenade downtown", "Market Street's storefronts", "Front-porch neighborhood streets", "Boardwalk nature trails"],
        "intro": "Celebration is a planned town in Osceola County, known for its walkable lakeside downtown, front-porch homes and nature trails, close to the theme park resorts.",
        "ready": "a home in one of Celebration's neighborhoods, a downtown hotel or a vacation rental nearby",
        "near": ["Kissimmee", "Lake Buena Vista", "Four Corners", "Orlando"],
        "spot": {
            "bridal": "Celebration's lakeside downtown and storybook streets are made for wedding photos, and we keep looks soft and lasting for Florida weather.",
            "quince": "For Celebration quinceañeras, photos by the lake downtown are a beautiful start, and we style the court beforehand.",
            "sweet16": "A Celebration sweet sixteen deserves fresh glam for photos around the lake and a night of dancing.",
            "occasion": "Celebration's downtown and front-porch streets are a classic backdrop for engagement, anniversary and family photos.",
            "corporate": "Businesses in Celebration and the resorts nearby book us for headshots and company events.",
            "editorial": "Celebration's picture-perfect streets and lakefront give lifestyle and fashion shoots a polished, cinematic look.",
        },
    },
    {
        "key": "clermont", "name": "Clermont", "county": "Lake County", "file_suffix": "clermont-fl",
        "spot_short": "Waterfront Park", "tip": "Clermont is west of Orlando along SR 50, so we plan travel time for weekend traffic and let you know any travel fee up front.",
        "photo_spots": ["Waterfront Park on Lake Minneola", "Views from the Citrus Tower", "Historic downtown Clermont", "Rolling hills at sunset"],
        "intro": "Clermont, in Lake County, stands out for its rolling hills, the Clermont Chain of Lakes, Waterfront Park on Lake Minneola and the historic Citrus Tower.",
        "ready": "a lakefront home on the Clermont Chain of Lakes, a family home or a rental in the hills",
        "near": ["Minneola", "Winter Garden", "Groveland", "Montverde"],
        "spot": {
            "bridal": "Clermont's hills and lakes give weddings rare Central Florida views, and our long-wear looks hold up for outdoor ceremonies.",
            "quince": "For Clermont quinceañeras, we style the court at home before photos by the lake and the grand entrance.",
            "sweet16": "Clermont sweet sixteens get glam that looks great in golden-hour photos over the lakes.",
            "occasion": "Lake Minneola's waterfront and Clermont's hilltop views are a stunning setting for engagement and maternity sessions.",
            "corporate": "We travel to Clermont and south Lake County for team headshots and company events.",
            "editorial": "Rolling hills, lakes and open sky give Clermont shoots a look you won't find elsewhere in Central Florida.",
        },
    },
    {
        "key": "lake-buena-vista", "name": "Lake Buena Vista", "county": "Orange County", "file_suffix": "lake-buena-vista-fl",
        "spot_short": "your resort", "tip": "Resort hotels in Lake Buena Vista have their own rules for vendors and parking, so share your hotel details early and we'll handle check-in with the property.",
        "photo_spots": ["Resort gardens and pools", "Lakeside walkways", "Grand hotel lobbies and staircases", "Golden hour by the water"],
        "intro": "Lake Buena Vista is the resort area by the theme parks, home to Disney Springs and a cluster of resort hotels that host destination weddings, conventions and family celebrations.",
        "ready": "a resort suite, a hotel near Disney Springs or a vacation home nearby",
        "near": ["Celebration", "Dr. Phillips", "Kissimmee", "Windermere"],
        "spot": {
            "bridal": "Many Lake Buena Vista weddings are destination weddings, so we style brides and their parties right in the resort suite.",
            "quince": "Lake Buena Vista resorts are a popular choice for quinceañeras, and we get the court ready in the suite before the entrance.",
            "sweet16": "For a Lake Buena Vista sweet sixteen at a resort, we bring the glam to the room so the group is ready together.",
            "occasion": "Anniversaries, vow renewals and milestone birthdays at Lake Buena Vista resorts all start with getting ready in the suite.",
            "corporate": "Lake Buena Vista's resort hotels host conferences year-round, and we style speakers, presenters and teams on site.",
            "editorial": "Resort pools, gardens and grand interiors in Lake Buena Vista give brand and lifestyle shoots a luxe setting.",
        },
    },
]

from src.local_more import MORE_CITIES  # noqa: E402
CITIES += MORE_CITIES

SVC = {s["key"]: s for s in SERVICES}
CITY = {c["key"]: c for c in CITIES}


def file_for(svc, city):
    if city["key"] == "orlando":
        return svc["orlando_file"]
    return f'{svc["slug"]}-{city["file_suffix"]}.html'


def hub_file(city):
    return f'hair-makeup-artist-{city["file_suffix"]}.html'


def _pick(lst, seed, n):
    """Pick n photos starting at an offset unique to the page, so pages don't repeat the same set."""
    start = seed % len(lst)
    return [lst[(start + k * 3) % len(lst)] for k in range(min(n, len(lst)))] if len(lst) >= n else lst[:n]


def _lc_the(x):
    return 'the ' + x[4:] if x.startswith('The ') else x


def _seed(*parts):
    return sum(ord(ch) * (i + 1) for i, ch in enumerate("".join(parts)))


def service_city_body(svc, city):
    def body(pic, img, ARROW, TEXT):
        seed = _seed(svc["key"], city["key"])
        photos = _pick(svc["photos"], seed, 3)
        name, here = city["name"], f'in {city["name"]}'
        inc_items = svc["includes"] if city["key"] == "orlando" else [svc["includes"][(seed + k) % 5] for k in range(3)]
        inc = "".join(f"<li>{x}</li>" for x in inc_items)
        steps = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in svc["steps"])
        others = "".join(
            f'<a class="link-row" href="{file_for(s, city)}"><div><h3>{s["short"]}</h3><span class="sub">{s["name"]} {here}</span></div>{ARROW}</a>'
            for s in SERVICES if s["key"] != svc["key"])
        byname = {c["name"]: c for c in CITIES}
        near = [byname[n] for n in city["near"] if n in byname]
        near_links = "".join(f'<li><a href="{file_for(svc, c)}">{svc["short"]} in {c["name"]}</a></li>' for c in near) + '<li><a href="areas-we-serve.html">All areas</a></li>'
        faqs = [
            (f"Do you travel to {name}?", f"Yes. We come to you {here} and nearby, including {', '.join(city['near'][:-1])} and {city['near'][-1]}. You can also book an appointment at our Orlando studio."),
            (f"Is there a travel fee for {name}?", "Any travel fee depends on your exact location and headcount, and it's always listed in your quote. No hidden fees."),
        ] + (svc["faq"] if city["key"] == "orlando" else [
            (f"Can you do touch-ups before photos at {city['spot_short']}?",
             f"Yes. Depending on your booking, your artist can stay for touch-ups or travel with you. Popular {name} spots like {city['photo_spots'][1][0].lower() + city['photo_spots'][1][1:]} and {city['photo_spots'][2][0].lower() + city['photo_spots'][2][1:]} are easy to plan around."),
            svc["faq"][_seed(city['key']) % 2]])
        faq_html = "".join(f'<details><summary>{q}</summary><div class="answer">{a}</div></details>' for q, a in faqs)
        tq = "?type=" + svc["type"] if svc["type"] else ""
        spots = "".join(f"<li>{x}</li>" for x in city["photo_spots"])
        local = f"""<section class="band dark" aria-labelledby="local-title">
  <div class="wrap split">
    <div>
      <span class="label eyebrow">Planning in {name}</span>
      <h2 id="local-title" class="h-lg">Know <em>before</em> you book</h2>
      <p class="mt-m">{city['tip']}</p>
      <p>Tell us your address and start time when you check your date, and we'll build the schedule around it. Our <a href="{svc['orlando_file']}">{svc['name'].lower()}</a> page has more on how booking works.</p>
    </div>
    <div>
      <span class="label eyebrow">Favorite spots for photos</span>
      <ul class="checklist">{spots}</ul>
    </div>
  </div>
</section>"""
        steps_band = f"""<section class="band dark" aria-labelledby="how-title">
  <div class="wrap">
    <span class="label eyebrow">How booking works</span>
    <h2 id="how-title" class="statement h-xl">Simple, <em>start to finish</em></h2>
    <ol class="steps">{steps}</ol>
  </div>
</section>"""
        how = (steps_band + local) if city["key"] == "orlando" else local
        return f"""
<section class="page-hero">
  {pic(photos[0], f"{svc['name']} by True Artistry, serving {name}", w=2000, eager=True)}
  <div class="inner wrap"><span class="label">{svc['name']} · {name}, FL</span><h1>{svc['h1']}<br><em>in {name}</em></h1><p>{svc['lede']}</p><div class="actions mt-m"><a class="btn light" href="inquire.html{tq}">Check your date</a></div></div>
</section>

<section class="sheet" aria-labelledby="loc-title">
  <div class="wrap">
    <span class="label eyebrow">{svc['short']} · {city['county']}</span>
    <h2 id="loc-title" class="statement h-lg">{svc['short']} <em>in</em> {name}</h2>
    <div class="split">
      <div>
        <p class="lede">{city['spot'][svc['key']]}</p>
        <p>{city['intro']}</p>
        <p>Whether you're getting ready in {city['ready']}, our artists bring a full professional kit and set up where you are. Prefer to come to us? Our studio is at 7350 Futures Dr in Orlando.</p>
      </div>
      <figure>{pic(photos[1], f"{svc['name']} for a client from {name}")}</figure>
    </div>
  </div>
</section>

<section class="band paper" aria-labelledby="inc-title">
  <div class="wrap split">
    <div>
      <span class="label eyebrow">What's included</span>
      <h2 id="inc-title" class="h-lg">Your {svc['noun']}, <em>covered</em></h2>
      <ul class="checklist mt-m">{inc}</ul>
    </div>
    <figure>{pic(photos[2], f"True Artistry {svc['short'].lower()} look")}</figure>
  </div>
</section>

{how}

{REVIEWS(svc['key'], 3, offset=seed, heading="Kind <em>words</em>")}
<section class="band" aria-labelledby="faq-title">
  <div class="narrow">
    <h2 id="faq-title" class="h-lg">{name} <em>questions</em></h2>
    <div class="faq mt-m">{faq_html}</div>
  </div>
</section>

<section class="band paper" aria-labelledby="more-title">
  <div class="wrap">
    <h2 id="more-title" class="label">More services in {name}</h2>
    <div class="link-rows">{others}</div>
    <h2 class="label mt-m">{svc['short']} nearby</h2>
    <ul class="near-list">{near_links}</ul>
  </div>
</section>
"""
    return body


def hub_body(city):
    def body(pic, img, ARROW, TEXT):
        seed = _seed("hub", city["key"])
        rows = "".join(
            f'<a class="link-row" href="{file_for(s, city)}"><div><h3>{s["short"]}</h3><span class="sub">{s["lede"]}</span></div>{ARROW}</a>'
            for s in SERVICES)
        spots = "".join(f"<li>{city['spot'][s['key']]}</li>" for s in SERVICES[:3])
        others = "".join(f'<li><a href="{hub_file(c)}">{c["name"]}</a></li>' for c in CITIES if c["key"] != city["key"])
        hero = _pick(SVC["bridal"]["photos"], seed, 1)[0]
        return f"""
<section class="page-hero">
  {pic(hero, f"Hair and makeup by True Artistry, serving {city['name']}", w=2000, eager=True)}
  <div class="inner wrap"><span class="label">Hair &amp; makeup artists · {city['county']}</span><h1>{city['name']}</h1><p>Bridal, quinceañera, sweet sixteen, special occasion, corporate and editorial hair and makeup, on location in {city['name']} or at our Orlando studio.</p><div class="actions mt-m"><a class="btn light" href="inquire.html">Check your date</a></div></div>
</section>
<section class="sheet" aria-labelledby="hub-title">
  <div class="wrap">
    <span class="label eyebrow">Serving {city['name']}</span>
    <h2 id="hub-title" class="statement h-lg">Getting ready <em>in</em> {city['name']}</h2>
    <div class="narrow mt-m"><p class="lede">{city['intro']}</p><ul class="checklist">{spots}</ul></div>
  </div>
</section>
{REVIEWS("home", 3, offset=seed, heading="Kind <em>words</em>")}
<section class="band" aria-labelledby="svc-title">
  <div class="wrap">
    <h2 id="svc-title" class="label">Services in {city['name']}</h2>
    <div class="link-rows">{rows}</div>
    <h2 class="label mt-m">Other areas we serve</h2>
    <ul class="near-list">{others}<li><a href="areas-we-serve.html">All areas</a></li></ul>
  </div>
</section>
"""
    return body


def _schema(svc, city, file):
    data = {
        "@context": "https://schema.org", "@type": "Service",
        "name": f'{svc["name"]} in {city["name"]}, FL', "serviceType": svc["name"],
        "url": f"{SITE}/{file}",
        "areaServed": {"@type": "City", "name": city["name"], "containedInPlace": {"@type": "State", "name": "Florida"}},
        "provider": {"@id": f"{SITE}/#business"},
    }
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": city["name"], "item": f"{SITE}/{hub_file(city)}"},
        {"@type": "ListItem", "position": 3, "name": svc["short"], "item": f"{SITE}/{file}"}]}
    return ("".join(f'\n<script type="application/ld+json">{json.dumps(d)}</script>' for d in (data, crumbs)))


def _title(core):
    for t in (f"{core}, FL | True Artistry", f"{core} | True Artistry", f"{core}, FL", core):
        if len(t) <= 60:
            return t
    return core


def local_pages():
    pages = []
    for city in CITIES:
        for svc in SERVICES:
            f = file_for(svc, city)
            if f == "bridal-hair-makeup-orlando.html":
                continue  # the main bridal page already covers Orlando
            pages.append({
                "file": f, "body": service_city_body(svc, city),
                "title": _title(f'{svc["tshort"]} in {city["name"]}'),
                "description": f'{svc["name"]} in {city["name"]}, FL. {city["spot"][svc["key"]]}'[:158].rsplit(" ", 1)[0] + "…"
                if len(f'{svc["name"]} in {city["name"]}, FL. {city["spot"][svc["key"]]}') > 160 else f'{svc["name"]} in {city["name"]}, FL. {city["spot"][svc["key"]]}',
                "extra_head": _schema(svc, city, f),
                "closing": {"eyebrow": f'{svc["short"]} in {city["name"]}', "text": "Share your date, location and number of people. We reply with availability and a quote within 1 business day.",
                            "href": "inquire.html" + ("?type=" + svc["type"] if svc["type"] else "")},
            })
        pages.append({
            "file": hub_file(city), "body": hub_body(city),
            "title": "Hair & Makeup Services Across Orlando | True Artistry" if city["key"] == "orlando" else _title(f'Hair & Makeup Artist in {city["name"]}'),
            "closing": {"eyebrow": f'Now booking in {city["name"]}', "text": "Share your date, location and number of people. We reply with availability and a quote within 1 business day.", "href": "inquire.html"},
            "description": f'Bridal, quinceañera, sweet sixteen, special occasion, corporate and editorial hair and makeup in {city["name"]}, FL. On location or at our Orlando studio.',
        })
    return pages
