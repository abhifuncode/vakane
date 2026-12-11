# -*- coding: utf-8 -*-
"""Static site generator. Run from anywhere:  python3 src/build.py
Output goes to ../site (open site/index.html, or deploy that folder)."""
import os
import shutil
from html import escape as e

from data import BRAND, CATEGORIES, SERVICES, PROGRAMMES, ARTICLES, TEAM, FAQ_HOME
from templates import KINDS

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(ROOT), "site")
FORM_ENDPOINT = ""  # e.g. "https://formspree.io/f/xxxx" — leave empty to use the visitor's mail app

CAT = {c["slug"]: c for c in CATEGORIES}
SVC = {s["slug"]: s for s in SERVICES}
for c in CATEGORIES:
    c["items"] = [s for s in SERVICES if s["cat"] == c["slug"]]

# ---------------------------------------------------------------- icons
ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2 8h12M9 3l5 5-5 5"/></svg>'
CHEV = '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg>'
CHECK = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="10" cy="10" r="8.2"/><path d="M6.5 10.2l2.3 2.3 4.7-4.9"/></svg>'
SEARCH = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="9" cy="9" r="6.5"/><path d="M14 14l4 4"/></svg>'
ICONS = [
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 19V9M10 19V5M16 19v-7M22 19H2"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9S14.5 18.5 12 21c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></svg>',
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
]
LOGO = ('<img class="logo-mark" src="assets/logo-mark.png" alt="" width="77" height="40">'
        '<span class="logo-text"><img src="assets/logo-word.png" alt="Vakane" width="100" height="17"><small>Engineering</small></span>')
LOGO_FOOTER = '<img class="logo-full" src="assets/logo-light.png" alt="Vakane Engineering" width="132" height="90">'
WA = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.2-.3-.3-.5-.4z"/></svg>'


def href(slug):
    return "index.html" if slug == "index" else slug + ".html"


# ---------------------------------------------------------------- layout
def header(active=""):
    def nl(slug, label):
        cls = " active" if active == slug else ""
        return '<div class="nav-item"><a class="nav-link%s" href="%s">%s</a></div>' % (cls, href(slug), label)

    about_links = [
        ("about", "Our story", "Who we are and how we work"),
        ("team", "Leadership", "The people behind every project"),
        ("clients", "Industries", "Sectors we inspect for"),
        ("partners", "Partners & laboratories", "Labs and inspector network"),
        ("recognition", "Recognition", "Accreditations and memberships"),
        ("offices", "Offices", "Where to find us"),
    ]
    about = "".join('<a href="%s">%s<small>%s</small></a>' % (href(s), l, d) for s, l, d in about_links)
    left = "".join('<a href="%s"><span class="num">%s</span><b>%s</b></a>' % (href(c["slug"]), c["num"], e(c["name"])) for c in CATEGORIES[:3])
    right = "".join('<a href="%s"><span class="num">%s</span><b>%s</b></a>' % (href(c["slug"]), c["num"], e(c["name"])) for c in CATEGORIES[3:])
    right += '<a href="%s"><span class="num">→</span><b>All %d services</b></a>' % (href("services"), len(SERVICES))
    mega = ('<div class="dropdown mega"><div>%s</div><div>%s</div>'
            '<div class="mega-feature"><span class="eyebrow">Need an inspector?</span><h4>Book an inspection in one call.</h4>'
            '<p>Tell us what, where and when. We will confirm the scope, date and fee the same day.</p>'
            '<a class="link-arrow" href="contact.html">Book now %s</a></div></div>') % (left, right, ARROW)

    def drop(slug_set, label, inner):
        cls = " active" if active in slug_set else ""
        return ('<div class="nav-item has-drop"><button class="nav-link%s" aria-expanded="false">%s %s</button>%s</div>'
                % (cls, label, CHEV, inner))

    about_set = {s for s, _, _ in about_links}
    svc_set = {"services"} | set(CAT)
    nav = (nl("index", "Home") + drop(about_set - {"clients"}, "About", '<div class="dropdown">%s</div>' % about)
           + drop(svc_set, "Services", mega) + nl("clients", "Industries") + nl("insights", "Insights") + nl("contact", "Contact")
           + '<a class="btn btn-primary mobile-cta" href="contact.html">Book an inspection %s</a>' % ARROW)
    return """
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="container">
  <div class="tb-left">Third-party inspection, verification &amp; assessment — factories, ports and sites</div>
  <div class="tb-right"><a href="tel:{tel}">{phone}</a><a href="mailto:{email}">{email}</a></div>
</div></div>
<header class="header"><div class="container">
  <a class="logo" href="index.html" aria-label="{name} home">{logo}</a>
  <nav class="nav" aria-label="Main">{nav}</nav>
  <a class="btn btn-primary btn-sm header-cta" href="contact.html">Book an inspection {arrow}</a>
  <button class="menu-toggle" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button>
</div></header>""".format(tel=BRAND["phone"].replace(" ", ""), phone=BRAND["phone"], email=BRAND["email"],
                          name=BRAND["name"], logo=LOGO, nav=nav, arrow=ARROW)


def footer():
    cats = "".join('<li><a href="%s">%s</a></li>' % (href(c["slug"]), e(c["name"])) for c in CATEGORIES[:3])
    cats2 = "".join('<li><a href="%s">%s</a></li>' % (href(c["slug"]), e(c["name"])) for c in CATEGORIES[3:])
    pop = ["pre-shipment-inspection", "psi-india-metal-scrap", "coal-coke-inspection", "chartered-engineer-certificate",
           "infrastructure-inspection", "fssai-third-party-audit", "egypt-coc", "grain-feed-superintendence"]
    popl = "".join('<li><a href="%s">%s</a></li>' % (href(s), e(SVC[s]["name"])) for s in pop)
    socials = "".join('<a href="%s" aria-label="%s">%s</a>' % (u, k, k) for k, u in BRAND["socials"].items())
    return """
<footer class="footer"><div class="container">
  <div class="footer-top">
    <div class="footer-about">
      <a class="logo logo-footer" href="index.html">{logo}</a>
      <p>An independent inspection, verification and assessment company. Inspectors, engineers and auditors who report what they find — on goods, cargo, structures, machinery and food businesses.</p>
      <div class="socials">{socials}</div>
    </div>
    <div><h4>Services</h4><ul>{cats}</ul></div>
    <div><h4>&nbsp;</h4><ul>{cats2}<li><a href="services.html">All services</a></li></ul></div>
    <div><h4>Popular</h4><ul>{popl}</ul></div>
    <div><h4>Contact</h4><ul>
      <li><a href="tel:{tel}">{phone}</a></li>
      <li><a href="mailto:{email}">{email}</a></li>
      <li>{address}</li>
      <li><a href="about.html">About us</a></li>
      <li><a href="insights.html">Insights</a></li>
    </ul></div>
  </div>
  <div class="footer-big">{name}.</div>
  <div class="footer-bottom">
    <div>© <span data-year>2026</span> {legal}. All rights reserved.</div>
    <nav><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="sitemap.html">Sitemap</a></nav>
  </div>
</div></footer>
<a class="wa-float" href="https://wa.me/{wa}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{wa_icon}</a>
""".format(logo=LOGO_FOOTER, name=BRAND["name"], socials=socials, cats=cats, cats2=cats2, popl=popl,
           tel=BRAND["phone"].replace(" ", ""), phone=BRAND["phone"], email=BRAND["email"],
           address=e(BRAND["address"]), legal=e(BRAND["legal"]), wa=BRAND["whatsapp"], wa_icon=WA)


def page(slug, title, desc, content, active=""):
    full_title = "%s — %s" % (title, BRAND["name"]) if slug != "index" else "%s — %s" % (BRAND["name"], BRAND["tagline"])
    html = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#FAFAF8">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta property="og:image" content="assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css?v={cssv}">
</head>
<body>
{header}
<main id="main">
{content}
</main>
{footer}
<script src="assets/main.js?v={jsv}" defer></script>
</body>
</html>""".format(title=e(full_title), desc=e(desc), header=header(active or slug), content=content, footer=footer(),
                cssv=asset_version("styles.css"), jsv=asset_version("main.js"))
    with open(os.path.join(OUT, href(slug)), "w", encoding="utf-8") as f:
        f.write(html)
    PAGES.append((slug, title))


PAGES = []


def asset_version(name):
    import hashlib
    with open(os.path.join(ROOT, "assets", name), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


# ---------------------------------------------------------------- components
def crumbs(*parts):
    out = ['<a href="index.html">Home</a>']
    for p in parts:
        out.append('<span aria-hidden="true">/</span>')
        out.append('<a href="%s">%s</a>' % (href(p[0]), e(p[1])) if p[0] else '<span>%s</span>' % e(p[1]))
    return '<nav class="crumbs" aria-label="Breadcrumb">%s</nav>' % "".join(out)


def img(name, alt="", cls="", sizes="(max-width: 960px) 100vw, 50vw", eager=False):
    return ('<img class="%s" src="assets/img/%s-sm.webp" srcset="assets/img/%s-sm.webp 820w, assets/img/%s.webp 1600w" sizes="%s" alt="%s" loading="%s" decoding="async">'
            % (cls, name, name, name, sizes, e(alt), "eager" if eager else "lazy"))


def gear_svg(cls="gear-spin", teeth=12):
    import math
    pts = []
    R, r = 100, 84
    for i in range(teeth):
        a0 = 2 * math.pi * i / teeth
        step = 2 * math.pi / teeth
        for frac, rad in ((0.0, r), (0.18, r), (0.26, R), (0.5, R), (0.58, r)):
            a = a0 + step * frac
            pts.append("%.1f,%.1f" % (110 + rad * math.cos(a), 110 + rad * math.sin(a)))
    return ('<svg class="%s" viewBox="0 0 220 220" aria-hidden="true"><polygon points="%s" fill="none" stroke="currentColor" stroke-width="1.2"/>'
            '<circle cx="110" cy="110" r="52" fill="none" stroke="currentColor" stroke-width="1.2"/>'
            '<circle cx="110" cy="110" r="14" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>' % (cls, " ".join(pts)))


def page_hero(crumb, eyebrow, h1, lead, side="", image=None):
    if image:
        inner = ('<div class="page-hero-grid"><div><span class="eyebrow">%s</span><h1 class="hero-title">%s</h1><p class="lead">%s</p></div>%s</div>'
                 % (e(eyebrow), h1, lead, side)) if side else (
                 '<span class="eyebrow">%s</span><h1 class="hero-title">%s</h1><p class="lead">%s</p>' % (e(eyebrow), h1, lead))
        return ('<section class="page-hero hero-img"><div class="ph-bg" data-parallax="0.18">%s</div><div class="ph-shade"></div>%s'
                '<div class="container">%s%s</div></section>' % (img(image, "", "kb", "100vw", True), gear_svg("gear-spin ph-gear"), crumb, inner))
    if side:
        return ('<section class="page-hero"><div class="container">%s<div class="page-hero-grid"><div>'
                '<span class="eyebrow">%s</span><h1>%s</h1><p class="lead">%s</p></div>%s</div></div></section>'
                % (crumb, e(eyebrow), h1, lead, side))
    return ('<section class="page-hero"><div class="container">%s<span class="eyebrow">%s</span><h1>%s</h1>'
            '<p class="lead">%s</p></div></section>' % (crumb, e(eyebrow), h1, lead))


def faq_block(items):
    return '<div class="faq">%s</div>' % "".join(
        '<details><summary>%s<span class="pm" aria-hidden="true"></span></summary><div class="a">%s</div></details>' % (e(q), e(a))
        for q, a in items)


def cta_band(title="Need eyes on site?", text="Tell us what needs inspecting, where and when. You'll have a confirmed scope, inspector and fixed fee the same business day."):
    return """<div class="cta-band"><div class="container"><div class="cta-inner reveal">
  <div class="cta-bg" data-parallax="0.12">{img}</div>
  <div><h2>{t}</h2><p>{x}</p></div>
  <div class="cta-actions"><a class="btn btn-accent2" href="contact.html">Book an inspection {a}</a><a class="btn btn-ghost" href="tel:{tel}">Call {phone}</a></div>
</div></div></div>""".format(t=title, x=e(text), a=ARROW, tel=BRAND["phone"].replace(" ", ""), phone=BRAND["phone"],
                             img=img("cta-welding", "", "", "100vw"))


def enquiry_form(compact=False, preset=""):
    opts = "".join('<option%s>%s</option>' % (" selected" if preset == c["name"] else "", e(c["name"])) for c in CATEGORIES)
    org = "" if compact else '<div class="field"><label for="f-org">Company</label><input id="f-org" name="company" autocomplete="organization"></div>'
    msg_rows = "" if compact else ' rows="5"'
    return """<form class="form" data-endpoint="{ep}" data-mailto="{mail}" novalidate>
  <div class="form-row">
    <div class="field"><label for="f-name">Full name *</label><input id="f-name" name="name" required autocomplete="name"></div>
    <div class="field"><label for="f-phone">Phone *</label><input id="f-phone" name="phone" type="tel" required autocomplete="tel"></div>
  </div>
  <div class="form-row">
    <div class="field"><label for="f-email">Work email *</label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
    {org}
    {svc}
  </div>
  {svc2}
  <div class="field"><label for="f-msg">What needs inspecting?</label><textarea id="f-msg" name="message"{rows} placeholder="Goods or asset, location, date, quantity…"></textarea></div>
  <button class="btn btn-primary" type="submit">Send enquiry {a}</button>
  <p class="form-note">We reply within one business day. Your details are never shared.</p>
  <div class="form-success" role="status">Thank you — your enquiry is on its way. A specialist will contact you within one business day.</div>
</form>""".format(ep=FORM_ENDPOINT, mail=BRAND["email"], org=org,
                  svc=('<div class="field"><label for="f-svc">Service</label><select id="f-svc" name="service"><option value="">Select a service</option>%s</select></div>' % opts) if compact else "",
                  svc2=("" if compact else '<div class="field"><label for="f-svc">Service of interest</label><select id="f-svc" name="service"><option value="">Select a service</option>%s</select></div>' % opts),
                  rows=msg_rows, a=ARROW)


def svc_card(s):
    tags = "|".join(s["tags"])
    top = s["region"] or CAT[s["cat"]]["name"]
    tl = s["timeline"]
    return ('<a class="svc" href="%s" data-name="%s" data-tags="%s"><div class="top"><span>%s</span><span>%s</span></div>'
            '<h3>%s</h3><div class="full">%s</div><p>%s</p><span class="link-arrow">Learn more %s</span></a>'
            % (href(s["slug"]), e((s["name"] + " " + s["full"] + " " + s["region"] + " " + " ".join(s["tags"])).lower()), e(tags),
               e(top), e(tl), e(s["name"]), e(s["full"]), e(s["blurb"]), ARROW))


def steps_block(steps):
    return '<div class="steps">%s</div>' % "".join(
        '<div class="step reveal"><div class="k">%s</div><h3>%s</h3><p>%s</p></div>' % (k, t, x) for k, t, x in steps)


HOW = [
    ("01", "Book", "Tell us what needs inspecting, where it is and when. We confirm scope, inspector and fee the same day."),
    ("02", "Inspect", "A qualified inspector, engineer or auditor attends on site and works to your checklist and the applicable standard."),
    ("03", "Report", "Findings with photographs reach you within 24 – 48 hours; laboratory results follow where testing is needed."),
    ("04", "Act", "Release payment, ship, accept the works or fix the gaps — with an independent record behind your decision."),
]
WHY = [
    ("Independent, always", "We work for whoever appoints us and have no stake in whether goods pass or fail."),
    ("Reports in 24 – 48 hours", "Clear findings, photographs and a pass / fail call, fast enough to act on."),
    ("Accredited laboratories", "Samples are analysed at ISO/IEC 17025-accredited partner laboratories."),
    ("Inspectors where you need them", "Factories, ports, rail sidings, mines and project sites across India."),
    ("Evidence you can use", "Geo-tagged photographs, seal numbers and signed findings that hold up with buyers, banks and customs."),
    ("Fixed, written fees", "Per inspection, per man-day or per programme — agreed before we start."),
]
INDUSTRIES = [("Ports & shipping", "export-port"), ("Metals & scrap recycling", "scrap-metal"), ("Power & coal", "coal"),
              ("Infrastructure & construction", "infra-site"), ("Water & utilities", "water-plant"), ("Machinery & capital goods", "ind-machinery"),
              ("Electrical & electronics", "ind-electrical"), ("Food processing & catering", "ind-food"), ("Grain, feed & agri trade", "grain"),
              ("Chemicals & process plants", "ind-chemicals"), ("Pharma & dairy", "ind-pharma"), ("Banks, insurers & legal", "about-engineers")]

CAT_IMG = {c["slug"]: c["img"] for c in CATEGORIES}


def service_image(s):
    return s.get("img") or CAT_IMG[s["cat"]]


def split_words(text, start=0):
    out = []
    for i, w in enumerate(text.split(" ")):
        out.append('<span class="w"><span style="--i:%d">%s</span></span>' % (start + i, w))
    return " ".join(out)


# ---------------------------------------------------------------- pages
def build_home():
    n_services = len(SERVICES)
    marks = ["Pre-shipment inspection", "Loading supervision", "Metal scrap PSI", "Radiation survey", "Coal sampling", "Draft survey",
             "Structural NDT", "Thermal imaging", "Drone survey", "Water networks", "Plant efficiency", "Valuation",
             "Chartered Engineer certificate", "Conformity assessment", "CE marking", "SASO / GSO", "FSSAI audit", "Hygiene rating",
             "Eat Right", "FoSTaC training", "Grain superintendence"]
    marquee = "".join("<span>%s</span>" % m for m in marks) * 2
    cats = "".join("""<a class="scard reveal spot" href="{h}"><div class="scard-img">{im}<span class="scard-num">{n}</span></div>
<div class="scard-body"><h3>{t}</h3><p>{s}</p><div class="scard-foot"><span class="count">{c} services</span><span class="arrow">{a}</span></div></div></a>""".format(
        h=href(c["slug"]), n=c["num"], a=ARROW, t=e(c["name"]), s=e(c["short"]), c=len(c["items"]),
        im=img(c["img"], c["name"], "", "(max-width: 640px) 100vw, (max-width: 960px) 50vw, 33vw")) for c in CATEGORIES)
    popular = ["pre-shipment-inspection", "psi-india-metal-scrap", "coal-coke-inspection", "infrastructure-inspection",
               "chartered-engineer-certificate", "valuation-appraisal", "product-conformity-assessment", "ce-marking",
               "fssai-third-party-audit", "hygiene-rating-audit", "food-safety-training", "grain-feed-superintendence"]
    chips = "".join('<a class="chip reveal" href="%s">%s %s</a>' % (href(s), e(SVC[s]["name"]), ARROW) for s in popular)
    why = "".join('<div class="feature reveal"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (ICONS[i % 6], t, x)
                  for i, (t, x) in enumerate(WHY))
    inds = "".join('<a class="itile reveal" href="clients.html">%s<span class="itile-n">%02d</span><span class="itile-t">%s</span></a>'
                   % (img(im, n, "", "(max-width: 640px) 50vw, 25vw"), i + 1, e(n)) for i, (n, im) in enumerate(INDUSTRIES))
    posts = "".join(post_card(a) for a in ARTICLES[:3])
    progs = "".join('<a class="chip chip-glass" href="%s">%s</a>' % (href(s), e(l)) for l, s in PROGRAMMES)
    steps = "".join('<div class="step reveal"><div class="k">%s</div><h3>%s</h3><p>%s</p></div>' % x for x in HOW)
    content = """
<section class="hero hero-home">
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="container hero-grid">
    <div class="hero-copy">
      <span class="eyebrow fade-in" style="--i:0">Third-party inspection &amp; verification</span>
      <h1 class="split-words">{h1a} <em>{h1b}</em> {h1c}</h1>
      <p class="lead fade-in" style="--i:6">Independent inspectors, engineers and auditors for cargo, commodities, structures, machinery and food businesses — on site where you need us, with a clear report within 48 hours.</p>
      <div class="hero-actions fade-in" style="--i:7">
        <a class="btn btn-primary magnetic" href="contact.html">Book an inspection {a}</a>
        <a class="btn btn-ghost" href="services.html">Explore services</a>
      </div>
      <div class="hero-trust fade-in" style="--i:8">
        <div><strong data-count="{n}">0</strong>inspection services</div>
        <div><strong data-count="{nc}">0</strong>specialist practices</div>
        <div><strong data-count="48" data-suffix="h">0</strong>typical report turnaround</div>
      </div>
    </div>
    <div class="collage" data-tilt>
      {gear}
      <div class="c-main reveal-img">{im_main}</div>
      <div class="c-sub reveal-img" style="--d:.35s">{im_sub}</div>
      <div class="c-tag reveal-img" style="--d:.55s">{im_tag}</div>
      <div class="badge b1" data-depth="18">
        <span class="b-ic">{check}</span><div><b>Seal verified</b><small>Container 40HC · lot 3 of 12</small></div>
      </div>
      <div class="badge b2" data-depth="-14">
        <div class="b-row"><b>Sampling</b><small>In progress</small></div>
        <div class="bar"><span></span></div>
      </div>
      <div class="badge b3" data-depth="10">
        <span class="b-ic amber">{check}</span><div><b>Inspection certificate</b><small>Issued · ready to ship</small></div>
      </div>
      <div class="sparks" aria-hidden="true">{sparks}</div>
    </div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee}</div></div>

<section><div class="container">
  <div class="section-head"><div><span class="eyebrow">What we inspect</span><h2 class="split-on-view">Five practices. One independent report.</h2></div>
  <p class="reveal">From a single container to a city water network, every job is handled by specialists who inspect that kind of asset every day.</p></div>
  <div class="scard-grid g5" data-stagger>{cats}</div>
</div></section>

<section class="section-sm bg-surface"><div class="container split">
  <div><span class="eyebrow">Most requested</span><h2 class="h2" style="margin-top:14px">Popular inspections</h2>
  <p class="muted" style="margin-top:16px">Go straight to the service you need — or browse all {n} services.</p>
  <a class="link-arrow" href="services.html">View all services {a}</a></div>
  <div class="chips" data-stagger>{chips}</div>
</div></section>

<section class="bg-ink how">
  <div class="how-bg" data-parallax="0.15">{im_how}</div>
  <div class="container" style="position:relative">
  <div class="section-head"><div><span class="eyebrow">How it works</span><h2>From booking to report in four steps.</h2></div>
  <p>The same simple process, whether it is one container or a year-long programme.</p></div>
  <div class="steps-wrap"><div class="steps-line"><span></span></div><div class="steps" data-stagger>{steps}</div></div>
</div></section>

<section><div class="container split why">
  <div class="sticky">
    <span class="eyebrow">Why {brand}</span><h2 class="h2" style="margin-top:14px">Facts you can act on.</h2>
    <p class="lead" style="margin-top:20px">An inspection is only useful if you trust it and get it in time. We send experienced people, report plainly and stay independent of everyone except the facts.</p>
    <div class="why-media reveal-img"><div class="why-img" data-parallax="-0.08">{im_why}</div>
      <div class="why-card"><strong data-count="0">0</strong><span>stake in whether the goods pass or fail</span></div></div>
  </div>
  <div class="features" data-stagger>{why}</div>
</div></section>

<section class="section-sm bg-warm"><div class="container">
  <div class="section-head"><div><span class="eyebrow">Industries</span><h2>Where we work.</h2></div>
  <p class="reveal">Ports, plants, project sites and kitchens — wherever an independent check protects money, safety or reputation.</p></div>
  <div class="itile-grid" data-stagger>{inds}</div>
</div></section>

<section class="band">
  <div class="band-bg" data-parallax="0.22">{im_port}</div>
  <div class="container band-inner">
    <span class="eyebrow">Regulated programmes</span>
    <h2 class="split-on-view">Shipping into a regulated market? We know what customs will ask for.</h2>
    <p class="reveal">Pre-shipment and conformity programmes for India, Egypt, Malaysia, Saudi Arabia and the EU — plus food-safety and grain-trade schemes.</p>
    <div class="chips reveal">{progs}</div>
    <a class="btn btn-light reveal" href="{trade}">Trade &amp; shipment inspection {a}</a>
  </div>
</section>

<section><div class="container">
  <div class="section-head"><div><span class="eyebrow">Insights</span><h2>Notes from the field.</h2></div>
  <a class="link-arrow" href="insights.html">All articles {a}</a></div>
  <div class="post-grid" data-stagger>{posts}</div>
</div></section>

<section class="bg-warm quote-sec"><div class="container split">
  <div>
    <span class="eyebrow">Book an inspection</span><h2 class="h2" style="margin-top:14px">Tell us what, where and when.</h2>
    <p class="lead" style="margin-top:20px">We confirm the scope, the inspector and a fixed fee the same business day — and attend with as little as 48 hours' notice.</p>
    <ul class="checklist" style="margin-top:28px">
      <li>{check}<span>Your checklist, or one we build with you</span></li>
      <li>{check}<span>Inspection, travel and lab fees shown separately</span></li>
      <li>{check}<span>Photo report within 24 – 48 hours</span></li>
    </ul>
  </div>
  <div class="card quote-card reveal">{form}</div>
</div></section>

<section><div class="container split">
  <div><span class="eyebrow">FAQ</span><h2 class="h2" style="margin-top:14px">Questions we hear every day.</h2>
  <p class="muted" style="margin-top:16px">Can't find your answer? <a href="contact.html" style="text-decoration:underline">Ask us directly</a>.</p></div>
  {faq}
</div></section>
{cta}
""".format(n=n_services, nc=len(CATEGORIES), a=ARROW, check=CHECK, form=enquiry_form(compact=True), marquee=marquee, cats=cats, chips=chips,
           steps=steps, brand=BRAND["name"], why=why, inds=inds, posts=posts, faq=faq_block(FAQ_HOME), cta=cta_band(), progs=progs,
           trade=href("trade-inspection"),
           h1a=split_words("Independent", 1), h1b=split_words("eyes", 2), h1c=split_words("on what matters.", 3),
           gear=gear_svg("gear-spin hero-gear"), sparks="".join('<i style="--a:%ddeg;--t:%.2fs"></i>' % (200 + k * 14, 0.9 + (k % 4) * 0.35) for k in range(10)),
           im_main=img("hero-inspect", "Inspector examining equipment on a factory floor", "kb", "(max-width: 960px) 100vw, 40vw", True),
           im_sub=img("export-port", "Container port with cranes loading cargo", "", "(max-width: 960px) 50vw, 20vw", True),
           im_tag=img("hero-lab", "Laboratory analysis of samples", "", "(max-width: 960px) 40vw, 15vw", True),
           im_how=img("about-engineers", "", "", "100vw"), im_why=img("ind-construction", "Engineers on a construction site", "", "(max-width: 960px) 100vw, 45vw"),
           im_port=img("export-port", "", "", "100vw"))
    page("index", "Home", "Independent third-party inspection: pre-shipment, scrap PSI, coal sampling, structural NDT, valuation, Chartered Engineer certificates, conformity and FSSAI audits.", content)


def post_card(a):
    return ('<a class="post reveal spot" href="%s"><div class="post-img">%s</div><div class="post-body"><div class="meta"><span class="tag">%s</span><span>%s</span><span>·</span><span>%s read</span></div>'
            '<h3>%s</h3><p>%s</p><span class="link-arrow">Read article %s</span></div></a>'
            % (href(a["slug"]), img(a["img"], a["title"], "", "(max-width: 640px) 100vw, 33vw"),
               e(a["tag"]), e(a["date"]), e(a["read"]), e(a["title"]), e(a["excerpt"]), ARROW))


def build_services_index():
    blocks = ""
    for c in CATEGORIES:
        links = "".join('<a href="%s">%s<span>%s</span></a>' % (href(s["slug"]), e(s["name"]), e(s["region"] or s["timeline"] or ""))
                        for s in c["items"])
        blocks += ('<div class="cat-block reveal"><div><span class="eyebrow">%s</span><h2>%s</h2><p>%s</p>'
                   '<a class="link-arrow" href="%s">Overview %s</a></div><div class="cat-links">%s</div></div>'
                   % (c["num"], e(c["name"]), e(c["short"]), href(c["slug"]), ARROW, links))
    content = page_hero(crumbs((None, "Services")), "Services", "Every inspection, in one place.",
                        "%d services across five practices — trade and shipment inspection, engineering and infrastructure, valuation, conformity and food safety." % len(SERVICES), image="hero-inspect")
    content += '<section style="padding-top:24px"><div class="container">%s</div></section>' % blocks
    content += cta_band("Not sure which inspection you need?", "Describe the goods, asset or site and what you are worried about. We will recommend the right scope.")
    page("services", "Services", "All inspection, verification, valuation, conformity and food-safety services.", content)


def build_category(c):
    items = c["items"]
    cards = "".join(svc_card(s) for s in items)
    k = KINDS[c["kind"]]
    steps = [(str(i + 1).zfill(2), t, x) for i, (_, t, x) in enumerate(k["steps"][:4])]
    side = ('<div class="card facts"><dl><div><dt>Services</dt><dd>%d</dd></div><div><dt>Booking</dt><dd>48 hours’ notice</dd></div>'
            '<div><dt>Reports</dt><dd>With photographs, in 24 – 48 h</dd></div><div><dt>Fees</dt><dd>Fixed, agreed upfront</dd></div></dl></div>' % len(items))
    content = page_hero(crumbs(("services", "Services"), (None, c["name"])), "Practice " + c["num"], e(c["name"]), e(c["intro"]), side, image=c["img"])
    content += """<section><div class="container">
  <div class="section-head"><div><span class="eyebrow">Services</span><h2>{h}</h2></div><p>Choose a service to see what we check, how it works and typical timelines.</p></div>
  <div class="svc-grid">{cards}</div>
</div></section>
<section class="bg-ink"><div class="container">
  <div class="section-head"><div><span class="eyebrow">Our approach</span><h2>How it works.</h2></div><p>Clear steps, clear owners, no surprises.</p></div>
  {steps}
</div></section>
{cta}""".format(h="In this practice", cards=cards, steps=steps_block(steps), cta=cta_band())
    page(c["slug"], c["name"], c["short"], content)


def build_service(s):
    c = CAT[s["cat"]]
    k = KINDS[s["kind"]]
    name = s["name"]
    facts = [("Practice", c["name"])]
    if s["region"]:
        facts.append(("Where", s["region"]))
    if s["timeline"]:
        facts.append(("Timing", s["timeline"]))
    facts.append(("Who it's for", s["who"]))
    side = '<div class="card facts"><dl>%s</dl></div>' % "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(a), e(b)) for a, b in facts)
    hero = page_hero(crumbs(("services", "Services"), (c["slug"], c["name"]), (None, name)), s["full"], e(name), e(s["blurb"]), side, image=service_image(s))

    overview = """<section><div class="container split">
  <div class="sticky"><span class="eyebrow">Overview</span><h2 class="h2" style="margin-top:14px">About {n}.</h2>
    <div class="side-img reveal-img">{im}</div></div>
  <div class="prose">
    <p>{blurb}</p>
    <p><strong>Who it's for:</strong> {who}</p>
    <p>Every job starts with a short scoping call. We confirm what has to be checked, the standard or contract it is checked against, the location and the date — and send a fixed, written fee before anyone travels.</p>
    <p>On the day, a qualified {brand} inspector works to the agreed checklist, records findings with photographs and, where needed, draws samples for an accredited laboratory. You receive a clear report you can act on — and share with buyers, banks or authorities.</p>
    <div class="hero-actions" style="margin-top:28px"><a class="btn btn-primary" href="contact.html">Book {n} {a}</a></div>
  </div>
</div></section>""".format(n=e(name), blurb=e(s["blurb"]), who=e(s["who"]), brand=BRAND["name"], a=ARROW,
                                    im=img(service_image(s), name, "", "(max-width: 960px) 100vw, 40vw"))

    benefits = "".join('<div class="feature reveal"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (ICONS[i % 6], e(t), e(x))
                       for i, (t, x) in enumerate(k["benefits"]))
    benefits_sec = """<section class="bg-surface"><div class="container">
  <div class="section-head"><div><span class="eyebrow">Benefits</span><h2>Why it matters.</h2></div><p>What an independent {n} gives you.</p></div>
  <div class="features">{b}</div>
</div></section>""".format(n=e(name), b=benefits)

    docs = "".join('<li>%s<span>%s</span></li>' % (CHECK, e(d)) for d in s["points"])
    depends = "".join('<li>%s<span>%s</span></li>' % (CHECK, e(d)) for d in k["depends"])
    docs_title = k.get("docs_title", "What we check")
    docs_sec = """<section><div class="container split">
  <div><span class="eyebrow">Scope</span><h2 class="h2" style="margin-top:14px">{dt}.</h2>
  <p class="muted" style="margin-top:16px">A typical scope. We tailor the checklist to your contract, product and site.</p>
  <div class="card" style="padding:26px;margin-top:32px"><h3 style="font-size:17px;margin-bottom:14px">Scope and fee depend on</h3><ul class="checklist">{dep}</ul></div></div>
  <ul class="checklist">{docs}</ul>
</div></section>""".format(dt=e(docs_title), dep=depends, docs=docs)

    tl = "".join('<div class="tl reveal"><div class="when">%s</div><div class="dot"></div><div class="body"><h3>%s</h3><p>%s</p></div></div>' % (e(w), e(t), e(x))
                 for w, t, x in k["steps"])
    process = """<section class="bg-warm"><div class="container split">
  <div class="sticky"><span class="eyebrow">Process</span><h2 class="h2" style="margin-top:14px">How it works.</h2>
  <p class="muted" style="margin-top:16px">Indicative timing. Actual timing depends on location, access and any laboratory testing.</p></div>
  <div class="timeline">{tl}</div>
</div></section>""".format(tl=tl)

    faqs = [(q.replace("{name}", name), a.replace("{name}", name)) for q, a in k["faq"]]
    faq = """<section><div class="container split">
  <div><span class="eyebrow">FAQ</span><h2 class="h2" style="margin-top:14px">Common questions about {n}.</h2></div>
  {f}
</div></section>""".format(n=e(name), f=faq_block(faqs))

    others = [x for x in SERVICES if x["slug"] != s["slug"]]
    same_tag = sorted([x for x in others if set(x["tags"]) & set(s["tags"])],
                      key=lambda x: (-len(set(x["tags"]) & set(s["tags"])), x["cat"] != s["cat"]))
    rel = (same_tag + [x for x in others if x["cat"] == s["cat"] and x not in same_tag])[:3]
    rel_sec = ""
    if rel:
        rel_sec = """<section class="bg-surface"><div class="container">
  <div class="section-head"><div><span class="eyebrow">Related</span><h2>You may also need.</h2></div><a class="link-arrow" href="services.html">All services {a}</a></div>
  <div class="svc-grid">{cards}</div>
</div></section>""".format(a=ARROW, cards="".join(svc_card(x) for x in rel))
    content = hero + overview + benefits_sec + docs_sec + process + faq + rel_sec + '<div style="height:112px"></div>' + cta_band(
        "Book your %s." % e(name))
    page(s["slug"], "%s — %s" % (name, s["full"]), s["blurb"], content, active=s["cat"])


def build_insights():
    content = page_hero(crumbs((None, "Insights")), "Insights", "Notes from the field.",
                        "Practical guides on shipment inspection, scrap imports, commodity sampling, structures, machinery and food safety — written by the people who do the work.", image="hero-lab")
    content += '<section><div class="container"><div class="post-grid">%s</div></div></section>' % "".join(post_card(a) for a in ARTICLES)
    content += cta_band("Have a question we haven't covered?")
    page("insights", "Insights", "Guides on inspection, sampling, valuation and food safety.", content, active="insights")
    for a in ARTICLES:
        body = ""
        for t, x in a["body"]:
            body += "<%s>%s</%s>" % (t, e(x), t)
        others = [o for o in ARTICLES if o["slug"] != a["slug"]][:3]
        content = page_hero(crumbs(("insights", "Insights"), (None, a["tag"])), "%s · %s · %s read" % (a["tag"], a["date"], a["read"]),
                            e(a["title"]), e(a["excerpt"]), image=a["img"])
        content += '<div class="article-body"><div class="container"><article class="prose">%s</article></div></div>' % body
        content += ('<section class="bg-surface"><div class="container"><div class="section-head"><div><span class="eyebrow">Keep reading</span><h2>More insights.</h2></div></div>'
                    '<div class="post-grid">%s</div></div></section><div style="height:112px"></div>' % "".join(post_card(o) for o in others))
        content += cta_band()
        page(a["slug"], a["title"], a["excerpt"], content, active="insights")


def build_about():
    values = [
        ("01", "Independence", "We report what we find. Our fee never depends on the result, and we decline work where we have a conflict."),
        ("02", "Evidence", "Every finding is backed by a photograph, a measurement or a laboratory result — not an impression."),
        ("03", "Speed", "An inspection report is only useful before the decision is made. We work to get it to you in time."),
    ]
    v = "".join('<div class="value reveal"><div class="k">%s</div><h3>%s</h3><p>%s</p></div>' % x for x in values)
    content = page_hero(crumbs((None, "About")), "Our story", "Independent eyes, on site, when it matters.",
                        "%s is a third-party inspection, verification and assessment company. We inspect goods, cargo, structures, machinery and food businesses for the people who need to rely on them." % BRAND["name"], image="hero-inspect")
    content += """<section><div class="container split">
  <div class="sticky"><span class="eyebrow">Why we exist</span><h2 class="h2" style="margin-top:14px">Decisions are only as good as the facts behind them.</h2></div>
  <div class="prose">
    <p>Buyers release payments for goods they have never seen. Lenders fund buildings they will never walk through. Importers sign for machinery on the other side of the world. In every case, someone needs an independent person on site to look, measure, sample and report.</p>
    <p>We started {b} to be that person. Our team brings together trade inspectors, civil and mechanical engineers, Chartered Engineers and valuers, and food-safety auditors — each working in the field they know best.</p>
    <h2>How we work</h2>
    <ul>
      <li><strong>Scope first.</strong> We agree exactly what will be checked, against which standard, before anyone travels.</li>
      <li><strong>Qualified people.</strong> Inspectors are matched to the job — a coal sampler is not sent to audit a kitchen.</li>
      <li><strong>Accredited testing.</strong> Samples go to ISO/IEC 17025-accredited partner laboratories.</li>
      <li><strong>Plain reporting.</strong> Clear findings, photographs and a straightforward conclusion within 24 – 48 hours.</li>
    </ul>
    <p>Where a government programme requires inspection by an approved or recognised agency, we tell you upfront how the certificate is issued and by whom.</p>
  </div>
</div></section>
<section class="bg-surface"><div class="container">
  <div class="section-head"><div><span class="eyebrow">Values</span><h2>What we stand for.</h2></div></div>
  <div class="values">{v}</div>
</div></section>
<section class="bg-ink"><div class="container">
  <div class="section-head"><div><span class="eyebrow">At a glance</span><h2>Built for the field.</h2></div></div>
  {steps}
</div></section>
{cta}""".format(b=BRAND["name"], v=v, cta=cta_band(),
                steps=steps_block([(str(len(SERVICES)), "Services", "Across trade, engineering, valuation, conformity and food."),
                                   (str(len(CATEGORIES)), "Practices", "Each led by a specialist in that field."),
                                   ("48h", "Reports", "Typical turnaround from inspection to report."),
                                   ("0", "Conflicts", "Independent of buyers, sellers and contractors alike.")]))
    page("about", "About us", "Who we are, what we believe and how we work.", content)


def build_team():
    m = "".join('<div class="member reveal"><div class="ph">Photo</div><h3>Name Surname</h3><div class="role">%s</div><p>%s</p></div>' % (e(r), e(d)) for r, d in TEAM)
    content = page_hero(crumbs(("about", "About"), (None, "Leadership")), "Leadership", "The people behind every report.",
                        "Inspectors, engineers and auditors who have spent their careers on factory floors, quaysides and project sites.", image="about-engineers")
    content += '<section><div class="container"><div class="team-grid">%s</div></div></section>' % m
    content += cta_band("Want to inspect with us?", "We are always looking for experienced inspectors, engineers, samplers and food-safety auditors.")
    page("team", "Leadership", "Meet the leadership team.", content, active="team")


def build_clients():
    inds = "".join('<a class="itile reveal" href="services.html">%s<span class="itile-n">%02d</span><span class="itile-t">%s</span></a>'
                   % (img(im, n, "", "(max-width: 640px) 50vw, 25vw"), i + 1, e(n)) for i, (n, im) in enumerate(INDUSTRIES))
    logos = "".join("<div>Client logo</div>" for _ in range(12))
    content = page_hero(crumbs((None, "Industries")), "Industries", "Wherever an independent check protects value.",
                        "Exporters, importers, traders, power plants, developers, lenders, insurers and food businesses rely on our findings.", image="export-port")
    content += '<section class="bg-warm"><div class="container"><div class="section-head"><div><span class="eyebrow">Industries</span><h2>Sectors we serve.</h2></div></div><div class="itile-grid" data-stagger>%s</div></div></section>' % inds
    content += '<section><div class="container"><div class="section-head"><div><span class="eyebrow">Clients</span><h2>Who we work with.</h2></div></div><div class="logo-wall">%s</div></div></section>' % logos
    content += cta_band()
    page("clients", "Industries", "Industries and clients we inspect for.", content, active="clients")


def build_partners():
    groups = [
        ("Accredited laboratories", "Samples are analysed at ISO/IEC 17025-accredited laboratories for coal, minerals, metals, construction materials, water and food."),
        ("Inspector network", "Qualified inspectors and samplers at India's main ports, rail sidings and manufacturing clusters."),
        ("Overseas inspection partners", "Vetted local inspectors at overseas loading points who work to our procedures and report format."),
        ("Notified & certification bodies", "For CE marking and Gulf product schemes we coordinate with the notified or certification body involved."),
        ("Chartered Engineers & valuers", "Registered professionals for machinery certification and valuation assignments."),
        ("Food-safety trainers", "Qualified trainers for FoSTaC, HACCP and hygiene courses across sectors."),
    ]
    feats = "".join('<div class="feature reveal"><div class="ic">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (ICONS[i % 6], e(t), e(x)) for i, (t, x) in enumerate(groups))
    content = page_hero(crumbs(("about", "About"), (None, "Partners")), "Partners & laboratories", "The right lab and the right inspector, first time.",
                        "An inspection is only as good as the sample, the lab and the person on site. Our network covers all three.", image="hero-lab")
    content += '<section><div class="container"><div class="features">%s</div></div></section>' % feats + cta_band()
    page("partners", "Partners & laboratories", "Our network of laboratories, inspectors and partner bodies.", content, active="partners")


def build_recognition():
    items = [("Accreditation", "Add your ISO/IEC 17020 or other accreditations here"), ("Approvals", "Government and programme approvals or recognitions"),
             ("Membership", "Trade and industry association memberships"), ("Empanelment", "Bank, insurer and PSU empanelments")]
    v = "".join('<div class="value reveal"><div class="k">%02d</div><h3>%s</h3><p>%s</p></div>' % (i + 1, e(t), e(d)) for i, (t, d) in enumerate(items))
    content = page_hero(crumbs(("about", "About"), (None, "Recognition")), "Recognition", "Credentials that back our work.",
                        "Our accreditations, approvals, memberships and empanelments.", image="cat-accreditation")
    content += '<section><div class="container"><div class="values" style="grid-template-columns:repeat(2,1fr)">%s</div></div></section>' % v + cta_band()
    page("recognition", "Recognition", "Accreditations, approvals and memberships.", content, active="recognition")


def build_offices():
    content = page_hero(crumbs(("about", "About"), (None, "Offices")), "Offices", "Close to the ports and plants.",
                        "Headquartered in Mumbai, with inspectors at India's main ports and industrial clusters.", image="export-port")
    offices = [("Head office", "Mumbai, India", BRAND["address"]), ("Registered office", "Mumbai, India", BRAND["reg_address"]),
               ("Field office", "Location to be added", "Address to be added"), ("Field office", "Location to be added", "Address to be added")]
    cards = "".join('<div class="value reveal"><span class="eyebrow">%s</span><h3>%s</h3><p>%s</p></div>' % (e(t), e(c), e(a)) for t, c, a in offices)
    content += '<section><div class="container"><div class="values" style="grid-template-columns:repeat(2,1fr)">%s</div></div></section>' % cards + cta_band()
    page("offices", "Offices", "Where to find us.", content, active="offices")


def build_contact():
    content = page_hero(crumbs((None, "Contact")), "Contact", "Book an inspection.",
                        "Tell us what needs inspecting, where and when. We'll confirm the scope, inspector and a fixed fee the same business day.", image="hero-inspect")
    content += """<section><div class="container contact-grid">
  <div>
    <dl class="contact-list">
      <div><dt>Phone</dt><dd><a href="tel:{t1}">{p1}</a><br><a href="tel:{t2}">{p2}</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{em}">{em}</a><br><a href="mailto:{se}">{se}</a></dd></div>
      <div><dt>WhatsApp</dt><dd><a href="https://wa.me/{wa}" target="_blank" rel="noopener">Chat with us</a></dd></div>
      <div><dt>Head office</dt><dd>{ad}</dd></div>
      <div><dt>Registered</dt><dd>{ra}</dd></div>
      <div><dt>Hours</dt><dd>{hr}</dd></div>
    </dl>
  </div>
  <div class="card quote-card"><h3>Send an enquiry</h3><p>The more you tell us, the faster we can confirm the inspection.</p>{form}</div>
</div></section>""".format(t1=BRAND["phone"].replace(" ", ""), p1=BRAND["phone"], t2=BRAND["phone2"].replace(" ", ""), p2=BRAND["phone2"],
                           em=BRAND["email"], se=BRAND["sales_email"], wa=BRAND["whatsapp"], ad=e(BRAND["address"]),
                           ra=e(BRAND["reg_address"]), hr=e(BRAND["hours"]), form=enquiry_form())
    page("contact", "Contact us", "Book an inspection and get a fixed quote.", content)


def build_legal():
    privacy = [("p", "This policy explains how %s collects and uses information submitted through this website." % BRAND["legal"]),
               ("h2", "Information we collect"), ("p", "When you submit an enquiry we collect your name, contact details, company and the details of your request. We do not sell personal information."),
               ("h2", "How we use it"), ("p", "We use your information only to respond to your enquiry, provide our services and send updates you have asked for."),
               ("h2", "Your rights"), ("p", "You may ask us to access, correct or delete your personal data at any time by writing to %s." % BRAND["email"])]
    terms = [("p", "By using this website you agree to these terms."),
             ("h2", "Information only"), ("p", "Content on this site is general guidance, not legal or technical advice. Regulatory requirements change; always confirm requirements for your specific goods and destination."),
             ("h2", "Scope of inspection"), ("p", "Inspection findings reflect the condition of goods, assets or premises at the time and place of inspection, and only the items and samples examined."),
             ("h2", "Contact"), ("p", "Questions about these terms can be sent to %s." % BRAND["email"])]
    for slug, title, body in [("privacy", "Privacy policy", privacy), ("terms", "Terms of use", terms)]:
        html = "".join("<%s>%s</%s>" % (t, e(x), t) for t, x in body)
        content = page_hero(crumbs((None, title)), "Legal", title, "Last updated December 2026.") + '<div class="article-body"><div class="container"><div class="prose">%s</div></div></div>' % html
        page(slug, title, title, content)


def build_404_and_sitemap():
    content = page_hero("", "Error 404", "This page has moved on.", "The page you were looking for doesn't exist. Try our services or get in touch.")
    content += '<section style="padding-top:0"><div class="container hero-actions"><a class="btn btn-primary" href="index.html">Back home %s</a><a class="btn btn-ghost" href="services.html">All services</a></div></section>' % ARROW
    page("404", "Page not found", "Page not found", content)
    links = "".join('<a href="%s">%s</a>' % (href(s), e(t)) for s, t in PAGES)
    content = page_hero(crumbs((None, "Sitemap")), "Sitemap", "Every page, in one place.", "%d pages." % (len(PAGES) + 1))
    content += '<section style="padding-top:24px"><div class="container"><div class="cat-links" style="columns:3">%s</div></div></section>' % links
    page("sitemap", "Sitemap", "All pages on this website.", content)


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    build_home()
    build_about(); build_team(); build_clients(); build_partners(); build_recognition(); build_offices()
    build_services_index()
    for c in CATEGORIES:
        build_category(c)
    for s in SERVICES:
        build_service(s)
    build_insights()
    build_contact()
    build_legal()
    build_404_and_sitemap()
    # sitemap.xml for search engines (set your domain)
    domain = "https://abhifuncode.github.io/vakane/"  # change when you connect your own domain
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for s, _ in PAGES:
            if s != "404":
                f.write("  <url><loc>%s%s</loc></url>\n" % (domain, href(s)))
        f.write("</urlset>\n")
    print("Built %d pages into %s" % (len(PAGES), OUT))


if __name__ == "__main__":
    main()
