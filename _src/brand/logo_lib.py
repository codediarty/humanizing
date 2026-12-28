# -*- coding: utf-8 -*-
"""자소서킬러 로고 3.0(2026.12.28 12:52 대표가 준 로고 그림 '이걸로 로고도 잘 좀 해봐'를 벡터로 다듬음)
- 표지: 기울인 남색 문서 판 + 흰 종이 + 회색 글줄 3개 + 파랑→보라 체크 + 왼쪽 아래 휘감는 하늘색 곡선
- 글자: SUIT Heavy(OFL) '자소서킬러' 글자 모양을 경로로(wordmark_suit_heavy.json), 10도 기울임, 자간 좁게,
  '자소서'는 남색, '킬러'는 보라→짙은 보라, '러' 오른쪽 위 작은 칼날 조각(원본 그림 그대로)
- 좌표는 표지 100 칸 기준. 글자 높이 58(표지 높이의 약 0.65배, 원본 비율)"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY, GRAY = "#0B1A3C", "#8D95A7"
KILLER = ("#5A2FF0", "#3A1BA2")


def _pt(p, v, s):
    return (p[0] + v[0] * s, p[1] + v[1] * s)


def _isect(p, d, q, e):
    den = d[0] * e[1] - d[1] * e[0]
    t = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den
    return (p[0] + d[0] * t, p[1] + d[1] * t)


def _unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy)
    return (dx / L, dy / L), L


def check_poly(P1=(33.5, 52), V=(49, 74), P2=(99, 19), w=12, taper=.74):
    """체크: 짧은 팔 P1→V, 긴 팔 V→P2(끝 26%에서 뾰족하게)"""
    d1, _ = _unit(P1, V)
    d2, L2 = _unit(V, P2)
    o1, i1 = (-d1[1], d1[0]), (d1[1], -d1[0])
    o2, i2 = (-d2[1], d2[0]), (d2[1], -d2[0])
    h = w / 2
    A_o, A_i = _pt(P1, o1, h), _pt(P1, i1, h)
    Vo = _isect(A_o, d1, _pt(V, o2, h), d2)
    Vi = _isect(A_i, d1, _pt(V, i2, h), d2)
    Q = _pt(V, d2, L2 * taper)
    Qo, Qi = _pt(Q, o2, h), _pt(Q, i2, h)
    pts = [A_i, A_o, Vo, Qo, P2, Qi, Vi]
    return "M" + " L".join("%.2f %.2f" % p for p in pts) + " Z"


def icon(swoosh=True, uid="a"):
    sk = -math.tan(math.radians(11))
    tf = 'transform="matrix(1 0 %.4f 1 %.3f 0)"' % (sk, -sk * 42)
    g = ['<defs>'
         '<linearGradient id="ck%s" x1="40" y1="76" x2="97" y2="24" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#2D63FF"/><stop offset="1" stop-color="#4B1FD3"/></linearGradient>'
         '<linearGradient id="sw%s" x1="0" y1="70" x2="48" y2="78" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#5BB4FF"/><stop offset="1" stop-color="#2E5BF2"/></linearGradient>'
         '</defs>' % (uid, uid)]
    g.append('<g %s><rect x="26" y="2" width="66" height="80" rx="15" fill="%s"/><rect x="34" y="12" width="47" height="57" rx="4.5" fill="#fff"/>'
             '<rect x="40" y="21" width="33" height="5.6" rx="1.4" fill="%s"/><rect x="40" y="31" width="30" height="5.6" rx="1.4" fill="%s"/><rect x="40" y="41" width="17" height="5.6" rx="1.4" fill="%s"/></g>'
             % (tf, NAVY, GRAY, GRAY, GRAY))
    if swoosh:
        g.append('<path fill="url(#sw%s)" d="M0 60C3 79 23 91 49 82.5L46 74.5C27 80.5 9 76 0 60Z"/>' % uid)
    g.append('<path d="%s" fill="url(#ck%s)" stroke="#fff" stroke-width="3.2" stroke-linejoin="round" paint-order="stroke"/>' % (check_poly(), uid))
    return "".join(g)


def wordmark(height=58, track=-0.06, skew=-10, uid="a", ink=NAVY, killer=KILLER, blade=True):
    F = json.load(open(os.path.join(HERE, "wordmark_suit_heavy.json"), encoding="utf-8"))
    upm = F["upm"]
    s = height / (0.88 * upm)
    x, parts = 0, []
    for i, g in enumerate(F["glyphs"]):
        fill = ink if i < 3 else "url(#kl%s)" % uid
        parts.append('<path fill="%s" transform="translate(%.2f 0) scale(%.5f)" d="%s"/>' % (fill, x, s, g["d"]))
        x += (g["adv"] + track * upm) * s
    W = x - track * upm * s
    k = math.tan(math.radians(skew))
    defs = ('<defs><linearGradient id="kl%s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>'
            % (uid, W * .58, -height, W, 8, killer[0], killer[1]))
    if blade:
        parts.append('<path fill="url(#kl%s)" d="M%.1f %.1fL%.1f %.1fL%.1f %.1fZ"/>' % (uid, W - 12.5, -height * .985, W + 3.5, -height * 1.27, W - 4, -height * 1.0))
    return defs + '<g transform="matrix(1 0 %.4f 1 0 0)">%s</g>' % (k, "".join(parts)), W


def lockup(uid="a", ink=NAVY):
    """표지 + 글자(머리 · 바닥 · 공유 그림)"""
    wm, W = wordmark(uid=uid, ink=ink)
    return icon(uid=uid) + '<g transform="translate(116 73)">%s</g>' % wm
