/* What moves on the ground: people, ogres, fire, water, and everything the pictures of the game spit out. */
(function () {
  "use strict";
  var W = window.World, calm = Site.calm, layer = document.createElement("div"), body = document.body, movers = [], items = [], actors = [], rnd = Math.random;
  layer.className = "life"; layer.setAttribute("aria-hidden", "true"); body.appendChild(layer);
  var life = window.Life = { quiet: false };
  function pick(a) { return a[Math.floor(rnd() * a.length)]; }
  function el(cls, parent) { var d = document.createElement("div"); d.className = cls; (parent || layer).appendChild(d); return d; }
  function seen(y, room) { return y > scrollY - (room || 160) && y < scrollY + innerHeight + (room || 160); }

  /* --- fire, water, the sails of the mill --- */
  var strips = {};
  function strip(name, src) { return strips[name] || (strips[name] = (function () { var i = new Image(); i.src = src; return i; })()); }
  function mover(name, x, y, foot) {
    var m = window.MOVING[name], c = document.createElement("canvas"), z = W.Z; c.width = m[1]; c.height = m[2]; c.className = "mover";
    c.style.cssText = "width:" + m[1] * z + "px;height:" + m[2] * z + "px;left:" + Math.round(x * z - m[1] * z / 2) + "px;top:" + Math.round(W.top + y * z - (foot === "mid" ? m[2] * z / 2 : foot === "top" ? 0 : m[2] * z)) + "px";
    layer.appendChild(c); movers.push({ c: c, g: c.getContext("2d"), m: m, i: strip(name, "assets/world/m_" + name + ".png"), y: W.top + y * z, f: -1, o: rnd() * 9 });
  }
  function turn(t) {
    movers.forEach(function (o) {
      if (o.still) return;
      var f = calm.matches ? 0 : Math.floor(t * o.m[3] + o.o) % o.m[0]; if (f === o.f || !o.i.complete || !o.i.naturalWidth || !seen(o.y, 320)) return;
      o.f = f; o.g.clearRect(0, 0, o.m[1], o.m[2]); o.g.drawImage(o.i, f * o.m[1], 0, o.m[1], o.m[2], 0, 0, o.m[1], o.m[2]);
    });
  }

  /* --- things that fly out of the pictures, bounce, and stay on the grass --- */
  var ARMS = /^(sword|hand|battle|mace|stone_maul|great|war|hal|spear$|scythe)/, LYING = { scythe: 68, spear: 82, halberd: 74, war_hammer: 40, battle_axe: -52, mace: 58, stone_maul: -38, sword_basic: 0, sword_earth: 0, greatsword_earth: 0, greatsword: 0, hand_axe_a: 64 };
  function thing(name) {
    var s = window.THINGS[name]; if (!s || !W.sheet) return null;
    var box = el("thing"), sh = el("thing-shade", box), c = document.createElement("canvas"), k = /^potion/.test(name) ? 1 : 2, w = s[2] * k, h = s[3] * k, lie = LYING[name] || 0, stuck = ARMS.test(name) && !lie;
    c.width = s[2]; c.height = s[3]; var g = c.getContext("2d");
    if (stuck) { g.translate(0, s[3]); g.scale(1, -1); }      /* swords land on their point */
    g.drawImage(W.sheet, s[0], s[1], s[2], s[3], 0, 0, s[2], s[3]);
    c.style.cssText = "width:" + w + "px;height:" + h + "px;margin-left:" + -w / 2 + "px;margin-top:" + -h + "px"; box.appendChild(c);
    var over = lie ? Math.max(w, h * .8) : w; sh.style.cssText = "width:" + Math.round(over * .8 / 2) * 2 + "px;margin-left:" + -Math.round(over * .4) + "px";
    var it = { name: name, box: box, c: c, sh: sh, x: 0, y: 0, z: 0, vx: 0, vy: 0, vz: 0, a: 0, va: 0, rest: lie, w: w, h: h, down: true, stuck: stuck, drop: stuck ? 14 : lie ? -h / 2 + w * .32 : 0 };
    box.addEventListener("pointerdown", function (e) { e.preventDefault(); kick(it, e.pageX); });
    if (ARMS.test(name)) box.addEventListener("pointerenter", function () { tag(it); });
    items.push(it); return it;
  }
  function show(it) {
    it.box.style.transform = "translate(" + Math.round(it.x) + "px," + Math.round(it.y) + "px)"; it.box.style.zIndex = it.down && !it.tag ? 1 : 4;
    it.c.style.transform = "translateY(" + Math.round((it.down ? it.drop : 0) - it.z) + "px) rotate(" + Math.round(it.a / 5) * 5 + "deg)"; it.sh.style.scale = String(Math.max(.35, 1 - it.z / 420)); it.sh.style.opacity = it.stuck && it.down ? 0 : 1;
  }
  function throwTo(it, x, y, time) {
    var g = 1500; it.down = false; it.vx = (x - it.x) / time; it.vy = (y - it.y) / time; it.vz = g * time / 2 - it.z / time; it.goal = [x, y]; it.left = 2; it.time = time;
    var spin = Math.round((rnd() < .5 ? -1 : 1) * (1 + rnd())) * 360; it.va = (it.rest + spin - it.a) / time;
  }
  /* the game starts: what is still in the air lands at once, and everything stands still */
  life.rest = function () {
    life.quiet = true;
    items.forEach(function (it) { if (it.down || !it.goal) return; it.down = true; it.x = it.goal[0]; it.y = it.goal[1]; it.z = 0; it.a = it.rest; it.box.style.visibility = ""; show(it); });
  };
  function spot(x, y, near, far) {
    for (var k = 0; k < 90; k++) {
      var a = rnd() * 6.283, d = near + (far - near) * (k / 90 * .7 + rnd() * .3), X = x + Math.cos(a) * d, Y = y + Math.sin(a) * d;
      if (W.free(X, Y, 8) && !W.place.under(X / W.Z, (Y - 44 - W.top) / W.Z, 4) && !items.some(function (i) { var q = i.goal || [i.x, i.y]; return Math.abs(q[0] - X) < 46 && Math.abs(q[1] - Y) < 26; })) return [X, Y];
    }
    return null;
  }
  function kick(it, from) {
    if (!it.down) return; var q = spot(it.x + (it.x >= from ? 60 : -60), it.y, 30, 260); tag(it);
    if (q) throwTo(it, q[0], q[1], .55 + rnd() * .2); else throwTo(it, it.x, it.y, .45);
  }
  function tag(it) {
    clearTimeout(it.off); if (!it.tag) { it.tag = document.createElement("a"); it.tag.className = "thing-tag"; it.tag.tabIndex = -1; it.tag.addEventListener("pointerdown", function (e) { e.stopPropagation(); }); it.box.appendChild(it.tag); }
    var id = it.name === "hand_axe_a" ? "hand_axes" : it.name; if (!ARMS.test(it.name)) { it.tag.remove(); it.tag = null; return; }
    it.box.style.zIndex = 4; it.tag.textContent = Site.entry(id).name; it.tag.href = "codex.html#" + id; it.tag.style.bottom = (it.rest ? 44 : it.h + 6) + "px"; it.off = setTimeout(function () { if (it.tag) { it.tag.remove(); it.tag = null; it.box.style.zIndex = 1; } }, 2600);
  }
  function puff(x, y) { if (calm.matches) return; for (var i = 0; i < 5; i++) { var d = el("dust"); d.style.left = x + "px"; d.style.top = y + "px"; d.style.setProperty("--dx", Math.round((i - 2) * 12 + rnd() * 6) + "px"); d.style.setProperty("--dy", Math.round(-6 - rnd() * 16) + "px"); setTimeout(d.remove.bind(d), 480); } }
  function fly(dt) {
    items.forEach(function (it) {
      if (it.down) return;
      it.vz -= 1500 * dt; it.x += it.vx * dt; it.y += it.vy * dt; it.z += it.vz * dt; it.a += it.va * dt;
      if (it.z <= 0 && it.vz < 0) {
        it.z = 0; puff(it.x, it.y);
        if (it.stuck || it.left-- <= 0 || it.vz > -160) { it.down = true; it.a = it.rest; it.x = it.goal[0]; it.y = it.goal[1]; }
        else { var up = -it.vz * .34, t = up * 2 / 1500; it.x = it.goal[0]; it.y = it.goal[1]; it.vz = up; it.vx = it.vy = 0; it.a = it.rest; it.va = 0; if (t < .1) it.down = true; }
      }
      show(it);
    });
  }
  /* throw some things out of a picture on the page */
  life.spit = function (from, names, more) {
    if (!W.place || life.quiet) return 0;
    var b = from.getBoundingClientRect(), cx = b.left + scrollX + b.width / 2, cy = b.top + scrollY + b.height / 2, far = Math.max(b.width, b.height) * .5, n = 0, most = innerWidth < 700 ? 16 : 44;
    names.forEach(function (name, k) {
      var q = null; for (var t = 0; t < 7 && !q; t++) { var side = rnd() < .5 ? -1 : 1; q = rnd() < .45 ? spot(cx + side * b.width * .5, cy + (rnd() - .5) * b.height, 20, 230) : spot(cx + (rnd() - .5) * b.width, b.bottom + scrollY + 30, 10, 330); }
      if (!q) return; var it = thing(name); if (!it) return; n++;
      it.x = cx + (rnd() - .5) * b.width * .3; it.y = Math.min(cy + b.height * .2, q[1]); it.z = 10; it.box.style.visibility = "hidden";
      if (calm.matches) { it.x = q[0]; it.y = q[1]; it.z = 0; it.a = it.rest; it.box.style.visibility = ""; show(it); return; }
      it.goal = q; setTimeout(function () { if (life.quiet) return; it.box.style.visibility = ""; throwTo(it, q[0], q[1], .75 + rnd() * .35); }, 60 + k * 90);
    });
    if (n && !calm.matches) { from.classList.remove("spits"); void from.offsetWidth; from.classList.add("spits"); }
    while (items.length > most) { var old = items.shift(); old.box.remove(); }
    return n;
  };

  /* --- the road: you follow the mouse, ogres walk by, people have something to say --- */
  function actor(kind, x, y) {
    var A = window.ACTORS[kind], pad = kind === "traveler" ? 26 : 0, c = document.createElement("canvas"), box = el("actor"); el("thing-shade", box).style.cssText = "width:34px;margin-left:-17px"; box.appendChild(c);
    c.width = A[0] + pad * 2; c.height = A[1] + pad; c.style.cssText = "width:" + c.width * A[3] + "px;height:" + c.height * A[3] + "px;margin-left:" + -c.width * A[3] / 2 + "px;margin-top:" + -(A[2] + pad) * A[3] + "px";
    var a = { kind: kind, A: A, box: box, c: c, g: c.getContext("2d"), pad: pad, i: strip("act_" + kind, "assets/sprites/act_" + kind + ".png"), x: x, y: y, dir: 1, act: "idle", t: rnd() * 3, wait: 0 };
    actors.push(a); return a;
  }
  function act(a, name) { if (a.act !== name) { a.act = name; a.t = 0; } }
  function frameOf(a) { var m = a.A[4][a.act], f = Math.floor(a.t * m[2]); return a.back ? Math.max(0, m[1] - 1 - f) : m[3] ? f % m[1] : Math.min(m[1] - 1, f); }
  function over(a) { var m = a.A[4][a.act]; return a.t * m[2] >= m[1]; }
  function drawActor(a) {
    a.box.style.transform = "translate(" + Math.round(a.x) + "px," + Math.round(a.y) + "px)"; a.box.style.zIndex = 1;
    if (!a.i.complete || !a.i.naturalWidth) return;
    var f = frameOf(a), key = a.act + f + a.dir; if (key === a.key) return; a.key = key;
    var g = a.g, A = a.A, w = A[0], h = A[1], p = a.pad; g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, a.c.width, a.c.height); g.imageSmoothingEnabled = false; if (a.dir < 0) { g.translate(a.c.width, 0); g.scale(-1, 1); }
    if (a.kind === "traveler" && W.sheet) {      /* his sword, behind him while he walks */
      var s = window.THINGS.sword_basic, turn = a.act === "attack" ? [-20, 70, 110, 120][f] : -38, hx = a.act === "attack" ? [16, 36, 30, 26][f] : 15, hy = a.act === "attack" ? [16, 19, 34, 36][f] : 24;
      g.save(); g.translate(p + hx, p + hy); g.rotate(turn * Math.PI / 180); g.drawImage(W.sheet, s[0], s[1], s[2], s[3], -5, -s[3] + 7, s[2], s[3]); g.restore();
    }
    g.drawImage(a.i, f * w, A[4][a.act][0] * h, w, h, p, p, w, h);
  }
  var mouse = null, lines = { chief: 1, grandmother: 2, miller: 3, runaway: 4, boatman: 5 };
  addEventListener("pointermove", function (e) { if (e.pointerType === "mouse") mouse = [e.pageX, e.pageY]; }, { passive: true });
  function say(a) {
    if (a.bubble || !lines[a.kind]) return; var b = a.bubble = el("bubble", a.box); b.textContent = Site.t("w_" + lines[a.kind]); if (a.A[4].talk) act(a, "talk");
    var left = Math.max(-a.x + 12, Math.min(root().clientWidth - 12 - b.offsetWidth - a.x, -b.offsetWidth / 2)); b.style.left = Math.round(left) + "px";
    setTimeout(function () { b.remove(); a.bubble = null; act(a, "idle"); a.said = performance.now(); }, 4200);
  }
  function root() { return document.documentElement; }
  function walk(dt) {
    if (!W.place || !W.place.roadY) return; var wide = root().clientWidth, hero = null;
    function road(x) { return W.top + W.place.roadY(x / W.Z) * W.Z; }
    actors.forEach(function (a) { if (a.kind === "traveler") hero = a; });
    actors.forEach(function (a) {
      if (!seen(a.y, 200)) return; a.t += dt;
      if (a.home) { if (hero && Math.abs(hero.x - a.x) < 70 && Math.abs(hero.y - a.y) < 130 && !(a.said && performance.now() - a.said < 9000)) say(a); drawActor(a); return; }
      if (a.boat) { a.x += a.v * dt; if (a.x > wide + 120) a.x = -120; if (a.x < -120) a.x = wide + 120; a.y = a.y0 + Math.round(Math.sin(performance.now() / 700) * 1.5) * 2; if (!a.said && a.x > wide * .3 && a.x < wide * .6) { say(a); a.said = 1; } drawActor(a); return; }
      var speed = 0, dx;
      if (a === hero) {
        var foe = null; actors.forEach(function (o) { if (o.foe && !o.beaten && (!foe || Math.abs(o.x - a.x) < Math.abs(foe.x - a.x))) foe = o; });
        if (a.act === "attack") { if (!over(a)) { if (foe && frameOf(a) === 1 && !a.done && Math.abs(foe.x - a.x) < 78) { a.done = true; hurt(foe); } drawActor(a); return; } act(a, "idle"); a.wait = .25; }
        var follow = mouse && Math.abs(mouse[1] - a.y) < 420, goal = follow ? Math.max(30, Math.min(wide - 30, mouse[0])) : foe ? foe.x : a.x; dx = goal - a.x;
        if (a.wait > 0) a.wait -= dt;
        else if (foe && Math.abs(foe.x - a.x) < 52 && foe.x > 20 && foe.x < wide - 20) { a.dir = foe.x > a.x ? 1 : -1; a.done = false; act(a, "attack"); }
        else if (Math.abs(dx) > 14) { a.dir = dx > 0 ? 1 : -1; speed = Math.abs(dx) > 150 ? 190 : 84; act(a, speed > 100 ? "run" : "walk"); } else act(a, "idle");
      } else {
        if (a.act === "hurt") { if (over(a)) act(a, a.beaten ? "down" : "walk"); }
        else if (a.act === "down") { if (a.back && over(a)) { a.back = false; a.beaten = false; a.hp = a.kind === "brute" ? 2 : 1; act(a, "walk"); } else if (!a.back && a.t > 8) { a.back = true; a.t = 0; a.key = ""; } }
        else { act(a, "walk"); speed = a.kind === "brute" ? 30 : 42; if (a.x > wide + 60) a.dir = -1; if (a.x < -60) a.dir = 1; }
      }
      a.x += a.dir * speed * dt; a.y = road(a.x) + a.lane; drawActor(a);
    });
  }
  function hurt(o) {
    o.hp--; o.act = ""; act(o, "hurt"); o.beaten = o.hp <= 0; puff(o.x, o.y - 24);
    if (o.beaten) { var it = thing(pick(["potion_health", "potion_mana", "goldkey", "shield_b", "helmets", "carrot"])), q = it && spot(o.x, o.y, 40, 200); if (q) { it.x = o.x; it.y = o.y; it.z = 30; throwTo(it, q[0], q[1], .6); } else if (it) { items.pop().box.remove(); } }
  }

  /* --- petals in the wind --- */
  var air = document.createElement("canvas"), ag = air.getContext("2d"), petals = [], TONE = ["#f3edf8", "#d8b4e8", "#b58ad0", "#a9c46a"];
  air.className = "air"; air.setAttribute("aria-hidden", "true"); body.appendChild(air);
  function sky() { air.width = Math.ceil(root().clientWidth / 3); air.height = Math.ceil(innerHeight / 3); petals = []; for (var i = 0; i < Math.min(34, air.width / 13); i++) petals.push([rnd() * air.width, rnd() * air.height, 7 + rnd() * 12, rnd() * 6, TONE[i % 4], rnd() < .4 ? 2 : 1]); }
  var lastY = scrollY;
  function blow(dt, t) {
    ag.clearRect(0, 0, air.width, air.height); var up = (scrollY - lastY) / 3; lastY = scrollY;
    petals.forEach(function (p) { p[0] += (p[2] + Math.sin(t * .7 + p[3]) * 6) * dt; p[1] += (p[2] * .45 + Math.sin(t * 1.6 + p[3]) * 7) * dt - up * .8; if (p[0] > air.width + 3) p[0] = -3; p[1] = (p[1] + air.height * 3) % air.height; ag.fillStyle = p[4]; var q = Math.sin(t * 3 + p[3]) > 0; ag.fillRect(p[0] | 0, p[1] | 0, q ? p[5] : 1, q ? 1 : p[5]); });
  }

  /* clouds between the beach and the map of the sea */
  var sheets = [];
  function clouds(y) {
    sheets.forEach(function (c) { c.remove(); }); sheets = []; var wide = root().clientWidth, n = Math.ceil(wide / 210);
    for (var i = 0; i < n; i++) { var s = window.THINGS["cloud_" + (1 + i % 5)], c = document.createElement("canvas"); c.width = s[2]; c.height = s[3]; c.getContext("2d").drawImage(W.sheet, s[0], s[1], s[2], s[3], 0, 0, s[2], s[3]); c.className = "cloud"; c.style.cssText = "width:" + s[2] * 3 + "px;height:" + s[3] * 3 + "px;top:" + Math.round(y - s[3] * 1.5 + (i % 3 - 1) * 16) + "px;--far:" + (wide + s[2] * 3) + "px;left:" + -s[2] * 3 + "px;animation-duration:" + (100 + i % 3 * 14) + "s;animation-delay:" + -Math.round((i + .4) / n * 100) + "s"; layer.appendChild(c); sheets.push(c); }
  }

  /* --- place everything again after the ground was painted --- */
  function settle() {
    movers.forEach(function (o) { o.c.remove(); }); movers = []; var p = W.place, z = W.Z, wide = root().clientWidth;
    /* what stands in front of the road also stands in front of the people on it */
    p.front.forEach(function (o) { var s = window.THINGS[o[0]], c = document.createElement("canvas"); c.width = s[2]; c.height = s[3]; c.getContext("2d").drawImage(W.sheet, s[0], s[1], s[2], s[3], 0, 0, s[2], s[3]); c.className = "mover before"; c.style.cssText = "width:" + s[2] * z + "px;height:" + s[3] * z + "px;left:" + (Math.round(o[1]) - Math.round(s[2] / 2)) * z + "px;top:" + (W.top + (Math.round(o[2]) - s[3]) * z) + "px"; layer.appendChild(c); movers.push({ c: c, still: true }); });
    (p.torches || []).forEach(function (t) { mover("torch", t[0], t[1]); }); (p.falls || []).forEach(function (f) { mover("fall", f[0], f[1], "top"); }); (p.fires || []).forEach(function (f) { mover("fire", f[0], f[1]); }); if (p.clouds) clouds(p.clouds * z + W.top); if (p.mill) mover("sails", p.mill[0], p.mill[1], "mid");
    if (p.roadY && !body.classList.contains("codex")) {
      if (!actors.length) {
        var home = body.dataset.world === "home", h = actor("traveler", wide * .34, 0); h.lane = 4;
        (home ? ["ogre", "brute", "ogre"] : ["ogre"]).slice(0, wide < 700 ? 1 : 3).forEach(function (k, i) { var o = actor(k, wide * [.86, 1.02, -.03][i], 0); o.foe = true; o.lane = [10, -4, 16][i]; o.hp = k === "brute" ? 2 : 1; o.dir = i === 2 ? 1 : -1; });
        if (home) {
          (wide < 700 ? [["chief", .72]] : [["chief", .455], ["grandmother", .18], ["miller", .80], ["runaway", .66]]).forEach(function (n) { var a = actor(n[0], 0, 0); a.home = n[1]; a.box.classList.add("talks"); a.box.addEventListener("pointerenter", function () { say(a); }); a.box.addEventListener("pointerdown", function () { say(a); }); });
          var b = actor("boatman", wide * .2, 0); b.boat = true; b.v = 26; var s = window.THINGS.boat, c = document.createElement("canvas"); c.width = s[2]; c.height = s[3]; c.getContext("2d").drawImage(W.sheet, s[0], s[1], s[2], s[3], 0, 0, s[2], s[3]); c.style.cssText = "width:" + s[2] * 2 + "px;height:" + s[3] * 2 + "px;margin-left:" + -s[2] + "px;margin-top:" + (-s[3] * 2 + 26) + "px"; b.box.firstChild.style.display = "none"; b.box.appendChild(c); b.box.classList.add("talks"); b.box.addEventListener("pointerenter", function () { say(b); });
        }
      }
      actors.forEach(function (a) {
        if (a.home) { a.x = a.home * wide; a.y = W.top + (p.roadY(a.x / z) - 17) * z; a.dir = a.x > wide / 2 ? -1 : 1; } else if (a.boat) { a.y0 = W.top + p.river[0] * z + 26; a.y = a.y0; } else { a.y = W.top + p.roadY(a.x / z) * z + a.lane; }
        drawActor(a);
      });
    }
    items.forEach(function (it) { if (it.down && !W.free(it.x, it.y, 0)) { var q = spot(it.x, it.y, 30, 420); if (q) { if (calm.matches) { it.x = q[0]; it.y = q[1]; show(it); } else throwTo(it, q[0], q[1], .6); } } });
    if (!life.ready) { life.ready = true; document.dispatchEvent(new CustomEvent("life")); }
  }
  document.addEventListener("painted", settle);
  addEventListener("resize", sky); sky();
  var prev = 0;
  function loop(ms) {
    var dt = Math.min(.05, (ms - prev) / 1000); prev = ms; requestAnimationFrame(loop);
    if (life.quiet || document.hidden) return;
    turn(ms / 1000); if (calm.matches) return; fly(dt); walk(dt); blow(dt, ms / 1000);
  }
  requestAnimationFrame(loop);
  /* the first time you see a picture, it spits */
  life.first = function (box, names, part) {
    function go() { var o = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { o.disconnect(); setTimeout(function () { life.spit(box, names); }, 250); } }, { threshold: part || .35 }); o.observe(box); }
    if (life.ready) go(); else document.addEventListener("life", go, { once: true });
  };
})();
