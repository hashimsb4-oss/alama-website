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

def page(path, title, desc, body, active="", intro=False, extra_head="", scripts=""):
    depth = path.count("/")
    root = "../" * depth
    url = SITE["url"]
    canon = f'<link rel="canonical" href="{url}/{path}">' if url else ""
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

def eyebrow(n, label): return f'<span class="eyebrow"><span class="n">{n}</span>{label}</span>'

def case_card(c):
    res = f'<b>{c["b"]}</b>' if c["b"] else ""
    return f'''<article class="case reveal">
  {ph(c["code"], c["img"], "r43", alt=c["title"], root="{R}", src=c["src"], size="1200×900")}
  <div class="body">
    <span class="sector">{c["sector"]}</span>
    <h3>{c["title"]}</h3>
    <span class="client">{c["client"]}</span>
    <p>{c["text"]}</p>
    <div class="result">{res}<span>{c["r"]}</span></div>
  </div>
</article>'''

def stages_html():
    out = []
    for i, (name, txt, links) in enumerate(STAGES):
        ls = "".join(f'<a href="{{R}}services/{l}.html">{SVC[l]["name"]}</a>' for l in links)
        out.append(f'<div class="stage reveal"><span class="n lat">0{i+1}</span><h3>{name}</h3><p>{txt}</p><div class="links">{ls}</div></div>')
    return '<div class="stages">' + "".join(out) + '</div>'

def hub_html():
    """مخطط المحاور حول مركز واحد (أسلوب المنشور الثاني)"""
    pills = "".join(f'<a class="pill" href="{{R}}services/{s["slug"]}.html"><span class="lat">{s["n"]}</span>{s["name"]}</a>' for s in SERVICES)
    return f'''<div class="hub reveal">
  <div class="hub-core"><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M9 25 L20 36 L39 12"/></svg></div>
  <div class="hub-pills">{pills}</div>
</div>'''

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
    out = []
    for code, ext, name in CLIENT_LOGOS:
        src = f'{{R}}assets/clients/{code}.{ext}'
        out.append(f'<div class="logo-slot"><img src="{src}" alt="{esc(name or "شعار عميل")}" loading="lazy"><span class="ph-code">{code}</span></div>')
    return '<div class="logos">' + "".join(out) + '</div>'

def stats_html():
    return '<div class="stats">' + "".join(f'<div class="stat"><b>{b}</b><span>{t}</span></div>' for b, t in STATS) + '</div>'

# ======================= الرئيسية =======================
def build_home():
    feats = [c for c in CASES if c.get("feat")]
    body = f'''
<section class="hero">
  <div class="wrap">
    <span class="kicker">شركة تطوير أعمال · بغداد، العراق</span>
    <h1 class="display">مشروعك يستحق<br>{mk("علامة.")}</h1>
    {MARK}
    <p class="lead">نؤشّر على ما يعيق نمو مشروعك، ونعالجه خطوة بخطوة. شريك تطوير واحد لمشروعك: من الاستراتيجية والمبيعات، إلى العمليات والهوية والتسويق والجانب القانوني.</p>
    <div class="actions"><a class="btn lg" href="{{R}}contact.html">تواصل معنا {ARR}</a><a class="btn lg ghost" href="{{R}}work.html">أبرز إنجازاتنا</a></div>
  </div>
</section>

<section class="section tight" style="padding-top:0">
  <div class="wrap strip">
    {ph("IMG-HOME-01", "فريق علامة في زيارة ميدانية داخل متجر أو مطعم عميل: أحد أعضاء الفريق يدوّن ملاحظات وصاحب المشروع يشرح. لقطة طبيعية.", "r43", root="{R}", size="1600×1200")}
    {ph("IMG-HOME-02", "اجتماع عمل للفريق حول طاولة عليها أوراق وملاحظات لاصقة ليمونية.", "r43", root="{R}", size="1200×900")}
    {ph("IMG-HOME-03", "لقطة قريبة: يد تضع علامة صح على قائمة أو خطة مطبوعة.", "r43", root="{R}", size="1200×900")}
  </div>
</section>

<section class="section">
  <div class="wrap narrow center">
    {head("01", "من نحن", f"شريك تطوير،<br>{mk('لا وكالة تسويق.')}")}
    <p class="lead">علامة شريك يدخل مشروعك، ويؤشّر على مواضع الخسارة وفرص الربح، ثم يعالج ويطوّر كل ما يحتاجه: المبيعات، والعمليات، والمالية، والتقنية، والهوية، والتسويق، والجانب القانوني.</p>
    <p class="muted" style="margin:22px auto 0;max-width:60ch">«علامة» كلمة مألوفة لكل عراقي: علامة الصح على الإجابة، والعلامة الكاملة في الامتحان، والعلامة التي يُعرف بها المتجر من بعيد. نؤشّر على ما يحتاجه مشروعك، ونضع عليه علامة الصح، ليكون له حضور يبقى.</p>
    <div class="actions"><a class="btn ghost" href="{{R}}about.html">تعرّف علينا {ARR}</a></div>
  </div>
</section>

<section class="section soft">
  <div class="wrap">
    {head("02", "نساعدك في كل مرحلة", f"الانطلاق، والنمو، والتوسّع،<br>{mk('والفرص الاستثمارية.')}", "أياً كانت مرحلة مشروعك، نبدأ من موقعه الحالي، وننتقل به إلى الخطوة التالية.")}
    {stages_html()}
  </div>
</section>

<section class="section">
  <div class="wrap">
    {head("03", "خدماتنا", f"كل محاور مشروعك،<br>عند {mk('جهة واحدة.')}", "نقيّم مشروعك على المحاور الثمانية من 1 إلى 5، ونبدأ بالمحور الأضعف.")}
    {hub_html()}
    <p class="caption">لسنا وكالة تسويق؛ التسويق محور واحد من ثمانية محاور نعمل عليها.</p>
    <div class="actions center"><a class="btn ghost" href="{{R}}services.html">تفاصيل الخدمات {ARR}</a></div>
  </div>
</section>

<section class="section soft">
  <div class="wrap">
    {head("04", "لماذا علامة", f"ستة أسباب<br>{mk('تميّزنا.')}")}
    {why_html()}
  </div>
</section>

<section class="section dark">
  <div class="wrap">
    {head("05", "أبرز إنجازاتنا", f"نتائج حقيقية،<br>{mk('دون مبالغة.')}", "أعمال نفّذها فريق علامة في قطاعات متنوعة: التجارة الإلكترونية، والتطوير العقاري، والسيارات، والصناعة، والرعاية الصحية، والمنتجات الفاخرة.")}
    {stats_html()}
    <div class="grid g3" style="margin-top:60px">{"".join(case_card(c) for c in feats)}</div>
    <div class="actions center"><a class="btn" href="{{R}}work.html">جميع الإنجازات {ARR}</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {head("06", "كيف نعمل", f"خمس خطوات،<br>تنتهي {mk('بعلامة.')}", "من التشخيص حتى التجديد، كل خطوة مكتوبة ومقاسة.")}
    {road_html()}
    <div class="actions center"><a class="btn ghost" href="{{R}}how-we-work.html">التفاصيل الكاملة {ARR}</a></div>
  </div>
</section>

<section class="section soft">
  <div class="wrap split" style="align-items:center">
    {ph("IMG-SUP-01", "صاحب مشروع صغير (كشك، أو بسطة، أو مشروع منزلي) يقف بفخر أمام مشروعه، ومعه عضو من فريق علامة.", "r45", root="{R}", size="1200×1500")}
    <div>{eyebrow("07", "برنامج دعم الأعمال الناشئة والصغيرة")}
      <h2 class="h2">لأن المشروع الصغير<br>{mk('بداية كل نجاح.')}</h2>
      <p class="lead">تخصّص علامة كل شهر جزءاً من وقتها وخبرتها لدعم عدد محدود من الأعمال الناشئة والصغيرة، مجاناً أو بكلفة رمزية.</p>
      <div class="actions"><a class="btn" href="{{R}}support-program.html">تعرّف على البرنامج {ARR}</a><a class="btn ghost" href="{{R}}contact.html?program=1">قدّم مشروعك</a></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {head("08", "عملاؤنا وشركاؤنا", f"علامات ومؤسسات<br>{mk('نعتز بثقتها.')}")}
    {logos_html()}
  </div>
</section>

<section class="section soft">
  <div class="wrap narrow center">
    {head("09", "قيّم مشروعك", f"ما مدى جاهزية مشروعك<br>{mk('للنمو؟')}", "ثمانية أسئلة، ودقيقتان، ونتيجة فورية من 100% توضّح نقاط قوتك، والمحور الذي نبدأ منه.")}
    <div class="grade-demo" aria-hidden="true"><svg viewBox="0 0 240 200"><path d="M128 18C255 8 270 140 135 162 6 178-36 74 54 30 96 12 156 14 192 26" fill="none" stroke="#9E61FF" stroke-width="5" stroke-linecap="round"/><text x="120" y="112" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="46" fill="#0E0E0E">?/100</text></svg></div>
    <div class="actions center"><a class="btn lg" href="{{R}}contact.html">ابدأ التقييم {ARR}</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap narrow">
    {head("10", "الأسئلة الشائعة", f"أسئلة<br>{mk('تتكرر كثيراً.')}")}
    {faq_html(FAQ[:4])}
    <div class="actions center"><a class="btn ghost" href="{{R}}faq.html">جميع الأسئلة {ARR}</a></div>
  </div>
</section>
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
  {ph("IMG-ABOUT-01", "صورة جماعية لفريق علامة في المكتب أو أثناء العمل، بأسلوب طبيعي وقريب بعيداً عن الوقفة الرسمية الجامدة.", "r21", root="{R}", size="2100×900")}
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
  <div class="strip" style="margin-top:70px">
    {ph("IMG-ABOUT-02", "الفريق أثناء ورشة عمل أو جلسة عصف ذهني أمام لوح عليه ملاحظات لاصقة.", "r43", root="{R}", size="1600×1200")}
    {ph("IMG-ABOUT-03", "عضو من الفريق يدرّب موظفي أحد العملاء داخل مكان العمل.", "r43", root="{R}", size="1200×900")}
    {ph("IMG-ABOUT-04", "عضو من الفريق يصوّر منتجاً أو يراجع تصميماً مطبوعاً.", "r43", root="{R}", size="1200×900")}
  </div>
</div></section>
{cta_final()}'''
    page("about.html", "من نحن | علامة لتطوير الأعمال — بغداد",
         "تعرّف على علامة لتطوير الأعمال في بغداد: قصة الاسم، وقيمنا، وفريقنا. شريك تطوير يؤشّر على ما يعيق نمو مشروعك ويعالجه.",
         body, active="about.html")

# ======================= خدماتنا =======================
def build_services():
    cards = "".join(f'<a class="card reveal" href="{{R}}services/{s["slug"]}.html"><span class="flow-n lat">{s["n"]}</span><h3>{s["name"]}</h3><p>{s["short"]}</p><span class="more">التفاصيل {ARR}</span></a>' for s in SERVICES)
    body = f'''
<section class="page-hero"><div class="wrap">
  <div class="crumbs"><a href="{{R}}index.html">الرئيسية</a> / خدماتنا</div>
  <span class="kicker">خدمات تطوير الأعمال في بغداد والعراق</span>
  <h1 class="display">كل ما يحتاجه<br>{mk("مشروعك.")}</h1>
  <p class="lead">جهة واحدة مسؤولة عن النتيجة، بدلاً من التنقّل بين مصمم ومبرمج ومعلن ومطبعة ومكتب قانوني.</p>
</div></section>
<section class="section tight" style="padding-top:0"><div class="wrap">
  {hub_html()}
</div></section>
<section class="section soft"><div class="wrap">
  {head("01", "نساعدك في", f"كل مرحلة {mk('من مشروعك.')}")}
  {stages_html()}
</div></section>
<section class="section"><div class="wrap">
  {head("02", "المحاور الثمانية", f"نقيّم أولاً،<br>ثم نبدأ {mk('بالأضعف.')}", "يُقيَّم كل مشروع على المحاور الثمانية من 1 إلى 5، ونبدأ بالمحور الأكثر تأثيراً في الربح.")}
  <div class="grid g4">{cards}</div>
  <a class="card dark-card reveal" href="{{R}}contact.html" style="margin-top:24px"><h3>لا تعرف من أين تبدأ؟</h3><p>قيّم مشروعك خلال دقيقتين، ونخبرك بالمحور الذي يحتاج إلى عمل أكثر.</p><span class="more">ابدأ التقييم {ARR}</span></a>
</div></section>
{cta_final()}'''
    page("services.html", "خدمات تطوير الأعمال في العراق | علامة لتطوير الأعمال",
         "خدمات علامة لتطوير الأعمال في بغداد: الاستراتيجية ودراسة الجدوى، والمبيعات، والعمليات، والمالية، والحلول التقنية، والهوية البصرية، والتسويق، والخدمات القانونية كتسجيل الاسم التجاري وبراءات الاختراع.",
         body, active="services.html")

def build_service(s):
    code, imgdesc, src = s["img"]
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
<section class="section tight" style="padding-top:0"><div class="wrap">{ph(code, imgdesc, "r21", root="{R}", src=src, size="2100×900")}</div></section>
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
  <div>{eyebrow("03", "أسئلة عن " + s["name"])}<h2 class="h2">أسئلة حول<br>{mk(s["name"])}</h2></div>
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
<section class="section"><div class="wrap grid g2" style="align-items:center">
  {ph("IMG-HOW-01", "زيارة تشخيص: عضو من الفريق مع صاحب المشروع داخل مكان العمل، يراجعان الأرقام أو السجلات.", "r43", root="{R}", size="1600×1200")}
  {ph("IMG-HOW-02", "اجتماع قياس النتائج: شاشة أو ورقة عليها رسم بياني بسيط، والفريق مع العميل.", "r43", root="{R}", size="1600×1200")}
</div></section>
<section class="section soft"><div class="wrap split">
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
  {ph("IMG-SUP-02", "صاحب مشروع صغير أو حرفي يعمل بيده (خبز، أو خياطة، أو صناعة يدوية) بإضاءة دافئة وطبيعية.", "r45", root="{R}", size="1200×1500")}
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
  {head("✓", "عملاؤنا وشركاؤنا", f"علامات ومؤسسات<br>{mk('عملنا معها.')}")}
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
            "شعارات العملاء توضع في `assets/clients/` باسم `LOGO-CLIENT-XX.png` (خلفية بيضاء أو شفافة).", "",
            "| الكود | الوصف | النسبة | الحجم المقترح | ملاحظة / مصدر |", "|---|---|---|---|---|"]
    ratio = {"r169": "16:9", "r32": "3:2", "r43": "4:3", "r45": "4:5", "r11": "1:1", "r21": "21:9"}
    for i in IMAGES:
        rows.append(f'| `{i["code"]}` | {i["desc"]} | {ratio.get(i["ratio"], i["ratio"])} | {i["size"] or "1800×1200"} | {i["src"]} |')
    rows.append('| `IMG-OG-01` | صورة المشاركة على واتساب وفيسبوك: شعار علامة على خلفية بيضاء مع جملة «مشروعك يستحق علامة». | 1.91:1 | 1200×630 | تظهر عند مشاركة رابط الموقع |')
    rows += ["", "## شعارات العملاء", "", "| الكود | الحالة |", "|---|---|"]
    for code, ext, name in CLIENT_LOGOS:
        rows.append(f'| `{code}.{ext}` | {"موجود: " + name if name else "بانتظار الشعار"} |')
    with open(os.path.join(OUT, "IMAGES.md"), "w", encoding="utf-8") as f: f.write("\n".join(rows) + "\n")

def write_seo_files():
    url = SITE["url"]
    pages = ["index.html", "about.html", "services.html", "work.html", "how-we-work.html", "support-program.html", "faq.html", "contact.html"] + [f"services/{s['slug']}.html" for s in SERVICES]
    robots = "User-agent: *\nAllow: /\n" + (f"Sitemap: {url}/sitemap.xml\n" if url else "")
    with open(os.path.join(OUT, "robots.txt"), "w") as f: f.write(robots)
    if url:
        xs = "".join(f"<url><loc>{url}/{p}</loc></url>" for p in pages)
        with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
            f.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{xs}</urlset>')

if __name__ == "__main__":
    build_home(); build_about(); build_services()
    for s in SERVICES: build_service(s)
    build_how(); build_support(); build_work(); build_faq(); build_contact()
    write_images_list(); write_seo_files()
    print("تم بناء الموقع:", len(IMAGES), "مساحة صورة")
