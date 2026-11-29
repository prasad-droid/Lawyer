/* Renders every office address on the homepage from js/data.js. */

(function () {
  "use strict";

  var ILC = window.ILC;
  var offices = (window.ILC_DATA && window.ILC_DATA.offices) || [];
  var node = document.getElementById("homeOfficesGrid");
  if (!node) return;

  if (!offices.length) {
    node.innerHTML = '<p class="empty-state">No offices are listed at this time.</p>';
    return;
  }

  node.innerHTML = offices.map(function (office) {
    return '<article class="office-card" data-reveal>' +
      '<h3>' + ILC.esc(office.name) + '</h3>' +
      '<address>' + ILC.esc(office.address) + '</address>' +
      '<a class="text-link" href="' + ILC.base + 'contact.html#offices">Map &amp; Directions <span class="arrow" aria-hidden="true">→</span></a>' +
    '</article>';
  }).join("");

  if (ILC.observeReveal) node.querySelectorAll("[data-reveal]").forEach(ILC.observeReveal);
})();
