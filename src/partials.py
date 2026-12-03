"""Parti comuni a tutte le pagine: head con SEO e consenso, navigazione, form di contatto, footer."""

import hashlib
from datetime import date
import json
from pathlib import Path

SITE = "Merkorn"
ROOT = Path(__file__).resolve().parent.parent


def asset(path):
    """Asset URL with a content hash, so browsers fetch the new file after every change."""
    digest = hashlib.sha1((ROOT / path).read_bytes()).hexdigest()[:10]
    return f"{path}?v={digest}"
EMAIL = "info@merkorn.com"
# Google Tag Manager container. It loads only after consent to statistics cookies (see assets/consent.js).
GTM_ID = "GTM-M62G6RPX"

# Consent Mode defaults (everything denied), then Tag Manager for visitors who already accepted.
# Visitors who accept later get it from consent.js through window.merkornGtm().
GTM_HEAD = """<!-- Google Tag Manager, solo con il consenso ai cookie statistici -->
<script>
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',functionality_storage:'granted',security_storage:'granted'});
gtag('set',{cookie_expires:15552000,allow_google_signals:false,allow_ad_personalization_signals:false});
window.merkornGtm=function(){if(window.merkornGtmOn)return;window.merkornGtmOn=true;
gtag('consent','update',{analytics_storage:'granted'});
(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','%s');};
if(/(?:^|;\\s*)mk_consent=[^;]*%%22stats%%22%%3Atrue/.test(document.cookie))window.merkornGtm();
</script>
<!-- End Google Tag Manager -->""" % GTM_ID
LEGAL = "Merkorn S.r.l.s. · P.IVA 03494760733 · Via Carlo Alberto della Chiesa 12, 74017 Mottola (TA)"

# menu: a few direct entries; "Cosa facciamo" opens the three pages about the work
NAV = [
    ("index.html", "Home"),
    ("Cosa facciamo", [
        ("servizi.html", "Servizi", "Analisi, software su misura, UX/UI, MVP"),
        ("ux-design.html", "UX design", "Perché un software deve essere facile"),
    ]),
    ("case-study.html", "Case study"),
    ("chi-siamo.html", "Chi siamo"),
]

MARK = '<span class="mark" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span>'

FAVICON = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 50 32'%3E"
    "%3Crect width='50' height='32' rx='6' fill='%23000'/%3E"
    "%3Cg fill='%23fff'%3E%3Crect x='21' y='4' width='8' height='8' rx='2'/%3E"
    "%3Crect x='13' y='12' width='8' height='8' rx='2'/%3E%3Crect x='29' y='12' width='8' height='8' rx='2'/%3E"
    "%3Crect x='5' y='20' width='8' height='8' rx='2'/%3E%3Crect x='37' y='20' width='8' height='8' rx='2'/%3E%3C/g%3E%3C/svg%3E"
)


BASE = "https://merkorn.com"

# The business, described once and referenced from every page (structured data for Google and AI search)
ORG = {
    "@type": ["Organization", "ProfessionalService"],
    "@id": BASE + "/#org",
    "name": "Merkorn",
    "legalName": "MERKORN S.R.L.S.",
    "vatID": "IT03494760733",
    "taxID": "03494760733",
    "foundingDate": "2026-07-28",
    "url": BASE + "/",
    "logo": BASE + "/assets/logo.png",
    "image": BASE + "/assets/og-image.png",
    "email": EMAIL,
    # Google Business Profile: tells Google the site and the Maps listing are the same business
    "hasMap": "https://maps.app.goo.gl/npZnGgNFNNix1mri9",
    "sameAs": ["https://maps.app.goo.gl/npZnGgNFNNix1mri9"],
    "slogan": "Software su misura per le PMI",
    "description": "Software house di Mottola (Taranto), in Puglia, che progetta e sviluppa software su misura per piccole e medie imprese e start up: gestionali, portali, piattaforme web e MVP, integrati con i programmi già in uso.",
    "address": {"@type": "PostalAddress", "streetAddress": "Via Carlo Alberto della Chiesa 12", "postalCode": "74017",
                "addressLocality": "Mottola", "addressRegion": "TA", "addressCountry": "IT"},
    "areaServed": [{"@type": "City", "name": "Taranto"}, {"@type": "City", "name": "Bari"}, {"@type": "City", "name": "Brindisi"},
                   {"@type": "City", "name": "Lecce"}, {"@type": "City", "name": "Matera"},
                   {"@type": "AdministrativeArea", "name": "Puglia"}, {"@type": "Country", "name": "Italia"}],
    "knowsAbout": ["software su misura", "sviluppo software", "gestionale personalizzato", "ERP personalizzato", "software MES",
                   "portali web", "piattaforme SaaS", "UX/UI design", "MVP", "analisi dei processi aziendali"],
}


def jsonld(path, title, description, extra=()):
    url = BASE + "/" + ("" if path == "index.html" else path)
    graph = [
        ORG,
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "Merkorn", "inLanguage": "it-IT", "publisher": {"@id": BASE + "/#org"}},
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": description, "inLanguage": "it-IT",
         "isPartOf": {"@id": BASE + "/#site"}, "about": {"@id": BASE + "/#org"}, "dateModified": date.today().isoformat()},
    ]
    if path != "index.html":
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": title.split(" | ")[0], "item": url}]})
    graph.extend(extra)
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


# link preview image per page (WhatsApp, social networks); the rest use the general one
OG = {"case-study-kuelle.html": "assets/case/og-kuelle.png", "case-study-mongelli.html": "assets/case/og-mongelli.png"}


def head(title, description, path, extra_ld=()):
    full = title if SITE in title or path == "index.html" else f"{title} | {SITE}"  # the home keeps its own title, exactly as written
    url = BASE + "/" + ("" if path == "index.html" else path)
    return f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{GTM_HEAD}
<title>{full}</title>
<meta name="description" content="{description}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="it" href="{url}">
<meta property="og:site_name" content="Merkorn">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/{asset(OG.get(path, "assets/og-image.png"))}">
<meta name="twitter:image" content="{BASE}/{asset(OG.get(path, "assets/og-image.png"))}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="it_IT">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="/{asset('favicon.svg')}" type="image/svg+xml">
<link rel="icon" href="/{asset('assets/favicon-48.png')}" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="/{asset('assets/apple-touch-icon.png')}">
<link rel="preload" href="/assets/fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset('assets/sito.css')}">
<script type="application/ld+json">{jsonld(path, full, description, extra_ld)}</script>
</head>"""


def nav(current):
    cur = lambda h: ' aria-current="page"' if h == current else ""
    links = ""
    for h, l in NAV:
        if isinstance(l, list):
            on = " cur" if any(x[0] == current for x in l) else ""
            items = "".join(f'<a href="{x}"{cur(x)}><b>{t}</b><small>{d}</small></a>' for x, t, d in l)
            links += f'<div class="dd{on}"><button class="dd-b" type="button" aria-expanded="false">{h}<i aria-hidden="true"></i></button><div class="dd-m">{items}</div></div>'
        else:
            links += f'<a href="{h}"{cur(h)}>{l}</a>'
    return f"""<a class="skip" href="#contenuto">Vai al contenuto</a>
  <header class="top">
    <a class="logo" href="index.html" aria-label="Merkorn, pagina iniziale">{MARK}Merkorn</a>
    <nav id="menu" aria-label="Pagine">{links}</nav>
    <a class="btn nav-cta" href="contattaci.html"{cur("contattaci.html")}>Contattaci</a>
    <button class="burger" type="button" aria-label="Apri il menu" aria-expanded="false" aria-controls="menu"><i></i><i></i></button>
  </header>"""


TOPICS = [
    "Analisi dei processi",
    "Software su misura",
    "UX/UI Design",
    "MVP",
    "Altro",
]


def contact_form():
    """The contact form. Field names, ids and classes are what assets/sito.js and api/contact.js expect."""
    options = "".join(f"<option>{t}</option>" for t in TOPICS)
    return f"""<form class="form" novalidate aria-label="Modulo di contatto">
        <div class="field"><label for="f-nome">Nome e cognome</label><input id="f-nome" name="nome" autocomplete="name" required><span class="err" aria-live="polite"></span></div>
        <div class="field"><label for="f-azienda">Azienda <span>facoltativo</span></label><input id="f-azienda" name="azienda" autocomplete="organization"></div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required><span class="err" aria-live="polite"></span></div>
        <div class="field"><label for="f-telefono">Telefono <span>facoltativo</span></label><input id="f-telefono" name="telefono" type="tel" autocomplete="tel"></div>
        <div class="field full"><label for="f-argomento">Argomento</label><select id="f-argomento" name="argomento">{options}</select></div>
        <div class="field full"><label for="f-messaggio">Messaggio</label><textarea id="f-messaggio" name="messaggio" required placeholder="Per esempio, siamo un'azienda di produzione con dodici persone e gestiamo ordini e magazzino su fogli Excel separati."></textarea><span class="err" aria-live="polite"></span></div>
        <label class="hp" aria-hidden="true">Non compilare questo campo<input name="_honey" tabindex="-1" autocomplete="off"></label>
        <label class="check"><input type="checkbox" name="privacy" id="f-privacy"><span>Ho letto l'<a href="privacy.html">informativa sulla privacy</a> e acconsento al trattamento dei dati per ricevere una risposta.</span></label>
        <div class="status" role="status" aria-live="polite"></div>
        <div class="foot-row">
          <span class="note">Tutti i campi sono obbligatori, salvo dove indicato.</span>
          <button class="btn" type="submit"><span>Invia la richiesta</span></button>
        </div>
      </form>"""


def footer():
    return f"""  <footer class="foot caps">
    <span>Merkorn S.r.l.s.</span><span>•</span><span>P.IVA 03494760733</span><span>•</span><span>Mottola (TA)</span><i></i>
    <a href="privacy.html">Privacy</a><span>•</span><a href="cookie.html">Cookie</a><span>•</span><button class="linkbtn" type="button" data-cookie-prefs>Preferenze cookie</button><span>•</span><a href="mailto:{EMAIL}">{EMAIL}</a>
  </footer>"""


def page(path, title, description, body, scripts="", extra_ld=()):
    return f"""{head(title, description, path, extra_ld)}
<body>
<div class="wrap">
  {nav(path)}
<main id="contenuto">
{body}
</main>
{footer()}
</div>
<script src="{asset('assets/consent.js')}" defer></script>
<script src="{asset('assets/sito.js')}" defer></script>
<script src="{asset('assets/goo.js')}"></script>
{scripts}
</body>
</html>
"""
