/* Sozala — site behaviour. No dependencies, no trackers, no inline code (strict CSP). */
(function () {
  "use strict";

  /* ------------------------------------------------------------------
     CONTACT SETTINGS — fill these in, nothing else needs to change.
     whatsapp: international format, digits only, e.g. "213550000000"
     email:    e.g. "contact@sozala.dz"
     If both are empty, the form copies the message and opens Instagram DMs.
     ------------------------------------------------------------------ */
  var CONTACT = Object.freeze({
    whatsapp: "213798889611",
    email: "",
    instagram: "sozalamarketing"
  });

  var doc = document.documentElement;
  doc.classList.add("js");
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------------- i18n ---------------- */
  var DICT = window.SOZALA_I18N || { fr: {}, en: {}, ar: {} };
  var SUPPORTED = ["fr", "en", "ar"];
  var textNodes = Array.prototype.slice.call(document.querySelectorAll("[data-i18n]"));
  var ariaNodes = Array.prototype.slice.call(document.querySelectorAll("[data-i18n-aria]"));
  var original = new Map();
  textNodes.forEach(function (el) { original.set(el, el.textContent); });
  ariaNodes.forEach(function (el) { original.set(el.getAttribute("data-i18n-aria") + "@aria", el.getAttribute("aria-label")); });
  var current = "fr";
  var onLangChange = function () {};

  function t(key) {
    var d = DICT[current] || {};
    if (Object.prototype.hasOwnProperty.call(d, key)) return d[key];
    return (DICT.fr && DICT.fr[key]) || "";
  }

  function setLang(lang, persist) {
    if (SUPPORTED.indexOf(lang) === -1) lang = "fr";
    current = lang;
    var d = DICT[lang] || {};
    textNodes.forEach(function (el) {
      var k = el.getAttribute("data-i18n");
      var v = lang !== "fr" && Object.prototype.hasOwnProperty.call(d, k) ? d[k] : original.get(el);
      if (typeof v === "string") el.textContent = v;
    });
    ariaNodes.forEach(function (el) {
      var k = el.getAttribute("data-i18n-aria");
      var v = lang !== "fr" && Object.prototype.hasOwnProperty.call(d, k) ? d[k] : original.get(k + "@aria");
      if (typeof v === "string") el.setAttribute("aria-label", v);
    });
    doc.lang = lang;
    doc.dir = lang === "ar" ? "rtl" : "ltr";
    document.title = t("meta.title");
    document.querySelectorAll(".lang button").forEach(function (b) {
      b.setAttribute("aria-pressed", String(b.getAttribute("data-lang") === lang));
    });
    onLangChange();
    if (persist) {
      try { localStorage.setItem("sozala-lang", lang); } catch (e) { /* storage blocked */ }
    }
  }

  (function initLang() {
    var fromUrl = null;
    try { fromUrl = new URLSearchParams(location.search).get("lang"); } catch (e) { /* noop */ }
    var stored = null;
    try { stored = localStorage.getItem("sozala-lang"); } catch (e) { /* noop */ }
    var lang = fromUrl || stored || "fr";
    if (lang !== "fr") setLang(lang, false);
  })();

  document.querySelectorAll(".lang button").forEach(function (b) {
    b.addEventListener("click", function () { setLang(b.getAttribute("data-lang"), true); });
  });

  /* ---------------- Header ---------------- */
  var hdr = document.querySelector(".hdr");
  var fab = document.querySelector(".wa-fab");
  var lastY = window.scrollY;
  var ticking = false;
  function onScroll() {
    var y = window.scrollY;
    hdr.classList.toggle("is-solid", y > 24);
    if (fab) fab.classList.toggle("is-shown", y > window.innerHeight * 0.8);
    var menuOpen = !!nav && nav.classList.contains("is-open");
    hdr.classList.toggle("is-hidden", !menuOpen && y > 400 && y > lastY + 4);
    if (y < lastY - 4 || y < 400) hdr.classList.remove("is-hidden");
    lastY = y;
    ticking = false;
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { window.requestAnimationFrame(onScroll); ticking = true; }
  }, { passive: true });

  /* ---------------- Mobile menu ---------------- */
  var nav = document.getElementById("nav");
  var burger = document.querySelector(".burger");
  function setMenu(open) {
    if (!nav || !burger) return;
    nav.classList.toggle("is-open", open);
    burger.setAttribute("aria-expanded", String(open));
    hdr.classList.toggle("menu-open", open);
    document.body.style.overflow = open ? "hidden" : "";
    if (open) {
      var first = nav.querySelector("a, button");
      if (first) first.focus();
    }
  }
  if (burger) burger.addEventListener("click", function () { setMenu(!nav.classList.contains("is-open")); });
  if (nav) nav.addEventListener("click", function (e) {
    if (e.target.closest("a")) setMenu(false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && nav && nav.classList.contains("is-open")) { setMenu(false); burger.focus(); }
  });
  window.matchMedia("(min-width: 901px)").addEventListener("change", function (m) { if (m.matches) setMenu(false); });

  /* ---------------- Active section in nav ---------------- */
  var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav ul a[href^="#"]'));
  if ("IntersectionObserver" in window) {
    var secObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var id = "#" + en.target.id;
        navLinks.forEach(function (a) { a.classList.toggle("is-active", a.getAttribute("href") === id); });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    navLinks.forEach(function (a) {
      var s = document.querySelector(a.getAttribute("href"));
      if (s) secObs.observe(s);
    });
    var heroSec = document.getElementById("accueil");
    if (heroSec) secObs.observe(heroSec);
  }

  /* ---------------- Reveal on scroll ---------------- */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var revObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          var el = en.target;
          var siblings = Array.prototype.indexOf.call(el.parentNode.children, el);
          el.style.transitionDelay = Math.min(siblings, 6) * 60 + "ms";
          el.classList.add("is-in");
          revObs.unobserve(el);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.05 });
    reveals.forEach(function (el) { revObs.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("is-in"); });
  }

  /* ---------------- Animated figures ---------------- */
  var LOCALES = { fr: "fr-FR", en: "en-GB", ar: "fr-FR" }; // Arabic UI keeps Latin digits for figures
  function formatFig(el, v) {
    var loc = LOCALES[current] || "fr-FR";
    var f = el.getAttribute("data-fmt");
    var out;
    if (f === "eur") out = new Intl.NumberFormat(loc, { style: "currency", currency: "EUR", minimumFractionDigits: 2, maximumFractionDigits: 2 }).format(v);
    else if (f === "eur0") out = new Intl.NumberFormat(loc, { style: "currency", currency: "EUR", maximumFractionDigits: 0 }).format(v);
    else if (f === "pct") out = new Intl.NumberFormat(loc, { minimumFractionDigits: 2, maximumFractionDigits: 2 }).format(v) + (loc === "fr-FR" ? "\u202f%" : "%");
    else if (f === "m") out = new Intl.NumberFormat(loc, { minimumFractionDigits: 1, maximumFractionDigits: 1 }).format(v) + " M";
    else out = new Intl.NumberFormat(loc).format(Math.round(v));
    if (el.hasAttribute("data-plus")) out += "+";
    return out;
  }
  function finalFig(el) { el.textContent = formatFig(el, parseFloat(el.getAttribute("data-count")) || 0); el.dataset.done = "1"; }
  function runCounter(el) {
    var target = parseFloat(el.getAttribute("data-count")) || 0;
    if (reduceMotion) { finalFig(el); return; }
    var start = null, dur = 1600;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      if (p < 1) { el.textContent = formatFig(el, target * eased); requestAnimationFrame(step); }
      else finalFig(el);
    }
    requestAnimationFrame(step);
  }
  var counters = Array.prototype.slice.call(document.querySelectorAll("[data-count]"));
  counters.forEach(function (el) { el.textContent = formatFig(el, 0); });
  if ("IntersectionObserver" in window) {
    var figObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { figObs.unobserve(en.target); setTimeout(function () { runCounter(en.target); }, 250); }
      });
    }, { threshold: 0.4 });
    counters.forEach(function (el) { figObs.observe(el); });
  } else { counters.forEach(finalFig); }
  onLangChange = function () { counters.forEach(function (el) { if (el.dataset.done) finalFig(el); }); };

  /* ---------------- Year ---------------- */
  document.querySelectorAll(".js-year").forEach(function (el) { el.textContent = String(new Date().getFullYear()); });

  /* ---------------- Direct contact links ---------------- */
  var waDigits = String(CONTACT.whatsapp || "").replace(/\D/g, "");
  var emailOk = /^[^\s@<>()"']+@[^\s@<>()"']+\.[a-z]{2,}$/i.test(CONTACT.email || "");
  if (waDigits.length >= 9) {
    document.querySelectorAll(".js-wa").forEach(function (el) {
      var a = el.tagName === "A" ? el : el.querySelector("a");
      if (a) a.href = "https://wa.me/" + waDigits;
      el.hidden = false;
    });
  }
  if (emailOk) {
    var mli = document.querySelector(".js-mail");
    var ma = mli.querySelector("a");
    ma.href = "mailto:" + CONTACT.email;
    ma.textContent = CONTACT.email;
    mli.hidden = false;
  }

  /* ---------------- Lead form ---------------- */
  var form = document.getElementById("lead-form");
  if (!form) return;
  var status = form.querySelector(".form__status");
  var loadedAt = Date.now();
  var lastSent = 0;

  function clean(v, max) {
    return String(v || "")
      .replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F‪-‮⁦-⁩]/g, "")
      .replace(/[<>]/g, "")
      .trim()
      .slice(0, max);
  }

  function setStatus(msg, isError) {
    status.textContent = msg;
    status.classList.toggle("is-error", !!isError);
  }

  function validate() {
    var ok = true;
    form.querySelectorAll(".field").forEach(function (f) { f.classList.remove("is-invalid"); });
    form.querySelectorAll("[required]").forEach(function (el) {
      if (!clean(el.value, 2000)) { el.closest(".field").classList.add("is-invalid"); ok = false; }
    });
    var phone = form.elements.phone;
    if (phone && phone.value && !/^[0-9+\s().-]{8,20}$/.test(phone.value)) {
      phone.closest(".field").classList.add("is-invalid"); ok = false;
    }
    return ok;
  }

  function openExternal(url) {
    var a = document.createElement("a");
    a.href = url;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
    document.body.appendChild(a);
    a.click();
    a.remove();
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    // Bot traps: hidden honeypot filled, or submitted faster than a human could.
    if (form.elements.website.value || Date.now() - loadedAt < 1500) { return; }
    if (Date.now() - lastSent < 20000) { setStatus(t("msg.rate"), true); return; }
    if (!validate()) {
      var names = Array.prototype.map.call(form.querySelectorAll(".field.is-invalid"), function (f) {
        var l = f.querySelector("label, legend");
        return l ? l.textContent.trim() : "";
      }).filter(Boolean);
      setStatus(t("msg.invalid") + (names.length ? " (" + names.join(", ") + ")" : ""), true);
      var firstBad = form.querySelector(".is-invalid input, .is-invalid select, .is-invalid textarea");
      if (firstBad) firstBad.focus();
      return;
    }

    var lines = [t(form.getAttribute("data-intro") || "msg.intro"), ""];
    var longText = "";
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.name || el.name === "website" || el.type === "submit") return;
      if ((el.type === "radio" || el.type === "checkbox") && !el.checked) return;
      var val = el.tagName === "SELECT" ? (el.value ? el.options[el.selectedIndex].textContent : "") : el.value;
      val = clean(val, el.tagName === "TEXTAREA" ? 1200 : 120);
      if (!val) return;
      if (el.tagName === "TEXTAREA") { longText = val; return; }
      var field = el.closest(".field");
      var lab = field ? field.querySelector("label, legend") : null;
      var name = el.type === "radio" && lab && lab.tagName !== "LEGEND" ? field.querySelector("legend") : lab;
      lines.push("• " + clean(name ? name.textContent : el.name, 50) + " : " + val);
    });
    if (longText) lines.push("", longText);
    var text = lines.join("\n");

    lastSent = Date.now();

    if (waDigits.length >= 9) {
      openExternal("https://wa.me/" + waDigits + "?text=" + encodeURIComponent(text));
      setStatus(t("msg.wa"));
    } else if (emailOk) {
      var subject = "Sozala — " + clean(form.elements.brand.value, 80);
      window.location.href = "mailto:" + CONTACT.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(text);
      setStatus(t("msg.mail"));
    } else {
      var done = function () { setStatus(t("msg.ig")); };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, done);
      } else { done(); }
      openExternal("https://ig.me/m/" + encodeURIComponent(CONTACT.instagram));
    }
    form.reset();
    loadedAt = Date.now();
  });
})();
