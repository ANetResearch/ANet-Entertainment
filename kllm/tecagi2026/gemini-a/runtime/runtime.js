/* kLLM deck runtime: stage scaling, navigation, speaker notes, video loading, counters. */
(function () {
  var MEDIA = document.documentElement.getAttribute("data-media") || "media/";
  var STATIC = /[?&]static\b/.test(location.search);
  if (STATIC) document.documentElement.classList.add("static");
  var stage = document.getElementById("stage");
  var slides = Array.prototype.slice.call(document.querySelectorAll("#stage > .slide"));
  var notes = document.getElementById("notes"), nh = document.getElementById("notes-h"), nt = document.getElementById("notes-t");
  var bar = document.getElementById("progress"), cur = -1;
  function fit() { stage.style.setProperty("--s", Math.min(window.innerWidth / 1920, window.innerHeight / 1080)); }
  function fmt(n, dec) { return Number(n).toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec }); }
  function countUp(el) {
    var to = parseFloat(el.getAttribute("data-to")), dec = parseInt(el.getAttribute("data-dec") || "0", 10), t0 = null, dur = 1400;
    if (STATIC) { el.textContent = fmt(to, dec); return; }
    function step(t) { if (!t0) t0 = t; var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3); el.textContent = fmt(to * e, dec); if (p < 1) requestAnimationFrame(step); }
    el.textContent = fmt(0, dec); requestAnimationFrame(step);
  }
  function load(v) { if (!v.getAttribute("src")) v.src = MEDIA + v.getAttribute("data-src"); }
  function videos(sl, on) {
    if (STATIC) return;
    Array.prototype.forEach.call(sl.querySelectorAll("video[data-src]"), function (v) {
      if (on) { load(v); try { v.currentTime = 0; } catch (e) {} var p = v.play(); if (p && p.catch) p.catch(function () {}); }
      else { try { v.pause(); } catch (e) {} }
    });
  }
  function go(i) {
    i = Math.max(0, Math.min(slides.length - 1, i));
    if (i === cur) return;
    if (cur >= 0) { slides[cur].classList.remove("active"); videos(slides[cur], false); }
    cur = i; var sl = slides[cur];
    sl.classList.add("active"); videos(sl, true);
    Array.prototype.forEach.call(sl.querySelectorAll(".count[data-to]"), countUp);
    var a = sl.querySelector("aside.notes");
    nh.textContent = (cur + 1) + " / " + slides.length + " · " + (sl.getAttribute("data-title") || "");
    nt.textContent = a ? a.textContent.trim() : "";
    bar.style.width = ((cur + 1) / slides.length * 100) + "%";
    if (location.hash !== "#" + (cur + 1)) history.replaceState(null, "", "#" + (cur + 1));
    if (!STATIC && slides[cur + 1]) Array.prototype.forEach.call(slides[cur + 1].querySelectorAll("video[data-src]"), function (v) { v.preload = "auto"; load(v); });
  }
  document.addEventListener("keydown", function (e) {
    var k = e.key;
    if (k === "ArrowRight" || k === "PageDown" || k === " " || k === "ArrowDown") { e.preventDefault(); go(cur + 1); }
    else if (k === "ArrowLeft" || k === "PageUp" || k === "ArrowUp") { e.preventDefault(); go(cur - 1); }
    else if (k === "Home") go(0);
    else if (k === "End") go(slides.length - 1);
    else if (k === "f" || k === "F") { if (!document.fullscreenElement) document.documentElement.requestFullscreen().catch(function () {}); else document.exitFullscreen(); }
    else if (k === "n" || k === "N") notes.classList.toggle("on");
  });
  document.addEventListener("click", function (e) {
    if (e.target.closest("#notes") || e.target.closest("a")) return;
    go(cur + (e.clientX > window.innerWidth * 0.5 ? 1 : -1));
  });
  var tx = null;
  document.addEventListener("touchstart", function (e) { tx = e.touches[0].clientX; }, { passive: true });
  document.addEventListener("touchend", function (e) { if (tx === null) return; var dx = e.changedTouches[0].clientX - tx; tx = null; if (Math.abs(dx) > 50) go(cur + (dx < 0 ? 1 : -1)); });
  window.addEventListener("resize", fit);
  window.addEventListener("hashchange", function () { var n = parseInt(location.hash.slice(1), 10); if (n) go(n - 1); });
  fit(); var s = parseInt(location.hash.slice(1), 10); go(s ? s - 1 : 0);
})();
