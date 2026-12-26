/* The credits: two figures, and the list spits out a few last things. */
(function () {
  "use strict";
  document.querySelectorAll("[data-fig]").forEach(function (e) { e.appendChild(Site.figure(e.dataset.fig, 2)); });
  Life.first(document.getElementById("roll"), ["lilies_a", "lilies_b", "sword_basic", "potion_health", "sheep", "halberd", "lilies_a", "goldkey", "potion_mana", "shield_a"], .1);
})();
