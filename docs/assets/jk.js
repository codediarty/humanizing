/* 자소서킬러 사이트 동작 1.0 (2026.12.28): 머리글 · 휴대폰 메뉴 · 진단 칸으로 가기 · 전후 비교 · 나타남 · 차례 · 프롬프트 복사 · 아래 고정 버튼 */
(function () {
  'use strict';
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var RM = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* 머리글 그림자 · 휴대폰 메뉴 */
  var hd = $('#hd');
  function onScroll() { if (hd) hd.classList.toggle('on', window.scrollY > 6); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var JK = document.body && document.body.classList.contains('jk');   // 새 쪽(body.jk)에서만 하는 일과 모든 쪽에서 하는 일을 나눔(예전 쪽은 site.js 도 함께 돎)
  var mb = $('#jkMenu'), mn = $('#jkNav');
  if (mb && mn) {
    mb.addEventListener('click', function () { var on = !mn.classList.contains('open'); mn.classList.toggle('open', on); mb.setAttribute('aria-expanded', on ? 'true' : 'false'); });
    mn.addEventListener('click', function (e) { if (e.target.closest('a')) { mn.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); } });
  }

  /* 진단 칸으로 가는 버튼: 같은 쪽에 칸이 있으면 그리로 내려가 글 칸에 커서(예전 쪽은 site.js 가 맡음) */
  if (JK) document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-tool]'); if (!a) return;
    var t = document.getElementById('tool'); if (!t) return;
    e.preventDefault();
    var y = t.getBoundingClientRect().top + window.scrollY - (window.innerWidth < 761 ? 70 : 90);
    window.scrollTo({ top: y, behavior: RM ? 'auto' : 'smooth' });
    setTimeout(function () { var ta = document.getElementById('kcText'); if (ta) try { ta.focus({ preventScroll: true }); } catch (x) { ta.focus(); } }, RM ? 0 : 520);
    if (history.replaceState) try { history.replaceState(null, '', '#tool'); } catch (x) { /* 무시 */ }
  });

  /* 전후 비교(실제 측정 예시): 버튼으로 바꾸고, 손대기 전에는 4.5초마다 번갈아 보여 줌 */
  $$('[data-ba]').forEach(function (ba) {
    var btns = $$('[data-ba-to]', ba), num = $('[data-ba-n]', ba), band = $('[data-ba-band]', ba), lab = $('[data-ba-lab]', ba);
    var V = { before: { n: ba.getAttribute('data-b-n'), band: ba.getAttribute('data-b-band'), lab: ba.getAttribute('data-b-lab') },
              after: { n: ba.getAttribute('data-a-n'), band: ba.getAttribute('data-a-band'), lab: ba.getAttribute('data-a-lab') } };
    var auto = !RM, timer = null, cur = 'before';
    function show(v) {
      cur = v; ba.setAttribute('data-view', v);
      btns.forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-ba-to') === v ? 'true' : 'false'); });
      if (num) num.innerHTML = V[v].n + '<i>%</i>';
      if (band) band.textContent = V[v].band;
      if (lab) lab.textContent = V[v].lab;
    }
    btns.forEach(function (b) { b.addEventListener('click', function () { auto = false; if (timer) clearInterval(timer); show(b.getAttribute('data-ba-to')); }); });
    show('before');
    if (auto && 'IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (en) {
          if (en.isIntersecting && auto && !timer) timer = setInterval(function () { show(cur === 'before' ? 'after' : 'before'); }, 4500);
          if (!en.isIntersecting && timer) { clearInterval(timer); timer = null; }
        });
      }, { threshold: 0.35 });
      io.observe(ba);
    }
  });

  /* 나타남 */
  var rv = $$('.jk-rv');
  if (rv.length) {
    if (RM || !('IntersectionObserver' in window)) rv.forEach(function (el) { el.classList.add('in'); });
    else {
      var io2 = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io2.unobserve(en.target); } }); }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
      rv.forEach(function (el) { io2.observe(el); });
    }
    setTimeout(function () { rv.forEach(function (el) { el.classList.add('in'); }); }, 2600);
  }

  /* 글 쪽 차례: 지금 읽는 곳 표시 */
  var toc = $$('.jk-toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    var map = {};
    toc.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var io3 = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { toc.forEach(function (a) { a.classList.remove('on'); }); var a = map[en.target.id]; if (a) a.classList.add('on'); } });
    }, { rootMargin: '-20% 0px -70% 0px' });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) io3.observe(s); });
  }

  /* 프롬프트 복사 */
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-copy-prompt]'); if (!b) return;
    var box = b.closest('.jk-prompt'); if (!box) return;
    var body = box.querySelector('[data-pt]');
    var t = (box.getAttribute('data-text') || (body ? body.textContent : box.textContent) || '').trim();
    var done = function () { var o = b.textContent; b.textContent = '복사했어요'; setTimeout(function () { b.textContent = o; }, 1600); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(done, function () {});
    else { var ta = document.createElement('textarea'); ta.value = t; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); done(); } catch (x) { /* 무시 */ } document.body.removeChild(ta); }
  });

  /* 휴대폰 아래 버튼: 진단 칸 · 결과 칸이 보이면 숨김 */
  var mc = $('#jkMcta'), tool = document.getElementById('tool'), res = document.getElementById('kcRes');
  if (mc && 'IntersectionObserver' in window) {
    var vis = {};
    var io4 = new IntersectionObserver(function (es) {
      es.forEach(function (en) { vis[en.target.id] = en.isIntersecting; });
      mc.classList.toggle('hide', !!(vis.tool || (vis.kcRes && res && !res.hidden)));
    }, { threshold: 0.12 });
    if (tool) io4.observe(tool);
    if (res) io4.observe(res);
  }
})();

/* 2026.12.28 저녁: 새 쪽(디자인 3.0)은 site.js 를 읽지 않아 현황판 방문 신호가 빠져 있던 것을 되살림(site.js 의 신호 그대로, window.__lvOn 으로 두 번 보내지 않음) */
/* 실시간 현황판 신호(2026.11.26 · 현황판 1.0.0): 들어옴 · 화면을 보는 동안 30초마다 머묾 · 나감.
   글 · 이름 · 메일 · 토큰 코드는 보내지 않음(이 브라우저의 무작위 번호 · 본 쪽 주소 · 들어온 사이트 이름만). 검색 로봇은 보내지 않음. 실패해도 화면에 영향 없음 */
(function () {
  try {
    if (window.__lvOn) return; window.__lvOn = 1;
    if (Date.now() < Date.UTC(2026, 10, 26, 15, 0)) return;   // 2026.11.27 00:00(한국)부터 셈(대표 11.27 결정, 개인정보처리방침 11.26 알림 · 처음엔 12.03)
    var U = "https://script.google.com/macros/s/AKfycbynqa4gSpMjYlnOHPH6xaM3d2vys7aVMJHLuxQL_9osna0026p-Z6uywH2d4d0fzUbK_w/exec";
    var d = document, l = location, nav = navigator, S = null;
    if (nav.webdriver || /bot|crawl|spider|slurp|lighthouse|headless|facebookexternalhit|yeti|daumoa/i.test(nav.userAgent || "")) return;
    var host = l.hostname.replace(/^www\./, "");
    if (!/\./.test(host) || /localhost|127\.0\.0\.1|github\.io$/.test(host)) return;
    try { S = window.localStorage; } catch (e0) { S = null; }
    var gt = function (k) { try { return S ? S.getItem(k) : null; } catch (e) { return null; } };
    var st = function (k, v) { try { if (S) S.setItem(k, v); } catch (e) { /* 무시 */ } };
    var v = gt("lv_id"), f = 0;
    if (!v) { v = (Math.random().toString(36).slice(2, 10) + Date.now().toString(36)).slice(0, 16); f = 1; }   // 1.1: 저장은 들어옴을 보낼 때
    var day = new Date(Date.now() + 324e5).toISOString().slice(0, 10), n = gt("lv_day") !== day ? 1 : 0;
    var rf = ""; try { rf = d.referrer ? new URL(d.referrer).hostname.replace(/^www\./, "") : ""; } catch (e1) { rf = ""; }
    if (rf === host) rf = "";
    var send = function (t, x) {
      var q = U + "?a=h&t=" + t + "&s=" + encodeURIComponent(host) + "&v=" + v + "&p=" + encodeURIComponent(l.pathname.slice(0, 80)) + (x || "");
      try { if (nav.sendBeacon && nav.sendBeacon(q)) return; } catch (e2) { /* 아래로 */ }
      try { fetch(q, { method: "POST", mode: "no-cors", keepalive: true }); } catch (e3) { /* 무시 */ }
    };
    var c = 0, timer = 0, on = false;
    var beat = function () { if (d.visibilityState !== "visible") return; if (++c > 120) { clearInterval(timer); return; } send("h"); };
    var start = function () { if (on) return; on = true; if (f) st("lv_id", v); if (n) st("lv_day", day); send("v", "&n=" + n + "&f=" + f + "&r=" + encodeURIComponent(rf)); timer = setInterval(beat, 30000); };
    d.addEventListener("visibilitychange", function () { if (!on) return; send(d.visibilityState === "visible" ? "h" : "x"); });
    addEventListener("pagehide", function () { if (!on && !d.prerendering) start(); if (on) send("x"); });   // 1.1: 다 뜨기 전에 나가도 들어옴은 보냄
    var go = function () { setTimeout(start, 300); };
    var ready = function () { if (d.prerendering) d.addEventListener("prerenderingchange", go, { once: true }); else go(); };   // 1.1: 미리 열어 둔 쪽은 실제로 볼 때부터
    if (d.readyState === "loading") d.addEventListener("DOMContentLoaded", ready); else ready();   // 1.1: 쪽이 다 뜨기(load)를 기다리지 않음
  } catch (e) { /* 신호 실패는 무시 */ }
})();
