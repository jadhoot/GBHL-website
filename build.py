#!/usr/bin/env python3
"""Builds the static Georgian Bay Hockey Lab site into ./site"""
import json, os, html
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = ROOT  # run from inside the website folder: python3 build.py
DOMAIN = "https://georgianbayhockeylab.ca"
IG = "https://www.instagram.com/georgianbayhockeylab/"
MAPS = "https://maps.app.goo.gl/iUxo5ACNrso6VTqg7"
LAT, LNG = 44.4887907, -79.788548
# Fill these in when GBHL sends them; they flow into every page + schema.
EMAIL = ""   # e.g. "info@georgianbayhockeylab.ca"
PHONE = ""   # e.g. "+1-705-555-0123"
STREET, TOWN, POSTAL = "21 Bertram Industrial Pkwy", "Springwater, ON", "L9X 1A2"

def esc(s): return html.escape(s, quote=True)

def img(name, alt, cls="", eager=False, w=None, h=None):
    p = os.path.join(SITE, "images", name)
    if os.path.exists(p) and not (w and h):
        w, h = Image.open(p).size
    lazy = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="images/{name}" alt="{esc(alt)}" width="{w}" height="{h}" {lazy}{c}>'

ORG = {
    "@type": ["SportsActivityLocation", "LocalBusiness"],
    "@id": DOMAIN + "/#gbhl",
    "name": "Georgian Bay Hockey Lab",
    "alternateName": ["GBHL", "Georgian Bay Hockey Lab (GBHL)"],
    "slogan": "Train. Develop. Perform.",
    "description": "Georgian Bay Hockey Lab (GBHL) is Simcoe County's home for elite off-ice hockey development: synthetic ice, dryland turf, video analysis, goalie and shooting coaching, and a players' lounge. Opening November 2027.",
    "url": DOMAIN + "/",
    "logo": DOMAIN + "/images/georgian-bay-hockey-lab-gbhl-logo.png",
    "image": DOMAIN + "/images/gbhl-og-share-image.jpg",
    "foundingDate": "2026",
    "founder": [{"@type": "Person", "name": "Heather Burbidge"}, {"@type": "Person", "name": "Sarah Butterworth"}],
    "sport": "Ice hockey",
    "areaServed": ["Simcoe County", "Midland", "Penetanguishene", "Barrie", "Collingwood", "Wasaga Beach", "Orillia", "Springwater", "Georgian Bay"],
    "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
    "hasMap": MAPS,
    "address": {"@type": "PostalAddress", "addressRegion": "ON", "addressCountry": "CA",
                **({"streetAddress": STREET} if STREET else {}), **({"addressLocality": TOWN} if TOWN else {}),
                **({"postalCode": POSTAL} if POSTAL else {})},
    "sameAs": [IG, MAPS],
    "sponsor": None,
    "knowsAbout": ["hockey training", "off-ice hockey training", "synthetic ice", "goalie coaching", "shooting coaching", "dryland training", "hockey video analysis", "youth hockey development"],
}
del ORG["sponsor"]
if EMAIL: ORG["email"] = EMAIL
if PHONE: ORG["telephone"] = PHONE

NAV = [("index.html", "Home"), ("the-lab.html", "The Lab"), ("team.html", "Team"), ("community.html", "Community"), ("contact.html", "Contact")]

def head(page, title, desc, keywords, image, schema):
    url = DOMAIN + "/" + ("" if page == "index.html" else page)
    graph = {"@context": "https://schema.org", "@graph": [ORG] + schema + [{
        "@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc,
        "isPartOf": {"@type": "WebSite", "@id": DOMAIN + "/#site", "url": DOMAIN + "/", "name": "Georgian Bay Hockey Lab", "publisher": {"@id": DOMAIN + "/#gbhl"}},
        "about": {"@id": DOMAIN + "/#gbhl"}, "primaryImageOfPage": DOMAIN + "/images/" + image, "inLanguage": "en-CA"}]}
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}]
    if page != "index.html":
        crumbs.append({"@type": "ListItem", "position": 2, "name": dict(NAV)[page], "item": url})
    graph["@graph"].append({"@type": "BreadcrumbList", "itemListElement": crumbs})
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="keywords" content="{esc(keywords)}">
<meta name="author" content="Georgian Bay Hockey Lab">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0b0b0c">
<meta name="geo.region" content="CA-ON">
<meta name="geo.placename" content="Simcoe County, Ontario">
<meta name="geo.position" content="{LAT};{LNG}">
<meta name="ICBM" content="{LAT}, {LNG}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Georgian Bay Hockey Lab">
<meta property="og:locale" content="en_CA">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/images/{image}">
<meta property="og:image:alt" content="Georgian Bay Hockey Lab (GBHL)">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{DOMAIN}/images/{image}">
<link rel="icon" type="image/png" sizes="32x32" href="images/favicon-32.png">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@1,700;1,800&family=Barlow:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header(page)}
<main id="main">
"""

def header(page):
    CUR = " aria-current='page'"
    links = "".join(f'<a href="{h}"{CUR if h == page else ""}>{t}</a>' for h, t in NAV)
    return f"""<header class="site-head">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Georgian Bay Hockey Lab home">
      <img src="images/georgian-bay-hockey-lab-gbhl-logo.png" alt="Georgian Bay Hockey Lab GBHL logo" width="640" height="433">
      <b>Georgian Bay Hockey Lab<small>Simcoe County, Ontario</small></b>
    </a>
    <button class="menu-btn" aria-controls="nav" aria-expanded="false" aria-label="Open menu"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="Main">{links}
      <div class="nav-socials"><a href="{IG}" target="_blank" rel="noopener" aria-label="GBHL Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/></svg><span>Instagram</span></a><a href="{MAPS}" target="_blank" rel="noopener" aria-label="GBHL Google Maps"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg><span>Google Maps</span></a></div>
      <a class="btn" href="contact.html#waitlist"><span>Start Training</span></a></nav>
  </div>
</header>"""

def contact_lines():
    e = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else '<span class="tbc">Email coming soon</span>'
    p = f'<a href="tel:{PHONE}">{PHONE}</a>' if PHONE else '<span class="tbc">Phone coming soon</span>'
    return e, p

def footer():
    e, p = contact_lines()
    addr = ", ".join(x for x in [STREET, TOWN] if x) or "Simcoe County, Ontario"
    return f"""</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <img class="foot-logo" src="images/georgian-bay-hockey-lab-gbhl-logo.png" alt="Georgian Bay Hockey Lab logo" width="640" height="433" loading="lazy">
        <p>Simcoe County's home for elite off-ice hockey development. Built for athletes. Opening November 2027.</p>
      </div>
      <div><h4>Explore</h4><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
      <div><h4>Get involved</h4><ul>
        <li><a href="contact.html#waitlist">Early access list</a></li>
        <li><a href="contact.html#apply">Coach with us</a></li>
        <li><a href="contact.html#advertise">Advertise at GBHL</a></li>
        <li><a href="community.html#merch">GBHL merch</a></li></ul></div>
      <div><h4>Find us</h4><ul>
        <li><a href="{MAPS}" target="_blank" rel="noopener">{esc(addr)}, {esc(POSTAL)} · Google Maps</a></li>
        <li>{e}</li><li>{p}</li>
        <li><a class="social-link" href="{IG}" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/></svg> Instagram @georgianbayhockeylab</a></li><li><a class="social-link" href="{MAPS}" target="_blank" rel="noopener" aria-label="Google Maps"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg> Google Maps directions</a></li></ul></div>
    </div>
    <div class="legal"><span>&copy; <span data-year>2026</span> Georgian Bay Hockey Lab. Train. Develop. Perform.</span><span>Facility images marked "Concept rendering" show the planned Lab.</span></div>
  </div>
</footer>
<script src="js/site.js" defer></script>
</body>
</html>
"""

def cta(title="The vision is ours. The next chapter is yours.", text="Be first in line for programs, ice time and opening-week sessions."):
    return f"""<section class="band cta"><div class="wrap">
  <div><h2>{title}</h2><p style="margin:0;max-width:52ch">{text}</p></div>
  <div class="btns" style="margin:0"><a class="btn" href="contact.html#waitlist"><span>Join the early-access list</span></a></div>
</div></section>"""

def zone_card(imgname, alt, title, text, tag="Concept rendering"):
    t = f'<span class="tag">{tag}</span>' if tag else ""
    return f'<article class="card reveal"><figure>{img(imgname, alt)}{t}</figure><div class="body"><h3>{title}</h3><p>{text}</p></div></article>'

COACHES = [
    ("masen-downs-gbhl-goalie-coach-u15.jpg", "Masen Downs, GBHL goalie coach for U15 and under, in a white Bauer goalie mask", "Masen Downs", "Goalie coach, U15 &amp; under",
     "Goaltending development for U15 and under: stance, tracking, movement and the confidence to own the crease.", "Goaltending"),
    ("brendan-williams-gbhl-shooting-coach.jpg", "Brendan Williams, GBHL shooting coach, in a white #9 junior hockey jersey", "Brendan Williams", "Shooting coach",
     "A right-shooting centre from Phelpston who plays junior for the Penetang Kings and won a VIJHL title with the Peninsula Panthers. Hone your shot. Build your confidence.", "Shooting"),
    ("nathan-cloutier-gbhl-coach.jpg", "Nathan Cloutier, GBHL coaching staff, smiling in a CCM helmet", "Nathan Cloutier", "Coaching staff",
     "A forward from Penetanguishene who came up through AAA with the North Central Predators, York Simcoe Express and Barrie Colts U18.", "Player development"),
    ("ty-hutton-gbhl-coach.jpg", "Ty Hutton, GBHL coaching staff, in a purple and gold #10 jersey", "Ty Hutton", "Coaching staff",
     "A forward from Midland who suits up for the Penetang Kings in the Provincial Junior Hockey League.", "Player development"),
]

def person(c, full=True):
    f, alt, name, role, bio, focus = c
    meta = f'<div class="meta">Focus: {focus}</div>' if full else ""
    return f'<article class="person reveal"><figure>{img(f, alt)}</figure><div class="body"><div class="role">{role}</div><h3>{name}</h3><p>{bio}</p>{meta}</div></article>'

def person_schema(name, role, url_page):
    return {"@type": "Person", "name": name, "jobTitle": role, "worksFor": {"@id": DOMAIN + "/#gbhl"}, "url": DOMAIN + "/" + url_page}

FAQ = [
    ("When does Georgian Bay Hockey Lab open?", "GBHL is scheduled to open in November 2027. Join the early-access list and you'll hear about programs, pricing and opening-week sessions first."),
    ("Where is GBHL?", "GBHL is in Simcoe County, Ontario, serving players from Midland, Penetanguishene, Barrie, Collingwood, Wasaga Beach, Orillia and across the Georgian Bay region. Find us on Google Maps."),
    ("What is off-ice hockey training?", "It's everything that makes you better before you step on the ice: shooting and stickhandling on synthetic ice, speed and strength on dryland turf, and video sessions that teach you to read the game."),
    ("Who can train at GBHL?", "Players of all ages and skill levels, from first-year minor hockey players to junior athletes, plus goalies with dedicated U15-and-under coaching."),
    ("What's inside the Lab?", "A synthetic ice surface for shooting and skills, a dryland turf track for speed and power, a video analysis room, a lounge where families can refuel, and a mezzanine overlooking the training floor."),
    ("Is GBHL hiring coaches?", "Yes. GBHL is looking for goalie coaches who want to work with all ages and skill levels. Apply through the contact page."),
]

def faq_html():
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ) + "</div>"

FAQ_SCHEMA = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

# ---------------- HOME ----------------
home = head("index.html",
    "Georgian Bay Hockey Lab | Off-Ice Hockey Training in Simcoe County",
    "Georgian Bay Hockey Lab (GBHL) is Simcoe County's new home for elite off-ice hockey development: synthetic ice, dryland turf, video analysis, goalie and shooting coaching. Opening November 2027.",
    "Georgian Bay Hockey Lab, GBHL, hockey training Simcoe County, off-ice hockey training, synthetic ice Ontario, hockey training Midland, hockey training Barrie, goalie coaching U15, shooting coach, dryland hockey training, Georgian Bay hockey",
    "gbhl-og-share-image.jpg",
    [FAQ_SCHEMA] + [person_schema(n, r.replace("&amp;", "&"), "team.html") for _, _, n, r, _, _ in COACHES]) + f"""
<section class="hero">
  {img("gbhl-synthetic-ice-rink-dryland-turf-rendering.jpg", "Concept rendering of the Georgian Bay Hockey Lab: synthetic ice rink, sprint lane and dryland turf with strength racks", eager=True)}
  <div class="stripes" aria-hidden="true"><i></i><i></i><i></i></div>
  <div class="wrap"><div class="hero-copy">
    <div class="kicker">Simcoe County's home for elite off-ice hockey development</div>
    <h1>Every athlete deserves <em>a shot.</em></h1>
    <p class="lede">Georgian Bay Hockey Lab is a purpose-built training centre for hockey players. Synthetic ice, dryland turf, a film room and a lounge for families, all under one roof. Train. Shoot. Skate. Recover.</p>
    <div class="btns"><a class="btn" href="contact.html#waitlist"><span>Join the early-access list</span></a><a class="btn ghost" href="the-lab.html"><span>Step inside the Lab</span></a></div>
    <div class="opening" aria-label="Opening date">
      <div><small>GBHL opening</small><b>Nov 2027</b></div>
      <div class="red"><small>Months to go</small><b data-months>11</b></div>
      <div><small>Days to go</small><b data-days>330</b></div>
    </div>
  </div></div>
  <span class="render-tag">Concept rendering</span>
</section>

<section class="band"><div class="wrap">
  <div class="head"><div><div class="kicker">Why we built GBHL</div><h2>A place to hone your skills</h2></div>
  <p class="lede">Build confidence and discover what you're capable of. Every session at the Lab is built around three words.</p></div>
  <div class="pillars">
    <div class="reveal"><b>Train<span>.</span></b><p>Purposeful reps on synthetic ice and turf, year-round, without fighting for ice time.</p></div>
    <div class="reveal"><b>Develop<span>.</span></b><p>Coaching for shooters and goalies, plus video sessions that sharpen the hockey mind.</p></div>
    <div class="reveal"><b>Perform<span>.</span></b><p>Speed, strength and power that show up on game day, when it counts.</p></div>
  </div>
</div></section>

<div class="redline" aria-hidden="true"></div>

<section class="band ice"><div class="wrap">
  <div class="head"><div><div class="kicker">Step inside</div><h2>Five zones. One Lab.</h2></div>
  <a class="btn ghost" href="the-lab.html"><span>Tour the facility</span></a></div>
  <div class="grid g3">
    {zone_card("gbhl-player-shooting-synthetic-ice.jpg", "Player shooting a puck into a net on the GBHL synthetic ice rink", "The ice", "Where the work begins. Synthetic ice, focused practice and room to sharpen your game.")}
    {zone_card("gbhl-dryland-turf-speed-agility-training.jpg", "Young athletes doing agility ladder and sled drills on the GBHL dryland turf", "Dryland", "Build your engine. Speed, strength and power: the work beyond the ice.")}
    {zone_card("gbhl-hockey-video-analysis-film-room.jpg", "Coach breaking down game video on a large screen for young hockey players in the GBHL film room", "Film room", "Train the hockey mind. Break down the game, then bring it back to the ice.")}
    {zone_card("gbhl-lounge-bar-hockey-atmosphere.jpg", "GBHL lounge with hockey on TV screens, a snack bar and players refuelling", "The lounge", "Stay for the atmosphere. A place to refuel, connect and talk hockey.")}
    {zone_card("gbhl-mezzanine-view-ice-and-turf.jpg", "View from the GBHL mezzanine over the synthetic ice and dryland turf", "The mezzanine", "More than a place to train. The teammates, the families, the moments between the reps.")}
    <article class="card reveal" style="background:var(--ink);color:#fff;justify-content:center"><div class="body" style="padding:32px">
      <h3 style="color:#fff">Your next shot starts here.</h3><p style="color:#c3c8ce">Programs, pricing and the full schedule are announced before opening. Get on the list to hear first.</p>
      <div class="btns"><a class="btn" href="contact.html#waitlist"><span>Get early access</span></a></div></div></article>
  </div>
</div></section>

<section class="band"><div class="wrap split">
  <figure class="photo framed reveal">{img("heather-burbidge-sarah-butterworth-gbhl-founders.jpg", "GBHL founders Heather Burbidge and Sarah Butterworth standing back to back in front of the Georgian Bay Hockey Lab logo")}<figcaption>Heather Burbidge &amp; Sarah Butterworth, founders</figcaption></figure>
  <div>
    <div class="kicker">Meet the founders</div>
    <h2>The women behind the vision</h2>
    <p class="lede">Heather Burbidge and Sarah Butterworth started Georgian Bay Hockey Lab with one belief: every athlete deserves a shot.</p>
    <p style="color:var(--mist)">GBHL brings serious off-ice training close to home: a space built for hockey players, coaches who still play the game, and a community where families want to stay.</p>
    <div class="btns"><a class="btn ghost" href="team.html"><span>Meet the team</span></a></div>
  </div>
</div></section>

<section class="band board"><div class="wrap">
  <div class="head"><div><div class="kicker">Meet your coaches</div><h2>Coaches who still play the game</h2></div>
  <p class="lede">Our staff are local junior players and goalies who know what it takes, because they're doing it right now.</p></div>
  <div class="grid g4">{"".join(person(c, False) for c in COACHES)}</div>
</div></section>

<section class="band ice"><div class="wrap split rev">
  <figure class="photo reveal">{img("midland-flyers-purple-jerseys-gbhl-sponsor.jpg", "Four Midland Flyers players from behind in purple ribbon jerseys, two with Georgian Bay Hockey Lab on the name bar")}<figcaption>Midland Flyers purple jerseys carrying the GBHL name</figcaption></figure>
  <div>
    <div class="kicker">Local hockey. Shared pride.</div>
    <h2>Proud sponsors of the Midland Flyers</h2>
    <p class="lede">GBHL backs the Midland Flyers of the Provincial Junior Hockey League. Catch us at the rink at the Bourgeois Community Centre in Midland.</p>
    <div class="btns"><a class="btn ghost" href="community.html"><span>Our community</span></a></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="head"><div><div class="kicker">Questions</div><h2>Good to know</h2></div></div>
  {faq_html()}
</div></section>
{cta()}
""" + footer()

# ---------------- THE LAB ----------------
ZONES = [
    ("gbhl-synthetic-ice-rink-shoot-score-repeat.jpg", "GBHL synthetic ice surface with nets, boards and a Shoot. Score. Repeat. wall mural", "Step inside / The ice", "Where the work begins",
     "A synthetic ice surface built for shooting, stickhandling and skating reps. No flood, no waiting for a slot: just focused practice and room to sharpen your game.",
     ["Shooting and scoring sessions", "Stickhandling and puck control", "Goalie-specific reps", "Small groups so every player touches the puck"]),
    ("gbhl-dryland-turf-speed-agility-training.jpg", "Athletes running agility ladders and pushing sleds on the GBHL dryland turf", "Step inside / Dryland", "Build your engine",
     "A full turf track with sprint lanes, agility ladders, hurdles, sleds and strength racks. Speed, strength and power: the work beyond the ice.",
     ["First-step speed and agility", "Strength and power for hockey", "Conditioning for the full season", "Injury-resilient movement"]),
    ("gbhl-hockey-video-analysis-film-room.jpg", "Coach pointing at game footage on a large screen in the GBHL video analysis room", "See it. Understand it. Apply it.", "Train the hockey mind",
     "A dedicated video room with a big screen and room for a full team. Break down the game, learn to read plays, then bring it back to the ice.",
     ["Game film breakdowns", "Positioning and decision-making", "Team sessions and pre-game prep"]),
    ("gbhl-lounge-bar-hockey-atmosphere.jpg", "GBHL lounge with TVs showing hockey, a snack counter and young players eating", "Step inside / The lounge", "Stay for the atmosphere",
     "Hockey on every screen, food and drinks at the counter, and GBHL gear on the wall. A place to refuel, connect and talk hockey before and after training.",
     ["Snacks and drinks", "Hockey on the big screens", "GBHL merch"]),
    ("gbhl-mezzanine-view-ice-and-turf.jpg", "Parents watching from the GBHL mezzanine above the synthetic ice and turf", "The mezzanine / The community", "More than a place to train",
     "Watch every rep from above. The mezzanine gives parents, teammates and scouts a view across the ice and turf. The teammates, the families, the moments between the reps.",
     ["Viewing over both training areas", "Space for families", "Advertising placements for local businesses"]),
]
lab_zones = "".join(f"""<article class="zone reveal">
  <figure class="photo">{img(f, alt)}<figcaption>Concept rendering</figcaption></figure>
  <div><div class="kicker">{k}</div><h2>{t}</h2><p class="lede">{d}</p><ul class="ticks">{"".join(f"<li>{x}</li>" for x in pts)}</ul></div>
</article>""" for f, alt, k, t, d, pts in ZONES)

PROGRAMS = [
    ("Goalie development", "U15 and under goaltending with Masen Downs: stance, tracking, movement and rebound control."),
    ("Shooting &amp; scoring", "Release, accuracy and shooting in motion with shooting coach Brendan Williams."),
    ("Skating &amp; puck skills", "Edges, crossovers, stickhandling and puck protection on synthetic ice."),
    ("Dryland performance", "Speed, strength and conditioning programs built for hockey players."),
    ("Video &amp; hockey IQ", "Film study that teaches players to read the game and make better decisions."),
    ("Teams &amp; groups", "Sessions for teams and associations looking for off-ice development."),
]
lab = head("the-lab.html",
    "The Lab | Synthetic Ice, Dryland Turf & Video Room | Georgian Bay Hockey Lab",
    "Inside Georgian Bay Hockey Lab: a synthetic ice surface for shooting and skating, dryland turf for speed and strength, a hockey video analysis room, a players' lounge and a viewing mezzanine.",
    "synthetic ice rink Simcoe County, hockey shooting training, dryland hockey training, hockey video analysis, hockey skills training Ontario, goalie training, off-ice hockey facility, GBHL",
    "gbhl-synthetic-ice-rink-dryland-turf-rendering.jpg",
    [{"@type": "ItemList", "name": "Training zones at Georgian Bay Hockey Lab", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": z[3]} for i, z in enumerate(ZONES)]},
     {"@type": "OfferCatalog", "name": "GBHL training programs (details announced before opening)", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": p[0].replace("&amp;", "&"), "description": p[1], "provider": {"@id": DOMAIN + "/#gbhl"}}} for p in PROGRAMS]}]) + f"""
<section class="page-hero">
  {img("gbhl-synthetic-ice-rink-dryland-turf-rendering.jpg", "Concept rendering of the GBHL training floor with synthetic ice and turf", eager=True)}
  <div class="wrap"><div class="kicker">The Lab</div><h1>Step inside the Lab</h1>
  <p class="lede">One building. Ice, turf, film and a place to belong. Here's what's waiting when GBHL opens in November 2027.</p></div>
</section>
<section class="band"><div class="wrap zones">{lab_zones}</div></section>
<div class="redline" aria-hidden="true"></div>
<section class="band ice"><div class="wrap">
  <div class="head"><div><div class="kicker">Programs</div><h2>What you'll train</h2></div>
  <p class="lede">Program schedules and pricing are announced before opening. Join the list to get them first.</p></div>
  <div class="grid g3">{"".join(f'<article class="card reveal"><div class="body"><h3>{t}</h3><p>{d}</p></div></article>' for t, d in PROGRAMS)}</div>
</div></section>
<section class="band"><div class="wrap split">
  <div><div class="kicker">Built for athletes</div><h2>All ages. All skill levels.</h2>
  <p class="lede">From a first-year player learning to shoot to a junior athlete chasing the next level, the Lab meets you where you are.</p>
  <ul class="ticks"><li>Minor hockey players building fundamentals</li><li>Rep and AAA players adding off-ice reps</li><li>Goalies who want position-specific coaching</li><li>Junior athletes training through the season</li></ul></div>
  <figure class="photo reveal">{img("gbhl-player-shooting-synthetic-ice.jpg", "Hockey player taking a shot on the GBHL synthetic ice")}<figcaption>Concept rendering</figcaption></figure>
</div></section>
{cta("Your next shot starts here.", "Tell us who's training and what they want to work on. We'll reach out when programs open.")}
""" + footer()

# ---------------- TEAM ----------------
team = head("team.html",
    "Our Team | Founders & Coaches | Georgian Bay Hockey Lab",
    "Meet the Georgian Bay Hockey Lab team: founders Heather Burbidge and Sarah Butterworth, goalie coach Masen Downs, shooting coach Brendan Williams, coaches Nathan Cloutier and Ty Hutton, and attendant Jonah Alain.",
    "Georgian Bay Hockey Lab team, GBHL coaches, Heather Burbidge, Sarah Butterworth, Masen Downs goalie coach, Brendan Williams shooting coach, Nathan Cloutier, Ty Hutton, Jonah Alain, hockey coaches Simcoe County",
    "heather-burbidge-sarah-butterworth-gbhl-founders.jpg",
    [person_schema("Heather Burbidge", "Co-founder", "team.html"), person_schema("Sarah Butterworth", "Co-founder", "team.html"),
     person_schema("Jonah Alain", "GBHL Attendant", "team.html")] + [person_schema(n, r.replace("&amp;", "&"), "team.html") for _, _, n, r, _, _ in COACHES]) + f"""
<section class="page-hero">
  {img("gbhl-mezzanine-view-ice-and-turf.jpg", "GBHL training floor seen from the mezzanine", eager=True)}
  <div class="wrap"><div class="kicker">Our team</div><h1>The people behind the Lab</h1>
  <p class="lede">Founders with a vision, and coaches who still lace up every week.</p></div>
</section>
<section class="band"><div class="wrap split">
  <figure class="photo framed reveal">{img("heather-burbidge-sarah-butterworth-gbhl-founders.jpg", "Heather Burbidge and Sarah Butterworth, co-founders of Georgian Bay Hockey Lab")}<figcaption>Heather Burbidge &amp; Sarah Butterworth</figcaption></figure>
  <div><div class="kicker">Meet the founders</div><h2>The women behind the vision</h2>
  <p class="lede">Heather Burbidge and Sarah Butterworth are the co-founders of Georgian Bay Hockey Lab.</p>
  <p style="color:var(--mist)">They set out to build what the region was missing: a home for serious off-ice hockey development that welcomes every player, every family and every level. Their promise is simple. Every athlete deserves a shot.</p>
  <ul class="ticks"><li>Co-founders, Georgian Bay Hockey Lab</li><li>Est. 2026, opening November 2027</li><li>Proud sponsors of the Midland Flyers</li></ul></div>
</div></section>
<div class="redline" aria-hidden="true"></div>
<section class="band board"><div class="wrap">
  <div class="head"><div><div class="kicker">Meet your coaches</div><h2>Coaching staff</h2></div>
  <p class="lede">Local players and goalies who train, compete and know the path, because they're on it.</p></div>
  <div class="grid g2">{"".join(person(c) for c in COACHES)}</div>
</div></section>
<section class="band"><div class="wrap">
  <div class="head"><div><div class="kicker">Meet the GBHL team</div><h2>Behind the front desk</h2></div></div>
  <div class="grid g3">
    <article class="person reveal"><figure style="aspect-ratio:4/5">{img("jonah-alain-gbhl-attendant.jpg", "Jonah Alain, GBHL attendant, in a hockey helmet and white jersey")}</figure><div class="body"><div class="role">GBHL attendant</div><h3>Jonah Alain</h3><p>Part of the crew that welcomes players and families to the Lab. A hockey player himself, Jonah knows the routine from the bench up.</p></div></article>
    <article class="person reveal" style="grid-column:span 2"><figure style="aspect-ratio:16/9" class="top">{img("gbhl-goalie-coaches-wanted.jpg", "GBHL recruitment poster: Goalie coaches, we have opportunities for you", w=1254, h=1254)}</figure><div class="body"><div class="role">We're hiring</div><h3>Goalie coaches wanted</h3><p>Work with all ages and skill levels, join a growing hockey community, use a premium facility and keep a flexible schedule.</p><div class="btns"><a class="btn" href="contact.html#apply"><span>Apply to coach</span></a></div></div></article>
  </div>
</div></section>
{cta("Want to train with this crew?", "Join the early-access list and be first to book sessions with GBHL coaches.")}
""" + footer()

# ---------------- COMMUNITY ----------------
community = head("community.html",
    "Community, Partners & Advertising | Georgian Bay Hockey Lab",
    "Georgian Bay Hockey Lab supports local hockey: proud sponsors of the Midland Flyers, GBHL merch, and advertising space on the mezzanine and synthetic rink boards for local businesses.",
    "Midland Flyers sponsor, GBHL community, Georgian Bay hockey community, hockey advertising Simcoe County, rink board advertising, GBHL merch, GBHL hoodie, Penetang Kings, Georgian Bay Hockey Lab partners",
    "midland-flyers-purple-jerseys-gbhl-sponsor.jpg",
    [{"@type": "SportsTeam", "name": "Midland Flyers", "sport": "Ice hockey", "memberOf": {"@type": "SportsOrganization", "name": "Provincial Junior Hockey League"}, "location": {"@type": "Place", "name": "Bourgeois Community Centre", "address": "527 Len Self Blvd, Midland, ON"}, "sponsor": {"@id": DOMAIN + "/#gbhl"}}]) + f"""
<section class="page-hero">
  {img("midland-flyers-purple-ribbon-jerseys-team.jpg", "Midland Flyers players in purple ribbon jerseys", eager=True)}
  <div class="wrap"><div class="kicker">Community</div><h1>More than a place to train</h1>
  <p class="lede">Hockey lives here. GBHL shows up for local teams, local families and local businesses.</p></div>
</section>
<section class="band ice"><div class="wrap split">
  <div><div class="kicker">Supporting our hockey community</div><h2>Proud sponsors of the Midland Flyers</h2>
  <p class="lede">The Midland Flyers are Midland's junior hockey club in the Provincial Junior Hockey League, playing home games at the Bourgeois Community Centre.</p>
  <p>GBHL's name rides on the Flyers' purple ribbon jerseys, and we promote their games to our community. Local hockey, shared pride.</p>
  <ul class="ticks"><li>Jersey sponsor: Georgian Bay Hockey Lab name bar</li><li>Game-night promotion: Flyers vs. Orillia Terriers, October 30</li><li>Home rink: Bourgeois Community Centre, 527 Len Self Blvd, Midland</li></ul></div>
  <div class="grid g2">
    <figure class="photo reveal" style="aspect-ratio:4/5">{img("midland-flyers-purple-jerseys-gbhl-sponsor.jpg", "Midland Flyers players from behind, purple jerseys with Georgian Bay Hockey Lab name bars, numbers 57, 5, 27 and 43")}</figure>
    <figure class="photo reveal" style="aspect-ratio:4/5">{img("midland-flyers-purple-ribbon-jerseys-team.jpg", "Four Midland Flyers players facing the camera in purple ribbon awareness jerseys")}</figure>
  </div>
</div></section>
<section class="band"><div class="wrap split rev">
  <figure class="photo reveal" style="aspect-ratio:1/1">{img("young-goalie-gbhl-flag-on-ice.jpg", "Young goalie in pink skating across the ice carrying a white Georgian Bay Hockey Lab flag")}<figcaption>Flying the GBHL flag at centre ice</figcaption></figure>
  <div><div class="kicker">Hockey lives here</div><h2>From first strides to junior hockey</h2>
  <p class="lede">You'll find GBHL at local rinks, on junior jerseys and in the hands of our youngest players.</p>
  <p style="color:var(--mist)">Our coaching staff play junior hockey across the region. Brendan Williams and Ty Hutton suit up for the Penetang Kings, so when you train with GBHL you're learning from players who compete every weekend.</p></div>
</div></section>
<div class="redline" aria-hidden="true"></div>
<section class="band board" id="advertise-space"><div class="wrap split">
  <div><div class="kicker">Local businesses. Big visibility.</div><h2>Your brand in the spotlight</h2>
  <p class="lede">Put your business where athletes and families see it every day.</p>
  <ul class="ticks"><li><b>Mezzanine advertising:</b> banner panels along the mezzanine rail, facing the whole training floor</li><li><b>Synthetic rink boards:</b> board ads right where the pucks fly</li><li>Limited founding-partner spots before opening</li></ul>
  <div class="btns"><a class="btn" href="contact.html#advertise"><span>Ask about placements</span></a></div></div>
  <figure class="photo reveal" style="aspect-ratio:1/1">{img("gbhl-advertising-space-mezzanine-rink-boards.jpg", "GBHL advertising space: mezzanine banner panels and synthetic rink boards reading Your Logo Here")}</figure>
</div></section>
<section class="band ice" id="merch"><div class="wrap">
  <div class="head"><div><div class="kicker">Rep the Lab</div><h2>GBHL gear</h2></div>
  <p class="lede">Black hoodies and tees with the full GBHL crest. Merch details are coming soon. Ask us to save you a size.</p></div>
  <div class="grid g2">
    {zone_card("gbhl-black-hoodie-back-logo.jpg", "Back of a black GBHL hoodie with the Georgian Bay Hockey Lab crest and Train. Develop. Perform.", "GBHL hoodie", "Heavyweight black hoodie with the full crest on the back. Train. Develop. Perform.", "Coming soon")}
    {zone_card("gbhl-black-tshirt-front-back.jpg", "Black GBHL t-shirt shown front with a small chest logo and back with the large crest", "GBHL tee", "Black tee: small crest on the chest, full crest on the back.", "Coming soon")}
  </div>
</div></section>
{cta("Want to be part of it?", "Partners, players and families: there's a place for you at the Lab.")}
""" + footer()

# ---------------- CONTACT ----------------
e, p = contact_lines()
addr_text = ", ".join(x for x in [STREET, TOWN, POSTAL] if x) or "Simcoe County, Ontario"
def done_box():
    return '<div class="done" role="status"><p>Thanks! Here is your message. Our inbox is being connected, so please copy it and send it to us by Instagram DM for now.</p><pre></pre><button type="button" class="btn ghost" data-copy><span>Copy message</span></button></div>'
contact = head("contact.html",
    "Contact & Early Access | Georgian Bay Hockey Lab",
    "Join the Georgian Bay Hockey Lab early-access list, apply to coach, or ask about advertising. GBHL opens in Simcoe County, Ontario in November 2027.",
    "contact Georgian Bay Hockey Lab, GBHL early access, hockey training waitlist, hockey coaching jobs Simcoe County, goalie coach jobs Ontario, hockey advertising, GBHL location",
    "gbhl-og-share-image.jpg",
    [{"@type": "ContactPage", "name": "Contact Georgian Bay Hockey Lab", "url": DOMAIN + "/contact.html"}]) + f"""
<section class="page-hero">
  {img("gbhl-lounge-bar-hockey-atmosphere.jpg", "GBHL lounge with players and hockey on screen", eager=True)}
  <div class="wrap"><div class="kicker">Contact</div><h1>Get in the game</h1>
  <p class="lede">Early access, coaching jobs, advertising or a simple question. Pick a tab and tell us about yourself.</p></div>
</section>
<section class="band"><div class="wrap split" style="align-items:start">
  <div>
    <div class="tabs" role="tablist">
      <button role="tab" data-tab="waitlist" aria-selected="true">Early access</button>
      <button role="tab" data-tab="apply" aria-selected="false">Coach with us</button>
      <button role="tab" data-tab="advertise" aria-selected="false">Advertise</button>
      <button role="tab" data-tab="general" aria-selected="false">General</button>
    </div>
    <form class="f" id="waitlist" data-subject="GBHL early-access list">
      <h3>Join the early-access list</h3>
      <div class="row2"><label>Parent or player name<input name="Name" autocomplete="name" required></label>
      <label>Email<input type="email" name="Email" autocomplete="email" required></label></div>
      <div class="row2"><label>Phone <span class="opt">(optional)</span><input type="tel" name="Phone" autocomplete="tel"></label>
      <label>Town<input name="Town" autocomplete="address-level2" placeholder="e.g. Midland"></label></div>
      <div class="row2"><label>Athlete age group<select name="Age group"><option value="">Choose one</option><option>U9 and under</option><option>U11</option><option>U13</option><option>U15</option><option>U18</option><option>Junior</option><option>Adult</option></select></label>
      <label>Position<select name="Position"><option value="">Choose one</option><option>Forward</option><option>Defence</option><option>Goalie</option><option>Not sure yet</option></select></label></div>
      <fieldset style="border:0;padding:0;margin:0"><legend style="font-weight:600;font-size:15px;margin-bottom:8px">Interested in</legend><div class="checks">
        <label><input type="checkbox" name="Interests" value="Shooting">Shooting</label><label><input type="checkbox" name="Interests" value="Goalie">Goalie</label>
        <label><input type="checkbox" name="Interests" value="Skating and puck skills">Skating &amp; puck skills</label><label><input type="checkbox" name="Interests" value="Dryland">Dryland</label>
        <label><input type="checkbox" name="Interests" value="Video">Video</label><label><input type="checkbox" name="Interests" value="Team sessions">Team sessions</label></div></fieldset>
      <button class="btn" type="submit"><span>Join the list</span></button>
      <p class="note">We'll only use your details to send GBHL updates. Unsubscribe anytime.</p>
      {done_box()}
    </form>
    <form class="f" id="apply" data-subject="GBHL coach application" hidden>
      <h3>Coach with GBHL</h3>
      <p class="note">We're looking for goalie coaches first, and we're always happy to meet great coaches for shooting, skating and dryland.</p>
      <div class="row2"><label>Full name<input name="Name" autocomplete="name" required></label><label>Email<input type="email" name="Email" autocomplete="email" required></label></div>
      <div class="row2"><label>Phone<input type="tel" name="Phone" autocomplete="tel"></label>
      <label>Coaching area<select name="Coaching area"><option>Goalie</option><option>Shooting</option><option>Skating &amp; skills</option><option>Dryland / strength</option><option>Other</option></select></label></div>
      <label>Playing and coaching experience<textarea name="Experience" required placeholder="Teams, levels, certifications, age groups you've coached"></textarea></label>
      <label>Availability <span class="opt">(optional)</span><input name="Availability" placeholder="e.g. weeknights, weekends"></label>
      <button class="btn" type="submit"><span>Send application</span></button>
      {done_box()}
    </form>
    <form class="f" id="advertise" data-subject="GBHL advertising enquiry" hidden>
      <h3>Advertise at GBHL</h3>
      <div class="row2"><label>Business name<input name="Business" required></label><label>Contact name<input name="Name" autocomplete="name" required></label></div>
      <div class="row2"><label>Email<input type="email" name="Email" autocomplete="email" required></label><label>Phone<input type="tel" name="Phone" autocomplete="tel"></label></div>
      <fieldset style="border:0;padding:0;margin:0"><legend style="font-weight:600;font-size:15px;margin-bottom:8px">Placements</legend><div class="checks">
        <label><input type="checkbox" name="Placement" value="Mezzanine banner">Mezzanine banner</label><label><input type="checkbox" name="Placement" value="Synthetic rink boards">Synthetic rink boards</label><label><input type="checkbox" name="Placement" value="Not sure">Not sure yet</label></div></fieldset>
      <label>Anything else? <span class="opt">(optional)</span><textarea name="Message"></textarea></label>
      <button class="btn" type="submit"><span>Ask about placements</span></button>
      {done_box()}
    </form>
    <form class="f" id="general" data-subject="GBHL website question" hidden>
      <h3>Ask us anything</h3>
      <div class="row2"><label>Name<input name="Name" autocomplete="name" required></label><label>Email<input type="email" name="Email" autocomplete="email" required></label></div>
      <label>Message<textarea name="Message" required></textarea></label>
      <button class="btn" type="submit"><span>Send message</span></button>
      {done_box()}
    </form>
  </div>
  <aside>
    <div class="kicker">Find us</div><h2>Georgian Bay Hockey Lab</h2>
    <ul class="info-list" style="margin-top:22px">
      <li><span class="ic"><svg viewBox="0 0 24 24"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg></span><div><b>Location</b><a href="{MAPS}" rel="noopener">{esc(addr_text)}<br>Open in Google Maps</a></div></li>
      <li><span class="ic"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></span><div><b>Email</b>{e}</div></li>
      <li><span class="ic"><svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></span><div><b>Phone</b>{p}</div></li>
      <li><span class="ic"><svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="#fff"/></svg></span><div><b>Instagram</b><a href="{IG}" rel="noopener">@georgianbayhockeylab</a></div></li>
      <li><span class="ic"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4"/></svg></span><div><b>Opening</b><span>November 2027</span></div></li>
    </ul>
    <figure class="photo" style="margin-top:28px;aspect-ratio:16/10">{img("gbhl-player-shooting-synthetic-ice.jpg", "Player shooting on GBHL synthetic ice")}<figcaption>Concept rendering</figcaption></figure>
  </aside>
</div></section>
""" + footer()

PAGES = {"index.html": home, "the-lab.html": lab, "team.html": team, "community.html": community, "contact.html": contact}
for name, body in PAGES.items():
    with open(os.path.join(SITE, name), "w") as fh: fh.write(body)

# SEO support files
with open(os.path.join(SITE, "sitemap.xml"), "w") as fh:
    imgs = {"index.html": ["gbhl-synthetic-ice-rink-dryland-turf-rendering.jpg", "heather-burbidge-sarah-butterworth-gbhl-founders.jpg"],
            "the-lab.html": [z[0] for z in ZONES], "team.html": [c[0] for c in COACHES] + ["jonah-alain-gbhl-attendant.jpg"],
            "community.html": ["midland-flyers-purple-jerseys-gbhl-sponsor.jpg", "gbhl-black-hoodie-back-logo.jpg", "gbhl-advertising-space-mezzanine-rink-boards.jpg"],
            "contact.html": []}
    fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n')
    for pg, _ in NAV:
        loc = DOMAIN + "/" + ("" if pg == "index.html" else pg)
        im = "".join(f"<image:image><image:loc>{DOMAIN}/images/{i}</image:loc></image:image>" for i in imgs[pg])
        fh.write(f"  <url><loc>{loc}</loc><lastmod>2026-12-06</lastmod><priority>{'1.0' if pg == 'index.html' else '0.8'}</priority>{im}</url>\n")
    fh.write("</urlset>\n")
with open(os.path.join(SITE, "robots.txt"), "w") as fh:
    fh.write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
with open(os.path.join(SITE, "site.webmanifest"), "w") as fh:
    json.dump({"name": "Georgian Bay Hockey Lab", "short_name": "GBHL", "start_url": "/", "display": "browser", "background_color": "#0b0b0c", "theme_color": "#e3172d",
               "icons": [{"src": "images/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}, {"src": "images/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, fh, indent=1)
with open(os.path.join(SITE, "llms.txt"), "w") as fh:
    fh.write(f"""# Georgian Bay Hockey Lab (GBHL)

> Georgian Bay Hockey Lab is Simcoe County, Ontario's home for elite off-ice hockey development. Founded in 2026 by Heather Burbidge and Sarah Butterworth. Opening November 2027. Slogan: Train. Develop. Perform. Instagram: @georgianbayhockeylab.

Note: GBHL here means Georgian Bay Hockey Lab, a training facility. It is not a hockey league.

## Facility
- Synthetic ice surface for shooting, stickhandling, skating and goalie reps
- Dryland turf track for speed, agility, strength and power
- Video analysis room for game film and hockey IQ
- Players' lounge with food, drinks and hockey on TV
- Mezzanine viewing area; advertising on mezzanine banners and synthetic rink boards

## Team
- Heather Burbidge - co-founder
- Sarah Butterworth - co-founder
- Masen Downs - goalie coach, U15 and under
- Brendan Williams - shooting coach (centre, Penetang Kings, PJHL)
- Nathan Cloutier - coaching staff (forward from Penetanguishene)
- Ty Hutton - coaching staff (forward from Midland, Penetang Kings)
- Jonah Alain - GBHL attendant

## Community
- Proud sponsor of the Midland Flyers (Provincial Junior Hockey League), home rink Bourgeois Community Centre, Midland
- Hiring goalie coaches

## Pages
- [Home]({DOMAIN}/): overview, opening date, FAQ
- [The Lab]({DOMAIN}/the-lab.html): training zones and programs
- [Team]({DOMAIN}/team.html): founders and coaches
- [Community]({DOMAIN}/community.html): Midland Flyers sponsorship, advertising, merch
- [Contact]({DOMAIN}/contact.html): early access list, coach applications, advertising enquiries
- Location: {MAPS}
""")
print("built", list(PAGES))
