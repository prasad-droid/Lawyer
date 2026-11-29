/* Renders practice-area cards from js/data.js. */

(function () {
  "use strict";

  var ILC = window.ILC;
  var areas = (window.ILC_DATA && window.ILC_DATA.practiceAreas) || [];

  function card(area, index) {
    var icon = area.icon || "fa-scale-balanced";
    return '<article class="card" data-reveal>' +
      '<span class="card__index">' + String(index + 1).padStart(2, "0") + '</span>' +
      '<i class="fa-solid ' + ILC.esc(icon) + ' card__icon" aria-hidden="true"></i>' +
      '<h3>' + ILC.esc(area.title) + '</h3>' +
      '<p>' + ILC.esc(area.description) + '</p>' +
      '<a class="text-link" href="' + ILC.esc(ILC.practiceUrl(area.slug)) + '">Learn More <span class="arrow" aria-hidden="true">→</span></a>' +
    '</article>';
  }

  function mount(id, list, limit) {
    var node = document.getElementById(id);
    if (!node) return;
    var items = (list || areas);
    if (limit) items = items.slice(0, limit);
    if (!items.length) {
      node.innerHTML = '<p class="empty-state">No practice areas are listed at this time.</p>';
      return;
    }
    node.innerHTML = items.map(card).join("");
    if (window.ILC.observeReveal) node.querySelectorAll("[data-reveal]").forEach(window.ILC.observeReveal);
  }

  mount("practiceGrid");
  mount("homePracticeGrid", areas, 3);
})();
