/* What every page shares: languages, the keys of the player. */
(function () {
  "use strict";
  var LANGS = { en: "English", nl: "Nederlands", fr: "Français", de: "Deutsch", es: "Español", pt: "Português", it: "Italiano", ru: "Русский", zh: "中文", ja: "日本語" };
  var root = document.documentElement;
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) { /* private window: just not remembered */ } }
  };
  var Site = window.Site = { lang: "en", langs: LANGS, store: store };

  /* --- words --- */
  Site.t = function (key, fill) {
    var L = window.LANG, s = (L[Site.lang] && L[Site.lang].ui[key]) || L.en.ui[key] || "";
    if (fill) Object.keys(fill).forEach(function (k) { s = s.replace("{" + k + "}", fill[k]); });
    return s;
  };
  /* name and text of a codex entry; en = the name used in the game */
  Site.entry = function (id) {
    var en = window.LANG.en.codex[id] || [id, ""], own = window.LANG[Site.lang] && window.LANG[Site.lang].codex && window.LANG[Site.lang].codex[id];
    return { name: own && own[0] || en[0], text: own && own[1] || en[1], en: en[0] };
  };
  Site.fill = function (box) {
    (box || document).querySelectorAll("[data-t]").forEach(function (e) { e.textContent = Site.t(e.dataset.t); });
    (box || document).querySelectorAll("[data-ta]").forEach(function (e) {
      e.dataset.ta.split(";").forEach(function (p) { p = p.split(":"); e.setAttribute(p[0], Site.t(p[1])); });
    });
  };
  function show(code) {
    Site.lang = code;
    root.lang = code;
    Site.fill();
    document.title = Site.t(document.body.dataset.title);
    document.querySelectorAll("#lang").forEach(function (s) { s.value = code; });
    document.dispatchEvent(new CustomEvent("words"));
  }
  Site.setLang = function (code) {
    if (window.LANG[code]) { show(code); return; }
    var s = document.createElement("script");      /* works on a server and from a folder */
    s.src = "lang/" + code + ".js";
    s.onload = function () { show(code); };
    s.onerror = function () { show("en"); };
    document.head.appendChild(s);
  };
  var pick = document.getElementById("lang");
  Object.keys(LANGS).forEach(function (c) { var o = document.createElement("option"); o.value = c; o.textContent = LANGS[c]; o.lang = c; pick.appendChild(o); });
  pick.addEventListener("change", function () { store.set("lang", pick.value); Site.setLang(pick.value); });

  /* --- keys: the letters as they are printed on this keyboard, where the browser can tell --- */
  var KEYS = [["c_move", ["W", "A", "S", "D"]], ["c_run", ["Shift"]], ["c_strike", ["J"], "c_left"], ["c_skill", ["K"], "c_right"], ["c_red", ["1"]], ["c_blue", ["2"]], ["c_talk", ["E"]], ["c_bag", ["I"]], ["c_map", ["M"]], ["c_menu", ["P"], "Esc"]];
  window.gameKeys = {};      /* read by the game as well */
  function keys() {
    var dl = document.getElementById("keys");
    if (!dl) return;
    dl.textContent = "";
    KEYS.forEach(function (row) {
      var d = document.createElement("div"), dt = document.createElement("dt"), dd = document.createElement("dd");
      dt.textContent = Site.t(row[0]);
      row[1].forEach(function (k) { var b = document.createElement("kbd"); b.textContent = window.gameKeys[k] || k; dd.appendChild(b); });
      if (row[2]) {
        dd.appendChild(document.createTextNode(" " + Site.t("c_or") + " "));
        if (row[2] === "Esc") { var b = document.createElement("kbd"); b.textContent = "Esc"; dd.appendChild(b); } else dd.appendChild(document.createTextNode(Site.t(row[2])));
      }
      d.appendChild(dt); d.appendChild(dd); dl.appendChild(d);
    });
  }
  document.addEventListener("words", keys);
  if (navigator.keyboard && navigator.keyboard.getLayoutMap) {
    navigator.keyboard.getLayoutMap().then(function (m) {
      m.forEach(function (v, code) { if (/^Key[A-Z]$/.test(code) && /^[a-z]$/i.test(v)) window.gameKeys[code.slice(3)] = v.toUpperCase(); });
      keys();
    }).catch(function () {});
  }

  /* --- moving figures: a canvas that plays a row of frames --- */
  var moving = [], calm = matchMedia("(prefers-reduced-motion: reduce)");
  Site.calm = calm;
  Site.figure = function (name, scale) {
    var s = window.SPRITES[name], c = document.createElement("canvas"), img = new Image(), k = scale * s[4];
    c.width = s[1]; c.height = s[2];
    c.style.width = s[1] * k + "px"; c.style.height = s[2] * k + "px";
    c.className = "figure"; c.setAttribute("aria-hidden", "true");
    var it = { c: c, img: img, s: s, now: -1 };
    img.onload = function () { draw(it, 0); moving.push(it); };
    img.src = "assets/sprites/" + name + ".png";
    return c;
  };
  function draw(it, f) {
    if (f === it.now) return;
    it.now = f;
    var g = it.c.getContext("2d");
    g.clearRect(0, 0, it.s[1], it.s[2]);
    g.drawImage(it.img, f * it.s[1], 0, it.s[1], it.s[2], 0, 0, it.s[1], it.s[2]);
  }
  setInterval(function () {
    if (calm.matches || document.hidden) return;
    var t = performance.now() / 1000;
    moving = moving.filter(function (it) { if (!it.c.isConnected) return false; draw(it, Math.floor(t * it.s[3]) % it.s[0]); return true; });
  }, 60);

  /* start after the scripts of the page itself */
  document.addEventListener("DOMContentLoaded", function () {
    var asked = store.get("lang"), own = (navigator.languages || [navigator.language || "en"]).map(function (l) { return l.slice(0, 2).toLowerCase(); }).filter(function (l) { return LANGS[l]; })[0];
    Site.setLang(LANGS[asked] ? asked : own || "en");
  });
})();
