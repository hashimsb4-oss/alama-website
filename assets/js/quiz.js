/* علامة — تواصل معنا: تقييم المشروع + استلام الـ lead */
(function () {
  var CFG = window.ALAMA_CONFIG || {};
  var app = document.getElementById("app");
  if (!app) return;
  var CHECK = '<svg viewBox="0 0 32 26" aria-hidden="true"><path d="M3 13 L12 22 L29 3"/></svg>';
  var L = ["أ", "ب", "ج", "د"];
  var program = /[?&]program=1/.test(location.search);

  /* ---------- الأسئلة: مشروع قائم (سؤال لكل محور) ---------- */
  var EXISTING = [
    { key: "strategy", axis: "الاستراتيجية", q: "هل لديك خطة واضحة لمشروعك للعام القادم؟",
      o: ["لا، نعمل يوماً بيوم", "أفكار عامة غير مكتوبة", "خطة مكتوبة لا نرجع إليها", "خطة مكتوبة بأهداف رقمية نتابعها"] },
    { key: "sales", axis: "المبيعات", q: "كيف تتعامل مع العميل بعد إتمام الشراء؟",
      o: ["ينتهي التواصل معه", "نرد عليه إذا عاد إلينا", "نتابعه أحياناً", "لدينا نظام متابعة وعروض للعملاء الدائمين"] },
    { key: "operations", axis: "العمليات", q: "كيف تعرف كمية المخزون وحالة الطلبات؟",
      o: ["بالتقدير", "نجرد من وقت لآخر", "سجل أو جدول منظّم", "نظام يحسبها تلقائياً"] },
    { key: "finance", axis: "المالية", q: "هل تعرف بدقة ربحك من كل منتج أو خدمة؟",
      o: ["لا", "بشكل تقريبي", "للمنتجات الرئيسية فقط", "أعرف كلفة كل منتج وهامش ربحه"] },
    { key: "technology", axis: "التقنية", q: "كيف تستقبل الطلبات ورسائل العملاء؟",
      o: ["مكالمات ورسائل متفرقة", "واتساب دون تنظيم", "ردود جاهزة وكتالوج", "نظام (نقطة بيع، أو CRM، أو متجر) يجمع كل شيء"] },
    { key: "identity", axis: "الهوية", q: "ما وضع الصورة البصرية لمشروعك: الشعار، واللافتة، والتغليف، والمنصات؟",
      o: ["لا يوجد شعار", "يوجد شعار، لكن التطبيق غير موحّد", "توجد هوية غير مطبّقة في كل مكان", "هوية واضحة ومطبّقة في كل مكان"] },
    { key: "marketing", axis: "التسويق", q: "كيف يتعرّف العملاء على مشروعك؟",
      o: ["من التوصيات فقط", "ننشر دون خطة", "نعلن أحياناً دون قياس", "خطة محتوى وإعلانات بنتائج مقاسة"] },
    { key: "legal", axis: "الجانب القانوني", q: "هل اسم مشروعك وعلامته مسجّلان رسمياً؟",
      o: ["لا شيء مسجّل", "بدأنا الإجراءات ولم تكتمل", "الاسم التجاري مسجّل فقط", "الاسم والعلامة التجارية مسجّلان ومحميان"] }
  ];

  /* ---------- الأسئلة: مرحلة التأسيس ---------- */
  var FOUNDING = [
    { key: "idea", axis: "وضوح الفكرة", q: "ما مدى وضوح فكرة مشروعك؟",
      o: ["فكرة عامة حتى الآن", "أعرف ما سأبيعه", "أعرف ما سأبيعه ولمن", "أعرف ما سأبيعه، ولمن، ولماذا سيشترون مني"],
      opp: "نحوّل فكرتك إلى عرض واضح: ما تبيعه، ولمن، ولماذا يختارك العميل." },
    { key: "market", axis: "تجربة السوق", q: "هل اختبرت فكرتك مع عملاء حقيقيين؟",
      o: ["ليس بعد", "سألت الأصدقاء والمعارف", "بعت كمية تجريبية", "لديّ طلبات قبل الانطلاق"],
      opp: "نختبر فكرتك مع عملاء حقيقيين قبل أن تستثمر رأس مالك." },
    { key: "competition", axis: "المنافسون", q: "ما مدى معرفتك بمنافسيك؟",
      o: ["لا أعرفهم", "أعرف أسماءهم", "أعرف أسعارهم وأعمالهم", "أعرف نقاط ضعفهم وما يميّزني عنهم"],
      opp: "يكشف تحليل المنافسين المساحة التي يمكنك أن تتميّز فيها." },
    { key: "money", axis: "رأس المال", q: "هل لديك تصوّر لتكاليف البداية؟",
      o: ["لا", "رقم تقريبي", "جدول تكاليف مكتوب", "جدول تكاليف ومصدر تمويل واضح"],
      opp: "جدول التكاليف ودراسة الجدوى يحميان استثمارك من اليوم الأول." },
    { key: "channel", axis: "قناة البيع", q: "أين ستبيع منتجك أو خدمتك؟",
      o: ["لم أقرر بعد", "من المنزل أو عبر الإنترنت دون خطة", "لديّ مكان أو قناة قيد الدراسة", "المكان والقناة محددان وجاهزان"],
      opp: "نختار معك مكان البيع وقناته الأنسب لميزانيتك وعملائك." },
    { key: "identity", axis: "الاسم والهوية", q: "هل لمشروعك اسم وهوية؟",
      o: ["لا يوجد اسم بعد", "لديّ اسم", "اسم وشعار", "اسم وشعار وهوية متكاملة"],
      opp: "الاسم والهوية الصحيحان من البداية يوفّران عليك إعادة البناء لاحقاً." },
    { key: "legal", axis: "التسجيل القانوني", q: "هل تعرف الإجراءات القانونية لتأسيس مشروعك؟",
      o: ["لا أعرفها", "لديّ فكرة عامة", "أعرف الإجراءات ولم أبدأ", "بدأت التسجيل الرسمي للاسم والنشاط"],
      opp: "نتولّى تسجيل الاسم التجاري والعلامة التجارية، لتبدأ على أساس قانوني سليم." },
    { key: "team", axis: "الفريق", q: "من سيعمل معك في المشروع؟",
      o: ["سأعمل وحدي دون تخطيط", "وحدي حالياً", "لديّ شريك أو موظف", "الفريق والمهام محددة"],
      opp: "ننظّم الأدوار والمهام حتى لا يعتمد كل شيء عليك." }
  ];

  var SECTORS = ["مطعم أو كافيه", "محل تجاري", "صالون أو مركز تجميل", "عيادة أو مركز طبي", "مشروع منزلي", "مصنع أو ورشة", "شركة خدمات", "متجر إلكتروني", "عقارات", "غير ذلك"];

  var S = { mode: null, i: 0, answers: [], result: null };

  var first = true; // لا ننزل بالصفحة عند فتحها، فقط بعد أن يبدأ الزائر
  function render(html) { app.innerHTML = '<div class="fade-in">' + html + "</div>"; if (first) { first = false; return; } window.scrollTo({ top: app.getBoundingClientRect().top + scrollY - 110, behavior: "smooth" }); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  /* ---------- 1. اختيار المسار ---------- */
  function start() {
    S = { mode: null, i: 0, answers: [], result: null };
    var banner = program ? '<div class="q-banner"><span class="alert-dot">!</span>أنت تقدّم على برنامج دعم الأعمال الناشئة والصغيرة.</div>' : "";
    render(banner +
      '<h2 class="q-title">ما وضع مشروعك؟</h2><p class="q-sub">قيّم مشروعك بنفسك، واحصل على نتيجتك من 100%، ثم أرسلها إلينا.</p>' +
      '<div class="paths">' +
      '<button class="path primary" data-m="existing"><span class="ico">✓</span><h3>مشروعي قائم</h3><p>قيّم مشروعك على المحاور الثمانية، واعرف من أين نبدأ.</p><span class="meta">8 أسئلة · دقيقتان</span></button>' +
      '<button class="path" data-m="founding"><span class="ico">+</span><h3>لم أبدأ مشروعي بعد</h3><p>اكتشف جاهزيتك للانطلاق، والفرص المتاحة أمامك.</p><span class="meta">8 أسئلة · دقيقتان</span></button>' +
      '<button class="path skip" data-m="direct"><span class="ico">←</span><h3>لا أحتاج إلى تقييم</h3><p>أرسل معلوماتك مباشرة، وسيتواصل معك فريقنا.</p><span class="meta">نموذج قصير</span></button>' +
      "</div>");
    app.querySelectorAll(".path").forEach(function (b) {
      b.addEventListener("click", function () {
        S.mode = b.dataset.m;
        if (S.mode === "direct") form(); else question();
      });
    });
  }

  function qs() { return S.mode === "founding" ? FOUNDING : EXISTING; }

  /* ---------- 2. الأسئلة ---------- */
  var timer; // نقرتان سريعتان كانتا تتجاوزان سؤالاً وتظهر النتيجة NaN
  function question() {
    var list = qs(), q = list[S.i], n = list.length;
    var opts = q.o.map(function (t, k) {
      var sel = S.answers[S.i] === k ? " sel" : "";
      return '<button class="opt' + sel + '" data-k="' + k + '"><span class="l">' + L[k] + "</span><span>" + esc(t) + "</span>" + CHECK + "</button>";
    }).join("");
    render('<div class="paper">' +
      '<div class="q-top"><span class="q-axis">' + (S.mode === "founding" ? "مرحلة التأسيس · " : "") + q.axis + '</span><span class="q-count">' + pad(S.i + 1) + " / " + pad(n) + "</span></div>" +
      '<div class="q-progress"><i style="width:' + (S.i / n * 100) + '%"></i></div>' +
      '<h2 class="q-q">' + q.q + '</h2><div class="opts">' + opts + "</div>" +
      '<div class="q-nav"><button class="linkbtn" data-back>' + (S.i ? "→ السؤال السابق" : "→ رجوع") + '</button><button class="linkbtn" data-skip>تخطّي التقييم وأرسل معلوماتي</button></div></div>');
    app.querySelectorAll(".opt").forEach(function (b) {
      b.addEventListener("click", function () {
        app.querySelectorAll(".opt").forEach(function (x) { x.classList.remove("sel"); });
        b.classList.add("sel");
        S.answers[S.i] = +b.dataset.k;
        clearTimeout(timer);
        timer = setTimeout(function () { if (S.i < n - 1) { S.i++; question(); } else result(); }, 420);
      });
    });
    app.querySelector("[data-back]").addEventListener("click", function () { clearTimeout(timer); if (S.i) { S.i--; question(); } else start(); });
    app.querySelector("[data-skip]").addEventListener("click", function () { clearTimeout(timer); S.mode = "direct"; S.answers = []; form(); });
  }
  function pad(x) { return (x < 10 ? "0" : "") + x; }

  /* ---------- 3. النتيجة ---------- */
  function compute() {
    var list = qs();
    var items = list.map(function (q, i) { var v = S.answers[i] + 1; return { key: q.key, axis: q.axis, pct: v * 25, ans: q.o[S.answers[i]], opp: q.opp }; });
    var total = Math.round(items.reduce(function (a, b) { return a + b.pct; }, 0) / items.length);
    var sorted = items.slice().sort(function (a, b) { return a.pct - b.pct; });
    return { items: items, total: total, weakest: sorted[0], strongest: sorted[sorted.length - 1] };
  }
  function band(t) {
    if (S.mode === "founding") return t < 40 ? "فكرتك تحتاج إلى أساس قبل الانطلاق." : t < 70 ? "لديك بداية جيدة، والفرص واضحة." : "أنت قريب من الانطلاق.";
    return t < 40 ? "مشروعك يحتاج إلى أساس أقوى." : t < 70 ? "لديك أساس جيد، والفرصة كبيرة." : "مشروع قوي، والخطوة التالية: التوسّع.";
  }
  function result() {
    var R = S.result = compute();
    var bars = R.items.map(function (it) {
      var weak = it === R.weakest && it.pct < 100, strong = it === R.strongest && it !== R.weakest;
      var flag = weak ? '<span class="flag"><span class="alert-dot">!</span>' + it.axis + "</span>" : strong ? '<span class="flag">' + it.axis + CHECK + "</span>" : it.axis;
      return '<li class="' + (weak ? "weak" : "") + '"><span>' + flag + '</span><span class="track"><i data-w="' + it.pct + '"></i></span><span class="pct">' + it.pct + "%</span></li>";
    }).join("");
    var extra;
    if (S.mode === "founding") {
      var opps = R.items.filter(function (it) { return it.pct <= 50; }).sort(function (a, b) { return a.pct - b.pct; }).slice(0, 4);
      extra = opps.length
        ? '<h3 class="q-title" style="font-size:24px;margin-top:40px">الفرص المتاحة أمامك</h3><ul class="opps">' + opps.map(function (o) { return '<li><span class="alert-dot">!</span><span><b>' + o.axis + ":</b> " + o.opp + "</span></li>"; }).join("") + "</ul>"
        : '<div class="r-cta">فكرتك جاهزة. الفرصة الآن انطلاقة قوية بخطة واضحة من اليوم الأول.</div>';
    } else {
      extra = R.weakest.pct < 100
        ? '<div class="r-cta">من هنا نبدأ: <span class="hl" data-static="1" style="--p:1">' + R.weakest.axis + "</span>. هذا المحور هو الأكثر تأثيراً في نمو مشروعك غالباً.</div>"
        : '<div class="r-cta">مشروعك متوازن في جميع المحاور. الخطوة التالية: التوسّع.</div>';
    }
    render('<div class="result">' +
      '<div><div class="grade"><svg viewBox="-10 -6 310 190"><path d="M156 13.6C285 3.4 300 132.6 165 156.4 36 173.4-6 68 84 23.8 126 6.8 186 8.5 222 20.4"/></svg><div class="num"><span><span data-count>0</span><small>%</small></span></div></div></div>' +
      '<div><p class="q-axis">' + (S.mode === "founding" ? "جاهزية انطلاق مشروعك" : "علامة مشروعك") + '</p><h2 class="r-band">' + band(R.total) + '</h2><ul class="bars">' + bars + "</ul>" + extra + "</div></div>" +
      formHTML(true));
    requestAnimationFrame(function () {
      app.querySelector(".grade").classList.add("on");
      app.querySelectorAll(".bars i").forEach(function (i) { i.style.width = i.dataset.w + "%"; });
      var el = app.querySelector("[data-count]"), t0 = performance.now();
      (function tick(t) { var p = Math.min(1, (t - t0) / 1200); el.textContent = Math.round(R.total * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(tick); })(t0);
    });
    bindForm();
  }

  /* ---------- 4. النموذج ---------- */
  function formHTML(afterResult) {
    var sectors = SECTORS.map(function (s) { return "<option>" + s + "</option>"; }).join("");
    var head = afterResult
      ? '<h2 class="q-title">أرسل نتيجتك لفريق علامة</h2><p class="q-sub">نراجع نتيجتك ونتواصل معك بخطوة واضحة تناسب مشروعك.</p>'
      : '<h2 class="q-title">أرسل معلوماتك</h2><p class="q-sub">املأ المعلومات، وسيتواصل معك فريق علامة في أقرب وقت.</p>';
    if (program && !afterResult) head = '<div class="q-banner"><span class="alert-dot">!</span>أنت تقدّم على برنامج دعم الأعمال الناشئة والصغيرة.</div>' + head;
    var proj = S.mode === "founding" ? "اسم المشروع أو الفكرة" : "اسم مشروعك";
    return '<form class="form paper" novalidate>' + head +
      '<div class="form-grid">' +
      '<div class="field" data-f="name"><label for="f-name">اسمك</label><input id="f-name" name="name" autocomplete="name" required><span class="err">اكتب اسمك.</span></div>' +
      '<div class="field" data-f="project"><label for="f-project">' + proj + '</label><input id="f-project" name="project" required><span class="err">اكتب اسم المشروع.</span></div>' +
      '<div class="either"><p class="either-head">اكتب رقم هاتفك <span class="or">أو</span> بريدك الإلكتروني، <span class="or">أو</span> الاثنين.</p>' +
      '<div class="either-row"><div class="field"><label for="f-phone">رقم الهاتف أو واتساب</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="07XXXXXXXXX" dir="ltr"></div>' +
      '<span class="or-big" aria-hidden="true">أو</span>' +
      '<div class="field"><label for="f-email">البريد الإلكتروني</label><input id="f-email" name="email" type="email" autocomplete="email" placeholder="name@example.com" dir="ltr"></div></div>' +
      '<p class="either-note">يكفي أحدهما. اختر الطريقة التي تفضّل أن نتواصل معك بها.</p><p class="err">اكتب رقم هاتف صحيحاً أو بريداً إلكترونياً صحيحاً على الأقل.</p></div>' +
      '<div class="field"><label for="f-sector">نوع المشروع <span class="req">(اختياري)</span></label><select id="f-sector" name="sector"><option value="">اختر</option>' + sectors + "</select></div>" +
      '<div class="field full"><label for="f-msg">رسالتك <span class="req">(اختياري)</span></label><textarea id="f-msg" name="message" placeholder="حدّثنا عن مشروعك أو عمّا تحتاجه…"></textarea></div>' +
      "</div>" +
      '<div class="form-actions"><button class="btn lg" type="submit">أرسل لفريق علامة <span class="arr">←</span></button>' +
      (afterResult ? "" : '<button class="linkbtn" type="button" data-restart>→ أريد تقييم مشروعي أولاً</button>') +
      '<span class="privacy">معلوماتك سرية، ولا ننشرها دون إذنك.</span></div></form>';
  }
  function form() { render(formHTML(false)); bindForm(); }

  function bindForm() {
    var f = app.querySelector("form"); if (!f) return;
    var rs = app.querySelector("[data-restart]"); if (rs) rs.addEventListener("click", start);
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (n) { return (f.elements[n].value || "").trim(); };
      var ok = true;
      ["name", "project"].forEach(function (n) {
        var bad = !v(n); f.querySelector('[data-f="' + n + '"]').classList.toggle("bad", bad); if (bad) ok = false;
      });
      var phone = v("phone").replace(/[\s-]/g, ""), email = v("email");
      var phoneOk = /^(\+?964|0)?7\d{9}$/.test(phone) || /^\+?\d{8,15}$/.test(phone);
      var emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email);
      var either = f.querySelector(".either");
      var eitherBad = !((phone && phoneOk) || (email && emailOk)) || (phone && !phoneOk && !emailOk) || (email && !emailOk && !phoneOk);
      either.classList.toggle("bad", eitherBad); if (eitherBad) ok = false;
      if (!ok) { var first = f.querySelector(".bad"); first && first.scrollIntoView({ behavior: "smooth", block: "center" }); return; }
      submit({ name: v("name"), project: v("project"), phone: phoneOk ? phone : "", email: emailOk ? email : "", sector: v("sector"), message: v("message") });
    });
  }

  /* ---------- 5. الإرسال: Google Sheets + واتساب ---------- */
  function typeLabel() {
    var t = S.mode === "existing" ? "تقييم مشروع قائم" : S.mode === "founding" ? "تقييم مرحلة التأسيس" : "تواصل مباشر بدون تقييم";
    return program ? t + " — طلب برنامج الدعم" : t;
  }
  function waText(d) {
    var R = S.result, lines = ["مرحباً فريق علامة،", "", "الاسم: " + d.name, (S.mode === "founding" ? "المشروع / الفكرة: " : "المشروع: ") + d.project];
    if (d.phone) lines.push("الهاتف: " + d.phone);
    if (d.email) lines.push("البريد الإلكتروني: " + d.email);
    if (d.sector) lines.push("نوع المشروع: " + d.sector);
    lines.push("نوع الطلب: " + typeLabel());
    if (R) {
      lines.push("", (S.mode === "founding" ? "جاهزية الانطلاق: " : "علامة المشروع: ") + R.total + "%");
      if (R.weakest.pct < 100) lines.push("الأضعف: " + R.weakest.axis);
      R.items.forEach(function (it) { lines.push("- " + it.axis + ": " + it.pct + "% (" + it.ans + ")"); });
    }
    if (d.message) lines.push("", "الرسالة: " + d.message);
    return lines.join("\n");
  }
  function submit(d) {
    var R = S.result;
    var payload = {
      time: new Date().toISOString(), type: typeLabel(), program: program ? "نعم" : "", name: d.name, project: d.project,
      phone: d.phone, email: d.email, sector: d.sector, message: d.message,
      total: R ? R.total : "", weakest: R && R.weakest.pct < 100 ? R.weakest.axis : "", strongest: R ? R.strongest.axis : "",
      details: R ? R.items.map(function (it) { return it.axis + ": " + it.pct + "% — " + it.ans; }).join(" | ") : "",
      page: location.href
    };
    var wa = "https://wa.me/" + (CFG.whatsapp || "9647714398207") + "?text=" + encodeURIComponent(waText(d));
    if (CFG.sheetUrl) {
      fetch(CFG.sheetUrl, { method: "POST", mode: "no-cors", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(payload) }).catch(function () {});
      thanks(wa, true);
    } else {
      window.open(wa, "_blank", "noopener");
      thanks(wa, false);
    }
  }
  function thanks(wa, saved) {
    render('<div class="thanks"><svg viewBox="0 0 60 48" aria-hidden="true"><path d="M5 25 L22 42 L56 4"/></svg>' +
      '<h2 class="display" style="font-size:clamp(40px,6vw,80px)">وصلتنا معلوماتك.</h2>' +
      '<p class="lead">' + (saved ? "سيتواصل معك فريق علامة في أقرب وقت. وللحصول على رد أسرع، يمكنك إرسالها عبر واتساب أيضاً." : "إذا لم يُفتح واتساب تلقائياً، اضغط الزر وأرسل الرسالة الجاهزة.") + "</p>" +
      '<div class="actions"><a class="btn lg" href="' + wa + '" target="_blank" rel="noopener">أرسلها عبر واتساب <span class="arr">←</span></a><a class="btn lg ghost" href="index.html">الرئيسية</a></div></div>');
  }

  start();
})();
