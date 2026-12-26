/* The codex: list, search, groups, secrets and the page of one entry. */
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); }, ALL = window.CODEX, by = {};
  ALL.forEach(function (e) { by[e.id] = e; });
  var GROUPS = ["all", "weapon", "armor", "boss", "enemy", "person", "place", "lore"];
  var group = "all", open = null, told = {};
  try { told = JSON.parse(Site.store.get("told") || "{}") || {}; } catch (e) { told = {}; }
  function covered(e) { return e.secret && !told[e.id] && !told.all; }
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  /* search without accents, capitals and small signs */
  function plain(s) { return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’']/g, ""); }

  /* small picture for the list: head and shoulders, or the thing itself */
  function face(e) {
    var c = document.createElement("canvas"), g = c.getContext("2d"), i = new Image(), size = 48;
    c.width = c.height = size; c.className = "face"; c.setAttribute("aria-hidden", "true");
    if (covered(e)) { c.classList.add("dark"); return c; }
    var s = e.sprite && window.SPRITES[e.sprite];
    i.onload = function () {
      g.imageSmoothingEnabled = false;
      if (s) { var k = s[4] === 1 ? 2 : s[1] > 40 ? 1 : 2, w = size / k; if (e.sprite === "golden_potion" || e.sprite === "lily") { k = 1; w = 48; } g.drawImage(i, Math.round(s[1] / 2 - w / 2), -2 / k, w, w, 0, 0, size, size); }
      else if (e.map) g.drawImage(i, e.at[0] - 48, e.at[1] - 48, 96, 96, 0, 0, size, size);
      else if (e.wide) g.drawImage(i, 140, 20, 230, 230, 0, 0, size, size);
      else { var z = Math.min(2, (size - 4) / i.height, (size - 4) / i.width), x = i.width * z, y = i.height * z; g.imageSmoothingEnabled = z < 1; g.drawImage(i, (size - x) / 2, (size - y) / 2, x, y); }
    };
    i.src = s ? "assets/sprites/" + e.sprite + ".png" : e.map ? "assets/places/small/" + e.map + ".webp" : "assets/" + e.pic;
    if (e.map) i.onload = function () { g.drawImage(i, 0, 0, size, size); };
    return c;
  }

  function hits() {
    var q = plain($("q").value.trim());
    return ALL.filter(function (e) {
      if (!q) return group === "all" || e.cat === group;
      if (group !== "all" && e.cat !== group) return false;
      if (covered(e)) return false;
      var w = Site.entry(e.id), place = e.where && !covered(by[e.where]) ? Site.entry(e.where).name : "";
      return q.split(/\s+/).every(function (p) { return plain(w.name + " " + w.en + " " + w.text + " " + place + " " + Site.t("x_" + e.cat)).indexOf(p) >= 0; });
    });
  }
  function list() {
    var ul = $("entries"), found = hits();
    ul.textContent = "";
    found.forEach(function (e) {
      var li = el("li"), a = el("a", "entry"), hide = covered(e), w = Site.entry(e.id);
      a.href = "#" + e.id;
      if (e.id === open) a.setAttribute("aria-current", "true");
      a.appendChild(face(e));
      var t = el("span", "entry-words"); t.appendChild(el("strong", "", hide ? Site.t("x_secret") : w.name)); t.appendChild(el("span", "", Site.t("x_" + e.cat)));
      a.appendChild(t); li.appendChild(a); ul.appendChild(li);
    });
    $("count").textContent = found.length ? Site.t("x_count", { n: found.length }) : Site.t("x_none", { q: $("q").value.trim() });
    $("reveal").hidden = !ALL.some(covered);
    [].forEach.call($("groups").children, function (b) { b.setAttribute("aria-pressed", b.dataset.g === group); });
  }
  function groups() {
    var box = $("groups"); box.textContent = "";
    GROUPS.forEach(function (k) { var b = el("button", "chip", Site.t("x_" + k)); b.type = "button"; b.dataset.g = k; b.addEventListener("click", function () { group = k; list(); }); box.appendChild(b); });
  }

  /* --- the page of one entry --- */
  function link(id) {
    var e = by[id], a = el("a", "", covered(e) ? Site.t("x_secret") : Site.entry(id).name); a.href = "#" + id; return a;
  }
  function row(dl, name, value) { var d = el("div"); d.appendChild(el("dt", "", Site.t(name))); var dd = el("dd"); (Array.isArray(value) ? value : [value]).forEach(function (v) { dd.appendChild(typeof v === "string" ? el("span", "", v) : v); }); d.appendChild(dd); dl.appendChild(d); }
  function meter(part, number) { var m = el("span", "meter"); m.style.setProperty("--part", Math.round(Math.min(1, part) * 10)); m.setAttribute("role", "img"); m.setAttribute("aria-label", String(number)); return m; }
  function page() {
    var box = $("page"), e = by[open]; box.textContent = ""; document.body.classList.toggle("reading", !!e && !!location.hash);
    if (!e) return;
    var w = Site.entry(e.id), hide = covered(e), back = el("a", "to-list", Site.t("x_back")); back.href = "#"; box.appendChild(back);
    if (hide) {
      box.appendChild(el("h2", "", Site.t("x_secret"))); box.appendChild(el("p", "story", Site.t("x_secret_text")));
      var b = el("button", "btn", Site.t("x_reveal")); b.type = "button"; b.addEventListener("click", function () { told[e.id] = 1; Site.store.set("told", JSON.stringify(told)); list(); page(); }); box.appendChild(b); return;
    }
    if (e.map) box.appendChild(look(e)); else box.appendChild(show(e));
    var head = el("header"); head.appendChild(el("h2", "", w.name)); if (w.en !== w.name) { var o = el("p", "in-game", w.en); o.lang = "en"; head.appendChild(o); }
    box.appendChild(head); box.appendChild(el("p", "story", w.text));
    var dl = el("dl", "facts");
    if (e.damage) {
      row(dl, "x_damage", meter(e.damage / 36, e.damage)); row(dl, "x_speed", meter(e.speed / 1.45, e.speed)); row(dl, "x_reach", meter(e.reach / 74, e.reach)); row(dl, "x_push", meter(e.push / 230, e.push));
      if (e.skill) row(dl, "x_skill", e.skill.map(function (k) { return Site.t("k_" + k); }));
    }
    if (e.health) row(dl, "x_health", [meter(e.health / 480, e.health), String(e.health)]);
    if (e.start) row(dl, "x_where", Site.t("x_start")); else if (e.where) row(dl, "x_where", link(e.where)); else if (e["in"]) row(dl, "x_where", e["in"].map(link));
    if (e.from) row(dl, "x_from", link(e.from));
    if (e.cat === "armor") row(dl, "x_skill", Site.t("x_looks"));
    if (e.map) {
      var here = ALL.filter(function (o) { return (o.where === e.id || (o["in"] || []).indexOf(e.id) >= 0); }), who = here.filter(function (o) { return /boss|enemy|person/.test(o.cat); }), what = here.filter(function (o) { return /weapon|armor/.test(o.cat); });
      if (who.length) row(dl, "x_people", who.map(function (o) { return link(o.id); })); if (what.length) row(dl, "x_things", what.map(function (o) { return link(o.id); }));
    }
    if (dl.children.length) box.appendChild(dl);
  }
  function show(e) {
    var box = el("div", "show " + e.cat + (e.wide ? " wide" : "")), n;
    if (!e.wide) floor(box, e);
    if (e.sprite) {
      var s = window.SPRITES[e.sprite], room = Math.min(340, innerWidth - 80);
      box.appendChild(Site.figure(e.sprite, Math.max(1, Math.floor(Math.min(300 / s[2], room / s[1]))) / s[4]));
    } else {
      n = new Image(); n.alt = ""; n.src = "assets/" + e.pic; box.appendChild(n);
      if (!e.wide) n.onload = function () { var k = Math.max(2, Math.floor(Math.min(280 / n.naturalHeight, 280 / n.naturalWidth))); n.style.width = n.naturalWidth * k + "px"; };
    }
    return box;
  }
  /* the ground of the place where you meet it */
  var GROUND = { level_1: "path", level_2: "road", level_3: "floor", level_4: "earth", level_5: "earth", level_6: "earth", level_7: "floor", level_8: "floor", palace: "floor", secret_1: "road" };
  function floor(box, e) {
    var c = el("canvas", "floor"), at = e.where || (e["in"] || [])[0], n = 0, w = 460, h = 176; e.id.split("").forEach(function (k) { n = n * 31 + k.charCodeAt(0) | 0; });
    function go() { World.scene(c, w, h, GROUND[at] || "grass", n); }
    c.style.width = w * 2 + "px"; c.style.height = h * 2 + "px"; box.appendChild(c); if (World.ready) go(); else document.addEventListener("worldready", go, { once: true });
    box.addEventListener("click", function () { var f = box.lastChild; f.classList.remove("hop"); void f.offsetWidth; f.classList.add("hop"); });
  }
  /* a whole level as one big picture you can drag around */
  function look(e) {
    var box = el("div", "look"), view = el("div", "look-view"), i = new Image(), x = e.at[0], y = e.at[1], z = 1, tools = el("div", "look-tools");
    view.tabIndex = 0; view.setAttribute("role", "img"); view.setAttribute("aria-label", Site.entry(e.id).name + ". " + Site.t("x_drag"));
    i.alt = ""; i.draggable = false; view.appendChild(i); box.appendChild(view);
    function put() {
      var w = view.clientWidth, h = view.clientHeight, W = i.naturalWidth || 1584, H = i.naturalHeight || 896, least = Math.max(w / W, h / H);
      z = Math.max(least, Math.min(4, z));
      x = Math.max(w / 2 / z, Math.min(W - w / 2 / z, x)); y = Math.max(h / 2 / z, Math.min(H - h / 2 / z, y));
      i.style.width = W * z + "px"; i.style.transform = "translate(" + Math.round(w / 2 - x * z) + "px," + Math.round(h / 2 - y * z) + "px)";
    }
    i.onload = put; i.src = "assets/places/" + e.map + ".webp";
    var held = null;
    view.addEventListener("pointerdown", function (v) { held = [v.clientX, v.clientY]; view.setPointerCapture(v.pointerId); view.classList.add("held"); });
    view.addEventListener("pointermove", function (v) { if (!held) return; x -= (v.clientX - held[0]) / z; y -= (v.clientY - held[1]) / z; held = [v.clientX, v.clientY]; put(); });
    ["pointerup", "pointercancel"].forEach(function (n) { view.addEventListener(n, function () { held = null; view.classList.remove("held"); }); });
    view.addEventListener("keydown", function (v) { var d = { ArrowLeft: [-60, 0], ArrowRight: [60, 0], ArrowUp: [0, -60], ArrowDown: [0, 60] }[v.key]; if (d) { x += d[0] / z; y += d[1] / z; put(); v.preventDefault(); } else if (v.key === "+") zoom(1); else if (v.key === "-") zoom(-1); });
    function zoom(d) { var steps = [.25, .5, 1, 2, 3], now = steps.reduce(function (a, b) { return Math.abs(b - z) < Math.abs(a - z) ? b : a; }); z = steps[Math.max(0, Math.min(4, steps.indexOf(now) + d))]; put(); }
    tools.appendChild(el("span", "", Site.t("x_drag")));
    [["x_out", -1, "−"], ["x_in", 1, "+"]].forEach(function (t) { var b = el("button", "chip", t[2]); b.type = "button"; b.setAttribute("aria-label", Site.t(t[0])); b.title = Site.t(t[0]); b.addEventListener("click", function () { zoom(t[1]); }); tools.appendChild(b); });
    box.appendChild(tools);
    if (window.ResizeObserver) new ResizeObserver(put).observe(view);
    return box;
  }

  function go() {
    var id = decodeURIComponent(location.hash.slice(1)), was = open;
    open = by[id] ? id : id ? null : open || "vargun";
    if (!by[open]) open = "vargun";
    list(); page();
    if (by[id]) {
      if (matchMedia("(max-width: 860px)").matches) scrollTo(0, 0);
      else { $("page").scrollTop = 0; var on = document.querySelector('.entry[aria-current]'); if (on && was !== open) on.scrollIntoView({ block: "nearest" }); }
    }
  }
  addEventListener("hashchange", go);
  $("q").addEventListener("input", list);
  $("reveal").addEventListener("click", function () { told = { all: 1 }; Site.store.set("told", JSON.stringify(told)); list(); page(); });
  document.addEventListener("words", function () { groups(); go(); });
})();
