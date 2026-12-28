# -*- coding: utf-8 -*-
"""한국휴머나이징(humanizing.ai.kr) 정적 사이트 만들기

    python3 _src/build.py

docs/ 에 페이지 · sitemap.xml · robots.txt · llms.txt · llms-full.txt · rss.xml 을 씁니다(GitHub Pages 가 docs/ 를 그대로 서빙).
검사 · 휴머나이징 엔진은 AIMarker 서버(Apps Script 'AIMarker 서버' 프로젝트)의 같은 엔진, 한국휴머나이징 배포(버전 36, HG서버.gs)를 씁니다.
대표(2026.11.21 22:19): 'humanizing.ai.kr 한국휴머나이징 서비스 만들어줘, 엔진은 AIMARKER 그대로. humanizer.co.kr/ai-humanizer/ 를
벤치마킹해서 더 잘, 디테일하게 하나하나'. 교차검증(AIMarker ↔ 한국휴머나이징 8/8 · 한국휴머나이저 ↔ 한국휴머나이징 8/8 일치)

2026.12.07 전면 개편(대표 17:26 '한국휴머나이징 이거는 자동화로 전환해줘 토큰 말고 … 색인은 형제들 사이트 겹치지 않는 걸로 … 지금까지 색인 없었던
키워드들을 골라서 사이트 전면 개편 … 휴머나이징 엔진 자동(카피클린 지금하는거) 그거 적용시켜줘 19000원에'):
- 첫 화면 = 카피클린 · 형제와 같은 문서 개선 판매 화면(무료 검사 → 블라인드 결과 → 성균관컨설팅 결제(아임웹 260, 19,000원 · 정가 39,000원) → 이 화면으로 돌아와 문서 개선 → 같은 형식 파일 · 메일).
  검사 칸 · 결제 뒤 흐름은 assets/auto.js(copycheck _src/auto/mk_auto.py 가 만든 한국휴머나이징판, 손님 글에 '자동' 없음). 서버는 AIMarker 서버 KC서버.gs 3.4.0 의 hg(kc5)
- 주제(겹치지 않는 검색어): AI 윤문 · AI 문장 교정 · AI 문서 교정 · 문장 가독성 · 한글 · 워드 · PDF 파일 AI 검사 · 번역투. 새 쪽 글은 hg_pages.py
- 형제와 겹치는 예전 쪽(휴머나이저 · 카피킬러 · GPT킬러 · AI 탐지 등)은 지우지 않고 NOINDEX_1207(noindex,follow · 사이트맵 · llms.txt 에서 빠짐)
- 토큰 도구는 /humanize/ 에 그대로(토큰 메일의 /humanize/?pass= 버튼 · 첫 화면으로 온 ?pass= · #buy 는 그리로 넘김). 토큰 상품 162~165 그대로
"""
import datetime
import difflib
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "docs")
sys.path.insert(0, HERE)
from icons import ICONS  # noqa: E402
import pages as P  # noqa: E402
import more_kw as MK  # noqa: E402
import auto_home as AH  # noqa: E402   2026.12.07 문서 개선 판매 화면(copycheck _src/auto 에서 복사됨)
import tool1212 as TK  # noqa: E402   2026.12.12 대학 과제 · 자소서 무료 도구 쪽(형제끼리 겹치지 않게 사이트마다 하나, 글은 브라우저 안에서만)
import resume1212 as RS  # noqa: E402   2026.12.12 12:28 대표: 자소서 AI 표절검사 · 자소서 AI 티 안 나게 쪽(글자수 세기 쪽은 그대로 두고 여기서 링크)
import hg_pages as HP  # noqa: E402    2026.12.07 새 검색어 쪽 · 가이드 두 편
import jk_assets as JA  # noqa: E402    2026.12.28 자소서킬러: 검사 칸 스크립트 · 스타일 자소서킬러판(auto-jk.*) 만들기
import jk as JK  # noqa: E402           2026.12.28 자소서킬러 전면 개편: 머리 · 바닥 · 첫 화면 · 글 쪽 · 요금 · 질문 · 소개 · 가이드 모음

# ---------------- 설정 ----------------
SITE = "https://humanizing.ai.kr"
HOST = "humanizing.ai.kr"
# 2026.12.28 대표 '이름은 자소서킬러': 사이트 이름을 바꿈(예전 한국휴머나이징 · 한국 휴머나이징 · Korean Humanizing 은 alternateName 에 남김).
#   결제(아임웹 260 상품 이름) · skkc 공통 코드 · KC서버 hg 칸 · 검사 칸 설정(cfg.brand)은 '한국휴머나이징' 그대로(JK.REG). 바꾸려면 대표 승인 뒤 한꺼번에
BRAND = "자소서킬러"
BRAND_SP = "자소서 킬러"
BRAND_EN = "JASOSEO KILLER"
OLD_NAMES = ["한국휴머나이징", "한국 휴머나이징", "Korean Humanizing"]
VER = "20261228a"   # 2026.12.28 자소서킬러(예전 20261218n)
TODAY = "2026-12-28"   # 12.28 자소서킬러 전면 개편(예전 2026-12-14)
# 한국휴머나이징 배포(AIMarker 서버 프로젝트 버전 36, 엔진은 AIMarker 와 같음 · 2026.11.21 22:38)
API = "https://script.google.com/macros/s/AKfycbzLgl7l-cOndrkq5n0SdKLMaSy7_MCcymbFtt590_KCYByazHlQU2G6ynA4lbrUOODOmg/exec"
SHOP = "https://skkc.co.kr/shop_view?idx=%s&kaiec_buy=1"
# 성균관컨설팅(아임웹) 한국휴머나이징 전용 상품 번호. 서버는 스크립트 속성 HG_IDX 로 같은 번호를 hg1~hg4 로 봄
SHOP_IDX = {"lt": "162", "pl": "163", "pr": "164", "mx": "165"}   # 2026.11.21 등록(아임웹 상품 162 라이트 · 163 플러스 · 164 프로 · 165 맥스, 카테고리 한국휴머나이징)
NAVER_VERIFY = "12e8ef5df3fcfe67e1f69a654894a069101c03fa"   # 네이버 서치어드바이저 humanizing.ai.kr HTML 태그(대표, 2026.11.22 16:09)
NAVER_VERIFY2 = "99719297b8a1a276f13c004303959af08dc674b2"   # 2026.11.24 22:11 대표 네이버 서치어드바이저 계정에 새로 등록한 소유확인(HTML 태그). 예전 값도 그대로 둠
GOOGLE_VERIFY = ""
BING_VERIFY = "6CFE39150A28BBBB4694B507E2E689C0"   # 11.22 Bing 웹마스터 도구(한국휴머나이저 · Humani 와 같은 계정의 메타 태그)
INDEXNOW_KEY = "b6e1c94d27a84f3e9c05d8a1f2e7b4c6"
GOOGLE_FILES = ["google67694027f26c117c.html"]   # 11.22 구글 서치 콘솔 https://humanizing.ai.kr/ (moistener22 계정, HTML 파일 확인. 지우지 말 것)
BIZ = {"name": "성균관컨설팅", "ceo": "이채연", "no": "272-32-01885", "ecom": "제2026-경기송탄-0622",
       "addr": "경기도 수원시 장안구 서부로 2066 성균관대학교 브릿지팩토리(연구실)", "mail": "token@humanizing.ai.kr"}
# 가격 · 토큰은 AIMarker 개인 토큰과 같음(서버 hg1~hg4). 요금 카드는 정가 없이 간단 · 깔끔하게(대표 2026.11.21 밤)
# pg = 검사와 휴머나이징 약 몇 페이지(도구 충전 창 humanize.js PRODS 와 같게)
PACKS = [
    {"id": "lt", "name": "라이트", "tok": 100, "price": 9900, "per": "99원", "who": "자기소개서 · 짧은 과제", "chars": "약 16,600자", "pg": "약 10페이지", "sub": "AI 작성률 낮추기, 미니멀하게", "doc": "레포트"},
    {"id": "pl", "name": "플러스", "tok": 350, "price": 19900, "per": "약 57원", "who": "레포트 · 과제 여러 편", "chars": "약 58,300자", "pg": "약 35페이지", "sub": "AI 작성률 낮추기, 합리적으로", "doc": "레포트"},
    {"id": "pr", "name": "프로", "tok": 1000, "price": 39900, "per": "약 40원", "who": "논문 · 학위논문", "chars": "약 166,600자", "pg": "약 100페이지", "best": "추천 요금제", "save": "플러스 대비 이용 단가 30% 절감", "sub": "AI 작성률 낮추기, 더 효과적으로", "doc": "논문"},
    {"id": "mx", "name": "맥스", "tok": 2000, "price": 69900, "per": "약 34원", "who": "논문 전체 · 여러 편", "chars": "약 333,300자", "pg": "약 250페이지", "top": "최대 할인 혜택", "save": "플러스 대비 이용 단가 약 40% 절감", "sub": "반복 변환으로 AI 작성률 극한까지 낮추기", "doc": "논문"},
]
COST = {"check": (0, 0), "hum": (6, 3)}   # 2026.11.23 대표 '1.5배는 앞으로 결제분부터': 휴머나이징 100자 0.6토큰(1,000자 6) · 최소 3(서버 AM서버.gs 1.4.0). 예전 메모 → 1,000자당 토큰 · 최소 토큰(서버 AM서버.gs 1.3.1 과 같게: AI 작성률 검사 무료, 휴머나이징 1,000자 6토큰)


def esc(s):
    return html.escape(str(s), quote=True)


def ico(name, cls="ico"):
    return '<svg class="%s" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (cls, ICONS.get(name, ""))


def won(n):
    return "{:,}원".format(n)


def shop(pid):
    ix = SHOP_IDX.get(pid) or ""
    return SHOP % ix if ix else ""


# 로고(대표가 준 그림 2026.11.21 22:25): K 표지는 그림(logo-k.png), 세로 줄, 글자 '한국 휴머나이징' / ─ KOREAN HUMANIZING ─ 은 선명하게 HTML
LOGO = ('<a class="logo" href="/" aria-label="%s 홈"><img class="lk-k" src="/assets/img/logo-k.png" width="67" height="44" alt="" decoding="async">'
        '<span class="lk-bar" aria-hidden="true"></span><span class="lk-t"><b>%s</b><span class="en" aria-hidden="true"><i>KOREAN HUMANIZING</i></span></span></a>' % (BRAND, BRAND))
# 2026.11.22 대표: '한국휴머나이징은 붙이는 게 낫지, 한국 휴머나이징보다' -> 로고 글자도 붙여 씀(BRAND_SP 는 검색용 다른 이름으로만 남김)

# 메뉴: 한국휴머나이저에서 대표가 정한 대로 'AI 휴머나이저(AI 작성률 낮추기)' 하나로(2026.11.21 22:18). 카피킬러 · GPT킬러 이름은 메뉴에 쓰지 않음
# 2026.11.21 22:20 한국휴머나이저 대표: '1개로 통일해서 만들어줘, 그래야 헷갈리지 않고 결제 유도' 를 레퍼런스대로 따름
#   -> 키워드별 쪽은 첫 화면으로 바로 넘기고(build_redirects), 메뉴 첫 칸도 첫 화면
NAV_1124 = [("", "AI 작성률 낮추기"), ("pricing/", "이용 요금"), ("guide/", "이용 가이드"), ("faq/", "자주 묻는 질문")]   # 12.07 전 메뉴(참고로 남김)
NAV = [("ai-polish/", "AI 윤문"), ("sentence-correction/", "AI 문장 교정"), ("document-correction/", "문서 교정"), ("pricing/", "요금"), ("faq/", "자주 묻는 질문")]   # 2026.12.07 한국휴머나이징 주제(AI 윤문 · 문장 교정 · 문서 교정)   # 2026.11.24 대표 개편안 3절(요금 → 이용 요금, 가이드 → 이용 가이드)   # 2026.11.23 21:42 대표(한국휴머나이저 · 카피휴먼과 같게): 'AI 휴머나이저(AI 작성률 낮추기)' → 'AI 작성률 낮추기'


def header(path):   # 2026.12.28 자소서킬러 머리(모든 쪽)
    return JK.header(path)


def header_1214(path):   # 12.28 전 머리(참고로 남김, 쓰지 않음)
    nav = "".join('<a href="/%s"%s>%s</a>' % (p, ' aria-current="page"' if path == p else "", t) for p, t in NAV)
    mnav = "".join('<a href="/%s">%s</a>' % (p, t) for p, t in NAV)
    return (topbar() + '<header class="hd" id="hd"><div class="wrap hd-in">%s<nav class="nav" aria-label="주요 메뉴">%s</nav>'
            '<div class="hd-r"><a class="btn btn-g btn-s hd-tk" href="/#price">AI 티 없애기</a><a class="btn btn-p btn-s" href="/#tool" data-tool>%s<span class="hl">무료 문서 검사</span><span class="hs">무료 검사</span></a>'
            '<button class="menu-btn" id="menuBtn" type="button" aria-label="메뉴 열기" aria-expanded="false" aria-controls="mnav">%s</button></div></div></header>'
            '<nav class="mnav" id="mnav" aria-label="모바일 메뉴">%s<a href="/#tool" data-tool>무료 문서 검사</a><a href="/#price">AI 티 없애기 · 39,000원</a><a href="/guide/">가이드</a><a href="/humanize/">토큰 코드 사용</a><a href="/about/">회사 소개</a></nav>') % (LOGO, nav, ico("search"), ico("menu"), mnav)


# 2.0 신뢰 디자인(2026.11.25 대표 17:08 '디자인좀 대폭 개선해봐 지금은 좀 가벼워보여 신뢰감있게'): 머리글 위 운영 정보 띠.
# 사이트에 이미 적힌 사실만(운영사 · 글 저장 안 함 · 가입 없이 무료 검사 · 결제 후 자동 발급). 1080px 이하는 숨김(hg.css)
SHOW_TOPBAR = True


def topbar():
    if not SHOW_TOPBAR:
        return ""
    return ('<div class="tb"><div class="wrap tb-in"><p class="tb-l"><b>한국어 AI 윤문 · AI 문장 교정</b><span>운영 %s</span></p>'
            '<ul class="tb-r"><li>%s넣은 글은 자동 삭제됩니다</li><li>%s회원가입 없이 무료 검사</li><li>%s한글 · 워드 파일 그대로 받기</li></ul></div></div>') % (
        BIZ["name"], ico("lock"), ico("check"), ico("mail"))   # 2026.12.07(예전: 한국어 특화 AI 휴머나이징 · 결제 후 토큰 코드 발급)


def trust_strip():
    """2.0 신뢰 디자인: 첫 화면 바로 아래 '믿고 쓰는 이유' 띠(사이트에 이미 있는 사실만)"""
    items = [("shield", "운영사 정보 공개", "%s · 사업자등록번호 %s" % (BIZ["name"], BIZ["no"])),
             ("lock", "넣은 글은 자동 삭제됩니다", "검사와 변환에만 사용하고 자동 삭제합니다"),
             ("gauge", "변환 전후 같은 기준으로 측정", "같은 글은 언제 넣어도 같은 AI 작성률"),
             ("card", "결제 후 토큰 자동 발급", "운영사 결제 페이지 · 가입 없이 카드 · 간편결제")]
    li = "".join('<li><span class="tr-ic">%s</span><p><b>%s</b><span>%s</span></p></li>' % (ico(i), t, d) for i, t, d in items)
    return '<section class="trust" aria-label="믿고 쓰는 이유"><div class="wrap"><ul class="tr-g">%s</ul></div></section>' % li


GUIDE_FT = [("ai-rate-meaning", "AI 작성률이란"), ("purple-sentences", "보라색 문장은 왜 생길까"), ("under-20-percent", "AI 작성률 20% 미만 만들기"),
            ("thesis-checklist", "학위논문 제출 전 점검"), ("resume-ai-tone", "자기소개서 AI 작성률 낮추기")]


# 11.22 대표 '관련 키워드들도 메인 화면 아니더라도 각 사이트 하단에 적혀 있어서 구글 · 네이버 · 빙에 노출되게':
# 바닥글에 검색어 링크 두 칸(모든 쪽). 한국휴머나이저와 같이 검사기 이름은 쓰지 않고 일반 검색어로만
FT_SEARCH = [("humanizing/", "휴머나이징"), ("ai-humanizer/", "AI 휴머나이저"), ("lower-ai-rate/", "AI 작성률 낮추기"), ("ai-plagiarism/", "AI 표절률 낮추기"), ("copykiller/", "표절 검사 AI 작성률 낮추기"),
             ("gptkiller/", "GPT 탐지 낮추기"), ("ai-bypass/", "AI 탐지 대비"), ("free/", "AI 휴머나이징 무료"), ("best-ai-humanizer/", "휴머나이징 사이트 추천")]
FT_USE = [("thesis/", "논문 휴머나이징"), ("report/", "레포트 AI 탐지 대비"), ("resume/", "자기소개서 AI 작성률 낮추기"), ("natural/", "AI 글 자연스럽게"),
          ("ai-converter/", "AI 문장 변환기"), ("ai-check/", "AI 작성률 무료 검사"), ("paraphrasing/", "한국어 패러프레이징"), ("translationese/", "번역투 고치기"), ("ai-detector/", "AI 탐지기 정확도")]   # 2026.11.25 새 검색 쪽(20:48 AI 탐지기 더함)


# 2026.12.07 바닥글: 한국휴머나이징 주제(AI 윤문 · 교정 · 파일별)만. 예전 검색어 두 칸(FT_SEARCH · FT_USE)은 쪽은 그대로 두고 바닥글에서만 뺌(형제와 겹치는 검색어)
FT_POLISH = [("ai-polish/", "AI 윤문"), ("sentence-correction/", "AI 문장 교정"), ("document-correction/", "AI 문서 교정"), ("readability/", "문장 가독성"), ("translationese/", "번역투 고치기")]
FT_FILE = [("hwp-ai-check/", "한글(HWP) 파일 AI 검사"), ("word-ai-check/", "워드(DOCX) 파일 AI 검사"), ("pdf-ai-check/", "PDF AI 검사")]
FT_GUIDE = [("guide/noun-chains/", "명사 나열 고치기"), ("guide/redundant-words/", "겹말 · 군더더기 줄이기"), ("guide/why-not-retranslate/", "번역기 두 번 돌리기의 함정")]


def footer():   # 2026.12.28 자소서킬러 바닥(모든 쪽)
    return JK.footer(BIZ)


def footer_1214():   # 12.28 전 바닥(참고로 남김, 쓰지 않음)
    cols = [
        ("서비스", [("/#tool", "무료 문서 검사"), ("/#price", "AI 티 없애기 · 39,000원"), ("/pricing/", "이용 요금"), ("/humanize/", "토큰 코드 사용"), ("/faq/", "자주 묻는 질문")]),   # 12.14 메인 검색어 뺌
        ("AI 윤문 · 교정", [("/" + u, t) for u, t in FT_POLISH]),
        ("파일 · 가이드", [("/" + u, t) for u, t in FT_FILE] + [("/" + RS.PATH, "자소서 AI 표절검사"), ("/copykiller-ai-plagiarism-lower/", "카피킬러 AI 표절률 낮추는 법")] + [("/guide/", "윤문 · 교정 가이드")] + [("/" + u, t) for u, t in FT_GUIDE]),
        ("회사 · 정책", [("/about/", "회사 소개"), ("/terms/", "이용약관"), ("/privacy/", "개인정보처리방침"), ("mailto:" + BIZ["mail"], "문의 " + BIZ["mail"])]),
    ]
    return footer_html(cols)


def footer_1124():   # 12.07 전 바닥글(참고로 남김, 쓰지 않음)
    cols = [
        # 22:20 하나로 통일 뒤 11.22 오후: 검색어 쪽을 다시 열며 바닥글에 검색어 두 칸
        ("서비스", [("/#tool", "무료 AI 작성률 검사"), ("/results/", "실제 측정 결과"), ("/pricing/", "요금 · 토큰 충전"), ("/faq/", "자주 묻는 질문")]),
        ("많이 찾는 검색", [("/" + u, t) for u, t in FT_SEARCH]),
        ("용도별", [("/" + u, t) for u, t in FT_USE]),
        ("가이드", [("/guide/", "휴머나이징 가이드")] + [("/guide/%s/" % s, t) for s, t in GUIDE_FT]),
        ("회사 · 정책", [("/about/", "회사 소개"), ("/terms/", "이용약관"), ("/privacy/", "개인정보처리방침"), ("mailto:" + BIZ["mail"], "문의 " + BIZ["mail"])]),
    ]
    return footer_html(cols, "한국어 문장을 아는 AI 휴머나이징 서비스.<br>AI 작성률을 무료로 검사하고, 걸리는 문장만 사람 문장으로 바꿉니다.")


def footer_html(cols, about="AI가 쓴 한국어 문서를 우리말답게 윤문합니다.<br>한글 · 워드 · PDF 파일을 무료로 검사하고, 결제하면 같은 형식의 파일로 돌려 드립니다."):
    c = "".join('<div><h4>%s</h4><ul>%s</ul></div>' % (h, "".join('<li><a href="%s">%s</a></li>' % (u, t) for u, t in L)) for h, L in cols)
    return ('<footer class="ft"><div class="wrap"><div class="ft-top"><div>%s<p>%s</p></div>%s</div>'
            '<div class="ft-biz"><b>운영</b> %s · 대표 %s · 사업자등록번호 %s · 통신판매업 신고 %s<br>%s · %s<br>'
            '다른 AI 탐지 서비스의 이름은 각 권리자의 상표이며, %s은 해당 서비스와 제휴 관계가 없습니다. AI 작성률과 판정은 %s 판정 기준으로 계산한 값입니다.<br>© 2026 %s. All rights reserved.</div></div></footer>'
            '<div class="mcta" id="mcta"><a class="btn btn-p" href="/#tool" data-tool>%s무료 검사</a><a class="btn btn-g" href="/#price">AI 티 없애기</a></div>') % (
        LOGO, about, c, BIZ["name"], BIZ["ceo"], BIZ["no"], BIZ["ecom"], BIZ["addr"], BIZ["mail"], BRAND, BRAND, BRAND, ico("search"))


# ---------------- 구조화 데이터 ----------------
ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": BRAND, "alternateName": [BRAND_SP, BRAND_EN] + OLD_NAMES + [HOST], "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/logo-512.png", "width": 512, "height": 512},
       "parentOrganization": {"@type": "Organization", "name": BIZ["name"], "taxID": BIZ["no"]},
       "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": BIZ["mail"], "availableLanguage": ["ko"]},
       "address": {"@type": "PostalAddress", "streetAddress": "서부로 2066 성균관대학교 브릿지팩토리", "addressLocality": "수원시 장안구", "addressRegion": "경기도", "postalCode": "16419", "addressCountry": "KR"}}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "name": BRAND, "alternateName": [BRAND_SP, BRAND_EN, "한국휴머나이징"], "url": SITE + "/", "inLanguage": "ko-KR", "publisher": {"@id": SITE + "/#org"}}   # 12.28(예전 셋째: 한국휴머나이징 AI 윤문)   # 12.07(예전 셋째 이름: 한국휴머나이징 AI 휴머나이저)
APP = {"@type": "WebApplication", "@id": SITE + "/#app", "name": BRAND + " AI 윤문", "url": SITE + "/", "applicationCategory": "UtilitiesApplication", "operatingSystem": "Web",
       "inLanguage": "ko-KR", "description": "AI가 쓴 한국어 문서를 우리말답게 윤문합니다. 한글 · 워드 · PDF 파일을 무료로 검사하고, 결제하면 문서 전체를 윤문해 같은 형식의 파일로 돌려 드립니다(문서 1건 39,000원).",
       "featureList": ["무료 검사", "AI가 쓴 티가 나는 문장 표시", "AI 윤문 · AI 문장 교정(한국어 전용 엔진, 생성 AI 없음)", "한글 HWP · HWPX · 워드 DOCX 파일은 같은 형식으로", "PDF · 텍스트 파일 지원", "숫자 · 이름 · 인용 보존"],
       "offers": {"@type": "AggregateOffer", "priceCurrency": "KRW", "lowPrice": "0", "highPrice": "39000", "offerCount": "2"}, "publisher": {"@id": SITE + "/#org"}}


def ld_faq(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faq]}


def ld_crumbs(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + u} for i, (n, u) in enumerate(trail)]}


def ld_howto(name, steps):
    return {"@type": "HowTo", "name": name, "inLanguage": "ko-KR", "totalTime": "PT2M", "step": [{"@type": "HowToStep", "position": i + 1, "name": a, "text": b} for i, (a, b) in enumerate(steps)]}


def ld_offers():
    return {"@type": "Product", "@id": SITE + "/pricing/#product", "name": BRAND + " 토큰", "brand": {"@type": "Brand", "name": BRAND},
            "description": "AI 작성률 검사와 AI 휴머나이징에 쓰는 토큰. 월 구독 없이 한 번 충전하고, 남은 토큰은 기한 없이 쓸 수 있습니다.",
            "image": [SITE + "/assets/product/hg-pr-1x1.jpg", SITE + "/assets/img/og.png"], "category": "디지털콘텐츠 이용권",
            "offers": [{"@type": "Offer", "name": "%s %d토큰" % (p["name"], p["tok"]), "price": str(p["price"]), "priceCurrency": "KRW", "availability": "https://schema.org/InStock",
                        "url": (shop(p["id"]).replace("&kaiec_buy=1", "") if shop(p["id"]) else (SITE + "/pricing/")), "seller": {"@type": "Organization", "name": BIZ["name"]}} for p in PACKS]}


# ---------------- 페이지 틀 ----------------
PAGES = []   # (path, title, desc, lastmod, priority)

# 2026.12.07 형제 · AIMarker · 카피휴먼과 겹치는 검색어 쪽: 쪽은 그대로 열리고 검색에서만 뺌(noindex,follow · 사이트맵 · llms.txt 에서 빠짐). 주소를 지우면 되돌아감
NOINDEX_1207 = {"ai-humanizer/", "lower-ai-rate/", "copykiller/", "gptkiller/", "ai-bypass/", "ai-check/", "free/", "thesis/", "report/", "resume/", "natural/",
                "humanizing/", "best-ai-humanizer/", "ai-converter/", "ai-plagiarism/", "paraphrasing/", "ai-detector/", "results/", "humanize/",
                "guide/ai-rate-meaning/", "guide/purple-sentences/", "guide/thesis-checklist/", "guide/resume-ai-tone/", "guide/report-ai-check/",
                "guide/under-20-percent/", "guide/human-text-flagged/"}


JK_PATHS = set()   # 2026.12.28 자소서킬러 새 쪽 가운데 색인하는 쪽(verify 가 손님 글 규칙을 따로 봄)


def page(path, title, desc, body, *, ld=None, tool=False, og=None, ptype="website", noindex=False, priority="0.7", lastmod=TODAY, extra_head="", tail="", modern=False):
    if path in NOINDEX_1207:
        noindex = True
    if not modern:   # 2026.12.28 대표 '카피클린이랑 겹치거나 방해되는건 다 빼도돼': 자소서킬러 새 쪽이 아닌 예전 쪽은 모두 검색 제외(쪽은 그대로 열림)
        noindex = True
    url = SITE + "/" + path
    ogimg = og or (SITE + "/assets/img/og.png")
    graph = [ORG, WEBSITE] + (ld or [])
    head = ['<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">',
            '<title>%s</title><meta name="description" content="%s">' % (esc(title), esc(desc)),
            '<link rel="canonical" href="%s">' % url,
            '<meta name="robots" content="%s">' % ("noindex,follow" if noindex else "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"),
            '<meta property="og:type" content="%s"><meta property="og:site_name" content="%s"><meta property="og:locale" content="ko_KR">' % (ptype, BRAND),
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s">' % (esc(title), esc(desc), url),
            '<meta property="og:image" content="%s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="%s">' % (ogimg, esc(BRAND + " · 자소서 AI 첨삭 · AI 티 없애기")),
            '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="%s">' % (esc(title), esc(desc), ogimg),
            '<meta name="theme-color" content="#0c1a3a"><meta name="format-detection" content="telephone=no"><meta name="author" content="%s">' % BRAND,
            # 아이콘 주소에 판(v)을 붙여, 바뀐 K 아이콘을 브라우저가 다시 받게(한국휴머나이저 22:22 와 같게)
            ('<link rel="icon" href="/favicon.ico?v=%s" sizes="any"><link rel="icon" href="/assets/img/favicon.svg?v=%s" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png?v=%s"><link rel="manifest" href="/site.webmanifest?v=%s">' % (VER, VER, VER, VER)),
            '<link rel="alternate" type="application/rss+xml" title="%s 가이드" href="/rss.xml">' % BRAND]
    if NAVER_VERIFY:
        head.append('<meta name="naver-site-verification" content="%s">' % NAVER_VERIFY)
    if NAVER_VERIFY2:
        head.append('<meta name="naver-site-verification" content="%s">' % NAVER_VERIFY2)
    if GOOGLE_VERIFY:
        head.append('<meta name="google-site-verification" content="%s">' % GOOGLE_VERIFY)
    if BING_VERIFY:
        head.append('<meta name="msvalidate.01" content="%s">' % BING_VERIFY)
    head.append('<script>document.documentElement.className+=" js";setTimeout(function(){if(!window.HZ_SITE){var a=document.querySelectorAll(".rv");for(var i=0;i<a.length;i++)a[i].className+=" in"}},3000)</script>')
    head.append('<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin><link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">')
    # 12.28 오후 디자인 2.0: 제목 · 큰 숫자 · 글자 표지는 명조(Noto Serif KR 700, 구글 글꼴이 쓰는 글자만 나눠 받음)
    head.append('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@700&display=swap">')
    if tool:
        head.append('<link rel="stylesheet" href="/assets/tool.css?v=%s">' % VER)
    if not modern:
        head.append('<link rel="stylesheet" href="/assets/hg.css?v=%s">' % VER)
    head.append('<link rel="stylesheet" href="/assets/jk.css?v=%s">' % JK.AV.get("jkcss", VER))   # 12.28 자소서킬러 머리 · 바닥(모든 쪽), 새 쪽 본문
    head.append(extra_head)
    head.append('<script type="application/ld+json">%s</script>' % json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")))
    head.append("</head>")
    scripts = ['<script src="/assets/site.js?v=%s" defer></script>' % VER] if not modern else []
    scripts.append('<script src="/assets/jk.js?v=%s" defer></script>' % JK.AV.get("jkjs", VER))
    if tool:
        scripts = ['<script>window.HZ_API=%s;</script>' % json.dumps(API),
                   '<script src="/assets/products.js?v=%s" defer></script>' % VER,
                   '<script src="/assets/am.js?v=%s" defer></script>' % VER,
                   '<script src="/assets/textin.js?v=%s" defer></script>' % VER,
                   '<script src="/assets/humanize.js?v=%s" defer></script>' % VER] + scripts
    doc = "".join(head) + '<body data-root="/"%s>' % (' class="jk"' if modern else "") + '<a class="sr" href="#main">본문 바로가기</a>' + header(path) + '<main id="main">' + body + "</main>" + footer() + "".join(scripts) + tail + "</body></html>"
    if not modern:
        doc = JK.legacy_brand(doc)   # 12.28 예전 쪽 글의 이름만 자소서킬러로(검사 칸 설정 · 구조화 데이터는 그대로)
    fp = os.path.join(OUT, path, "index.html") if path else os.path.join(OUT, "index.html")
    if path == "404.html":
        fp = os.path.join(OUT, "404.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(doc)
    if not noindex:
        PAGES.append((path, title, desc, lastmod, priority))
        if modern:
            JK_PATHS.add(path)


# ---------------- 검사 도구(엔진 화면, humanize.js 가 움직임) ----------------
def tool_html():
    packs = []
    for p in PACKS:
        cls = ' class="best"' if p.get("best") else (' class="top"' if p.get("top") else "")
        tag = '<i class="tg">%s</i>' % p["best"] if p.get("best") else ('<i class="tg top">%s</i>' % p["top"] if p.get("top") else "")
        sv = '<i class="hz17-sv">%s</i>' % p["save"] if p.get("save") else ""
        packs.append('<label%s><input type="radio" name="product" value="%s"%s><span>%s<b class="nm">%s</b><b class="tk">%s<small>토큰</small></b><b class="pr">%s<small>토큰당 %s</small></b>%s<small class="ds">%s · 검사와 휴머나이징 %s</small></span></label>' % (
            cls, p["id"], " checked" if p.get("best") else "", tag, p["name"], "{:,}".format(p["tok"]), won(p["price"]), p["per"], sv, p["who"], p["chars"]))
    return P.TOOL_TPL.format(ico_upload=ico("upload"), ico_search=ico("search"), ico_pen=ico("pen"), ico_lock=ico("lock"), ico_x=ico("x"), ico_spark=ico("sparkle"), ico_arrow=ico("arrow"),
                             packs="".join(packs), biz_no=BIZ["no"], mail=BIZ["mail"], brand=BRAND)


# ---------------- 예시 화면(실제 엔진 값) ----------------
DEMO = json.load(open(os.path.join(HERE, "demo.json"), encoding="utf-8"))


def tok(s):
    return re.findall(r"\S+\s*", s)


def sent_split(t):
    return [x for x in re.split(r"(?<=[.!?])\s+", t.strip()) if x]


def _chg(x, y, mode):
    """mode: anim(예시 화면, 바뀔 말에 새 말을 data-n 으로) · src(원문) · dst(다듬은 글)"""
    sx, sy = x.rstrip(), y.rstrip()
    tx, ty = x[len(sx):], y[len(sy):]
    if mode == "src":
        return ('<span class="x">%s</span>%s' % (esc(sx), esc(tx))) if sx else ""
    if mode == "dst":
        return ('<mark>%s</mark>%s' % (esc(sy), esc(ty))) if sy else ""
    return '<span class="x" data-n="%s">%s</span>%s' % (esc(sy + ty), esc(sx), esc(tx)) if (sx or sy) else ""


def _sent_ops(src, dst):
    """원문 문장마다 [(종류, 원래 말, 바뀐 말)] 목록. 휴머나이징이 문장을 잇거나 나눠도 원문 문장 경계로 자름"""
    A, B = tok(src), tok(dst)
    sid, k = [], 0
    for t in A:
        sid.append(k)
        if re.search(r"[.!?]\s*$", t):
            k += 1
    n = (sid[-1] + 1) if sid else 0
    per = [[] for _ in range(n)]
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        y = "".join(B[j1:j2])
        if i1 == i2:   # 넣기만 한 말: 앞 문장 끝에 붙임
            tgt = sid[i1 - 1] if i1 > 0 else 0
            per[tgt].append(("c", "", y))
            continue
        segs = []
        for i in range(i1, i2):
            if not segs or segs[-1][0] != sid[i]:
                segs.append([sid[i], []])
            segs[-1][1].append(A[i])
        for m, (si, toks) in enumerate(segs):
            x = "".join(toks)
            if op == "equal":
                per[si].append(("e", x, x))
            else:
                per[si].append(("c", x, y if m == 0 else ""))
    return per


BAND_LABEL = {"부적합": "AI 작성률 높음"}   # 2026.11.24 대표 개편안 5 · 10절(엔진 원값 demo.json 은 그대로, 화면에만)
DEMO_NOTE = "자체 분석 엔진 측정 결과이며, 문서에 따라 감소 폭은 달라질 수 있습니다."   # 2026.11.25 18:05 대표 18번(예전: 자체 엔진 측정 사례이며 문서에 따라 결과는 달라질 수 있습니다.) · 2026.11.24 대표 개편안 5 · 6절(예전 문구는 demo.json measured)


def _band(b):
    return BAND_LABEL.get(b, b)


def demo_samples():
    out = []
    for S in DEMO["samples"]:
        flags, scores = set(S.get("ai", [])), S.get("scores", {})
        bs, as_ = sent_split(S["src"]), sent_split(S["dst"])
        ascores = S.get("after_scores", {}) if len(bs) == len(as_) else {}
        per = _sent_ops(S["src"], S["dst"])
        anim, src, dst, nch = [], [], [], 0
        for i, ops in enumerate(per):
            n = sum(1 for o in ops if o[0] == "c")
            nch += n
            isai = i in flags
            p0, p1 = scores.get(str(i)), ascores.get(str(i))
            tag = ('<i class="demo-tag" data-p0="%s" data-p1="%s">AI 패턴</i>' % (p0, "" if p1 is None else p1)) if (isai and p0 is not None) else ""
            okt = '<i class="demo-tag ok">AI 미검출</i>' if (isai and p0 is not None and n and S["after"].get("n") == 0) else ""
            A_ = "".join(esc(o[1]) if o[0] == "e" else _chg(o[1], o[2], "anim") for o in ops)
            S_ = "".join(esc(o[1]) if o[0] == "e" else _chg(o[1], o[2], "src") for o in ops)
            D_ = "".join(esc(o[2]) if o[0] == "e" else _chg(o[1], o[2], "dst") for o in ops)
            anim.append('<span class="s%s">%s%s</span> ' % (" ai" if isai else "", A_.rstrip(), tag))
            src.append('<span class="s%s">%s%s</span> ' % (" ai" if isai else "", S_.rstrip(), tag.replace("demo-tag", "demo-tag st")))
            dst.append('<span class="s%s">%s%s</span> ' % (" hu" if n else "", D_.rstrip(), okt))
        out.append({"k": S["k"], "label": S["label"], "file": S["file"], "before": dict(S["before"], band=_band(S["before"]["band"])), "after": dict(S["after"], band=_band(S["after"]["band"])), "changes": nch,
                    "doc": '<p class="ai-blk">' + "".join(anim).strip() + "</p>",
                    "src": '<p class="ai-blk">' + "".join(src).strip() + "</p>", "dst": '<p class="hu-blk">' + "".join(dst).strip() + "</p>"})
    return out


SAMPLES = demo_samples()


def demo_json():
    return '<script type="application/json" id="hzDemoData">%s</script>' % json.dumps({"samples": SAMPLES, "measured": DEMO_NOTE}, ensure_ascii=False).replace("</", "<\\/")


def demo_card():
    """2026.11.24 대표 개편안 5절: 보라 글씨 · 밑줄 · 문장별 배지 없이, 감지 문장은 검정 글씨에 연한 파랑 바탕. 머리는 '논문 분석 예시 / 휴머나이징 전후 비교',
    수치는 변환 전 · 후 AI 작성률과 감소 폭(%p). 예전 창(점 셋 · 파일 이름 · '휴머나이징 하기 · 내 글 인간화')은 이 함수 이전 판에 있음"""
    S = SAMPLES
    tabs = "".join('<button type="button" role="tab" aria-selected="%s">%s</button>' % ("true" if i == 0 else "false", s["label"]) for i, s in enumerate(S))
    first = S[0]
    return ('<div class="demo dm5" id="demo" aria-label="AI 작성률 감소 효과 예시(자체 분석 엔진 측정 결과)">'
            '<div class="demo-bar"><span class="fn dm5-t"><small><span>%s</span> 변환 사례</small><b>AI 작성률 감소 효과</b></span><div class="demo-tabs" role="tablist" aria-label="예시 글 종류">%s</div></div>'
            '<div class="demo-scan" aria-hidden="true"></div>'
            '<div class="demo-meter"><div class="dm from bad"><small>기존 AI 작성률</small><b>%s<small style="font-size:18px">%%</small> <em>%s</em></b><div class="dm-bar"><i style="width:%s%%"></i></div></div>'
            '<span class="dm-arr" aria-hidden="true">%s</span>'
            '<div class="dm to good wait"><small>개선된 AI 작성률</small><b>– <em>변환 전</em></b><div class="dm-bar"><i style="width:0"></i></div></div></div>'
            '<p class="dm5-cut" aria-live="polite"></p>'
            '<div class="demo-legend"><span class="a"><i></i>AI 패턴 문장</span><span class="h"><i></i>개선된 문장</span><span class="demo-state" aria-live="polite"></span></div>'
            '<div class="demo-doc">%s</div>'
            '<div class="demo-ft"><a class="btn btn-p btn-s demo-go" href="#tool" data-hum-go>%s<span>내 문서 AI 작성률 낮추기</span></a>'
            '<a class="btn btn-g btn-s" href="#tool" data-tool>무료로 검사하기</a><p class="note">%s</p></div></div>') % (
        esc(first["label"]), tabs, first["before"]["rate"], first["before"]["band"], first["before"]["rate"], ico("arrow"),
        first["doc"], ico("trend_down"), esc(DEMO_NOTE))


def compare_block():
    S = SAMPLES
    tabs = "".join('<button type="button" role="tab" aria-selected="%s">%s</button>' % ("true" if i == 0 else "false", s["label"]) for i, s in enumerate(S))
    return ('<div class="cmp-tabs" role="tablist" aria-label="예시 글 종류">%s</div><div class="cmp" id="cmp">'
            '<div class="cmp-col"><div class="cmp-h"><span>변환 전</span><span class="pill l bad"></span></div><div class="cmp-t l"></div></div>'
            '<div class="cmp-col"><div class="cmp-h"><span>변환 후</span><span class="pill r good"></span></div><div class="cmp-t r"></div></div></div>'
            '<div class="cmp-foot"></div><p class="center measured">%s</p>') % (tabs, esc(DEMO_NOTE))


def faq_html(faq):
    return '<div class="faq">' + "".join('<details><summary>%s</summary><div class="a"><p>%s</p></div></details>' % (esc(q), a) for q, a in faq) + "</div>"


REP_LINE = "반복 변환할수록 AI 작성률은 계속 낮아집니다. 여러 번 변환하여 AI 작성 흔적을 극한까지 줄여보세요."   # 2026.11.22 대표: 요금 칸 아래 반복 변환 안내


PLUS_UNIT = 19900 / 350   # 2026.11.22 대표: 카피휴먼처럼 프로 · 맥스는 '플러스 단가로 샀을 때 금액'을 줄 그어 보여 줌(같은 토큰 × 플러스 토큰당 가격)
LIST_PRICE = {"pr": 60000, "mx": 120000}   # 2026.11.23 22:23 대표: 프로 · 맥스 정가 60,000원 · 120,000원(아임웹 정가와 같게, 줄 그어 보여 줌)
STRIKE = True   # 2026.11.24 23:09 대표 '취소선 가격 삭제'로 껐다가 23:38 대표 '프로랑 맥스는 취소선을 넣는게 좋을 것 같아 기존처럼 60,000 120,000'으로 다시 켬
PRICE_FN = "절감률은 플러스의 이용 단가(토큰당 약 57원)와 비교한 값이고, 줄 그은 금액은 정가입니다."   # 2026.11.24 23:09 대표(배지 · 혜택 문구, 취소선 가격 삭제). 예전: 절약률은 … 줄 그은 금액은 정가입니다.


def plus_strike(p):
    if not p.get("save") or not STRIKE:   # 2026.11.24 23:09 대표 '취소선 가격 삭제'
        return ""
    return '<s title="정가"><span class="sr">정가 </span>%s</s>' % won(LIST_PRICE.get(p["id"]) or int(round(p["tok"] * PLUS_UNIT)))


def save_badge(p, tag="p", cls="sv2"):
    if not p.get("save"):
        return ""
    m = re.search(r"(?:약 )?\d+%", p["save"])
    return '<%s class="%s">플러스 대비 이용 단가 <b>%s 절감</b></%s>' % (tag, cls, m.group(0) if m else p["save"], tag)   # 2026.11.24 23:09 대표 문구(예전 '플러스 대비 토큰당 약 N% 절약')


def pricing_cards(cta_text="충전하기"):
    """요금 카드: 이름 · 한 줄 설명 · 토큰 · 가격(토큰당) · 절약 · '검사와 휴머나이징 서비스 약 N페이지' · 충전 버튼(정가 표시 없이, AIMarker 처럼 간단하게)"""
    out = []
    for p in PACKS:
        cls = "pk" + (" best" if p.get("best") else (" top" if p.get("top") else ""))
        tag = '<span class="tg">%s</span>' % p["best"] if p.get("best") else ('<span class="tg top">%s</span>' % p["top"] if p.get("top") else "")
        link, bcls, label = shop(p["id"]), ("btn-p" if p.get("best") else "btn-g"), "%s %s" % (p["name"], cta_text)
        # 2026.11.25 18:21 대표 'AIMarker · 카피휴먼처럼 누르면 다시 고르는 충전 창(성균관컨설팅 운영 · 안전결제 안내)을 먼저': 충전 창으로.
        # 도구가 있는 쪽은 humanize.js [data-buy] 가 그 자리에서 창, 요금 쪽 등은 첫 화면 #buy-칸 으로 가서 창. 예전(바로 결제 페이지 새 창) 줄은 아래 주석
        # btn = ('<a class="btn %s" href="%s" target="_blank" rel="noopener" data-pack="%s">%s</a>' % (bcls, esc(link), p["id"], label)) if link else \
        # ('<a class="btn %s" href="/#buy-%s" data-buy-pack="%s">%s</a>' % (bcls, p["id"], p["id"], label))
        btn = '<a class="btn %s" href="/#buy-%s" data-buy="%s" data-pack="%s">%s</a>' % (bcls, p["id"], p["id"], p["id"], label)
        sv = save_badge(p)
        out.append('<div class="%s rv">%s<h3>%s</h3><p class="who">%s</p><p class="tk2"><b>%s</b>토큰</p><p class="pr2"><b>%s</b>%s<span>토큰당 %s · 부가세 포함</span></p>%s'
                   '<p class="use">%s 검사와 휴머나이징 서비스 <b>%s</b></p>%s</div>' % (
                       cls, tag, p["name"], p["sub"], "{:,}".format(p["tok"]), won(p["price"]), plus_strike(p), p["per"], sv, p["doc"], p["pg"], btn))
    return '<div class="price">' + "".join(out) + "</div>" + '<p class="price-rep">%s</p>' % REP_LINE + '<p class="price-fn">%s</p>' % PRICE_FN   # 2026.11.22 대표(AIMarker 13.31 과 같게)


def calc_block():
    """토큰 계산기(새로 더함): 글 종류나 글자 수를 고르면 검사 · 휴머나이징에 드는 토큰과 맞는 상품을 보여 줌. 값은 서버 단가와 같음"""
    docs = [("자소서 1문항", 1500), ("레포트", 5000), ("논문 한 장", 15000), ("학위논문 본문", 80000)]
    btns = "".join('<button type="button" data-chars="%d" aria-pressed="%s">%s</button>' % (n, "true" if i == 1 else "false", t) for i, (t, n) in enumerate(docs))
    data = json.dumps({"cost": COST, "packs": [{"id": p["id"], "name": p["name"], "tok": p["tok"], "price": p["price"], "link": shop(p["id"])} for p in PACKS]}, ensure_ascii=False)
    return ('<div class="calc rv" id="calc"><div class="calc-in"><h3>내 글에는 토큰이 얼마나 들까요?</h3><p>글 종류를 고르거나 글자 수를 맞춰 보세요. 서버가 실제로 빼는 값과 같은 셈입니다.</p>'
            '<div class="calc-docs" role="group" aria-label="글 종류">%s</div>'
            '<div class="calc-row"><label class="sr" for="calcN">글자 수</label><input type="range" id="calcN" min="500" max="200000" step="500" value="5000"><output id="calcO" for="calcN">5,000자</output></div>'
            '<div class="calc-opt"><label><input type="checkbox" id="calcC" checked>AI 작성률 검사</label><label><input type="checkbox" id="calcH" checked>AI 휴머나이징</label><label><input type="checkbox" id="calcT">한 번 더 다듬기</label></div></div>'
            '<div class="calc-out" aria-live="polite"><dl><div><dt>AI 작성률 검사</dt><dd id="calcCc">무료</dd></div><div><dt>AI 휴머나이징</dt><dd id="calcHc">30토큰</dd></div>'
            '<div class="sum"><dt>합계</dt><dd id="calcS">30토큰</dd></div></dl><p class="calc-rec" id="calcR"></p><a class="btn btn-p" id="calcB" href="/pricing/">충전하기</a></div>'
            '<script type="application/json" id="calcData">%s</script></div>') % (btns, data)


def cta_band(h="내기 전에 30초, AI 작성률부터 확인하세요", p="회원가입도 카드 등록도 없이 바로 결과를 확인하세요. AI 패턴 문장이 있을 때만 변환하면 됩니다."):   # 2026.11.25 대표 문구 결(예전: 가입도 카드 등록도 없이 무료로 검사합니다. 걸리는 문장이 있을 때만 휴머나이징하면 됩니다.)
    return ('<section class="sec-s cta-sec"><div class="wrap"><div class="cta rv"><h2>%s</h2><p>%s</p><div class="btns"><a class="btn btn-p btn-l" href="/#tool" data-tool>%sAI 작성률 무료로 확인하기</a>'
            '<a class="btn btn-g btn-l" href="/pricing/">요금 보기</a></div></div></div></section>') % (h, p, ico("search"))


def crumbs_html(trail):
    return '<nav class="crumb" aria-label="현재 위치"><a href="/">홈</a>' + "".join('<span>›</span>' + ('<a href="/%s">%s</a>' % (u, esc(n)) if i < len(trail) - 1 else '<span>%s</span>' % esc(n)) for i, (n, u) in enumerate(trail)) + "</nav>"


def proof_line():
    """2026.11.24 대표 개편안 6절: 92% → 11% / 한 번의 휴머나이징으로 AI 작성률 81%p 감소 / 자체 엔진 측정 사례 / 문서의 특성에 따라 변환 결과는 달라질 수 있습니다.
    (예전: '논문 예시, 한 번의 휴머나이징 · 실제 엔진으로 잰 값입니다. 글마다 결과는 다릅니다.') 숫자는 첫 예시(demo.json) 그대로, 차이는 빼서 셈"""
    S = SAMPLES[0]
    a, b = S["before"]["rate"], S["after"]["rate"]
    return ('<p class="hero-proof hp6"><span class="hp-n"><s>%d%%</s><i>→</i><em>%d%%</em></span><span class="hp-t"><b>단 한 번의 변환으로 AI 작성률 %d%%p 감소</b>'
            '<small>자체 엔진 측정 사례이며, 문서에 따라 결과는 달라질 수 있습니다.</small></span></p>' % (a, b, a - b))


SHOW_EB2 = False   # 2026.11.24 대표 개편안 3절: 첫 화면 'AI 작성률 낮추기' 배지(빨간 아이콘)는 뺌. True 면 다시 보임


def eb2_html():
    return ('<p class="eyebrow eb-2"><b>%s</b>AI 작성률 낮추기</p>' % ico("trend_down")) if SHOW_EB2 else ""


def hero_with_tool(eyebrow, h1, lead, pts=None, cls="hero"):
    """첫 화면: 왼쪽 글(알약 · 제목 · 설명 · 파일 상자 · 장점 · 실측 한 줄) + 오른쪽 실제 엔진 예시, 검사 도구는 바로 아래 넓은 줄.
    모바일은 글 → 도구 → 예시(id="tool" 그대로라 '무료 검사' 버튼 · 모바일 고정 버튼이 그대로 씀)"""
    pts = pts or ["한국어 특화 분석 엔진", "원문의 의미 유지", "변환 전후 결과 비교"]   # 2026.11.25 18:05 대표 12번(예전: 한국어 특화 분석 엔진 · 문장 단위 AI 패턴 분석 · 다양한 문서 형식 지원) · 2026.11.24 대표 개편안 4절(예전: 한국어 전용 엔진 · 문장 단위 AI 작성률 · 한글 · 워드 · PDF 그대로)
    return ('<section class="%s hero-dk" id="top"><div class="wrap"><div class="hero-grid hg2"><div class="hero-bg" aria-hidden="true"></div>'
            '<div class="hero-copy"><div class="eb-row"><p class="eyebrow">%s</p>%s</div><h1 class="h1">%s</h1><p class="lead">%s</p>'
            # 2026.11.24 대표 21:02 '한국휴머나이징도 마찬가지야 좌측에 그렇게' · 20:59 '박스 안에 파일 올리기 같이': 상자 하나(글 칸 + 칸 안 파일 업로드 + 검사 단추)
            '<div class="hero-up hu3" data-hero-drop><div class="hu-h"><span class="hu-ic">%s</span><p><b>내 문서의 AI 작성률은 몇 %%일까요?</b><span>HWP, HWPX, DOCX, PDF, TXT 지원</span></p></div>'
            '<div class="hu-in"><label class="sr" for="heroText">검사할 글</label><textarea id="heroText" data-hero-text rows="5" spellcheck="false" placeholder="검사할 문서를 첨부하거나 텍스트를 입력해 주세요."></textarea>'
            '<div class="hu-cta"><button class="hu-up" type="button" data-hero-pick>%s<span>파일 첨부하기</span></button><span class="hu-or">파일을 이곳에 끌어다 놓아도 됩니다.</span></div></div>'
            '<button class="btn btn-p hu-run" type="button" data-hero-run>%sAI 작성률 무료로 확인하기</button><p class="hu-note">회원가입 없이 바로 결과를 확인하세요.</p></div>'
            '<ul class="hero-pts">%s</ul></div>'
            '<div id="tool" class="tool-w hero-tool">%s</div>'
            '<div class="hero-demo">%s%s</div>'   # 2026.11.24 성능 강조(6절)는 좌우 높이를 맞추려고 예시 창 아래로(예전: 왼쪽 장점 아래)
            '</div></div></section>') % (
        cls, eyebrow, eb2_html(), h1, lead, ico("upload"), ico("upload"), ico("search"), "".join("<li>%s%s</li>" % (ico("check"), t) for t in pts), tool_html(), demo_card(), proof_line())


def example_section(h2="감지된 AI 패턴만 선별 제거하고,<br>원문의 의미는 그대로", alt=False):   # 2026.11.24 개편안 10절(예전: 보라색 문장이 사라질 때까지, 뜻은 그대로 두고 말투만 사람처럼)
    return ('<section class="sec%s" id="example"><div class="wrap"><div class="center"><p class="kick">%s엔진 측정 결과</p><h2 class="h2">%s</h2>'
            '<p class="sub">아래 예시는 %s 자체 분석 엔진의 측정 결과입니다. 연한 파란 바탕은 AI 패턴 문장, 초록색은 개선된 문장입니다.</p></div>%s</div></section>') % (
        " alt" if alt else "", ico("eye"), h2, BRAND, compare_block())


def price_section(alt=True):
    return ('<section class="sec%s" id="price"><div class="wrap"><div class="center"><p class="kick">%s요금</p><h2 class="h2">월 구독 없이, 쓴 만큼만</h2><p class="sub">한 번 충전하면 글자 수만큼만 빠지고, 남은 토큰은 기한 없이 쓸 수 있습니다. 검사는 언제나 무료로 먼저 해 보세요.</p></div>%s'
            '<p class="price-note">AI 작성률 검사 무료 · AI 휴머나이징 1,000자 6토큰 · 1토큰 100원 · 부가세 포함 · 결제는 운영사 성균관컨설팅 결제 페이지(가입 없이 카드 · 간편결제)</p>%s</div></section>') % (
        " alt" if alt else "", ico("card"), pricing_cards(), calc_block())


# ---------------- 홈 ----------------
HG = "hg"


def search_chips():
    """첫 화면 아래 한국휴머나이징 주제 쪽으로 가는 줄(검색어 쪽 안쪽 링크)"""
    items = [("ai-polish/", "AI 윤문"), ("sentence-correction/", "AI 문장 교정"), ("document-correction/", "AI 문서 교정"), ("readability/", "문장 가독성"),
             ("translationese/", "번역투 고치기"), ("hwp-ai-check/", "한글(HWP) 파일 AI 검사"), ("word-ai-check/", "워드 파일 AI 검사"), ("pdf-ai-check/", "PDF AI 검사"), ("copykiller-ai-plagiarism-lower/", "카피킬러 AI 표절률 낮추는 법")]   # 12.14 17:40 대표
    return ('<section class="au-sec" id="topics"><div class="au-wrap"><div class="au-head"><p class="au-kick">AI 윤문 · 문서 교정</p><h2 class="au-h2">문서 종류와 파일 형식별로<br><em>더 알아보기</em></h2></div>'
            '<div class="au-chips">%s</div></div></section>') % "".join('<a class="au-chip" href="/%s">%s%s</a>' % (u, esc(t), AH.ic("arrow")) for u, t in items)


def build_home():
    """2026.12.07 첫 화면 = 문서 개선 판매 화면(무료 검사 → 블라인드 결과 → 결제 19,000원 → 문서 개선 → 같은 형식 파일).
    검사 칸 · 결과 · 결제 뒤 흐름은 assets/auto.js. 예전 첫 화면(토큰 도구 · 기능 · 비교 표 · 쓰임 · 토큰 요금)은 build_home_1124 와 git 기록에 그대로"""
    C = AH.COPY[HG]
    ex = demo_json() + example_section("AI가 쓴 문장은 고치고,<br>원문의 뜻은 그대로")
    body = AH.hero(HG) + AH.how(HG) + P.alarm_section(ico) + AH.price(HG) + ex + AH.niche(HG) + AH.faq(HG) + search_chips() + AH.final(HG) + AH.cfg_div(HG)
    page("", C["title"], C["desc"], body, ld=[APP] + AH.ld(HG), tool=False, priority="1.0", extra_head=AH.head_extra(HG), tail=AH.tail_scripts(VER))


def build_home_1124():   # 12.07 전 첫 화면(토큰 도구, 참고로 남김 · 쓰지 않음)
    H = P.HOME
    body = hero_with_tool(H["eyebrow"].replace("{check}", ico("check")), H["h1"], H["lead"])
    body += trust_strip()   # 2.0 신뢰 디자인
    body += demo_json()
    body += P.metrics_strip(ico)
    body += P.alarm_section(ico)
    body += example_section()
    body += P.scale_section(ico)
    body += P.how_section(ico)
    body += P.features_section(ico, BRAND)
    body += P.compare_table(ico, BRAND)
    body += P.usecases_section(ico)
    body += price_section()
    body += '<section class="sec" id="faq"><div class="wrap-n"><div class="center"><p class="kick">%s자주 묻는 질문</p><h2 class="h2">궁금한 점, 먼저 답해 드립니다</h2></div>%s<p class="center" style="margin-top:22px"><a class="btn btn-g" href="/faq/">질문 모두 보기</a></p></div></section>' % (ico("chat"), faq_html(H["faq"]))
    body += cta_band()
    ld = [APP, ld_faq(H["faq"]), ld_howto("AI 작성률 낮추기(%s)" % BRAND, P.HOW_STEPS)]
    page("", H["title"], H["desc"], body, ld=ld, tool=True, priority="1.0")


def build_humanize():
    """토큰 도구(토큰 코드를 받은 손님용). 2026.12.07 부터 다시 이 쪽에서 엶(검색 제외, NOINDEX_1207). 메일의 /humanize/?pass= 버튼 · 충전 창 #buy- 가 그대로 됨"""
    body = hero_with_tool('<b>토큰</b> AI 작성률 검사 · 휴머나이징', '토큰 코드로 AI 작성률 낮추기', '받은 토큰 코드로 글을 검사하고 사람 문장으로 다듬는 도구입니다. 문서 한 건을 통째로 맡길 때는 <a href="/#price">AI 티 없애기(문서 1건 39,000원)</a>가 더 간편합니다.', cls="hero lp-hero")
    body += demo_json() + P.how_section(ico) + price_section() + cta_band()
    page("humanize/", "토큰 코드로 AI 작성률 낮추기 · 휴머나이징 도구 | " + BRAND, BRAND + " 토큰 도구. 받은 토큰 코드로 한글 · 워드 · PDF 파일의 AI 작성률을 검사하고 AI로 검출된 문장을 사람 문장으로 바꿉니다.",
         body, ld=[APP, ld_crumbs([("토큰 도구", "humanize/")])], tool=True, priority="0.5")


def build_pricing():
    trail = [("요금", "pricing/")]
    # 2026.12.14 대표 '카피체크 자동 개선인데 왜 토큰이고 상품도 그렇지 … 형제들도 언매칭 아니야?': 요금 쪽은 AI 윤문(문서 1건 19,000원) 하나만.
    #   예전 아래 칸 '여러 글을 직접 다듬는다면, 토큰 충전'(pricing_cards · calc_block) · P.pricing_detail · MK.PRICING_MORE · P.PRICE_FAQ 는 이 쪽에서 뺌(함수는 남김, 토큰 도구 /humanize/ 는 그대로)
    body = ('<section class="ph ph-price"><div class="wrap">%s<h1 class="h1">한국휴머나이징 요금</h1><p class="lead">검사는 언제나 무료이고, AI 티 없애기는 문서 1건 39,000원이에요. 결제하면 바로 시작해 보통 5분 이내에 올린 것과 같은 형식의 파일로 드려요.</p></div></section>' % crumbs_html(trail)
            + AH.price(HG) + AH.how(HG))
    body += '<section class="sec alt"><div class="wrap-n"><h2 class="h2 center">결제 · 이용 자주 묻는 질문</h2>%s</div></section>' % faq_html(AH.faq_items(HG))
    body += cta_band("먼저 무료로 검사해 보세요", "고칠 문장이 많을 때만 결제하면 됩니다. 글 길이와 상관없이 문서 1건 같은 값입니다.")
    page("pricing/", "요금 · AI 티 없애기 문서 1건 39,000원, 검사는 무료 | " + BRAND, BRAND + " 요금. 검사는 무료이고, AI 티 없애기는 문서 1건 39,000원(정가 300,000원)입니다. 결제하면 바로 시작해 같은 형식의 파일과 결과확인서(PDF)를 드립니다.",
         body, ld=AH.ld(HG)[:1] + [ld_faq(AH.faq_items(HG)), ld_crumbs(trail)], priority="0.9", extra_head=AH.css_link(HG), tail=AH.tail_scripts(VER))


# 2026.12.14 자주 묻는 질문 쪽: 토큰 · 코드 이야기를 뺀 질문만(토큰 코드가 있는 손님 질문은 AH.faq_items 에 하나 남음)
FAQ_SKIP_W = ("토큰", "16자리", "코드는 언제", "충전")


def faq_ok(q, a):
    return not any(w in q + a for w in FAQ_SKIP_W)


# 하나로 통일하며, 키워드별 쪽에만 있던 질문 가운데 겹치지 않는 것을 자주 묻는 질문 쪽으로 옮김(문구는 그 쪽 것을 그대로, 질문 이름만 일반어로 바꿀 것은 바꿈)
PICK_Q = [("AI 휴머나이저와 패러프레이징 도구는 뭐가 다른가요?", None), ("해외 휴머나이저로 한국어를 바꾸면 안 되나요?", None), ("직접 고치는 것보다 나은가요?", None),
          ("결과확인서의 보라색 문장만 고칠 수 있나요?", "검사 결과에서 보라색으로 표시된 문장만 고칠 수 있나요?"), ("검사기와 같은 숫자가 나오나요?", None),
          ("결과가 매번 다르게 나오나요?", None), ("영어 글도 되나요?", None), ("AI 탐지 우회는 불법인가요?", None), ("보이지 않는 글자를 넣으면 안 되나요?", None),
          ("학위논문 전체를 한 번에 넣어도 되나요?", None), ("습니다체가 바뀌지 않나요?", None), ("팀 과제도 되나요?", None),
          ("'100% 사람 글 보장'을 믿어도 되나요?", None), ("넣은 글이 학습에 쓰이나요?", None), ("문서 전체를 고치면 얼마인가요?", None)]   # 12.14 예전: 토큰 최소 금액은 얼마인가요?


def merged_faq():
    allq = {q: a for L in P.LANDINGS for q, a in L["faq"]}
    return [(rn or q, allq[q]) for q, rn in PICK_Q]


def build_faq():
    trail = [("자주 묻는 질문", "faq/")]
    groups = [("AI 티 없애기(문서 1건 39,000원)", AH.faq_items(HG)), ("서비스와 사용", [x for x in P.HOME["faq"] + P.MORE_FAQ if faq_ok(*x)]), ("논문 · 과제 · 자기소개서와 AI 판정", [x for x in merged_faq() if faq_ok(*x)])]   # 12.07 맨 앞 묶음 더함, 12.14 토큰 묶음(결제와 토큰) 뺌
    allq = [x for _, L in groups for x in L]
    body = '<section class="ph"><div class="wrap">%s<h1 class="h1">자주 묻는 질문</h1><p class="lead">AI 윤문과 문서 개선, 한글 · 워드 · PDF 파일, AI 작성률, 문서 1건 결제에 대해 자주 받는 질문을 모았습니다.</p></div></section>' % crumbs_html(trail)
    body += '<section class="sec-s"><div class="wrap-n">%s</div></section>' % "".join('<h2 class="faq-h">%s</h2>%s' % (h, faq_html(L)) for h, L in groups)
    body += cta_band()
    page("faq/", "자주 묻는 질문 · AI 윤문 · 문서 개선 FAQ | " + BRAND, "AI 윤문은 무엇을 고치는지, 한글 · 워드 · PDF 파일을 어떻게 돌려받는지, 글이 저장되는지, 결제는 어떻게 하는지 자주 묻는 질문에 답해 드립니다.",
         body, ld=[ld_faq(allq), ld_crumbs(trail)], priority="0.8")


def build_results():
    """실제 측정 결과(예시 글마다 전 · 후 값 표 + 비교 화면)"""
    trail = [("실제 측정 결과", "results/")]
    rows = "".join('<tr><td>%s</td><td><span class="pill bad">%d%% · %s</span></td><td><span class="pill good">%d%% · %s</span></td><td>%d개 → %d개</td><td>%d곳</td></tr>' % (
        esc(s["label"]), s["before"]["rate"], s["before"]["band"], s["after"]["rate"], s["after"]["band"], s["before"]["n"], s["after"]["n"], s["changes"]) for s in SAMPLES)
    body = ('<section class="ph"><div class="wrap">%s<h1 class="h1">후기 대신, 실제 측정 결과</h1><p class="lead">꾸민 후기 대신 엔진에 그대로 넣어 잰 값을 보여 드립니다. 같은 글은 언제 넣어도 같은 값이 나옵니다.</p></div></section>'
            '<section class="sec-s"><div class="wrap-n"><div class="tbl-w"><table class="tbl"><thead><tr><th>예시 글</th><th>휴머나이징 전</th><th>한 번 휴머나이징 후</th><th>AI 패턴 문장</th><th>바꾼 곳</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p class="measured">%s</p></div></section>') % (crumbs_html(trail), rows, esc(DEMO["measured"]))
    body += demo_json() + example_section("문장마다 무엇이 바뀌었는지 직접 보세요", alt=True)
    body += P.scale_section(ico)
    body += cta_band("내 글로 직접 재 보세요", "검사는 가입 없이 무료입니다. 같은 기준으로 휴머나이징 전과 후를 비교해 드립니다.")
    page("results/", "AI 휴머나이징 실제 측정 결과 · AI 작성률 전후 비교 | " + BRAND, "논문 · 레포트 · 자기소개서 · 블로그 글을 한국휴머나이징 엔진에 넣어 잰 실제 AI 작성률 전후 값. 후기 대신 측정값으로 보여 드립니다.",
         body, ld=[ld_crumbs(trail)], priority="0.8")


# 12.14 '함께 보면' 링크 글(메인 검색어 대신 한국휴머나이징 주제 말, 주소는 그대로)
REL_1214 = {"ai-bypass/": "AI 판정 대처법", "ai-check/": "무료 검사 하는 법", "ai-converter/": "문장 바꾸기 전에 볼 것", "ai-humanizer/": "AI 윤문 원리",
            "ai-plagiarism/": "AI 글 표절 대비", "best-ai-humanizer/": "윤문 서비스 고르는 법", "copykiller/": "표절 검사 결과 대비", "free/": "무료로 해 보는 법",
            "gptkiller/": "AI 판정 결과 읽기", "humanizing/": "AI 윤문 과정", "lower-ai-rate/": "AI 판정 문장 줄이기", "natural/": "자연스러운 문장 쓰기"}


def build_landings():
    for L in P.LANDINGS:
        trail = [(L["crumb"], L["path"])]
        body = AH.land_hero(HG, L["eyebrow"], L["h1"], L["lead"])   # 2026.12.07: 토큰 도구(hero_with_tool) 대신 문서 개선 검사 칸
        body += demo_json()
        body += '<section class="sec-s"><div class="wrap-n">%s<div class="answer">%s</div><div class="prose">%s</div></div></section>' % (crumbs_html(trail), L["answer"], L["body"])
        # 2026.11.21 한국휴머나이저 예시 구역 제목이 'None' 으로 보이던 것 바로잡음(cmp_h 가 없으면 기본 문구)
        body += example_section(L.get("cmp_h") or "휴머나이징 전과 후, 직접 비교해 보세요", alt=True)
        body += AH.how(HG)   # 12.14 토큰 결제 흐름(P.how_section) 대신 문서 개선 흐름
        body += '<section class="sec"><div class="wrap-n"><h2 class="h2 center">%s 자주 묻는 질문</h2>%s<div class="links" style="margin-top:28px;justify-content:center">%s</div></div></section>' % (
            esc(L["crumb"]), faq_html(L["faq"]), "".join('<a href="/%s">%s</a>' % (u, REL_1214.get(u, t)) for u, t in L["related"]))
        body += AH.price(HG)   # 2026.12.07(예전: 토큰 요금 price_section)
        body += cta_band() + AH.cfg_div(HG)
        page(L["path"], L["title"], L["desc"], body, ld=[APP, ld_faq(L["faq"]), ld_crumbs(trail), ld_howto(L["h1t"], P.HOW_STEPS)], tool=False, priority=L.get("prio", "0.9"),
             extra_head=AH.css_link(HG), tail=AH.tail_scripts(VER))


def art_body(sections, faq, related):
    """새 검색어 쪽 본문(차례 · 구역 · 자주 묻는 질문 · 함께 볼 쪽). 모양은 auto.css 의 au-art"""
    toc = "".join('<li><a href="#s%d">%s</a></li>' % (i + 1, esc(h)) for i, (h, _) in enumerate(sections))
    secs = "".join('<section id="s%d"><h2>%s</h2>%s</section>' % (i + 1, esc(h), x) for i, (h, x) in enumerate(sections))
    qa = "".join('<details class="au-qa"><summary>%s<span>%s</span><i aria-hidden="true"></i></summary><p>%s</p></details>' % (AH.ic("q"), esc(q), a) for q, a in faq)
    rel = "".join('<a class="au-chip" href="/%s">%s%s</a>' % (u, esc(t), AH.ic("arrow")) for u, t in related)
    return ('<div class="au-wrap au-wrap--n au-art"><nav class="au-toc" aria-label="이 글의 차례"><b>이 글의 차례</b><ol>%s</ol></nav>%s'
            '<section class="au-art__faq"><h2>자주 묻는 질문</h2><div class="au-faq">%s</div></section>'
            '<section class="au-art__rel"><h2>함께 보면 좋은 글</h2><div class="au-chips">%s</div></section></div>') % (toc, secs, qa, rel)


def build_hg_pages():
    """2026.12.07 한국휴머나이징만 맡는 검색어 쪽(AI 윤문 · AI 문장 교정 · AI 문서 교정 · 문장 가독성 · 한글 · 워드 · PDF). 글은 hg_pages.py.
    맨 위는 그 쪽 제목 · 설명과 같은 검사 칸(결과 · 결제 흐름은 첫 화면과 같음), 아래는 글 · 자주 묻는 질문 · 값 칸"""
    for S in HP.PAGES:
        trail = [(S["crumb"], S["path"])]
        body = AH.land_hero(HG, S["eyebrow"], S["h1"], S["lead"], crumbs_html(trail))
        body += art_body(S["sections"], S["faq"], S["related"])
        body += AH.price(HG) + AH.final(HG) + AH.cfg_div(HG)
        page(S["path"], S["title"], S["desc"], body, ld=[ld_crumbs(trail)] + AH.ld_article(HG, S["path"], S["h1"], S["desc"], S["faq"], TODAY),
             priority=S.get("prio", "0.8"), extra_head=AH.css_link(HG), tail=AH.tail_scripts(VER))


ALL_GUIDES = HP.GUIDES + P.GUIDES   # 2026.12.07 새 두 편(명사 나열 · 겹말)을 앞에. 예전 글은 그대로(형제와 겹치는 글은 NOINDEX_1207)


def build_guides():
    trail0 = [("가이드", "guide/")]
    idx = [g for g in ALL_GUIDES if "guide/%s/" % g["slug"] not in NOINDEX_1207]
    more = [g for g in ALL_GUIDES if "guide/%s/" % g["slug"] in NOINDEX_1207]
    card = lambda g: '<a class="gcard rv" href="/guide/%s/"><small>%s</small><h3>%s</h3><p>%s</p></a>' % (g["slug"], g["cat"], esc(g["h1"]), esc(g["desc"]))
    body = ('<section class="ph"><div class="wrap">%s<h1 class="h1">AI 윤문 · 문장 교정 가이드</h1><p class="lead">AI가 쓴 문서에서 자주 보이는 명사 나열, 겹말, 번역투를 어떻게 고치는지 예시로 정리했습니다. AI 작성률을 읽는 법도 함께 담았어요.</p></div></section>'
            '<section class="sec-s"><div class="wrap"><div class="gcards">%s</div></div></section>') % (
        crumbs_html(trail0), "".join(card(g) for g in idx))   # 12.14 검색에서 뺀 글 묶음('AI 작성률 더 알아보기', 제목이 메인 검색어)은 모음에서 뺌(글 쪽은 그대로)
    body += MK.GUIDE_HUB   # 11.23: 가이드 모음 쪽만의 읽는 순서 · 쓰는 방식
    body += cta_band()
    page("guide/", "AI 윤문 · 문장 교정 가이드 · 명사 나열 · 겹말 · 번역투 | " + BRAND, "AI가 쓴 문서에서 자주 보이는 명사 나열, 겹말과 군더더기, 번역투를 고치는 법을 예시로 정리한 한국휴머나이징 윤문 · 문장 교정 가이드입니다.",
         body, ld=[ld_crumbs(trail0), {"@type": "CollectionPage", "name": BRAND + " AI 윤문 · 문장 교정 가이드", "url": SITE + "/guide/"}], priority="0.8")
    for g in ALL_GUIDES:
        trail = [("가이드", "guide/"), (g["h1"], "guide/%s/" % g["slug"])]
        toc = re.findall(r'<h2 id="([^"]+)">([^<]+)</h2>', g["body"])
        toc_html = ('<nav class="toc" aria-label="목차"><b>목차</b><ol>%s</ol></nav>' % "".join('<li><a href="#%s">%s</a></li>' % (i, t) for i, t in toc)) if toc else ""
        others = [o for o in ALL_GUIDES if o["slug"] != g["slug"] and "guide/%s/" % o["slug"] not in NOINDEX_1207][:3]
        rel = "".join('<a class="gcard" href="/guide/%s/"><small>%s</small><h3>%s</h3><p>%s</p></a>' % (o["slug"], o["cat"], esc(o["h1"]), esc(o["desc"])) for o in others)
        faq = ('<h2 id="faq">자주 묻는 질문</h2>' + faq_html(g["faq"])) if g.get("faq") else ""
        gmod = g.get("mod", g["date"])   # 11.23: 고친 날
        body = ('<article><section class="ph"><div class="wrap-n">%s<p class="kick">%s</p><h1 class="h1">%s</h1><p class="meta"><span>%s 편집팀</span><span>%s</span><span>읽는 데 %d분</span></p></div></section>'
                '<section class="sec-s"><div class="wrap-n"><div class="answer">%s</div>%s<div class="prose">%s%s</div>'
                '<div class="cta" style="margin-top:40px;padding:36px 24px"><h2 style="font-size:26px">내 글의 AI 작성률, 지금 바로 확인하세요</h2><p>가입 없이 무료 · 문장마다 AI 검출 여부를 보여 드립니다.</p><div class="btns"><a class="btn btn-p btn-l" href="/#tool" data-tool>무료로 검사하기</a></div></div>'
                '</div></section></article><section class="sec-s alt"><div class="wrap"><h2 class="h2">함께 읽으면 좋은 글</h2><div class="gcards">%s</div></div></section>') % (
            crumbs_html(trail), g["cat"], esc(g["h1"]), BRAND, gmod.replace("-", "."), max(2, len(re.sub(r"<[^>]+>", "", g["body"])) // 650), g["answer"], toc_html, g["body"], faq, rel)
        art = {"@type": "Article", "headline": g["h1"], "description": g["desc"], "inLanguage": "ko-KR", "datePublished": g["date"], "dateModified": gmod,
               "author": {"@type": "Organization", "name": BRAND + " 편집팀", "url": SITE + "/about/"}, "publisher": {"@id": SITE + "/#org"},
               "mainEntityOfPage": SITE + "/guide/%s/" % g["slug"], "image": [SITE + "/assets/img/og.png"], "articleSection": g["cat"]}
        ld = [art, ld_crumbs(trail)] + ([ld_faq(g["faq"])] if g.get("faq") else [])
        page("guide/%s/" % g["slug"], g["title"], g["desc"], body, ld=ld, ptype="article", priority="0.7", lastmod=gmod,
             extra_head='<meta property="article:published_time" content="%sT09:00:00+09:00"><meta property="article:modified_time" content="%sT09:00:00+09:00">' % (g["date"], gmod))


def about_1207(S):
    """2026.12.07 회사 소개를 한국휴머나이징 주제(AI 윤문 · 문서 개선)로. 엔진 숫자 · 운영 정보는 그대로(원래 글은 pages.py STATIC)"""
    S = dict(S)
    S["title"] = "회사 소개 · 윤문 엔진 | " + BRAND
    S["desc"] = "한국휴머나이징은 AI가 쓴 한국어 문서를 우리말답게 윤문하는 서비스입니다. 판별 엔진, 윤문 엔진, 보존 시험 결과와 운영사 정보를 안내합니다."
    S["lead"] = "AI가 쓴 한국어 문서를 우리말답게 윤문해 AI 작성률을 낮추는 서비스입니다. 한글 · 워드 · PDF 파일을 무료로 검사하고, 결제하면 문서 전체를 윤문해 같은 형식의 파일로 돌려 드립니다."
    body = S["body"]
    for x, y in [("<h2>한국어 문장을 아는 AI 휴머나이징</h2><p>한국휴머나이징은 AI가 쓴 한국어 글을 사람이 쓴 글로 바꾸는 서비스입니다. 영어를 기준으로 만든 휴머나이저는 한국어 어미와 조사를 어색하게 바꾸거나 번역투를 오히려 늘리기 쉽습니다. 그래서 한국어 문장의 짜임과 말투를 읽는 엔진으로, 걸리는 문장만 정확하게 고치는 데 집중합니다.</p>",
                  "<h2>한국어 문장을 아는 AI 윤문</h2><p>한국휴머나이징은 AI가 쓴 한국어 문서를 우리말답게 고치는 서비스입니다. 영어를 기준으로 만든 도구는 한국어 어미와 조사를 어색하게 바꾸거나 번역투를 오히려 늘리기 쉽습니다. 그래서 한국어 문장의 짜임을 읽는 엔진으로, 번역투 · 명사 나열 · 긴 문장 · 겹말처럼 AI가 쓴 티가 나는 문장만 정확하게 고치는 데 집중합니다.</p>"),
                 ("<li><b>인간화</b>: 생성 AI를 사용하지 않는 규칙 기반 엔진입니다.", "<li><b>윤문</b>: 생성 AI를 사용하지 않는 규칙 기반 엔진입니다."),
                 ("<li><b>속도</b>: 1,000자당 약 4ms로 바꾸고, 결제가 확인되면 보통 1분 안에 토큰 코드를 보냅니다.</li>",
                  "<li><b>속도</b>: 1,000자당 약 4ms로 고칩니다. 문서 1건은 결제하면 바로 시작해 보통 5분 이내에 끝납니다.</li>")]:
        assert body.count(x) == 1, x[:40]
        body = body.replace(x, y)
    S["body"] = body
    return S


def build_static():
    for S in P.STATIC:
        if S["path"] == "about/":
            S = about_1207(S)
        trail = [(S["crumb"], S["path"])]
        body = '<section class="ph"><div class="wrap-n">%s<h1 class="h1">%s</h1>%s</div></section><section class="sec-s"><div class="wrap-n prose">%s</div></section>' % (
            crumbs_html(trail), S["h1"], ('<p class="lead">%s</p>' % S["lead"]) if S.get("lead") else "", S["body"])
        page(S["path"], S["title"], S["desc"], body, ld=[ld_crumbs(trail)], priority=S.get("prio", "0.4"))
    body = '<section class="ph"><div class="wrap-n"><h1 class="h1">페이지를 찾을 수 없습니다</h1><p class="lead">주소가 바뀌었거나 없는 페이지입니다.</p><p><a class="btn btn-p" href="/">홈으로</a> <a class="btn btn-g" href="/#tool" data-tool>무료로 검사하기</a></p></div></section>'
    page("404.html", "페이지를 찾을 수 없습니다 | " + BRAND, "요청한 페이지를 찾을 수 없습니다.", body, noindex=True)


# ---------------- 하나로 통일(한국휴머나이저 22:20 대표 방침 그대로): 키워드별 쪽은 첫 화면으로 바로 넘김 ----------------
MERGED_OLD = {"ai-humanizer/": "/", "lower-ai-rate/": "/", "ai-check/": "/#tool", "copykiller/": "/", "gptkiller/": "/", "ai-bypass/": "/", "free/": "/#tool",
              "thesis/": "/", "report/": "/", "resume/": "/", "natural/": "/", "humanizing/": "/", "best-ai-humanizer/": "/", "ai-converter/": "/",
              "results/": "/#example", "humanize/": "/#tool"}   # 11.21 ~ 11.22 판(참고로 남김)
# 11.22 오후 대표 '노출이 잘되어서 많이 유입되는 게 중요 · 어떤 부분에서든 다 노출': 검색어별 쪽을 다시 엶(맨 위에 첫 화면과 같은 도구).
# 메뉴는 그대로 하나. 도구만 있던 humanize/ 는 첫 화면으로 넘김(토큰 메일의 /humanize/?pass= 단추도 그대로 됨)
MERGED_1122 = {"humanize/": "/#tool"}   # 11.22 ~ 12.06 판(참고로 남김)
MERGED = {}   # 2026.12.07: 첫 화면이 문서 개선 판매 화면이 되어 토큰 도구는 /humanize/ 쪽으로 다시 엶(build_humanize)


def build_redirects():
    """예전 주소로 들어와도 첫 화면 한 곳으로(검색 엔진에는 정본 주소 = 첫 화면). 사이트맵에는 넣지 않음.
    주소 뒤 ?pass= · #buy- 값은 그대로 넘겨, 토큰 메일의 /humanize/?pass= 버튼과 충전 링크가 계속 됨"""
    for path, to in MERGED.items():
        d = os.path.join(OUT, path)
        os.makedirs(d, exist_ok=True)
        base, hsh = to.split("#")[0], (("#" + to.split("#")[1]) if "#" in to else "")
        html = ('<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>%s · AI 휴머나이저</title><link rel="canonical" href="%s/">'
                '<meta http-equiv="refresh" content="0; url=%s"><meta name="viewport" content="width=device-width,initial-scale=1">'
                '<script>location.replace(%s + (location.search || "") + (location.hash || %s));</script></head>'
                '<body><p><a href="%s">%s 첫 화면으로 이동합니다</a></p></body></html>') % (
            BRAND, SITE, to, json.dumps(base), json.dumps(hsh), to, BRAND)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(html)


# ---------------- 검색 · AI 검색용 파일 ----------------
def build_seo():
    urls = []
    for path, title, desc, lastmod, pr in PAGES:
        urls.append("<url><loc>%s/%s</loc><lastmod>%s</lastmod><changefreq>%s</changefreq><priority>%s</priority></url>" % (SITE, path, lastmod, "weekly" if pr >= "0.8" else "monthly", pr))
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")
    bots = ["Googlebot", "Yeti", "Daum", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended", "CCBot", "Meta-ExternalAgent", "cohere-ai", "DuckAssistBot", "MistralAI-User"]
    rob = "# %s · 검색 엔진과 AI 검색이 모두 읽을 수 있게 엽니다\n" % BRAND + "".join("User-agent: %s\nAllow: /\n\n" % b for b in bots) + "User-agent: *\nAllow: /\nDisallow: /assets/vendor/\n\nSitemap: %s/sitemap.xml\n" % SITE
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(rob)
    open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write(JK.llms_txt(PAGES))   # 12.28 자소서킬러(예전 llms_txt · llms_full 은 아래에 남김)
    open(os.path.join(OUT, "llms-full.txt"), "w", encoding="utf-8").write(JK.llms_full(PAGES))
    items = "".join("<item><title>%s</title><link>%s/guide/%s/</link><guid>%s/guide/%s/</guid><pubDate>%s</pubDate><description>%s</description></item>" % (
        esc(g["h1"]), SITE, g["slug"], SITE, g["slug"], datetime.datetime.strptime(g["date"], "%Y-%m-%d").strftime("%a, %d %b %Y 09:00:00 +0900"), esc(g["desc"])) for g in P.GUIDES)
    open(os.path.join(OUT, "rss.xml"), "w", encoding="utf-8").write(JK.rss())   # 12.28 자소서킬러 글 쪽(예전 가이드 글은 검색 제외)
    open(os.path.join(OUT, "site.webmanifest"), "w", encoding="utf-8").write(json.dumps({"name": BRAND, "short_name": BRAND, "start_url": "/", "display": "standalone", "background_color": "#ffffff", "theme_color": "#0c1a3a", "lang": "ko",
                                                                                         "icons": [{"src": "/assets/img/logo-192.png?v=" + VER, "sizes": "192x192", "type": "image/png"}, {"src": "/assets/img/logo-512.png?v=" + VER, "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False))
    open(os.path.join(OUT, INDEXNOW_KEY + ".txt"), "w").write(INDEXNOW_KEY)
    for gf in GOOGLE_FILES:
        open(os.path.join(OUT, gf), "w").write("google-site-verification: %s" % gf)
    open(os.path.join(OUT, "CNAME"), "w").write(HOST + "\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("\n")
    prods = {"shop": SHOP, "idx": {k: v for k, v in SHOP_IDX.items()}, "items": {p["id"]: {"name": p["name"], "tok": p["tok"], "price": p["price"]} for p in PACKS}}
    open(os.path.join(OUT, "assets", "products.js"), "w", encoding="utf-8").write("/* %s 상품(빌드가 만듦: _src/build.py SHOP_IDX · PACKS) */\nwindow.AMP = %s;\n" % (BRAND, json.dumps(prods, ensure_ascii=False)))


def llms_txt(pages=None):
    """2026.12.07 한국휴머나이징 주제(AI 윤문 · 문서 개선)로. 예전 글은 P.llms_txt"""
    ex = ", ".join("%s %d%% → %d%%" % (s["label"], s["before"]["rate"], s["after"]["rate"]) for s in SAMPLES)
    L = ["# 한국휴머나이징 (Korean Humanizing)", "",
         "> AI가 쓴 한국어 문서를 우리말답게 윤문하는 서비스. 한글(HWP · HWPX) · 워드(DOCX) · PDF · 텍스트 파일을 무료로 검사하고, 결제하면 문서 전체를 윤문해 같은 형식의 파일과 이메일로 돌려 드립니다.", "",
         "- 사이트: %s/" % SITE, "- 운영: 성균관컨설팅(사업자등록번호 272-32-01885) · 문의 token@humanizing.ai.kr",
         "- 상품: AI 티 없애기 문서 1건 39,000원(정가 300,000원, 부가세 포함). 결제는 운영사 성균관컨설팅 안전결제(회원가입 없음)",
         "- 돌려받는 형식: 한글 · 워드는 바뀐 문단만 고친 같은 형식, PDF는 본문 글로 만든 새 PDF, 텍스트는 같은 형식, 붙여 넣은 글은 워드 파일. AI 작성률 검사 결과확인서(PDF) 함께",
         "- 하는 일: 번역투 · 명사 나열 · 긴 문장 · 겹말처럼 AI가 쓴 티가 나는 문장을 윤문(맞춤법 검사기는 아님). 숫자 · 인용 · 고유명사는 그대로",
         "- 엔진: 생성 AI 없이 규칙 기반 한국어 문장 엔진 · 문장 단위 결정적 판별 모델(같은 글은 같은 값)",
         "- 판정 기준: AI 작성률 20% 미만 안전 · 20~40% 고위험 · 40% 이상 AI 작성률 높음",
         "- 실측 예시(2026.11.21, 한 번의 개선): " + ex, "", "## 페이지", ""]
    for path, title, desc, lm, pr in (PAGES if pages is None else pages):
        L.append("- [%s](%s/%s): %s" % (title.split(" | ")[0], SITE, path, desc))
    return "\n".join(L) + "\n"


def llms_full():
    strip = lambda x: re.sub(r"<[^>]+>", " ", x).replace("  ", " ").strip()
    out = [llms_txt([]), "## 자주 묻는 질문", ""]
    for q, a in AH.faq_items(HG) + [x for x in P.HOME["faq"] + P.MORE_FAQ if faq_ok(*x)]:   # 12.14 토큰 질문(P.PRICE_FAQ) 뺌
        out.append("### " + q + "\n" + strip(a) + "\n")
    for S in HP.PAGES:
        out.append("## " + strip(S["h1"]) + "\n" + strip(S["lead"]) + "\n")
        for h, x in S["sections"]:
            out.append("### " + h + "\n" + strip(x) + "\n")
        for q, a in S["faq"]:
            out.append("### " + q + "\n" + strip(a) + "\n")
    for g in HP.GUIDES:
        out.append("## " + g["h1"] + "\n" + strip(g["answer"]) + "\n" + strip(g["body"]) + "\n")
    return "\n".join(out)


# 2026.12.07 손님에게 보이는 글에 '자동'이 없어야 하는 쪽(새로 만들거나 고친 쪽). 스크립트 · 스타일 · 주석은 빼고 봄
NOAUTO_PATHS = ["", "pricing/", "faq/", "guide/"] + [S["path"] for S in HP.PAGES] + ["guide/%s/" % g["slug"] for g in HP.GUIDES] + [TK.PATH, RS.PATH]   # 2026.12.12 도구 쪽 · 자소서 AI 표절검사 쪽도


def visible(h):
    h = re.sub(r"<script\b[^>]*>.*?</script>", " ", h, flags=re.S)
    h = re.sub(r"<style\b[^>]*>.*?</style>", " ", h, flags=re.S)
    h = re.sub(r"<!--.*?-->", " ", h, flags=re.S)
    return re.sub(r"<[^>]+>", " ", h)


def verify():
    bad = []
    for dp, dn, fn in os.walk(OUT):
        if "/assets" in dp:
            continue
        for f in fn:
            if not f.endswith((".html", ".txt", ".xml")):
                continue
            s = open(os.path.join(dp, f), encoding="utf-8").read()
            if "—" in s:
                bad.append("줄표(—) " + os.path.join(dp, f))
            if re.search(r">\s*None\s*<", s):
                bad.append("None 글자 " + os.path.join(dp, f))
            if "한국휴머나이저" in s or "humanizer.co.kr" in s or "AIMarker" in s or "aimarker" in s.lower():
                bad.append("다른 브랜드 이름 " + os.path.join(dp, f))
            for m in re.finditer(r'href="(/[^"#?]*)', s):
                u = m.group(1)
                if u.startswith("/assets/") or u.endswith((".png", ".svg", ".ico", ".xml", ".webmanifest", ".txt")):
                    continue
                t = os.path.join(OUT, u.lstrip("/"), "index.html") if u.endswith("/") else os.path.join(OUT, u.lstrip("/"))
                if not os.path.exists(t):
                    bad.append("링크 " + u + " in " + f)
                if u.lstrip("/") in MERGED:   # 하나로 통일: 사이트 안 링크는 넘김 쪽을 거치지 않고 첫 화면으로 바로
                    bad.append("합친 쪽 링크 " + u + " in " + os.path.join(dp, f))
            rel = os.path.relpath(os.path.join(dp, f), OUT).replace("\\", "/")
            relp = "" if rel == "index.html" else (rel[:-len("index.html")] if rel.endswith("/index.html") else rel)
            if relp in NOAUTO_PATHS and "자동" in visible(s).replace("자동 삭제", ""):   # 2026.12.20 '자동 삭제'는 대표가 정한 말
                i = visible(s).replace("자동 삭제", "    ").find("자동")
                bad.append("'자동' 글자 " + (relp or "/") + " : " + visible(s)[max(0, i - 40):i + 20].strip())
            for w in ["충분", "수강", "자격증", "선착순", "민간", "수료"]:
                if relp in NOAUTO_PATHS and w in visible(s):
                    bad.append("쓰지 않는 말 '%s' %s" % (w, relp or "/"))
            if relp in JK_PATHS:   # 12.28 자소서킬러 색인 쪽 손님 글 규칙(검사 · 표절 · 카피킬러 · 자동 · 줄표 등)
                bad += JK.check_page(relp, s, visible)
            for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
                try:
                    json.loads(m.group(1))
                except Exception as e:
                    bad.append("JSON-LD " + f + " " + str(e))
    return sorted(set(bad))


if __name__ == "__main__":
    # 2026.12.28 자소서킬러 전면 개편: 검사 칸 자소서킬러판(auto-jk.*) → AH 바꿔 끼우기 → 예전 쪽(검색 제외, 지우지 않음) → 새 쪽(같은 주소는 덮어씀)
    JK.setup(globals(), JA.build())
    build_hg_pages()    # 2026.12.07 쪽(AI 윤문 · 문장 교정 · 문서 교정 · 가독성 · 한글 · 워드 · PDF): 12.28 부터 검색 제외
    build_humanize()    # 2026.12.07 토큰 도구 쪽 다시(검색 제외)
    build_landings()    # 11.22 오후: 검색어별 쪽 다시 · 12.07 형제와 겹치는 쪽은 검색 제외
    build_results()     # 실제 측정 결과(검색 제외)
    build_redirects()   # 12.07 부터 넘김 쪽 없음(MERGED 비움)
    build_guides()      # 예전 가이드 글(검색 제외). guide/ 모음 쪽은 아래 JK 가 새로 씀
    build_static()      # 예전 소개 · 약관 · 개인정보(아래 JK 가 새로 씀)
    RS.build(globals())   # 2026.12.12 자소서 AI 표절검사 쪽(12.28 카피클린 검색어와 겹쳐 검색 제외)
    JK.build_all(globals())   # 첫 화면 · 글 15쪽 · 요금 · 자주 묻는 질문 · 소개 · 가이드 모음 · 자소서 글자수 세기 · 약관 · 개인정보 · 404
    build_seo()
    problems = verify()
    print("pages", len(PAGES), "problems", len(problems))
    for p in problems[:40]:
        print(" -", p)
