/* Renders the team directory and the homepage leadership preview
   from js/data.js. No profile facts are hard-coded here. */

(function () {
  "use strict";

  var ILC = window.ILC;
  var team = (window.ILC_DATA && window.ILC_DATA.team) || [];

  function card(person) {
    var image = ILC.base + "assets/images/team/" + person.portrait;
    var badge = person.category === "intern"
      ? '<span class="person-card__badge">Intern</span>'
      : "";
    var meta = person.specialization || person.location || "";

    return '<article class="person-card" data-reveal>' +
      '<div class="person-card__media">' + badge +
        '<img src="' + ILC.esc(image) + '" alt="Professional portrait of ' + ILC.esc(person.name) + '" loading="lazy" width="800" height="1000">' +
      '</div>' +
      '<div class="person-card__body">' +
        '<span class="person-card__role">' + ILC.esc(person.designation) + '</span>' +
        '<h3>' + ILC.esc(person.name) + '</h3>' +
        '<p class="person-card__meta">' + ILC.esc(meta) + '</p>' +
        '<a class="text-link" href="' + ILC.esc(ILC.personUrl(person.slug)) + '">View Profile <span class="arrow" aria-hidden="true">→</span></a>' +
      '</div>' +
    '</article>';
  }

  function mount(id, people, limit) {
    var node = document.getElementById(id);
    if (!node) return;
    var list = limit ? people.slice(0, limit) : people;
    if (!list.length) {
      node.innerHTML = '<p class="empty-state">No team members are listed at this time.</p>';
      return;
    }
    node.innerHTML = list.map(card).join("");
    node.querySelectorAll("[data-reveal]").forEach(function (el, index) {
      el.setAttribute("data-delay", String(index % 3 * 90));
    });
    // Reveal nodes created after the observer has run need observing.
    if (window.ILC.observeReveal) node.querySelectorAll("[data-reveal]").forEach(window.ILC.observeReveal);
  }

  mount("homeLeadershipGrid", team.filter(function (p) { return p.category === "leadership"; }), 3);
  mount("leadershipGrid", team.filter(function (p) { return p.category === "leadership"; }));
  mount("associatesGrid", team.filter(function (p) { return p.category === "associate"; }));
  mount("internGrid", team.filter(function (p) { return p.category === "intern"; }));
})();
