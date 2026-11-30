import json, os, html, shutil
from data import *
from gallery_src import CATS
GAL = json.load(open("gallery.json"))
CATN = dict(CATS)
SVC_CAT = {"pool-decks":"pool","back-patios":"patio","driveways":"drive","walkways":"walk","fire-pits":"fire","retaining-walls":"wall","landscaping":"land"}
OUT = "docs"
E = html.escape

def fmt_h(h):
    return f"{h%12 or 12} {'AM' if h<12 else 'PM'}"

HOURS_ROWS = "".join(
    f'<li><span>{d}</span><span>{fmt_h(h[0])} – {fmt_h(h[1])}</span></li>' if h else f'<li><span>{d}</span><span>Closed</span></li>'
    for d, h in zip(DAYS, HOURS))

MONO = '''<svg class="mono" viewBox="0 0 40 40" aria-hidden="true"><rect x="1" y="1" width="38" height="38" rx="2" fill="none" stroke="currentColor" stroke-width="1.4"/><rect x="9" y="8" width="5" height="24" fill="currentColor"/><rect x="26" y="8" width="5" height="24" fill="currentColor"/><rect x="14.6" y="9" width="3.4" height="6" fill="currentColor"/><rect x="18.4" y="15" width="3.4" height="6" fill="currentColor"/><rect x="22.2" y="21" width="3.4" height="6" fill="currentColor"/></svg>'''

FAV_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="6" fill="#2E4A3B"/><g fill="#F2EDE4"><rect x="9" y="8" width="5" height="24"/><rect x="26" y="8" width="5" height="24"/><rect x="14.6" y="9" width="3.4" height="6"/><rect x="18.4" y="15" width="3.4" height="6"/><rect x="22.2" y="21" width="3.4" height="6"/></g></svg>'''

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Marcellus&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">'

def schema_biz():
    d = {
      "@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":BASE+"#business",
      "name":NAME,"alternateName":"North Pavers Hardscape","url":BASE,"telephone":TEL,"email":EMAIL,
      "image":BASE+"assets/img/hero-storm-pool.webp","logo":BASE+"assets/favicon-512.png",
      "slogan":"Concrete Visions, Solid Realities",
      "description":"Paver installation and maintenance in Gainesville and North Florida: pool decks, back patios, driveways, walkways, fire pits, retaining walls, outdoor kitchens, deck drains, landscaping, pressure washing and sanding & sealing. Residential, commercial and builder subcontracting.",
      "address":{"@type":"PostalAddress","addressLocality":"Gainesville","addressRegion":"FL","postalCode":"32608","addressCountry":"US"},
      "areaServed":[{"@type":"City","name":"Gainesville, FL"},{"@type":"AdministrativeArea","name":"North Florida"}],
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"07:00","closes":"17:00"}],
      "aggregateRating":{"@type":"AggregateRating","ratingValue":str(RATING),"reviewCount":str(COUNT),"bestRating":"5"},
      "review":[{"@type":"Review","author":{"@type":"Person","name":n},"reviewRating":{"@type":"Rating","ratingValue":"5","bestRating":"5"},"reviewBody":t} for n,w,t in REVIEWS],
      "sameAs":[GMAPS,FB,IG,TT,YT],
      "knowsLanguage":["en"],
      "hasOfferCatalog":{"@type":"OfferCatalog","name":"Hardscape services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s[1],"description":s[3],"url":BASE+"services.html#"+s[0]}} for s in SERVICES]}
    }
    return d

def head(title, desc, path, extra_ld=None, preload=None):
    ld = [schema_biz()]
    if extra_ld: ld += extra_ld
    pre = f'<link rel="preload" as="image" href="{preload[0]}" media="(min-width:701px)"><link rel="preload" as="image" href="{preload[1]}" media="(max-width:700px)">' if preload else ""
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="{BASE}assets/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#1E2322">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="assets/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="assets/favicon-180.png">
{FONTS}{pre}<link rel="stylesheet" href="assets/site.css">
<script type="application/ld+json">{json.dumps(ld if len(ld)>1 else ld[0])}</script></head>'''

def header(cur):
    def a(href, label, key): return f'<a href="{href}"{" aria-current=page" if key==cur else ""}>{label}</a>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hd" id="top"><div class="hd-in">
<a class="brand" href="./" aria-label="{NAME}, home">{MONO}<span class="wm"><b>North Pavers</b><i>Hardscaping</i></span></a>
<nav class="nav" aria-label="Main">{a("services.html","Services","services")}{a("gallery.html","Gallery","gallery")}{a("./#process","Process","process")}{a("./#reviews","Reviews","reviews")}{a("./#estimate","Contact","contact")}</nav>
<a class="hd-tel" href="tel:{TEL}">{PHONE}</a>
<a class="btn btn-solid hd-cta" href="./#estimate">Free Estimate</a>
</div></header>'''

def footer():
    svc = "".join(f'<li><a href="services.html#{s[0]}">{s[1]}</a></li>' for s in SERVICES)
    return f'''<footer class="ft"><div class="wrap ft-in">
<div class="ft-brand">{MONO}<p class="ft-name">{NAME}</p><p class="ft-tag">Concrete visions, solid realities.</p>
<p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{CITY}<br>Serving {AREA}</p>
<a class="btn btn-solid" href="./#estimate">Request a Free Estimate</a></div>
<div><h3 class="ft-h">Services</h3><ul class="ft-list">{svc}</ul></div>
<div><h3 class="ft-h">Hours</h3><ul class="hours">{HOURS_ROWS}</ul>
<h3 class="ft-h">Follow</h3><p class="ft-soc"><a href="{FB}" rel="noopener" target="_blank">Facebook</a> · <a href="{IG}" rel="noopener" target="_blank">Instagram</a> · <a href="{TT}" rel="noopener" target="_blank">TikTok</a> · <a href="{YT}" rel="noopener" target="_blank">YouTube</a> · <a href="{GMAPS}" rel="noopener" target="_blank">Google</a></p></div>
</div><div class="wrap ft-base"><span>© {NAME} LLC · Gainesville, Florida</span><span>Photos: North Pavers' own Google, Facebook &amp; Instagram posts</span></div></footer>
<div class="mbar" id="mbar"><a class="btn btn-solid" href="./#estimate">Free Estimate</a><a class="btn btn-line" href="tel:{TEL}">Call</a></div>
<div class="demo" id="demo"><span>Design preview by RGWebD</span><button type="button" aria-label="Dismiss preview note">×</button></div>
<script src="assets/site.js" defer></script></body></html>'''

def stars(r, cls="stars"):
    pct = r/5*100
    return f'<span class="{cls}" role="img" aria-label="{r} out of 5 stars"><span class="st-bg">★★★★★</span><span class="st-fg" style="width:{pct:.0f}%">★★★★★</span></span>'

def svc_index():
    return "".join(f'<li><a href="services.html#{s[0]}"><span class="ix-n">{i:02d}</span><span class="ix-t">{s[1]}</span><span class="ix-d">{s[2]}</span></a></li>' for i,s in enumerate(SERVICES,1))

def process_steps():
    return "".join(f'<li class="ps" data-i="{k}"><span class="ps-n">{n}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for k,(n,t,d) in enumerate(PROCESS))

def estimate_form():
    opts = "".join(f'<option>{s[1]}</option>' for s in SERVICES) + '<option>Commercial / builder project</option><option>Not sure yet</option>'
    return f'''<form class="eform" id="eform" novalidate>
<div class="f2"><label>Your name<input name="name" autocomplete="name" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel" required></label></div>
<div class="f2"><label>Project<select name="project">{opts}</select></label><label>Town<input name="town" placeholder="e.g. Gainesville"></label></div>
<label>Tell us about the space<textarea name="msg" rows="4" placeholder="Size, timing, photos you can send…"></textarea></label>
<button class="btn btn-solid" type="submit">Email my request</button>
<p class="fnote">Opens your email app with the details filled in, addressed to {EMAIL}. Nothing is sent until you press send.</p>
</form>'''

def home():
    h = head(f"{NAME} | Paver Patios, Pool Decks & Driveways in Gainesville, FL",
             "Paver pool decks, patios, driveways, walkways, fire pits and retaining walls in Gainesville and North Florida. Rated 4.9 on Google. Free estimates: (352) 318-4092.",
             "", preload=("assets/img/hero-storm-pool.webp","assets/img/hero-storm-pool-m.webp"))
    revs = "".join(f'<figure class="rv"><blockquote>“{E(t)}”</blockquote><figcaption>{E(n)} <span>· Google review · {w}</span></figcaption></figure>' for n,w,t in REVIEWS)
    body = f'''<body class="home">{header("home")}<main id="main">
<section class="hero" aria-labelledby="h1">
 <picture class="hero-ph"><source media="(max-width:700px)" srcset="assets/img/hero-storm-pool-m.webp"><img src="assets/img/hero-storm-pool.webp" alt="A grey paver pool deck with a channel drain and raised spa under a stormy Florida sky" width="1536" height="1014" fetchpriority="high"></picture>
 <div class="hero-in wrap">
  <h1 id="h1" class="eyebrow">Paver patios, pool decks &amp; driveways · Gainesville, Florida</h1>
  <p class="hero-t">Concrete visions,<br><em>solid realities.</em></p>
  <div class="hero-cta"><a class="btn btn-solid" href="#estimate">Request a Free Estimate</a><a class="btn btn-ghost" href="tel:{TEL}">Call {PHONE}</a></div>
  <p class="hero-meta"><a href="{GMAPS}" target="_blank" rel="noopener">{stars(RATING)} <b>{RATING}</b> on Google · {COUNT} reviews</a><span class="dot" aria-hidden="true">·</span><span class="status" data-status>Mon–Sat 7 AM – 5 PM</span></p>
 </div>
</section>

<section class="about sec" aria-labelledby="about-h">
 <div class="wrap about-in">
  <div class="about-tx rv-up">
   <p class="kicker">North Pavers Hardscaping</p>
   <h2 id="about-h" class="h2">Outdoor spaces, set one paver at a time.</h2>
   <p class="lead">We install and maintain pavers across Gainesville and North Florida: pool decks, patios, driveways and walkways for homeowners, commercial projects, and builders who subcontract their hardscape to us.</p>
   <p>Every project starts with a free consultation and quote, and every one is delivered on the timeline agreed in the contract.</p>
   <ul class="marks" aria-label="About the company">
    <li><b>{RATING} ★</b><span>Google, {COUNT} reviews</span></li>
    <li><b>Women-owned</b><span>as listed on Google</span></li>
    <li><b>Latino-owned</b><span>as listed on Google</span></li>
    <li><b>Residential</b><span>commercial &amp; builders</span></li>
   </ul>
  </div>
  <figure class="about-ph rv-up"><img src="assets/img/crew.webp" alt="Two North Pavers crew members in company shirts reviewing a freshly laid travertine-look patio" width="1000" height="1778" loading="lazy"><figcaption>The crew, on a finished patio.</figcaption></figure>
 </div>
</section>

<section class="lay" id="process" aria-labelledby="lay-h">
 <div class="lay-sticky">
  <div class="wrap lay-in">
   <div class="lay-tx">
    <p class="kicker">How a project comes together</p>
    <h2 id="lay-h" class="h2">Laid stone by stone.</h2>
    <ol class="steps">{process_steps()}</ol>
   </div>
   <div class="stage-wrap"><div class="stage" id="stage" role="img" aria-label="A finished paver pool deck behind a white farmhouse, assembled paver by paver as you scroll"><img class="stage-full" src="assets/img/farmhouse-pool.webp" alt="" width="1450" height="1536" loading="lazy"><div class="tiles" id="tiles" aria-hidden="true"></div><div class="sheen" aria-hidden="true"></div></div>
   <p class="stage-cap"><span id="stage-pct">Pool deck</span> · North Florida</p></div>
  </div>
 </div>
</section>

<section class="work sec" id="work" aria-labelledby="work-h">
 <div class="wrap">
  <div class="work-hd">
   <div><p class="kicker">The finished work</p><h2 id="work-h" class="h2">See it laid,<br>before you decide.</h2></div>
   <p class="work-lead">{len(GAL)} photos of real North Pavers projects across Gainesville and North Florida, straight from their own posts: pool decks, patios, driveways, walkways and fire pits.</p>
  </div>
  <div class="work-grid">{work_tiles()}</div>
  <div class="work-ft"><nav class="work-cats" aria-label="Gallery by service">{work_cats()}</nav><a class="btn btn-ghost" href="gallery.html">View all {len(GAL)} photos</a></div>
 </div>
</section>

<section class="svc sec" aria-labelledby="svc-h">
 <div class="wrap svc-in">
  <figure class="svc-ph rv-up"><img src="assets/img/herringbone-walk.webp" alt="A red brick herringbone walkway curving between planted beds" width="1000" height="1333" loading="lazy"></figure>
  <div class="svc-tx">
   <p class="kicker">Services</p>
   <h2 id="svc-h" class="h2">From the pool's edge to the front door.</h2>
   <ol class="ix">{svc_index()}</ol>
   <a class="btn btn-line" href="services.html">See every service in detail</a>
  </div>
 </div>
</section>

<section class="build sec" aria-labelledby="build-h">
 <div class="wrap build-in">
  <div class="build-tx rv-up">
   <p class="kicker">For builders &amp; commercial projects</p>
   <h2 id="build-h" class="h2">Your hardscape subcontractor.</h2>
   <p class="lead">Experts in paver installation for residential and commercial projects, North Pavers also subcontracts, delivering quality solutions for builders. One crew, one schedule, a finished surface ready for handover.</p>
   <a class="btn btn-line" href="#estimate">Talk to us about a project</a>
  </div>
  <figure class="build-ph rv-up"><img src="assets/img/newbuild-pool.webp" alt="New paver pool deck wrapping a freshly built pool at a new home" width="1000" height="1333" loading="lazy"></figure>
 </div>
</section>

<section class="reviews sec" id="reviews" aria-labelledby="rev-h">
 <div class="wrap">
  <p class="kicker center">What customers say</p>
  <h2 id="rev-h" class="h2 center">{stars(RATING,"stars big")}<span class="rv-score">{RATING} on Google</span></h2>
  <p class="center rv-count"><a href="{GMAPS}" target="_blank" rel="noopener">Based on {COUNT} Google reviews</a></p>
  <div class="rv-grid">{revs}</div>
 </div>
</section>

<section class="est" id="estimate" aria-labelledby="est-h">
 <div class="est-ph"><img src="assets/img/oak-walkway.webp" alt="A long grey paver walkway crossing a lawn toward a house under live oaks" width="1100" height="1467" loading="lazy"></div>
 <div class="est-tx">
  <p class="kicker">Free estimate &amp; consultation</p>
  <h2 id="est-h" class="h2">Let's walk your space.</h2>
  <p class="lead">Call, or send a few details and we'll set up a time to see the project and quote it, free.</p>
  <div class="est-call"><a class="btn btn-solid big" href="tel:{TEL}">Call {PHONE}</a><a class="btn btn-line" href="mailto:{EMAIL}">{EMAIL}</a></div>
  {estimate_form()}
  <div class="est-info"><div><h3 class="ft-h">Hours</h3><ul class="hours">{HOURS_ROWS}</ul></div><div><h3 class="ft-h">Where we work</h3><p>Based in {CITY}.<br>Serving Gainesville and North Florida.</p><p class="status" data-status></p></div></div>
 </div>
</section>
</main>'''
    return h + body + footer()

def services():
    ld = [{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":"Services","item":BASE+"services.html"}]}]
    h = head(f"Paver & Hardscape Services in Gainesville, FL | {SHORT}",
             "Pool decks, back patios, driveways, walkways, fire pits, retaining walls, outdoor kitchens, deck drains, concrete pavers, landscaping, pressure washing and sanding & sealing in Gainesville and North Florida.",
             "services.html", ld)
    chips = "".join(f'<a href="#{s[0]}">{s[1]}</a>' for s in SERVICES)
    rows = []
    for i,(slug,name,one,long,bul,img,alt) in enumerate(SERVICES,1):
        ph = f'<figure class="sv-ph"><img src="assets/img/{img}.webp" alt="{E(alt)}" loading="lazy"></figure>' if img else f'<div class="sv-ph sv-noph" aria-hidden="true"><span>{name}</span></div>'
        lis = "".join(f'<li>{b}</li>' for b in bul)
        rows.append(f'''<article class="sv rv-up" id="{slug}">{ph}<div class="sv-tx"><p class="sv-n">{i:02d}</p><h2 class="h3">{name}</h2><p class="sv-one">{one}</p><p>{long}</p><ul class="sv-b">{lis}</ul><p class="sv-lks"><a class="lk" href="./#estimate">Free estimate for {name.lower()} →</a>{f'<a class="lk" href="gallery.html#{SVC_CAT[slug]}">See {gcount(SVC_CAT[slug])} photos →</a>' if slug in SVC_CAT and gcount(SVC_CAT[slug]) else ''}</p></div></article>''')
    body = f'''<body class="inner">{header("services")}<main id="main">
<section class="phero"><img src="assets/img/farmhouse-pool.webp" alt="A light paver pool deck with stone pillars behind a white farmhouse" width="1450" height="1536" style="object-position:50% 62%"><div class="wrap phero-in"><nav class="crumbs" aria-label="Breadcrumb"><a href="./">Home</a> / <span>Services</span></nav><h1 class="h1">Hardscape services</h1><p class="lead">Twelve ways we shape outdoor space across Gainesville and North Florida, all quoted free.</p></div></section>
<nav class="chips wrap" aria-label="Jump to a service">{chips}</nav>
<div class="wrap svlist">{"".join(rows)}</div>
<section class="sec proc2"><div class="wrap"><p class="kicker center">Our working process</p><h2 class="h2 center">Four steps before the first paver.</h2><ol class="p4">{"".join(f'<li><span>{n}</span><h3>{t}</h3><p>{d}</p></li>' for n,t,d in PROCESS[:4])}</ol>
<div class="center"><a class="btn btn-solid" href="./#estimate">Request a Free Estimate</a> <a class="btn btn-line" href="tel:{TEL}">Call {PHONE}</a></div></div></section>
</main>'''
    return h + body + footer()

def gcount(c): return sum(1 for g in GAL if g["c"]==c)

def work_tiles():
    pick = ["001","002","003","004","005","007","008"]
    by = {g["k"]:g for g in GAL}
    out = []
    for n,k in enumerate(pick):
        g = by[k]
        out.append(f'<a class="wt wt{n+1} rv-up" href="gallery.html#{g["c"]}"><img src="assets/g/{k}-s.webp" alt="{E(g["a"])}" width="{g["tw"]}" height="{g["th"]}" loading="lazy" decoding="async"><span class="wt-c">{CATN[g["c"]]}</span></a>')
    return "".join(out)

def work_cats():
    return "".join(f'<a href="gallery.html#{c}">{n} <span>{gcount(c)}</span></a>' for c,n in CATS if gcount(c))

def gallery():
    ld = [{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":"Gallery","item":BASE+"gallery.html"}]},
          {"@context":"https://schema.org","@type":"ImageGallery","name":f"{NAME} project gallery","url":BASE+"gallery.html","description":f"{len(GAL)} photos of paver pool decks, patios, driveways, walkways, fire pits and walls installed by {NAME} in Gainesville and North Florida.","provider":{"@id":BASE+"#business"},
           "image":[{"@type":"ImageObject","contentUrl":BASE+f'assets/g/{g["k"]}.webp',"caption":g["a"]} for g in GAL[:12]]}]
    h = head(f"Project Gallery: Paver Pool Decks, Patios & Driveways | {SHORT}",
             f"{len(GAL)} photos of real paver projects by North Pavers Hardscaping in Gainesville and North Florida: pool decks, patios, driveways, walkways, fire pits and walls.",
             "gallery.html", ld)
    fil = f'<button type="button" class="gf" data-f="all" aria-pressed="true">All <span>{len(GAL)}</span></button>' + "".join(f'<button type="button" class="gf" data-f="{c}" aria-pressed="false">{n} <span>{gcount(c)}</span></button>' for c,n in CATS if gcount(c))
    items = []
    for i,g in enumerate(GAL):
        wide = " wide" if g["w"]/g["h"] > 1.25 else ""
        items.append(f'<li class="gi{wide}" data-c="{g["c"]}"><a href="assets/g/{g["k"]}.webp" data-cat="{CATN[g["c"]]}"><img src="assets/g/{g["k"]}-s.webp" alt="{E(g["a"])}" width="{g["tw"]}" height="{g["th"]}" loading="{"eager" if i<6 else "lazy"}" decoding="async"><span class="gi-c">{CATN[g["c"]]}</span></a></li>')
    G0 = GAL[0]
    body = (f'<body class="inner gal">{header("gallery")}<main id="main">\n'
     f'<section class="phero"><img src="assets/g/001.webp" alt="{E(G0["a"])}" width="{G0["w"]}" height="{G0["h"]}" style="object-position:50% 30%" fetchpriority="high"><div class="wrap phero-in"><nav class="crumbs" aria-label="Breadcrumb"><a href="./">Home</a> / <span>Gallery</span></nav><h1 class="h1">The work</h1><p class="lead">{len(GAL)} photos of finished North Pavers projects, from pool decks to front walks. Every photo is their own, from their Google, Facebook and Instagram posts.</p></div></section>\n'
     f'<div class="wrap gtools"><div class="gfil" role="group" aria-label="Filter photos by service">{fil}</div><p class="gcount" id="gcount" aria-live="polite">Showing all {len(GAL)} photos</p></div>\n'
     f'<div class="wrap"><ul class="ggrid" id="ggrid">{"".join(items)}</ul></div>\n'
     f'<section class="sec gcta"><div class="wrap center"><p class="kicker center">Like what you see?</p><h2 class="h2 center">Let&rsquo;s plan yours.</h2><p class="lead center">Free consultation and quote across Gainesville and North Florida.</p><p class="gcta-b"><a class="btn btn-solid big" href="./#estimate">Request a Free Estimate</a><a class="btn btn-line big" href="tel:{TEL}">Call {PHONE}</a></p></div></section>\n'
     '</main>\n'
     '<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer" hidden>'
     '<div class="lb-top"><p class="lb-n" id="lb-n"></p><button type="button" class="lb-x" id="lb-x" aria-label="Close viewer">&times;</button></div>'
     '<div class="lb-stage" id="lb-stage"><img id="lb-img" alt=""></div>'
     '<button type="button" class="lb-a lb-prev" id="lb-prev" aria-label="Previous photo">&lsaquo;</button><button type="button" class="lb-a lb-next" id="lb-next" aria-label="Next photo">&rsaquo;</button>'
     '<p class="lb-cap" id="lb-cap"></p></div>')
    return h + body + footer().replace('<script src="assets/site.js" defer></script>','<script src="assets/site.js" defer></script><script src="assets/gallery.js" defer></script>')

def notfound():
    h = head(f"Page not found | {SHORT}", "This page doesn't exist. Head back to North Pavers Hardscaping.", "404.html")
    h = h.replace('href="assets/', 'href="/northpavers-luxe/assets/')
    body = f'''<body class="inner nf">{header("")}<main id="main" class="nf-in wrap"><p class="kicker">404</p><h1 class="h1">This path isn't paved yet.</h1><p class="lead">The page you're looking for doesn't exist.</p><p><a class="btn btn-solid" href="/northpavers-luxe/">Back to home</a> <a class="btn btn-line" href="/northpavers-luxe/services.html">Services</a></p></main>'''
    f = footer().replace('src="assets/', 'src="/northpavers-luxe/assets/').replace('href="./', 'href="/northpavers-luxe/').replace('href="services.html', 'href="/northpavers-luxe/services.html').replace('href="gallery.html', 'href="/northpavers-luxe/gallery.html')
    b = body.replace('href="gallery.html','href="/northpavers-luxe/gallery.html').replace('href="./"','href="/northpavers-luxe/"').replace('href="./#','href="/northpavers-luxe/#').replace('href="services.html','href="/northpavers-luxe/services.html')
    return h + b + f

def write(p, s):
    open(os.path.join(OUT,p),"w").write(s)

if __name__ == "__main__":
    os.makedirs(OUT+"/assets", exist_ok=True)
    shutil.copy("src_assets/site.css", OUT+"/assets/site.css")
    shutil.copy("src_assets/site.js", OUT+"/assets/site.js")
    shutil.copy("src_assets/gallery.js", OUT+"/assets/gallery.js")
    open(OUT+"/assets/favicon.svg","w").write(FAV_SVG)
    write("index.html", home()); write("services.html", services()); write("404.html", notfound()); write("gallery.html", gallery())
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{BASE}</loc></url><url><loc>{BASE}services.html</loc></url><url><loc>{BASE}gallery.html</loc></url></urlset>\n')
    svc = "\n".join(f"- {s[1]}: {s[3]} ({BASE}services.html#{s[0]})" for s in SERVICES)
    write("llms.txt", f"""# {NAME}
> Paver installation and maintenance company in Gainesville, Florida, serving Gainesville and North Florida. Residential, commercial, and subcontracting for builders. Rated {RATING}/5 on Google ({COUNT} reviews). Identifies as women-owned and Latino-owned (Google listing).

- Phone: {PHONE} (also listed on their earlier site: {PHONE2})
- Email: {EMAIL}
- Hours: Monday–Saturday 7 AM–5 PM, Sunday closed (Google listing)
- Free estimates and consultations.
- Tagline: "Concrete Visions, Solid Realities"
- Social: {FB} | {IG} | {TT} | {YT}

## Services
{svc}

## Working process
""" + "\n".join(f"{i}. {t}: {d}" for i,(n,t,d) in enumerate(PROCESS[:4],1)) + f"""

## Pages
- Home: {BASE}
- Services: {BASE}services.html
- Gallery: {BASE}gallery.html ({len(GAL)} photos of their own finished projects; """ + ", ".join(f"{n}: {gcount(c)}" for c,n in CATS) + f""")

Design preview by RGWebD (unofficial demo).
""")
    write(".nojekyll","")
    print("built")
