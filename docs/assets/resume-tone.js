/* 자소서 AI 티 점검기(2026.12.12). AI가 자소서에 자주 쓰는 표현을 찾는 규칙 기반 도구이며, 넣은 글은 이 브라우저 안에서만 다룹니다. */
(function () {
  'use strict';
  var root = document.getElementById('tkJaso');
  if (!root) return;
  var ta = root.querySelector('[data-text]');
  var res = root.querySelector('[data-res]');
  var sumEl = root.querySelector('[data-sum]');
  var meter = root.querySelector('[data-meter]');
  var view = root.querySelector('[data-view]');
  var listEl = root.querySelector('[data-finds]');
  var msg = root.querySelector('[data-msg]');
  var CAT = { cl: '상투 표현', ln: '연결어', em: '빈말 수식', sk: '역량 나열', hb: '문장 습관' };
  var KO = '가-힣';
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function say(s) { msg.textContent = s; clearTimeout(msg._t); msg._t = setTimeout(function () { msg.textContent = ''; }, 2600); }
  function nf(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }

  // [정규식, 갈래, 고치는 방향]
  var RULES = [
    ['다양한 (경험|활동|일)(을|들을|들)?', 'cl', '어떤 경험인지 이름을 쓰세요. 예: \'다양한 경험\' 대신 \'카페 아르바이트 2년\'.'],
    ['성장할 수 있었습니다|성장하는 계기가 되었습니다|성장의 (발판|밑거름)|한 단계 (더 )?성장', 'cl', '\'성장했다\' 대신 무엇을 할 수 있게 됐는지 쓰세요.'],
    ['(중요성|소중함|필요성|의미)을 (깨달았|느꼈|배웠|알게 되었)', 'cl', '깨달은 뒤 실제로 달라진 행동을 쓰면 AI 티가 줄어요.'],
    ['최선을 다하겠습니다|끊임없이 노력하겠습니다|열정을 (가지고|다해)|항상 노력하는|누구보다 (열심히|성실하게)', 'cl', '다짐보다 입사 뒤 첫해에 할 일을 구체적으로 쓰세요.'],
    ['(귀사|회사)의 (발전|성장)에 (기여|이바지)|기여할 수 있는 인재|필요한 인재가 되겠습니다', 'cl', '어떤 업무로, 어떻게 보탬이 될지 적어 보세요.'],
    ['어린 시절부터|어릴 때부터|어렸을 때부터', 'cl', '어린 시절로 시작하는 글이 많아요. 지원 직무와 바로 이어지는 장면으로 시작해 보세요.'],
    ['이러한 (경험|역량|강점)을 바탕으로|이를 바탕으로|이 경험을 (토대|바탕)로', 'ln', '앞 문장과 바로 이어 쓰면 빼도 뜻이 통해요.'],
    ['(^|[.!?\\n]\\s*)(또한|뿐만 아니라|더불어|나아가|결론적으로|이를 통해|이처럼|따라서)(?=[\\s,])', 'ln', '문장 첫머리의 연결어는 반 이상 빼도 됩니다.'],
    ['핵심적인|효과적으로|적극적으로|원활한|원활하게|긍정적인 영향|시너지|가치를 창출|극대화', 'em', '꾸미는 말 대신 숫자나 결과로 보여 주세요. 예: \'적극적으로 참여\' 대신 \'회의 10번 중 8번 발표\'.'],
    ['에 있어서|함으로써|되어지|되어졌', 'em', '번역투예요. 우리말 어순으로 바꾸면 자연스러워요.']
  ];
  var SKILLS = ['소통', '문제 해결', '리더십', '책임감', '협업', '도전 정신', '창의성', '성실함', '꼼꼼함', '배려', '열정', '팀워크', '적응력', '주도성'];

  function sentences(t) {
    var out = [], st = 0;
    for (var i = 0; i < t.length; i++) {
      var c = t[i];
      if (c === '\n') { push(st, i); st = i + 1; continue; }
      if (/[.!?]/.test(c) && (i + 1 >= t.length || /[\s"'”’)]/.test(t[i + 1]))) { push(st, i + 1); st = i + 1; }
    }
    push(st, t.length);
    return out;
    function push(a, b) { var s = t.slice(a, b); if (/[가-힣A-Za-z]/.test(s)) { var lead = s.length - s.replace(/^\s+/, '').length; out.push({ a: a + lead, b: b, s: s.trim() }); } }
  }

  function scan(t) {
    var f = [];
    RULES.forEach(function (r) {
      var re = new RegExp(r[0], 'g'), m;
      while ((m = re.exec(t))) {
        if (!m[0]) { re.lastIndex++; continue; }
        var a = m.index, w = m[0];
        if (r[1] === 'ln' && m[1] !== undefined && m[2]) { a += m[1].length; w = m[2]; }
        f.push({ a: a, b: a + w.length, o: w, c: r[1], n: r[2] });
      }
    });
    var ss = sentences(t);
    // 한 문장에 역량 낱말 세 개 이상
    ss.forEach(function (s) {
      var hit = SKILLS.filter(function (k) { return s.s.indexOf(k) >= 0; });
      if (hit.length >= 3) {
        var p = t.indexOf(hit[0], s.a);
        f.push({ a: p, b: p + hit[0].length, o: hit.join(' · '), c: 'sk', n: '역량 낱말을 나열하기보다 그 역량이 드러난 사례 하나를 쓰세요.' });
      }
    });
    // '저는'으로 시작하는 문장 · '~라고 생각합니다'
    var jeo = ss.filter(function (s) { return /^저는\s/.test(s.s); });
    if (jeo.length >= 4) jeo.slice(1).forEach(function (s) { f.push({ a: s.a, b: s.a + 2, o: '저는', c: 'hb', n: '\'저는\'으로 시작하는 문장이 ' + jeo.length + '번이에요. 주어를 빼도 뜻이 통하는 문장이 많아요.' }); });
    var think = [], tre = /(이라고|라고|다고) 생각합니다/g, tm;
    while ((tm = tre.exec(t))) think.push(tm);
    if (think.length >= 3) think.forEach(function (x) { f.push({ a: x.index, b: x.index + x[0].length, o: x[0], c: 'hb', n: '\'생각합니다\'가 ' + think.length + '번이에요. 단정해도 되는 곳은 단정하세요.' }); });
    var tong = [], ore = /(을|를) 통해(서)?/g, om;
    while ((om = ore.exec(t))) tong.push(om);
    if (tong.length >= 3) tong.forEach(function (x) { f.push({ a: x.index, b: x.index + x[0].length, o: x[0], c: 'hb', n: '\'~을 통해\'가 ' + tong.length + '번이에요. \'~하며\', \'~에서\'로 바꿔 보세요.' }); });
    f.sort(function (x, y) { return x.a - y.a || y.b - x.b; });
    var out = [], end = -1;
    f.forEach(function (x) { if (x.a >= end) { out.push(x); end = x.b; } });
    // 구체성 · 문장 길이
    var lens = ss.map(function (s) { return s.s.length; });
    var avg = lens.reduce(function (p, c) { return p + c; }, 0) / (lens.length || 1);
    var sd = Math.sqrt(lens.reduce(function (p, c) { return p + (c - avg) * (c - avg); }, 0) / (lens.length || 1));
    var cv = avg ? sd / avg : 0;
    var digits = (t.match(/\d+/g) || []).length;
    return { f: out, ss: ss.length, cv: cv, digits: digits };
  }

  function run() {
    var t = ta.value.replace(/\r\n?/g, '\n');
    if (!t.trim()) {
      var src = document.getElementById('kcText');
      if (src && src.value && src.value.trim()) { ta.value = src.value; t = ta.value.replace(/\r\n?/g, '\n'); say('위 검사 칸의 글을 가져왔어요.'); }
      else { res.hidden = true; say('점검할 자소서를 넣어 주세요.'); return; }
    }
    var r = scan(t);
    var by = { cl: 0, ln: 0, em: 0, sk: 0, hb: 0 };
    r.f.forEach(function (x) { by[x.c]++; });
    var chars = Array.from ? Array.from(t).length : t.length;
    var nosp = Array.from ? Array.from(t.replace(/\s/g, '')).length : t.replace(/\s/g, '').length;
    var extra = [];
    if (chars >= 300 && r.digits === 0) extra.push('숫자가 하나도 없어요. 기간 · 인원 · 성과를 숫자로 넣으면 AI 티가 줄고 설득력이 커져요.');
    if (r.ss >= 6 && r.cv < 0.25) extra.push('문장 길이가 거의 같아요. 짧은 문장을 섞으면 사람이 쓴 리듬이 살아나요.');
    var score = (by.cl * 3 + by.ln * 1.5 + by.em * 1.5 + by.sk * 2 + by.hb * 1) / Math.max(1, chars / 500) + extra.length * 2;
    var lv = score >= 8 ? ['high', '많음', 'AI가 자주 쓰는 표현이 많아요. 아래 표시된 곳부터 내 경험으로 바꿔 보세요.'] : score >= 3 ? ['mid', '보통', '몇 군데만 고치면 훨씬 내 글처럼 읽혀요.'] : ['low', '적음', 'AI 티 나는 표현이 거의 없어요. 위의 AI 표절검사로 AI 작성률도 확인해 보세요.'];
    meter.className = 'tk-meter is-' + lv[0];
    meter.innerHTML = '<b>AI 티 신호 · ' + lv[1] + '</b><span>' + lv[2] + '</span>';
    sumEl.innerHTML = ['cl', 'ln', 'em', 'sk', 'hb'].map(function (k) { return '<span><i class="tk-dot-' + k + '"></i>' + CAT[k] + ' ' + by[k] + '</span>'; }).join('') +
      '<span>숫자 ' + r.digits + '개</span><span>글자 수 ' + nf(chars) + '자 (공백 제외 ' + nf(nosp) + '자)</span>';
    var h = '', p = 0;
    r.f.forEach(function (x) { h += esc(t.slice(p, x.a)) + '<mark class="tk-c-' + x.c + '" title="' + esc(CAT[x.c] + ': ' + x.n) + '">' + esc(t.slice(x.a, x.b)) + '</mark>'; p = x.b; });
    view.innerHTML = h + esc(t.slice(p));
    var items = r.f.slice(0, 120).map(function (x) {
      return '<li><span class="tk-k tk-dot-' + x.c + '">' + CAT[x.c] + '</span><span class="tk-o">' + esc(x.o) + '</span><span class="tk-n">' + esc(x.n) + '</span></li>';
    });
    extra.forEach(function (e) { items.push('<li><span class="tk-k tk-dot-hb">구체성</span><span class="tk-n" style="flex-basis:auto">' + esc(e) + '</span></li>'); });
    listEl.innerHTML = items.length ? items.join('') : '<li>찾은 표현이 없어요.</li>';
    res.hidden = false;
  }

  root.querySelector('[data-run]').addEventListener('click', run);
  root.querySelector('[data-pull]').addEventListener('click', function () {
    var src = document.getElementById('kcText');
    if (src && src.value && src.value.trim()) { ta.value = src.value; run(); }
    else say('위 검사 칸에 넣은 글이 없어요. 여기에 바로 붙여 넣어도 됩니다.');
  });
  root.querySelector('[data-sample]').addEventListener('click', function () {
    ta.value = '저는 어린 시절부터 다양한 경험을 통해 소통 능력과 책임감, 문제 해결 능력을 길러 왔습니다. 대학 시절 학생회 활동을 통해 리더십의 중요성을 깨달았습니다. 또한 팀 프로젝트를 통해 협업의 소중함을 배웠습니다. 이러한 경험을 바탕으로 귀사의 발전에 기여할 수 있는 인재가 되겠습니다. 입사 후에도 끊임없이 노력하겠습니다.';
    run();
  });
})();
