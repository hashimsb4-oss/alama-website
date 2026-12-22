# -*- coding: utf-8 -*-
"""
يبني صفحات موقع علامة كملفات HTML ثابتة.
التشغيل:  python3 _source/build.py   (من داخل مجلد website)
"""
import time
VER = time.strftime('%Y%m%d%H%M')
import json, os, html
from content import *

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGES = []  # سجل مساحات الصور

def esc(s): return html.escape(s, quote=True)

# ---------------- مكونات ----------------
def ph(code, desc, ratio="r32", alt=None, root="", src="", size=""):
    """مساحة صورة: ضع ملف الصورة باسم الكود داخل assets/img/ وستظهر تلقائياً"""
    if code not in [i["code"] for i in IMAGES]:
        IMAGES.append(dict(code=code, desc=desc, ratio=ratio, src=src, size=size))
    return (f'<figure class="ph {ratio}"><img src="{root}assets/img/{code}.jpg" alt="{esc(alt or desc)}" loading="lazy">'
            f'<figcaption class="ph-info"><span class="ph-code">{code}</span><span class="ph-desc">{esc(desc)}</span></figcaption></figure>')

ARR = '<span class="arr">←</span>'
def chk(): return '<i class="chk-i"></i>'

def mk(t): return f'<span class="ck">{t}</span>'

# أيقونات خطية بسيطة (نفس أسلوب المنشورات)
ICONS = {
    "search": '<circle cx="21" cy="21" r="11"/><path d="M29.5 29.5 L39 39"/>',
    "list": '<path d="M12 14h24M12 24h24M12 34h15"/>',
    "gear": '<path d="M13 35 L35 13 M22 13h13v13"/>',
    "chart": '<path d="M13 38V27M24 38V18M35 38V10"/>',
    "check": '<path class="v" d="M9 25 L20 36 L39 12"/>',
    "alert": '<path d="M24 10v18M24 35v2"/>',
}
# أيقونات المحاور الثمانية
SICON = {
    "strategy": '<circle cx="24" cy="24" r="15"/><circle cx="24" cy="24" r="6"/>',
    "sales": '<path d="M9 12h30v20H23l-8 7v-7H9z"/><path d="M17 22h14"/>',
    "operations": '<path d="M18 12h-6v28h24V12h-6"/><path d="M18 8h12v8H18z"/><path d="M19 25h10M19 32h10"/>',
    "finance": '<ellipse cx="24" cy="14" rx="13" ry="5"/><path d="M11 14v10c0 3 6 5 13 5s13-2 13-5V14M11 24v10c0 3 6 5 13 5s13-2 13-5V24"/>',
    "technology": '<path d="M8 11h32v21H8z"/><path d="M24 32v7M16 39h16"/>',
    "identity": '<path d="M24 7l11 16-6 13H19l-6-13z"/><path d="M24 7v14"/><circle cx="24" cy="24" r="3"/><path d="M18 41h12"/>',
    "marketing": '<path d="M9 19v10h7l15 8V11l-15 8z"/><path d="M37 19c2.500 3 2.500 7 0 10"/>',
    "legal": '<path d="M24 9v30M15 39h18M10 15h28"/><path d="M10 15L5 27h10zM38 15l-5 12h10z"/>',
}
TICK = '<svg class="tick" viewBox="0 0 32 26" aria-hidden="true"><path d="M3 13 L12 22 L29 3"/></svg>'
def sicon(slug): return f'<svg class="sico" viewBox="0 0 48 48" aria-hidden="true">{SICON[slug]}</svg>'

def icon(name, cls=""):
    return f'<svg class="ico {cls}" viewBox="0 0 48 48" aria-hidden="true">{ICONS[name]}</svg>'

MARK = '<svg class="mark" viewBox="140 150 910 560" aria-hidden="true"><polygon points="195,328 1024,328 986,530 157,530" fill="#D4F75B"/><path d="M286 464 L478 645 L893 187" fill="none" stroke="#9E61FF" stroke-width="100" stroke-linejoin="round"/></svg>'

def nav_items(root, active):
    items = [("about.html", "من نحن"), ("services.html", "خدماتنا"), ("work.html", "أبرز إنجازاتنا"),
             ("how-we-work.html", "كيف نعمل"), ("support-program.html", "برنامج الدعم"), ("faq.html", "الأسئلة الشائعة")]
    out = []
    for href, label in items:
        cur = ' aria-current="page"' if active == href else ""
        out.append(f'<a href="{root}{href}"{cur}>{label}</a>')
    out.append(f'<a class="btn" href="{root}contact.html">تواصل معنا</a>')
    return "\n".join(out)

def header(root, active):
    return f'''<a class="skip" href="#main">انتقل إلى المحتوى</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{root}index.html" aria-label="علامة لتطوير الأعمال — الرئيسية"><img src="{root}assets/brand/alama-logo-primary.svg" alt="علامة لتطوير الأعمال" width="110" height="55"></a>
    <nav class="nav" aria-label="القائمة الرئيسية">
{nav_items(root, active)}
    </nav>
    <a class="btn" href="{root}contact.html">تواصل معنا</a>
    <button class="burger" aria-label="القائمة" aria-expanded="false"><span></span></button>
  </div>
</header>'''

def footer(root):
    s = SITE
    svc = "".join(f'<li><a href="{root}services/{x["slug"]}.html">{x["name"]}</a></li>' for x in SERVICES)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="f-grid">
      <div>
        <img class="f-logo" src="{root}assets/brand/alama-logo-mono-white.svg" alt="علامة لتطوير الأعمال">
        <p class="f-slogan">{s["slogan"]}</p>
        <p>شركة تطوير أعمال في {s["city"]}. نؤشّر على ما يعيق نمو مشروعك، ونعالجه خطوة بخطوة.</p>
      </div>
      <div><h4>خدماتنا</h4><ul>{svc}</ul></div>
      <div><h4>علامة</h4><ul>
        <li><a href="{root}about.html">من نحن</a></li><li><a href="{root}work.html">أبرز إنجازاتنا</a></li>
        <li><a href="{root}how-we-work.html">كيف نعمل</a></li><li><a href="{root}support-program.html">برنامج دعم الأعمال الناشئة والصغيرة</a></li>
        <li><a href="{root}faq.html">الأسئلة الشائعة</a></li><li><a href="{root}contact.html">تواصل معنا</a></li></ul></div>
      <div><h4>تواصل معنا</h4><ul>
        <li><a href="tel:{s["phone_intl"]}"><span class="ltr">{s["phone"]}</span></a></li>
        <li><a href="https://wa.me/{s["wa"]}" target="_blank" rel="noopener">واتساب</a></li>
        <li><a href="mailto:{s["email"]}"><span class="ltr">{s["email"]}</span></a></li>
        <li><a href="{s["instagram"]}" target="_blank" rel="noopener">إنستغرام</a> · <a href="{s["facebook"]}" target="_blank" rel="noopener">فيسبوك</a></li>
        <li>{s["city"]}</li></ul></div>
    </div>
    <div class="f-bottom"><span>© <span data-year>2026</span> علامة لتطوير الأعمال. جميع الحقوق محفوظة.</span><span class="lat">ALAMA — Business Development</span></div>
  </div>
</footer>'''

def org_schema(root):
    s = SITE
    d = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": s["name"], "alternateName": "Alama",
         "description": "شركة تطوير أعمال في بغداد: الاستراتيجية، والمبيعات، والعمليات، والمالية، والحلول التقنية، والهوية البصرية، والتسويق، والخدمات القانونية.",
         "telephone": s["phone_intl"], "email": s["email"], "areaServed": "IQ",
         "address": {"@type": "PostalAddress", "addressLocality": "Baghdad", "addressCountry": "IQ"},
         "sameAs": [s["instagram"], s["facebook"]], "slogan": s["slogan"]}
    if s["url"]: d["url"] = s["url"]; d["logo"] = s["url"] + "/assets/brand/alama-logo-primary.svg"
    return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'

INTRO = '''<div class="intro" aria-hidden="true">
  <div class="intro-inner">
    <svg class="intro-mark" viewBox="140 150 910 560"><polygon class="intro-bar" points="195,328 1024,328 986,530 157,530" fill="#D4F75B"/><path class="intro-check" d="M286 464 L478 645 L893 187" fill="none" stroke="#9E61FF" stroke-width="100" stroke-linejoin="round"/></svg>
    <div class="intro-word">علامة <small>لتطوير الأعمال</small></div>
  </div>
  <button class="intro-skip" type="button">تخطّي</button>
</div>'''

wa_float = f'''<a class="wa-float" href="https://wa.me/{SITE["wa"]}" target="_blank" rel="noopener"><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M9 12h30v20H23l-8 7v-7H9z"/><path d="M17 22h14"/></svg>واتساب</a>'''

def page(path, title, desc, body, active="", intro=False, extra_head="", scripts=""):
    depth = path.count("/")
    root = "../" * depth
    url = SITE["url"]
    loc = "" if path == "index.html" else path
    canon = f'<link rel="canonical" href="{url}/{loc}"><meta property="og:url" content="{url}/{loc}">' if url else ""
    og_img = (url + "/" if url else root) + "assets/img/IMG-OG-01.jpg"
    doc = f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{canon}
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_IQ">
<meta property="og:site_name" content="{SITE["name"]}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="{root}assets/brand/favicon.svg?v={VER}" type="image/svg+xml">
<link rel="icon" href="{root}assets/brand/favicon-32.png?v={VER}" type="image/png" sizes="32x32">
<link rel="icon" href="{root}favicon.ico?v={VER}" sizes="any">
<link rel="apple-touch-icon" href="{root}assets/brand/apple-touch-icon.png?v={VER}">
<link rel="manifest" href="{root}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;500;600;700;800&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/site.css?v={VER}">
<noscript><style>.intro{{display:none}}.reveal{{opacity:1;transform:none}}.ck{{background-size:100% 100%}}</style></noscript>
{"<script>try{if(sessionStorage.getItem('alamaIntro'))document.documentElement.classList.add('no-intro')}catch(e){}</script>" if intro else ""}
{org_schema(root)}
{extra_head}
</head>
<body>
{INTRO if intro else ""}
{header(root, active)}
<main id="main">
{body.replace("{R}", root)}
</main>
{footer(root)}
{wa_float if active != "contact.html" else ""}
<script src="{root}assets/js/site.js?v={VER}"></script>
{scripts}
</body>
</html>'''
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f: f.write(doc)

def head(n, label, title, lead="", cls=""):
    """رأس قسم موسّط على طريقة المنشورات: رقم صغير، عنوان قصير بكلمة مؤشّرة، وسطر رمادي"""
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<div class="sec-head {cls}">{eyebrow(n, label)}<h2 class="h2">{title}</h2>{ld}</div>'

def cta_final(title=None, lead="قيّم مشروعك خلال دقيقتين، أو راسلنا مباشرة، وسيتواصل معك فريق علامة في أقرب وقت."):
    s = SITE
    title = title or f"لديك مشروع؟<br>{mk('تواصل معنا.')}"
    return f'''<section class="section dark cta-final">
  <div class="wrap">
    {MARK}
    <h2 class="display">{title}</h2>
    <p class="lead">{lead}</p>
    <div class="actions"><a class="btn lg" href="{{R}}contact.html">تواصل معنا {ARR}</a></div>
    <div class="contact-line">
      <a href="https://wa.me/{s["wa"]}" target="_blank" rel="noopener">واتساب</a>
      <a href="tel:{s["phone_intl"]}"><span class="ltr">{s["phone"]}</span></a>
      <a href="mailto:{s["email"]}"><span class="ltr">{s["email"]}</span></a>
      <a href="{s["instagram"]}" target="_blank" rel="noopener">إنستغرام</a>
      <a href="{s["facebook"]}" target="_blank" rel="noopener">فيسبوك</a>
    </div>
  </div>
</section>'''

def eyebrow(n, label): return f'<span class="eyebrow">{TICK}{label}</span>'

def case_panel(c):
    """لوحة العميل: شعاره على مربع أبيض، أو اسمه إذا لم يتوفر الشعار"""
    lg = c.get("logo")
    inner = f'<img src="{{R}}assets/clients/{lg}.webp" alt="{esc(c["client"])}" loading="lazy">' if lg else f'<b>{c["client"].split(" · ")[0]}</b>'
    return f'<div class="case-panel"><span class="case-logo">{inner}</span></div>'

def case_card(c):
    res = f'<b>{c["b"]}</b>' if c["b"] else TICK
    return f'''<article class="case reveal">
  {case_panel(c)}
  <div class="body">
    <span class="sector">{c["sector"]} · {c["client"].split(" · ")[0]}</span>
    <h3>{c["title"]}</h3>
    <p>{c["text"]}</p>
    <div class="result">{res}<span>{c["r"]}</span></div>
  </div>
</article>'''

def stages_html():
    """درج النمو: أربع مراحل، كل مرحلة أعلى من التي قبلها"""
    out = []
    for i, (name, txt, links) in enumerate(STAGES):
        ls = "".join(f'<a href="{{R}}services/{l}.html">{SVC[l]["name"]}</a>' for l in links)
        out.append(f'<div class="stair" style="--i:{i+1}"><div class="stage"><h3>{name}</h3><p>{txt}</p><div class="links">{ls}</div></div></div>')
    return '<div class="stairs">' + "".join(out) + '</div>'

def svc_cards():
    """بطاقات الخدمات: أيقونة خطية وعلامة صح (دليل الهوية)"""
    return '<div class="svc-grid">' + "".join(
        f'<a class="svc" href="{{R}}services/{x["slug"]}.html"><span class="svc-top">{sicon(x["slug"])}{TICK}</span><h3>{x["name"]}</h3><p>{x["short"]}</p></a>' for x in SERVICES) + '</div>'

def axis_strip(cur):
    """شريط المحاور الثمانية أعلى صفحة الخدمة، وهو للتنقّل أيضاً"""
    out = []
    for x in SERVICES:
        on = ' aria-current="page"' if x["slug"] == cur else ""
        out.append(f'<a href="{x["slug"]}.html"{on}>{sicon(x["slug"])}<span>{x["name"]}</span></a>')
    return '<nav class="axis" aria-label="المحاور الثمانية">' + "".join(out) + '</nav>'

def results_html():
    """أقوى ثلاث نتائج: رقم كبير وسطر واحد"""
    out = []
    for c in [CASES[3], CASES[2], CASES[4]]:  # غير الأرقام الظاهرة في الشريط العلوي
        out.append(f'<div class="res reveal"><b class="lat">{c["b"]}</b><div><span class="res-k">{c["client"].split(" · ")[0]} · {c["sector"]}</span><h3>{c["r"]}</h3><p>{c["text"]}</p></div></div>')
    return '<div class="results">' + "".join(out) + '</div>'

def sheet_html():
    """ورقة التقييم: المحاور الثمانية ومربعات فارغة بانتظار صاحب المشروع"""
    rows = "".join(f'<li><span>{x["name"]}</span><i></i><i></i><i></i><i></i><i></i></li>' for x in SERVICES)
    return f'''<div class="sheet" aria-hidden="true"><div class="sheet-top"><b>ورقة تقييم مشروعك</b><svg viewBox="0 0 240 180"><path d="M128 12C255 2 270 134 135 156 6 172-36 68 54 24 96 6 156 8 192 20" fill="none" stroke="#9E61FF" stroke-width="6" stroke-linecap="round"/><text x="120" y="106" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="46" fill="#0E0E0E" direction="ltr" style="unicode-bidi:bidi-override">?/100</text></svg></div><ul>{rows}</ul></div>'''

def program_card():
    rows = [("30 يوماً", "من العمل مع كل مشروع"), ("مجاناً", "أو بكلفة رمزية"), ("كل شهر", "عدد محدود من المشاريع")]
    return '<div class="prog">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in rows) + '</div>'

def why_html():
    return '<div class="why">' + "".join(
        f'<div class="why-item reveal"><span class="box"><svg viewBox="0 0 32 26"><path d="M3 13 L12 22 L29 3"/></svg></span><h3>{t}</h3><p>{d}</p></div>'
        for t, d in WHY) + '</div>'

def road_html():
    """الخطوات الخمس: صناديق مدوّرة وأسهم بينها (أسلوب المنشور الثالث)"""
    out = []
    for i, st in enumerate(STEPS):
        name, short, ic = st[0], st[1], st[4]
        cls = "lime" if i == 0 else ("done" if i == len(STEPS) - 1 else "")
        if i: out.append('<span class="flow-arr" aria-hidden="true">←</span>')
        out.append(f'<div class="flow-step reveal"><span class="flow-box {cls}">{icon(ic)}</span><span class="flow-n lat">0{i+1}</span><h3>{name}</h3><p>{short}</p></div>')
    return '<div class="flow">' + "".join(out) + '</div>'

def faq_html(items):
    return '<div class="faq">' + "".join(
        f'<details><summary>{q}<span class="pm">+</span></summary><div class="ans"><p>{a}</p></div></details>' for q, a in items) + '</div>'

def faq_schema(items):
    d = {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'

def logos_html():
    return '<div class="logos">' + "".join(
        f'<div class="logo-slot"><img src="{{R}}assets/clients/{code}.webp" alt="{esc(name)}" loading="lazy"></div>' for code, name in CLIENT_LOGOS) + '</div>'

def stats_html():
    return '<div class="stats">' + "".join(f'<div class="stat"><b>{b}</b><span>{t}</span></div>' for b, t in STATS) + '</div>'

# ======================= الرئيسية =======================
def build_home():
    body = f'''
<section class="hero hero-photo"><div class="wrap"><div class="hero-frame">
  <picture><source type="image/webp" media="(min-width:761px)" srcset="assets/img/IMG-HOME-TEAM-wide-1500.webp 1500w, assets/img/IMG-HOME-TEAM-wide.webp 2500w" sizes="85vw"><img class="hero-img" src="assets/img/IMG-HOME-TEAM.webp" alt="فريق علامة لتطوير الأعمال في مكتب الشركة ببغداد" width="900" height="592" fetchpriority="high"></picture>
  <div class="hero-copy">
    <span class="kicker">شركة تطوير أعمال · بغداد، العراق</span>
    <h1 class="display">مشروعك يستحق {mk("علامة.")}</h1>
    <p class="lead">نؤشّر على ما يعيق نمو مشروعك، ونعالجه خطوة بخطوة. شريك تطوير واحد لمشروعك: من الاستراتيجية والمبيعات، إلى العمليات والهوية والتسويق والجانب القانوني.</p>
    <div class="actions"><a class="btn lg" href="{{R}}contact.html">تواصل معنا {ARR}</a><a class="btn lg ghost" href="{{R}}work.html">أبرز إنجازاتنا</a></div>
  </div>
</div></div></section>

<section class="section tight grad"><div class="wrap">
  {stats_html()}
  <h2 class="logos-t">علامات ومؤسسات نعتز بثقتها</h2>
  {logos_html()}
</div></section>

<section class="section"><div class="wrap split about-split">
  <div>{eyebrow("", "من نحن")}
    <h2 class="h2">شريك تطوير،<br>{mk('لا وكالة تسويق.')}</h2>
    <p class="lead">ندخل مشروعك، ونؤشّر على مواضع الخسارة وفرص الربح، ثم نعالج ونطوّر كل ما يحتاجه. التسويق محور واحد من ثمانية محاور نعمل عليها.</p>
    <div class="actions"><a class="btn ghost" href="{{R}}about.html">تعرّف علينا {ARR}</a></div></div>
  <div class="sticky"><span class="sticky-k"><i>!</i>ملاحظة</span><p>الجودة وحدها لا تكفي… إن لم يرَها أحد.</p></div>
</div></section>

<section class="section soft"><div class="wrap">
  <div class="row-head"><h2 class="h2">ثمانية محاور،<br>عند {mk('جهة واحدة.')}</h2><p class="lead">نقيّم مشروعك على المحاور الثمانية من 1 إلى 5، ونبدأ بالمحور الأضعف.</p></div>
  {svc_cards()}
</div></section>

<section class="section dark"><div class="wrap">
  <div class="row-head"><h2 class="h2">نتائج حقيقية،<br>{mk('دون مبالغة.')}</h2><a class="btn" href="{{R}}work.html">جميع الإنجازات {ARR}</a></div>
  {results_html()}
</div></section>

<section class="section"><div class="wrap">
  {head("", "نساعدك في كل مرحلة", f"من الفكرة الأولى<br>{mk('إلى الاستثمار.')}", "أياً كانت مرحلة مشروعك، نبدأ من موقعه الحالي، وننتقل به إلى الخطوة التالية.")}
  {stages_html()}
</div></section>

<section class="section soft"><div class="wrap">
  <div class="row-head"><h2 class="h2">خمس خطوات،<br>تنتهي {mk('بعلامة.')}</h2><a class="btn ghost" href="{{R}}how-we-work.html">كيف نعمل {ARR}</a></div>
  {road_html()}
</div></section>

<section class="section"><div class="wrap split" style="align-items:center">
  <div>{eyebrow("", "قيّم مشروعك")}
    <h2 class="h2">ما مدى جاهزية<br>مشروعك {mk('للنمو؟')}</h2>
    <p class="lead">ثمانية أسئلة، ودقيقتان، ونتيجة فورية من 100% توضّح نقاط قوتك، والمحور الذي نبدأ منه.</p>
    <div class="actions"><a class="btn lg" href="{{R}}contact.html">ابدأ التقييم {ARR}</a></div></div>
  {sheet_html()}
</div></section>

<section class="section grad"><div class="wrap split" style="align-items:center">
  <div>{eyebrow("", "برنامج دعم الأعمال الناشئة والصغيرة")}
    <h2 class="h2">لأن المشروع الصغير<br>{mk('بداية كل نجاح.')}</h2>
    <div class="actions"><a class="btn" href="{{R}}support-program.html">تعرّف على البرنامج {ARR}</a><a class="btn ghost" href="{{R}}contact.html?program=1">قدّم مشروعك</a></div></div>
  {program_card()}
</div></section>

<section class="section"><div class="wrap split">
  <div><h2 class="h2">أسئلة<br>{mk('تتكرر كثيراً.')}</h2>
    <div class="actions"><a class="btn ghost" href="{{R}}faq.html">جميع الأسئلة {ARR}</a></div></div>
  {faq_html(FAQ[:4])}
</div></section>
{cta_final()}'''
    page("index.html", "علامة لتطوير الأعمال | شركة تطوير أعمال في بغداد والعراق",
         "علامة شركة تطوير أعمال في بغداد: نؤشّر على ما يعيق نمو مشروعك ونعالجه. الاستراتيجية، والمبيعات، والعمليات، والمالية، والحلول التقنية، والهوية البصرية، والتسويق، والخدمات القانونية.",
         body, active="", intro=True, extra_head=faq_schema(FAQ[:4]))

# ======================= من نحن =======================
def build_about():
    def person(code, t):
        return (f'<figure class="tile person reveal"><img src="{{R}}assets/img/{code}.jpg" alt="{t} في فريق علامة" loading="lazy">'
                f'<figcaption><b>{t}</b></figcaption></figure>')
    chk = '<svg viewBox="8 12 48 40" aria-hidden="true"><path d="M14.5 33.5 L26.5 45 L50 19"/></svg>'
    brand_tiles = [
        '<div class="tile ink logo reveal"><img src="{R}assets/brand/alama-logo-mono-white.svg" alt="علامة" loading="lazy"></div>',
        '<div class="tile paper txt reveal"><b>صُنع بأيدٍ<br>عراقية.</b><span>من بغداد، لكل مشروع عراقي.</span></div>',
        '<div class="tile ink num reveal"><b class="lat">+8</b><span>سنوات من الخبرة في تطوير الأعمال</span></div>',
        f'<div class="tile paper tmark reveal">{chk}<span>نؤشّر على المشكلة،<br>ثم نحلّها.</span></div>',
        '<a class="tile lime join reveal" href="{R}contact.html"><b>مكانك<br>هنا؟</b><span>انضم إلى فريق علامة ←</span></a>',
    ]
    people = [person(code, t) for code, t in TEAM]
    # ترتيب رقعة الشطرنج: شخص، مربع هوية، شخص، مربع هوية...
    order = [people[0], brand_tiles[0], people[1], brand_tiles[1], brand_tiles[2], people[2], brand_tiles[3], brand_tiles[4]] if len(people) == 3 else \
        [x for pair in zip(people, brand_tiles * 9) for x in pair][:max(len(people) * 2, 8)] + [brand_tiles[-1]]
    members = "".join(order)
    meanings = [("علامة الصح", "على الإجابة الصحيحة؛ وهي ما نضعه على كل خطوة نعالجها في مشروعك."),
                ("العلامة الكاملة", "في الامتحان؛ وهدفنا مشروع يحقق الدرجة الكاملة في كل محور."),
                ("العلامة المميّزة", "التي يُعرف بها المتجر من بعيد؛ الحضور الذي يجعل العملاء يتذكرونك ويعودون إليك.")]
    mc = "".join(f'<div class="card reveal"><span class="flow-n lat">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(meanings))
    values = [("الوضوح", "نعرض الأمور كما هي، دون تعقيد أو مصطلحات غامضة."), ("الثقة", "نتحدث بلغة النتائج والأرقام، لا بلغة الوعود."), ("الأثر", "لا ينتهي عملنا بانتهاء حملة؛ بل يترك في مشروعك أثراً مستمراً.")]
    vc = "".join(f'<div class="card reveal"><span class="box-sm"><svg viewBox="0 0 32 26"><path d="M3 13 L12 22 L29 3"/></svg></span><h3>{t}</h3><p>{d}</p></div>' for t, d in values)
    body = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="{{R}}index.html">الرئيسية</a> / من نحن</div>
  <span class="kicker">من نحن · علامة لتطوير الأعمال في بغداد</span>
  <h1 class="display">نحن {mk("علامة.")}</h1>
  <p class="lead">شركة تطوير أعمال متكاملة من بغداد. ندخل المشروع، ونؤشّر على مواضع الخسارة وفرص الربح، ثم نعالج ونطوّر كل ما يحتاجه.</p>
</div></section>

<section class="section tight" style="padding-top:0"><div class="wrap">
  {ph("IMG-ABOUT-01", "فريق علامة لتطوير الأعمال في مكتب الشركة ببغداد", "r21", root="{R}", size="2100×900")}
</div></section>

<section class="section"><div class="wrap">
  {head("01", "قصة الاسم", f"كلمة مألوفة<br>{mk('لكل عراقي.')}", "نؤشّر على ما يحتاجه المشروع، ونضع عليه علامة الصح، ليكون له حضور يبقى.")}
  <div class="grid g3">{mc}</div>
  <p class="caption" style="font-family:var(--f-head);font-weight:700;font-size:clamp(22px,2.4vw,30px);color:var(--ink)">{SITE["slogan"]}</p>
</div></section>

<section class="section soft"><div class="wrap">
  {head("02", "قيمنا", f"الوضوح. الثقة. {mk('الأثر.')}", "حضور هادئ وراقٍ، وشراكة قريبة من تفاصيل مشروعك.")}
  <div class="grid g3">{vc}</div>
</div></section>

<section class="section"><div class="wrap">
  {head("03", "لماذا علامة", f"ما الذي<br>{mk('يميّزنا؟')}")}
  {why_html()}
</div></section>

<section class="section soft"><div class="wrap">
  {head("04", "فريق علامة", f"الكفاءات هي<br>{mk('أهم أصولنا.')}", "فريق من المختصين في المبيعات، والإعلان، والهوية، والمحتوى، وإدارة العمليات، والشؤون القانونية، يعملون فريقاً واحداً على مشروعك.")}
  <div class="team-grid">{members}</div>
</div></section>
{cta_final()}'''
    page("about.html", "من نحن | علامة لتطوير الأعمال — بغداد",
         "تعرّف على علامة لتطوير الأعمال في بغداد: قصة الاسم، وقيمنا، وفريقنا. شريك تطوير يؤشّر على ما يعيق نمو مشروعك ويعالجه.",
         body, active="about.html")

# ======================= خدماتنا =======================
def build_services():
    body = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="{{R}}index.html">الرئيسية</a> / خدماتنا</div>
  <span class="kicker">خدمات تطوير الأعمال في بغداد والعراق</span>
  <h1 class="display">كل ما يحتاجه<br>{mk("مشروعك.")}</h1>
  <p class="lead">جهة واحدة مسؤولة عن النتيجة، بدلاً من التنقّل بين مصمم ومبرمج ومعلن ومطبعة ومكتب قانوني.</p>
</div></section>
<section class="section tight" style="padding-top:0"><div class="wrap">
  {svc_cards()}
  <p class="caption">نقيّم كل مشروع على المحاور الثمانية من 1 إلى 5، ونبدأ بالمحور الأكثر تأثيراً في الربح.</p>
</div></section>
<section class="section soft"><div class="wrap">
  {head("", "نساعدك في", f"كل مرحلة {mk('من مشروعك.')}")}
  {stages_html()}
</div></section>
<section class="section"><div class="wrap split" style="align-items:center">
  <div><h2 class="h2">لا تعرف<br>{mk('من أين تبدأ؟')}</h2><p class="lead">قيّم مشروعك خلال دقيقتين، ونخبرك بالمحور الذي يحتاج إلى عمل أكثر.</p>
    <div class="actions"><a class="btn lg" href="{{R}}contact.html">ابدأ التقييم {ARR}</a></div></div>
  {sheet_html()}
</div></section>
{cta_final()}'''
    page("services.html", "خدمات تطوير الأعمال في العراق | علامة لتطوير الأعمال",
         "خدمات علامة لتطوير الأعمال في بغداد: الاستراتيجية ودراسة الجدوى، والمبيعات، والعمليات، والمالية، والحلول التقنية، والهوية البصرية، والتسويق، والخدمات القانونية كتسجيل الاسم التجاري وبراءات الاختراع.",
         body, active="services.html")

def build_service(s):
    signs = "".join(f'<li><span class="alert-dot">!</span><span>{x}</span></li>' for x in s["signs"])
    dos = "".join(f'<li>{chk()}<span>{x}</span></li>' for x in s["do"])
    rel = "".join(f'<a class="card reveal" href="{SVC[r]["slug"]}.html"><span class="flow-n lat">{SVC[r]["n"]}</span><h3>{SVC[r]["name"]}</h3><p>{SVC[r]["short"]}</p><span class="more">التفاصيل {ARR}</span></a>' for r in s["related"])
    proof = ""
    if s.get("proof"):
        b, t = s["proof"]
        proof = f'''<section class="section dark tight"><div class="wrap narrow center">
  {eyebrow("✓", "من إنجازاتنا")}
  <p class="proof-num lat"><span class="ck">{b}</span></p>
  <p class="lead">{t}</p>
  <div class="actions center"><a class="btn" href="{{R}}work.html">أبرز إنجازاتنا {ARR}</a></div>
</div></section>'''
    inhouse = ""
    if s.get("inhouse"):
        steps = ["نحدد الأدوار التي يحتاجها مشروعك: المحتوى، والتصوير، والإعلانات، والرد على العملاء.",
                 "نختار الفريق معك، أو ندرّب موظفيك الحاليين.",
                 "نكتب إجراءات العمل وخطة المحتوى الشهرية.",
                 "نتابع الفريق ونقيس أداءه حتى يعمل باستقلالية."]
        st = "".join(f'<li>{chk()}<span>{x}</span></li>' for x in steps)
        inhouse = f'''<section class="section soft" id="inhouse"><div class="wrap split">
  <div>{eyebrow("★", "بناء فريق تسويق داخلي")}<h2 class="h2">فريق تسويق<br>يعمل {mk('من الداخل.')}</h2>
    <p class="lead">بدلاً من أن يبقى مشروعك معتمداً على وكالة أو على شخص واحد، نبني لك فريقاً يعرف مشروعك يومياً، وأسرع في التصوير والرد.</p></div>
  <div><ul class="bullets">{st}</ul>
    <div class="note"><span class="lbl">من تجربتنا</span><p>درّبنا موظفي إحدى العيادات على التصوير والمونتاج والنشر، فأصبح المحتوى جزءاً طبيعياً من يومهم.</p></div></div>
</div></section>'''
    body = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="{{R}}index.html">الرئيسية</a> / <a href="{{R}}services.html">خدماتنا</a> / {s["name"]}</div>
  <span class="kicker">المحور {s["n"]} · {s["name"]}</span>
  <h1 class="display svc-title">{mk(s["name"])}</h1>
  <p class="lead">{s["intro"]}</p>
  <div class="actions center"><a class="btn" href="{{R}}contact.html">تواصل معنا {ARR}</a></div>
</div></section>
<div class="wrap">{axis_strip(s["slug"])}</div>
<section class="section"><div class="wrap split">
  <div>{eyebrow("01", "مؤشرات تستحق الانتباه")}<h2 class="h2">يحتاج مشروعك<br>إلى هذا المحور {mk('إذا:')}</h2></div>
  <ul class="bullets warn">{signs}</ul>
</div></section>
<section class="section soft"><div class="wrap split">
  <div>{eyebrow("02", "ما نقدّمه")}<h2 class="h2">عملنا في<br>{mk('هذا المحور.')}</h2><p class="lead">{s["who"]}</p></div>
  <ul class="bullets">{dos}</ul>
</div></section>
{proof}
{inhouse}
<section class="section"><div class="wrap split">
  <div>{eyebrow("03", "أسئلة عن " + s["name"])}<h2 class="h2">أسئلة<br>{mk("شائعة.")}</h2></div>
  {faq_html(s["faq"])}
</div></section>
<section class="section soft tight"><div class="wrap">
  {head("04", "محاور مرتبطة", f"غالباً ما {mk('يرتبط به:')}")}
  <div class="grid g3">{rel}<a class="card dark-card reveal" href="{{R}}services.html"><h3>المحاور الثمانية</h3><p>اطّلع على الصورة الكاملة لخدماتنا.</p><span class="more">خدماتنا {ARR}</span></a></div>
</div></section>
{cta_final()}'''
    crumb = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"],
             "provider": {"@type": "ProfessionalService", "name": SITE["name"]}, "areaServed": "IQ"}
    page(f"services/{s['slug']}.html", s["title"], s["desc"], body, active="services.html",
         extra_head=faq_schema(s["faq"]) + f'<script type="application/ld+json">{json.dumps(crumb, ensure_ascii=False)}</script>')

# ======================= كيف نعمل =======================
def build_how():
    blocks = []
    for i, st in enumerate(STEPS):
        name, short, long, dur_v, ic = st
        cls = "lime" if i == 0 else ("done" if i == len(STEPS) - 1 else "")
        dur = f'<span class="tag" style="margin-top:18px">المدة: {dur_v}</span>' if dur_v else ""
        blocks.append(f'''<div class="step-row reveal">
  <div class="step-side"><span class="flow-box {cls}">{icon(ic)}</span><span class="flow-n lat">الخطوة 0{i+1}</span><h2 class="h3">{name}</h2></div>
  <div><p class="lead" style="margin:0">{short}</p><p class="muted" style="margin-top:14px">{long}</p>{dur}</div></div>''')
    principles = ["نطاق عمل واضح، ولأي عمل إضافي عرض منفصل.", "تنتقل إليك التصاميم والملفات بعد السداد الكامل.", "لا ننشر أي معلومة عن مشروعك دون إذنك.", "ميزانية الإعلانات وكلفة الطباعة والرسوم الحكومية منفصلة عن أتعابنا."]
    pr = "".join(f'<li>{chk()}<span>{x}</span></li>' for x in principles)
    body = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="{{R}}index.html">الرئيسية</a> / كيف نعمل</div>
  <span class="kicker">منهجية تطوير الأعمال في علامة</span>
  <h1 class="display">خمس خطوات،<br>تنتهي {mk("بعلامة.")}</h1>
  <p class="lead">لا نبدأ بالبيع، بل بفهم مشروعك؛ نؤشّر على ما يعيقه، ونقيس كل خطوة بالأرقام.</p>
</div></section>
<section class="section tight" style="padding-top:0"><div class="wrap">{road_html()}</div></section>
<section class="section soft"><div class="wrap narrow">{"".join(blocks)}</div></section>
<section class="section"><div class="wrap split">
  <div>{eyebrow("✓", "مبادئ ثابتة")}<h2 class="h2">في كل تعاون<br>{mk('معك.')}</h2></div>
  <ul class="bullets">{pr}</ul>
</div></section>
{cta_final()}'''
    page("how-we-work.html", "كيف نعمل: منهجية تطوير الأعمال في خمس خطوات | علامة",
         "منهجية علامة لتطوير الأعمال: التشخيص والدراسة، ثم الخطة، ثم التنفيذ، ثم القياس، ثم التجديد. أهداف رقمية وتقارير دورية.",
         body, active="how-we-work.html")

# ======================= برنامج الدعم =======================
def build_support():
    goals = ["اقتصاد محلي أقوى يبدأ من المشاريع الصغيرة.", "فرص عمل أكثر للشباب.", "تمكين المشاريع المنزلية وأصحاب الحرف من التحوّل إلى علامات تجارية.",
             "نشر ثقافة الإدارة السليمة: الأرقام، والتنظيم، وخدمة العملاء.", "قصص نجاح حقيقية تلهم غيرها."]
    gl = "".join(f'<li>{chk()}<span>{x}</span></li>' for x in goals)
    who = [("المشاريع الناشئة", "فكرة انطلقت أو ستنطلق قريباً، وتحتاج إلى أساس سليم."), ("المشاريع الصغيرة", "كشك، أو بسطة، أو متجر صغير، أو مشروع منزلي."), ("أصحاب الحرف", "حرفة متقنة تحتاج إلى اسم وهوية وأسلوب بيع.")]
    wc = "".join(f'<div class="card reveal"><span class="flow-n lat">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(who))
    sel = ["قابلية التحسّن السريع.", "تعاون صاحب المشروع والتزامه.", "تنوّع القطاعات."]
    sl = "".join(f'<li>{chk()}<span>{x}</span></li>' for x in sel)
    body = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="{{R}}index.html">الرئيسية</a> / برنامج دعم الأعمال الناشئة والصغيرة</div>
  <span class="kicker">برنامج دعم المشاريع الصغيرة والناشئة في العراق</span>
  <h1 class="display">برنامج دعم الأعمال<br>الناشئة {mk("والصغيرة.")}</h1>
</div></section>
<section class="section tight" style="padding-top:0"><div class="wrap split" style="align-items:center">
  {program_card()}
  <div class="prose">
    <p class="lead" style="margin-top:0">نؤمن بأن المشروع الصغير هو الخطوة الأولى نحو اقتصاد قوي؛ فخلف كل كشك ومتجر ومشروع منزلي عائلة، وفرصة عمل، وطموح يستحق أن يكبر.</p>
    <p>لذلك تخصّص علامة كل شهر جزءاً من وقتها وخبرتها لدعم عدد محدود من الأعمال الناشئة والصغيرة، مجاناً أو بكلفة رمزية. نعمل مع كل مشروع لمدة 30 يوماً على المحاور التي يحتاجها فعلاً، ونوثّق رحلته كما هي، دون مبالغة.</p>
    <p>هدفنا أن يتعلّم صاحب المشروع إدارة عمله بثقة، وأن تصبح قصته مثالاً ملهماً لغيره، وأن ينمو السوق العراقي بمشاريع مستدامة.</p>
  </div>
</div></section>
<section class="section soft"><div class="wrap split">
  <div>{eyebrow("01", "أهداف البرنامج")}<h2 class="h2">أهداف أكبر<br>{mk('من مشروع واحد.')}</h2></div>
  <ul class="bullets">{gl}</ul>
</div></section>
<section class="section"><div class="wrap">
  {head("02", "لمن البرنامج", f"لمن يبدأ صغيراً<br>{mk('ويطمح إلى الكثير.')}")}
  <div class="grid g3">{wc}</div>
</div></section>
<section class="section soft"><div class="wrap split">
  <div>{eyebrow("03", "آلية الاختيار")}<h2 class="h2">الاختيار<br>{mk('والاتفاق.')}</h2>
    <div class="note"><span class="lbl">الاتفاق</span><p>دعم مقابل توثيق: موافقة مكتوبة على التصوير ونشر النتائج كما هي.</p></div></div>
  <div><ul class="bullets">{sl}</ul>
  <p class="muted" style="margin-top:30px">التقديم بسيط: أكمل التقييم وأدخل معلوماتك، ويراجع فريقنا الطلبات شهرياً ويتواصل مع المشاريع المختارة.</p>
  <div class="actions"><a class="btn lg" href="{{R}}contact.html?program=1">قدّم مشروعك {ARR}</a></div></div>
</div></section>
{cta_final(f"مشروعك صغير؟<br>ابدأ {mk('بداية صحيحة.')}", "قدّم على البرنامج، أو تواصل معنا مباشرة.")}'''
    page("support-program.html", "برنامج دعم الأعمال الناشئة والصغيرة في العراق | علامة",
         "برنامج علامة لدعم الأعمال الناشئة والصغيرة في العراق: دعم مجاني أو بكلفة رمزية لمدة 30 يوماً للمشاريع الصغيرة والمنزلية وأصحاب الحرف.",
         body, active="support-program.html")

# ======================= أبرز إنجازاتنا =======================
def build_work():
    body = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="{{R}}index.html">الرئيسية</a> / أبرز إنجازاتنا</div>
  <span class="kicker">أبرز إنجازات علامة لتطوير الأعمال</span>
  <h1 class="display">أبرز {mk("إنجازاتنا.")}</h1>
  <p class="lead">مختارات من أعمال فريق علامة في قطاعات متنوعة، تبيّن اتساع خبرتنا: من التجارة الإلكترونية والتطوير العقاري، إلى الصناعة والرعاية الصحية والضيافة.</p>
</div></section>
<section class="section tight" style="padding-top:0"><div class="wrap">
  {stats_html()}
</div></section>
<section class="section tight"><div class="wrap">
  <div class="grid g3">{"".join(case_card(c) for c in CASES)}</div>
</div></section>
<section class="section soft"><div class="wrap">
  {head("", "عملاؤنا وشركاؤنا", f"علامات ومؤسسات<br>{mk('عملنا معها.')}")}
  {logos_html()}
</div></section>
{cta_final(f"هل يكون مشروعك<br>{mk('الإنجاز القادم؟')}")}'''
    page("work.html", "أبرز إنجازاتنا: نتائج حقيقية في قطاعات متنوعة | علامة لتطوير الأعمال",
         "أبرز إنجازات علامة لتطوير الأعمال: +2,000 عملية بيع شهرياً، و+120% في عمليات الشراء، ومضاعفة العملاء المحتملين، وهويات متكاملة لعلامات في التجارة الإلكترونية والعقارات والصناعة والرعاية الصحية.",
         body, active="work.html")

# ======================= أسئلة شائعة =======================
def build_faq():
    body = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="{{R}}index.html">الرئيسية</a> / الأسئلة الشائعة</div>
  <span class="kicker">أسئلة شائعة عن تطوير الأعمال</span>
  <h1 class="display">أسئلة<br>{mk("تتكرر كثيراً.")}</h1>
</div></section>
<section class="section tight" style="padding-top:0"><div class="wrap narrow">{faq_html(FAQ)}</div></section>
{cta_final(f"لديك سؤال<br>{mk('آخر؟')}", "راسلنا مباشرة، وسنجيبك بوضوح.")}'''
    page("faq.html", "الأسئلة الشائعة عن تطوير الأعمال | علامة لتطوير الأعمال",
         "إجابات واضحة: هل علامة شركة تسويق؟ ما المقصود بتطوير الأعمال؟ هل تخدمون المشاريع الصغيرة؟ إدارة العمليات، وبناء فريق تسويق داخلي، والخدمات القانونية، والسرية.",
         body, active="faq.html", extra_head=faq_schema(FAQ))

# ======================= تواصل معنا =======================
def build_contact():
    s = SITE
    body = f'''
<section class="page-hero" style="padding-bottom:30px"><div class="wrap">
  <div class="crumbs"><a href="{{R}}index.html">الرئيسية</a> / تواصل معنا</div>
  <span class="kicker">تواصل معنا · قيّم مشروعك</span>
  <h1 class="display">دعنا نتعرّف<br>على {mk("مشروعك.")}</h1>
</div></section>
<section class="section tight" style="padding-top:20px"><div class="wrap">
  <div id="app" class="quiz" aria-live="polite"></div>
  <noscript><p class="lead">راسلنا مباشرة عبر واتساب <a href="https://wa.me/{s["wa"]}">{s["phone"]}</a> أو البريد الإلكتروني <a href="mailto:{s["email"]}">{s["email"]}</a>.</p></noscript>
</div></section>
<section class="section soft tight"><div class="wrap">
  {head("✓", "أو تواصل مباشرة", f"نحن {mk('هنا.')}")}
  <div class="grid g4">
    <a class="card" href="https://wa.me/{s["wa"]}" target="_blank" rel="noopener"><h3>واتساب</h3><p class="ltr">{s["phone"]}</p></a>
    <a class="card" href="tel:{s["phone_intl"]}"><h3>اتصال</h3><p class="ltr">{s["phone"]}</p></a>
    <a class="card" href="mailto:{s["email"]}"><h3>البريد الإلكتروني</h3><p class="ltr">{s["email"]}</p></a>
    <a class="card" href="{s["instagram"]}" target="_blank" rel="noopener"><h3>إنستغرام</h3><p class="ltr">@alama_iq</p></a>
  </div>
</div></section>'''
    page("contact.html", "تواصل معنا وقيّم مشروعك | علامة لتطوير الأعمال",
         "تواصل مع علامة لتطوير الأعمال في بغداد: قيّم مشروعك خلال دقيقتين واحصل على نتيجتك من 100%، أو راسلنا عبر واتساب 07714398207.",
         body, active="contact.html",
         extra_head='<link rel="stylesheet" href="assets/css/quiz.css?v='+VER+'">',
         scripts='<script src="assets/js/config.js?v='+VER+'"></script>\n<script src="assets/js/quiz.js?v='+VER+'"></script>')

# ======================= ملفات مساعدة =======================
def write_images_list():
    rows = ["# قائمة صور موقع علامة", "",
            "ضع كل صورة داخل المجلد `assets/img/` باسم الكود نفسه وبصيغة **.jpg** (مثال: `IMG-HOME-01.jpg`).",
            "تظهر الصورة تلقائياً في مكانها. وإذا لم تكن موجودة، يظهر في الموقع إطار منقّط فيه الكود والوصف.",
            "شعارات العملاء توضع في `assets/clients/` باسم `LOGO-CLIENT-XX.webp` (خلفية بيضاء أو شفافة).", "",
            "| الكود | الوصف | النسبة | الحجم المقترح | ملاحظة / مصدر |", "|---|---|---|---|---|"]
    ratio = {"r169": "16:9", "r32": "3:2", "r43": "4:3", "r45": "4:5", "r11": "1:1", "r21": "21:9"}
    for i in IMAGES:
        rows.append(f'| `{i["code"]}` | {i["desc"]} | {ratio.get(i["ratio"], i["ratio"])} | {i["size"] or "1800×1200"} | {i["src"]} |')
    rows.append('| `IMG-OG-01` | صورة المشاركة على واتساب وفيسبوك: صورة الفريق مع الشعار وجملة «مشروعك يستحق علامة». | 1.91:1 | 1200×630 | تظهر عند مشاركة رابط الموقع |')
    rows += ["", "## شعارات العملاء", "", "| الكود | الحالة |", "|---|---|"]
    for code, name in CLIENT_LOGOS:
        rows.append(f'| `{code}.webp` | {"موجود: " + name if name else "بانتظار الشعار"} |')
    with open(os.path.join(OUT, "IMAGES.md"), "w", encoding="utf-8") as f: f.write("\n".join(rows) + "\n")

def write_seo_files():
    url = SITE["url"]
    pages = ["index.html", "about.html", "services.html", "work.html", "how-we-work.html", "support-program.html", "faq.html", "contact.html"] + [f"services/{s['slug']}.html" for s in SERVICES]
    robots = "User-agent: *\nAllow: /\n" + (f"Sitemap: {url}/sitemap.xml\n" if url else "")
    with open(os.path.join(OUT, "robots.txt"), "w") as f: f.write(robots)
    if url:
        xs = "".join(f"<url><loc>{url}/{'' if p == 'index.html' else p}</loc></url>" for p in pages)
        with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
            f.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{xs}</urlset>')

if __name__ == "__main__":
    build_home(); build_about(); build_services()
    for s in SERVICES: build_service(s)
    build_how(); build_support(); build_work(); build_faq(); build_contact()
    write_images_list(); write_seo_files()
    print("تم بناء الموقع:", len(IMAGES), "مساحة صورة")
