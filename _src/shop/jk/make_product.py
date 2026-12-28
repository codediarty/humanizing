# -*- coding: utf-8 -*-
"""아임웹 상품 260 대표 그림(자소서킬러 디자인 3.0, 2026.12.28 저녁)
예전 그림(한국휴머나이징 파란 그림)과 같은 짜임: 머리(로고 · 상품 · 주소) → 큰 색 카드 → 상품 이름 · 두 줄 안내.
손님 문구 방침: '자동' · '윤문' · '말투' · 분량 한도 · 할인율 없이, 값은 그림에 넣지 않음(값이 바뀌어도 그림을 다시 만들 필요 없게).
python3 _src/shop/jk/make_product.py OUT_DIR (아임웹 260 대표 그림 jk-260-1500.png · 디지털 파일 jk-260-guide.png, 올릴 때 이름 자소서킬러-AI작성률-낮추기-이용-안내.png)"""
import asyncio, os, sys
from playwright.async_api import async_playwright

ROOT = "/home/claude/humanizing"
LOGO = open(os.path.join(ROOT, "docs/assets/img/jk-logo.svg"), encoding="utf-8").read()
MARK = open(os.path.join(ROOT, "_src/brand/jk_mark.svg"), encoding="utf-8").read()


def white_mark():
    """카드 오른쪽 아래 흐린 표지(흰 선만)"""
    return ('<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" style="position:absolute;right:-58px;bottom:-96px;width:320px;height:320px;opacity:.10">'
            '<g transform="matrix(1 0 -0.1944 1 18 6)" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">'
            '<rect x="22" y="6" width="74" height="92" rx="18"/><path d="M40 34h34M40 50h26"/></g>'
            '<path d="M44 76l15 15 36-40" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>')


CHECK = ('<svg viewBox="0 0 24 24" width="28" height="28" style="flex:none"><circle cx="12" cy="12" r="12" fill="url(#ckg)"/>'
         '<path d="M7 12.4l3.2 3.2L17 8.8" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def html():
    chips = "".join('<span class="chip">%s</span>' % t for t in ["원문 최대한 유지", "습니다체 · 경험 그대로", "올린 파일 형식 그대로"])
    return """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:750px;height:750px;background:#fff;font-family:'Pretendard',sans-serif;-webkit-font-smoothing:antialiased;color:#0B1A3C;letter-spacing:-.02em}
.wrap{position:absolute;inset:0;background:linear-gradient(180deg,#F4F6FF 0%,#FFFFFF 62%)}
.hd{position:absolute;left:52px;right:52px;top:46px;height:44px;display:flex;align-items:center}
.hd .logo{height:40px;display:block}
.hd .logo svg{height:40px;width:auto;display:block}
.hd .lab{margin-left:16px;padding-left:16px;border-left:1.5px solid #D5D9E6;font-size:15px;font-weight:600;color:#566079}
.hd .dom{margin-left:auto;font-size:16px;font-weight:700;color:#3B4CF5;letter-spacing:-.01em}
.card{position:absolute;left:52px;right:52px;top:118px;height:368px;border-radius:30px;overflow:hidden;color:#fff;
 background:radial-gradient(120% 90% at 100% 0%,rgba(255,255,255,.16) 0%,rgba(255,255,255,0) 46%),linear-gradient(110deg,#2D63FF 0%,#4A3CF6 55%,#5A2FF0 100%);
 box-shadow:0 26px 60px rgba(59,76,245,.28)}
.card .in{position:absolute;inset:0;padding:30px 34px}
.badge{display:inline-flex;align-items:center;gap:9px;font-size:18px;font-weight:700}
.badge i{width:30px;height:30px;border-radius:9px;background:rgba(255,255,255,.18);display:flex;align-items:center;justify-content:center}
.chips{margin-top:16px;display:flex;gap:8px;flex-wrap:wrap}
.chip{padding:6px 13px;border-radius:999px;border:1.3px solid rgba(255,255,255,.42);background:rgba(255,255,255,.10);font-size:14.5px;font-weight:600}
.title{margin-top:26px;font-family:'SUIT';font-weight:900;font-size:54px;line-height:1.2;letter-spacing:-.045em}
.foot{position:absolute;left:34px;right:34px;bottom:26px;display:flex;align-items:flex-end}
.foot .fmt{font-size:15px;font-weight:600;opacity:.86}
.foot .fast{margin-left:auto;font-size:18px;font-weight:800;letter-spacing:-.02em;padding:8px 16px;border-radius:999px;background:rgba(255,255,255,.18);border:1.2px solid rgba(255,255,255,.32)}
.pn{position:absolute;left:52px;top:520px;font-family:'SUIT';font-weight:900;font-size:31px;letter-spacing:-.04em;color:#0B1A3C}
.pn small{font-family:'Pretendard';font-weight:700;font-size:20px;color:#566079;letter-spacing:-.02em;margin-left:8px}
.ul{position:absolute;left:52px;top:572px;list-style:none}
.ul li{display:flex;align-items:center;gap:12px;font-size:19px;font-weight:600;color:#344054;margin-bottom:13px}
.fine{position:absolute;right:52px;bottom:40px;font-size:13px;color:#98A2B3;font-weight:500}
</style></head><body><svg width="0" height="0" style="position:absolute"><defs><linearGradient id="ckg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#2D63FF"/><stop offset="1" stop-color="#5A2FF0"/></linearGradient></defs></svg>
<div class="wrap">
 <div class="hd"><span class="logo">""" + LOGO + """</span><span class="lab">AI 작성률 낮추기</span><span class="dom">humanizing.ai.kr</span></div>
 <div class="card">""" + white_mark() + """<div class="in">
  <div class="badge"><i><svg viewBox="0 0 24 24" width="18" height="18"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg></i>자소서 AI 티 없애기</div>
  <div class="chips">""" + chips + """</div>
  <div class="title">AI로 쓴 자소서,<br>AI 티 하나 없이.</div>
 </div>
 <div class="foot"><span class="fmt">한글 · 워드 · PDF · 텍스트</span><span class="fast">보통 5분 안에 완료</span></div></div>
 <div class="pn">AI 작성률 낮추기<small>자소서 · 문서 1건</small></div>
 <ul class="ul"><li>""" + CHECK + """올린 파일과 같은 형식으로 개선 문서 제공</li><li>""" + CHECK + """AI 작성률 결과확인서(PDF) 함께 제공</li><li>""" + CHECK + """화면에서 바로 받고, 이메일로도 받기</li></ul>
</div></body></html>"""


def guide_html():
    """디지털 파일 '이용 안내'(1200x800, 예전 한국휴머나이징 그림과 같은 짜임 · 문구는 '단추' 대신 '버튼', '윤문' 없이)"""
    return """<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1200px;height:800px}
body{font-family:'Pretendard',sans-serif;-webkit-font-smoothing:antialiased;letter-spacing:-0.02em;color:#0B1A3C;word-break:keep-all}
.g{width:1200px;height:800px;padding:64px 72px 56px;display:flex;flex-direction:column;background:radial-gradient(700px 420px at 90% 0%,rgba(90,47,240,.13),rgba(90,47,240,0) 70%),linear-gradient(180deg,#F4F6FF,#FFFFFF)}
.hd{display:flex;align-items:center;height:56px}
.hd .logo svg{height:44px;width:auto;display:block}
.hd small{margin-left:16px;border-left:1.5px solid #D5D9E6;padding:4px 0 4px 16px;font-size:15px;font-weight:700;color:#566079}
.op{margin-left:auto;font-size:18px;font-weight:700;color:#566079}
h1{margin-top:62px;font-family:'SUIT';font-weight:900;font-size:56px;letter-spacing:-0.045em}
h1 em{font-style:normal;background:linear-gradient(100deg,#2D63FF,#5A2FF0);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{margin-top:14px;font-size:22px;line-height:1.6;color:#475569}
.sub b{color:#0B1A3C}
.st{margin-top:44px;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.s{padding:30px 26px 32px;border-radius:22px;background:#fff;border:1px solid #E4E7F2;box-shadow:0 18px 40px -30px rgba(30,40,90,.40)}
.s em{display:block;font-style:normal;font-size:14px;font-weight:800;letter-spacing:.08em;color:#3B4CF5}
.s b{display:block;margin-top:14px;font-size:25px;font-weight:800;letter-spacing:-0.03em}
.s p{margin-top:10px;font-size:17px;line-height:1.6;color:#475569}
.ft{margin-top:auto;padding-top:22px;border-top:1px solid #E4E7F2;display:flex;justify-content:space-between;font-size:16px;color:#566079;font-weight:600}
</style></head><body><div class="g">
<div class="hd"><span class="logo">""" + LOGO + """</span><small>AI 작성률 낮추기</small><span class="op">운영 성균관컨설팅</span></div>
<h1>AI 작성률 낮추기 <em>이용 안내</em></h1>
<p class="sub">결제가 끝나면 결제한 창에서 문서 개선이 바로 시작돼요.<br>창을 닫았다면 결제 완료 메일의 <b>개선된 문서 받기</b> 버튼을 눌러 주세요.</p>
<div class="st">
 <div class="s"><em>STEP 01</em><b>결제 완료</b><p>결제가 확인되면 메일로도 이어서 받는 버튼을 보내 드려요.</p></div>
 <div class="s"><em>STEP 02</em><b>문서 개선</b><p>진단한 문서에서 AI로 잡히는 문장을 바로 고쳐요. 보통 5분 안에 끝나요.</p></div>
 <div class="s"><em>STEP 03</em><b>파일 받기</b><p>올린 것과 같은 형식의 파일을 화면에서 내려받고 메일로도 받아요.</p></div>
 <div class="s"><em>STEP 04</em><b>확인하기</b><p>개선 전후 AI 작성률을 보고, 숫자 · 인용 · 고유명사는 원문과 대조해요.</p></div>
</div>
<div class="ft"><span>문의 token@humanizing.ai.kr</span><span>자소서킬러 · humanizing.ai.kr</span></div>
</div></body></html>"""


async def main(out):
    os.makedirs(out, exist_ok=True)
    h = html()
    open(os.path.join(out, "jk-260.html"), "w", encoding="utf-8").write(h)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 750, "height": 750}, device_scale_factor=2)
        await pg.set_content(h)
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(300)
        fam = await pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight)")
        await pg.screenshot(path=os.path.join(out, "jk-260-1500.png"))
        g = await b.new_page(viewport={"width": 1200, "height": 800}, device_scale_factor=1)
        await g.set_content(guide_html())
        await g.evaluate("document.fonts.ready")
        await g.wait_for_timeout(300)
        over = await g.evaluate("[...document.querySelectorAll('.st,.s,.hd,.ft,h1,.sub')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.className||e.tagName)")
        await g.screenshot(path=os.path.join(out, "jk-260-guide.png"))
        print("guide overflow", over)
        await b.close()
    print("fonts", fam)


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/work/jk/product/out"))
