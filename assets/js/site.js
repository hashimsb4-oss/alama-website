/* علامة لتطوير الأعمال — تفاعلات الموقع */
(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var CHECK = '<svg viewBox="0 0 32 26" aria-hidden="true"><path d="M3 13 L12 22 L29 3"/></svg>';

  /* ---------- الافتتاحية: الشريط الليموني ثم علامة الصح ---------- */
  var intro = document.querySelector(".intro");
  if (intro) {
    // مرة واحدة في كل زيارة، ولا تمنع التصفح
    if (reduce || document.documentElement.classList.contains("no-intro")) { intro.remove(); }
    else {
      try { sessionStorage.setItem("alamaIntro", "1"); } catch (e) {}
      var close = function () { intro.classList.add("done"); setTimeout(function () { intro.remove(); }, 400); };
      setTimeout(close, 1050);
      intro.addEventListener("click", close);
    }
  }

  /* ---------- الهيدر ---------- */
  var header = document.querySelector(".site-header");
  var onScrollHeader = function () { header && header.classList.toggle("scrolled", window.scrollY > 8); };
  var burger = document.querySelector(".burger"), nav = document.querySelector(".nav");
  if (burger && nav) burger.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    burger.setAttribute("aria-expanded", open ? "true" : "false");
  });

  /* ---------- مساحات الصور: إذا الصورة غير موجودة يظهر الكود والوصف ---------- */
  document.querySelectorAll(".ph img, .logo-slot img").forEach(function (img) {
    var box = img.parentElement;
    var miss = function () { box.classList.add("missing"); };
    if (img.complete && img.naturalWidth === 0) miss();
    img.addEventListener("error", miss);
  });

  /* ---------- الكلمة المؤشّرة .ck: يمتد المربع الليموني عند الظهور ---------- */
  document.querySelectorAll(".chk-i").forEach(function (el) { el.outerHTML = '<svg class="chk" viewBox="0 0 32 26" aria-hidden="true"><path d="M3 13 L12 22 L29 3"/></svg>'; });

  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add("on", "in"); io.unobserve(en.target); }
    });
  }, { rootMargin: "0px 0px -8% 0px" });
  document.querySelectorAll(".ck, .reveal").forEach(function (el) { io.observe(el); });

  /* ---------- التأشير الليموني: يمتد مع التصفح ---------- */
  var hls = Array.prototype.slice.call(document.querySelectorAll(".hl"));
  var updateHL = function () {
    var vh = window.innerHeight;
    hls.forEach(function (el) {
      var r = el.getBoundingClientRect();
      // يبدأ عندما تدخل الكلمة أسفل الشاشة ويكتمل عند 55% من ارتفاعها
      var p = (vh * 0.95 - r.top) / (vh * 0.4);
      p = Math.max(0, Math.min(1, p));
      if (el.dataset.static) p = 1;
      el.style.setProperty("--p", p.toFixed(3));
    });
  };
  var ticking = false;
  var onScroll = function () {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () { onScrollHeader(); if (!reduce) updateHL(); ticking = false; });
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  onScrollHeader(); if (reduce) hls.forEach(function (el) { el.style.setProperty("--p", 1); }); else updateHL();

  /* ---------- فلترة الأعمال ---------- */
  var filters = document.querySelector(".filters");
  if (filters) filters.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    filters.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
    var f = b.dataset.f;
    document.querySelectorAll(".case").forEach(function (c) {
      c.hidden = !(f === "all" || (c.dataset.tags || "").indexOf(f) > -1);
    });
  });

  /* شريط المحاور على الموبايل: يبدأ من المحور الحالي */
  var cur = document.querySelector(".axis [aria-current]");
  if (cur) { var ax = cur.parentElement; ax.scrollLeft += cur.getBoundingClientRect().left + cur.offsetWidth / 2 - ax.getBoundingClientRect().left - ax.clientWidth / 2; }

  /* سنة الفوتر */
  var y = document.querySelector("[data-year]"); if (y) y.textContent = new Date().getFullYear();
})();
