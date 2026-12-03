/* Renders clean-URL detail pages from js/data.js.
   Each generated stub sets window.ILC_PAGE = { type, slug }. */

(function () {
  "use strict";

  var ILC = window.ILC;
  var data = window.ILC_DATA || {};
  var page = window.ILC_PAGE || {};
  var root = document.getElementById("detailRoot");
  if (!root || !page.type || !page.slug) return;

  var collection = page.type === "profile" ? data.team
    : page.type === "practice" ? data.practiceAreas
    : page.type === "article" ? data.articles
    : [];

  var item = (collection || []).find(function (entry) { return entry.slug === page.slug; });

  function setMeta(title, description) {
    document.title = title + " | Iustitia Law Chambers LLP";
    var meta = document.querySelector('meta[name="description"]');
    if (meta) meta.setAttribute("content", description);
    var ogTitle = document.querySelector('meta[property="og:title"]');
    if (ogTitle) ogTitle.setAttribute("content", title + " | Iustitia Law Chambers LLP");
    var ogDesc = document.querySelector('meta[property="og:description"]');
    if (ogDesc) ogDesc.setAttribute("content", description);
  }

  function section(title, content) {
    if (!content) return "";
    return '<section class="profile-block"><h2>' + ILC.esc(title) + '</h2>' + content + '</section>';
  }

  function paragraphs(items) {
    if (!items || !items.length) return "";
    return items.map(function (text) { return "<p>" + ILC.esc(text) + "</p>"; }).join("");
  }

  function renderProfile(p) {
    setMeta(p.name + " — " + p.designation, p.intro);
    var facts = [
      ["Designation", p.designation],
      ["Location", p.location],
      ["Experience", p.experience],
      ["Enrolment", p.enrolment],
      ["Languages", p.languages && p.languages.length ? p.languages.join(", ") : null],
      ["Email", p.email ? '<a href="mailto:' + ILC.esc(p.email) + '">' + ILC.esc(p.email) + '</a>' : null],
      ["Phone", p.phone ? '<a href="tel:' + ILC.esc(String(p.phone).replace(/\s+/g, "")) + '">' + ILC.esc(p.phone) + '</a>' : null]
    ].filter(function (pair) { return !!pair[1]; });

    var factHtml = facts.map(function (pair) {
      var value = pair[0] === "Email" || pair[0] === "Phone" ? pair[1] : ILC.esc(pair[1]);
      return "<div><dt>" + ILC.esc(pair[0]) + "</dt><dd>" + value + "</dd></div>";
    }).join("");

    var entertainment = "";
    if (p.entertainment) {
      entertainment =
        "<h3>Film, Media &amp; Entertainment</h3>" +
        paragraphs([p.entertainment.intro]) +
        '<h3 style="margin-top:1.6rem">Selected Film &amp; Entertainment Projects</h3>' +
        "<ul>" + p.entertainment.projects.map(function (project) {
          return "<li><strong>" + ILC.esc(project.title) + "</strong> — " + ILC.esc(project.detail) + "</li>";
        }).join("") + "</ul>" +
        '<h3 style="margin-top:1.6rem">Entertainment Industry Practice Areas</h3>' +
        ILC.list(p.entertainment.areas);
    }

    var html =
      '<a class="back-link" href="' + ILC.base + 'team.html"><span aria-hidden="true">←</span> Back to Our Team</a>' +
      '<div class="profile-layout">' +
        '<figure class="profile-portrait">' +
          '<img src="' + ILC.esc(ILC.base + "assets/images/team/" + p.portrait) + '" alt="Professional portrait of ' + ILC.esc(p.name) + '" width="800" height="1000">' +
          '<figcaption>' + ILC.esc(p.category === "intern" ? "Law Intern" : "Legal Team") + '</figcaption>' +
        '</figure>' +
        '<div>' +
          '<header class="profile-header">' +
            '<span class="eyebrow">' + ILC.esc(p.category === "leadership" ? "Leadership" : p.category === "intern" ? "Intern" : "Associates") + '</span>' +
            '<h1 style="margin-top:1.2rem">' + ILC.esc(p.name) + '</h1>' +
            '<p class="role">' + ILC.esc(p.designation) + '</p>' +
          '</header>' +
          (factHtml ? '<dl class="profile-facts">' + factHtml + '</dl>' : "") +
          section("Professional Biography", paragraphs(p.biography)) +
          section("Areas of Practice", p.focus ? ILC.list(p.focus) : "") +
          section("Educational Qualifications", p.qualifications ? ILC.list(p.qualifications) : "") +
          section("Courts & Judicial Forums", p.forums ? ILC.list(p.forums) : "") +
          section("Additional Information", entertainment + paragraphs(p.additional)) +
          section("Previous Professional Experience", p.previousExperience ? paragraphs(p.previousExperience) : "") +
        '</div>' +
      '</div>' +
      '<div style="margin-top:3.5rem"><a class="btn btn--gold" href="' + ILC.base + 'contact.html"><span>Contact the Chamber</span></a></div>';

    return html;
  }

  function renderPractice(area) {
    setMeta(area.title, area.description);
    return '<a class="back-link" href="' + ILC.base + 'practice-areas.html"><span aria-hidden="true">←</span> Back to Practice Areas</a>' +
      '<div class="detail-grid">' +
        '<div>' +
          '<h1>' + ILC.esc(area.title) + '</h1>' +
          '<hr class="gold-rule">' +
          paragraphs(area.body) +
        '</div>' +
        '<aside class="detail-aside">' +
          '<h2>Services listed</h2>' +
          ILC.list(area.services) +
          '<hr class="divider">' +
          '<a class="text-link" href="' + ILC.base + 'contact.html">Enquire About This Area <span class="arrow" aria-hidden="true">→</span></a>' +
        '</aside>' +
      '</div>';
  }

  function renderArticle(article) {
    setMeta(article.title, article.summary);
    return '<a class="back-link" href="' + ILC.base + 'publications.html"><span aria-hidden="true">←</span> Back to Publications</a>' +
      '<div class="section-intro">' +
        '<h1>' + ILC.esc(article.title) + '</h1>' +
        '<p class="article-card__meta" style="margin-top:1.3rem">' + ILC.esc(article.category) + '<span>' + ILC.esc(article.date) + '</span></p>' +
        '<hr class="gold-rule">' +
        paragraphs(article.body) +
        '<hr class="divider">' +
        '<p class="muted" style="font-size:0.85rem">Information on this page is general and does not create an advocate-client relationship.</p>' +
      '</div>';
  }

  if (!item) {
    setMeta("Content Not Available", "The requested page is not available.");
    root.innerHTML = '<a class="back-link" href="' + ILC.base + 'index.html"><span aria-hidden="true">←</span> Back to Home</a>' +
      '<h1>Content not available</h1><p class="muted">The requested content is not available. Please return to the relevant section.</p>';
    return;
  }

  root.innerHTML = page.type === "profile" ? renderProfile(item)
    : page.type === "practice" ? renderPractice(item)
    : renderArticle(item);

  // Content is inserted after the initial reveal pass.
  if (window.ILC.observeReveal) {
    root.querySelectorAll("[data-reveal]").forEach(window.ILC.observeReveal);
  }
})();
