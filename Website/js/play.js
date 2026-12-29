/* Starts the game inside the page, with the bar of the game as loading bar. */
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); }, stage = $("stage"), canvas = $("game"), INFO = window.GAME_INFO || { files: {} };
  if (window.DOWNLOAD_WINDOWS) { $("windows").href = window.DOWNLOAD_WINDOWS; $("windows").hidden = false; }
  var started = false, running = false, tip = 0, state = null;

  /* the game asks for a multiple of 640 x 360, so that every pixel is equally big */
  function size() {
    var dpr = window.devicePixelRatio || 1, full = document.fullscreenElement === stage;
    if (!full) {
      var pad = getComputedStyle(stage.parentElement), room = stage.parentElement.clientWidth - parseFloat(pad.paddingLeft) - parseFloat(pad.paddingRight), tall = Math.max(240, innerHeight - 130), w = Math.min(room, tall * 16 / 9), k = Math.floor(w * dpr / 640);
      if (k >= 1) w = 640 * k / dpr;
      stage.style.width = w + "px"; stage.style.height = w * 9 / 16 + "px";
    } else { stage.style.width = stage.style.height = ""; }
    canvas.width = Math.round(stage.clientWidth * dpr); canvas.height = Math.round(stage.clientHeight * dpr);
  }
  addEventListener("resize", size); size();

  function full() {
    if (document.fullscreenElement) { document.exitFullscreen(); return; }
    var go = stage.requestFullscreen || stage.webkitRequestFullscreen;
    if (!go) return;
    Promise.resolve(go.call(stage, { navigationUI: "hide" })).then(function () {
      /* where the browser allows it, Esc goes to the game: hold it to leave full screen */
      if (navigator.keyboard && navigator.keyboard.lock) navigator.keyboard.lock(["Escape"]).catch(function () {});
    }).catch(function () {});
  }
  window.gameFullscreen = full;      /* the settings of the game use the same button */
  $("full").addEventListener("click", function () { full(); if (running) canvas.focus(); });
  document.addEventListener("fullscreenchange", function () { stage.classList.toggle("full", !!document.fullscreenElement); size(); if (running) canvas.focus(); });

  /* the engine is packed; the browser unpacks it while it comes in */
  var real = window.fetch.bind(window);
  window.fetch = function (what, how) {
    var url = typeof what === "string" ? what : what.url;
    if (!/index\.wasm$/.test(url)) return real(what, how);
    return real(url + ".packed", how).then(function (r) {
      if (!r.ok || !r.body) return r;
      return new Response(r.body.pipeThrough(new DecompressionStream("gzip")), { headers: { "Content-Type": "application/wasm" } });
    });
  };

  function words() {
    if (!state) return;
    var part = state.total ? state.now / state.total : 0;
    $("load-text").textContent = state.done ? Site.t("g_waking") : Site.t("g_loading") + " (" + Math.round(part * 100) + "%)";
    $("tip").textContent = Site.t("g_tip" + (tip % 5 + 1));
    $("bar").setAttribute("aria-valuenow", Math.round(part * 100));
    $("loading").style.setProperty("--part", part.toFixed(3));
  }
  document.addEventListener("words", words);
  function fail(key, why) { if (why) console.error(why); $("loading").hidden = true; $("start").hidden = true; $("error").hidden = false; $("error").dataset.t = key; $("error").textContent = Site.t(key); }

  $("start").addEventListener("click", function () {
    if (started) return;
    started = true;
    if (location.protocol === "file:") return fail("e_file");
    if (typeof window.Engine !== "function") return fail("e_load");
    if (window.Engine.getMissingFeatures({ threads: false }).length || typeof DecompressionStream === "undefined") return fail("e_webgl");
    $("start").hidden = true; $("loading").hidden = false;
    Life.spit(stage, ["sword_basic", "barrel", "sheep", "potion_health", "shield_a", "battle_axe", "crate", "potion_mana", "goldpile_a", "helmets", "halberd", "cabbage", "greatsword_earth", "goldkey"]);
    $("runner").appendChild(Site.figure("traveler_run_right", 1));
    state = { now: 0, total: Object.keys(INFO.files).reduce(function (a, k) { return a + INFO.files[k]; }, 0), done: false };
    words();
    var turn = setInterval(function () { tip++; words(); }, 6000);
    new window.Engine({
      args: [], canvas: canvas, canvasResizePolicy: 0, executable: "game/index", mainPack: "game/index.pck", focusCanvas: true, experimentalVK: false,
      ensureCrossOriginIsolationHeaders: false, gdextensionLibs: [], fileSizes: { "game/index.pck": INFO.files["index.pck"], "game/index.wasm": INFO.files["index.wasm"] }
    }).startGame({
      onProgress: function (now, total) { state.now = now; state.total = total || state.total; state.done = state.now >= state.total * .999; words(); }
    }).then(function () { clearInterval(turn); running = true; Life.rest(); /* everything for the game now */ stage.classList.add("on"); $("cover").hidden = true; size(); canvas.focus(); },
      function (e) { clearInterval(turn); fail("e_load", e); });
  });
  canvas.addEventListener("contextmenu", function (e) { e.preventDefault(); });
  /* arrow keys and space play the game, they do not move the page */
  canvas.addEventListener("keydown", function (e) { if (/^(Arrow|Space|Tab)/.test(e.code)) e.preventDefault(); });
})();
