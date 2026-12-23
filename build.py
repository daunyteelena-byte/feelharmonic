#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FeelHarmonic - puslapio generatorius
=====================================================================
Puslapio tekstai gyvena aplanke `turinys/` - po vieną JSON failą kiekvienai
kalbai (lt.json, en.json, it.json). Puslapio karkasas (HTML) aprašytas čia.

Paleidimas:

    python build.py

Perrašo tris failus:  index.html  (lietuviškas),  en/index.html,  it/index.html
ir atnaujina sitemap.xml.

TAISYKLE: index.html, en/index.html ir it/index.html RANKA neredaguojami -
juos perrašo šis skriptas. Teksta keisti turinys/*.json failuose, po to paleisti
skripta iš naujo.

JSON laukuose leidžiamas paprastas HTML (<em>, <b>, <span class="fill">...</span>),
todel tekstas neekranuojamas.
"""

import hashlib
import urllib.parse
import json
import pathlib
import datetime

ROOT = pathlib.Path(__file__).resolve().parent


def ver(rel):
    """Trumpas failo turinio parašas: ?v=... pasikeičia tik pakeitus failą,
    todėl naršyklė iškart pasiima naują CSS/JS, o ne seną iš podėlio."""
    return hashlib.sha1((ROOT / rel).read_bytes()).hexdigest()[:8]
CONTENT = ROOT / "turinys"

SITE = "https://www.feelharmonic.lt"
LANGS = ["lt", "en", "it"]
OUT = {"lt": ROOT / "index.html", "en": ROOT / "en" / "index.html", "it": ROOT / "it" / "index.html"}
HREF = {"lt": "/", "en": "/en/", "it": "/it/"}
BASE = {"lt": "", "en": "../", "it": "../"}
LOCALE = {"lt": "lt_LT", "en": "en_GB", "it": "it_IT"}
LANG_SHORT = {"lt": "LT", "en": "EN", "it": "IT"}
LANG_NAME = {"lt": "Lietuvių", "en": "English", "it": "Italiano"}

EMAIL = "info@feelharmonic.lt"
# įkūrėjos asmeninis adresas — poraštės rekvizituose
PERSONAL_EMAIL = "elena.daunyte@feelharmonic.lt"
# Mokėjimo už knygelę rekvizitai — įrašomi į „Įsigyti knygelę“ laiško šabloną
BANK_NAME = "VšĮ „FeelHarmonic“"
BANK_IBAN = "LT39 7189 9000 1170 0974"
FACEBOOK = "https://www.facebook.com/profile.php?id=100090960240169"
# Meta Pixel ID (iš Romo / Events Manager). Kol tuščias — jokio sekimo ir jokios
# slapukų juostos. Įrašius ID, Pixel įsijungia TIK lankytojui paspaudus „Sutinku“.
META_PIXEL = "2240779240156894"
FB_ICON = ('<svg class="fb-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 21v-7.5h2.6'
           'l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9'
           'v2.3H7.9v3h2.6V21z"/></svg>')

# Šūkis, kuriuo baigiasi kiekviena skiltis. Visomis kalbomis vienodas.
MOTTO = '<p class="motto reveal">Let it come!</p>'

MARK = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="mark" viewBox="0 0 100 100">
    <g class="mark">
<g class="beam"><polygon points="50.00,50.54 66.93,50.40 83.87,50.00 66.93,49.60 50.00,49.46"/>
<polygon points="50.14,50.52 69.67,44.96 89.12,39.15 69.45,44.19 49.86,49.48"/>
<polygon points="50.38,50.38 62.16,38.20 73.74,25.84 61.58,37.64 49.62,49.62"/>
<polygon points="50.47,50.25 60.04,31.97 69.38,13.56 59.33,31.59 49.53,49.75"/>
<polygon points="50.54,50.00 50.40,28.69 50.00,7.38 49.60,28.69 49.46,50.00"/>
<polygon points="50.38,49.62 37.91,37.34 25.26,25.26 37.34,37.91 49.62,50.38"/>
<polygon points="50.28,49.54 29.81,37.01 9.21,24.71 29.39,37.69 49.72,50.46"/>
<polygon points="50.15,49.49 33.02,44.55 15.81,39.87 32.79,45.32 49.85,50.51"/>
<polygon points="50.00,49.46 32.50,49.60 15.01,50.00 32.50,50.40 50.00,50.54"/>
<polygon points="49.88,49.48 34.50,53.17 19.18,57.11 34.68,53.95 50.12,50.52"/>
<polygon points="49.62,49.62 37.50,61.93 25.58,74.42 38.07,62.50 50.38,50.38"/>
<polygon points="49.53,49.75 42.54,63.18 35.78,76.74 43.25,63.56 50.47,50.25"/>
<polygon points="49.46,50.00 49.60,71.31 50.00,92.62 50.40,71.31 50.54,50.00"/>
<polygon points="49.62,50.38 61.53,62.10 73.63,73.63 62.10,61.53 50.38,49.62"/>
<polygon points="49.73,50.46 70.28,62.41 90.97,74.13 70.69,61.72 50.27,49.54"/></g>
<path class="tri" d="M50.02 30.04 L67.94 61.21 L32.06 61.21 Z"/>
<circle class="dot" cx="50" cy="50" r="4.71"/>
<circle class="dot" cx="39.93" cy="25.13" r="2.94"/>
<circle class="dot" cx="56.19" cy="72.74" r="2.62"/>
<circle class="dot" cx="78.96" cy="60.47" r="1.84"/>
<circle class="dot" cx="17.01" cy="42.92" r="1.46"/>
<circle class="dot" cx="76.00" cy="40.51" r="1.08"/>
<circle class="dot" cx="56.17" cy="27.82" r="0.58"/>
    </g>
  </symbol>
<symbol id="mark-sm" viewBox="0 0 100 100">
    <g class="mark-sm">
      <g class="ray">
        <polygon points="50.00,51.45 83.87,50.00 50.00,48.55"/>
        <polygon points="51.03,51.02 73.74,25.84 48.97,48.98"/>
        <polygon points="51.45,50.00 50.00,7.38 48.55,50.00"/>
        <polygon points="51.03,48.97 25.26,25.26 48.97,51.03"/>
        <polygon points="50.76,48.77 9.21,24.71 49.24,51.23"/>
        <polygon points="50.00,48.55 15.01,50.00 50.00,51.45"/>
        <polygon points="48.97,48.97 25.58,74.42 51.03,51.03"/>
        <polygon points="48.55,50.00 50.00,92.62 51.45,50.00"/>
        <polygon points="48.97,51.03 73.63,73.63 51.03,48.97"/>
        <polygon points="49.26,51.25 90.97,74.13 50.74,48.75"/>
      </g>
      <path class="tri" d="M50.02 30.04 L67.94 61.21 L32.06 61.21 Z"/>
      <circle class="dot" cx="50" cy="50" r="5.6"/>
      <circle class="dot" cx="39.93" cy="25.13" r="3.4"/>
      <circle class="dot" cx="56.19" cy="72.74" r="3.1"/>
    </g>
  </symbol>
</svg>"""


def attr(text):
    """Ekranuoja teksta HTML atributui."""
    return (str(text).replace("&", "&amp;").replace('"', "&quot;")
            .replace("<", "&lt;").replace(">", "&gt;"))


# Nuotraukų informacija išdidinimui (turinys/*.json -> "photos"); nustatoma page()
PHOTOS = {}
PHOTO_BY = ""
LANG = "lt"


def lbmeta(src):
    """Nuotraukos aprašas: renginys · vieta · fotografas · data."""
    i = PHOTOS.get(src, {})
    # data — eilutės gale
    parts = [i.get("event"), i.get("place")]
    if i.get("by"):
        parts.append("%s %s" % (PHOTO_BY, i["by"]))
    parts.append(i.get("date"))
    return " · ".join(x for x in parts if x)


def lbset(lang, i, start=0):
    """data-lb-set atributai renginio nuotraukų rinkiniui (turinys/renginiai.json -> "photos")."""
    urls = "|".join("%sassets/img/%s" % (BASE[lang], p) for p in i["photos"])
    # kiekvienai nuotraukai savas aprasas, jei jis yra "photos", kitaip - virselio
    metas = "|".join(lbmeta(p if p in PHOTOS else i["img"]) for p in i["photos"])
    return ' data-lb-set="%s" data-lb-set-meta="%s" data-lb-start="%d"' % (attr(urls), attr(metas), start)


def lbinfo(src):
    """data-lb atributai: paspaudus nuotrauką rodoma jos informacija.
    Jei nuotrauka priklauso įvykusio renginio rinkiniui ("photos"), atsidaro visas rinkinys
    (galerijoje main.js vis tiek vartoma galerija)."""
    past = [i for i in load_events()[1] if i.get("photos")]
    ev = next((i for i in past if src in i["photos"]), None) or next((i for i in past if i["img"] == src), None)
    sets = lbset(LANG, ev, ev["photos"].index(src) if src in ev["photos"] else 0) if ev else ""
    return '%s data-lb data-lb-meta="%s"' % (sets, attr(lbmeta(src)))


def photo(base, src, alt, cls="shot", cap=None, pos=None):
    # pos — neprivaloma object-position vertikalioms nuotraukoms (pvz. "50% 20%")
    style = ' style="object-position:%s"' % attr(pos) if pos else ""
    fig = ['<figure class="%s" data-photo>' % cls,
           '  <svg class="ph-empty" viewBox="0 0 100 100" aria-hidden="true"><use href="#mark"/></svg>',
           '  <img src="%sassets/img/%s" alt="%s"%s data-optional%s>' % (base, src, attr(alt), style, lbinfo(src))]
    if cap:
        fig.append('  <figcaption>%s</figcaption>' % cap)
    fig.append('</figure>')
    return "\n      ".join(fig)


def langmenu(lang, aria):
    """Antrastes kalbu pasirinkimas: mygtuke rodoma kalba, i kuria galima pereiti
    (lietuviskame ir italiskame puslapyje -- EN, angliskame -- LT); paspaudus -- kitos kalbos."""
    target = "lt" if lang == "en" else "en"
    out = ['<details class="lang-menu">',
           '  <summary aria-label="%s: %s">%s<svg viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4"/></svg></summary>'
           % (attr(aria), attr(LANG_NAME[lang]), LANG_SHORT[target]),
           '  <div class="lang-list" role="group" aria-label="%s">' % attr(aria)]
    for code in [target] + [c for c in LANGS if c not in (lang, target)]:
        out.append('    <a href="%s" hreflang="%s" lang="%s"><b>%s</b>%s</a>'
                   % (HREF[code], code, code, LANG_SHORT[code], LANG_NAME[code]))
    out.append("  </div>")
    out.append("</details>")
    return "\n    ".join(out)


def head(lang, c):
    b = BASE[lang]
    m = c["meta"]
    alts = "\n".join(
        '<link rel="alternate" hreflang="%s" href="%s%s">' % (code, SITE, HREF[code]) for code in LANGS)
    return """<!doctype html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>%(title)s</title>
<meta name="description" content="%(desc)s">

<link rel="canonical" href="%(site)s%(href)s">
%(alts)s
<link rel="alternate" hreflang="x-default" href="%(site)s/">
<meta property="og:url" content="%(site)s%(href)s">
<meta property="og:type" content="website">
<meta property="og:locale" content="%(locale)s">
<meta property="og:site_name" content="FeelHarmonic">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(ogdesc)s">
<meta property="og:image" content="%(site)s/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B3C41">

<script>document.documentElement.classList.add("js")</script>
<link rel="icon" href="%(b)sfavicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="%(b)sapple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:ital,wght@0,300;0,400;0,500;1,400&family=Lora:wght@400&family=Montserrat:wght@400&family=Playfair+Display:ital,wght@0,500;0,700;1,500&display=swap">
<link rel="stylesheet" href="%(b)sassets/css/style.css?v=%(cssv)s">
</head>
<body>
""" % {"lang": lang, "title": attr(m["title"]), "desc": attr(m["description"]),
       "ogdesc": attr(m["ogDescription"]), "site": SITE, "href": HREF[lang],
       "alts": alts, "locale": LOCALE[lang], "b": b, "cssv": ver("assets/css/style.css")}


def header(lang, c):
    nav = "\n      ".join('<a href="%s">%s</a>' % (i["href"], i["label"]) for i in shown(c["nav"]))
    mob = "\n  ".join('<a href="%s">%s</a>' % (i["href"], i["label"]) for i in shown(c["mobileNav"]))
    return """<a class="skip" href="#turinys">%(skip)s</a>

<!-- ženklo šablonas -->
%(mark)s

<header id="nav">
  <div class="in">
    <a class="brand" href="#top">
      <svg><use href="#mark"/></svg>
      <b>FeelHarmonic</b>
    </a>
    <nav class="main" aria-label="%(navaria)s">
      %(nav)s
      <a class="btn" href="#kontaktai">%(cta)s</a>
    </nav>
    %(langs)s
    <button class="burger" id="burger" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="%(menuaria)s">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>

<nav class="mobile-nav" id="mobile-nav" aria-label="%(mobaria)s">
  <a class="btn solid" href="#kontaktai">%(cta)s</a>
  %(mob)s
  <button class="menu-close" type="button">%(menuclose)s</button>
</nav>
""" % {"skip": c["skip"], "mark": MARK, "nav": nav, "mob": mob, "cta": c["navCta"],
       "navaria": attr(c["navAria"]), "mobaria": attr(c["menuAria"]),
       "menuaria": attr(c["menuBtnAria"]), "menuclose": c["menuClose"],
       "langs": langmenu(lang, c["langAria"])}


def hero(lang, c):
    h = c["hero"]
    facts = "\n        ".join("<span>%s</span>" % f for f in h["facts"])
    # „Vardas — vaidmuo · vaidmuo“: vardas atskiroje eilutėje, o taškas
    # lieka prie ankstesnio žodžio, kad eilutė neprasidėtų „·“
    # be vardo (FeelHarmonic kaip platforma) — tik veiklos sritys
    if " — " in h["roles"]:
        name, roles = h["roles"].split(" — ", 1)
        roles = ('<span class="tl-name">%s</span><span class="tl-roles">%s</span>'
                 % (name, roles.replace(" · ", "&nbsp;· ")))
    else:
        roles = '<span class="tl-roles">%s</span>' % h["roles"].replace(" · ", "&nbsp;· ")
    img = h.get("img", "elena.jpg")
    pos = ' style="object-position:%s"' % attr(h["imgPos"]) if h.get("imgPos") else ""
    return """
<main id="top">
<span id="turinys"></span>

<!-- ---------- HERO ---------- -->
<div class="hero">
  <svg class="halo" aria-hidden="true"><use href="#mark"/></svg>
  <div class="in">
    <div>
      <p class="tagline">%(roles)s</p>
      <h1>%(h1)s</h1>
      <p class="kicker">%(kicker)s</p>
      <p class="sub">%(sub)s</p>
      <div class="acts">
        <a class="btn solid" href="#kontaktai">%(cta1)s</a>
        <a class="btn" href="#programos">%(cta2)s</a>
      </div>
      <div class="hero-facts">
        %(facts)s
      </div>
    </div>

    <figure class="portrait" data-photo>
      <svg class="ph-empty" viewBox="0 0 100 100" aria-hidden="true"><use href="#mark"/></svg>
      <img src="%(b)sassets/img/%(img)s" alt="%(alt)s" width="1000" height="1000"%(pos)s data-optional%(lbhero)s>
      <figcaption>
        <b>%(pname)s</b>
        <span>%(role)s</span>
      </figcaption>
    </figure>
  </div>
</div>
""" % {"roles": roles, "h1": h["h1"], "kicker": h["kicker"], "sub": h["sub"], "cta1": h["ctaPrimary"], "cta2": h["ctaSecondary"],
       "facts": facts, "b": BASE[lang], "alt": attr(h["portraitAlt"]), "role": h["portraitRole"], "lbhero": lbinfo(img),
       "img": img, "pos": pos, "pname": h["portraitName"]}


def services(lang, c):
    s = c["services"]
    cards = []
    for it in s["items"]:
        tag = ' <span class="tag-new">%s</span>' % it["tag"] if it.get("tag") else ""
        cards.append("""<article class="card">
        %(fig)s
        <div class="tx">
          <h3>%(h3)s%(tag)s</h3>
          <p>%(p)s</p>
          <a class="more" href="%(href)s">%(more)s</a>
        </div>
      </article>""" % {"fig": photo(BASE[lang], it["img"], it["alt"]), "h3": it["h3"],
                       "tag": tag, "p": it["p"], "href": it["moreHref"], "more": it["more"]})
    # plati nuotrauka-juosta po įvadu (neprivaloma: "banner" su img, alt, cap)
    banner = ""
    if s.get("banner"):
        bn = s["banner"]
        banner = """
    <figure class="svc-banner reveal">
      <img src="%sassets/img/%s" alt="%s" width="1600" height="686"%s>
      <figcaption>%s%s</figcaption>
    </figure>
""" % (BASE[lang], bn["img"], attr(bn["alt"]), lbinfo(bn["img"]),
       ('<span class="svc-banner-tag">%s</span>' % bn["tag"]) if bn.get("tag") else "", bn["cap"])
    return """
<!-- ---------- PASLAUGOS ---------- -->
<section id="paslaugos" class="band-cream">
  <div class="in">
    <div class="head reveal">
      <p class="eyebrow">%(eyebrow)s</p>
      <h2>%(h2)s</h2>
      <p class="lede">%(lede)s</p>
    </div>
%(banner)s
    <div class="grid3 reveal" data-show="3" data-show-mobile="1" data-peek="mobile">
      %(cards)s
    </div>
    <button class="more-toggle" type="button" aria-expanded="false" hidden data-more="%(more)s" data-less="%(less)s">%(more)s</button>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": s["eyebrow"], "h2": s["h2"], "lede": s["lede"],
       "cards": "\n\n      ".join(cards), "motto": MOTTO, "banner": banner,
       "more": attr("%s (%d)" % (s["moreLabel"], len(s["items"]))), "less": attr(s["lessLabel"])}


def video_item(base, v):
    if "file" in v or "youtube" in v:
        # Visas aprašymas matomas iš karto, bet apačioje išblunka; mygtukas
        # „Skaityti daugiau“ jį išskleidžia (be JS tekstas rodomas visas).
        more = ""
        if v.get("more") or v.get("facts") or v.get("closing"):
            paras = "".join("\n            <p>%s</p>" % x for x in v.get("more", []))
            facts = "".join("\n              <dt>%s</dt><dd>%s</dd>" % (f["k"], f["v"])
                            for f in v.get("facts", []))
            more = """%s
            <dl>%s
            </dl>
            <p class="clip-closing">%s</p>""" % (paras, facts, v.get("closing", ""))
        toggle = ""
        if more:
            toggle = ('\n          <button class="clip-toggle" type="button" aria-expanded="false" hidden '
                      'data-more="%s" data-less="%s">%s</button>'
                      % (attr(v["moreLabel"]), attr(v["lessLabel"]), v["moreLabel"]))
        # "Įsigyti" — atidaro laišką su paruošta tema (kol nėra el. parduotuvės)
        # „Užsakyti renginį“ — veda į kontaktų formą ir iš anksto parenka temą
        buy = ""
        acts = []
        if v.get("bookLabel"):
            acts.append('<a class="btn solid" href="#kontaktai" data-book-option="%s" data-book-message="%s">%s</a>'
                        % (attr(v["bookOption"]), attr(v["bookMessage"]), v["bookLabel"]))
        if v.get("buyLabel"):
            # laiško šablonas: egzempliorių skaičius, vardas, adresas ir mokėjimo rekvizitai
            body = "\r\n".join(v.get("buyBody", [])).format(name=BANK_NAME, iban=BANK_IBAN)
            acts.append('<a class="btn" href="mailto:%s?subject=%s&amp;body=%s">%s</a>'
                        % (EMAIL, urllib.parse.quote(v["buySubject"]), urllib.parse.quote(body),
                           v["buyLabel"]))
        if acts:
            buy = '\n          <div class="clip-acts">\n            %s\n          </div>' % "\n            ".join(acts)
        if "youtube" in v:
            player = ('<div class="clip-yt"><iframe src="https://www.youtube-nocookie.com/embed/%s?rel=0" '
                      'title="%s" loading="lazy" allowfullscreen referrerpolicy="strict-origin-when-cross-origin" '
                      'allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share">'
                      '</iframe></div>' % (attr(v["youtube"]), attr(v["title"])))
        else:
            player = ('<video controls playsinline preload="none" poster="%s%s" aria-label="%s">\n'
                      '          <source src="%s%s" type="video/mp4">\n        </video>'
                      % (base, attr(v["poster"]), attr(v["title"]), base, attr(v["file"])))
        sub = '\n          <span class="clip-sub">%s</span>' % v["subtitle"] if v.get("subtitle") else ""
        lead = '\n          <span class="clip-lead">%s</span>' % v["lead"] if v.get("lead") else ""
        return """<figure class="clip">
        %(player)s
        <figcaption>
          <span class="clip-cat">%(cat)s</span>
          <b>%(title)s</b>%(sub)s%(lead)s
          <div class="clip-text">
            <p class="clip-note">%(note)s</p>%(more)s
          </div>%(toggle)s%(callout)s
          <span class="clip-meta">%(meta)s</span>%(buy)s
        </figcaption>
      </figure>""" % {"player": player, "cat": v["cat"], "title": attr(v["title"]), "note": v["note"],
                      "sub": sub, "lead": lead, "more": more, "toggle": toggle,
                      "callout": ('\n          <p class="clip-callout">%s</p>' % v["callout"]) if v.get("callout") else "",
                      "meta": v.get("meta", ""),
                      "buy": buy}
    return ('<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/%s" '
            'title="%s" loading="lazy" allowfullscreen '
            'allow="accelerometer; clipboard-write; encrypted-media; picture-in-picture"></iframe></div>'
            % (attr(v["id"]), attr(v["title"])))


def media(lang, c):
    m = c["media"]
    # Kai JSON faile atsiranda "videos" sąrašas, vietoj tuščių vietų rodomi
    # tikri įrašai. Kol sąrašas tuščias arba jo nėra — rodomos vietos.
    # Įrašas su "id" — paprastas YouTube (16:9) be aprašymo; su "youtube" —
    # vertikalus YouTube Short'as, o su "file" — vaizdo failas iš assets/video/
    # (su viršeliu "poster"). Abu pastarieji rodomi su kategorija "cat", aprašymu "note",
    # data bei vieta "meta"). Neprivalomi: "subtitle", "lead", o "more",
    # "facts" ir "closing" rodomi išblunkantys, kol paspaudžiamas "moreLabel".
    videos = m.get("videos") or []
    if videos:
        slots = "\n      ".join(video_item(BASE[lang], v) for v in videos)
    else:
        slots = "\n      ".join(
            '<div class="slot-dark"><strong>%s</strong><span>%s</span></div>' % (s["t"], s["d"])
            for s in m["slots"])
    return """
<!-- ---------- ĮRAŠAI ---------- -->
<section id="irasai" class="band-teal">
  <div class="in">
    <div class="head reveal">
      <p class="eyebrow">%(eyebrow)s</p>
      <h2>%(h2)s</h2>
      <p class="lede">%(lede)s</p>
    </div>

    <a class="media-card reveal" href="https://www.lrt.lt/mediateka/irasas/2000197212/klipvid-2021-elena-daunyte-ryto-ugnis" target="_blank" rel="noopener">
      <span class="media-play" aria-hidden="true">
        <svg viewBox="0 0 20 20" fill="currentColor"><path d="M6.5 4.2v11.6L16 10 6.5 4.2Z"/></svg>
      </span>
      <span class="media-body">
        <span class="media-label">%(label)s</span>
        <b>Elena Daunytė — „Ryto ugnis“</b>
        <span class="media-note">%(note)s</span>
      </span>
      <span class="media-go" aria-hidden="true">
        <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h7v7M13 3 3.5 12.5"/></svg>
      </span>
    </a>

    <div class="video-slots reveal">
      <!-- ĮDĖTI: <div class="video"><iframe src="https://www.youtube.com/embed/VIDEO_ID" ...></iframe></div> -->
      %(slots)s
    </div>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": m["eyebrow"], "h2": m["h2"], "lede": m["lede"],
       "label": m["cardLabel"], "note": m["cardNote"], "slots": slots, "motto": MOTTO}


def who(lang, c):
    items = "\n      ".join(
        """<div class="who">
        <span class="n">%s</span>
        <h3>%s</h3>
        <p>%s</p>
      </div>""" % (i["n"], i["h3"], i["p"]) for i in c["who"]["items"])
    return """
<!-- ---------- KAM SKIRTA ---------- -->
<section id="kam">
  <div class="in">
    <div class="who-grid reveal" data-show="3" data-show-mobile="2" data-peek="mobile">
      %s
    </div>
    <button class="more-toggle" type="button" aria-expanded="false" hidden data-more="%s" data-less="%s">%s</button>

    %s
  </div>
</section>
""" % (items, attr("%s (%d)" % (c["who"]["moreLabel"], len(c["who"]["items"]))), attr(c["who"]["lessLabel"]),
       "%s (%d)" % (c["who"]["moreLabel"], len(c["who"]["items"])), MOTTO)


def edu(lang, c):
    e = c["edu"]
    arts = []
    for a in e["items"]:
        facts = "\n          ".join(
            '<li><b>%s</b><span>%s</span></li>' % (f["k"], f["v"]) for f in a["facts"])
        arts.append("""<article>
        <h3>%(h3)s</h3>
        <p>%(p)s</p>
        <ul class="facts">
          %(facts)s
        </ul>
      </article>""" % {"h3": a["h3"], "p": a["p"], "facts": facts})
    notes = "\n    ".join('<p class="after-note reveal">%s</p>' % n for n in e["notes"])
    return """
<!-- ---------- EDUKACIJOS ---------- -->
<section id="edukacijos" class="band-cream">
  <div class="in">
    <div class="head reveal">
      <p class="eyebrow">%(eyebrow)s</p>
      <h2>%(h2)s</h2>
      <p class="lede">%(lede)s</p>
    </div>

    <div class="edu reveal" data-show="2" data-show-mobile="1" data-peek="mobile">
      %(arts)s
    </div>
    <button class="more-toggle" type="button" aria-expanded="false" hidden data-more="%(more)s" data-less="%(less)s">%(more)s</button>

    %(notes)s

    %(motto)s
  </div>
</section>
""" % {"eyebrow": e["eyebrow"], "h2": e["h2"], "lede": e["lede"],
       "arts": "\n\n      ".join(arts), "more": attr("%s (%d)" % (e["moreLabel"], len(e["items"]))), "less": attr(e["lessLabel"]), "notes": notes, "motto": MOTTO}


def programs(lang, c):
    p = c["programs"]
    arts = []
    for a in p["items"]:
        tag = ' <span class="tag-new">%s</span>' % a["tag"] if a.get("tag") else ""
        specs = "\n          ".join(
            '<div><span class="k">%s</span><span class="v">%s</span></div>' % (s["k"], s["v"])
            for s in a["specs"])
        arts.append("""<article class="prog">
        <div>
          <h3>%(h3)s%(tag)s</h3>
          <p>%(p)s</p>
        </div>
        <div class="prog-specs">
          %(specs)s
        </div>
      </article>""" % {"h3": a["h3"], "tag": tag, "p": a["p"], "specs": specs})
    return """
<!-- ---------- PROGRAMOS ---------- -->
<section id="programos">
  <div class="in">
    <div class="head reveal">
      <p class="eyebrow">%(eyebrow)s</p>
      <h2>%(h2)s</h2>
      <p class="lede">%(lede)s</p>
    </div>

    <div class="programs reveal" data-show="3" data-show-mobile="1" data-peek="all">
      %(arts)s
    </div>
    <button class="more-toggle" type="button" aria-expanded="false" hidden data-more="%(more)s" data-less="%(less)s">%(more)s</button>

    <p class="after-note reveal">%(note)s</p>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": p["eyebrow"], "h2": p["h2"], "lede": p["lede"],
       "arts": "\n\n      ".join(arts), "note": p["note"], "motto": MOTTO,
       "more": attr("%s (%d)" % (p["moreLabel"], len(p["items"]))), "less": attr(p["lessLabel"])}


def growth(lang, c):
    g = c["growth"]
    paras = "\n      ".join("<p>%s</p>" % x for x in g["paras"])
    steps = "\n      ".join(
        """<li>
        <span class="n">%02d</span>
        <b>%s</b>
        <span>%s</span>
      </li>""" % (i + 1, s["k"], s["v"]) for i, s in enumerate(g["steps"]))
    return """
<!-- ---------- ASMENINIS AUGIMAS: ŽMOGUS — INSTRUMENTAS ---------- -->
<section id="augimas" class="band-teal">
  <div class="in">
    <div class="head reveal">
      <p class="eyebrow">%(eyebrow)s</p>
      <h2>%(h2)s</h2>
      <p class="lede">%(lede)s</p>
    </div>

    <div class="fold">
    <div class="manifest reveal">
      %(paras)s
    </div>

    <p class="path-intro reveal">%(intro)s</p>
    <ol class="path reveal">
      %(steps)s
    </ol>

    <p class="manifest-close reveal">%(closing)s</p>
    </div>
    <button class="clip-toggle" type="button" aria-expanded="false" hidden data-more="%(more)s" data-less="%(less)s">%(more)s</button>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": g["eyebrow"], "h2": g["h2"], "lede": g["lede"], "paras": paras,
       "intro": g["pathIntro"], "steps": steps, "closing": g["closing"], "motto": MOTTO,
       "more": attr(g["moreLabel"]), "less": attr(g["lessLabel"])}


def art_exchange(lang, c):
    a = c["artExchange"]
    tag = ' <span class="tag-new">%s</span>' % a["tag"] if a.get("tag") else ""
    paras = "\n        ".join("<p>%s</p>" % x for x in a["paras"])
    iv = a["interview"]
    return """
<!-- ---------- MENAIS MAINAIS ---------- -->
<section id="menais-mainais" class="band-cream">
  <div class="in">
    <div class="head reveal">
      <p class="eyebrow">%(eyebrow)s</p>
      <h2>%(h2)s%(tag)s</h2>
      <p class="lede">%(lede)s</p>
    </div>

    <div class="two exchange reveal">
      <div>
        <div class="fold ex-fold">
        %(paras)s
        <p class="accent">%(accent)s</p>
        </div>
        <button class="clip-toggle" type="button" aria-expanded="false" hidden data-more="%(more)s" data-less="%(less)s">%(more)s</button>
        <a class="btn dark" href="#kontaktai">%(cta)s</a>
      </div>

      <div class="ex-side">
      %(photo)s
      <a class="media-card light" href="%(url)s" target="_blank" rel="noopener">
        <span class="media-play" aria-hidden="true">
          <svg viewBox="0 0 20 20" fill="currentColor"><path d="M4 11.6C4 8 6 5.6 9 4.5l.7 1.4C8 6.7 7.1 8 7 9.4h2.6V16H4v-4.4Zm7.4 0c0-3.6 2-6 5-7.1l.7 1.4c-1.7.8-2.6 2.1-2.7 3.5H17V16h-5.6v-4.4Z"/></svg>
        </span>
        <span class="media-body">
          <span class="media-label">%(ivlabel)s</span>
          <b>%(ivtitle)s</b>
          <span class="media-note">%(ivnote)s</span>
        </span>
        <span class="media-go" aria-hidden="true">
          <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h7v7M13 3 3.5 12.5"/></svg>
        </span>
      </a>
      </div>
    </div>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": a["eyebrow"], "h2": a["h2"], "tag": tag, "lede": a["lede"],
       "photo": photo(BASE[lang], a["img"], a["imgAlt"], cls="shot ex-photo", pos=a.get("imgPos")) if a.get("img") else "",
       "paras": paras, "accent": a["accent"], "cta": a["cta"], "url": attr(iv["url"]),
       "ivlabel": iv["label"], "ivtitle": iv["title"], "ivnote": iv["note"], "motto": MOTTO,
       "more": attr(a["moreLabel"]), "less": attr(a["lessLabel"])}


def studio(lang, c):
    s = c["studio"]
    pts = "\n          ".join("<li>%s</li>" % x for x in s["points"])
    return """
<!-- ---------- STUDIJA ---------- -->
<section id="studija" class="band-teal">
  <div class="in">
    <div class="two studio reveal">
      <div>
        <p class="eyebrow">%(eyebrow)s</p>
        <h2>%(h2)s</h2>
        <p class="lede">%(lede)s</p>
        <ul class="creds">
          %(pts)s
        </ul>
        <a class="btn" href="#kontaktai">%(cta)s</a>
      </div>
      <div class="about-photo" data-photo>
        <svg class="ph-empty" viewBox="0 0 100 100" aria-hidden="true"><use href="#mark"/></svg>
        <img src="%(b)sassets/img/studija.jpg" alt="%(alt)s" data-optional>
      </div>
    </div>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": s["eyebrow"], "h2": s["h2"], "lede": s["lede"], "pts": pts,
       "cta": s["cta"], "b": BASE[lang], "alt": attr(s["alt"]), "motto": MOTTO}


# ---------- RENGINIAI: turinys/renginiai.json ----------
# Būsimi rodomi „Artėjantys renginiai“ juostoje po pirmu ekranu; praėję (data
# ankstesnė nei šiandien Vilniuje) automatiškai persikelia į „Įvykę renginiai“.
# GitHub kasnakt perkuria puslapius (build.yml, schedule), tad perkėlimas vyksta pats.
def events_today():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo("Europe/Vilnius")).date()
    except Exception:
        return datetime.date.today()


def load_events():
    f = CONTENT / "renginiai.json"
    if not f.exists():
        return [], []
    items = json.loads(f.read_text(encoding="utf-8")).get("items", [])
    today = events_today()
    up = sorted((i for i in items if datetime.date.fromisoformat(i["date"]) >= today), key=lambda i: i["date"])
    past = sorted((i for i in items if datetime.date.fromisoformat(i["date"]) < today), key=lambda i: i["date"], reverse=True)
    return up, past


def ev_date(e, i):
    d = datetime.date.fromisoformat(i["date"])
    txt = e["dateFmt"].format(y=d.year, m=e["months"][d.month - 1], d=d.day)
    if i.get("time"):
        txt += ", %s%s" % (e.get("at", ""), i["time"])
    return txt


def extras(i, lang, cls):
    """Papildomos nuorodos (straipsniai, interviu): "extra" gali būti vienas įrašas arba sąrašas."""
    ex = i.get("extra") or []
    if isinstance(ex, dict):
        ex = [ex]
    return "".join('\n          <a class="%s" href="%s" target="_blank" rel="noopener">%s</a>'
                   % (cls, attr(x["url"]), x["label"][lang]) for x in ex)


def upcoming(lang, c):
    up, _ = load_events()
    if not up:
        return ""
    e = c["events"]
    cards = []
    for i in up:
        d = datetime.date.fromisoformat(i["date"])
        if i.get("link"):
            act = '<a class="btn solid ev-buy" href="%s" target="_blank" rel="noopener">%s</a>' % (
                attr(i["link"]), (i.get("linkLabel") or {}).get(lang) or e["link"])
        else:
            act = '<a class="btn" href="#kontaktai">%s</a>' % e["ask"]
        act += extras(i, lang, "more ev-extra")
        place = i["place"][lang]
        # renginio plakatas: kompiuteryje tarp datos ir teksto, telefone virš teksto; paspaudus padidėja
        fig = photo(BASE[lang], i["img"], i["title"][lang], cls="shot ev-poster", pos=i.get("imgPos")) if i.get("img") else ""
        cards.append("""<article class="ev-up%(hasimg)s">
        <div class="ev-day"><b>%(day)s</b><span>%(mon)s</span></div>
        %(fig)s
        <div class="ev-tx">
          <h3>%(title)s</h3>%(motto)s
          <p class="ev-meta">%(when)s%(place)s</p>
          <p>%(desc)s</p>
          %(act)s
        </div>
      </article>""" % {"day": d.day, "mon": e["months"][d.month - 1], "title": i["title"][lang],
                       "fig": fig, "hasimg": " has-img" if fig else "",
                       "when": ev_date(e, i), "place": (" · " + place) if place else "",
                       "motto": ('\n          <p class="ev-motto">%s</p>' % i["motto"]) if i.get("motto") else "",
                       "desc": i["desc"][lang], "act": act})
    return """
<!-- ---------- ARTĖJANTYS RENGINIAI ---------- -->
<section id="renginiai" class="band-cream ev-band">
  <div class="in">
    <div class="head reveal">
      <p class="eyebrow">%(eyebrow)s</p>
      <h2>%(h2)s</h2>
    </div>
    <div class="ev-list reveal">
      %(cards)s
    </div>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": e["upEyebrow"], "h2": e["upH2"], "cards": "\n      ".join(cards), "motto": MOTTO}


def past_events(lang, c):
    _, past = load_events()
    if not past:
        return ""
    e = c["events"]
    cards = []
    for i in past:
        place = i["place"][lang]
        video = ('\n          <a class="more" href="https://www.youtube.com/watch?v=%s" target="_blank" rel="noopener">%s</a>'
                 % (attr(i["youtube"]), e["video"])) if i.get("youtube") else ""
        fig = photo(BASE[lang], i["img"], i["title"][lang], pos=i.get("imgPos"))
        if i.get("photos"):
            # daugiau renginio nuotrauku: paspaudus korteles nuotrauka ar nuoroda jas galima vartyti
            more_btn = ('\n          <button class="more ev-more" type="button" data-lb-open>%s (%d)</button>'
                        % (e["morePhotos"], len(i["photos"])))
        else:
            more_btn = ""
        cards.append("""<article class="card ev-past">
        %(fig)s
        <div class="tx">
          <p class="ev-meta">%(when)s%(place)s</p>
          <h3>%(title)s</h3>
          <p>%(desc)s</p>%(video)s%(extra)s%(more)s
        </div>
      </article>""" % {"fig": fig, "more": more_btn, "when": ev_date(e, i),
                       "place": (" · " + place) if place else "", "title": i["title"][lang],
                       "desc": i["desc"][lang], "video": video,
                       "extra": extras(i, lang, "more")})
    return """
<!-- ---------- ĮVYKĘ RENGINIAI ---------- -->
<section id="archyvas" class="band-cream">
  <div class="in">
    <div class="head reveal">
      <p class="eyebrow">%(eyebrow)s</p>
      <h2>%(h2)s</h2>
      <p class="lede">%(lede)s</p>
    </div>
    <div class="grid3 reveal" data-show="3" data-show-mobile="2" data-peek="mobile">
      %(cards)s
    </div>
    <button class="more-toggle" type="button" aria-expanded="false" hidden data-more="%(more)s" data-less="%(less)s">%(more)s</button>

    %(motto)s
  </div>
</section>
""" % {"motto": MOTTO, "eyebrow": e["pastEyebrow"], "h2": e["pastH2"], "lede": e["pastLede"],
       "cards": "\n\n      ".join(cards),
       "more": attr("%s (%d)" % (e["moreLabel"], len(past))), "less": attr(e["lessLabel"])}


def gallery(lang, c):
    g = c["gallery"]
    figs = "\n      ".join(photo(BASE[lang], i["img"], i["alt"], cap=i["cap"], pos=i.get("pos")) for i in g["items"])
    return """
<!-- ---------- GALERIJA ---------- -->
<section id="galerija" class="band-cream">
  <div class="in">
    <div class="head reveal">
      <p class="eyebrow">%(eyebrow)s</p>
      <h2>%(h2)s</h2>
      <p class="lede">%(lede)s</p>
    </div>

    <div class="gallery reveal" data-lb-close="%(lbclose)s" data-lb-prev="%(lbprev)s" data-lb-next="%(lbnext)s">
      %(figs)s
    </div>
    <button class="gal-toggle" type="button" aria-expanded="false" hidden data-more="%(galmore)s" data-less="%(galless)s">%(galmore)s</button>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": g["eyebrow"], "h2": g["h2"], "lede": g["lede"], "figs": figs, "motto": MOTTO, "galmore": attr("%s (%d)" % (g["moreLabel"], len(g["items"]))), "galless": attr(g["lessLabel"]), "lbclose": attr(g["lightbox"]["close"]), "lbprev": attr(g["lightbox"]["prev"]), "lbnext": attr(g["lightbox"]["next"])}


def interview_card(iv):
    """Interviu kortelė (naudojama „Menais mainais“ ir „Apie“ skiltyse)."""
    return """<a class="media-card light" href="%(url)s" target="_blank" rel="noopener">
        <span class="media-play" aria-hidden="true">
          <svg viewBox="0 0 20 20" fill="currentColor"><path d="M4 11.6C4 8 6 5.6 9 4.5l.7 1.4C8 6.7 7.1 8 7 9.4h2.6V16H4v-4.4Zm7.4 0c0-3.6 2-6 5-7.1l.7 1.4c-1.7.8-2.6 2.1-2.7 3.5H17V16h-5.6v-4.4Z"/></svg>
        </span>
        <span class="media-body">
          <span class="media-label">%(label)s</span>
          <b>%(title)s</b>
          <span class="media-note">%(note)s</span>
        </span>
        <span class="media-go" aria-hidden="true">
          <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h7v7M13 3 3.5 12.5"/></svg>
        </span>
      </a>""" % {"url": attr(iv["url"]), "label": iv["label"], "title": iv["title"], "note": iv["note"]}


def about(lang, c):
    a = c["about"]
    paras = "\n        ".join("<p>%s</p>" % x for x in a["paras"])
    # likusi biografija — išblunkanti, išskleidžiama (kaip „33 įkvėpimai“)
    more = ""
    if a.get("more"):
        # nuotrauka (pvz. Prezidentės padėka) — po pastraipos, kurioje minimos padėkos
        ps = ["<p>%s</p>" % x for x in a["more"]]
        f = a.get("figure")
        if f:
            at = next((n for n, x in enumerate(a["more"]) if "Grybausk" in x), len(ps) - 1)
            ps.insert(at + 1, photo(BASE[lang], f["img"], f["alt"], cls="shot bio-photo", cap=f["cap"]))
        bio = "\n          ".join(ps)
        more = ('<div class="clip-text bio-more">\n          %s\n          <blockquote class="bio-quote">%s<cite>Elena Daunytė</cite></blockquote>\n        </div>\n'
                '        <button class="clip-toggle" type="button" aria-expanded="false" hidden data-more="%s" data-less="%s">%s</button>'
                % (bio, a.get("quote", ""),
                   attr(a["moreLabel"]), attr(a["lessLabel"]), a["moreLabel"]))
    creds = "\n          ".join("<li>%s</li>" % x for x in a["creds"])
    # pirmiausia apie FeelHarmonic kaip įstaigą, po to — įkūrėjos kortelė
    org = "\n        ".join("<p>%s</p>" % x for x in a["org"])
    return """
<!-- ---------- APIE ---------- -->
<section id="apie">
  <div class="in">
    <div class="two about reveal">
      <div>
        <p class="eyebrow">%(eyebrow)s</p>
        <h2>%(h2)s</h2>
        %(org)s
        <p>%(last)s</p>

        <h3 class="about-founder">%(fh)s</h3>
        %(paras)s
        %(more)s
        <p class="about-link"><a href="https://elenadaunyte.com/" target="_blank" rel="noopener">%(flink)s</a></p>
        <a class="btn dark" href="#kontaktai">%(cta)s</a>
      </div>

      <div class="about-side">
      <div class="about-photo" data-photo>
        <svg class="ph-empty" viewBox="0 0 100 100" aria-hidden="true"><use href="#mark"/></svg>
        <img src="%(b)sassets/img/apie.jpg" alt="%(alt)s" data-optional%(lbapie)s>
      </div>
      %(interview)s
      </div>
    </div>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": a["eyebrow"], "h2": a["h2"], "paras": paras, "more": more, "creds": creds,
       "last": a["closing"], "cta": a["cta"], "org": org, "fh": a["founderH3"], "flink": a["founderLink"], "b": BASE[lang], "alt": attr(a["alt"]), "lbapie": lbinfo("apie.jpg"),
       "interview": interview_card(c["artExchange"]["interview"]),
       "motto": MOTTO}


def quotes(lang, c):
    q = c["quotes"]
    slots = "\n      ".join(
        '<div class="slot"><strong>%s</strong><span>%s</span></div>' % (s["t"], s["d"])
        for s in q["slots"])
    return """
<!-- ---------- ATSILIEPIMAI ---------- -->
<section id="atsiliepimai" class="band-cream">
  <div class="in">
    <div class="head reveal">
      <p class="eyebrow">%(eyebrow)s</p>
      <h2>%(h2)s</h2>
      <p class="lede">%(lede)s</p>
    </div>
    <div class="quotes reveal">
      %(slots)s
    </div>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": q["eyebrow"], "h2": q["h2"], "lede": q["lede"], "slots": slots, "motto": MOTTO}


def faq(lang, c):
    f = c["faq"]
    items = "\n      ".join(
        """<details>
        <summary>%s</summary>
        <div class="ans">%s</div>
      </details>""" % (i["q"], i["a"]) for i in f["items"])
    return """
<!-- ---------- DUK ---------- -->
<section id="duk">
  <div class="in">
    <div class="head reveal">
      <p class="eyebrow">%(eyebrow)s</p>
      <h2>%(h2)s</h2>
    </div>
    <div class="faq reveal" data-show="4" data-show-mobile="3" data-peek="all">
      %(items)s
    </div>
    <button class="more-toggle" type="button" aria-expanded="false" hidden data-more="%(more)s" data-less="%(less)s">%(more)s</button>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": f["eyebrow"], "h2": f["h2"], "items": items, "motto": MOTTO,
       "more": attr("%s (%d)" % (f["moreLabel"], len(f["items"]))), "less": attr(f["lessLabel"])}


def patreon(lang, c):
    p = c["patreon"]
    # Kol "url" tuščias, rodoma pažymėta vieta su užrašu „netrukus“.
    # Įrašius Patreon nuorodą, vietoj jos atsiranda mygtukas.
    if p.get("url"):
        action = ('<a class="btn dark" href="%s" target="_blank" rel="noopener">%s</a>'
                  % (attr(p["url"]), p["btn"]))
    else:
        action = '<div class="slot"><strong>%s</strong><span>%s</span></div>' % (
            p["soonTitle"], p["soonText"])
    return """
<!-- ---------- PARAMA (PATREON) ---------- -->
<section id="parama" class="band-cream">
  <div class="in">
    <div class="two patreon reveal">
      <div>
        <p class="eyebrow">%(eyebrow)s</p>
        <h2>%(h2)s</h2>
        <p class="lede">%(lede)s</p>
      </div>
      <div class="patreon-box">
        %(action)s
      </div>
    </div>

    %(motto)s
  </div>
</section>
""" % {"eyebrow": p["eyebrow"], "h2": p["h2"], "lede": p["lede"], "action": action,
       "motto": MOTTO}


def cta(lang, c):
    x = c["cta"]
    return """
<!-- ---------- CTA ---------- -->
<section class="band-teal cta">
  <div class="in">
    <h2>%s</h2>
    <p class="lede">%s</p>
    <a class="btn solid" href="#kontaktai">%s</a>

    %s
  </div>
</section>
""" % (x["h2"], x["lede"], x["btn"], MOTTO)


def contact(lang, c):
    k = c["contact"]
    f = k["fields"]
    opts = "\n              ".join("<option>%s</option>" % o for o in k["options"])
    direct = []
    for d in k["direct"]:
        if d["type"] == "tel":
            v = '<a href="tel:+37067004184">+370 670 04184</a>'
        elif d["type"] == "email":
            v = '<a data-email href="mailto:%s">%s</a>' % (EMAIL, EMAIL)
        elif d["type"] == "facebook":
            v = ('<a class="fb-link" href="%s" target="_blank" rel="noopener">%sFeelHarmonic</a>'
                 % (FACEBOOK, FB_ICON))
        else:
            v = d["v"]
        direct.append("<dt>%s</dt>\n        <dd>%s</dd>" % (d["k"], v))
    js = c["js"]
    data = " ".join('data-%s="%s"' % (key, attr(val)) for key, val in js.items())
    return """
<!-- ---------- KONTAKTAI ---------- -->
<section id="kontaktai">
  <div class="in">
    <div class="head reveal">
      <h2>%(h2)s</h2>
    </div>

    <div class="two reveal">
      <form id="uzklausa" novalidate %(data)s>
        <div class="row2">
          <div class="field"><label for="v">%(f_name)s</label><input id="v" name="vardas" type="text" autocomplete="name" required></div>
          <div class="field"><label for="i">%(f_org)s</label><input id="i" name="istaiga" type="text" autocomplete="organization"></div>
        </div>
        <div class="row2">
          <div class="field"><label for="e">%(f_mail)s</label><input id="e" name="pastas" type="email" autocomplete="email" required></div>
          <div class="field"><label for="t">%(f_tel)s</label><input id="t" name="telefonas" type="tel" autocomplete="tel"></div>
        </div>
        <div class="row2">
          <div class="field">
            <label for="k">%(f_type)s</label>
            <select id="k" name="tipas">
              %(opts)s
            </select>
          </div>
          <div class="field"><label for="d">%(f_date)s</label><input id="d" name="data" type="text" placeholder="%(p_date)s"></div>
        </div>
        <div class="field"><label for="z">%(f_msg)s</label><textarea id="z" name="zinute" placeholder="%(p_msg)s"></textarea></div>

        <input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">

        <button class="btn dark" type="submit">%(submit)s</button>
        <p class="form-msg" id="form-msg" role="status" aria-live="polite"></p>
      </form>

      <div class="direct-wrap" id="tiesiogiai">
        <p class="eyebrow">%(eyebrow)s</p>
        <dl class="direct">
        %(direct)s
        </dl>
      </div>
    </div>

    %(motto)s
  </div>
</section>
</main>
""" % {"eyebrow": k["eyebrow"], "h2": k["h2"], "data": data, "opts": opts, "motto": MOTTO,
       "f_name": f["name"], "f_org": f["org"], "f_mail": f["email"], "f_tel": f["phone"],
       "f_type": f["type"], "f_date": f["date"], "p_date": attr(f["datePlaceholder"]),
       "f_msg": f["message"], "p_msg": attr(f["messagePlaceholder"]),
       "submit": k["submit"], "direct": "\n        ".join(direct)}


def footer(lang, c):
    f = c["footer"]
    items = shown(f["pages"])
    # Parama — paslėpta kaip skiltis, bet jei Patreon nuoroda jau yra, poraštėje
    # rodoma kaip nuoroda tiesiai į Patreon
    url = c["patreon"].get("url")
    if "parama" in PASLEPTA and url:
        items = [dict(i, href=url) if i["href"] == "#parama" else i for i in f["pages"]
                 if i["href"].lstrip("#") not in PASLEPTA - {"parama"}]
    pages = "\n          ".join(
        '<li><a href="%s"%s>%s</a></li>'
        % (i["href"], "" if i["href"].startswith("#") else ' target="_blank" rel="noopener"', i["label"])
        for i in items)
    details = "\n          ".join("<li>%s</li>" % x for x in f["details"])
    return """
<!-- ---------- PORAŠTĖ ---------- -->
<footer>
  <div class="in">
    <div class="cols">
      <div>
        <div class="fbrand">
          <svg aria-hidden="true"><use href="#mark-sm"/></svg>
          <div><b>FeelHarmonic</b><span class="tg">Let it come!</span></div>
        </div>
        <p class="ftour">%(tour)s</p>
        <a class="fb-round" href="%(fb)s" target="_blank" rel="noopener" aria-label="%(fbaria)s" title="Facebook">%(fbicon)s</a>
      </div>
      <div>
        <h4>%(coldetails)s</h4>
        <ul>
          %(details)s
          <li><a href="mailto:%(pemail)s">%(pemail)s</a></li>
          <li><a href="tel:+37067004184">+370 670 04184</a></li>
        </ul>
      </div>
    </div>
    <div class="fbot">
      <span class="fcopy">&copy; <span id="year">%(year)s</span> FeelHarmonic<br>%(city)s</span>
      <details class="fcredit"><summary><i class="when-closed">%(creditlabel)s</i><i class="when-open">%(creditclose)s</i></summary><span>%(credit)s</span></details>
    </div>
  </div>
</footer>
""" % {"about": f["about"], "colpages": f["colPages"], "pages": pages,
       "coldetails": f["colDetails"], "pemail": PERSONAL_EMAIL, "credit": f["photoCredit"].split(": ", 1)[-1], "creditlabel": f["photoCreditLabel"], "creditclose": f["photoCreditClose"], "details": details, "city": f["city"], "email": EMAIL,
       "year": datetime.date.today().year,
       "fb": FACEBOOK, "tour": f["tour"], "fbaria": attr(f["facebookAria"]), "fbicon": FB_ICON}


def events_ld(lang):
    """Artėjantys renginiai Google paieškai (schema.org Event): data, vieta, registracija."""
    from zoneinfo import ZoneInfo
    out = []
    for i in load_events()[0]:
        start = datetime.datetime.fromisoformat("%sT%s" % (i["date"], i.get("time", "00:00")))
        # vieta "Pavadinimas, gatvė, miestas" -> schema.org Place
        parts = [p.strip() for p in i["place"][lang].split(",")]
        place = {"@type": "Place", "name": parts[0],
                 "address": {"@type": "PostalAddress", "addressCountry": "LT"}}
        if len(parts) > 2:
            place["address"]["streetAddress"] = ", ".join(parts[1:-1])
        if len(parts) > 1:
            place["address"]["addressLocality"] = parts[-1]
        ev = {
            "@type": "Event",
            "name": i["title"][lang],
            "description": i["desc"][lang],
            "inLanguage": lang,
            "image": SITE + "/assets/img/" + i["img"],
            "url": SITE + HREF[lang] + "#renginiai",
            "eventStatus": "https://schema.org/EventScheduled",
            "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
            "location": place,
            "performer": ({"@type": "PerformingGroup", "name": i["performer"]} if i.get("performer")
                          else {"@type": "Person", "name": "Elena Daunytė"}),
            "organizer": {"@type": "Organization", "name": "FeelHarmonic", "url": SITE + "/"},
        }
        if i.get("time"):
            ev["startDate"] = start.replace(tzinfo=ZoneInfo("Europe/Vilnius")).isoformat()
        else:
            ev["startDate"] = i["date"]
        if i.get("link"):
            # registracija / bilietai; "free": true -> nemokamas įėjimas
            ev["offers"] = {"@type": "Offer", "availability": "https://schema.org/InStock", "url": i["link"]}
            if i.get("free"):
                ev["offers"].update(price="0", priceCurrency="EUR")
            elif i.get("price") is not None:
                ev["offers"].update(price=str(i["price"]), priceCurrency="EUR")
        out.append(ev)
    return out


def jsonld(lang, c):
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person",
                "name": "Elena Daunytė",
                "jobTitle": c["schema"]["jobTitle"],
                "url": SITE + HREF[lang],
                "email": EMAIL,
                "telephone": "+370 670 04184",
                "worksFor": {"@type": "Organization", "name": "FeelHarmonic",
                             "legalName": "VšĮ „FeelHarmonic“",
                             "description": c["footer"]["tour"].split(" · ")[0],
                             "areaServed": ["Lithuania", "Europe"], "taxID": "308167659",
                             "address": {"@type": "PostalAddress", "addressLocality": "Vilnius", "addressCountry": "LT"},
                             "slogan": "Let it come!", "url": SITE + "/",
                             "sameAs": [FACEBOOK]},
                "knowsLanguage": ["lt", "en", "it"],
                "knowsAbout": c["schema"]["knowsAbout"],
            },
            {
                "@type": "FAQPage",
                "inLanguage": lang,
                "mainEntity": [
                    {"@type": "Question", "name": q["q"],
                     "acceptedAnswer": {"@type": "Answer", "text": q["a"]}}
                    for q in c["schema"]["faq"]
                ],
            },
        ] + events_ld(lang),
    }
    return ('\n<script type="application/ld+json">\n%s\n</script>\n'
            % json.dumps(data, ensure_ascii=False, indent=2))


# Laikinai paslėptos skiltys (pagal jų id). Kad grąžintumėte — ištrinkite id iš
# sąrašo ir paleiskite build.py; tekstai turinys/*.json lieka nepaliesti.
#   studija      — kol studija tik „Rengiama“
#   atsiliepimai — kol nėra tikrų atsiliepimų (dabar ten pastabos savininkei)
#   parama       — kol nėra Patreon puslapio; kai "patreon.url" užpildytas,
#                  poraštėje atsiranda nuoroda tiesiai į Patreon
PASLEPTA = {"studija", "atsiliepimai", "parama"}


def shown(items):
    """Meniu ir poraštės nuorodos be paslėptų skilčių.
    „Renginiai“ veda į artėjančius; jei jų nėra — į įvykusius; jei nėra nė vienų — nerodoma."""
    up, past = load_events()
    out = []
    for i in items:
        if i["href"].lstrip("#") in PASLEPTA:
            continue
        if i["href"] == "#renginiai" and not up:
            if not past:
                continue
            i = dict(i, href="#archyvas")
        out.append(i)
    return out


def page(lang, c):
    global PHOTOS, PHOTO_BY, LANG
    LANG = lang
    PHOTOS = c.get("photos", {})
    PHOTO_BY = c["gallery"]["lightbox"]["by"]
    return "".join([
        head(lang, c), header(lang, c), hero(lang, c), upcoming(lang, c), services(lang, c), media(lang, c),
        who(lang, c), edu(lang, c), programs(lang, c), growth(lang, c), art_exchange(lang, c),
        "" if "studija" in PASLEPTA else studio(lang, c),
        past_events(lang, c), gallery(lang, c), about(lang, c),
        "" if "atsiliepimai" in PASLEPTA else quotes(lang, c),
        faq(lang, c),
        "" if "parama" in PASLEPTA else patreon(lang, c),
        cta(lang, c), contact(lang, c),
        footer(lang, c), jsonld(lang, c),
        consent(lang, c),
        '\n<script src="%sassets/js/main.js?v=%s"></script>\n</body>\n</html>\n' % (BASE[lang], ver("assets/js/main.js")),
    ])


def consent(lang, c):
    """Slapukų sutikimo juosta + Meta Pixel ID. Nieko neišveda, kol META_PIXEL tuščias."""
    if not META_PIXEL:
        return ""
    k = c["consent"]
    return """
<div class="consent" id="consent" role="dialog" aria-live="polite" hidden>
  <p>%(text)s</p>
  <div class="consent-btns">
    <button type="button" class="btn" data-consent="no">%(decline)s</button>
    <button type="button" class="btn solid" data-consent="yes">%(accept)s</button>
  </div>
</div>
<button type="button" class="consent-open" data-consent-open>%(settings)s</button>
<script>window.FH_PIXEL = "%(id)s";</script>
""" % {"text": k["text"], "accept": k["accept"], "decline": k["decline"], "settings": k["settings"], "id": META_PIXEL}


def sitemap():
    today = datetime.date.today().isoformat()
    urls = []
    for lang in LANGS:
        links = "\n".join(
            '    <xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>' % (o, SITE, HREF[o])
            for o in LANGS)
        urls.append("""  <url>
    <loc>%s%s</loc>
%s
    <lastmod>%s</lastmod>
    <changefreq>monthly</changefreq>
    <priority>%s</priority>
  </url>""" % (SITE, HREF[lang], links, today, "1.0" if lang == "lt" else "0.8"))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
            '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(urls) + "\n</urlset>\n")


def main():
    changed = False
    for lang in LANGS:
        with open(CONTENT / ("%s.json" % lang), encoding="utf-8") as fh:
            c = json.load(fh)
        out = OUT[lang]
        out.parent.mkdir(parents=True, exist_ok=True)
        html = page(lang, c)
        if not out.exists() or out.read_text(encoding="utf-8") != html:
            changed = True
        out.write_text(html, encoding="utf-8")
        print("parasyta  %s" % out.relative_to(ROOT))
    # lastmod atnaujinamas tik kai pasikeitė puslapiai — kasnaktinis perkūrimas be pakeitimų nekuria commito
    if changed or not (ROOT / "sitemap.xml").exists():
        (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
        print("parasyta  sitemap.xml")


if __name__ == "__main__":
    main()
