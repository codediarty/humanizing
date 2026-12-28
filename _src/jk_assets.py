# -*- coding: utf-8 -*-
"""자소서킬러(2026.12.28) 검사 칸 스크립트 · 스타일을 이 사이트 판으로 만들기

- 원본 docs/assets/auto.js · auto.css 는 copycheck _src/auto/mk_auto.py 가 형제 사이트와 함께 써 넣는 파일이라 손대지 않음.
  빌드할 때마다 원본에서 auto-jk.js · auto-jk.css 를 새로 만들어, 원본이 바뀌어도 그대로 따라감
- auto-jk.js 에서 바꾸는 것(셋 다 화면에 보이는 것만, 서버 · 결제로 가는 값은 그대로):
  1) 화면에 쓰는 이름: 설정의 brandView(자소서킬러)를 먼저 씀. 서버 · 결제 연결에 쓰는 brand(한국휴머나이징)는 그대로
  2) 결과확인서(PDF) 머리: '한국휴머나이징' 칸을 더해 자소서킬러 표지 · 이름으로(예전에는 표가 없어 카피클린 이름으로 나감)
  3) '예시 글로 체험하기' 글: 논문 서론 대신 실제로 잰 자기소개서 예시(demo.json 자기소개서_성장과정, 2026.11.21)
- auto-jk.css: 파랑(#145ce0 무리)을 자소서킬러 잉크 남색으로 바꿈(디자인 2.0, 어두운 판 위 강조는 금색)
- jk-tone.js: AI 티 점검기(resume-tone.js)의 안내 글에서 '검사 칸 · 표절검사'를 '진단 칸'으로
"""
import hashlib
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "docs", "assets")

VIEW = "자소서킬러"
SAMPLE_NAME = "예시 자소서(성장과정)"

CERT = {"ko": "자소서킬러", "en": "JASOSEO KILLER", "domain": "humanizing.ai.kr", "op": "성균관컨설팅", "color": "#0C1A3A", "soft": "#EEF1F7",
        "img": "assets/img/jk-cert-logo.png", "imgH": 28, "logoText": True, "wm": "JASOSEO KILLER",
        "engine": "자소서킬러 판별 엔진", "crit": "자소서킬러 판정 기준 1.6"}

CSS_MAP = [   # 디자인 2.0(12.28 오후): 파랑 무리를 잉크 남색 무리로, 어두운 판 위 밝은 강조는 금색으로
    ("#145ce0", "#0c1a3a"), ("#0f4fc4", "#0a1530"), ("#0b3a8f", "#0c1a3a"), ("#eef3fd", "#eef1f7"), ("#cddcf6", "#d3dae8"),
    ("#1a56d6", "#1c2d5a"), ("#0e3a99", "#10204a"), ("#082657", "#091430"), ("#a8c4f5", "#e3c88f"),
    ("#2a6ff0", "#2b3f78"), ("#1a62e6", "#1c2d5a"), ("#1450c8", "#1b2d5c"), ("#f5f8fe", "#f6f8fc"), ("#fbfcff", "#fbfcfe"),
    ("rgba(20,92,224,", "rgba(12,26,58,"), ("rgba(42,111,240,", "rgba(43,63,120,"), ("rgba(238,243,253,", "rgba(238,241,247,"),
    ("rgba(120,165,250,", "rgba(201,164,92,"), ("rgba(8,38,87,", "rgba(9,20,48,"),
]

# 자소서킬러 쪽에만 더하는 모양(검사 칸 둘레를 사이트 카드 모양과 맞춤)
CSS_EXTRA = """
/* 자소서킬러 덧붙임(2026.12.28 디자인 2.0, _src/jk_assets.py) */
.kc .kc-tool{border-radius:18px}
.kc .kc-go{letter-spacing:-.02em}
.jk-toolcard .kc .kc-tool__live{font-weight:800}
.kc .kc-go:disabled{background:#c9d0dd}
"""

TONE_REP = [
    ("'위 검사 칸의 글을 가져왔어요.'", "'위 진단 칸의 글을 가져왔어요.'"),
    ("'AI 티 나는 표현이 거의 없어요. 위의 AI 표절검사로 AI 작성률도 확인해 보세요.'", "'AI 티 나는 표현이 거의 없어요. 위 진단 칸에서 AI 작성률도 확인해 보세요.'"),
    ("'위 검사 칸에 넣은 글이 없어요. 여기에 바로 붙여 넣어도 됩니다.'", "'위 진단 칸에 넣은 글이 없어요. 여기에 바로 붙여 넣어도 돼요.'"),
]


def _ver(s):
    return hashlib.md5(s.encode("utf-8")).hexdigest()[:8]


def sample_text():
    d = json.load(open(os.path.join(HERE, "demo.json"), encoding="utf-8"))
    for S in d["samples"]:
        if "자기소개서" in S.get("file", "") or "자기소개서" in S.get("label", ""):
            return S["src"]
    raise SystemExit("demo.json 에 자기소개서 예시가 없음")


def make_js():
    src = open(os.path.join(ASSETS, "auto.js"), encoding="utf-8").read()
    s = src
    a = 'function b(){return t.brand||"카피클린"}'
    assert s.count(a) == 1, "auto.js 이름 함수 자리를 못 찾음"
    s = s.replace(a, 'function b(){return t.brandView||t.brand||"카피클린"}')
    if '"한국휴머나이징":{ko:' not in s:
        m = re.search(r'"카피체크":\{ko:"카피체크"[^{}]*\}', s)
        assert m, "auto.js 결과확인서 이름 표(카피체크 칸)를 못 찾음"
        ent = "{" + ",".join("%s:%s" % (k, ("!0" if v is True else json.dumps(v, ensure_ascii=False))) for k, v in CERT.items()) + "}"
        s = s[:m.end()] + ',"한국휴머나이징":' + ent + s[m.end():]
    pat = re.compile(r'(\w+)\.name="예시 글\(논문 서론 · 일기\)",(\w+)\(\),(\w+)\.value="(?:[^"\\]|\\.)*"')
    ms = pat.findall(s)
    assert len(ms) == 1, "auto.js 예시 글 자리를 못 찾음(%d)" % len(ms)
    s = pat.sub(lambda m: '%s.name=%s,%s(),%s.value=%s' % (m.group(1), json.dumps(SAMPLE_NAME, ensure_ascii=False), m.group(2), m.group(3), json.dumps(sample_text(), ensure_ascii=False)), s)
    s = "/* 자소서킬러판 auto.js: _src/jk_assets.py 가 auto.js 에서 만듦(화면 이름 · 결과확인서 머리 · 예시 글만 다름) */\n" + s
    open(os.path.join(ASSETS, "auto-jk.js"), "w", encoding="utf-8", newline="").write(s)
    return _ver(s)


def make_css():
    s = open(os.path.join(ASSETS, "auto.css"), encoding="utf-8").read()
    for a, b in CSS_MAP:
        s = re.sub(re.escape(a), b, s, flags=re.I)
    s = s.replace("/* 한국휴머나이징 자동 개선 화면", "/* 자소서킬러 검사 칸 화면(auto.css 에서 색만 바꿈)", 1) + CSS_EXTRA
    left = [a for a, _ in CSS_MAP if a.lower() in s.lower()]
    assert not left, left
    open(os.path.join(ASSETS, "auto-jk.css"), "w", encoding="utf-8", newline="").write(s)
    return _ver(s)


def make_tone():
    s = open(os.path.join(ASSETS, "resume-tone.js"), encoding="utf-8").read()
    for a, b in TONE_REP:
        if a in s:
            s = s.replace(a, b)
    open(os.path.join(ASSETS, "jk-tone.js"), "w", encoding="utf-8", newline="").write(s)
    return _ver(s)


def build():
    """판 번호(내용 지문) 사전을 돌려줌"""
    return {"js": make_js(), "css": make_css(), "tone": make_tone(),
            "jkcss": _ver(open(os.path.join(ASSETS, "jk.css"), encoding="utf-8").read()),
            "jkjs": _ver(open(os.path.join(ASSETS, "jk.js"), encoding="utf-8").read()),
            "tools": _ver(open(os.path.join(ASSETS, "tools.css"), encoding="utf-8").read()),
            "count": _ver(open(os.path.join(ASSETS, "charcount.js"), encoding="utf-8").read())}


if __name__ == "__main__":
    print(build())
