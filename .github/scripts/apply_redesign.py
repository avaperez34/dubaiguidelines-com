#!/usr/bin/env python3
"""Apply the approved Infinitle white square-tile redesign + shared honey-badger logo
to dubaiguidelines.com at build time (GitHub Actions Pages workflow).
Preserves all URLs, SEO/canonical/hreflang/OG/JSON-LD, GA4, Web3Forms, and content.
"""
import html, os, re

E = html.escape
ROOT = os.getcwd()
CSS_PATH = os.path.join(ROOT, ".github", "scripts", "infinitle_design.css")
CSS = open(CSS_PATH, encoding="utf-8").read()

SITE = {
    "domain": "dubaiguidelines.com",
    "site_id": "dubaiguidelines",
    "brand_html": "DubaiGuidelines<span>.com</span>",
    "accent": "#0F6E8C", "accent_ink": "#0B5870", "accent_soft": "#E6F2F6",
    "ga_id": "G-KR6GSZC3PQ",
    "nav": {
        "en": [("Guidelines", "index.html#topics"), ("Methodology", "about.html"), ("Disclaimer", "disclaimer.html"), ("Contact", "contact.html")],
        "ar": [("الإرشادات", "index.html#topics"), ("المنهجية والمصادر", "about.html"), ("إخلاء المسؤولية", "disclaimer.html"), ("اتصل بنا", "contact.html")],
    },
}

LOGO_PICTURE = (
    '<picture>'
    '<source type="image/webp" srcset="https://infinitle.com/assets/img/infinitle-badger-1x.webp 1x, https://infinitle.com/assets/img/infinitle-badger-2x.webp 2x">'
    '<img class="brand-logo" src="https://infinitle.com/assets/img/infinitle-badger-1x.png" '
    'srcset="https://infinitle.com/assets/img/infinitle-badger-1x.png 1x, https://infinitle.com/assets/img/infinitle-badger-2x.png 2x" '
    'alt="" width="85" height="36" decoding="async">'
    '</picture>'
)

NETWORK = [
    ("infinitle.com", "The network hub", "مركز الشبكة"),
    ("internationalschools.ae", "International schools", "المدارس الدولية"),
    ("gulfproperty.ae", "Property & communities", "العقارات والمجمعات"),
    ("finedining.ae", "Fine dining & lounges", "المطاعم الفاخرة"),
    ("uaefz.ae", "UAE free zones", "المناطق الحرة"),
    ("antiaging.ae", "Aesthetic & longevity clinics", "عيادات التجميل وطول العمر"),
    ("surgeons.ae", "Hospitals & health insurance", "المستشفيات والتأمين الصحي"),
    ("oldmoney.ae", "Old money & quiet luxury style", "أناقة الفخامة الهادئة"),
    ("elites.ae", "Private & luxury services", "الخدمات الخاصة والفاخرة"),
    ("dubaimesh.com", "Dubai neighbourhoods", "أحياء دبي"),
    ("dubaiboutiques.com", "Dubai boutiques", "بوتيكات دبي"),
    ("dubaiguidelines.com", "Dubai rules & etiquette", "قواعد دبي وآدابها"),
    ("robos.ae", "Robotics in the UAE", "الروبوتات في الإمارات"),
    ("embodied.ae", "Embodied AI & humanoids", "الذكاء الاصطناعي المجسّد"),
    ("synth.ae", "Lab-grown diamonds", "الألماس المزروع مخبرياً"),
    ("ai1.ae", "UAE AI index", "مؤشر الذكاء الاصطناعي"),
    ("arabcamelracing.com", "Camel racing", "سباقات الهجن"),
]

THEMES = [
    ("conduct-culture", "Public Conduct & Culture", "السلوك العام والثقافة", "c1"),
    ("transport-airspace", "Roads, Transit & Drones", "الطرق والمواصلات والطائرات المسيّرة", "c2"),
    ("living-work-visas", "Visas, Renting & Working", "التأشيرات والإيجار والعمل", "c3"),
    ("health-outdoors-digital", "Health, Outdoors & Digital", "الصحة والأماكن المفتوحة والفضاء الرقمي", "c4"),
]
THEME_CLASS = {t[0]: t[3] for t in THEMES}
THEME_NAME = {"en": {t[0]: t[1] for t in THEMES}, "ar": {t[0]: t[2] for t in THEMES}}
THEME_BLURB = {
    "en": {
        "conduct-culture": "Dress code, Ramadan, alcohol, business etiquette",
        "transport-airspace": "Driving fines, Metro rules, drones",
        "living-work-visas": "Visas and entry, Ejari tenancy, labour law",
        "health-outdoors-digital": "Medicine, beaches, pets, smoking, online conduct",
    },
    "ar": {
        "conduct-culture": "اللباس ورمضان والكحول وآداب العمل",
        "transport-airspace": "مخالفات القيادة وقواعد المترو والطائرات المسيّرة",
        "living-work-visas": "التأشيرات والدخول وإيجاري وقانون العمل",
        "health-outdoors-digital": "الأدوية والشواطئ والحيوانات الأليفة والتدخين والنشر الرقمي",
    },
}

T = {
 "en": dict(
  lang="en", dir="ltr", other="ar", other_label="العربية", other_hreflang="ar",
  skip="Skip to content", menu="Menu",
  eyebrow="Independent guide · Infinitle network",
  h1="Practical Dubai rules, laws & everyday etiquette",
  lead="A bilingual, source-cited reference for residents, new arrivals and visitors.",
  search_ph="Search guides: Metro, Ejari, Ramadan, drones…", search_btn="Search",
  guides_n="Verified topic guides", themes_n="Core themes", checked="Last checked", checked_date="2026-12-19",
  cat_eyebrow="Categories", cat_h="Browse by theme", cat_p="Four themes covering the 16 guides.",
  guides_word="guides",
  feat_eyebrow="All guides", feat_h="Every guideline, as a tile", feat_p="Each guide cites the official UAE or Dubai source it was checked against.",
  about_eyebrow="About this site", about_h="Independent, source-cited, and not legal advice",
  about_p="DubaiGuidelines.com is an independent publication in the Infinitle network, not affiliated with or endorsed by any government authority. Always confirm critical requirements directly with the relevant UAE authority.",
  pillars=[("Primary sources", "Every guide links to official UAE federal and Dubai portals."),
           ("No guessed figures", "Fines and thresholds are published only when verified."),
           ("Dated reviews", "Every guide shows the date it was last checked.")],
  about_link="Methodology & sources",
  net_eyebrow="Infinitle network", net_h="Explore the Infinitle network", net_p="Independent guides across the UAE and the Gulf, all searchable with Infinitle Agent.",
  foot_about="Independent, practical guide to everyday rules, laws and etiquette in Dubai. Not official, not affiliated with any government authority, and not legal advice.",
  foot_links=[("Methodology & sources", "about.html"), ("Disclaimer", "disclaimer.html"), ("Privacy", "privacy.html"), ("Sitemap", "sitemap.html"), ("Contact", "contact.html")],
  foot_net="Part of the Infinitle network", rights="© 2026 dubaiguidelines.com · Infinitle",
  home="Home", key_rules="Key rules to know", figures="Verified figures & references", tips="Practical tips",
  sources="Verified official sources", related="Related Infinitle guides", more_theme="More guidelines in this theme",
  all_themes="All themes", indep_pill="Independent guide · Not legal advice",
  checked_pill="Last checked: 2026-12-19", cat_lead="Independent, source-cited guides in this theme.", listing_all="All guidelines",
 ),
 "ar": dict(
  lang="ar", dir="rtl", other="en", other_label="English", other_hreflang="en",
  skip="تخطَّ إلى المحتوى", menu="القائمة",
  eyebrow="دليل مستقل · شبكة Infinitle",
  h1="قواعد الحياة اليومية والقوانين والآداب في دبي",
  lead="مرجع عملي ثنائي اللغة للمقيمين والوافدين الجدد والزوار، موثّق بروابط المصادر الرسمية.",
  search_ph="ابحث في الإرشادات: المترو، إيجاري، رمضان، الدرون…", search_btn="بحث",
  guides_n="موضوعاً موثّقاً", themes_n="محاور رئيسية", checked="آخر مراجعة", checked_date="2026-12-19",
  cat_eyebrow="التصنيفات", cat_h="تصفّح حسب المحور", cat_p="أربعة محاور تضم 16 دليلاً.",
  guides_word="أدلة",
  feat_eyebrow="كل الأدلة", feat_h="جميع الإرشادات في بطاقات", feat_p="يستند كل دليل إلى المصدر الرسمي الإماراتي أو مصدر دبي الذي تمت مراجعته.",
  about_eyebrow="عن هذا الموقع", about_h="مستقل وموثّق المصادر وليس استشارة قانونية",
  about_p="DubaiGuidelines.com منشور مستقل ضمن شبكة Infinitle، غير تابع لأي جهة حكومية وغير معتمد منها. يُرجى دائماً التحقق من المتطلبات المهمة مباشرة لدى الجهة الإماراتية المختصة.",
  pillars=[("مصادر أولية", "يرتبط كل دليل بالبوابات الرسمية الاتحادية وبوابات دبي."),
           ("لا أرقام تخمينية", "لا تُنشر الغرامات والحدود إلا بعد التحقق منها."),
           ("مراجعات مؤرّخة", "يعرض كل دليل تاريخ آخر مراجعة له.")],
  about_link="المنهجية والمصادر",
  net_eyebrow="شبكة Infinitle", net_h="استكشف شبكة Infinitle", net_p="أدلة مستقلة في الإمارات والخليج، يمكن البحث فيها جميعاً عبر Infinitle Agent.",
  foot_about="دليل مستقل وعملي للقواعد والقوانين والآداب اليومية في دبي. غير رسمي وغير تابع لأي جهة حكومية وليس استشارة قانونية.",
  foot_links=[("المنهجية والمصادر", "about.html"), ("إخلاء المسؤولية", "disclaimer.html"), ("الخصوصية", "privacy.html"), ("خريطة الموقع", "sitemap.html"), ("اتصل بنا", "contact.html")],
  foot_net="جزء من شبكة Infinitle", rights="© 2026 dubaiguidelines.com · Infinitle",
  home="الرئيسية", key_rules="القواعد الأساسية", figures="أرقام ومراجع موثّقة", tips="نصائح عملية",
  sources="المصادر الرسمية الموثّقة", related="روابط ذات صلة في شبكة Infinitle", more_theme="مواضيع أخرى في نفس المحور",
  all_themes="كل المحاور", indep_pill="دليل مستقل · ليس استشارة قانونية",
  checked_pill="آخر مراجعة: 2026-12-19", cat_lead="أدلة مستقلة وموثّقة المصادر في هذا المحور.", listing_all="كل الإرشادات",
 ),
}

def svg(paths):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{paths}</svg>'

ICONS = {
 "dress-code-public-conduct": svg('<path d="M9 3l3 2 3-2 5 3-2 4-2-1v12H8V9L6 10 4 6z"/>'),
 "ramadan-etiquette": svg('<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>'),
 "alcohol-rules": svg('<path d="M7 3h10l-1 7a4 4 0 0 1-8 0z"/><path d="M12 14v6M8 21h8"/>'),
 "photography-privacy": svg('<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>'),
 "driving-traffic": svg('<path d="M5 16l1.5-5A2 2 0 0 1 8.4 9.5h7.2a2 2 0 0 1 1.9 1.5L19 16v4h-2v-2H7v2H5z"/><path d="M7.5 14h.01M16.5 14h.01"/>'),
 "drones": svg('<circle cx="5" cy="5" r="2.5"/><circle cx="19" cy="5" r="2.5"/><circle cx="5" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M7 7l3 3M17 7l-3 3M7 17l3-3M17 17l-3-3"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/>'),
 "public-transport": svg('<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M8 21l2-4M16 21l-2-4"/><path d="M8.5 14h.01M15.5 14h.01"/>'),
 "visas-entry": svg('<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="3"/><path d="M9 17h6"/>'),
 "renting-tenancy": svg('<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>'),
 "working-labour": svg('<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 12h18"/>'),
 "beaches-parks": svg('<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'),
 "pets": svg('<circle cx="7" cy="8" r="2"/><circle cx="12" cy="6" r="2"/><circle cx="17" cy="8" r="2"/><path d="M12 11c-3 0-5 2.5-5 5a2.5 2.5 0 0 0 4 2 2 2 0 0 1 2 0 2.5 2.5 0 0 0 4-2c0-2.5-2-5-5-5z"/>'),
 "smoking-vaping": svg('<path d="M3 15h13v4H3zM18 15h3v4h-3"/><path d="M17 11c0-2 2-2 2-4M20 11c0-2-1-2-1-4"/>'),
 "social-media-online": svg('<path d="M4 5h16v11H9l-5 4z"/>'),
 "medicine-import": svg('<rect x="3" y="9" width="18" height="6" rx="3" transform="rotate(-35 12 12)"/><path d="M9.5 9.5l5 5"/>'),
 "business-etiquette": svg('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'),
}
THEME_ICONS = {
 "conduct-culture": svg('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6.5 6.5 0 0 1 3.5 6"/>'),
 "transport-airspace": svg('<path d="M5 16l1.5-5A2 2 0 0 1 8.4 9.5h7.2a2 2 0 0 1 1.9 1.5L19 16v4h-2v-2H7v2H5z"/><path d="M7.5 14h.01M16.5 14h.01"/>'),
 "living-work-visas": svg('<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>'),
 "health-outdoors-digital": svg('<path d="M12 21s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.6-7 10-7 10z"/>'),
}
PILLAR_ICONS = [
 svg('<path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="M9 12l2 2 4-4"/>'),
 svg('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 svg('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>'),
]
INF_LOGO = (
 '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 48" aria-hidden="true"><defs><linearGradient id="iawF" x1="0" y1="0" x2="1" y2="0">'
 '<stop offset="0" stop-color="#38E1FF"/><stop offset=".55" stop-color="#7FA8FF"/><stop offset="1" stop-color="#E8C26A"/></linearGradient></defs>'
 '<path d="M56 24C56 33 46 33 45 33C38 33 30 24 30 24C30 24 22 15 15 15C14 15 4 15 4 24C4 33 14 33 15 33C22 33 30 24 30 24C30 24 38 15 45 15C46 15 56 15 56 24Z" fill="none" stroke="url(#iawF)" stroke-width="3.6" stroke-linejoin="round"/>'
 '<rect x="27.4" y="21.4" width="5.2" height="5.2" rx="0.94" transform="rotate(45 30 24)" fill="#7FA8FF"/>'
 '<rect x="53.79" y="21.79" width="4.42" height="4.42" rx="0.8" transform="rotate(45 56 24)" fill="#38E1FF"/>'
 '<rect x="1.79" y="21.79" width="4.42" height="4.42" rx="0.8" transform="rotate(45 4 24)" fill="#E8C26A"/></svg>'
)

def dom_html(dom):
    i = dom.rfind(".")
    return E(dom[:i]) + "<wbr>" + E(dom[i:])

def read(p):
    return open(os.path.join(ROOT, p), encoding="utf-8").read()

def write(p, content):
    full = os.path.join(ROOT, p)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

def clean(fragment):
    fragment = re.sub(r'\s(?:style|class)="[^"]*"', "", fragment)
    return re.sub(r'\s+', " ", fragment).strip()

def extract_head_seo(orig_html):
    """Preserve verification, GA4, canonical, hreflang, OG, twitter, JSON-LD from original <head>."""
    m = re.search(r"<head[^>]*>(.*?)</head>", orig_html, re.S | re.I)
    if not m:
        return ""
    hd = m.group(1)
    # Remove old title, charset, viewport, google fonts, old stylesheets, old favicon, old theme-color, widget css (we re-add cleanly)
    hd = re.sub(r"<meta[^>]+charset=[^>]+>", "", hd, flags=re.I)
    hd = re.sub(r'<meta[^>]+name=["\']viewport["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<meta[^>]+name=["\']theme-color["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r"<title>.*?</title>", "", hd, flags=re.S | re.I)
    hd = re.sub(r'<link[^>]+fonts\.google[^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<link[^>]+fonts\.gstatic[^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<link[^>]+rel=["\']stylesheet["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r'<link[^>]+rel=["\'](?:icon|apple-touch-icon)["\'][^>]*>', "", hd, flags=re.I)
    hd = re.sub(r"<style[^>]*>.*?</style>", "", hd, flags=re.S | re.I)
    return hd.strip()

def ga4_snippet():
    mid = SITE["ga_id"]
    return (
        f'<!-- Google tag (gtag.js) -->\n'
        f'<script async src="https://www.googletagmanager.com/gtag/js?id={mid}"></script>\n'
        f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}'
        f'gtag("js",new Date());gtag("config","{mid}");</script>'
    )

def head(lang, depth, title, seo_extra, canonical_fallback="", desc_fallback=""):
    t = T[lang]
    r = "../" * depth
    tokens = f":root{{--accent:{SITE['accent']};--accent-ink:{SITE['accent_ink']};--accent-soft:{SITE['accent_soft']}}}"
    extra = seo_extra
    if "googletagmanager" not in extra:
        extra = ga4_snippet() + "\n" + extra
    if 'rel="canonical"' not in extra and canonical_fallback:
        extra += f'\n<link rel="canonical" href="{canonical_fallback}">'
    if 'name="description"' not in extra and desc_fallback:
        extra += f'\n<meta name="description" content="{E(desc_fallback)}">'
    return (
        f'<!doctype html>\n<html lang="{t["lang"]}" dir="{t["dir"]}">\n<head>\n'
        f'<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f'<title>{E(title)}</title>\n'
        f'<meta name="theme-color" content="#FFFFFF">\n'
        f'<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">\n'
        f'<link rel="apple-touch-icon" href="https://infinitle.com/assets/img/apple-touch-icon.png">\n'
        f'<link rel="stylesheet" href="https://infinitle.com/assets/css/infinitle-agent-widget.css">\n'
        f'{extra}\n'
        f'<style>{tokens}{CSS}</style>\n'
        f'</head>\n<body>\n'
    )

def header(lang, depth, alt_href, current=""):
    t = T[lang]
    r = "../" * depth
    home = r + "index.html"
    links = "".join(
        f'<a href="{r}{h}"{" aria-current=\"page\"" if h == current else ""}>{E(l)}</a>'
        for l, h in SITE["nav"][lang]
    )
    return (
        f'<a class="skip" href="#main">{t["skip"]}</a>\n'
        f'<header class="site-header">\n<div class="wrap hd">\n'
        f'<a class="brand" href="{home}" aria-label="DubaiGuidelines.com">'
        f'{LOGO_PICTURE}<span class="brand-name">{SITE["brand_html"]}</span></a>\n'
        f'<nav class="nav" aria-label="Main">{links}</nav>\n'
        f'<a class="lang" href="{alt_href}" hreflang="{t["other_hreflang"]}" lang="{t["other"]}">{t["other_label"]}</a>\n'
        f'<details class="menu"><summary aria-label="{t["menu"]}"><span></span></summary>'
        f'<nav class="menu-panel" aria-label="{t["menu"]}">{links}</nav></details>\n'
        f'</div>\n</header>\n'
    )

def net_list(lang):
    items = []
    for dom, en, ar in NETWORK:
        if dom == SITE["domain"]:
            items.append(f'<li><span aria-current="page" dir="ltr">{dom_html(dom)}</span></li>')
        else:
            url = f"https://{dom}/" + ("ar/" if lang == "ar" and dom != "infinitle.com" else "")
            items.append(f'<li><a href="{url}" dir="ltr">{dom_html(dom)}</a></li>')
    return "".join(items)

def footer(lang, depth, extra_js=""):
    t = T[lang]
    r = "../" * depth
    links = "".join(f'<a href="{r}{h}">{E(l)}</a>' for l, h in t["foot_links"])
    return (
        f'<footer class="site-footer">\n<div class="wrap">\n'
        f'<div class="f-top">\n'
        f'<div class="f-about"><div class="f-brand">{LOGO_PICTURE}<span class="brand-name">{SITE["brand_html"]}</span></div><p>{t["foot_about"]}</p></div>\n'
        f'<nav class="f-links" aria-label="Footer">{links}</nav>\n'
        f'</div>\n'
        f'<nav class="f-net" aria-label="Infinitle network">\n'
        f'<div class="f-net-h">{INF_LOGO}<span>{t["foot_net"]}</span></div>\n'
        f'<ul>{net_list(lang)}</ul>\n</nav>\n'
        f'<div class="f-bottom"><span>{t["rights"]}</span><span>{t["checked"]}: {t["checked_date"]}</span></div>\n'
        f'</div>\n</footer>\n'
        f'<script defer src="https://infinitle.com/assets/js/infinitle-agent-widget.js" data-site="{SITE["site_id"]}"></script>\n'
        f'{extra_js}</body>\n</html>\n'
    )

def tile_guide(lang, c, idx, prefix=""):
    cls = THEME_CLASS[c["theme"]]
    icon = ICONS.get(c["slug"].replace(".html", ""), "")
    return (
        f'<li><a class="tile {cls}" href="{prefix}guide/{c["slug"]}" data-theme="{c["theme"]}" '
        f'data-search="{E(c["search"] + " " + c["title"].lower())}">'
        f'<span class="tile-top"><span class="ico">{icon}</span><span class="num">{idx:02d}</span></span>'
        f'<span class="tag">{E(THEME_NAME[lang][c["theme"]])}</span>'
        f'<h3>{E(c["title"])}</h3><p>{E(c["p"])}</p></a></li>'
    )

def tile_theme(lang, depth, theme, n, count):
    slug = theme[0]
    gw = T[lang]["guides_word"]
    r = "../" * depth
    return (
        f'<li><a class="tile cat {theme[3]}" href="{r}topics/{slug}.html" data-theme="{slug}">'
        f'<span class="tile-top"><span class="ico">{THEME_ICONS[slug]}</span><span class="num">{n:02d}</span></span>'
        f'<h3>{E(THEME_NAME[lang][slug])}</h3><p>{E(THEME_BLURB[lang][slug])}</p>'
        f'<span class="tag">{count} {gw}</span></a></li>'
    )

def network_section(lang):
    t = T[lang]
    lis = []
    k = 0
    for dom, en, ar in NETWORK:
        if dom == SITE["domain"]:
            continue
        label = ar if lang == "ar" else en
        hub = " hub" if dom == "infinitle.com" else ""
        c = f"c{k % 4 + 1}"
        k += 1
        url = f"https://{dom}/" + ("ar/" if lang == "ar" and dom != "infinitle.com" else "")
        lis.append(f'<li><a class="net-tile {c}{hub}" href="{url}"><b dir="ltr">{dom_html(dom)}</b><small>{E(label)}</small></a></li>')
    return (
        f'<section class="section soft" id="network">\n<div class="wrap">\n'
        f'<div class="sec-head"><div><p class="eyebrow">{t["net_eyebrow"]}</p><h2>{t["net_h"]}</h2></div><p>{t["net_p"]}</p></div>\n'
        f'<ul class="net-tiles">{"".join(lis)}</ul>\n</div>\n</section>\n'
    )

SEARCH_JS = """<script>
(function(){
  var f=document.getElementById('site-search');if(!f)return;
  var q=f.querySelector('input'),items=[].slice.call(document.querySelectorAll('[data-search]'));
  function run(){var v=q.value.trim().toLowerCase();items.forEach(function(el){var li=el.parentNode;li.hidden=!!v&&(el.getAttribute('data-search')||'').indexOf(v)===-1;});}
  f.addEventListener('submit',function(e){e.preventDefault();run();var g=document.getElementById('guides');if(g)g.scrollIntoView({behavior:'smooth'});});
  q.addEventListener('input',run);
})();
</script>
"""

def parse_cards(lang):
    s = read("index.html" if lang == "en" else "ar/index.html")
    out = []
    for m in re.finditer(r'<article class="card" data-theme="([^"]+)" data-search="([^"]*)">(.*?)</article>', s, re.S):
        theme, ds, inner = m.groups()
        a = re.search(r'<a href="guide/([^"]+)">(.*?)</a>', inner)
        para = re.search(r'<p>(.*?)</p>', inner, re.S).group(1)
        src = re.search(r'card-meta">\s*<span>(.*?)</span>', inner, re.S)
        out.append(dict(
            theme=theme, slug=a.group(1), title=html.unescape(a.group(2)).strip(),
            p=html.unescape(para.strip()), src=html.unescape(src.group(1)) if src else "",
            search=html.unescape(ds).lower(),
        ))
    return out, s

def parse_guide(lang, slug):
    p = ("guide/" if lang == "en" else "ar/guide/") + slug
    s = read(p)
    g = dict(slug=slug, orig=s)
    tm = re.search(r"<title>(.*?)</title>", s, re.S)
    g["title"] = html.unescape(tm.group(1)).strip() if tm else slug
    g["h1"] = clean(re.search(r"<h1>(.*?)</h1>", s, re.S).group(1))
    g["lead"] = clean(re.search(r'<p class="hero-lead">(.*?)</p>', s, re.S).group(1))
    rules = []
    for m in re.finditer(r'<div class="rule-item">(.*?)</div>', s, re.S):
        h = clean(re.search(r"<h3>(.*?)</h3>", m.group(1), re.S).group(1))
        pp = clean(re.search(r"<p>(.*?)</p>", m.group(1), re.S).group(1))
        rules.append((h, pp))
    g["rules"] = rules
    tb = re.search(r'<table class="fines-table">(.*?)</table>', s, re.S)
    g["table"] = clean(tb.group(1)) if tb else ""
    tips = re.search(r'<ul class="tips-list">(.*?)</ul>', s, re.S)
    g["tips"] = clean(tips.group(1)) if tips else ""
    sb = re.search(r'<div class="sources-box">(.*?)</ul>', s, re.S)
    g["sources"] = clean(re.search(r"<ul>(.*)", sb.group(1), re.S).group(1)) if sb else ""
    rb = re.search(r'<div class="related-box">(.*?)</ul>', s, re.S)
    g["related"] = clean(re.search(r"<ul>(.*)", rb.group(1), re.S).group(1)) if rb else ""
    nb = re.search(r'<div class="notice-banner"[^>]*>(.*?)</div>', s, re.S)
    g["notice"] = clean(nb.group(1)) if nb else ""
    g["heads"] = [clean(h) for h in re.findall(r"<h2>(.*?)</h2>", s, re.S)]
    return g

def build_home(lang, cs, orig_s):
    t = T[lang]
    depth = 0 if lang == "en" else 1
    counts = {th[0]: sum(1 for c in cs if c["theme"] == th[0]) for th in THEMES}
    cats = "".join(tile_theme(lang, 0, th, i + 1, counts[th[0]]) for i, th in enumerate(THEMES))
    guides = "".join(tile_guide(lang, c, i + 1) for i, c in enumerate(cs))
    chips = "".join(f'<a class="chip {th[3]}" href="topics/{th[0]}.html"><i></i>{E(THEME_NAME[lang][th[0]])}</a>' for th in THEMES)
    pillars = "".join(f'<li><span class="ico c{i+1}">{PILLAR_ICONS[i]}</span><div><b>{E(a)}</b><span>{E(b)}</span></div></li>' for i, (a, b) in enumerate(t["pillars"]))
    tm = re.search(r"<title>(.*?)</title>", orig_s, re.S)
    title = html.unescape(tm.group(1)).strip() if tm else "DubaiGuidelines.com"
    alt = "/ar/" if lang == "en" else "/"
    h = head(lang, depth, title, extract_head_seo(orig_s))
    h += header(lang, 0, alt, "index.html#topics")
    h += (
        f'<main id="main">\n<section class="hero">\n<div class="wrap">\n'
        f'<p class="eyebrow">{t["eyebrow"]}</p>\n<h1>{t["h1"]}</h1>\n<p class="lead">{t["lead"]}</p>\n'
        f'<form class="search" id="site-search" role="search"><input type="search" placeholder="{E(t["search_ph"])}" aria-label="{E(t["search_ph"])}"><button type="submit">{t["search_btn"]}</button></form>\n'
        f'<div class="chips">{chips}</div>\n'
        f'<div class="hero-stats"><span><b>{len(cs)}</b> {t["guides_n"]}</span><span><b>{len(THEMES)}</b> {t["themes_n"]}</span><span>{t["checked"]}: <b>{t["checked_date"]}</b></span></div>\n'
        f'</div>\n</section>\n'
        f'<section class="section" id="topics">\n<div class="wrap">\n'
        f'<div class="sec-head"><div><p class="eyebrow">{t["cat_eyebrow"]}</p><h2>{t["cat_h"]}</h2></div><p>{t["cat_p"]}</p></div>\n'
        f'<ul class="tiles">{cats}</ul>\n</div>\n</section>\n'
        f'<section class="section soft" id="guides">\n<div class="wrap">\n'
        f'<div class="sec-head"><div><p class="eyebrow">{t["feat_eyebrow"]}</p><h2>{t["feat_h"]}</h2></div><p>{t["feat_p"]}</p></div>\n'
        f'<ul class="tiles guides">{guides}</ul>\n</div>\n</section>\n'
        f'<section class="section">\n<div class="wrap">\n<div class="about">\n'
        f'<div><p class="eyebrow">{t["about_eyebrow"]}</p><h2>{t["about_h"]}</h2><p>{t["about_p"]}</p>'
        f'<p style="margin-top:14px"><a class="more" href="about.html">{t["about_link"]}</a></p></div>\n'
        f'<ul class="pillars">{pillars}</ul>\n</div>\n</div>\n</section>\n'
        f'{network_section(lang)}</main>\n'
    )
    h += footer(lang, 0, SEARCH_JS)
    return h

def build_category(lang, theme, all_cards):
    t = T[lang]
    depth_root = 1 if lang == "en" else 2
    cs = [c for c in all_cards if c["theme"] == theme[0]]
    name = THEME_NAME[lang][theme[0]]
    tiles = "".join(tile_guide(lang, c, i + 1, "../") for i, c in enumerate(cs))
    others = "".join(f'<li><a href="{o[0]}.html">{E(THEME_NAME[lang][o[0]])}</a></li>' for o in THEMES if o[0] != theme[0])
    en_u = f"https://dubaiguidelines.com/topics/{theme[0]}.html"
    ar_u = f"https://dubaiguidelines.com/ar/topics/{theme[0]}.html"
    seo = (
        f'<link rel="canonical" href="{en_u if lang == "en" else ar_u}">\n'
        f'<link rel="alternate" hreflang="en" href="{en_u}">\n'
        f'<link rel="alternate" hreflang="ar" href="{ar_u}">\n'
        f'<link rel="alternate" hreflang="x-default" href="{en_u}">'
    )
    alt = f"/ar/topics/{theme[0]}.html" if lang == "en" else f"/topics/{theme[0]}.html"
    h = head(lang, depth_root, f"{name} — DubaiGuidelines.com", seo, desc_fallback=f"{name}: {t['cat_lead']}")
    h += header(lang, 1, alt)
    h += (
        f'<main id="main">\n<section class="page-hero {theme[3]}">\n<div class="wrap">\n'
        f'<p class="crumbs"><a href="../index.html">{t["home"]}</a><span>/</span><a href="../index.html#topics">{t["cat_eyebrow"]}</a><span>/</span><span>{E(name)}</span></p>\n'
        f'<h1>{E(name)}</h1>\n<p class="lead">{E(THEME_BLURB[lang][theme[0]])}. {t["cat_lead"]}</p>\n'
        f'<div class="meta"><span>{len(cs)} {t["guides_word"]}</span><span>{t["indep_pill"]}</span><span>{t["checked_pill"]}</span></div>\n'
        f'</div>\n</section>\n<div class="wrap layout">\n<div class="prose">\n<ul class="tiles guides">{tiles}</ul>\n</div>\n'
        f'<aside class="side"><div class="box"><h3>{t["all_themes"]}</h3><ul>{others}</ul></div>'
        f'<div class="box soft"><h3>{t["about_eyebrow"]}</h3><p style="font-size:14.5px;color:var(--muted)">{t["about_p"]}</p></div></aside>\n'
        f'</div>\n</main>\n'
    )
    h += footer(lang, 1)
    return h

def build_detail(lang, c, all_cards):
    t = T[lang]
    depth_root = 1 if lang == "en" else 2
    g = parse_guide(lang, c["slug"])
    theme = c["theme"]
    cls = THEME_CLASS[theme]
    tname = THEME_NAME[lang][theme]
    heads = g["heads"]
    rules = "".join(f'<li class="rule {cls}"><h3>{h}</h3><p>{p}</p></li>' for h, p in g["rules"])
    body = f'<h2>{heads[0] if heads else t["key_rules"]}</h2><ul class="rules">{rules}</ul>'
    hi = 1
    if g["table"]:
        body += f'<h2>{heads[hi] if len(heads) > hi else t["figures"]}</h2><div class="table-wrap"><table>{g["table"]}</table></div>'
        hi += 1
    if g["tips"]:
        body += f'<h2>{heads[hi] if len(heads) > hi else t["tips"]}</h2><ul class="tips">{g["tips"]}</ul>'
    if g["sources"]:
        body += f'<div class="box"><h3>{t["sources"]}</h3><ul>{g["sources"]}</ul></div>'
    if g["related"]:
        body += f'<div class="box soft"><h3>{t["related"]}</h3><ul>{g["related"]}</ul></div>'
    if g["notice"]:
        body += f'<p class="notice">{g["notice"]}</p>'
    same = [x for x in all_cards if x["theme"] == theme and x["slug"] != c["slug"]]
    side_same = "".join(f'<li><a href="{x["slug"]}">{E(x["title"])}</a></li>' for x in same)
    alt = f"/ar/guide/{c['slug']}" if lang == "en" else f"/guide/{c['slug']}"
    h = head(lang, depth_root, g["title"], extract_head_seo(g["orig"]))
    h += header(lang, 1, alt)
    h += (
        f'<main id="main">\n<section class="page-hero">\n<div class="wrap">\n'
        f'<p class="crumbs"><a href="../index.html">{t["home"]}</a><span>/</span><a href="../topics/{theme}.html">{E(tname)}</a><span>/</span><span>{g["h1"]}</span></p>\n'
        f'<p class="eyebrow" style="margin-top:14px">{E(tname)}</p>\n<h1>{g["h1"]}</h1>\n<p class="lead">{g["lead"]}</p>\n'
        f'<div class="meta"><span>{t["checked_pill"]}</span><span>{E(c["src"])}</span><span>{t["indep_pill"]}</span></div>\n'
        f'</div>\n</section>\n<div class="wrap layout">\n<article class="prose">\n{body}\n</article>\n'
        f'<aside class="side"><div class="box"><h3>{t["more_theme"]}</h3><ul>{side_same}</ul></div>'
        f'<div class="box soft"><h3>{t["all_themes"]}</h3><ul><li><a href="../topics/{theme}.html">{E(tname)}</a></li>'
        f'<li><a href="../index.html#topics">{t["listing_all"]}</a></li></ul></div></aside>\n</div>\n'
        f'<section class="section soft"><div class="wrap"><div class="sec-head"><div><p class="eyebrow">{E(tname)}</p><h2>{t["more_theme"]}</h2></div></div>'
        f'<ul class="tiles guides">{"".join(tile_guide(lang, x, i + 1, "../") for i, x in enumerate(same))}</ul></div></section>\n</main>\n'
    )
    h += footer(lang, 1)
    return h

def build_simple(lang, name):
    t = T[lang]
    depth_root = 0 if lang == "en" else 1
    p = name if lang == "en" else "ar/" + name
    s = read(p)
    tm = re.search(r"<title>(.*?)</title>", s, re.S)
    title = html.unescape(tm.group(1)).strip() if tm else name
    h1m = re.search(r"<h1>(.*?)</h1>", s, re.S)
    h1 = clean(h1m.group(1)) if h1m else name
    lm = re.search(r'<p class="hero-lead">(.*?)</p>', s, re.S)
    lead = clean(lm.group(1)) if lm else ""
    m = re.search(r'<div class="container prose">(.*?)</div>\s*</section>', s, re.S)
    if m:
        body = m.group(1)
    else:
        main = s[s.find("<main"):s.find("</main>")]
        secs = re.findall(r'<section class="section[^"]*">(.*?)</section>', main, re.S)
        body = " ".join(secs)
        body = re.sub(r'<div class="container[^"]*">', "", body)
        body = re.sub(r"</div>", "", body)
    # Preserve inline Web3Forms script on contact pages
    extra_js = ""
    if "contact" in name:
        for sc in re.findall(r"<script(?![^>]*src=)(?![^>]*application/ld\+json)[^>]*>.*?</script>", s[s.find("</main>"):], re.S):
            if "web3forms" in sc or "contact-form" in sc:
                extra_js += sc + "\n"
    alt = f"/ar/{name}" if lang == "en" else f"/{name}"
    if name == "404.html":
        alt = "/ar/" if lang == "en" else "/"
    h = head(lang, depth_root, title, extract_head_seo(s))
    h += header(lang, 0, alt, name)
    h += (
        f'<main id="main">\n<section class="page-hero"><div class="wrap">\n'
        f'<p class="crumbs"><a href="index.html">{t["home"]}</a><span>/</span><span>{h1}</span></p>\n'
        f'<h1>{h1}</h1>\n{f"<p class=\"lead\">{lead}</p>" if lead else ""}\n</div></section>\n'
        f'<div class="wrap layout"><article class="prose">{body}</article>\n'
        f'<aside class="side"><div class="box soft"><h3>{t["about_eyebrow"]}</h3><p style="font-size:14.5px;color:var(--muted)">{t["about_p"]}</p></div></aside>\n'
        f'</div>\n</main>\n'
    )
    h += footer(lang, 0, extra_js)
    return h

def main():
    for lang in ("en", "ar"):
        pre = "" if lang == "en" else "ar/"
        cs, orig_home = parse_cards(lang)
        # First read & transform all inner pages BEFORE overwriting index.html
        cat_pages = {th[0]: build_category(lang, th, cs) for th in THEMES}
        guide_pages = {c["slug"]: build_detail(lang, c, cs) for c in cs}
        simple_pages = {}
        for n in ("about.html", "disclaimer.html", "privacy.html", "contact.html", "sitemap.html", "404.html"):
            if os.path.exists(os.path.join(ROOT, pre + n)):
                simple_pages[n] = build_simple(lang, n)
        # Now write all
        write(pre + "index.html", build_home(lang, cs, orig_home))
        for slug, html_out in cat_pages.items():
            write(pre + f"topics/{slug}.html", html_out)
        for slug, html_out in guide_pages.items():
            write(pre + "guide/" + slug, html_out)
        for n, html_out in simple_pages.items():
            write(pre + n, html_out)
    print("dubaiguidelines.com redesign applied cleanly.")

if __name__ == "__main__":
    main()
