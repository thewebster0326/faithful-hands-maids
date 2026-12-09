"""Builds the static pages of the Faithful Hands Maids site.

Edit the shared header/footer here and the page bodies in pages/*.html,
then run:  python build.py
"""
from pathlib import Path
from services_data import SERVICES

ROOT = Path(__file__).parent
PAGES = ROOT / "pages"

# Footer credit for the web designer
CREDIT_NAME = "The Webster"
CREDIT_URL = "https://thewebster.co.za"

# Live address of the site (used for canonical links and the sitemap)
import os
SITE_URL = os.environ.get("SITE_URL", "https://thewebster0326.github.io/faithful-hands-maids/")
# Google Search Console verification token (meta tag content)
GSC_TOKEN = ""

SITE = [
    # file, nav label, <title>, meta description
    ("index.html", "Home", "Faithful Hands Maids | Domestic Maids & Nannies",
     "Faithful Hands Maids – verified, trained and reliable housekeepers, nannies, gardeners, caregivers, chefs, drivers and security. No fee for employers. Call or WhatsApp 075 179 5489."),
    ("about.html", "About", "About Us | Faithful Hands Maids",
     "Learn about Faithful Hands Maids – our mission to connect families with trusted, verified domestic professionals."),
    ("services.html", "Services", "Our Services | Faithful Hands Maids",
     "Housekeepers, nannies, gardeners, caregivers, chefs, drivers and security – full-time, part-time, stay-in or stay-out."),
    ("how-it-works.html", "How It Works", "How It Works | Faithful Hands Maids",
     "Three simple steps to finding trusted help for your home. No fee for employers."),
    ("contact.html", "Contact", "Contact Us | Faithful Hands Maids",
     "Call or WhatsApp 075 179 5489 to request a verified domestic worker for your home."),
]

WA_SVG = (PAGES / "parts" / "wa.html").read_text(encoding="utf-8")


def head(title, desc, file):
    url = SITE_URL + ("" if file == "index.html" else file)
    gsc = f'\n  <meta name="google-site-verification" content="{GSC_TOKEN}" />' if GSC_TOKEN else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="theme-color" content="#0a1a40" />{gsc}
  <link rel="canonical" href="{url}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="{SITE_URL}assets/img/team.jpg" />
  <link rel="icon" href="assets/logo-emblem.jpg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Great+Vibes&family=Montserrat:wght@300;400;500;600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <div class="loader" id="loader">
    <div class="loader-ring"><img src="assets/logo-emblem.jpg" alt="" /></div>
    <p>Faithful Hands</p>
  </div>
"""


def nav(current):
    active = ' class="active" aria-current="page"'
    service_files = [f"{s['slug']}.html" for s in SERVICES]
    items = []
    for f, label, *_ in SITE:
        if f == "services.html":
            in_services = current == f or current in service_files
            sub = "\n".join(
                f'          <a href="{s["slug"]}.html"{active if current == s["slug"] + ".html" else ""}>'
                f'<i>{s["icon"]}</i>{s["name"]}</a>'
                for s in SERVICES
            )
            items.append(f"""      <div class="has-drop">
        <a href="services.html"{' class="active"' if in_services else ""}>Services</a>
        <button class="drop-toggle" aria-label="Show services" aria-expanded="false">▾</button>
        <div class="dropdown">
          <a href="services.html" class="drop-all">All Services →</a>
{sub}
        </div>
      </div>""")
        else:
            items.append(f'      <a href="{f}"{active if f == current else ""}>{label}</a>')
    links = "\n".join(items)
    return f"""
  <header class="nav" id="nav">
    <a href="index.html" class="brand">
      <img src="assets/logo-emblem.jpg" alt="Faithful Hands Maids logo" />
      <span><strong>Faithful Hands</strong><em>Maids</em></span>
    </a>
    <nav class="nav-links" id="navLinks">
{links}
      <a href="contact.html" class="btn btn-gold btn-sm">Hire Now</a>
    </nav>
    <button class="burger" id="burger" aria-label="Open menu"><span></span><span></span><span></span></button>
  </header>
"""


def footer():
    service_links = "".join(f'<li><a href="{x["slug"]}.html">{x["name"]}</a></li>' for x in SERVICES)
    page_links = "".join(f'<li><a href="{f}">{label}</a></li>' for f, label, *_ in SITE)
    return f"""
  <footer class="footer">
    <div class="container footer-grid">
      <div>
        <a href="index.html" class="brand">
          <img src="assets/logo-emblem.jpg" alt="" />
          <span><strong>Faithful Hands</strong><em>Maids</em></span>
        </a>
        <p class="tagline">Trusted Care. Faithful Service.</p>
        <p class="footer-about">Connecting families with verified, trained and reliable domestic professionals. No fee for employers.</p>
      </div>
      <div>
        <h5>Pages</h5>
        <ul>{page_links}</ul>
      </div>
      <div>
        <h5>Services</h5>
        <ul>{service_links}</ul>
      </div>
      <div>
        <h5>Contact</h5>
        <ul>
          <li><a href="tel:+27751795489">075 179 5489</a></li>
          <li><a href="https://wa.me/27751795489" target="_blank" rel="noopener">WhatsApp chat</a></li>
          <li><a href="mailto:faithmaids12@gmail.com">faithmaids12@gmail.com</a></li>
          <li>Full-time · Part-time</li>
          <li>Stay-in / Stay-out</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year"></span> Faithful Hands Maids — Trusted Care. Faithful Service.</span>
      <span class="credit">Website designed by <a href="{CREDIT_URL}" target="_blank" rel="noopener">{CREDIT_NAME}</a></span>
    </div>
  </footer>
{WA_SVG}
  <script type="importmap">
    {{ "imports": {{ "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js" }} }}
  </script>
  <script type="module" src="main.js"></script>
</body>
</html>
"""


def include(text):
    """Replace {{part:name}} markers with pages/parts/name.html."""
    while "{{part:" in text:
        start = text.index("{{part:")
        end = text.index("}}", start)
        name = text[start + 7:end]
        text = text[:start] + (PAGES / "parts" / f"{name}.html").read_text(encoding="utf-8") + text[end + 2:]
    return text


def service_page(i, svc):
    duties = "".join(f'<li class="reveal" data-delay="{(k % 2) * 80}">{d}</li>' for k, d in enumerate(svc["duties"]))
    ideal = "".join(
        f'<div class="value reveal" data-tilt data-delay="{k * 100}"><div class="v-icon">{svc["icon"]}</div><h3>{t}</h3><p>{d}</p></div>'
        for k, (t, d) in enumerate(svc["ideal"])
    )
    faqs = "".join(f'<details class="reveal"{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(svc["faqs"]))
    intro = "".join(f"<p>{p}</p>" for p in svc["intro"])
    others = [x for x in SERVICES if x["slug"] != svc["slug"]][:3] if i == 0 else         [SERVICES[(i + k) % len(SERVICES)] for k in (1, 2, 3)]
    related = "".join(
        f'''<a href="{o["slug"]}.html" class="photo-card reveal" data-tilt data-delay="{k * 100}">
          <img src="assets/img/{o["image"]}" alt="{o["alt"]}" loading="lazy" />
          <div class="pc-body"><span class="pc-num">EXPLORE</span><h3>{o["name"]}</h3><p>Learn more →</p></div>
        </a>'''
        for k, o in enumerate(others)
    )
    prev_s, next_s = SERVICES[i - 1], SERVICES[(i + 1) % len(SERVICES)]
    wa = "https://wa.me/27751795489?text=" + ("Hi%20Faithful%20Hands%20Maids%2C%20I%27m%20looking%20for%20" + svc["short"].replace(" ", "%20") + ".")
    return f'''
  <section class="page-hero">
    <img src="assets/img/{svc["image"]}" alt="{svc["alt"]}" class="ph-bg" data-parallax />
    <div class="ph-overlay"></div>
    <div class="container ph-content reveal">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="services.html">Services</a><span>/</span><b>{svc["name"]}</b></nav>
      <span class="eyebrow">{svc["name"]}</span>
      <h1>{svc["headline"]}</h1>
      <p>{svc["tagline"]}</p>
      <div class="hero-cta">
        <a href="{wa}" target="_blank" rel="noopener" class="btn btn-gold">Hire {svc["short"]} on WhatsApp</a>
        <a href="tel:+27751795489" class="btn btn-ghost">Call 075 179 5489</a>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container split">
      <div class="split-media reveal" data-tilt>
        <img src="assets/img/{svc["image"]}" alt="{svc["alt"]}" loading="lazy" />
        <div class="media-badge"><b>0{i + 1}</b><span>{svc["short"]}<br />verified</span></div>
      </div>
      <div class="split-copy reveal" data-delay="150">
        <span class="eyebrow">Overview</span>
        <h2 class="h2">Trusted {svc["short"].lower()} for <span class="gold-text">your home</span></h2>
        {intro}
        <ul class="check-list"><li>ID &amp; reference verified</li><li>Background checked</li><li>No fee for employers</li></ul>
      </div>
    </div>
  </section>

  <section class="section duties">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">What's Included</span>
        <h2>How our {svc["short"].lower()} <span class="gold-text">help you</span></h2>
        <p>Duties are agreed with you before placement. Here's what our {svc["short"].lower()} typically take care of:</p>
      </div>
      <ul class="duty-grid">{duties}</ul>
    </div>
  </section>

  <section class="section values">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">Perfect For</span>
        <h2>Who it's <span class="gold-text">ideal for</span></h2>
      </div>
      <div class="value-grid">{ideal}</div>
    </div>
  </section>

  <section class="section arrangements-strip">
    <div class="container arr-strip reveal">
      <div><b>Full-time</b><span>5+ days a week</span></div>
      <div><b>Part-time</b><span>Days that suit you</span></div>
      <div><b>Stay-in</b><span>Live-in support</span></div>
      <div><b>Stay-out</b><span>Daily help</span></div>
    </div>
  </section>

  <section class="section faq">
    <div class="container faq-wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Questions</span>
        <h2>{svc["short"]} <span class="gold-text">FAQ</span></h2>
      </div>
      <div class="accordion">{faqs}</div>
    </div>
  </section>

  <section class="section related">
    <div class="container">
      <div class="section-head reveal">
        <span class="eyebrow">More Services</span>
        <h2>You may also <span class="gold-text">need</span></h2>
      </div>
      <div class="photo-cards">{related}</div>
      <div class="svc-pager reveal">
        <a href="{prev_s["slug"]}.html">← {prev_s["name"]}</a>
        <a href="services.html">All services</a>
        <a href="{next_s["slug"]}.html">{next_s["name"]} →</a>
      </div>
    </div>
  </section>

  <section class="image-band short">
    <img src="assets/img/family.jpg" alt="A happy family at home" loading="lazy" class="band-bg" data-parallax />
    <div class="band-overlay"></div>
    <div class="container band-content reveal">
      <span class="eyebrow">Ready When You Are</span>
      <h2>Find your {svc["short"].lower()} <span class="script big">today.</span></h2>
      <p>Tell us what you need. No fee for employers.</p>
      <div class="hero-cta">
        <a href="{wa}" target="_blank" rel="noopener" class="btn btn-gold">WhatsApp Us</a>
        <a href="contact.html" class="btn btn-ghost">Request a Match</a>
      </div>
    </div>
  </section>
'''


for i, svc in enumerate(SERVICES):
    file = f"{svc['slug']}.html"
    title = f"{svc['name']} | Faithful Hands Maids"
    desc = f"{svc['tagline']} Verified, trained and background checked. No fee for employers. Call or WhatsApp 075 179 5489."
    (ROOT / file).write_text(head(title, desc, file) + nav(file) + "\n  <main>\n" + service_page(i, svc) + "\n  </main>\n" + footer(), encoding="utf-8")
    print("built", file)

for file, _label, title, desc in SITE:
    body = include((PAGES / file).read_text(encoding="utf-8"))
    (ROOT / file).write_text(head(title, desc, file) + nav(file) + "\n  <main>\n" + body + "\n  </main>\n" + footer(), encoding="utf-8")
    print("built", file)


# Sitemap and robots.txt for search engines
from datetime import date


def page_url(f):
    return SITE_URL + ("" if f == "index.html" else f)


pages = ["index.html"] + [f for f, *_ in SITE if f != "index.html"] + [s["slug"] + ".html" for s in SERVICES]
today = date.today().isoformat()
urls = "".join(
    "  <url><loc>" + page_url(f) + "</loc><lastmod>" + today + "</lastmod><priority>"
    + ("1.0" if f == "index.html" else "0.8") + "</priority></url>\n"
    for f in pages)
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + urls + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: " + SITE_URL + "sitemap.xml\n", encoding="utf-8")
print("built sitemap.xml and robots.txt")
