/* Renders publication entries from js/data.js. */

(function () {
  "use strict";

  var ILC = window.ILC;
  var articles = (window.ILC_DATA && window.ILC_DATA.articles) || [];

  function row(article) {
    return '<article class="article-card" data-reveal>' +
      '<div class="article-card__meta">' + ILC.esc(article.category) +
        '<span>' + ILC.esc(article.date) + '</span>' +
      '</div>' +
      '<div>' +
        '<h3><a href="' + ILC.esc(ILC.articleUrl(article.slug)) + '">' + ILC.esc(article.title) + '</a></h3>' +
        '<p>' + ILC.esc(article.summary) + '</p>' +
        '<a class="text-link" href="' + ILC.esc(ILC.articleUrl(article.slug)) + '">Read Article <span class="arrow" aria-hidden="true">→</span></a>' +
      '</div>' +
      '<span class="article-card__arrow" aria-hidden="true">→</span>' +
    '</article>';
  }

  function mount(id, limit) {
    var node = document.getElementById(id);
    if (!node) return;
    var items = limit ? articles.slice(0, limit) : articles;
    if (!items.length) {
      node.innerHTML = '<p class="empty-state">No publications are listed at this time. More entries will be added in future.</p>';
      return;
    }
    node.innerHTML = items.map(row).join("");
    if (window.ILC.observeReveal) node.querySelectorAll("[data-reveal]").forEach(window.ILC.observeReveal);
  }

  mount("publicationsList");
  mount("homePublications", 3);
})();
