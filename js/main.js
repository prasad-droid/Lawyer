/* ============================================================
   Shared site behaviour: navigation, reveals, contact values,
   WhatsApp link, accessibility helpers.
   ============================================================ */

(function () {
  "use strict";

  var data = window.ILC_DATA || {};
  var base = document.documentElement.getAttribute("data-base") || "";
  var reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  var ILC = window.ILC = {
    base: base,
    reducedMotion: reducedMotion,

    esc: function (value) {
      return String(value == null ? "" : value)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
    },

    list: function (items, tag) {
      if (!items || !items.length) return "";
      var el = tag || "ul";
      return "<" + el + ">" + items.map(function (item) {
        return "<li>" + ILC.esc(item) + "</li>";
      }).join("") + "</" + el + ">";
    },

    personUrl: function (slug) {
      return base + "profiles/" + slug + ".html";
    },

    practiceUrl: function (slug) {
      return base + "practice-areas/" + slug + ".html";
    },

    articleUrl: function (slug) {
      return base + "articles/" + slug + ".html";
    }
  };

  /* ---------- Sticky header state ---------- */
  var header = document.querySelector(".site-header");
  function updateHeader() {
    if (!header) return;
    header.classList.toggle("is-scrolled", window.scrollY > 24);
  }
  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });

  /* ---------- Mobile navigation ---------- */
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("primaryNav");

  function closeMenu() {
    if (!toggle || !nav) return;
    toggle.setAttribute("aria-expanded", "false");
    toggle.setAttribute("aria-label", "Open navigation menu");
    nav.classList.remove("is-open");
    document.body.classList.remove("menu-open");
  }

  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      toggle.setAttribute("aria-label", open ? "Open navigation menu" : "Close navigation menu");
      nav.classList.toggle("is-open", !open);
      document.body.classList.toggle("menu-open", !open);
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) closeMenu();
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeMenu();
    });

    window.addEventListener("resize", function () {
      if (window.innerWidth > 980) closeMenu();
    });
  }

  /* ---------- Current page indicator ---------- */
  var current = (window.location.pathname.split("/").pop() || "index.html").toLowerCase();
  var parentFolder = (window.location.pathname.split("/").slice(-2)[0] || "").toLowerCase();
  var navLinks = document.querySelectorAll(".primary-nav a[href]");
  navLinks.forEach(function (link) {
    var href = (link.getAttribute("href") || "").split("/").pop().split("#")[0].toLowerCase();
    var isCurrent = href === current ||
      (parentFolder === "profiles" && href === "team.html") ||
      (parentFolder === "practice-areas" && href === "practice-areas.html") ||
      (parentFolder === "articles" && href === "publications.html");
    if (isCurrent) {
      link.setAttribute("aria-current", "page");
    }
  });

  /* ---------- Contact details from single data source ---------- */
  var contact = data.contact || {};
  document.querySelectorAll("[data-contact]").forEach(function (node) {
    var key = node.getAttribute("data-contact");
    if (contact[key] != null) node.textContent = contact[key];
  });

  document.querySelectorAll("[data-contact-href]").forEach(function (node) {
    var key = node.getAttribute("data-contact-href");
    if (key === "email" && contact.email) {
      node.setAttribute("href", "mailto:" + contact.email);
    }
  });

  /* ---------- WhatsApp (configurable number in js/data.js) ---------- */
  var whatsapp = document.getElementById("whatsappLink");
  if (whatsapp) {
    var number = String(contact.whatsapp || "").replace(/\D/g, "");
    var message = encodeURIComponent(contact.whatsappMessage || "Hello, I would like to enquire about legal services.");
    if (number.length >= 8) {
      whatsapp.setAttribute("href", "https://wa.me/" + number + "?text=" + message);
      whatsapp.setAttribute("target", "_blank");
      whatsapp.setAttribute("rel", "noopener noreferrer");
      whatsapp.setAttribute("data-tip", "Enquire on WhatsApp");
    } else {
      whatsapp.setAttribute("href", base + "contact.html");
      whatsapp.setAttribute("data-tip", "WhatsApp number to be configured");
    }
  }

  /* ---------- Scroll reveals ---------- */
  var revealNodes = document.querySelectorAll("[data-reveal]");
  var observer = null;

  if (revealNodes.length && !reducedMotion && "IntersectionObserver" in window) {
    document.body.classList.add("js-reveal");
    observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var delay = entry.target.getAttribute("data-delay");
        if (delay) entry.target.style.setProperty("--reveal-delay", delay + "ms");
        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });

    revealNodes.forEach(function (node) { observer.observe(node); });
  } else {
    revealNodes.forEach(function (node) { node.classList.add("is-visible"); });
  }

  // Cards rendered later from data.js are registered through this helper.
  ILC.observeReveal = function (node) {
    if (!node) return;
    if (observer) observer.observe(node);
    else node.classList.add("is-visible");
  };

  /* ---------- Copyright year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (node) {
    node.textContent = String(new Date().getFullYear());
  });

  /* ---------- Smooth anchor scrolling with sticky-header offset ---------- */
  document.querySelectorAll('a[href^="#"]').forEach(function (link) {
    link.addEventListener("click", function (event) {
      var id = link.getAttribute("href");
      if (!id || id === "#") return;
      var target = document.querySelector(id);
      if (!target) return;
      event.preventDefault();
      var offset = (header ? header.offsetHeight : 0) + 12;
      var top = target.getBoundingClientRect().top + window.scrollY - offset;
      window.scrollTo({ top: top, behavior: reducedMotion ? "auto" : "smooth" });
    });
  });

  /* ---------- Entrance legal notice: bottom summary bar ----------
     Shown once per visitor on first entry. Full text lives on the
     Disclaimer and Privacy Policy pages linked from the bar.
  ------------------------------------------------------------------ */
  var legalKey = "ilcLegalConsent_v1";
  var legalBanner = null;

  function legalBannerMarkup() {
    return `    <div class="ilc-legal-banner" id="ilcLegalBanner" role="region" aria-label="Legal notice" hidden>
  <div class="ilc-legal-banner__inner">
    <img class="ilc-legal-banner__mark" src="${base}assets/images/logo/iustitia-mark.svg" alt="" width="38" height="38">
    <div class="ilc-legal-banner__text">
      <span class="ilc-legal-banner__eyebrow">Legal notice &middot; please read</span>
      <h2 class="ilc-legal-banner__title">Disclaimer &amp; Privacy Policy</h2>
      <p class="ilc-legal-banner__summary">In accordance with Bar Council of India rules, we do not solicit work or advertise. This website is for general information only, is not legal advice, and does not create an advocate-client relationship. Please do not send confidential information and seek independent advice before acting. Our <a href="${base}privacy.html">Privacy Policy</a> applies.</p>
    </div>
    <div class="ilc-legal-banner__actions">
      <div class="ilc-legal-banner__links">
        <a href="${base}disclaimer.html">Full Disclaimer &rarr;</a>
        <a href="${base}privacy.html">Privacy Policy &rarr;</a>
      </div>
      <button class="btn btn--small ilc-legal-agree" id="ilcLegalAgree" type="button"><span>I AGREE &amp; PROCEED</span></button>
    </div>
  </div>
</div>`;
  }

  function hasLegalConsent() {
    try {
      if (window.localStorage && localStorage.getItem(legalKey) === "accepted") return true;
    } catch (e) { /* storage unavailable */ }
    try {
      if (window.sessionStorage && sessionStorage.getItem(legalKey) === "accepted") return true;
    } catch (e) { /* storage unavailable */ }
    return document.cookie.indexOf("ilcLegalConsent=accepted") !== -1;
  }

  function rememberLegalConsent() {
    try {
      if (window.localStorage) localStorage.setItem(legalKey, "accepted");
    } catch (e) { /* storage unavailable */ }
    try {
      if (window.sessionStorage) sessionStorage.setItem(legalKey, "accepted");
    } catch (e) { /* storage unavailable */ }
    document.cookie = "ilcLegalConsent=accepted; path=/; max-age=31536000; SameSite=Lax";
  }

  function showLegalNotice() {
    if (!legalBanner) {
      document.body.insertAdjacentHTML("beforeend", legalBannerMarkup());
      legalBanner = document.getElementById("ilcLegalBanner");
      document.getElementById("ilcLegalAgree").addEventListener("click", function () {
        rememberLegalConsent();
        legalBanner.hidden = true;
        document.body.classList.remove("ilc-legal-visible");
      });
    }
    legalBanner.hidden = false;
    document.body.classList.add("ilc-legal-visible");
  }

  ILC.openLegalNotice = showLegalNotice;

  document.addEventListener("click", function (event) {
    if (event.target.closest && event.target.closest("#reviewLegalNotice")) showLegalNotice();
  });

  if (!hasLegalConsent()) window.setTimeout(showLegalNotice, 200);

  /* ---------- Loading screen ---------- */
  // Hide loading screen after page finishes loading
  window.addEventListener("load", function () {
    document.body.classList.add("loaded");
  });

})();