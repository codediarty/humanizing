# -*- coding: utf-8 -*-
"""대학 과제 · 자소서 무료 도구 쪽(2026.12.12 대표 11:28 '사이트마다 거기에만 있는 기능이나 자료를 하나씩 … 형제들과 겹치지도 않게 대학과제, 자소서 쪽으로').
이 사이트만 맡는 도구: 자소서 글자수 세기(/character-count/).
- 형제 4곳이 서로 겹치지 않게 나눔: 한국휴머나이징 자소서 글자수 세기 · AIHuman 참고문헌 만들기 · Humani 레포트 · 자소서 말투 점검 · 카피체크 레포트 표지 만들기
- 주력 4곳(카피클린 · AIMarker · 카피휴먼 · 한국휴머나이저)의 검색어(AI 작성률 검사 · 낮추기, 휴머나이저, 카피킬러, AI 활용 증빙서)는 제목 · 설명에 쓰지 않음
- 도구는 브라우저 안에서만 동작(글 · 개인 정보를 서버로 보내지 않음). 모양 assets/tools.css, 동작 assets/charcount.js(원본 저장소 밖 _tools1212 와 같음)
- 손님 글에 '자동' · 긴 줄표를 쓰지 않음. 쓰는 곳: build.py __main__ 의 TK.build(globals())
"""
import json
import re

TKV = "20261212a"
K = 'hg'
PATH = 'character-count/'

S = {
 "title": "자소서 글자수 세기 · 공백 포함 · 제외 · 바이트 계산 | 한국휴머나이징",
 "desc": "자소서 글자수 세기: 붙여 넣으면 공백 포함 · 공백 제외 글자 수와 바이트(한글 2 · 3바이트)를 바로 세고, 문항별 제한에 맞춰 남은 글자 수를 보여 줍니다. 원고지 매수와 자주 쓴 낱말까지, 넣은 글은 서버로 보내지 않아요.",
 "eyebrow": "무료 도구 · 가입 없이 바로",
 "h1": "자소서 글자수 세기",
 "lead": "답변을 붙여 넣으면 공백 포함 · 공백 제외 글자 수와 바이트를 바로 세어 드려요. 문항마다 제한을 정하면 남은 글자 수와 넘친 글자 수도 함께 보여 줍니다.",
 "tool": "<div class=\"tk tk-count\" id=\"tkCount\"><div class=\"tk-bar\"><p class=\"tk-note\"><b>넣은 글은 이 브라우저 안에서만 셉니다.</b> 서버로 보내거나 저장하지 않아요.</p><label class=\"tk-chk\"><input type=\"checkbox\" data-crlf> 줄바꿈을 2자로 세기</label></div><div class=\"tk-items\" data-items><article class=\"tk-item\" data-item><div class=\"tk-item__hd\"><input class=\"tk-in tk-item__t\" type=\"text\" placeholder=\"문항 1 (제목은 적지 않아도 돼요)\" aria-label=\"문항 제목\" data-title><div class=\"tk-lim\"><label>제한<select class=\"tk-sel\" data-limit aria-label=\"글자 수 제한\"><option value=\"0\">없음</option><option value=\"300\">300</option><option value=\"500\">500</option><option value=\"600\">600</option><option value=\"700\">700</option><option value=\"800\">800</option><option value=\"1000\" selected>1,000</option><option value=\"1200\">1,200</option><option value=\"1500\">1,500</option><option value=\"2000\">2,000</option><option value=\"custom\">직접 입력</option></select></label><input class=\"tk-in tk-num\" type=\"number\" min=\"1\" max=\"100000\" inputmode=\"numeric\" placeholder=\"직접 입력\" aria-label=\"제한 직접 입력\" data-custom hidden><select class=\"tk-sel\" data-unit aria-label=\"세는 기준\"><option value=\"sp\">자 (공백 포함)</option><option value=\"nosp\">자 (공백 제외)</option><option value=\"b2\">바이트 (한글 2)</option><option value=\"b3\">바이트 (한글 3)</option></select></div></div><textarea class=\"tk-ta\" rows=\"9\" placeholder=\"자소서 문항 답변을 붙여 넣으세요.\" aria-label=\"글자 수를 셀 글\" data-text></textarea><div class=\"tk-prog\" data-prog hidden><i></i><span></span></div><dl class=\"tk-stats\" aria-live=\"polite\"><div><dt>공백 포함</dt><dd data-k=\"sp\">0</dd></div><div><dt>공백 제외</dt><dd data-k=\"nosp\">0</dd></div><div><dt>바이트 (한글 2)</dt><dd data-k=\"b2\">0</dd></div><div><dt>바이트 (한글 3)</dt><dd data-k=\"b3\">0</dd></div><div><dt>문장</dt><dd data-k=\"sent\">0</dd></div><div><dt>원고지 200자</dt><dd data-k=\"wgj\">0매</dd></div></dl><p class=\"tk-words\" data-words hidden></p><div class=\"tk-acts\"><button type=\"button\" class=\"tk-btn\" data-copy>글 복사</button><button type=\"button\" class=\"tk-btn tk-btn--g\" data-clear>지우기</button><button type=\"button\" class=\"tk-btn tk-btn--g\" data-del hidden>문항 빼기</button></div><p class=\"tk-msg\" data-msg aria-live=\"polite\"></p></article></div><div class=\"tk-foot\"><button type=\"button\" class=\"tk-btn tk-btn--p\" data-add>+ 문항 더하기</button><p class=\"tk-total\" data-total></p></div></div>",
 "faq": [
  [
   "자소서 글자 수는 공백 포함인가요, 공백 제외인가요?",
   "대부분 공백 포함 기준이지만 회사와 채용 사이트마다 다릅니다. 문항 안내의 '(공백 포함)' 또는 '(공백 제외)' 표기를 먼저 확인하고, 표기가 없다면 지원서 입력 칸이 보여 주는 글자 수에 맞추세요."
  ],
  [
   "줄바꿈도 글자 수에 들어가나요?",
   "공백 포함 기준에서는 보통 줄바꿈 하나를 1자로 셉니다. 줄바꿈을 2자로 세는 시스템도 있어, 위의 '줄바꿈을 2자로 세기'를 켜고 다시 확인할 수 있어요."
  ],
  [
   "바이트 제한은 어떻게 계산하나요?",
   "완성형(EUC-KR) 기준은 한글 1자를 2바이트, 유니코드(UTF-8) 기준은 3바이트로 셉니다. 영문 · 숫자 · 띄어쓰기는 두 기준 모두 1바이트예요. 위 도구는 두 값을 함께 보여 드립니다."
  ],
  [
   "원고지 매수는 어떻게 나오나요?",
   "200자 원고지 한 장을 20칸 10줄로 보고, 문단 첫 칸은 비운다고 쳐서 대략 계산한 값이에요. 실제 원고지 쓰기는 문장 부호와 띄어쓰기 규칙에 따라 조금 달라질 수 있습니다."
  ],
  [
   "넣은 글이 저장되거나 어딘가로 보내지나요?",
   "아니요. 글자 수는 이 브라우저 안에서만 계산하며 서버로 보내지 않고 저장하지도 않습니다. 창을 닫으면 넣은 글은 사라져요."
  ],
  [
   "지원 사이트와 숫자가 1~2자 다르게 나와요.",
   "줄바꿈, 앞뒤 빈칸, 특수 기호를 세는 방식이 달라 생기는 차이예요. 제출 직전에는 지원서 입력 칸이 보여 주는 숫자로 마지막 확인을 하세요."
  ]
 ],
 "related": [
  [
   "guide/redundant-words/",
   "겹말 · 군더더기 줄이기"
  ],
  [
   "guide/noun-chains/",
   "명사 나열 고치기"
  ],
  [
   "readability/",
   "문장 가독성"
  ],
  [
   "sentence-correction/",
   "AI 문장 교정"
  ]
 ],
 "cta": [
  "자소서를 다 썼다면, AI 작성률도 확인해 보세요",
  "파일이나 글을 넣으면 AI 작성률과 고칠 문장을 무료로 보여 드려요. 필요하면 문서 1건 19,000원으로 문서 전체를 윤문해 같은 형식의 파일로 드립니다.",
  "무료로 AI 작성률 검사"
 ],
 "js": "charcount.js",
 "crumb": "자소서 글자수 세기",
 "app": "자소서 글자수 세기",
 "sections": [
  [
   "공백 포함과 공백 제외, 무엇으로 세나요",
   "<p>자소서 문항의 글자 수 제한은 대부분 <strong>공백 포함</strong>을 기준으로 합니다. 띄어쓰기와 줄바꿈까지 한 글자로 센다는 뜻이에요. 다만 회사와 채용 사이트마다 기준이 달라서, 문항 안내에 '(공백 포함)' 또는 '(공백 제외)'가 적혀 있는지 먼저 확인하세요.</p><table class=\"au-tbl\"><thead><tr><th>기준</th><th>세는 것</th><th>예: '나는 학생이다'</th></tr></thead><tbody><tr><td>공백 포함</td><td>글자, 띄어쓰기, 줄바꿈</td><td>7자</td></tr><tr><td>공백 제외</td><td>글자만</td><td>6자</td></tr></tbody></table><p>안내에 기준이 없다면 지원서 입력 칸이 보여 주는 글자 수가 가장 정확합니다. 여기서 분량을 맞춘 뒤 입력 칸에 붙여 넣어 한 번 더 확인하세요.</p>"
  ],
  [
   "바이트로 셀 때: 한글 2바이트와 3바이트",
   "<p>공공기관이나 일부 채용 시스템은 글자 수 대신 <strong>바이트(byte)</strong>로 제한합니다. 같은 글이라도 시스템이 글자를 저장하는 방식에 따라 바이트가 달라져요.</p><table class=\"au-tbl\"><thead><tr><th>방식</th><th>한글 1자</th><th>영문 · 숫자 · 띄어쓰기</th><th>줄바꿈</th></tr></thead><tbody><tr><td>완성형(EUC-KR) 기준</td><td>2바이트</td><td>1바이트</td><td>1바이트(2바이트로 세는 곳도 있음)</td></tr><tr><td>유니코드(UTF-8) 기준</td><td>3바이트</td><td>1바이트</td><td>1바이트(2바이트로 세는 곳도 있음)</td></tr></tbody></table><p>예를 들어 한글 500자는 한글 2바이트 기준으로 1,000바이트, 3바이트 기준으로 1,500바이트입니다. 어느 기준인지 안내가 없다면 위 도구에서 두 값을 모두 보고, 큰 값이 제한을 넘지 않게 맞추면 안전해요.</p>"
  ],
  [
   "줄바꿈과 특수 기호는 어떻게 세나요",
   "<ul><li><strong>줄바꿈</strong>: 대부분 1자로 세지만, 줄바꿈을 두 글자(CR · LF)로 저장하는 시스템도 있어요. 위의 '줄바꿈을 2자로 세기'를 켜면 그 기준으로 다시 셉니다.</li><li><strong>앞뒤 빈칸</strong>: 글 앞뒤의 빈칸이나 빈 줄도 공백 포함 글자 수에 들어가요. 붙여 넣기 전에 지워 두세요.</li><li><strong>이모지 · 특수 기호</strong>: 사이트마다 세는 방식이 달라 1~2자 차이가 날 수 있어요. 자소서에는 쓰지 않는 편이 좋습니다.</li></ul>"
  ],
  [
   "분량을 줄여야 할 때, 늘려야 할 때",
   "<p><strong>줄여야 할 때</strong>는 뜻이 겹치는 말과 군더더기부터 덜어 내세요. '~하는 것이 가능하다'는 '~할 수 있다'로, 명사를 여러 개 이어 붙인 표현은 동사로 풀면 짧아지고 읽기도 쉬워집니다.</p><div class=\"au-ex\"><div class=\"b\"><small>고치기 전 · 공백 포함 37자</small>다양한 경험을 통해 문제 해결 능력을 향상시키는 것이 가능했습니다.</div><div class=\"a\"><small>고친 뒤 · 공백 포함 26자</small>여러 일을 겪으며 문제를 푸는 힘을 길렀습니다.</div></div><p class=\"au-exn\">위 예시 문장은 설명을 위해 만든 문장입니다.</p><p><strong>늘려야 할 때</strong>는 같은 말을 되풀이하기보다 경험을 구체적으로 채우세요. 언제, 어떤 역할로, 무엇을 했고, 결과가 숫자로 어떻게 남았는지를 더하면 분량과 설득력이 함께 늘어납니다.</p><p>위 도구의 '세 번 넘게 쓴 낱말'을 보면 되풀이한 말을 한눈에 찾을 수 있어요. 고치는 방법은 <a href=\"/guide/redundant-words/\">겹말 · 군더더기 줄이기</a>와 <a href=\"/guide/noun-chains/\">명사 나열 고치기</a>에 예시로 정리해 두었습니다.</p>"
  ],
  [
   "문항이 여러 개라면",
   "<p>자소서는 보통 문항이 여러 개예요. '+ 문항 더하기'로 칸을 늘리면 문항마다 제한과 기준을 따로 정하고, 맨 아래에서 전체 합계도 볼 수 있습니다. 문항 제목 칸에 회사 이름이나 문항 번호를 적어 두면 여러 곳에 지원할 때 헷갈리지 않아요.</p><p>넣은 글은 이 브라우저 안에서만 셉니다. 창을 닫으면 사라지니, 완성한 글은 따로 저장해 두세요.</p>"
  ]
 ]
}


def _tbl(head, rows):
    return '<table class="au-tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
        "".join("<th>%s</th>" % h for h in head), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows))


def _strip(s):
    return re.sub(r"<[^>]+>", "", s).replace("&middot;", "·").replace("&amp;", "&")


def body(ns):
    esc, AH = ns["esc"], ns["AH"]
    crumbs = ns["crumbs_html"]([(S["crumb"], PATH)])
    head = ('<section class="au-ph"><div class="au-wrap au-wrap--n">%s<p class="au-kick tk-kick">%s</p><h1 class="au-h1 au-h1--s">%s</h1><p class="au-lead">%s</p></div></section>'
            % (crumbs, esc(S["eyebrow"]), esc(S["h1"]), S["lead"]))
    tool = '<section class="tk-sec" aria-label="%s"><div class="au-wrap">%s</div></section>' % (esc(S["h1"]), S["tool"])
    toc = "".join('<li><a href="#s%d">%s</a></li>' % (i + 1, esc(h)) for i, (h, _) in enumerate(S["sections"]))
    secs = "".join('<section id="s%d"><h2>%s</h2>%s</section>' % (i + 1, esc(h), x) for i, (h, x) in enumerate(S["sections"]))
    qa = "".join('<details class="au-qa"><summary>%s<span>%s</span><i aria-hidden="true"></i></summary><p>%s</p></details>' % (AH.ic("q"), esc(q), a) for q, a in S["faq"])
    rel = "".join('<a class="au-chip" href="/%s">%s%s</a>' % (u, esc(t), AH.ic("arrow")) for u, t in S["related"])
    cta = ('<div class="au-artcta"><b>%s</b><p>%s</p><a class="au-btn au-btn--p" href="/#tool" data-tool>%s%s</a></div>'
           % (esc(S["cta"][0]), S["cta"][1], AH.ic("scan"), esc(S["cta"][2])))
    art = ('<div class="au-wrap au-wrap--n au-art"><nav class="au-toc" aria-label="이 글의 차례"><b>이 글의 차례</b><ol>%s</ol></nav>%s'
           '<section class="au-art__faq"><h2>자주 묻는 질문</h2><div class="au-faq">%s</div></section>'
           '<section class="au-art__rel"><h2>함께 보면 좋은 글</h2><div class="au-chips">%s</div></section>%s</div>') % (toc, secs, qa, rel, cta)
    return head + tool + art


def build(ns):
    SITE, BRAND = ns["SITE"], ns["BRAND"]
    url = SITE + "/" + PATH
    app = {"@type": "WebApplication", "@id": url + "#app", "name": S["app"], "url": url, "description": S["desc"],
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web", "inLanguage": "ko-KR", "isAccessibleForFree": True,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"}, "publisher": {"@type": "Organization", "name": BRAND}}
    faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for q, a in S["faq"]]}
    ns["page"](PATH, S["title"], S["desc"], body(ns), ld=[ns["ld_crumbs"]([(S["crumb"], PATH)]), app, faq], priority="0.8", lastmod="2026-12-12",
               extra_head=ns["AH"].css_link(K) + '<link rel="stylesheet" href="/assets/tools.css?v=%s">' % TKV,
               tail='<script src="/assets/%s?v=%s" defer></script>' % (S["js"], TKV))


def llms_lines(site):
    return ["- [%s](%s/%s): %s" % (S["title"].split(" | ")[0], site, PATH, S["desc"])]
