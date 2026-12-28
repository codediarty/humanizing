# -*- coding: utf-8 -*-
"""자소서킬러(humanizing.ai.kr) 화면 틀 · 2026.12.28 전면 개편

- 새 쪽(body.jk, 색인): 첫 화면 · 글 쪽 15개(jk_content.py) · 요금 · 자주 묻는 질문 · 소개 · 가이드 모음 · 자소서 글자수 세기
- 머리 · 바닥 · 휴대폰 아래 버튼은 모든 쪽(예전 쪽 포함)에 이 파일 것을 씀
- 검사 칸(auto.js)은 형제와 같은 스크립트를 쓰되, jk_assets 가 만든 auto-jk.js · auto-jk.css 를 씀. 서버 · 결제로 가는 brand 는 그대로 '한국휴머나이징'
  (아임웹 260 상품 이름 · skkc 공통 코드 SIB 표 · KC서버 hg 칸이 이 이름으로 손님을 찾음. 바꾸려면 세 곳을 한꺼번에, 대표 승인 뒤)
- 손님 글 규칙: '검사' 대신 '진단', '자동'은 '자동 삭제'만, 줄표(—) 없음, '단추' 대신 '버튼', 카피클린 검색어(검사 · 표절 · 카피킬러 · AI 작성률 낮추기)는 색인 글에 쓰지 않음
"""
import difflib
import html
import hashlib
import json
import os
import re

import jk_content as C
from icons import ICONS

HERE = os.path.dirname(os.path.abspath(__file__))
esc = lambda s: html.escape(str(s), quote=True)
won = lambda n: "{:,}원".format(n)

BRAND = "자소서킬러"
BRAND_EN = "JASOSEO KILLER"
REG = "한국휴머나이징"          # 옛 이름(예전 글의 이름 바꾸기 · 서버 연결용 brand 에 씀)
PAYNAME = "자소서킬러"         # 2026.12.28 저녁(대표 19:52 '응 그렇게 해달라고'): 아임웹 260 상품 이름 '[자소서킬러] AI 작성률 낮추기' · 결제 뒤 메일 이름
SITE = "https://humanizing.ai.kr"
MAIL = "token@humanizing.ai.kr"
PRICE, WAS = 39000, 300000
OFF = int(round((WAS - PRICE) * 100.0 / WAS))
DATE = C.DATE
HG = "hg"

# 로고 3.0(12.28 12:52 대표가 준 로고 그림을 벡터로 다듬음, _src/brand/make_jk.py · logo_lib.py 가 만듦): 문서 판 + 파랑→보라 체크 + 기울인 '자소서킬러'
#   머리 · 바닥은 같은 그림 파일(docs/assets/img/jk-logo.svg)을 불러 씀(한 번 받으면 모든 쪽에서 다시 씀). 2.0 명조 '자.' · 1.0 'AI' 취소선 표지는 쓰지 않음
_LOGO_SVG = open(os.path.join(HERE, "brand", "jk_logo.svg"), encoding="utf-8").read()
_LOGO_V = hashlib.md5(_LOGO_SVG.encode("utf-8")).hexdigest()[:8]
_m = re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', _LOGO_SVG)
_LOGO_W = int(round(36 * float(_m.group(1)) / float(_m.group(2))))
LOGO_IMG = '<img src="/assets/img/jk-logo.svg?v=%s" alt="%s" width="%d" height="36" decoding="async">' % (_LOGO_V, "자소서킬러", _LOGO_W)


def ic(name, cls="jk-ic"):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, ICONS.get(name, ""))


LOGO = '<a class="jk-logo" href="/" aria-label="%s 홈">%s</a>' % (BRAND, LOGO_IMG)
LOGO_DARK = LOGO   # 바닥도 밝은 바탕(3.0)이라 같은 로고
ICON_BY_PATH = {"chatgpt-resume/": "chat", "ai-prompt/": "sparkle", "ai-signs/": "eye", "ai-experience/": "cpu", "resume-style/": "pen", "edit-site/": "scale",
                "large-company/": "layers", "public-company/": "shield", "new-grad/": "flag", "experienced/": "trend",
                "modoo-startup/": "rocket", "business-plan/": "target", "study-plan/": "cap", "scholarship/": "badge", "application/": "send", "character-count/": "sliders"}

NAV = [("chatgpt-resume/", "챗GPT 자소서"), ("ai-signs/", "AI 티 특징"), ("ai-prompt/", "프롬프트"), ("guide/", "가이드"), ("pricing/", "요금")]
MNAV = NAV + [("modoo-startup/", "모두의 창업 신청서"), ("business-plan/", "사업계획서"), ("character-count/", "자소서 글자수 세기"), ("faq/", "자주 묻는 질문")]


# ---------------- 머리 · 바닥 ----------------
def topbar():
    return ('<div class="jk-tb"><div class="jk-w"><span class="jk-tb__dot" aria-hidden="true"></span><span><b>AI 티 무료 진단</b> · 회원가입 없이 바로 결과</span>'
            '<span class="jk-tb__x">· 자소서 1건 39,000원 · 넣은 글은 진단 뒤 자동 삭제</span></div></div>')


def header(path):
    nav = "".join('<a href="/%s"%s>%s</a>' % (p, ' aria-current="page"' if path == p else "", t) for p, t in NAV)
    mnav = "".join('<a href="/%s">%s%s</a>' % (p, t, ic("arrow")) for p, t in MNAV)
    return (topbar() + '<header class="jk-hd" id="hd"><div class="jk-w">' + LOGO +
            '<nav class="jk-nav" aria-label="주요 메뉴">' + nav + '</nav>'
            '<div class="jk-hd__r"><a class="jk-btn jk-btn--p jk-btn--s" href="/#tool" data-tool>' + ic("search") + '<span class="jk-hl">무료 진단하기</span><span class="jk-hs">무료 진단</span></a>'
            '<button class="jk-menu" id="jkMenu" type="button" aria-label="메뉴 열기" aria-expanded="false" aria-controls="jkNav"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div></div></header>'
            '<nav class="jk-mnav" id="jkNav" aria-label="모바일 메뉴">' + mnav + '<a class="jk-mnav__cta" href="/#tool" data-tool>AI 티 무료 진단하기</a></nav>')


FT_COLS = [
    ("서비스", [("/#tool", "AI 티 무료 진단"), ("/pricing/", "AI 티 없애기 · 39,000원"), ("/faq/", "자주 묻는 질문"), ("/character-count/", "자소서 글자수 세기"), ("/humanize/", "토큰 코드 사용")]),
    ("자소서 AI 가이드", [("/" + a["path"], a["crumb"]) for a in C.ARTICLES if a["group"] == "resume"]),
    ("기업별 · 서류별", [("/" + a["path"], a["crumb"]) for a in C.ARTICLES if a["group"] in ("company", "doc")][:9]),
    ("회사 · 정책", [("/about/", "회사 소개"), ("/guide/", "가이드 모음"), ("/terms/", "이용약관"), ("/privacy/", "개인정보처리방침"), ("mailto:" + MAIL, "문의 " + MAIL)]),
]
FT_KW = [("", "자소서 AI 첨삭"), ("chatgpt-resume/", "챗GPT 자기소개서 수정"), ("ai-prompt/", "자소서 AI 느낌 없애기 프롬프트"), ("ai-signs/", "자소서 AI티 빼기"),
         ("ai-experience/", "AI 활용 경험 자소서"), ("resume-style/", "자소서 AI 문체 개선"), ("edit-site/", "자소서 첨삭 비용"), ("large-company/", "대기업 자소서 AI"),
         ("public-company/", "공기업 자기소개서 첨삭"), ("new-grad/", "신입 자소서 AI"), ("experienced/", "경력직 자기소개서 첨삭"), ("modoo-startup/", "모두의 창업 신청서"),
         ("business-plan/", "정부지원사업 사업계획서 AI"), ("study-plan/", "학업계획서 GPT"), ("scholarship/", "장학금 자소서 AI"), ("application/", "지원서 AI 프롬프트")]


def footer(biz):
    cols = "".join('<div><h4>%s</h4><ul>%s</ul></div>' % (h, "".join('<li><a href="%s">%s</a></li>' % (u, esc(t)) for u, t in L)) for h, L in FT_COLS)
    kw = "".join('<a href="/%s">%s</a>' % (u, esc(t)) for u, t in FT_KW)
    return ('<footer class="jk-ft"><div class="jk-w"><div class="jk-ft__top"><div class="jk-ft__about">' + LOGO_DARK +
            '<p>AI로 쓴 자소서에서 AI로 잡히는 문장을 찾아, 내용은 그대로 두고 사람이 쓴 문장처럼 고쳐요. 진단은 무료, 고친 파일은 올린 형식 그대로 받아요.</p></div>' + cols + '</div>'
            '<div class="jk-ft__kw"><b>자주 찾는 말</b><div>' + kw + '</div></div>'
            '<div class="jk-ft__biz"><b>운영</b> %s · 대표 %s · 사업자등록번호 %s · 통신판매업 신고 %s<br>%s · %s<br>'
            '자소서킬러는 성균관컨설팅이 운영하는 서비스이며, 결제는 운영사 성균관컨설팅의 안전결제로 진행돼요. 다른 서비스의 이름은 각 권리자의 상표이며 자소서킬러와 제휴 관계가 없어요. '
            'AI 작성률과 판정은 자소서킬러 판정 기준으로 계산한 값이에요.<br>© 2026 %s. All rights reserved.</div></div></footer>'
            '<div class="jk-mcta" id="jkMcta"><a class="jk-btn jk-btn--p" href="/#tool" data-tool>%sAI 티 무료 진단</a><a class="jk-btn jk-btn--o" href="/pricing/">39,000원</a></div>') % (
        biz["name"], biz["ceo"], biz["no"], biz["ecom"], biz["addr"], MAIL, BRAND, ic("search"))


# ---------------- 검사 칸(auto.js) 둘레 ----------------
TOOL_REP = [
    ('<i></i>AI 작성률 무료 검사</span>', '<i></i>자소서 AI 티 무료 진단</span>'),
    ('<label class="kc-sr" for="kcText">검사할 글</label>', '<label class="kc-sr" for="kcText">진단할 글</label>'),
    ('placeholder="검사할 내용을 입력하거나 문서를 업로드하세요.&#10;', 'placeholder="자소서를 붙여 넣거나 파일을 올려 주세요.&#10;'),
    ('>예시 글로 체험하기<', '>예시 자소서로 체험하기<'),
    ('<span>AI 작성률 무료 검사하기</span>', '<span>AI 티 무료 진단하기</span>'),
    ('<span>검사에 사용된 문서는 별도로 저장하지 않습니다.</span>', '<span>진단에 넣은 글은 따로 저장하지 않아요.</span>'),
]

AV = {}   # 판 번호(jk_assets.build)


def setup(ns, av):
    """build.py 의 AH(auto_home)를 자소서킬러판으로: 검사 칸 글 · 설정 · 스타일 · 스크립트. auto_home.py 파일은 형제와 같은 원본이라 고치지 않고 여기서 바꿔 끼움"""
    AV.update(av)
    AH = ns["AH"]
    o_tool, o_cfg = AH.tool_html, AH.cfg_json

    def tool_html(k):
        t = o_tool(k)
        for a, b in TOOL_REP:
            assert t.count(a) == 1, ("검사 칸 글 자리", a)
            t = t.replace(a, b)
        return t

    def cfg_json(k):
        cfg = json.loads(o_cfg(k))
        if k == HG:
            cfg["brandView"] = BRAND   # 화면 이름만(auto-jk.js). cfg.brand 는 결제 · 서버 연결용이라 그대로
            cfg["fine"] = "결제는 운영사 성균관컨설팅의 안전결제로 진행돼요. 결제 화면에는 상품명 [%s]로 보여요." % PAYNAME
            cfg["priceNote"] = "자소서 · 문서 1건 · 결제 즉시 시작"
            cfg["inc"] = ["가려진 문장까지 문서 전체 개선", "올린 파일과 같은 형식 · 이메일로도 발송", "AI 작성률 결과확인서(PDF) 함께 제공", "보통 5분 안에 완료"]
            cfg["txt"] = {"done": "AI 티 진단이 끝났어요.", "go": "지금 AI 티 없애기", "view": "상세 결과 보기", "again": "새 글 진단"}
        return json.dumps(cfg, ensure_ascii=False, separators=(",", ":"))

    def css_link(k=None):
        return '<link rel="stylesheet" href="/assets/auto-jk.css?v=%s">' % AV["css"]

    def head_extra(k=None):
        return ('<script>(function(){try{var s=location.search,h=location.hash;if(/[?&](pass|pay|paymentKey|orderId|pack|code)=/.test(s)||/^#(buy|charge|code)(-|$)/.test(h)){location.replace("/humanize/"+s+h);}}catch(e){}})();</script>'
                + css_link(k))

    def tail_scripts(textin_ver):
        return ('<script src="/assets/textin.js?v=%s" defer></script><script src="/assets/auto-jk.js?v=%s" defer></script>'
                '<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("[data-tool]");if(!a)return;setTimeout(function(){var t=document.getElementById("kcText");if(t)try{t.focus({preventScroll:true})}catch(x){}},500)});</script>') % (textin_ver, AV["js"])

    AH.tool_html, AH.cfg_json, AH.css_link, AH.head_extra, AH.tail_scripts = tool_html, cfg_json, css_link, head_extra, tail_scripts


def tool_card(AH, label="지금 바로 무료 진단", sub="결과는 몇 초면 나와요"):
    return ('<div class="jk-toolcard" id="tool"><div class="jk-toolcard__lb"><span><i class="jk-pulse" aria-hidden="true"></i>%s</span><small>%s</small></div>%s</div>'
            % (label, sub, AH.tool_html(HG)))


def res_block():
    return '<div class="jk-w jk-resw"><div class="kc kc-resx" id="kcRes" hidden aria-live="polite"></div></div>'


# ---------------- 실제 예시(demo.json 자기소개서) ----------------
def sample():
    d = json.load(open(os.path.join(HERE, "demo.json"), encoding="utf-8"))
    for S in d["samples"]:
        if "자기소개서" in S.get("file", ""):
            return S
    raise SystemExit("자기소개서 예시 없음")


def ba_texts():
    S = sample()
    flags = set(S.get("ai", []))
    sents = re.split(r"(?<=[.!?])\s+", S["src"].strip())
    before = " ".join(("<mark>%s</mark>" % esc(x)) if i in flags else esc(x) for i, x in enumerate(sents))
    A, B = re.findall(r"\S+\s*", S["src"]), re.findall(r"\S+\s*", S["dst"])
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        seg = "".join(B[j1:j2])
        if not seg:
            continue
        if op == "equal":
            out.append(esc(seg))
        else:
            core = seg.rstrip()
            out.append("<ins>%s</ins>%s" % (esc(core), esc(seg[len(core):])))
    return before, "".join(out), S


def real_example_ex():
    b, a, S = ba_texts()
    return C.EX(b, a, "고치기 전 · AI 작성률 %d%% 부적합" % S["before"]["rate"], "자소서킬러로 한 번 고친 뒤 · %d%% 안전" % S["after"]["rate"])


# ---------------- 구역 ----------------
def eb(t):
    return '<p class="jk-eb"><i aria-hidden="true"></i>%s</p>' % t


def proof(doc=False):
    unit = "문서 1건" if doc else "자소서 1건"
    return ('<ul class="jk-proof"><li>%s회원가입 없이 무료 진단</li><li>%s%s <b>39,000원</b></li><li>%s보통 5분 안에 완료</li></ul>' % (ic("check"), ic("check"), unit, ic("check")))


CK_CHIP = "카피킬러 AI 작성률 저감 효과"   # 색인 쪽에서 '카피킬러'를 쓰는 유일한 곳(대표 지시, check_page 가 이 말만 허용)


def hero_home(AH):
    S = sample()
    # 2026.12.28 10:58 대표 '카피킬러 AI작성률 저감효과 이걸 적어줘 저 박스 하나에': 셋째 알약(예전 HWP · DOCX · PDF · TXT, 형식은 진단 칸 안내에 있음).
    #   검색 결과 설명글에는 안 나오게 data-nosnippet(카피클린 검색어와 겹치지 않게)
    # 12.28 12:50 대표 '저감 효과 옆에 박스 공간에 AI 필터링 방지 이런거 적어': 넷째 알약(둘째 줄 빈자리)
    pr = ('<ul class="jk-proof"><li>%s실제 자소서 <span class="r">%d%%</span>&nbsp;→&nbsp;<span class="g">%d%%</span></li><li>%s회원가입 없이 무료 진단</li><li data-nosnippet>%s<b>%s</b></li>'
          '<li class="jk-proof--b">%s<b>AI 필터링 방지</b></li></ul>'
          % (ic("check"), S["before"]["rate"], S["after"]["rate"], ic("check"), ic("check"), CK_CHIP, ic("shield")))
    return ('<section class="jk-hero" id="top"><div class="jk-w jk-hero__in"><div class="jk-hero__copy">' + eb("자소서 AI 첨삭 · 자소서 AI 티 없애기") +
            # 12.28 12:09 대표 '찍 긋는 스타일 별로': 'AI 티' 취소선(jk-kill) 뺌. 3.0: 둘째 줄은 로고 '킬러'처럼 파랑→보라 글자
            '<h1 class="jk-h1">AI로 쓴 자소서,<br><em>AI 티 하나 없이.</em></h1>'
            # 12.28 12:17 대표 '습니다체와 내 경험, 숫자는 그대로 두고요 > 원문은 유지하고, AI 작성 패턴만 정밀하게 개선합니다. AI 필터링으로 인해 서류 심사에서 불이익을 받지 않도록 점검하세요. 경각심 느끼게'
            '<p class="jk-lead">원문은 유지하고, <b>AI 작성 패턴만 정밀하게</b> 개선합니다. 서류에서 AI로 잡히는 문장만 골라 사람이 쓴 문장으로 고치고, 고친 파일은 5분 안에 올린 형식 그대로 받습니다.</p>'
            '<p class="jk-alert">' + ic("alert") + '<span>AI 필터링으로 서류 심사에서 불이익을 받지 않도록, <b>제출 전에 반드시 점검하세요.</b></span></p>'
            + pr +
            '<div class="jk-hero__cta"><a class="jk-btn jk-btn--p jk-btn--l" href="#tool" data-tool>' + ic("search") + '무료로 AI 티 진단하기</a>'
            '<p class="jk-hero__price"><s>정가 300,000원</s> <b>39,000원</b> · 자소서 1건</p></div></div>'
            + tool_card(AH) + '</div></section>')


def stats_sec():
    return ('<section class="jk-sec jk-sec--ink" id="why"><div class="jk-w"><div class="jk-head"><p class="jk-kick">왜 지금 AI 티부터</p>'
            '<h2 class="jk-h2">AI로 쓴 자소서는 이미<br><em>열에 여섯</em>이에요</h2><p class="jk-sub">AI를 사용한 것보다, 모두가 비슷한 문장을 내는 게 문제예요. AI 티는 그 문장에서 나요.</p></div>'
            '<div class="jk-stats">'
            '<div class="jk-stat jk-rv"><b>64.4<small>%</small></b><p>2025년에 기업에 낸 자기소개서 가운데 생성형 AI로 쓴 것으로 의심된 비율이에요. 한 해 전에는 48.5%였어요.</p></div>'
            '<div class="jk-stat jk-rv"><b>20.6<small>%</small></b><p>모든 문항을 AI로 쓴 것으로 의심된 자소서 비율이에요. 한 해 전 8.9%에서 두 배 넘게 늘었어요.</p></div>'
            '<div class="jk-stat jk-rv"><b>700<small>곳+</small></b><p>자소서의 AI 작성 가능성까지 분석하는 서류 평가 · AI 면접 도구를 활용하는 기업 수예요(업체 발표).</p></div></div>'
            '<p class="jk-srcs">출처: ' + C.STAT_SRC + ', 디지털데일리 2026.8.12</p></div></section>')


def ba_sec(alt=True):
    b, a, S = ba_texts()
    return ('<section class="jk-sec%s" id="example"><div class="jk-w"><div class="jk-head"><p class="jk-kick">실제 측정 예시</p>'
            '<h2 class="jk-h2">같은 자소서, <em>AI 티만</em> 지웠어요</h2><p class="jk-sub">자기소개서 성장과정 문항을 자소서킬러로 한 번 고친 실제 결과예요. 습니다체와 경험은 그대로 두고, AI로 잡히던 문장의 짜임만 바꿨어요.</p></div>'
            '<div class="jk-ba jk-rv" data-ba data-view="before" data-b-n="%d" data-b-band="%s" data-b-lab="고치기 전" data-a-n="%d" data-a-band="%s" data-a-lab="자소서킬러로 한 번 고친 뒤">'
            '<div class="jk-ba__doc"><div class="jk-seg" role="group" aria-label="고치기 전과 뒤"><button type="button" data-ba-to="before" aria-pressed="true">고치기 전</button><button type="button" data-ba-to="after" aria-pressed="false">고친 뒤</button></div>'
            '<p class="jk-ba__file">%s%s</p><p class="jk-ba__txt"><span data-v="before">%s</span><span data-v="after">%s</span></p>'
            '<div class="jk-ba__legend"><span><i></i>AI로 잡힌 문장</span><span><i class="g"></i>고친 곳</span></div></div>'
            '<div class="jk-ba__side"><div class="jk-gauge"><small data-ba-lab>고치기 전</small><div class="jk-gauge__n" data-ba-n>%d<i>%%</i></div><span class="jk-gauge__band" data-ba-band>%s</span><div class="jk-gauge__bar"><i></i></div></div>'
            '<ul class="jk-ba__facts"><li><span>AI로 잡힌 문장</span><b>%d개 → %d개</b></li><li><span>문체</span><b>습니다체 그대로</b></li><li><span>경험 · 내용</span><b>원문 최대한 유지</b></li><li><span>받는 파일</span><b>DOCX 그대로</b></li></ul></div></div>'
            '<p class="jk-note">자소서킬러 엔진 실측(2026.11.21). 글마다 결과는 달라요.</p></div></section>') % (
        " jk-sec--alt" if alt else "", S["before"]["rate"], S["before"]["band"], S["after"]["rate"], S["after"]["band"],
        ic("file"), esc(S["file"]), b, a, S["before"]["rate"], S["before"]["band"], S["before"]["n"], S["after"]["n"])


STEPS = [("STEP 1", "무료", "AI 티 진단", "자소서를 붙여 넣거나 파일을 올리면 AI 작성률과 AI로 잡히는 문장을 바로 보여 드려요."),
         ("STEP 2", "39,000원", "결제 한 번", "결과 화면에서 바로 결제해요. 회원가입 없이 이메일만 적으면 돼요."),
         ("STEP 3", "보통 5분", "고친 파일 받기", "올린 것과 같은 형식의 파일과 AI 작성률 결과확인서(PDF)를 화면과 이메일로 받아요.")]


def steps_sec(alt=False):
    li = "".join('<li class="jk-step jk-rv"><span class="jk-step__n">%s</span><span class="jk-step__tag">%s</span><h3>%s</h3><p>%s</p></li>' % s for s in STEPS)
    return ('<section class="jk-sec%s" id="how"><div class="jk-w"><div class="jk-head"><p class="jk-kick">이용 방법</p><h2 class="jk-h2">진단은 무료,<br>고치는 건 <em>5분이면 끝나요</em></h2>'
            '<p class="jk-sub">상담이나 기다림 없이, 결제하는 순간 바로 시작돼요.</p></div><ol class="jk-steps">%s</ol></div></section>') % (" jk-sec--alt" if alt else "", li)


TELLS = [("누구나 쓸 수 있는 첫 문장", "저는 끊임없이 배우고 성장하는 사람입니다.", "도서관 근로 장학생으로 일한 2년 동안, 좌석 불만 쪽지를 매주 모아 정리했습니다."),
         ("'이러한 경험을 바탕으로' 마무리", "이러한 경험을 바탕으로 귀사의 발전에 기여하겠습니다.", "입사하면 고객 문의 기록부터 읽고, 같은 불만이 두 번 나오지 않게 고치겠습니다."),
         ("역량 낱말 나열", "소통 능력과 책임감, 문제 해결 능력을 두루 갖추었습니다.", "팀원 다섯 명의 일정이 겹칠 때, 회의를 30분으로 줄이자고 먼저 제안했습니다."),
         ("근거 없는 큰 말", "혁신적인 아이디어로 매출을 극대화했습니다.", "포장 문구를 바꾼 뒤 두 달 동안 재구매가 12% 늘었습니다.")]


def tells_sec():
    cards = "".join('<div class="jk-tell jk-rv"><span class="jk-tell__n">%02d</span><h3>%s</h3><p class="jk-tell__bad">%s</p><p class="jk-tell__good">%s</p></div>' % (
        i + 1, esc(t), esc(b), esc(g)) for i, (t, b, g) in enumerate(TELLS))
    return ('<section class="jk-sec jk-sec--alt" id="signs"><div class="jk-w"><div class="jk-head"><p class="jk-kick">AI 티는 문장에서 나요</p>'
            '<h2 class="jk-h2">이런 문장이 있으면<br><em>AI로 잡히기 쉬워요</em></h2><p class="jk-sub">자소서킬러는 이런 문장을 찾아, 내용은 두고 짜임만 사람이 쓴 문장처럼 고쳐요.</p></div>'
            '<div class="jk-grid jk-grid--2">%s</div><p class="jk-more"><a class="jk-link" href="/ai-signs/">AI 티 나는 자소서 특징 8가지 보기%s</a></p></div></section>') % (cards, ic("arrow"))


FEATS = [("pen", "습니다체 그대로", "문체를 바꾸지 않아요. 섞여 있던 끝맺음은 하나로 맞춰요."),
         ("fingerprint", "경험 · 숫자 · 이름 그대로", "숫자, 회사 이름, 인용은 그대로 두도록 만들었어요. 없는 경험을 지어내지 않아요."),
         ("cpu", "생성 AI를 사용하지 않아요", "사람 글로 만든 한국어 낱말 사전과 문장 규칙으로 고쳐서, AI 문장이 새로 생기지 않아요."),
         ("file", "올린 파일 그대로", "한글(HWP · HWPX) · 워드 파일은 바뀐 문단만 고쳐 같은 형식으로 돌려 드려요."),
         ("gauge", "결과확인서(PDF) 함께", "고치기 전과 뒤의 AI 작성률을 같은 기준으로 다시 재서 함께 드려요."),
         ("lock", "넣은 글은 자동 삭제", "진단에 넣은 글은 따로 저장하지 않아요. 결제한 문서도 7일 뒤 자동 삭제해요.")]


def feats_sec():
    f = "".join('<div class="jk-feat">%s<h3>%s</h3><p>%s</p></div>' % (ic(i), esc(h), esc(p)) for i, h, p in FEATS)
    return ('<section class="jk-sec" id="keep"><div class="jk-w"><div class="jk-head"><p class="jk-kick">고치는 것과 지키는 것</p>'
            '<h2 class="jk-h2">고칠 건 고치고,<br><em>내 것은 그대로</em></h2></div><div class="jk-feats jk-rv">%s</div></div></section>') % f


PRICE_INC = ["가려진 문장까지 자소서 전체를 한 번에 개선", "올린 파일과 같은 형식(한글 · 워드 · PDF · 텍스트)으로 받기", "AI 작성률 결과확인서(PDF) 함께 제공",
             "고치기 전과 뒤를 같은 기준으로 비교", "주문할 때 적은 이메일로도 발송"]


def price_sec(local=True, alt=False, doc=False):
    href = "#tool" if local else "/#tool"
    unit = "문서 1건" if doc else "자소서 1건"
    inc = "".join("<li>%s%s</li>" % (ic("check"), esc(x)) for x in PRICE_INC)
    return ('<section class="jk-sec%s" id="price"><div class="jk-w"><div class="jk-price jk-rv">'
            '<div class="jk-price__l"><span class="jk-price__nm">%sAI 티 없애기</span><h2 class="jk-price__h">%s,<br>결제 한 번으로 끝</h2>'
            '<p class="jk-price__was"><span>정가 <s>300,000원</s></span><span class="jk-price__off">%d%% 할인</span></p>'
            '<p class="jk-price__v">39,000<i>원</i></p><p class="jk-price__per">부가세 포함 · 문서 1건 · 문항 수와 길이 상관없이</p></div>'
            '<div class="jk-price__r"><ul class="jk-price__inc">%s</ul><a class="jk-btn jk-btn--p jk-btn--l" href="%s" data-tool>%s무료 진단부터 하기</a>'
            '<p class="jk-price__fine">결제는 운영사 성균관컨설팅 안전결제로 진행돼요. 회원가입 없이 이메일만 적으면 돼요.<br>토큰 코드가 있다면 <a href="/humanize/">토큰 도구</a>에서 그대로 사용하세요.</p></div>'
            '</div></div></section>') % (" jk-sec--alt" if alt else "", ic("zap"), unit, OFF, inc, href, ic("search"))


def cards(arts, cls="jk-grid jk-grid--3"):
    icons = {"resume": "pen", "company": "badge", "doc": "file"}
    return '<div class="%s">%s</div>' % (cls, "".join(
        '<a class="jk-card jk-rv" href="/%s"><span class="jk-card__ic">%s</span><h3>%s</h3><p>%s</p><span class="jk-card__more">자세히 보기%s</span></a>' % (
            a["path"], ic(ICON_BY_PATH.get(a["path"], icons.get(a["group"], "file"))), esc(a["crumb"]), esc(a["card"]), ic("arrow")) for a in arts))


def chips(items):
    return '<div class="jk-chips">%s</div>' % "".join('<a class="jk-chip" href="/%s">%s%s</a>' % (u, esc(t), ic("arrow")) for u, t in items)


def guides_sec(alt=True):
    res = [a for a in C.ARTICLES if a["group"] == "resume"]
    com = [(a["path"], a["crumb"]) for a in C.ARTICLES if a["group"] == "company"]
    return ('<section class="jk-sec%s" id="guides"><div class="jk-w"><div class="jk-head"><p class="jk-kick">자소서 AI 가이드</p>'
            '<h2 class="jk-h2">AI로 쓴 자소서,<br><em>상황별로</em> 고치는 법</h2></div>%s<div class="jk-chips-w">%s</div></div></section>') % (" jk-sec--alt" if alt else "", cards(res), chips(com))


def docs_sec(alt=False):
    docs = [a for a in C.ARTICLES if a["group"] == "doc"]
    cc = {"path": "character-count/", "group": "resume", "crumb": "자소서 글자수 세기", "card": "공백 포함 · 제외, 바이트까지 문항별로 세는 무료 도구"}
    return ('<section class="jk-sec%s" id="docs"><div class="jk-w"><div class="jk-head"><p class="jk-kick">자소서 말고도</p>'
            '<h2 class="jk-h2">내 글로 읽혀야 하는 서류라면<br><em>모두 같은 방법으로</em></h2>'
            '<p class="jk-sub">모두의 창업 신청서, 사업계획서, 학업계획서, 장학금 자소서, 지원서도 똑같이 진단하고 고쳐요. 값도 문서 1건 39,000원으로 같아요.</p></div>%s</div></section>') % (" jk-sec--alt" if alt else "", cards(docs + [cc]))


def faq_block(faq):
    return '<div class="jk-faq">%s</div>' % "".join('<details%s><summary>%s</summary><div>%s</div></details>' % (" open" if i == 0 else "", esc(q), a) for i, (q, a) in enumerate(faq))


def faq_sec(faq, h="결제 전에<br><em>가장 많이 묻는 것</em>", alt=True):
    return ('<section class="jk-sec%s" id="faq"><div class="jk-w"><div class="jk-head"><p class="jk-kick">자주 묻는 질문</p><h2 class="jk-h2">%s</h2>'
            '<p class="jk-sub">더 궁금한 점은 <a class="jk-link" href="/faq/">자주 묻는 질문</a>이나 <a class="jk-link" href="mailto:%s">%s</a>로 물어보세요.</p></div>%s</div></section>') % (
        " jk-sec--alt" if alt else "", h, MAIL, MAIL, faq_block(faq))


def final_sec(local=True):
    return ('<section class="jk-final"><div class="jk-w"><div class="jk-final__in"><div><h2>제출 전에, AI 티부터 확인하세요</h2>'
            '<p>무료로 진단하고, AI로 잡히는 문장이 있으면 그 자리에서 지우세요. 자소서 1건 39,000원.</p></div>'
            '<a class="jk-btn jk-btn--w jk-btn--l" href="%s" data-tool>%s무료로 AI 티 진단하기</a></div></div></section>') % ("#tool" if local else "/#tool", ic("search"))


# ---------------- 질문 ----------------
FAQ_SERVICE = [
    ("무료 진단만 해도 되나요?", "네. 회원가입 없이 무료예요. 결과를 보고 고치고 싶을 때만 결제하면 돼요."),
    ("무엇을 고쳐 주나요?", "AI 패턴이 남은 문장을 중심으로, 서류에서 AI로 잡히는 문장을 사람이 쓴 문장처럼 고쳐요. 내 경험과 숫자, 회사 이름, 습니다체는 그대로 두도록 만들었고 없는 내용을 새로 쓰지 않아요."),
    ("생성 AI로 다시 써 주는 건가요?", "아니요. 생성 AI를 사용하지 않는 한국어 문장 엔진이에요. 사람 글로 만든 낱말 사전과 문장 규칙으로 고쳐서, AI 문장이 새로 생기지 않아요."),
    ("어떤 파일을 올릴 수 있나요?", "한글(HWP · HWPX), 워드(DOCX), PDF, 텍스트 파일이에요. 글을 붙여 넣어도 돼요. 한글 · 워드 파일은 바뀐 문단만 고쳐 같은 형식으로 돌려 드리고, PDF는 본문 글로 새 PDF를 만들어 드려서 원래 꾸밈은 달라질 수 있어요."),
    ("얼마나 걸리나요?", "결제하면 바로 시작해 보통 5분 안에 끝나요. 화면에서 받고, 주문할 때 적은 이메일로도 보내 드려요."),
    ("문항이 여러 개인데 값이 달라지나요?", "아니요. 문항 수나 길이와 상관없이 문서 1건 39,000원이에요. 여러 문항을 한 파일에 모아 올리세요."),
    ("AI 작성률이 꼭 내려가나요?", "AI 작성률은 판별 모델이 매긴 추정값이라 도구마다 결과가 다를 수 있어요. 자소서킬러는 고치기 전과 뒤의 AI 작성률을 같은 기준으로 다시 재서 결과확인서(PDF)로 함께 드려요."),
    ("넣은 글은 저장되나요?", "진단에 넣은 글은 따로 저장하지 않고 진단 뒤 자동 삭제해요. 결제한 문서는 이어서 받기와 다시 개선을 위해 7일 동안만 보관한 뒤 자동 삭제해요."),
]
FAQ_PAY = [
    ("결제는 어디서 하나요?", "운영사 성균관컨설팅의 안전결제 화면에서 회원가입 없이 이메일만 적고 결제해요. 카드와 간편결제를 쓸 수 있어요. 결제 화면에는 상품명 [%s]로, 영수증에는 성균관컨설팅 이름으로 나와요." % PAYNAME),
    ("창을 닫았거나 화면이 넘어가지 않았어요.", "결제 완료 안내 메일의 버튼을 누르면 같은 주문으로 이어서 받을 수 있어요. 진단한 파일을 다시 올려 달라는 안내가 나오면 그 파일을 올려 주세요."),
    ("한 번 고쳤는데 아직 높으면요?", "받은 파일로 다시 진단해 보세요. 잡히는 문장이 남았다면 그 파일로 한 번 더 고칠 수 있어요(새로 결제해요). 판별 도구마다 기준이 달라 숫자가 똑같지는 않아요."),
    ("토큰 코드가 있어요.", "이미 받은 토큰 코드는 <a href=\"/humanize/\">토큰 도구</a>에서 그대로 사용할 수 있어요. 메일의 버튼을 누르면 그 화면으로 바로 열려요."),
]
FAQ_AI = [
    ("AI 작성률은 어떻게 계산하나요?", "문장마다 판별 모델이 AI 점수를 매기고, 그 점수를 문장의 글자 수만큼 반영해 글 전체의 AI 작성률을 내요. 20% 미만은 안전, 20~40%는 고위험, 40% 이상은 부적합으로 판정해요. 같은 글은 다시 진단해도 같은 값이 나와요."),
    ("직접 쓴 글도 AI로 나올 수 있나요?", "그럴 수 있어요. 놓치는 AI 글을 줄이려고 기준을 엄격하게 잡았기 때문에, 딱딱한 보고서체로 쓴 글은 사람이 써도 높게 나올 수 있어요. 이럴 때도 AI처럼 읽히는 문장만 고치면 오해를 줄일 수 있어요."),
    ("자소서에 AI를 사용하면 불합격인가요?", "기업과 기관마다 달라요. AI 판별 결과를 참고로만 보는 곳도 있고, 공고에 불이익을 줄 수 있다고 적은 곳도 있어요. 공고에 AI 사용 기준이 있다면 그 기준을 먼저 따르세요."),
    ("AI 티를 빼려고 맞춤법을 틀리거나 보이지 않는 글자를 넣어도 되나요?", "권하지 않아요. 맞춤법 실수는 감점이 될 수 있고, 보이지 않는 글자는 지원 시스템이나 판별 도구가 찾아내 부정행위로 볼 수 있어요."),
    ("영어 글도 되나요?", "자소서킬러는 한국어 문장에 맞춰 만든 엔진이에요. 한국어 글에서 가장 자연스러운 결과를 내요."),
]
HOME_FAQ = FAQ_SERVICE + FAQ_PAY[:2]


def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def ld_faq(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq]}


def ld_crumbs(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + u} for i, (n, u) in enumerate(trail)]}


def ld_product():
    return {"@type": "Product", "@id": SITE + "/#product", "name": BRAND + " AI 티 없애기", "brand": {"@type": "Brand", "name": BRAND},
            "description": "자소서와 지원 서류에서 AI로 잡히는 문장을 무료로 진단하고, 결제하면 내용은 그대로 두고 사람이 쓴 문장처럼 고쳐 올린 것과 같은 형식의 파일과 AI 작성률 결과확인서(PDF)로 드립니다.",
            "image": SITE + "/assets/img/jk-card.jpg",
            "offers": {"@type": "Offer", "price": str(PRICE), "priceCurrency": "KRW", "availability": "https://schema.org/InStock", "url": SITE + "/pricing/",
                       "priceSpecification": [{"@type": "UnitPriceSpecification", "price": str(PRICE), "priceCurrency": "KRW"},
                                              {"@type": "UnitPriceSpecification", "priceType": "https://schema.org/ListPrice", "price": str(WAS), "priceCurrency": "KRW"}],
                       "seller": {"@type": "Organization", "name": "성균관컨설팅"}}}


def ld_howto():
    return {"@type": "HowTo", "name": "자소서 AI 티 없애기", "inLanguage": "ko-KR", "totalTime": "PT5M",
            "step": [{"@type": "HowToStep", "position": i + 1, "name": s[2], "text": s[3], "url": SITE + "/#how"} for i, s in enumerate(STEPS)]}


def ld_app():
    return {"@type": "WebApplication", "@id": SITE + "/#app", "name": BRAND, "url": SITE + "/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web", "inLanguage": "ko-KR",
            "description": "AI로 쓴 자소서와 지원 서류의 AI 티를 무료로 진단하고, AI로 잡히는 문장을 사람이 쓴 문장처럼 고쳐 주는 서비스(문서 1건 39,000원).",
            "featureList": ["AI 티 무료 진단", "AI로 잡히는 문장 표시", "생성 AI 없는 한국어 문장 엔진으로 고치기", "한글 HWP · HWPX · 워드 DOCX 같은 형식으로 받기", "AI 작성률 결과확인서(PDF)"],
            "offers": {"@type": "AggregateOffer", "priceCurrency": "KRW", "lowPrice": "0", "highPrice": str(PRICE), "offerCount": "2"}, "publisher": {"@id": SITE + "/#org"}}


def ld_article(a):
    return {"@type": "Article", "headline": strip(a["h1"].replace("<br>", " "))[:110], "description": a["desc"], "inLanguage": "ko-KR", "datePublished": a.get("date", DATE), "dateModified": a.get("date", DATE),
            "author": {"@type": "Organization", "name": BRAND + " 편집팀", "url": SITE + "/about/"}, "publisher": {"@id": SITE + "/#org"},
            "mainEntityOfPage": SITE + "/" + a["path"], "image": [SITE + "/assets/img/og.png"]}


# ---------------- 쪽 만들기 ----------------
HOME_TITLE = "자소서 AI 첨삭 · 자소서 AI 티 없애기 | 자소서킬러"
HOME_DESC = "AI로 쓴 자소서에서 AI로 잡히는 문장만 골라 사람이 쓴 문장으로 고쳐 드려요. AI 티는 무료로 진단하고, 결제하면 습니다체와 경험 · 숫자는 그대로 둔 채 5분 안에 올린 파일 그대로 받아요. 자소서 1건 39,000원."


def crumbs_html(trail):
    li = '<li><a href="/">홈</a></li>' + "".join(('<li><a href="/%s">%s</a></li>' % (u, esc(n))) if i < len(trail) - 1 else ('<li aria-current="page">%s</li>' % esc(n)) for i, (n, u) in enumerate(trail))
    return '<ol class="jk-crumbs" aria-label="현재 위치">%s</ol>' % li


def build_home(ns):
    AH = ns["AH"]
    body = (hero_home(AH) + res_block() + stats_sec() + ba_sec() + steps_sec() + tells_sec() + feats_sec() + price_sec(alt=True) + guides_sec(alt=False) + docs_sec(alt=True)
            + faq_sec(HOME_FAQ, alt=False) + final_sec() + AH.cfg_div(HG))
    ns["page"]("", HOME_TITLE, HOME_DESC, body, ld=[ld_app(), ld_product(), ld_howto(), ld_faq(HOME_FAQ)], modern=True, priority="1.0", lastmod=DATE,
               extra_head=AH.head_extra(HG), tail=AH.tail_scripts(ns["VER"]))


def land_hero(AH, crumbs, eyebrow, h1, lead, doc=False, label="지금 바로 무료 진단"):
    return ('<section class="jk-hero jk-hero--land" id="top"><div class="jk-w jk-hero__in"><div class="jk-hero__copy">%s%s<h1 class="jk-h1 jk-h1--s">%s</h1><p class="jk-lead">%s</p>%s</div>%s</div></section>'
            % (crumbs, eb(esc(eyebrow)), h1.replace("<br>", " <br>"), lead, proof(doc), tool_card(AH, label)))   # br 앞 띄어쓰기: 휴대폰에서 br 을 숨겨도 낱말이 붙지 않게


TONE_REP = [("<b>위 검사 칸에 넣은 글을 그대로 가져올 수 있어요.</b>", "<b>위 진단 칸에 넣은 글을 그대로 가져올 수 있어요.</b>"),
            (">위 검사 칸의 글 가져오기<", ">위 진단 칸의 글 가져오기<"),
            ("AI가 자주 쓰는 표현을 찾는 점검이에요. AI 작성률은 맨 위의 자소서 AI 표절검사로 확인하세요.", "AI가 자주 쓰는 표현을 찾는 점검이에요. AI 작성률은 맨 위 진단 칸에서 확인하세요.")]


def tone_tool(RS):
    t = RS.S["tool"]
    i = t.index('<div class="tk tk-tone"')
    end = "</div></section>"
    assert t.endswith(end)
    t = t[i:len(t) - len(end)]
    for a, b in TONE_REP:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    return ('<section class="jk-sec jk-sec--tight jk-sec--alt" id="ai-ti"><div class="jk-w"><div class="jk-head"><p class="jk-kick">AI 티 점검기</p>'
            '<h2 class="jk-h2">내 자소서의 AI 티,<br><em>어디서 나는지</em> 찾아 드려요</h2>'
            '<p class="jk-sub">AI가 자소서에 자주 쓰는 상투 표현, 연결어, 꾸미는 말, 역량 낱말 나열을 표시하고 고치는 방향을 알려 드려요. 넣은 글은 이 브라우저 안에서만 점검해요.</p></div>%s</div></section>') % t


def art_body(a, sections, rel_items, upd=True):
    toc = "".join('<li><a href="#s%d">%s</a></li>' % (i + 1, esc(h)) for i, (h, _) in enumerate(sections)) + '<li><a href="#faq">자주 묻는 질문</a></li>'
    secs = "".join('<section id="s%d"><h2>%s</h2>%s</section>' % (i + 1, esc(h), x) for i, (h, x) in enumerate(sections))
    unit = "문서 1건" if a.get("group") == "doc" else "자소서 1건"
    cta = ('<div class="jk-artcta"><b>내 글은 AI 티가 얼마나 날까요?</b><p>맨 위 진단 칸에 붙여 넣으면 AI 작성률과 AI로 잡히는 문장을 무료로 보여 드려요. 고치면 습니다체와 내용은 그대로, 올린 파일과 같은 형식으로 받아요.</p>'
           '<a class="jk-btn jk-btn--p" href="#tool" data-tool>%s무료로 AI 티 진단하기</a><p class="jk-artcta__p"><s>300,000원</s> <b>39,000원</b> · %s</p></div>') % (ic("search"), unit)
    rel = '<div class="jk-rel"><h2>함께 보면 좋은 글</h2>%s</div>' % chips(rel_items)
    up = '<p class="jk-upd">%s 편집팀 · 고친 날 %s</p>' % (BRAND, a.get("date", DATE).replace("-", ".")) if upd else ""
    return ('<div class="jk-w"><div class="jk-art"><nav class="jk-toc" aria-label="이 글의 차례"><b>이 글의 차례</b><ol>%s</ol></nav><div class="jk-prose">%s'
            '<section id="faq"><h2>자주 묻는 질문</h2>%s</section>%s%s%s</div></div></div>') % (toc, secs, faq_block(a["faq"]), cta, rel, up)


def rel_list(paths):
    B = C.by_path()
    extra = {"pricing/": "요금 안내", "character-count/": "자소서 글자수 세기"}
    return [(p, B[p]["crumb"] if p in B else extra.get(p, p)) for p in paths]


def build_articles(ns):
    AH = ns["AH"]
    for a in C.ARTICLES:
        trail = [("가이드", "guide/"), (a["crumb"], a["path"])]
        secs = [(h, x.replace("%%REAL_EXAMPLE%%", real_example_ex())) for h, x in a["sections"]]
        body = land_hero(AH, crumbs_html(trail), a["eyebrow"], a["h1"], a["lead"], doc=(a["group"] == "doc"))
        body += res_block()
        extra_head, tail = AH.css_link(HG), AH.tail_scripts(ns["VER"])
        if a.get("tone_tool"):
            body += tone_tool(ns["RS"])
            extra_head += '<link rel="stylesheet" href="/assets/tools.css?v=%s">' % AV["tools"]
            tail += '<script src="/assets/jk-tone.js?v=%s" defer></script>' % AV["tone"]
        body += art_body(a, secs, rel_list(a["related"])) + price_sec(alt=True, doc=(a["group"] == "doc")) + AH.cfg_div(HG)
        ns["page"](a["path"], a["title"], a["desc"], body, ld=[ld_article(a), ld_faq(a["faq"]), ld_crumbs(trail)], modern=True, ptype="article",
                   priority="0.8", lastmod=a.get("date", DATE), extra_head=extra_head, tail=tail)


def build_pricing(ns):
    AH = ns["AH"]
    trail = [("요금", "pricing/")]
    faq = FAQ_PAY + [FAQ_SERVICE[5], FAQ_SERVICE[4], FAQ_SERVICE[7]]
    body = land_hero(AH, crumbs_html(trail), "요금", "자소서킬러 요금,<br><em>진단은 무료</em>예요",
                     "AI 티 없애기는 문서 1건 39,000원이에요. 문항 수나 길이와 상관없이 같은 값이고, 결제하면 바로 시작해 보통 5분 안에 끝나요.")
    body += res_block() + price_sec() + steps_sec(alt=True)
    body += ('<section class="jk-sec"><div class="jk-w jk-w--n"><div class="jk-head"><p class="jk-kick">문서 1건이란</p><h2 class="jk-h2">파일 하나면 <em>문서 1건</em>이에요</h2></div>'
             '<div class="jk-prose"><ul><li>자소서 여러 문항을 한 파일에 모아 올리면 문서 1건이에요.</li><li>자소서와 경력기술서, 대학원 자기소개서와 학업계획서처럼 함께 내는 서류도 한 파일로 모으면 문서 1건이에요.</li>'
             '<li>글을 붙여 넣어도 돼요. 붙여 넣은 글은 워드 파일로 돌려 드려요.</li><li>고친 파일로 한 번 더 고치고 싶다면 그 파일을 올려 새로 주문하면 돼요.</li></ul></div></div></section>')
    body += faq_sec(faq, "결제 · 받기<br><em>자주 묻는 질문</em>") + final_sec() + AH.cfg_div(HG)
    ns["page"]("pricing/", "요금 · AI 티 없애기 문서 1건 39,000원, 진단은 무료 | 자소서킬러",
               "자소서킬러 요금 안내. AI 티 진단은 무료이고, AI 티 없애기는 자소서 · 문서 1건 39,000원(정가 300,000원)이에요. 결제하면 바로 시작해 같은 형식의 파일과 AI 작성률 결과확인서(PDF)를 드려요.",
               body, ld=[ld_product(), ld_faq(faq), ld_crumbs(trail)], modern=True, priority="0.9", lastmod=DATE, extra_head=AH.css_link(HG), tail=AH.tail_scripts(ns["VER"]))


def simple_hero(trail, eyebrow, h1, lead, wide=False):
    return ('<section class="jk-hero jk-hero--land jk-hero--one"><div class="jk-w%s">%s%s<h1 class="jk-h1 jk-h1--s">%s</h1><p class="jk-lead">%s</p></div></section>'
            % ("" if wide else " jk-w--n", crumbs_html(trail), eb(esc(eyebrow)), h1.replace("<br>", " <br>"), lead))


def build_faq(ns):
    trail = [("자주 묻는 질문", "faq/")]
    groups = [("진단과 고치기", FAQ_SERVICE), ("결제와 받기", FAQ_PAY), ("자소서와 AI", FAQ_AI)]
    allq = [x for _, L in groups for x in L]
    body = simple_hero(trail, "자주 묻는 질문", "자주 묻는 질문", "AI 티 진단과 AI 티 없애기, 파일 형식, 결제와 받기, 자소서와 AI에 대해 자주 받는 질문을 모았어요.")
    body += '<section class="jk-sec jk-sec--tight"><div class="jk-w jk-w--n">%s</div></section>' % "".join('<h2 class="jk-faq-h">%s</h2>%s' % (h, faq_block(L)) for h, L in groups)
    body += final_sec(local=False)
    ns["page"]("faq/", "자주 묻는 질문 · AI 티 진단과 AI 티 없애기 | 자소서킬러",
               "자소서킬러가 무엇을 고치는지, 생성 AI를 사용하는지, 어떤 파일을 올릴 수 있는지, 글이 저장되는지, 결제는 어떻게 하는지 자주 묻는 질문에 답해 드려요.",
               body, ld=[ld_faq(allq), ld_crumbs(trail)], modern=True, priority="0.7", lastmod=DATE)


def build_about(ns):
    biz = ns["BIZ"]
    trail = [("회사 소개", "about/")]
    body = simple_hero(trail, "회사 소개", "자소서킬러 소개", "자소서킬러는 AI로 쓴 자소서와 지원 서류에서 AI로 잡히는 문장을 찾아, 내용은 그대로 두고 사람이 쓴 문장처럼 고치는 서비스예요.")
    prose = ('<h2>만든 까닭</h2><p>지원자 대부분이 AI를 사용해 자소서를 쓰면서, 서로 비슷한 문장이 담긴 서류가 크게 늘었어요. 문제는 AI를 사용했다는 사실보다 누가 써도 같은 문장이 남는 데 있어요. '
             '자소서킬러는 그 문장을 찾아 보여 주고, 원하면 내용은 그대로 둔 채 사람이 쓴 문장처럼 고쳐 드려요.</p>'
             '<h2>엔진</h2><ul><li><b>진단</b>: 문장마다 앞뒤 문맥과 함께 AI 점수를 매기는 결정적 판별 모델이에요. 같은 글은 다시 진단해도 같은 값이 나와요. 판정은 안전(20%% 미만), 고위험(20~40%%), 부적합(40%% 이상)이에요.</li>'
             '<li><b>고치기</b>: 생성 AI를 사용하지 않는 규칙 기반 엔진이에요. 사람 글 약 10억 2,600만 자로 만든 용언 사전 15,659개와 실제 쓰임 통계, 문장 규칙으로 고쳐요.</li>'
             '<li><b>보존</b>: 출시 기준 시험(사람 · AI 글 1,837편 × 6가지 설정, 583만 자)에서 사실 · 부정 표현 보존 100%%, 깨진 문장 0.00%%였어요.</li>'
             '<li><b>속도</b>: 엔진은 1,000자에 약 4ms로 고치고, 결제하면 보통 5분 안에 파일까지 받아요.</li></ul>'
             '<h2>글 보관</h2><p>회원가입이 없어요. 진단에 넣은 글은 따로 저장하지 않고 진단 뒤 자동 삭제해요. 결제한 문서는 이어서 받기와 다시 개선을 위해 7일 동안만 보관한 뒤 자동 삭제해요. 파일에서 글을 꺼내는 일은 이용자의 브라우저 안에서 해요.</p>'
             '<h2>이름 안내</h2><p>2026년 12월 28일, 서비스 이름을 한국휴머나이징에서 자소서킬러로 바꿨어요. 운영사와 결제 방식은 같고, 결제 화면의 상품명도 [%s]로 바뀌었어요.</p>'
             '<h2>운영</h2><div class="jk-tw"><table><tr><th>서비스</th><td>자소서킬러(humanizing.ai.kr)</td></tr><tr><th>운영사</th><td>%s</td></tr><tr><th>대표</th><td>%s</td></tr>'
             '<tr><th>사업자등록번호</th><td>%s</td></tr><tr><th>통신판매업 신고</th><td>%s</td></tr><tr><th>연구실</th><td>%s</td></tr><tr><th>문의</th><td><a href="mailto:%s">%s</a></td></tr></table></div>') % (
        PAYNAME, biz["name"], biz["ceo"], biz["no"], biz["ecom"], biz["addr"], MAIL, MAIL)
    body += '<section class="jk-sec jk-sec--tight"><div class="jk-w jk-w--n"><div class="jk-prose">%s</div></div></section>' % prose + final_sec(local=False)
    ns["page"]("about/", "회사 소개 · 자소서킬러 엔진과 운영사 | 자소서킬러", "자소서킬러는 AI로 쓴 자소서와 지원 서류의 AI 티를 진단하고 고치는 서비스예요. 진단 · 고치기 엔진, 글 보관 원칙, 운영사 정보를 안내해요.",
               body, ld=[ld_crumbs(trail)], modern=True, priority="0.5", lastmod=DATE)


def build_hub(ns):
    trail = [("가이드", "guide/")]
    blocks = ""
    for g, h, sub in C.GROUPS:
        arts = [a for a in C.ARTICLES if a["group"] == g]
        items = "".join('<a href="/%s"><small>%s</small><b>%s</b><span>%s</span></a>' % (a["path"], esc(a["eyebrow"]), esc(strip(a["h1"].replace("<br>", " "))), esc(a["card"])) for a in arts)
        blocks += '<section class="jk-sec jk-sec--tight" id="%s"><div class="jk-w"><div class="jk-head jk-head--l"><h2 class="jk-h2">%s</h2><p class="jk-sub">%s</p></div><div class="jk-hub">%s</div></div></section>' % (g, esc(h), esc(sub), items)
    body = simple_hero(trail, "자소서 AI 가이드", "자소서 AI 첨삭 가이드", "챗GPT로 쓴 자소서를 고치는 순서부터 기업별 첨삭 포인트, 모두의 창업 신청서와 사업계획서까지. AI 티 없이 내 글로 읽히게 쓰는 법을 모았어요.", wide=True) + blocks + final_sec(local=False)
    coll = {"@type": "CollectionPage", "name": "자소서 AI 첨삭 가이드", "url": SITE + "/guide/", "hasPart": [{"@type": "Article", "headline": a["crumb"], "url": SITE + "/" + a["path"]} for a in C.ARTICLES]}
    ns["page"]("guide/", "자소서 AI 첨삭 가이드 · 기업별 · 상황별 · 사업계획서까지 | 자소서킬러",
               "챗GPT 자소서 첨삭, AI 티 나는 자소서 특징, 자소서 프롬프트, 대기업 · 공기업 · 신입 · 경력직 첨삭, 모두의 창업 신청서와 사업계획서까지 AI 티 없이 쓰는 법을 모았어요.",
               body, ld=[coll, ld_crumbs(trail)], modern=True, priority="0.8", lastmod=DATE)


def build_count(ns):
    TK, AH = ns["TK"], ns["AH"]
    S = TK.S
    trail = [(S["crumb"], TK.PATH)]
    secs = []
    for h, x in S["sections"]:
        x2 = re.sub(r'<a href="/guide/redundant-words/">[^<]*</a>와 <a href="/guide/noun-chains/">[^<]*</a>에 예시로 정리해 두었습니다\.',
                    '<a href="/resume-style/">자소서 자연스럽게 수정하는 법</a>에 예시로 정리해 두었어요.', x)
        secs.append((h, x2))
    hero = simple_hero(trail, S["eyebrow"], esc(S["h1"]), S["lead"])
    tool = '<section class="jk-sec jk-sec--tight" aria-label="%s"><div class="jk-w">%s</div></section>' % (esc(S["h1"]), S["tool"])
    band = ('<section class="jk-sec jk-sec--alt" id="check"><div class="jk-w jk-hero__in"><div class="jk-hero__copy"><p class="jk-kick">글자 수를 맞췄다면</p>'
            '<h2 class="jk-h2">이제 <em>AI 티</em>도 확인하세요</h2><p class="jk-lead">자소서를 붙여 넣으면 AI 작성률과 AI로 잡히는 문장을 무료로 보여 드려요. 고치면 습니다체와 내용은 그대로, 올린 파일과 같은 형식으로 받아요.</p>%s</div>%s</div></section>'
            % (proof(), tool_card(AH)))
    a = {"faq": S["faq"], "group": "resume", "date": "2026-12-28"}
    body = hero + tool + band + res_block() + art_body(a, secs, rel_list(["chatgpt-resume/", "ai-signs/", "resume-style/", "application/"])) + AH.cfg_div(HG)
    url = SITE + "/" + TK.PATH
    app = {"@type": "WebApplication", "@id": url + "#app", "name": S["app"], "url": url, "description": S["desc"], "applicationCategory": "UtilitiesApplication",
           "operatingSystem": "Web", "inLanguage": "ko-KR", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"}, "publisher": {"@id": SITE + "/#org"}}
    ns["page"](TK.PATH, S["title"].replace("| 한국휴머나이징", "| " + BRAND), S["desc"], body, ld=[ld_crumbs(trail), app, ld_faq(S["faq"])], modern=True, priority="0.7", lastmod=DATE,
               extra_head=AH.css_link(HG) + '<link rel="stylesheet" href="/assets/tools.css?v=%s">' % AV["tools"],
               tail=AH.tail_scripts(ns["VER"]) + '<script src="/assets/%s?v=%s" defer></script>' % (S["js"], AV["count"]))


def build_legal(ns):
    """이용약관 · 개인정보처리방침: 글은 예전 그대로(이름만), 검색 제외"""
    P = ns["P"]
    note = '<p class="meta">자소서킬러(옛 이름 한국휴머나이징)는 성균관컨설팅이 운영하는 서비스예요. 결제 화면에는 상품명 [%s]로 표시돼요. 아래에서 \'서비스\'는 자소서킬러를 말해요.</p>' % PAYNAME
    for S in P.STATIC:
        if S["path"] not in ("terms/", "privacy/"):
            continue
        b = S["body"].replace(REG, BRAND)
        body = simple_hero([(S["crumb"], S["path"])], S["crumb"], esc(S["h1"]), "") .replace('<p class="jk-lead"></p>', "")
        body += '<section class="jk-legal"><div class="jk-w jk-w--n"><div class="jk-prose">%s%s</div></div></section>' % (note, b)
        ns["page"](S["path"], S["title"].replace(REG, BRAND), S["desc"].replace(REG, BRAND), body, ld=[ld_crumbs([(S["crumb"], S["path"])])], modern=True, noindex=True, lastmod=DATE)
    body = simple_hero([("찾을 수 없는 쪽", "404.html")], "404", "페이지를 찾을 수 없어요", "주소가 바뀌었거나 없는 페이지예요.")
    body += '<section class="jk-sec jk-sec--tight"><div class="jk-w jk-w--n"><p><a class="jk-btn jk-btn--p" href="/">홈으로</a> <a class="jk-btn jk-btn--o" href="/guide/">가이드 모음</a></p></div></section>'
    ns["page"]("404.html", "페이지를 찾을 수 없어요 | " + BRAND, "요청한 페이지를 찾을 수 없어요.", body, modern=True, noindex=True)


def build_all(ns):
    build_home(ns)
    build_articles(ns)
    build_pricing(ns)
    build_faq(ns)
    build_about(ns)
    build_hub(ns)
    build_count(ns)
    build_legal(ns)


# ---------------- 예전 쪽: 이름만 바꿈(검사 칸 설정 · 구조화 데이터는 그대로) ----------------
def legacy_brand(doc):
    keep = []

    def stash(m):
        keep.append(m.group(0))
        return "\x00%d\x00" % (len(keep) - 1)
    doc = re.sub(r'data-kc-cfg="[^"]*"', stash, doc)
    doc = re.sub(r'<script type="application/ld\+json">.*?</script>', stash, doc, flags=re.S)
    doc = doc.replace(REG, BRAND).replace("Korean Humanizing", BRAND_EN).replace("KOREAN HUMANIZING", BRAND_EN)
    return re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m.group(1))], doc)


# ---------------- 검색 · AI 검색용 글 ----------------
def llms_txt(pages):
    S = sample()
    L = ["# 자소서킬러 (JASOSEO KILLER)", "",
         "> AI로 쓴 자소서와 지원 서류에서 AI로 잡히는 문장을 무료로 진단하고, 결제하면 내용 · 숫자 · 습니다체는 그대로 둔 채 사람이 쓴 문장처럼 고쳐 올린 것과 같은 형식의 파일로 돌려 드리는 서비스(옛 이름 한국휴머나이징).", "",
         "- 사이트: %s/" % SITE, "- 운영: 성균관컨설팅(사업자등록번호 272-32-01885) · 문의 %s" % MAIL,
         "- 상품: AI 티 없애기 문서 1건 39,000원(정가 300,000원, 부가세 포함). 문항 수 · 길이 상관없이 같은 값. 결제는 운영사 성균관컨설팅 안전결제(회원가입 없음, 결제 화면 상품명 [%s] AI 작성률 낮추기)" % PAYNAME,
         "- 받는 것: 올린 것과 같은 형식의 파일(한글 · 워드는 바뀐 문단만 고친 같은 형식, PDF는 본문 글로 만든 새 PDF, 텍스트는 같은 형식, 붙여 넣은 글은 워드 파일)과 AI 작성률 결과확인서(PDF). 보통 5분 안에 완료",
         "- 엔진: 생성 AI를 사용하지 않는 규칙 기반 한국어 문장 엔진, 문장 단위 결정적 판별 모델(같은 글은 같은 값). 숫자 · 고유명사 · 인용은 그대로 두도록 만듦",
         "- 판정: AI 작성률 20% 미만 안전 · 20~40% 고위험 · 40% 이상 부적합",
         "- 실측 예시(2026.11.21, 한 번 고침): 자기소개서 성장과정 %d%% → %d%%" % (S["before"]["rate"], S["after"]["rate"]),
         "- 다루는 서류: 자기소개서(대기업 · 공기업 · 신입 · 경력직), 모두의 창업 도전신청서, 정부지원사업 사업계획서, 대학원 · 편입 학업계획서, 장학금 자기소개서, 대외활동 · 인턴 지원서", "", "## 페이지", ""]
    for path, title, desc, lm, pr in pages:
        L.append("- [%s](%s/%s): %s" % (title.split(" | ")[0], SITE, path, desc))
    return "\n".join(L) + "\n"


def llms_full(pages):
    out = [llms_txt(pages), "## 자주 묻는 질문", ""]
    for q, a in FAQ_SERVICE + FAQ_PAY + FAQ_AI:
        out.append("### %s\n%s\n" % (q, strip(a)))
    for a in C.ARTICLES:
        out.append("## %s\n%s\n" % (strip(a["h1"].replace("<br>", " ")), strip(a["lead"])))
        for h, x in a["sections"]:
            out.append("### %s\n%s\n" % (h, re.sub(r"\s+", " ", strip(x.replace("%%REAL_EXAMPLE%%", ""))).strip()))
        for q, x in a["faq"]:
            out.append("### %s\n%s\n" % (q, strip(x)))
    return "\n".join(out)


def rss():
    items = "".join("<item><title>%s</title><link>%s/%s</link><guid>%s/%s</guid><pubDate>Mon, 28 Dec 2026 09:00:00 +0900</pubDate><description>%s</description></item>" % (
        esc(a["crumb"] + " · " + strip(a["h1"].replace("<br>", " "))), SITE, a["path"], SITE, a["path"], esc(a["desc"])) for a in C.ARTICLES)
    return ('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>%s 가이드</title><link>%s/guide/</link><description>자소서 AI 첨삭 · AI 티 없애기 가이드</description><language>ko</language>%s</channel></rss>'
            % (BRAND, SITE, items))


# ---------------- 손님 글 점검(색인 쪽) ----------------
BANNED = ["검사", "표절", "카피킬러", "GPT킬러", "지피티킬러", "유사도", "워터마크", "AI 작성률 낮추", "윤문", "말투", "단추", "충분", "수강", "자격증", "선착순", "민간", "수료",
          "20만", "50만", "—", "AI를 쓰", "AI를 써", "AI를 쓴", "AI를 쓸"]
TITLE_BANNED = ["AI 티 안 나게", "판독기", "판별기", "탐지기", "휴머나이"]


def check_page(rel, s, visible):
    bad = []
    v = visible(s).replace(CK_CHIP, "")   # 12.28 대표 지시로 첫 화면 알약 하나만 허용
    title = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
    desc = (re.search(r'<meta name="description" content="([^"]*)"', s) or [None, ""])[1]
    for w in BANNED:
        if w in v or w in title or w in desc:
            i = v.find(w)
            bad.append("쓰지 않는 말 '%s' %s : %s" % (w, rel or "/", v[max(0, i - 30):i + 20].strip() if i >= 0 else title))
    vv = v.replace("자동 삭제", "")
    if "자동" in vv:
        i = vv.find("자동")
        bad.append("'자동' %s : %s" % (rel or "/", vv[max(0, i - 30):i + 20].strip()))
    if "휴머나이" in v.replace(REG, ""):
        bad.append("'휴머나이' %s" % (rel or "/"))
    for w in TITLE_BANNED:
        if w in title:
            bad.append("제목에 '%s' %s" % (w, rel or "/"))
    return bad
