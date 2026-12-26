/* The home page: the start screen of the game as a living picture, the film and the island. */
(function () {
  "use strict";
  var root = document.documentElement, $ = function (id) { return document.getElementById(id); };

  /* --- the start screen: same layers as in the game ---------------- */
  var LAYERS = [["sky", -20, -6, 1], ["lands", -30, 29, 2.4], ["mist", -50, 112, 4], ["traveler", 62, 54, 5], ["front", -20, 76, 5], ["arch", -5, -10, 6.5]];
  var canvas = $("scene"), g = canvas.getContext("2d"), art = {}, waiting = 0, W = 320, H = 180;
  var from = { x: 0, y: 0 }, last = 0;
  function load(name, src) { var i = new Image(); waiting++; i.onload = i.onerror = function () { if (!--waiting) requestAnimationFrame(frame); }; i.src = src; art[name] = i; }
  LAYERS.forEach(function (l) {
    load(l[0], l[0] === "traveler" ? "assets/hero/traveler.png" : "assets/hero/night/" + l[0] + ".png");
  });
  function size() {
    var b = canvas.parentElement.getBoundingClientRect(), s = Math.max(1, Math.ceil(Math.max(b.width / 320, b.height / 182)));
    W = Math.ceil(b.width / s); H = Math.ceil(b.height / s);
    canvas.width = W; canvas.height = H;
    canvas.style.width = W * s + "px"; canvas.style.height = H * s + "px";
    /* wide screens see the whole picture, narrow ones follow the traveler */
    from.x = Math.min(320 - W, Math.max(0, 152 - W / 2)); from.y = Math.max(0, 180 - H);
    root.style.setProperty("--px", s + "px");
    paint(last);
  }
  function paint(t) {
    if (waiting) return;
    var sx = Math.sin(t * .16) * .7, sy = Math.sin(t * .11) * .21;
    LAYERS.forEach(function (l) {
      var i = art[l[0]], x = Math.round(l[1] + sx * l[3] - from.x), y = Math.round(l[2] + sy * l[3] - from.y);
      if (l[0] === "mist") { x += Math.round(Math.sin(t * .07) * 20); g.globalAlpha *= .4; g.drawImage(i, x, y); g.globalAlpha /= .4; return; }
      if (l[0] === "traveler") { var w = i.width / 6; g.drawImage(i, Math.floor(t * 8) % 6 * w, 0, w, i.height, x, y, w, i.height); return; }
      g.drawImage(i, x, y);
    });
  }
  var drawn = 0;
  function frame(ms) {
    if (ms - drawn > 80) { drawn = ms; if (!Site.calm.matches) last = ms / 1000; if (scrollY < innerHeight) paint(last); }
    requestAnimationFrame(frame);
  }
  addEventListener("resize", size); size();

  /* --- the film -------------------------------------------------------------------------- */
  var SHOTS = ["walk", "potion", "kill", "nobody", "traveler"], shot = 0, pic = $("film-pic"), dots = $("film-dots");
  SHOTS.forEach(function (s) { var i = new Image(); i.src = "assets/film/" + s + ".webp"; i.alt = ""; i.width = 640; i.height = 276; i.loading = "lazy"; pic.appendChild(i); dots.appendChild(document.createElement("li")); });
  function film() {
    [].forEach.call(pic.children, function (i, k) { i.classList.toggle("on", k === shot); });
    [].forEach.call(dots.children, function (i, k) { i.classList.toggle("on", k === shot); });
    $("film-says").textContent = Site.t("s_" + (shot + 1));
    $("film-back").disabled = shot === 0; $("film-next").disabled = shot === SHOTS.length - 1;
  }
  /* every picture throws out what is in it */
  var LOOT = { walk: ["lilies_a", "sheep", "potion_health", "barrel", "lilies_b", "sword_basic", "carrot"], potion: ["potion_health", "potion_mana", "goldpile_a", "potion_health"], kill: ["spear", "blade_a", "shield_a", "greatsword"], nobody: ["helmets", "pot", "tomb_b", "cabbage"], traveler: ["sword_earth", "stump", "sheep", "potion_mana"] };
  Life.first(pic, LOOT.walk);
  $("film-next").addEventListener("click", function () { shot = Math.min(SHOTS.length - 1, shot + 1); film(); Life.spit(pic, LOOT[SHOTS[shot]]); });
  $("film-back").addEventListener("click", function () { shot = Math.max(0, shot - 1); film(); });

  /* --- the island ------------------------------------------------------------------------ */
  var FOUND = { level_1: ["barrel", "sheep", "battle_axe"], level_2: ["hand_axe_a", "blocks_c", "stub_a"], level_3: ["greatsword_earth", "shield_a", "stone_maul"], level_4: ["mace", "sack_a", "helmets"], level_5: ["crystal_a", "goldpile_a", "sword_earth"], level_6: ["blade_a", "tomb_b", "greatsword"], level_7: ["war_hammer", "anvil", "halberd"], level_8: ["spear", "sack_b", "crate"], palace: ["goldkey", "goldpile_a", "potion_health"] };
  var places = window.CODEX.filter(function (e) { return e.cat === "place"; }), chosen = places[0].id, map = $("island-map"), stones = {};
  places.forEach(function (p) {
    var b = document.createElement("button"); b.type = "button"; b.className = "stone" + (p.secret ? " secret" : p.id === "palace" ? " boss" : "");
    b.style.left = p.stone[0] / 240 * 100 + "%"; b.style.top = p.stone[1] / 180 * 100 + "%";
    b.addEventListener("click", function () { chosen = p.id; island(); Life.spit(map, FOUND[p.id] || ["crystal_a", "wheel", "lilies_b"]); });
    map.appendChild(b); stones[p.id] = b;
  });
  function island() {
    var card = $("island-card"), p = places.filter(function (e) { return e.id === chosen; })[0], w = Site.entry(chosen);
    places.forEach(function (e) { var b = stones[e.id]; b.setAttribute("aria-pressed", e.id === chosen); b.setAttribute("aria-label", e.secret ? Site.t("i_secret") : Site.entry(e.id).name); b.title = b.getAttribute("aria-label"); });
    card.textContent = "";
    var h = document.createElement("h3"), t = document.createElement("p");
    h.textContent = p.secret ? Site.t("i_secret") : w.name; t.textContent = p.secret ? Site.t("i_secret_text") : w.text;
    if (!p.secret) { var v = document.createElement("div"); v.className = "peek"; v.style.backgroundImage = "url(assets/places/" + p.map + ".webp)"; v.style.setProperty("--x", p.at[0] + "px"); v.style.setProperty("--y", p.at[1] + "px"); card.appendChild(v); }
    card.appendChild(h); card.appendChild(t);
    if (!p.secret) { var a = document.createElement("a"); a.href = "codex.html#" + p.id; a.textContent = Site.t("i_more"); card.appendChild(a); }
  }
  document.addEventListener("words", function () { film(); island(); });

  /* the picture of the fight throws out the weapons of the island */
  Life.first($("shot"), innerWidth < 700 ? ["mace", "sword_earth", "battle_axe", "war_hammer"] : ["battle_axe", "mace", "stone_maul", "sword_earth", "greatsword_earth", "war_hammer", "greatsword", "halberd", "hand_axe_a", "spear"], .5);
})();
