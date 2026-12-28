# -*- coding: utf-8 -*-
"""자소서킬러 브랜드 그림 만들기(디자인 2.0, 2026.12.28 오후)
- 표지(마크): 잉크 남색 판 + 흰 명조 '자'(Noto Serif KR Black 글자 모양을 경로로, glyph_ja.txt) + 금색 마침표
  = 사람이 끝맺은 문장. 1.0 의 'AI' 글자 + 빨간 취소선은 대표 의견('찍 긋는 스타일 별로', 12:09)으로 뺌
- 만드는 것: _src/brand/jk_mark.svg · jk_mark_dark.svg(어두운 바닥용 흰 판)
  docs/assets/img/favicon.svg · favicon.ico(16 · 32 · 48) · logo-192 · logo-512 · apple-touch-icon(180) · jk-cert-logo.png · og.png(1200x630) · jk-card.jpg(1200x1200)
- 예전 그림(logo-k.png · logo-full.png · auto-card.jpg)과 1.0 글자 모양(glyph_A.txt · glyph_I.txt)은 지우지 않고 그대로 둠
  python3 _src/brand/make_jk.py   (구글 크롬 + playwright, 글꼴은 ~/.fonts 의 Pretendard · Noto Serif KR)"""
import asyncio, io, os
from PIL import Image
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
IMG = os.path.join(ROOT, "docs", "assets", "img")
INK, GOLD, PAPER = "#0C1A3A", "#C9A45C", "#FFFFFF"


def mark(bg=INK, fg=PAPER, dot=GOLD, rx=10):
    """40x40 표지. 글자 '자'는 높이 23, 가운데 (18.8, 20.2), 마침표는 오른쪽 아래 4.4 네모"""
    b, d = open(os.path.join(HERE, "glyph_ja.txt"), encoding="utf-8").read().strip().split("|")
    x0, y0, x1, y1 = map(int, b.split())
    s = 23.0 / (y1 - y0)
    gx, gy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="%s" fill="%s"/>'
            '<path fill="%s" transform="translate(18.8 20.2) scale(%.5f) translate(%.1f %.1f)" d="%s"/>'
            '<rect x="30.8" y="27.5" width="4.4" height="4.4" rx="1.05" fill="%s"/></svg>') % (rx, bg, fg, s, -gx, -gy, d, dot)


MARK = mark()
MARK_DARK = mark(bg=PAPER, fg=INK)          # 어두운 바닥용: 흰 판 + 남색 글자 + 금색 마침표
MARK_SQ = mark(rx=0)                        # 애플 홈 화면 아이콘(기기가 둥글림)

CSS = ("*{margin:0;padding:0;box-sizing:border-box}html,body{font-family:'Pretendard',sans-serif;-webkit-font-smoothing:antialiased}"
       ".se{font-family:'Noto Serif KR',serif;font-weight:700}"
       ".pd{position:relative;color:transparent}.pd::after{content:'';position:absolute;left:.06em;bottom:.2em;width:.15em;height:.15em;border-radius:.03em;background:#C9A45C}")   # 표지 · 사이트 제목과 같은 금색 네모 마침표


def card_html(left, top, wid):
    pct = '<span style="font-size:30px">%</span>'
    return ('<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;padding:30px 32px;border-radius:20px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.35)">' % (left, top, wid) +
            '<div style="display:flex;justify-content:space-between;align-items:center;font-size:19px;font-weight:700;color:#525d76"><span>자기소개서 · AI 작성률</span>'
            '<span style="width:9px;height:9px;border-radius:2px;background:#C9A45C"></span></div>'
            '<div style="display:flex;align-items:center;gap:18px;margin-top:16px"><div><div class="se" style="font-size:64px;letter-spacing:-.03em;color:#c8321e;line-height:1">92' + pct + '</div>'
            '<div style="margin-top:10px;display:inline-block;padding:4px 12px;border-radius:8px;background:#fdf0ed;color:#b42a17;font-size:17px;font-weight:700">부적합</div></div>'
            '<div style="font-size:40px;color:#c3cad8;font-weight:300">&rarr;</div>'
            '<div><div class="se" style="font-size:64px;letter-spacing:-.03em;color:#12875a;line-height:1">7' + pct + '</div>'
            '<div style="margin-top:10px;display:inline-block;padding:4px 12px;border-radius:8px;background:#e6f5ee;color:#12875a;font-size:17px;font-weight:700">안전</div></div></div>'
            '<div style="margin-top:22px;height:8px;border-radius:99px;background:#eceff6;overflow:hidden"><i style="display:block;width:7%;height:100%;background:#12875a;border-radius:99px"></i></div>'
            '<div style="margin-top:14px;font-size:15px;color:#8690a6">자체 엔진 실측 · 글마다 결과는 다릅니다</div></div>')


def og_html(w=1200, h=630, square=False):
    """공유 미리보기 그림(남색 바탕 · 명조 제목 · 금색 마침표). 글자 위치는 좌표로 고정(크롬으로 찍음)"""
    big = 92 if square else 70
    logo = ('<div style="position:absolute;left:72px;top:62px;display:flex;align-items:center;gap:16px"><div style="width:58px;height:58px">' + MARK_DARK + '</div>'
            '<div class="se" style="font-size:36px;letter-spacing:-.03em;color:#fff">자소서킬러</div></div>')
    head = ('<div class="se" style="position:absolute;left:72px;top:%dpx;font-size:%dpx;letter-spacing:-.035em;line-height:1.22;color:#fff">AI로 쓴 자소서,<br>AI 티 하나 없이<span class="pd">.</span></div>'
            % (220 if square else 178, big))
    sub = ('<div style="position:absolute;left:72px;top:%dpx;font-size:%dpx;line-height:1.55;color:#c5cbd9;letter-spacing:-.02em">원문은 유지하고,<br>AI 작성 패턴만 정밀하게 개선합니다.</div>'
           % (470 if square else 380, 30 if square else 25))
    price = ''
    if square:
        price = ('<div style="position:absolute;left:72px;top:610px"><div style="display:flex;align-items:center;gap:12px;font-size:24px;color:#8b94ab"><s>정가 300,000원</s>'
                 '<b style="padding:3px 10px;border-radius:7px;background:#C9A45C;color:#0C1A3A;font-size:21px">87% 할인</b></div>'
                 '<div class="se" style="margin-top:10px;font-size:84px;letter-spacing:-.03em;color:#fff;line-height:1">39,000<span style="font-size:36px;color:#c5cbd9;margin-left:6px">원</span></div>'
                 '<div style="margin-top:12px;font-size:23px;color:#aab3c5">자소서 AI 티 없애기 · 문서 1건</div></div>')
    foot = ('<div style="position:absolute;left:72px;bottom:%dpx;display:flex;align-items:center;gap:12px;font-size:22px;font-weight:600;color:#8b94ab">'
            '<span style="width:10px;height:10px;border-radius:2px;background:#C9A45C"></span>humanizing.ai.kr</div>' % (64 if square else 58))
    card = card_html(640, 650, 488) if square else card_html(736, 172, 400)
    return ('<html><head><style>' + CSS + '</style></head><body style="width:' + str(w) + 'px;height:' + str(h) + 'px;overflow:hidden;background:#0C1A3A;position:relative">'
            '<div style="position:absolute;inset:0;background:radial-gradient(900px 520px at 100% 0%,#172a58,transparent 70%)"></div>'
            + logo + head + sub + price + foot + card + '</body></html>')


async def main():
    os.makedirs(IMG, exist_ok=True)
    open(os.path.join(HERE, "jk_mark.svg"), "w", encoding="utf-8").write(MARK)
    open(os.path.join(HERE, "jk_mark_dark.svg"), "w", encoding="utf-8").write(MARK_DARK)
    open(os.path.join(IMG, "favicon.svg"), "w", encoding="utf-8").write(MARK)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])

        async def shot(html, w, h, scale=1, fmt="png", omit=False):
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
            await pg.set_content(html)
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(250)
            data = await pg.screenshot(type=fmt, omit_background=omit, **({"quality": 92} if fmt == "jpeg" else {}))
            await pg.close()
            return data
        sq = lambda svg, n: '<html><body style="margin:0;width:%dpx;height:%dpx;background:transparent">%s</body></html>' % (n, n, svg.replace("<svg ", '<svg width="%d" height="%d" ' % (n, n), 1))
        for n, name in ((512, "logo-512.png"), (192, "logo-192.png")):
            Image.open(io.BytesIO(await shot(sq(MARK, n), n, n, omit=True))).save(os.path.join(IMG, name))
        Image.open(io.BytesIO(await shot(sq(MARK_SQ, 180), 180, 180))).convert("RGB").save(os.path.join(IMG, "apple-touch-icon.png"))
        Image.open(io.BytesIO(await shot(sq(MARK, 64), 64, 64, scale=2, omit=True))).save(os.path.join(IMG, "jk-cert-logo.png"))
        big = Image.open(io.BytesIO(await shot(sq(MARK, 256), 256, 256, omit=True))).convert("RGBA")
        big.save(os.path.join(ROOT, "docs", "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
        Image.open(io.BytesIO(await shot(og_html(), 1200, 630))).convert("RGB").save(os.path.join(IMG, "og.png"))
        Image.open(io.BytesIO(await shot(og_html(1200, 1200, True), 1200, 1200, fmt="jpeg"))).convert("RGB").save(os.path.join(IMG, "jk-card.jpg"), quality=90)
        await b.close()
    print("brand images ok")


if __name__ == "__main__":
    asyncio.run(main())
