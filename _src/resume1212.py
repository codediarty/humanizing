# -*- coding: utf-8 -*-
"""자소서 AI 표절검사 · 자소서 AI 티 안 나게(2026.12.12 대표 12:28 '한국휴머나이징 글자수 세기는 좀 식상한데 차라리 자소서 ai 표절검사
그리고 자소서 ai 티안나게 이거 두개를 잘 넣어서 만들어봐').
- 맨 위: 한국휴머나이징 무료 검사 칸(AI 표절검사 = AI 작성률 · AI 패턴 문장, 결과 · 결제 흐름은 첫 화면과 같음)
- 가운데: 자소서 AI 티 점검기(assets/resume-tone.js, 브라우저 안에서만 동작, 글을 서버로 보내지 않음)
- 주력 사이트의 자소서 쪽(한국휴머나이저 '자기소개서 AI 작성률 낮추기', AIMarker '자소서 AI 검사', 카피휴먼 '자기소개서 AI 검사',
  카피클린 '자소서 AI 검사' 글)과 제목 · 첫 화면 낱말이 겹치지 않게 '자소서 AI 표절검사' · '자소서 AI 티 안 나게'로 씀
- 문헌 표절(남의 글 베낌) 검사는 하지 않으므로 'AI 표절검사'의 뜻을 글 안에서 밝힘. 손님 글에 '자동' · 긴 줄표 없음
- 쓰는 곳: build.py __main__ 의 RS.build(globals()). 글자수 세기 쪽(character-count/)은 그대로 두고 이 쪽에서 링크
"""
from auto_home import BR, MAX_CHARS, WAS, won

TKV = "20261212b"
PATH = "resume-ai-plagiarism/"
PRICE = BR["hg"]["price"]


def _tbl(head, rows):
    return '<table class="au-tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
        "".join("<th>%s</th>" % h for h in head), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows))


def _ex(before, after):
    return '<div class="au-ex"><div class="b"><small>AI 티가 나는 문장</small>%s</div><div class="a"><small>내 경험이 보이는 문장</small>%s</div></div>' % (before, after)


S = {
    "crumb": "자소서 AI 표절검사",
    "title": "자소서 AI 표절검사 · 자소서 AI 티 안 나게 고치는 법 | 한국휴머나이징",
    "desc": "자소서 AI 표절검사: 자기소개서를 붙여 넣거나 파일로 올리면 AI 작성률과 AI 패턴 문장을 무료로 보여 드려요. 자소서 AI 티 점검기로 상투 표현 · 연결어 · 숫자 없는 문장을 찾아 AI 티 안 나게 고치는 법까지 정리했습니다.",
    "eyebrow": "자소서 AI 표절검사 · 무료",
    "h1": "자소서 AI 표절검사, <em>AI 티 안 나게 고치기까지</em>",
    "lead": "자기소개서를 붙여 넣거나 파일로 올리면 AI 작성률과 AI 패턴 문장을 바로 보여 드려요. 아래 AI 티 점검기로 상투 표현까지 찾아, 내 경험이 드러나는 문장으로 고쳐 보세요.",
    "tool": ('<section class="au-sec au-sec--soft" id="ai-ti"><div class="au-wrap"><div class="au-head"><p class="au-kick">AI 티 점검기</p>'
             '<h2 class="au-h2">자소서 AI 티, <em>어디서 나는지</em> 찾아 드려요</h2>'
             '<p class="au-sub">AI가 자소서에 자주 쓰는 상투 표현, 연결어, 꾸미는 말, 역량 낱말 나열을 표시하고 고치는 방향을 알려 드려요. 넣은 글은 이 브라우저 안에서만 점검합니다.</p></div>'
             '<div class="tk tk-tone" id="tkJaso"><div class="tk-card">'
             '<div class="tk-bar"><p class="tk-note"><b>위 검사 칸에 넣은 글을 그대로 가져올 수 있어요.</b></p>'
             '<div class="tk-acts" style="margin:0"><button type="button" class="tk-btn" data-pull>위 검사 칸의 글 가져오기</button><button type="button" class="tk-btn tk-btn--g" data-sample>예시 글 넣기</button></div></div>'
             '<textarea class="tk-ta" rows="9" placeholder="자소서 문항 답변을 붙여 넣으세요." aria-label="AI 티를 점검할 자소서" data-text></textarea>'
             '<div class="tk-acts"><button type="button" class="tk-btn tk-btn--p" data-run>AI 티 점검하기</button></div>'
             '<p class="tk-msg" data-msg aria-live="polite"></p>'
             '<div data-res hidden><div class="tk-meter" data-meter></div><div class="tk-sum" data-sum></div><div class="tk-view" data-view></div><ul class="tk-finds" data-finds></ul></div>'
             '<p class="tk-note" style="margin-top:12px">AI가 자주 쓰는 표현을 찾는 점검이에요. AI 작성률은 맨 위의 자소서 AI 표절검사로 확인하세요.</p>'
             '</div></div></div></section>'),
    "sections": [
        ("자소서 AI 표절검사란",
         "<p>자소서 AI 표절검사는 남의 글을 베꼈는지 보는 문헌 표절검사와 달리, <strong>글이 생성형 AI가 쓴 것처럼 보이는지</strong> 확인하는 검사예요. 맨 위 검사 칸에 자소서를 붙여 넣거나 한글 · 워드 · PDF 파일을 올리면 AI 작성률과 AI 패턴 문장을 문장마다 보여 드립니다.</p>"
         + _tbl(["구분", "무엇을 보나요", "결과", "고치는 법"],
                [("문헌 표절검사", "이미 있는 글과 겹치는 문장", "표절률 · 겹친 출처", "인용 표시, 내 말로 다시 쓰기"),
                 ("AI 표절검사", "생성형 AI가 쓴 글에서 자주 보이는 문장 패턴", "AI 작성률 · AI 패턴 문장", "내 경험 · 숫자 · 말투로 다시 쓰기")])
         + "<p>한국휴머나이징의 검사는 AI 표절검사예요. 문헌 표절은 보지 않으니, 남의 글을 인용했다면 출처를 밝혀 주세요.</p>"),
        ("자소서에서 AI 티가 나는 다섯 가지",
         "<ul><li><strong>상투적인 다짐</strong>: '최선을 다하겠습니다', '귀사의 발전에 기여하겠습니다'처럼 누구나 쓸 수 있는 문장.</li>"
         "<li><strong>역량 낱말 나열</strong>: '소통 능력, 책임감, 문제 해결 능력'을 한 문장에 늘어놓고 사례가 없는 경우.</li>"
         "<li><strong>연결어 반복</strong>: '또한', '이를 통해', '이러한 경험을 바탕으로'가 문장마다 붙는 경우.</li>"
         "<li><strong>숫자 없는 경험</strong>: 기간 · 인원 · 성과가 하나도 없이 '다양한 경험'으로만 쓴 경우.</li>"
         "<li><strong>비슷한 문장 길이</strong>: 모든 문장이 같은 길이 · 같은 구조로 이어지는 경우.</li></ul>"
         '<p class="au-exn">아래 예시 문장은 설명을 위해 만든 문장입니다.</p>'
         + _ex("다양한 경험을 통해 소통 능력과 책임감을 기를 수 있었습니다.", "주말 카페 아르바이트 2년 동안 단골 40명의 주문을 외워, 바쁜 시간에도 주문 실수를 한 달 1건 아래로 줄였습니다.")
         + _ex("이러한 경험을 바탕으로 귀사의 발전에 기여하겠습니다.", "입사 첫해에는 고객 문의 기록을 주제별로 정리해, 같은 질문에 답하는 시간을 줄이는 일부터 맡고 싶습니다.")),
        ("자소서 AI 티 안 나게 고치는 순서",
         "<ol><li><strong>AI 표절검사</strong>: 맨 위 검사 칸에서 AI 작성률과 AI 패턴 문장을 먼저 확인합니다.</li>"
         "<li><strong>AI 티 점검</strong>: 'AI 티 점검기'로 상투 표현 · 연결어 · 꾸미는 말이 어디에 있는지 찾습니다.</li>"
         "<li><strong>한 문장씩 다시 쓰기</strong>: 표시된 문장을 언제 · 어디서 · 무엇을 · 결과가 숫자로 어땠는지로 바꿉니다.</li>"
         "<li><strong>소리 내어 읽기</strong>: 면접에서 그대로 말할 수 있는 문장인지 확인합니다. 말로 하기 어색하면 내 말투가 아닌 거예요.</li>"
         "<li><strong>다시 검사</strong>: 같은 기준으로 다시 검사해 고치기 전과 뒤의 AI 작성률을 비교합니다.</li></ol>"),
        ("AI를 사용해 썼다면",
         "<p>회사마다 자소서에 AI를 사용하는 것에 대한 기준이 다르니, 채용 공고와 안내를 먼저 확인하세요. 가장 좋은 방법은 AI가 쓴 문장을 내 경험으로 다시 쓰는 것이에요.</p>"
         '<div class="au-note"><strong>고칠 시간이 없다면</strong> 한국휴머나이징이 자소서 전체를 우리말답게 윤문해, 올린 것과 같은 형식의 파일과 이메일로 드려요. '
         'AI 작성률 검사 결과확인서(PDF)도 함께 드리고, 문서 1건 정가 <s>' + won(WAS) + '</s> <strong>' + won(PRICE) + '</strong>입니다(' + MAX_CHARS + '까지). 특정 수치를 약속하지는 않아요.</div>'),
        ("글자 수까지 맞추려면",
         "<p>문항별 글자 수 제한이 있다면 <a href=\"/character-count/\">자소서 글자수 세기</a>에서 공백 포함 · 공백 제외 글자 수와 바이트를 함께 확인할 수 있어요. AI 티 점검기도 점검할 때 글자 수를 함께 보여 드립니다.</p>"),
    ],
    "faq": [
        ("자소서 AI 표절검사는 무료인가요?", "네. 회원가입 없이 무료로 AI 작성률과 AI 패턴 문장을 확인할 수 있어요. 넣은 글은 검사에만 사용하고 저장하지 않습니다."),
        ("문헌 표절(남의 글 베낌)도 검사하나요?", "아니요. 한국휴머나이징의 검사는 글이 생성형 AI가 쓴 것처럼 보이는지를 보는 AI 표절검사예요. 남의 글을 인용했다면 출처를 밝혀 주세요."),
        ("회사에서 쓰는 검사 도구와 결과가 같나요?", "같지 않을 수 있어요. 회사와 채용 플랫폼마다 쓰는 도구와 기준이 다르므로, 결과는 고칠 곳을 미리 찾는 용도로 사용하세요."),
        ("직접 썼는데 AI 작성률이 높게 나와요.", "반듯하게 정리된 글은 사람이 써도 높게 나올 수 있어요. AI 티 점검기로 상투 표현과 연결어를 찾아 줄이고, 경험을 숫자와 장면으로 구체화한 뒤 다시 검사해 보세요."),
        ("AI 티 점검기와 AI 표절검사는 무엇이 다른가요?", "AI 표절검사는 판별 엔진이 문장마다 AI 작성률을 계산해요. AI 티 점검기는 AI가 자소서에 자주 쓰는 표현을 규칙으로 찾아 주는 도구로, 이 브라우저 안에서만 동작합니다."),
        ("자소서 AI 티를 없애면 꼭 통과하나요?", "합격은 경험과 직무 적합성으로 정해져요. AI 티를 줄이는 것은 내 경험이 더 잘 보이게 하는 일이고, 특정 결과나 수치를 약속하지는 않습니다."),
    ],
    "related": [("character-count/", "자소서 글자수 세기"), ("guide/redundant-words/", "겹말 · 군더더기 줄이기"), ("translationese/", "번역투 고치기"), ("readability/", "문장 가독성")],
}


def build(ns):
    AH, HG, esc = ns["AH"], ns["HG"], ns["esc"]
    trail = [(S["crumb"], PATH)]
    body = AH.land_hero(HG, S["eyebrow"], S["h1"], S["lead"], ns["crumbs_html"](trail))
    body += S["tool"]
    body += ns["art_body"](S["sections"], S["faq"], S["related"])
    body += AH.price(HG) + AH.final(HG) + AH.cfg_div(HG)
    ns["page"](PATH, S["title"], S["desc"], body, ld=[ns["ld_crumbs"](trail)] + AH.ld_article(HG, PATH, S["h1"], S["desc"], S["faq"], "2026-12-12"),
               priority="0.9", lastmod="2026-12-12",
               extra_head=AH.css_link(HG) + '<link rel="stylesheet" href="/assets/tools.css?v=%s">' % TKV,
               tail=AH.tail_scripts(ns["VER"]) + '<script src="/assets/resume-tone.js?v=%s" defer></script>' % TKV)
