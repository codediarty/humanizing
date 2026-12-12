/* 자소서 글자수 세기(2026.12.12). 넣은 글은 이 브라우저 안에서만 세고 서버로 보내지 않습니다. */
(function () {
  'use strict';
  var root = document.getElementById('tkCount');
  if (!root) return;
  var list = root.querySelector('[data-items]');
  var tpl = list.querySelector('[data-item]');
  var addBtn = root.querySelector('[data-add]');
  var crlfBox = root.querySelector('[data-crlf]');
  var totalEl = root.querySelector('[data-total]');
  var MAX = 10;
  var enc = (typeof TextEncoder !== 'undefined') ? new TextEncoder() : null;
  var UNIT = { sp: '자', nosp: '자', b2: '바이트', b3: '바이트' };
  var STOP = {};
  ('있습니다 했습니다 합니다 됩니다 입니다 있었습니다 하였습니다 되었습니다 없습니다 같습니다 있는 하는 하고 하며 하여 했던 하게 있고 있어 있다 한다 했다 된다 이다 ' +
   '그 이 저 것 것을 것이 것은 수 제가 저는 저의 저를 나 나는 내가 우리 그리고 그래서 하지만 그러나 때 등 및 더 또 잘 위해서 대한 대해').split(' ').forEach(function (w) { STOP[w] = 1; });
  var JOSA = ['에서는', '으로는', '에서도', '에게서', '으로서', '으로써', '에서', '에게', '으로', '까지', '부터', '처럼', '보다', '마다', '이나', '과', '와', '은', '는', '이', '가', '을', '를', '에', '의', '도', '로', '만'];

  function cps(s) { return Array.from ? Array.from(s) : s.split(''); }
  function nf(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }

  function sentences(t) {
    var n = 0, cur = '';
    var a = cps(t);
    for (var i = 0; i < a.length; i++) {
      var c = a[i];
      if (c === '\n') { if (/[가-힣A-Za-z0-9]/.test(cur)) n++; cur = ''; continue; }
      cur += c;
      if (/[.!?。？！]/.test(c)) {
        var nx = a[i + 1];
        if (nx === undefined || /\s/.test(nx) || /["'”’)\]]/.test(nx)) { if (/[가-힣A-Za-z0-9]/.test(cur)) n++; cur = ''; }
      }
    }
    if (/[가-힣A-Za-z0-9]/.test(cur)) n++;
    return n;
  }

  function wongoji(t) {
    var lines = 0;
    t.split('\n').forEach(function (p) {
      var len = cps(p.trim()).length;
      if (!len) return;
      lines += Math.ceil((len + 1) / 20);
    });
    return lines ? Math.ceil(lines / 10) : 0;
  }

  function stripJosa(w) {
    for (var i = 0; i < JOSA.length; i++) {
      var j = JOSA[i];
      if (w.length - j.length >= 2 && w.slice(-j.length) === j) return w.slice(0, -j.length);
    }
    return w;
  }

  function topWords(t) {
    var toks = t.match(/[가-힣A-Za-z]{2,}/g) || [];
    var m = {};
    toks.forEach(function (w) {
      if (STOP[w]) return;
      w = stripJosa(w);
      if (w.length < 2 || STOP[w]) return;
      m[w] = (m[w] || 0) + 1;
    });
    return Object.keys(m).filter(function (k) { return m[k] >= 3; })
      .sort(function (a, b) { return m[b] - m[a] || a.localeCompare(b, 'ko'); }).slice(0, 8)
      .map(function (k) { return [k, m[k]]; });
  }

  function measure(t, crlf) {
    var nl = (t.match(/\n/g) || []).length;
    var extra = crlf ? nl : 0;
    var all = cps(t);
    var b2 = 0;
    for (var i = 0; i < all.length; i++) b2 += all[i].charCodeAt(0) < 0x80 ? 1 : 2;
    var b3 = enc ? enc.encode(t).length : unescape(encodeURIComponent(t)).length;
    return {
      sp: all.length + extra,
      nosp: cps(t.replace(/\s/g, '')).length,
      b2: b2 + extra,
      b3: b3 + extra,
      sent: sentences(t),
      wgj: wongoji(t)
    };
  }

  function limitOf(item) {
    var sel = item.querySelector('[data-limit]');
    var cus = item.querySelector('[data-custom]');
    if (sel.value === 'custom') { cus.hidden = false; return parseInt(cus.value, 10) || 0; }
    cus.hidden = true;
    return parseInt(sel.value, 10) || 0;
  }

  function update(item) {
    var t = item.querySelector('[data-text]').value;
    var r = measure(t, crlfBox && crlfBox.checked);
    item._m = r;
    item.querySelectorAll('[data-k]').forEach(function (dd) {
      var k = dd.getAttribute('data-k');
      dd.textContent = k === 'wgj' ? (r.wgj ? '약 ' + r.wgj + '매' : '0매') : nf(r[k]);
    });
    var unit = item.querySelector('[data-unit]').value;
    item.querySelectorAll('.tk-stats > div').forEach(function (d) {
      var dd = d.querySelector('[data-k]');
      d.classList.toggle('is-key', dd && dd.getAttribute('data-k') === unit);
    });
    var lim = limitOf(item);
    var prog = item.querySelector('[data-prog]');
    if (lim > 0) {
      var v = r[unit], u = UNIT[unit];
      var pct = Math.min(100, Math.round(v / lim * 1000) / 10);
      prog.hidden = false;
      prog.classList.toggle('is-over', v > lim);
      prog.classList.toggle('is-near', v <= lim && v >= lim * 0.9);
      prog.querySelector('i').style.width = pct + '%';
      prog.querySelector('span').textContent = v > lim
        ? nf(v) + ' / ' + nf(lim) + u + ' · ' + nf(v - lim) + u + ' 넘침'
        : nf(v) + ' / ' + nf(lim) + u + ' · ' + nf(lim - v) + u + ' 남음';
    } else {
      prog.hidden = true;
    }
    var wEl = item.querySelector('[data-words]');
    var tw = topWords(t);
    if (tw.length) {
      wEl.hidden = false;
      wEl.innerHTML = '<b>세 번 넘게 쓴 낱말</b> ' + tw.map(function (x) { return '<span>' + esc(x[0]) + ' ' + x[1] + '</span>'; }).join('');
    } else {
      wEl.hidden = true;
      wEl.innerHTML = '';
    }
    total();
  }

  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }

  function total() {
    var items = list.querySelectorAll('[data-item]');
    var sp = 0, nosp = 0;
    items.forEach(function (it) { if (it._m) { sp += it._m.sp; nosp += it._m.nosp; } });
    totalEl.innerHTML = items.length > 1 ? '문항 ' + items.length + '개 합계 <b>공백 포함 ' + nf(sp) + '자</b> · 공백 제외 ' + nf(nosp) + '자' : '';
    addBtn.disabled = items.length >= MAX;
    items.forEach(function (it, i) {
      var del = it.querySelector('[data-del]');
      if (del) del.hidden = items.length < 2;
      var t = it.querySelector('[data-title]');
      if (t) t.placeholder = '문항 ' + (i + 1) + ' (제목은 적지 않아도 돼요)';
    });
  }

  function flash(item, msg) {
    var m = item.querySelector('[data-msg]');
    if (!m) return;
    m.textContent = msg;
    clearTimeout(m._t);
    m._t = setTimeout(function () { m.textContent = ''; }, 2200);
  }

  function copyText(text, done) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(); });
    } else fallback();
    function fallback() {
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.top = '-1000px';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done(); } catch (e) { /* 복사가 막힌 브라우저 */ }
      document.body.removeChild(ta);
    }
  }

  function bind(item) {
    var ta = item.querySelector('[data-text]');
    ta.addEventListener('input', function () { update(item); });
    item.querySelector('[data-limit]').addEventListener('change', function () { update(item); if (this.value === 'custom') item.querySelector('[data-custom]').focus(); });
    item.querySelector('[data-custom]').addEventListener('input', function () { update(item); });
    item.querySelector('[data-unit]').addEventListener('change', function () { update(item); });
    item.querySelector('[data-copy]').addEventListener('click', function () {
      if (!ta.value) { flash(item, '복사할 글이 없어요.'); return; }
      copyText(ta.value, function () { flash(item, '글을 복사했어요.'); });
    });
    item.querySelector('[data-clear]').addEventListener('click', function () {
      if (ta.value && !window.confirm('이 문항의 글을 지울까요?')) return;
      ta.value = ''; update(item); ta.focus();
    });
    var del = item.querySelector('[data-del]');
    if (del) del.addEventListener('click', function () {
      if (list.querySelectorAll('[data-item]').length < 2) return;
      if (ta.value && !window.confirm('이 문항을 뺄까요? 글도 함께 지워져요.')) return;
      item.parentNode.removeChild(item);
      total();
    });
    update(item);
  }

  addBtn.addEventListener('click', function () {
    if (list.querySelectorAll('[data-item]').length >= MAX) return;
    var it = tpl.cloneNode(true);
    it._m = null;
    it.querySelectorAll('input[type=text],input[type=number],textarea').forEach(function (x) { x.value = ''; });
    var cur = list.querySelectorAll('[data-item]');
    var last = cur[cur.length - 1];
    it.querySelector('[data-limit]').value = last.querySelector('[data-limit]').value;
    it.querySelector('[data-unit]').value = last.querySelector('[data-unit]').value;
    if (last.querySelector('[data-limit]').value === 'custom') it.querySelector('[data-custom]').value = last.querySelector('[data-custom]').value;
    it.querySelectorAll('[id]').forEach(function (x) { x.removeAttribute('id'); });
    list.appendChild(it);
    bind(it);
    it.querySelector('[data-text]').focus();
  });
  if (crlfBox) crlfBox.addEventListener('change', function () { list.querySelectorAll('[data-item]').forEach(update); });
  bind(tpl);
})();
