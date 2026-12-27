/* The ground of every page: a piece of the island, painted with the tiles of the game around the panels with text.
   One unit (u) is one pixel of the game world and two pixels on the page. js/life.js puts the moving things on top. */
(function () {
  "use strict";
  var T = 16, Z = 2, TH_ = window.THINGS, root = document.documentElement, pics = {}, sheet = null, World = window.World = { Z: Z, ready: false, seed: 7 };
  var DIR = "assets/world/";
  function load(src) { return new Promise(function (ok) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = function () { ok(null); }; i.src = src; }); }
  function rng(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  World.rng = rng;

  /* soft noise between -1 and 1 */
  var lattice = (function () { var r = rng(99), a = []; for (var i = 0; i < 4096; i++) a.push(r() * 2 - 1); return a; })();
  function noise(x, y, s) {
    x /= s; y /= s; var i = Math.floor(x), j = Math.floor(y), f = x - i, g = y - j; f = f * f * (3 - 2 * f); g = g * g * (3 - 2 * g);
    function p(a, b) { return lattice[((a * 73 + b * 151) % 4096 + 4096) % 4096]; }
    return (p(i, j) * (1 - f) + p(i + 1, j) * f) * (1 - g) + (p(i, j + 1) * (1 - f) + p(i + 1, j + 1) * f) * g;
  }
  World.noise = noise;

  /* --- a place: tiles on a grid of corners, things on top, sorted by where they stand --- */
  function Place(W, H, seed) {
    this.W = W; this.H = H; this.tw = Math.ceil(W / T) + 1; this.th = Math.ceil(H / T) + 1; this.r = rng(seed);
    this.v = {}; this.stand = []; this.lie = []; this.occ = []; this.solid = []; this.front = [];
    ["path", "road", "water", "cliff", "level", "earth", "floor", "woods", "wall", "nowood"].forEach(function (n) { this.v[n] = new Uint8Array((this.tw + 1) * (this.th + 1)); }, this);
    this.depth = new Uint8Array((this.tw + 1) * (this.th + 1));
  }
  var P = Place.prototype;
  P.each = function (name, f) { var v = this.v[name], n = this.tw + 1; for (var j = 0; j <= this.th; j++) for (var i = 0; i < n; i++) if (f(i * T, j * T)) v[j * n + i] = 1; return this; };
  /* is this point of the page (units) inside a kind of ground? */
  P.is = function (name, x, y) {
    var v = this.v[name], n = this.tw + 1; x = Math.max(0, Math.min(this.tw * T - .01, x)) / T; y = Math.max(0, Math.min(this.th * T - .01, y)) / T;
    var i = Math.floor(x), j = Math.floor(y), f = x - i, g = y - j, k = j * n + i;
    return (v[k] * (1 - f) + v[k + 1] * f) * (1 - g) + (v[k + n] * (1 - f) + v[k + n + 1] * f) * g > .5;
  };
  P.line = function (name, pts, half) {
    this.each(name, function (x, y) {
      for (var i = 1; i < pts.length; i++) {
        var a = pts[i - 1], b = pts[i], dx = b[0] - a[0], dy = b[1] - a[1], t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy || 1)));
        if (Math.hypot(x - a[0] - dx * t, y - a[1] - dy * t) < half + noise(x, y, 40) * 4) return true;
      }
      return false;
    });
  };
  /* rock hanging below the edge of high land; a fall is a straight channel through it */
  P.cliff = function (rows, falls) {
    var n = this.tw + 1, L = this.v.level, W = this.v.water, self = this; this.falls = [];
    (falls || []).forEach(function (fx) {
      var a = Math.round(fx / T) - 1, b = a + 2, j = -1, i, k;
      for (k = 0; k < self.th; k++) if (L[k * n + a + 1]) j = k;
      if (j < 4 || a < 4 || b > n - 5) return;
      function set(v, y0, y1, x0, x1, q) { for (var y = Math.max(0, y0); y < y1 && y <= self.th; y++) for (var x = Math.max(0, x0); x < x1 && x < n; x++) v[y * n + x] = q; }
      set(W, j - 1, j + rows + 1, a - 3, b + 4, 0); set(W, j - 5, j + rows + 6, a, b + 1, 1); set(L, j - 3, j + 1, a - 3, b + 4, 1); set(L, j + 1, j + rows + 3, a - 3, b + 4, 0);
      self.falls.push([(a + b) / 2 * T, j * T + 6]);
    });
    for (var k = 1; k <= rows; k++) for (var j = k; j <= this.th; j++) for (var i = 0; i < n; i++) { var c = j * n + i; if (L[c - k * n] && !L[c] && !W[c] && !this.depth[c]) { this.depth[c] = k; this.v.cliff[c] = 1; } }
  };
  P.tiles = function (g, name, v, rows) {
    var pic = pics[name], n = this.tw + 1; if (!pic) return; var h = pic.height / T / 4;
    for (var j = 0; j < this.th; j++) for (var i = 0; i < this.tw; i++) {
      var k = j * n + i, c = v ? v[k] | v[k + 1] << 1 | v[k + n] << 2 | v[k + n + 1] << 3 : 15;
      if (c) g.drawImage(pic, (c % 4 * 8 + i % 8) * T, ((c >> 2) * h + (rows ? rows(i, j) : j % h)) * T, T, T, i * T, j * T, T, T);
    }
  };
  P.put = function (name, x, y, o) { o = o || {}; var s = TH_[name]; if (!s) return; this.stand.push([y + (o.z || 0), x, y, name, o.flip || 0, o.shade == null ? .9 : o.shade, o.deep || 0]); if (o.occ !== false) this.occ.push([x, y, s[2], s[3]]); };
  P.flat = function (name, x, y, flip) { this.lie.push([name, x, y, flip || 0]); };
  P.hit = function (x, y, a, b) { return this.occ.some(function (o) { return Math.abs(x - o[0]) < o[2] / 2 + a && y - o[1] < b + 2 && o[1] - y < o[3] * .4 + b; }); };
  /* behind or under a panel? `pad` makes the panel bigger */
  P.under = function (x, y, pad) { pad = pad || 0; return this.solid.some(function (s) { return x > s[0] - pad && x < s[2] + pad && y > s[1] - pad && y < s[3] + pad; }); };
  P.bare = function (x, y) { return !this.is("path", x, y) && !this.is("road", x, y) && !this.is("water", x, y) && !this.is("cliff", x, y) && !this.is("woods", x, y) && !this.is("wall", x, y); };
  /* put it only where there is room, else skip it */
  P.maybe = function (name, x, y, o) { var s = TH_[name], w = s[2] / 2; if (this.hit(x, y, w * .8, 5) || this.under(x, y - 2, 4) || !this.bare(x, y) || !this.bare(x - w * .7, y) || !this.bare(x + w * .7, y)) return false; this.put(name, x, y, o); return true; };

  /* trees everywhere that is not `open`; deeper in the wood they turn blue, as in the game */
  P.forest = function (open, limits) {
    var self = this, r = this.r, n = this.tw + 1, far = new Float32Array(n * (this.th + 1)), i, j, k, pts = [];
    for (j = 0, k = 0; j <= this.th; j++) for (i = 0; i < n; i++, k++) far[k] = open(i * T, j * T) ? 0 : 1e4;
    for (j = 0, k = 0; j <= this.th; j++) for (i = 0; i < n; i++, k++) { if (i) far[k] = Math.min(far[k], far[k - 1] + T); if (j) far[k] = Math.min(far[k], far[k - n] + T, i ? far[k - n - 1] + T * 1.4 : 1e4, i < n - 1 ? far[k - n + 1] + T * 1.4 : 1e4); }
    for (j = this.th, k = far.length - 1; j >= 0; j--) for (i = n - 1; i >= 0; i--, k--) { if (i < n - 1) far[k] = Math.min(far[k], far[k + 1] + T); if (j < this.th) far[k] = Math.min(far[k], far[k + n] + T, i ? far[k + n - 1] + T * 1.4 : 1e4, i < n - 1 ? far[k + n + 1] + T * 1.4 : 1e4); }
    function deep(x, y) { var a = Math.max(0, Math.min(n - 1, Math.round(x / T))), b = Math.max(0, Math.min(self.th, Math.round(y / T))); return far[b * n + a]; }
    for (k = 0; k < far.length; k++) if (far[k] > 30 && far[k] < 1e4 && !this.v.water[k] && !this.v.cliff[k] && !this.v.nowood[k]) this.v.woods[k] = 1;
    function clear(x, y, h, w) { if (self.sky && y - h < self.sky(x)) return false; var bad = 0, all = 0; for (var a = -1; a <= 1; a++) for (var b = 0; b < 5; b++) { all++; var yy = y - 6 - (h - 6) * b / 4; if (yy > limits[0] && deep(x + a * w, yy) === 0 && !self.under(x + a * w, yy)) bad++; } return bad / all < .16; }
    var trees = new Uint8Array(far.length);
    for (var y = limits[0] + 4; y < limits[1] + 60; y += 15) for (var x = -10; x < this.W + 20; x += 25) {
      var X = x + r() * 15 - 7 + (Math.round(y / 15) % 2 ? 12 : 0), Y = y + r() * 11 - 5;
      if (Y > this.H || Y > limits[1] || deep(X, Y) < 9 || deep(X - 8, Y) < 5 || deep(X + 8, Y) < 5 || this.is("water", X, Y) || this.is("cliff", X, Y) || this.is("cliff", X, Y - 10) || this.under(X, Y, -8) || this.hit(X, Y, 7, 9)) continue;
      if (pts.slice(-160).some(function (p) { return Math.abs(X - p[0]) < 19 && Math.abs(Y - p[1]) < 12; })) continue;
      var t = r() < .36 ? "leaf_" + (1 + Math.floor(r() * 4)) : "pine_" + (1 + Math.floor(r() * 5)), d = deep(X, Y) * .8, name = null;
      if (clear(X, Y, TH_[t][3] * .92, TH_[t][2] * .3)) name = t;
      else { t = "pine_s" + (1 + Math.floor(r() * 3)); if (clear(X, Y, TH_[t][3] * .8, 12)) name = t; else if (r() < .55) name = ["bush_1", "bush_2", "bush_3", "lilac_1", "lilac_2", "bush_1", "rock_small"][Math.floor(r() * 7)]; }
      if (name && /leaf|pine/.test(name)) for (j = Math.max(0, Math.floor(Y / T) - 3); j <= Math.min(this.th, Math.floor(Y / T) + 1); j++) for (i = Math.max(0, Math.round(X / T) - 2); i <= Math.min(n - 1, Math.round(X / T) + 2); i++) trees[j * n + i] = Math.max(trees[j * n + i], Math.abs(i * T - X) < 15 ? 2 : 1);
      if (name) { pts.push([X, Y]); this.stand.push([Y, X, Y + 2, name, r() < .5 ? 1 : 0, 0, Math.max(0, Math.round(Math.min(.62, Math.max(0, d - 14) / 170) * 6))]); }
    }
    /* no dark ground where no tree came */
    for (k = 0; k < far.length; k++) if (trees[k] < (far[k] < 70 ? 2 : 1)) this.v.woods[k] = 0;
  };
  /* the start picture is night, the island is day: the colours change on the way down, in big dots like the sky of the picture */
  P.dusk = function (canvas) {
    var W = this.W, a = this.night[0], b = this.night[1], h = Math.ceil(b), t = document.createElement("canvas"), g = t.getContext("2d"), m = document.createElement("canvas"), q = m.getContext("2d"), c = 2;
    var B = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5], w = Math.ceil(W / c), n = Math.ceil(h / c), d = q.createImageData(w, n);
    t.width = W; t.height = h; m.width = w; m.height = n;
    for (var y = 0; y < n; y++) for (var x = 0; x < w; x++) {
      var k = 1 - (y * c - a + noise(x * c, y * c, 60) * 12) / (b - 14 - a), s = Math.max(0, Math.min(1, k)) * 5, f = Math.floor(s);
      d.data[(y * w + x) * 4 + 3] = Math.min(5, f + (s - f > (B[y % 4 * 4 + x % 4] + .5) / 16 ? 1 : 0)) * 51;
    }
    q.putImageData(d, 0, 0);
    g.drawImage(canvas, 0, 0); g.globalCompositeOperation = "multiply"; g.fillStyle = "#8570cc"; g.fillRect(0, 0, W, h); g.globalCompositeOperation = "source-over"; g.fillStyle = "rgba(48,36,104,.32)"; g.fillRect(0, 0, W, h);
    g.globalCompositeOperation = "destination-in"; g.drawImage(canvas, 0, 0); g.imageSmoothingEnabled = false; g.drawImage(m, 0, 0, w * c, n * c);
    canvas.getContext("2d").drawImage(t, 0, 0);
  };
  P.scatter = function (names, many, room, where) {
    for (var k = 0, tries = 0; k < many && tries < many * 14; tries++) {
      var x = 8 + this.r() * (this.W - 16), y = this.r() * this.H, s = TH_[names[0]];
      if ((where && !where(x, y)) || !this.bare(x, y) || !this.bare(x - room, y) || !this.bare(x + room, y) || !this.bare(x, y + 6) || this.under(x, y, 3) || this.hit(x, y, room, 5)) continue;
      this.flat(names[Math.floor(this.r() * names.length)], x, y); k++;
    }
  };

  var tints = {};
  function tinted(name, k) {
    var key = name + k; if (tints[key]) return tints[key];
    var s = TH_[name], c = document.createElement("canvas"), g = c.getContext("2d"); c.width = s[2]; c.height = s[3];
    g.drawImage(sheet, s[0], s[1], s[2], s[3], 0, 0, s[2], s[3]); g.globalCompositeOperation = "source-atop"; g.fillStyle = "rgba(30,48,88," + k / 6 + ")"; g.fillRect(0, 0, s[2], s[3]);
    return tints[key] = c;
  }
  function stamp(g, name, x, y, flip, deep) {
    var s = TH_[name]; x = Math.round(x); y = Math.round(y); g.save(); g.translate(x, y); if (flip) g.scale(-1, 1);
    if (deep) g.drawImage(tinted(name, deep), Math.round(-s[2] / 2), -s[3]); else g.drawImage(sheet, s[0], s[1], s[2], s[3], Math.round(-s[2] / 2), -s[3], s[2], s[3]);
    g.restore();
  }
  function shade(g, x, y, a, b) { x = Math.round(x); y = Math.round(y); g.fillStyle = "rgba(30,28,70,.3)"; for (var j = -Math.floor(b); j <= b; j++) { var w = Math.round(a * Math.sqrt(Math.max(0, 1 - j * j / (b * b)))); if (w) g.fillRect(x + 2 - w, y + j, w * 2, 1); } }
  P.paint = function (canvas, from) {
    var g = canvas.getContext("2d"), v = this.v, n = this.tw + 1, d = this.depth, self = this; canvas.width = this.W; canvas.height = this.H; g.imageSmoothingEnabled = false;
    g.save(); if (from) { g.beginPath(); g.rect(0, from, this.W, this.H); g.clip(); }
    this.tiles(g, "land"); this.tiles(g, "water", v.water);
    var rock = new Uint8Array(v.cliff.length), high = new Uint8Array(rock.length), k;
    for (k = 0; k < rock.length; k++) { high[k] = v.level[k] && !v.water[k] ? 1 : 0; rock[k] = v.cliff[k]; }
    for (k = n; k < rock.length - n; k++) if (high[k] && (v.cliff[k + n] || v.cliff[k + 1] || v.cliff[k - 1])) rock[k] = 1;
    this.tiles(g, "cliff", rock, function (i, j) { var c = j * n + i, m = 9; [c, c + 1, c + n, c + n + 1].forEach(function (q) { if (d[q]) m = Math.min(m, d[q]); }); return m === 9 ? 0 : Math.min(5, m - 1); });
    if (v.cliff.some(Boolean)) this.tiles(g, "land", high);
    ["earth", "floor", "woods", "path", "road"].forEach(function (name) { if (v[name].some(Boolean)) self.tiles(g, name, v[name]); });
    if (v.wall.some(Boolean)) this.tiles(g, "wall", v.wall, function (i, j) { return Math.max(0, Math.min(5, j - self.wallTop)); });
    this.lie.forEach(function (o) { stamp(g, o[0], o[1], o[2] + TH_[o[0]][3] / 2, o[3]); });
    if (this.hole) g.clearRect(0, this.hole[0], this.W, this.hole[1] - this.hole[0]);
    g.restore();
    this.stand.sort(function (a, b) { return a[0] - b[0]; }).forEach(function (o) { var s = TH_[o[3]]; if (o[5]) shade(g, o[1], o[2], s[2] * .5 * o[5], Math.min(9, s[2] * .13) + 2); stamp(g, o[3], o[1], o[2], o[4], o[6]); });
    if (this.night) this.dusk(canvas);
  };

  /* --- what each page looks like --- */
  var FLOWERS = [1, 2, 3, 4, 5, 6].map(function (i) { return "flowers_" + i; }), PEBBLES = [1, 2, 3, 4, 5, 6].map(function (i) { return "pebble_" + i; });
  function around(p, pad) { return function (x, y) { return p.under(x, y, pad + noise(x, y, 48) * 9); }; }
  function footer(p, z) {
    var y0 = Math.round(z.foot[0] / T) * T; p.wallTop = y0 / T; p.each("wall", function (x, y) { return y >= y0; });
    for (var x = 32; x < p.W + 32; x += 64) p.put(Math.round(x / 64) % 3 ? "battlement" : "battlement_b", x, y0 + 15, { shade: 0, z: 40 });
    p.torches = []; var many = Math.max(2, Math.round(p.W / 190)); for (var i = 0; i < many; i++) p.torches.push([Math.round((i + .5) * p.W / many), y0 - 4]);
  }
  var PLANS = {
    home: function (p, z) {
      var W = p.W, H = p.H, mid = W / 2, y0 = z.top, f = z.forest, b = z.village, i = z.island, c = z.cliff, h = z.field, s = z.shore, r = p.r, wide = W > 330;
      var ry = b[0] + (b[1] - b[0]) * .66, road = function (x) { return ry + Math.sin(x / 74 + .6) * 9; }; p.roadY = road;
      var pts = []; for (var x = -40; x <= W + 40; x += 20) pts.push([x, road(x)]);
      p.line("path", pts, 19); p.line("path", [[mid, z.top + 6], [mid - 6, f[0] + 60], [mid + 4, b[0]], [mid, road(mid)]], 13);
      /* the brook: a pond below the road, between the panels, over the cliff */
      var gap = z.brook == null ? mid : z.brook, edge = function (x) { return c[0] + 44 + noise(x, 7, 90) * 20; }, bank = c[1] - 26;
      p.each("level", function (x, y) { return y < edge(x); });
      p.each("water", function (x, y) { return Math.hypot((x - gap) / 1.7, y - i[0] - 2) < 26 || (y > i[0] && y < c[0] + 30 && Math.abs(x - gap) < 15) || (y > c[0] + 128 + noise(x, 40, 70) * 6 && y < bank + noise(x, 90, 60) * 10); });
      for (var k = 0; k < p.v.water.length; k++) if (p.v.water[k]) p.v.path[k] = 0;
      p.cliff(4, [gap]);
      p.each("earth", function (x, y) { return y > h[0] + 8 + noise(x, 3, 50) * 9 && y < s[0] + 14 + noise(x, 8, 60) * 12 && noise(x, y, 70) > -.62; });
      p.each("water", function (x, y) { return y > s[1] - 48 + noise(x, 21, 80) * 16 && y <= s[1] + 60; });
      p.river = [bank - 40, bank]; p.pond = [gap, i[0]];
      /* houses along the road, with a gap where the road from the forest comes in */
      var homes = ["house_cottage", "house_awning", "house_gable", "house_blue", "house_small", "house_long"], n = 0, x0 = wide ? 16 : -26, foot;
      var mill = W > 560 ? W * .885 : 0; if (mill) { p.put("mill", mill, road(mill) - 34); p.mill = [mill, road(mill) - 34 - 92]; }
      while (x0 < W && n < 9) {
        var name = homes[n % 6], w = TH_[name][2], cx = x0 + w / 2;
        if (Math.abs(cx - mid) < w / 2 + 20) { x0 = mid + 22; if (n > 8) break; cx = x0 + w / 2; if (Math.abs(cx - mid) < w / 2 + 18) { x0 += 10; continue; } }
        if (mill && cx + w / 2 > mill - 50) break;
        foot = road(cx) - 27 - r() * 9; p.put(name, cx, foot); n++;
        if (r() < .7) p.maybe(["barrel", "crate", "pot", "stool"][Math.floor(r() * 4)], cx + w / 2 + 7, foot + 2); x0 = cx + w / 2 + 18 + r() * 26;
      }
      [["well", .30, 46], ["cart", .60, 34], ["sign", .53, 26], ["hay", .08, 38], ["hay_small", .13, 42], ["scarecrow", .76, 44], ["lampost", .42, 28], ["logs_big", .92, 34], ["fence", .68, 48], ["fence", .73, 48], ["laundry", .20, 44], ["woodpile", .84, 40], ["stump", .97, 40]].forEach(function (o) { if ((wide || /well|cart|hay$|sign/.test(o[0])) && p.maybe(o[0], o[1] * W, road(o[1] * W) + o[2])) p.front.push([o[0], o[1] * W, road(o[1] * W) + o[2]]); });
      /* trees: thick beside the film, thin beside the island, none below the cliff */
      var near = around(p, 26);
      /* how high the trees may stand before the start picture: low in the middle, where the traveler is */
      p.sky = function (x) { var a = Math.min(1, Math.max(0, Math.abs(x - mid) - 34) / Math.max(120, mid - 34)); return y0 - 10 - 92 * a * a * (3 - 2 * a) - noise(x, 11, 34) * 9; };
      p.night = [z.top - 8, Math.min(z.top + 170, f[0] + 90)];
      p.forest(function (x, y) {
        if (y < z.top + 8) return false;
        if (y > c[0] + 30) return true;
        if (y > b[0] + 22 && y < i[0] + 30) return true;
        if (y < b[0] + 40 && Math.abs(x - mid) < 26 + noise(x, y, 30) * 6) return true;
        if (Math.abs(x - gap) < 40 && y > i[0]) return true;
        return near(x, y);
      }, [z.top - 6, c[0] + 20]);
      /* a dark row of pines at the back */
      for (x = -6; x < W + 16; x += 8 + r() * 7) { var room = z.top + 8 - p.sky(x), pine = ["pine_1", "pine_2", "pine_3", "pine_4", "pine_5", "pine_s1", "pine_s2", "pine_s3"].filter(function (q) { return TH_[q][3] <= room; }); if (pine.length) p.stand.push([z.top + 4, x, z.top + 6 + r() * 4, pine[Math.floor(r() * pine.length)], r() < .5 ? 1 : 0, 0, 4]); }
      for (x = 4; x < W + 20; x += 15 + r() * 12) p.stand.push([z.top + 9, x, z.top + 9 + r() * 6, ["bush_1", "bush_2", "bush_3", "rock_small", "lilac_1", "bush_1", "bush_3", "blocks_b"][Math.floor(r() * 8)], r() < .5 ? 1 : 0, 0, Math.abs(x - mid) < 40 ? 0 : Math.floor(r() * 3)]);
      for (k = 0; k < 7; k++) p.maybe(["lilac_1", "bush_2", "rock_a", "lilac_3", "rock_small", "bush_1", "rock_d"][k], (k + .5 + r() * .5) / 7 * W, c[0] + 18 + r() * 14);
      for (k = 0; k < 16; k++) { x = r() * W; p.flat(r() < .5 ? "reeds_1" : "reeds_2", x, bank + 4 + noise(x, 90, 60) * 10); }
      /* the old battlefield */
      var war = ["tornbanner_a", "tomb_b", "blade_a", "spear_a", "tornbanner_b", "helmets", "tomb_d", "wheel", "blade_b", "shield_a", "spear_b", "tornbanner_c", "blade_a", "shield_b", "rock_small", "spear_c"];
      for (k = 0, n = 0; k < 700 && n < Math.round(W / 14); k++) { x = 10 + r() * (W - 20); var y = h[0] + 26 + r() * (s[1] - 70 - h[0]); if (p.is("earth", x, y) && p.maybe(war[n % 16], x, y, { flip: r() < .5 ? 1 : 0 })) n++; }
      p.scatter(FLOWERS, Math.round(W * .2), 11, function (x, y) { return (y < h[0] - 10 && y > z.top + 24) || (y > s[0] + 16 && y < s[1] - 60); }); p.scatter(PEBBLES, Math.round(W * .16), 5, function (x, y) { return y > z.top + 14 && y < s[1]; });
      /* a last camp of the ogres on the beach */
      var camp = wide ? W * .72 : W * .5, cy = s[0] + 62; p.fires = [[camp, cy + 8]]; p.occ.push([camp, cy + 8, 60, 40]);
      [["hut_a", -86, -2], ["logs_big", 46, 16], ["weaponrack", 74, -8], ["menhir", 118, 6], ["sack_a", -40, 14], ["stoneogre_a", -190, 0], ["cypress_a", -230, 6], ["cypress_b", -262, -4], ["flagpole", 146, 0], ["cypress_a", -330, 4], ["rock_b", -376, 8], ["cypress_b", -440, 0], ["barrel", -300, 14], ["pine_s1", 176, 2]].forEach(function (o) { p.maybe(o[0], camp + o[1], cy + o[2]); });
      p.hole = [Math.floor(z.sea[0]), Math.ceil(z.sea[1])]; p.clouds = z.sea[0];
      footer(p, z);
    },
    glade: function (p, z) {
      var W = p.W, mid = W / 2, near = around(p, 24), r = p.r, top = z.glade[0], end = z.glade[1], cy = end - 34, pts = [];
      p.roadY = function (x) { return cy + Math.sin(x / 74 + .6) * 6; }; var road = !document.body.classList.contains("codex");
      if (road) { for (var x = -40; x <= W + 40; x += 20) pts.push([x, p.roadY(x)]); p.line("path", pts, 15); }
      p.forest(function (x, y) { return near(x, y) || (road && Math.abs(y - cy) < 36 + noise(x, y, 40) * 8); }, [0, end + (road ? -30 : 0)]);
      if (road) for (var k = 0; k < W / 60; k++) p.maybe(["barrel", "crate", "sign", "blade_a", "cart", "tornbanner_b", "well", "spear_a", "hay_small", "lampost", "shield_a", "logs_big"][k % 12], r() * W, cy - 24 - r() * 6);
      if (z.foot) footer(p, z);
      p.scatter(FLOWERS, Math.round(W * p.H / 9000), 11); p.scatter(PEBBLES, Math.round(W * p.H / 14000), 5);
    },
    lilies: function (p, z) {
      var W = p.W, mid = W / 2, r = p.r, end = z.glade[1], near = around(p, 60);
      p.each("road", function (x, y) { return Math.abs(x - mid) < 26 + noise(x, y, 40) * 6 && y < end; });
      p.forest(function (x, y) { return near(x, y) || (y > end - 90); }, [0, end - 70]);
      p.solid.forEach(function (s) {
        [["signpillar_b", s[0] - 40, s[1] + 130], ["signpillar_b", s[2] + 40, s[1] + 130], ["deadtree", s[0] - 62, s[3] - 40], ["column_a", s[2] + 46, s[3] - 110], ["blocks_b", s[2] + 60, s[3] - 70], ["arch_small", s[2] + 60, s[3] - 6], ["column_c", s[0] - 30, s[1] + 200], ["wall_a", s[0] - 60, s[1] + 260]].forEach(function (o) { p.maybe(o[0], o[1], o[2]); });
      });
      for (var k = 0; k < 9; k++) p.maybe(["column_c", "blocks_a", "stub_a", "wall_d", "runestone", "blocks_e", "column_b", "stub_b", "bench2"][k], (k + .3 + r() * .4) / 9 * W, end - 30 - r() * 36);
      if (z.foot) footer(p, z);
      p.scatter(["lilies_a", "lilies_b"], Math.round(W * p.H / 1500), 12); p.scatter(FLOWERS, Math.round(W * p.H / 9000), 10); p.scatter(PEBBLES, Math.round(W * p.H / 12000), 5);
    }
  };

  /* --- find out where everything is on the page, and paint --- */
  var canvas = document.createElement("canvas"), timer = 0, was = "";
  canvas.className = "ground"; canvas.setAttribute("aria-hidden", "true");
  World.canvas = canvas;
  function build() {
    var kind = document.body.dataset.world, plan = PLANS[kind]; if (!plan || !World.ready) return;
    var start = document.querySelector("[data-zone]"), foot = document.querySelector(".foot"), art = document.querySelector(".hero-art"), over = art ? 280 : 0, top = (art ? art.getBoundingClientRect().bottom : start.getBoundingClientRect().top) + scrollY - over;
    var showFoot = foot && getComputedStyle(foot).display !== "none", end = showFoot ? foot.getBoundingClientRect().bottom + scrollY : start.getBoundingClientRect().bottom + scrollY;
    var width = root.clientWidth, W = Math.ceil(width / Z), H = Math.ceil((end - top) / Z), z = { top: over / Z }, solid = [];
    document.querySelectorAll("[data-zone]").forEach(function (e) { var b = e.getBoundingClientRect(); z[e.dataset.zone] = [(b.top + scrollY - top) / Z, (b.bottom + scrollY - top) / Z]; });
    if (showFoot) { var fb = foot.getBoundingClientRect(); z.foot = [(fb.top + scrollY - top) / Z, H]; }
    document.querySelectorAll(".panel").forEach(function (e) { var b = e.getBoundingClientRect(); if (b.width && b.bottom + scrollY > top) solid.push([b.left / Z, (b.top + scrollY - top) / Z, b.right / Z, (b.bottom + scrollY - top) / Z]); });
    var map = document.querySelector(".island-map"), side = document.querySelector(".island-side");
    if (map && side) { var m = map.getBoundingClientRect(), q = side.getBoundingClientRect(); z.brook = q.left > m.right ? (m.right + q.left) / 2 / Z : W * .72; }
    var key = [W, H, solid.map(function (s) { return s.map(Math.round).join(); }).join(";")].join("|"); if (key === was) return; was = key;
    var p = new Place(W, H, World.seed); p.solid = solid; plan(p, z); World.place = p; World.top = top;
    canvas.style.top = top + "px"; canvas.style.width = W * Z + "px"; canvas.style.height = H * Z + "px"; canvas.width = W; canvas.height = H;
    p.paint(canvas, over / Z);
    if (!canvas.isConnected) document.body.appendChild(canvas);
    document.body.classList.add("painted");
    document.dispatchEvent(new CustomEvent("painted"));
  }
  World.later = function () { clearTimeout(timer); timer = setTimeout(build, 120); };
  /* page pixels: is there free ground here? */
  World.free = function (x, y, pad) {
    var p = World.place; if (!p) return false; x /= Z; y = (y - World.top) / Z; pad = (pad || 0) / Z;
    return x > 10 && x < p.W - 10 && y > 26 && y < p.H - 6 && !p.under(x, y, pad + 5) && !p.is("water", x, y) && !p.is("cliff", x, y) && !p.is("cliff", x, y - 8) && !p.is("woods", x, y) && !p.is("wall", x, y) && !p.occ.some(function (o) { return Math.abs(x - o[0]) < o[2] / 2 + 5 && y - o[1] < 5 && o[1] - y < o[3] * .8 + 3; });
  };
  /* a small picture of ground for one entry of the codex */
  World.scene = function (c, W, H, ground, seed) {
    if (!World.ready) return false;
    var p = new Place(W, H, seed), mid = W / 2, y0 = H - 26;
    if (ground !== "grass") p.each({ road: "road", earth: "earth", floor: "floor", path: "path" }[ground], function (x, y) { return Math.hypot((x - mid) / 2.3, y - y0 + 14) < 44 + noise(x, y, 40) * 14; });
    if (ground !== "floor") p.forest(function (x, y) { return y > H * .42 + noise(x, 5, 50) * 9; }, [0, H * .42]);
    else for (var i = 0; i < W / 90 + 1; i++) p.put(i % 2 ? "column_a" : "hornbanner", i * 90 + 14, H * .52);
    var near = { grass: ["barrel", "bush_1", "fence_short", "lilac_1"], path: ["barrel", "crate", "bush_2", "lilac_2"], road: ["blocks_b", "column_c", "lilac_3", "blocks_d"], earth: ["blade_a", "tomb_b", "spear_a", "helmets"], floor: ["stub_a", "crate", "barrel", "stub_b"] }[ground];
    near.forEach(function (n, k) { var x = mid + (k % 2 ? 1 : -1) * (74 + p.r() * (W / 2 - 100)); if (x > 14 && x < W - 14) p.put(n, x, y0 - 24 + p.r() * 30); });
    p.scatter(FLOWERS, Math.round(W / 24), 10, function (x, y) { return y > H * .5; }); p.scatter(PEBBLES, Math.round(W / 30), 5, function (x, y) { return y > H * .5; });
    p.paint(c); return true;
  };

  var need = { home: ["land", "water", "woods", "path", "cliff", "earth", "wall"], glade: ["land", "woods", "path", "wall"], lilies: ["land", "woods", "road", "wall"] }[document.body.dataset.world] || ["land"];
  if (document.body.classList.contains("codex")) need = need.concat(["road", "earth", "floor"]);
  Promise.all(need.map(function (n) { return load(DIR + n + ".webp").then(function (i) { pics[n] = i; }); }).concat(load(DIR + "things.webp").then(function (i) { sheet = World.sheet = i; }))).then(function () {
    if (!sheet) return; World.ready = true; build(); document.dispatchEvent(new CustomEvent("worldready"));
    if (window.ResizeObserver) { var o = new ResizeObserver(World.later); o.observe(document.body); document.querySelectorAll(".panel").forEach(function (e) { o.observe(e); }); }
  });
  addEventListener("resize", World.later); document.addEventListener("words", World.later);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(World.later);
})();
