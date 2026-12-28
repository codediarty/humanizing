# -*- coding: utf-8 -*-
"""자소서킬러 브랜드 그림 만들기(로고 3.0, 2026.12.28 오후)
- 로고: 대표가 준 그림(12:52 '이걸로 로고도 잘 좀 해봐')을 벡터로 다듬음. 모양은 logo_lib.py
  (2.0 의 명조 '자.' 표지와 1.0 의 'AI' + 빨간 취소선 표지는 쓰지 않음, 파일은 지우지 않고 둠)
- 만드는 것
  _src/brand/jk_logo.svg · docs/assets/img/jk-logo.svg   머리 · 바닥 로고(표지 + 글자)
  _src/brand/jk_mark.svg · docs/assets/img/favicon.svg   표지만(곡선 없이, 정사각)
  docs/favicon.ico · logo-192 · logo-512 · apple-touch-icon · jk-cert-logo.png(결과확인서 머리)
  jk-logo.png · jk-logo-full.png(영문 이름 · 한 줄 소개까지, 대표가 다른 곳에 쓸 수 있게) · og.png · jk-card.jpg
- 글꼴: ~/.fonts 의 SUIT(Heavy · ExtraBold) · Pretendard. 로고 글자는 경로라 글꼴 없이도 같음
  python3 _src/brand/make_jk.py"""
import asyncio, io, os, sys
from PIL import Image
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
IMG = os.path.join(ROOT, "docs", "assets", "img")
sys.path.insert(0, HERE)
import logo_lib as L  # noqa: E402

NS = 'xmlns="http://www.w3.org/2000/svg"'


async def bbox(page, inner):
    await page.set_content('<html><body style="margin:0"><svg %s width="2000" height="600" viewBox="-100 -100 2000 600"><g id="g">%s</g></svg></body></html>' % (NS, inner))
    return await page.evaluate("(()=>{const b=document.getElementById('g').getBBox();return [b.x,b.y,b.width,b.height]})()")


def svg(inner, vb, extra=""):
    return '<svg %s viewBox="%.1f %.1f %.1f %.1f"%s>%s</svg>' % (NS, vb[0], vb[1], vb[2], vb[3], extra, inner)


CSS = ("*{margin:0;padding:0;box-sizing:border-box}html,body{font-family:'Pretendard',sans-serif;-webkit-font-smoothing:antialiased}"
       ".hd{font-family:'SUIT';font-weight:900;letter-spacing:-.035em}.gr{background:linear-gradient(100deg,#2D63FF,#5A2FF0 70%,#4B1FD3);-webkit-background-clip:text;background-clip:text;color:transparent}")


def card_html(left, top, wid):
    pct = '<span style="font-size:30px">%</span>'
    return ('<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;padding:30px 32px;border-radius:22px;background:#fff;border:1px solid #e6e8ef;box-shadow:0 30px 70px rgba(30,40,90,.14)">' % (left, top, wid) +
            '<div style="font-size:19px;font-weight:700;color:#4a5163">자기소개서 · AI 작성률</div>'
            '<div style="display:flex;align-items:center;gap:18px;margin-top:16px"><div><div class="hd" style="font-size:66px;color:#e0453a;line-height:1">92' + pct + '</div>'
            '<div style="margin-top:10px;display:inline-block;padding:4px 12px;border-radius:8px;background:#ffefee;color:#c9362c;font-size:17px;font-weight:700">부적합</div></div>'
            '<div style="font-size:40px;color:#b8bfcc;font-weight:300">&rarr;</div>'
            '<div><div class="hd" style="font-size:66px;color:#12875a;line-height:1">7' + pct + '</div>'
            '<div style="margin-top:10px;display:inline-block;padding:4px 12px;border-radius:8px;background:#e6f5ee;color:#12875a;font-size:17px;font-weight:700">안전</div></div></div>'
            '<div style="margin-top:22px;height:8px;border-radius:99px;background:#eef0f5;overflow:hidden"><i style="display:block;width:7%;height:100%;background:#12875a;border-radius:99px"></i></div>'
            '<div style="margin-top:14px;font-size:15px;color:#8a91a1">자체 엔진 실측 · 글마다 결과는 다릅니다</div></div>')


def og_html(logo, w=1200, h=630, square=False):
    big = 96 if square else 74
    head = ('<div class="hd" style="position:absolute;left:72px;top:%dpx;font-size:%dpx;line-height:1.2;color:#0B1A3C">AI로 쓴 자소서,<br><span class="gr">AI 티 하나 없이.</span></div>' % (230 if square else 182, big))
    sub = ('<div style="position:absolute;left:72px;top:%dpx;font-size:%dpx;line-height:1.55;color:#4a5163;letter-spacing:-.02em;font-weight:500">원문은 유지하고,<br>AI 작성 패턴만 정밀하게 개선합니다.</div>'
           % (490 if square else 392, 30 if square else 25))
    price = ''
    if square:
        price = ('<div style="position:absolute;left:72px;top:640px"><div style="display:flex;align-items:center;gap:12px;font-size:24px;color:#8a91a1"><s>정가 300,000원</s>'
                 '<b style="padding:3px 10px;border-radius:7px;background:linear-gradient(100deg,#2D63FF,#5A2FF0);color:#fff;font-size:21px">87% 할인</b></div>'
                 '<div class="hd" style="margin-top:10px;font-size:88px;color:#0B1A3C;line-height:1">39,000<span style="font-size:38px;color:#4a5163;margin-left:6px">원</span></div>'
                 '<div style="margin-top:12px;font-size:23px;color:#4a5163">자소서 AI 티 없애기 · 문서 1건</div></div>')
    foot = ('<div style="position:absolute;left:72px;bottom:%dpx;font-size:22px;font-weight:600;color:#8a91a1">humanizing.ai.kr</div>' % (64 if square else 56))
    card = card_html(640, 680, 488) if square else card_html(736, 176, 400)
    logo_h = 64 if square else 56
    return ('<html><head><style>' + CSS + '</style></head><body style="width:%dpx;height:%dpx;overflow:hidden;background:#F5F6FA;position:relative">' % (w, h) +
            '<div style="position:absolute;left:0;right:0;top:0;height:8px;background:linear-gradient(90deg,#2D63FF,#5A2FF0)"></div>'
            '<div style="position:absolute;left:72px;top:%dpx;height:%dpx">%s</div>' % (58 if square else 52, logo_h, logo.replace("<svg ", '<svg height="%d" ' % logo_h, 1))
            + head + sub + price + foot + card + '</body></html>')


def full_html(logo, lead, H=240):
    """원본 그림처럼: 로고 + — JASOSEO KILLER — + 한 줄 소개(투명 바탕). 아래 두 줄은 글자(자소서킬러) 아래에 맞춤(원본 비율: 소개 글자 ≈ 로고 글자 한 칸의 0.2배)"""
    return ('<html><head><style>' + CSS + '</style></head><body style="margin:0;background:transparent"><div id="c" style="display:inline-block;padding:24px 28px">'
            + logo.replace("<svg ", '<svg height="%d" style="display:block" ' % H, 1) +
            '<div style="margin-left:%.2f%%;display:flex;flex-direction:column;align-items:center">' % (lead * 100) +
            '<div style="display:flex;align-items:center;gap:%dpx;margin-top:%dpx;font-weight:700;font-size:%dpx;letter-spacing:.42em;color:#2e3445;white-space:nowrap">' % (H * .08, H * .05, H * .112) +
            '<i style="display:block;width:%dpx;height:2px;background:#5a6070"></i><span style="margin-right:-.42em">JASOSEO KILLER</span><i style="display:block;width:%dpx;height:2px;background:#5a6070"></i></div>' % (H * .4, H * .4) +
            '<div style="margin-top:%dpx;font-size:%dpx;font-weight:500;color:#4a5060;letter-spacing:-.01em;white-space:nowrap">자기소개서 AI 흔적 제거 · 자연스러운 휴머나이징</div></div></div></body></html>' % (H * .035, H * .148))


async def main():
    os.makedirs(IMG, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page()
        # 1) 테두리 재서 빈틈 없는 viewBox
        lk = L.lockup(uid="lg")
        x, y, w, h = await bbox(pg, lk)
        LOGO = svg(lk, (x - 1, y - 1, w + 2, h + 2), ' role="img" aria-label="자소서킬러"')
        LEAD = (112 - (x - 1)) / (w + 2)   # 로고 안에서 표지가 차지하는 몫(글자 시작 자리)
        ic = L.icon(swoosh=False, uid="mk")
        x, y, w, h = await bbox(pg, ic)
        side = max(w, h) + 4
        MARK = svg(ic, (x + w / 2 - side / 2, y + h / 2 - side / 2, side, side))
        icf = L.icon(swoosh=True, uid="ic")
        x, y, w, h = await bbox(pg, icf)
        ICON = svg(icf, (x - 1, y - 1, w + 2, h + 2))
        await pg.close()
        for path, data in ((os.path.join(HERE, "jk_logo.svg"), LOGO), (os.path.join(IMG, "jk-logo.svg"), LOGO),
                           (os.path.join(HERE, "jk_mark.svg"), MARK), (os.path.join(IMG, "favicon.svg"), MARK)):
            open(path, "w", encoding="utf-8").write(data)

        async def shot(html, w, h, scale=1, fmt="png", omit=False, sel=None):
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
            await pg.set_content(html)
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(250)
            if sel:
                data = await (await pg.query_selector(sel)).screenshot(type=fmt, omit_background=omit)
            else:
                data = await pg.screenshot(type=fmt, omit_background=omit, **({"quality": 92} if fmt == "jpeg" else {}))
            await pg.close()
            return data
        tile = lambda s, n, pad, bg: ('<html><body style="margin:0;width:%dpx;height:%dpx;background:%s;display:flex;align-items:center;justify-content:center">%s</body></html>'
                                      % (n, n, bg, s.replace("<svg ", '<svg width="%d" height="%d" ' % (n - 2 * pad, n - 2 * pad), 1)))
        for n, name in ((512, "logo-512.png"), (192, "logo-192.png")):
            Image.open(io.BytesIO(await shot(tile(ICON, n, int(n * .12), "#fff"), n, n))).convert("RGB").save(os.path.join(IMG, name))
        Image.open(io.BytesIO(await shot(tile(ICON, 180, 22, "#fff"), 180, 180))).convert("RGB").save(os.path.join(IMG, "apple-touch-icon.png"))
        Image.open(io.BytesIO(await shot(tile(ICON, 64, 0, "transparent"), 64, 64, scale=2, omit=True))).save(os.path.join(IMG, "jk-cert-logo.png"))
        big = Image.open(io.BytesIO(await shot(tile(MARK, 256, 0, "transparent"), 256, 256, omit=True))).convert("RGBA")
        big.save(os.path.join(ROOT, "docs", "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
        lh = '<html><body style="margin:0;background:transparent"><div id="c" style="display:inline-block;padding:10px">%s</div></body></html>' % LOGO.replace("<svg ", '<svg height="120" ', 1)
        Image.open(io.BytesIO(await shot(lh, 900, 200, scale=2, omit=True, sel="#c"))).save(os.path.join(IMG, "jk-logo.png"))
        Image.open(io.BytesIO(await shot(full_html(LOGO, LEAD), 1400, 400, scale=2, omit=True, sel="#c"))).save(os.path.join(IMG, "jk-logo-full.png"))
        Image.open(io.BytesIO(await shot(og_html(LOGO), 1200, 630))).convert("RGB").save(os.path.join(IMG, "og.png"))
        Image.open(io.BytesIO(await shot(og_html(LOGO, 1200, 1200, True), 1200, 1200, fmt="jpeg"))).convert("RGB").save(os.path.join(IMG, "jk-card.jpg"), quality=90)
        await b.close()
    print("brand images ok", len(LOGO), len(MARK))


if __name__ == "__main__":
    asyncio.run(main())
