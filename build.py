"""Builds the static pages of the Faithful Hands Maids site.

Edit the shared header/footer here and the page bodies in pages/*.html,
then run:  python build.py
"""
from pathlib import Path

ROOT = Path(__file__).parent
PAGES = ROOT / "pages"

# Footer credit for the web designer
CREDIT_NAME = "The Webster"
CREDIT_URL = "#"  # TODO: replace with The Webster's website address

SITE = [
    # file, nav label, <title>, meta description
    ("index.html", "Home", "Faithful Hands Maids | Domestic Maids & Nannies",
     "Faithful Hands Maids – verified, trained and reliable housekeepers, nannies, gardeners, caregivers, chefs, drivers and security. No fee for employers. Call or WhatsApp 084 964 2583."),
    ("about.html", "About", "About Us | Faithful Hands Maids",
     "Learn about Faithful Hands Maids – our mission to connect families with trusted, verified domestic professionals."),
    ("services.html", "Services", "Our Services | Faithful Hands Maids",
     "Housekeepers, nannies, gardeners, caregivers, chefs, drivers and security – full-time, part-time, stay-in or stay-out."),
    ("how-it-works.html", "How It Works", "How It Works | Faithful Hands Maids",
     "Three simple steps to finding trusted help for your home. No fee for employers."),
    ("contact.html", "Contact", "Contact Us | Faithful Hands Maids",
     "Call or WhatsApp 084 964 2583 to request a verified domestic worker for your home."),
]

WA_SVG = (PAGES / "parts" / "wa.html").read_text(encoding="utf-8")


def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="theme-color" content="#0a1a40" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:image" content="assets/img/team.jpg" />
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
    links = "\n".join(
        f'      <a href="{f}"{active if f == current else ""}>{label}</a>'
        for f, label, *_ in SITE
    )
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
        <ul>
          <li><a href="services.html#housekeepers">Housekeepers / Maids</a></li>
          <li><a href="services.html#nannies">Nannies</a></li>
          <li><a href="services.html#gardeners">Gardeners</a></li>
          <li><a href="services.html#caregivers">Caregivers</a></li>
          <li><a href="services.html#chefs">Chefs</a></li>
          <li><a href="services.html#drivers">Drivers</a></li>
          <li><a href="services.html#security">Security</a></li>
        </ul>
      </div>
      <div>
        <h5>Contact</h5>
        <ul>
          <li><a href="tel:+27849642583">084 964 2583</a></li>
          <li><a href="https://wa.me/27849642583" target="_blank" rel="noopener">WhatsApp chat</a></li>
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


for file, _label, title, desc in SITE:
    body = include((PAGES / file).read_text(encoding="utf-8"))
    (ROOT / file).write_text(head(title, desc) + nav(file) + "\n  <main>\n" + body + "\n  </main>\n" + footer(), encoding="utf-8")
    print("built", file)
