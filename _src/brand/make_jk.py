# -*- coding: utf-8 -*-
"""자소서킬러 브랜드 그림 만들기(2026.12.28)
- 표지(마크): 잉크 네모 + 흰 'AI'(Pretendard ExtraBold 글자 모양을 경로로) + 빨간 취소선 = 'AI 티를 지운다'
- 만드는 것: docs/assets/img/favicon.svg · favicon.ico(16 · 32 · 48) · logo-192 · logo-512 · apple-touch-icon(180) · jk-cert-logo.png · og.png(1200x630) · jk-card.jpg(1200x1200)
- 예전 한국휴머나이징 그림(logo-k.png · logo-full.png · auto-card.jpg)은 지우지 않고 그대로 둠
  python3 _src/brand/make_jk.py   (구글 크롬 + playwright, 글꼴은 ~/.fonts 의 Pretendard)"""
import asyncio, io, os
from PIL import Image
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
IMG = os.path.join(ROOT, "docs", "assets", "img")
MARK = open(os.path.join(HERE, "jk_mark.svg"), encoding="utf-8").read()
A = open(os.path.join(HERE, "glyph_A.txt")).read(); I = open(os.path.join(HERE, "glyph_I.txt")).read()


def mark_on_dark():
    """어두운 바탕용: 흰 판 + 잉크 글자 + 빨간 선"""
    return MARK.replace('fill="#0F1218"', 'fill="#FFFFFF"', 1).replace('fill="#fff"', 'fill="#0F1218"', 1)


def mark_square(ink="#0F1218"):
    """모서리를 둥글리지 않은 꽉 찬 판(애플 홈 화면 아이콘은 기기가 둥글림)"""
    return MARK.replace('rx="10"', 'rx="0"')


CSS = ("*{margin:0;padding:0;box-sizing:border-box}html,body{font-family:'Pretendard',sans-serif;-webkit-font-smoothing:antialiased}"
       ".kill{position:relative;display:inline-block;color:#9d7bff}.kill::after{content:'';position:absolute;left:-4%;right:-4%;top:52%;height:.13em;border-radius:99px;background:#ff4a2e;transform:rotate(-7deg)}")


def og_html(w=1200, h=630, square=False):
    """공유 미리보기 그림. 글자 위치는 좌표로 고정(크롬으로 찍음)"""
    pct = '<span style="font-size:30px">%</span>'
    card = ('<div style="position:absolute;right:RIGHTpx;top:TOPpx;width:WIDpx;padding:30px 32px;border-radius:28px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.35)">'
            '<div style="font-size:19px;font-weight:700;color:#545e6e">자기소개서 · AI 작성률</div>'
            '<div style="display:flex;align-items:center;gap:18px;margin-top:14px"><div><div style="font-size:64px;font-weight:800;letter-spacing:-.05em;color:#d9341e;line-height:1">92' + pct + '</div><div style="margin-top:10px;display:inline-block;padding:4px 12px;border-radius:99px;background:#fff1ed;color:#bf2a15;font-size:17px;font-weight:700">부적합</div></div>'
            '<div style="font-size:40px;color:#c4c9d2;font-weight:300">&rarr;</div>'
            '<div><div style="font-size:64px;font-weight:800;letter-spacing:-.05em;color:#11935a;line-height:1">7' + pct + '</div><div style="margin-top:10px;display:inline-block;padding:4px 12px;border-radius:99px;background:#e7f6ee;color:#11935a;font-size:17px;font-weight:700">안전</div></div></div>'
            '<div style="margin-top:20px;height:10px;border-radius:99px;background:#eef0f3;overflow:hidden"><i style="display:block;width:7%;height:100%;background:#11935a;border-radius:99px"></i></div>'
            '<div style="margin-top:14px;font-size:15px;color:#8b93a1">자체 엔진 실측 · 글마다 결과는 다릅니다</div></div>')
    card = card.replace('right:RIGHTpx', 'left:72px' if square else 'right:64px').replace('TOP', '730' if square else '150').replace('WID', '560' if square else '400')
    price = ''
    if square:
        price = ('<div style="display:flex;align-items:center;gap:12px;font-size:24px;color:#8b93a1"><s>정가 300,000원</s><b style="padding:2px 10px;border-radius:8px;background:#d9341e;color:#fff;font-size:22px">87% 할인</b></div>'
                 '<div style="margin-top:10px;font-size:92px;font-weight:800;letter-spacing:-.05em;color:#fff;line-height:1">39,000<span style="font-size:40px;color:#c4c9d2;margin-left:6px">원</span></div>'
                 '<div style="margin-top:12px;font-size:24px;color:#aeb4bf">자소서 AI 티 없애기 · 문서 1건</div>')
    chips = "".join('<span style="padding:10px 18px;border-radius:99px;border:1px solid rgba(255,255,255,.18);color:#e9ebef;font-size:22px;font-weight:600">' + t + '</span>' for t in ("자소서 AI 첨삭", "무료 진단", "결과 바로 확인"))
    big = 96 if square else 84
    html = ('<html><head><style>' + CSS + '</style></head><body style="width:' + str(w) + 'px;height:' + str(h) + 'px;overflow:hidden;background:#0f1218;position:relative">'
            '<div style="position:absolute;inset:0;background:radial-gradient(700px 420px at 100% 0%,rgba(255,90,60,.30),transparent 70%),radial-gradient(600px 400px at 0% 100%,rgba(123,77,242,.26),transparent 70%)"></div>'
            '<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:48px 48px;-webkit-mask-image:radial-gradient(ellipse 80% 70% at 30% 40%,#000 20%,transparent 80%)"></div>'
            '<div style="position:absolute;left:72px;top:64px;display:flex;align-items:center;gap:16px"><div style="width:62px;height:62px">' + mark_on_dark() + '</div><div style="font-size:40px;font-weight:800;letter-spacing:-.05em;color:#fff">자소서<span style="color:#ff5a3c">킬러</span></div></div>'
            '<div style="position:absolute;left:72px;top:' + ('210' if square else '196') + 'px;font-size:' + str(big) + 'px;font-weight:800;letter-spacing:-.05em;line-height:1.12;color:#fff">AI로 쓴 자소서,<br><span class="kill">AI 티</span> 하나 없이.</div>'
            '<div style="position:absolute;left:72px;top:' + ('470' if square else '430') + 'px">' + price + '</div>'
            '<div style="position:absolute;left:72px;bottom:60px;display:flex;gap:12px">' + chips + '</div>' + card + '</body></html>')
    return html


async def main():
    os.makedirs(IMG, exist_ok=True)
    open(os.path.join(IMG, "favicon.svg"), "w", encoding="utf-8").write(MARK)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        async def shot(html, w, h, path, scale=1, fmt="png", omit=False):
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
            await pg.set_content(html)
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(200)
            data = await pg.screenshot(type=fmt, omit_background=omit, **({"quality": 92} if fmt == "jpeg" else {}))
            await pg.close()
            return data
        sq = lambda svg, n: '<html><body style="margin:0;width:%dpx;height:%dpx;background:transparent">%s</body></html>' % (n, n, svg.replace("<svg ", '<svg width="%d" height="%d" ' % (n, n), 1))
        for n, name in ((512, "logo-512.png"), (192, "logo-192.png")):
            Image.open(io.BytesIO(await shot(sq(MARK, n), n, n, None, omit=True))).save(os.path.join(IMG, name))
        Image.open(io.BytesIO(await shot(sq(mark_square(), 180), 180, 180, None))).convert("RGB").save(os.path.join(IMG, "apple-touch-icon.png"))
        Image.open(io.BytesIO(await shot(sq(MARK, 64), 64, 64, None, scale=2, omit=True))).save(os.path.join(IMG, "jk-cert-logo.png"))
        big = Image.open(io.BytesIO(await shot(sq(MARK, 256), 256, 256, None, omit=True))).convert("RGBA")
        big.save(os.path.join(ROOT, "docs", "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
        Image.open(io.BytesIO(await shot(og_html(), 1200, 630, None))).convert("RGB").save(os.path.join(IMG, "og.png"))
        Image.open(io.BytesIO(await shot(og_html(1200, 1200, True), 1200, 1200, None, fmt="jpeg"))).convert("RGB").save(os.path.join(IMG, "jk-card.jpg"), quality=90)
        await b.close()
    print("brand images ok")


if __name__ == "__main__":
    asyncio.run(main())
