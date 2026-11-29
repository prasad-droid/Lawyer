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

  /* ---------- Entrance legal notice: disclaimer, terms & privacy consent ----------
     Shown once per visitor on first entry. Consent is remembered so the notice
     does not reappear on every internal page. ILC.openLegalNotice() can be used
     to reopen it (see the "Review Legal Notice" button on disclaimer.html).
  -------------------------------------------------------------------------------- */
  var legalKey = "ilcLegalConsent_v1";
  var legalModal = null;
  var focusBeforeModal = null;

  function legalNoticeMarkup() {
    return `
<div class="ilc-legal-modal" id="ilcLegalModal" role="dialog" aria-modal="true" aria-labelledby="ilcLegalTitle" aria-describedby="ilcLegalIntro" hidden>
  <div class="ilc-legal-dialog">
    <div class="ilc-legal-header">
      <img class="ilc-legal-brand" src="${base}assets/images/logo/iustitia-mark.svg" alt="" width="42" height="42">
      <div>
        <span class="ilc-legal-eyebrow">Legal notice &middot; please read carefully &middot; scroll to read all</span>
        <h2 id="ilcLegalTitle">Disclaimer &amp; Privacy Policy</h2>
        <p id="ilcLegalIntro">IUSTITIA LAW CHAMBERS LLP &nbsp;&middot;&nbsp; www.iustitialawfirm.com</p>
      </div>
    </div>

    <div class="ilc-legal-body" id="ilcLegalBody">
      <section class="ilc-legal-section" id="ilcLegalDisclaimer" aria-labelledby="ilcDisclaimerTitle">
        <h3 id="ilcDisclaimerTitle">Disclaimer</h3>
        <p>In accordance with the rules and professional conduct regulations of the Bar Council of India, <em>IUSTITIA LAW CHAMBERS LLP</em> does not solicit work or advertise in any manner.</p>
        <p>By accessing this website, <em>www.iustitialawfirm.com</em>, you acknowledge and agree that:</p>
        <ol class="ilc-legal-list">
          <li>You are accessing this website voluntarily, on your own initiative, and without any solicitation, advertisement, invitation or inducement by IUSTITIA LAW CHAMBERS LLP or any of its members.</li>
          <li>The information provided on this website is solely for general informational purposes and should not be construed as legal advice, opinion or consultation.</li>
          <li>The contents of this website, including articles, descriptions and other materials, may not reflect the most recent legal developments and should not be relied upon as a substitute for professional legal advice.</li>
          <li>Accessing, browsing, downloading or using any information from this website does not create or establish an advocate-client relationship between you and IUSTITIA LAW CHAMBERS LLP or any of its members.</li>
          <li>Any reliance upon the information available on this website is entirely at your own discretion and risk. Visitors are advised to seek independent legal advice from a qualified advocate before taking any action based on such information.</li>
          <li>IUSTITIA LAW CHAMBERS LLP shall not be responsible for any loss, damage or consequences arising from reliance upon the information, content or materials available on this website, including any errors, omissions or inaccuracies.</li>
          <li>Links to third-party websites, if any, are provided solely for convenience and informational purposes. Such links shall not be construed as endorsements, recommendations, affiliations or referrals by IUSTITIA LAW CHAMBERS LLP.</li>
          <li>Visitors are advised not to transmit confidential, privileged, commercially sensitive or personal information through the communication facilities available on this website.</li>
          <li>All intellectual property rights in the content, text, design, graphics, logos and other materials appearing on this website belong to IUSTITIA LAW CHAMBERS LLP, unless otherwise stated. Unauthorised reproduction or use is prohibited.</li>
          <li>We respect your privacy. Our Privacy Policy and Terms of Use explain the information we collect, how it is used, the measures adopted to protect it, and your rights regarding your personal information. Visitors are encouraged to review these policies before proceeding.</li>
        </ol>
        <p>By clicking <em>&ldquo;I AGREE &amp; PROCEED&rdquo;</em>, you acknowledge that you have read and understood this disclaimer and voluntarily choose to access this website.</p>
        <p>For further information, please refer to our <button class="ilc-legal-link" type="button" data-legal-jump="ilcLegalPrivacy">Privacy Policy</button> and <button class="ilc-legal-link" type="button" data-legal-jump="ilcLegalTerms">Terms of Use</button>.</p>
      </section>

      <section class="ilc-legal-section" id="ilcLegalTerms" aria-labelledby="ilcTermsTitle">
        <h3 id="ilcTermsTitle">Terms of Use</h3>
        <p>This website is made available for general information only, in accordance with the professional conduct regulations of the Bar Council of India. By using it you agree to the conditions in the Disclaimer above: the chamber does not solicit or advertise work, the content is not legal advice, accessing or using the site does not create an advocate-client relationship, and you should obtain independent advice from a qualified advocate before acting on any information found here.</p>
        <p>Please do not transmit confidential, privileged, commercially sensitive or personal information through the website, and do not reproduce or use the firm&rsquo;s content without authorisation.</p>
      </section>

      <section class="ilc-legal-section" id="ilcLegalPrivacyNotice" aria-labelledby="ilcNoticeTitle">
        <h3 id="ilcNoticeTitle">Privacy notice</h3>
        <p>Information provided may be collected and processed by <em>IUSTITIA LAW CHAMBERS LLP</em> for the purpose of responding to your enquiry and communicating with you, in accordance with our Privacy Policy. Submission of this form does not establish an advocate-client relationship.</p>
        <p>By submitting this form, you acknowledge that the Privacy Policy set out below applies.</p>
      </section>

      <section class="ilc-legal-section" id="ilcLegalPrivacy" aria-labelledby="ilcPrivacyTitle">
        <h3 id="ilcPrivacyTitle">Privacy Policy</h3>
        <p><em>IUSTITIA LAW CHAMBERS LLP</em></p>
        <p><strong>Effective Date:</strong> [Insert Date]</p>

        <div class="ilc-legal-policy-block">
          <h4>1. Introduction</h4>
          <p>IUSTITIA LAW CHAMBERS LLP (&ldquo;IUSTITIA&rdquo;, &ldquo;we&rdquo;, &ldquo;our&rdquo; or &ldquo;us&rdquo;) respects the privacy of visitors accessing our website, www.iustitialawfirm.com.</p>
          <p>This Privacy Policy explains how we collect, use, process, store and protect personal information provided by visitors through our website and other communication channels.</p>
          <p>By accessing or using this website, you acknowledge this Privacy Policy.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>2. Information We Collect</h4>
          <p>We may collect the following categories of information:</p>
          <p><strong>A. Personal Information</strong></p>
          <ul class="ilc-legal-sublist"><li>Full Name</li><li>Mobile Number</li><li>Email Address</li><li>Contact Details</li></ul>
          <p><strong>B. Enquiry Information</strong></p>
          <p>When you submit an enquiry through our website, we may collect:</p>
          <ul class="ilc-legal-sublist"><li>Subject of Enquiry</li><li>General Description of the Legal Matter</li><li>Details or information voluntarily provided in your message.</li></ul>
          <p><strong>C. Technical Information</strong></p>
          <p>We may also collect technical information such as IP address, browser type, device information, operating system and website usage information.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>3. Purpose of Collecting Information</h4>
          <p>The information collected may be used for the following purposes:</p>
          <ul class="ilc-legal-sublist">
            <li>To respond to enquiries and communication requests.</li>
            <li>To communicate with individuals seeking information about our legal services.</li>
            <li>To understand the general nature of enquiries received.</li>
            <li>To maintain and improve website functionality.</li>
            <li>To maintain website security and prevent unauthorised access.</li>
            <li>To comply with applicable legal and regulatory obligations.</li>
          </ul>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>4. Website Enquiry and Contact Forms</h4>
          <p>Visitors may voluntarily submit their information through the contact or enquiry forms available on our website.</p>
          <p>Information submitted through these forms will be used for responding to enquiries and related communication.</p>
          <p>Submission of an enquiry does not automatically create an advocate-client relationship between the visitor and IUSTITIA LAW CHAMBERS LLP or any of its members.</p>
          <p>Visitors are advised not to submit confidential documents, privileged communications, financial account details or sensitive personal information through general website enquiry forms.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>5. Disclosure and Sharing of Information</h4>
          <p>IUSTITIA LAW CHAMBERS LLP does not sell personal information collected through its website.</p>
          <p>Information may be shared with authorised personnel, website hosting providers, technical service providers or other service providers where reasonably necessary for the purposes described in this Policy.</p>
          <p>Information may also be disclosed where required by applicable law, court order or lawful governmental authority.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>6. Data Security</h4>
          <p>We take reasonable security measures to protect personal information against unauthorised access, misuse, alteration, disclosure or destruction.</p>
          <p>However, no method of electronic transmission or storage over the internet can be guaranteed to be completely secure.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>7. Cookies and Website Analytics</h4>
          <p>Our website may use cookies and similar technologies to improve user experience, understand website traffic and maintain website functionality.</p>
          <p>Visitors may manage or disable cookies through their browser settings. Certain website features may not function properly if cookies are disabled.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>8. Data Retention</h4>
          <p>Personal information shall be retained only for as long as reasonably necessary for the purposes for which it was collected, or as required under applicable laws and regulations.</p>
          <p>Where information is no longer required, reasonable steps shall be taken to securely delete or anonymise it.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>9. Third-Party Websites</h4>
          <p>Our website may contain links to third-party websites for informational purposes.</p>
          <p>IUSTITIA LAW CHAMBERS LLP does not control or assume responsibility for the privacy practices, content or policies of such external websites. Visitors are encouraged to review the privacy policies of those websites independently.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>10. Rights of Individuals</h4>
          <p>Subject to applicable laws, individuals may have the right to request access to information concerning their personal data, correction of inaccurate information, erasure of personal data and withdrawal of consent where applicable.</p>
          <p>Requests or grievances relating to personal information may be submitted through the contact details mentioned below.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>11. Confidentiality and Advocate-Client Relationship</h4>
          <p>Information submitted through the general enquiry form does not automatically establish an advocate-client relationship.</p>
          <p>Visitors should refrain from transmitting confidential, privileged, commercially sensitive or case-related documents through unsecured website communication facilities.</p>
          <p>Any professional engagement shall be subject to separate acceptance and applicable professional obligations.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>12. Children&rsquo;s Privacy</h4>
          <p>Our website is not intended to knowingly collect personal information from children through general enquiry facilities without appropriate authorisation and safeguards as required under applicable law.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>13. Amendments to This Policy</h4>
          <p>IUSTITIA LAW CHAMBERS LLP reserves the right to update or modify this Privacy Policy from time to time to reflect changes in applicable laws, regulations, technology or website practices.</p>
          <p>Any revised version shall be published on this website with an updated effective date.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>14. Contact Information</h4>
          <p>For questions, requests or grievances relating to this Privacy Policy or the processing of personal information, please contact:</p>
          <p><strong>IUSTITIA LAW CHAMBERS LLP</strong><br>Website: www.iustitialawfirm.com<br>Email: iustitialawchambers@gmail.com<br>Location: Andheri West, Mumbai, Maharashtra, India.</p>
        </div>

        <div class="ilc-legal-policy-block">
          <h4>15. Governing Law</h4>
          <p>This Privacy Policy shall be governed by the applicable laws of India, including applicable data protection and information technology legislation.</p>
          <p>Subject to applicable law, courts of competent jurisdiction in Mumbai, Maharashtra, shall have jurisdiction over disputes arising in connection with this Policy.</p>
        </div>
      </section>

      <p class="ilc-legal-note"><em>IUSTITIA LAW CHAMBERS LLP</em></p>
    </div>

    <div class="ilc-legal-footer">
      <a class="ilc-legal-more" href="${base}disclaimer.html">Read the full disclaimer &rarr;</a>
      <button class="btn btn--gold ilc-legal-agree" id="ilcLegalAgree" type="button"><span>I AGREE &amp; PROCEED</span></button>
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

  function setBackgroundInert(inert) {
    Array.prototype.forEach.call(document.body.children, function (node) {
      if (node === legalModal || node.nodeName === "SCRIPT") return;
      if (inert) {
        node.setAttribute("aria-hidden", "true");
        if ("inert" in node) node.inert = true;
      } else {
        node.removeAttribute("aria-hidden");
        if ("inert" in node) node.inert = false;
      }
    });
  }

  function closeLegalModal() {
    if (!legalModal || legalModal.hidden) return;
    legalModal.hidden = true;
    document.body.classList.remove("ilc-legal-open");
    setBackgroundInert(false);
    if (focusBeforeModal && focusBeforeModal.focus) focusBeforeModal.focus();
  }

  function showLegalNotice() {
    if (!legalModal) {
      document.body.insertAdjacentHTML("beforeend", legalNoticeMarkup());
      legalModal = document.getElementById("ilcLegalModal");
      var noticeBody = document.getElementById("ilcLegalBody");

      document.getElementById("ilcLegalAgree").addEventListener("click", function () {
        rememberLegalConsent();
        closeLegalModal();
      });

      legalModal.querySelectorAll("[data-legal-jump]").forEach(function (link) {
        link.addEventListener("click", function () {
          var target = document.getElementById(link.getAttribute("data-legal-jump"));
          if (!target || !noticeBody) return;
          var top = target.offsetTop - noticeBody.offsetTop - 12;
          if (noticeBody.scrollTo) {
            noticeBody.scrollTo({ top: top, behavior: reducedMotion ? "auto" : "smooth" });
          } else {
            noticeBody.scrollTop = top;
          }
        });
      });

      // Keep keyboard focus inside the dialog until a choice is made.
      document.addEventListener("keydown", function (event) {
        if (!legalModal || legalModal.hidden || event.key !== "Tab") return;
        var focusable = legalModal.querySelectorAll('a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])');
        if (!focusable.length) return;
        var first = focusable[0];
        var last = focusable[focusable.length - 1];
        if (event.shiftKey && document.activeElement === first) {
          event.preventDefault();
          last.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
          event.preventDefault();
          first.focus();
        }
      });
    }

    focusBeforeModal = document.activeElement;
    legalModal.hidden = false;
    document.body.classList.add("ilc-legal-open");
    setBackgroundInert(true);
    var body = document.getElementById("ilcLegalBody");
    if (body) body.scrollTop = 0;
    document.getElementById("ilcLegalAgree").focus();
  }

  ILC.openLegalNotice = showLegalNotice;

  document.addEventListener("click", function (event) {
    if (event.target.closest && event.target.closest("#reviewLegalNotice")) showLegalNotice();
  });

  if (!hasLegalConsent()) window.setTimeout(showLegalNotice, 200);
})();
