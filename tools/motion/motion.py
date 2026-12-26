"""움직임 도구 (16번 kids 클립 render.py 용). 뜻과 고르는 법은 blog/Motion-Guide.md. 시각 t 만으로 값이 정해진다."""
import math
from PIL import Image


def _c(x): return max(0.0, min(1.0, x))
def lin(x): return _c(x)
def ein(x): return _c(x) ** 3
def out(x): return 1 - (1 - _c(x)) ** 3
def io(x):
    x = _c(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def back(x):
    x = _c(x); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def spring(x):
    x = _c(x); return 1.0 if x == 1 else 1 - math.exp(-6 * x) * math.cos(x * math.pi * 3)
def bounce(x):
    x = _c(x); n, d = 7.5625, 2.75
    for lim, sub, add in ((1, 0, 0), (2, 1.5, .75), (2.5, 2.25, .9375)):
        if x < lim / d:
            x -= sub / d; return n * x * x + add
    x -= 2.625 / d; return n * x * x + .984375


def go(t, at, d, e=out): return e((t - at) / d)
def mix(a, b, p): return a + (b - a) * p
def kf(t, K):
    """키프레임: kf(t, [(시각, 값), (시각, 값, 이징), …])"""
    if t <= K[0][0]: return K[0][1]
    for p, q in zip(K, K[1:]):
        if t < q[0]: return mix(p[1], q[1], (q[2] if len(q) > 2 else io)((t - p[0]) / (q[0] - p[0])))
    return K[-1][1]
def stag(t, at, i, gap=.07, d=.28, e=out): return go(t, at + i * gap, d, e)
def shake(t, at, d=.35, a=14):
    u = t - at; return 0 if u < 0 or u > d else math.sin(u * 70) * a * (1 - u / d)
def typ(s, t, at, cps=14): return s[:max(0, int((t - at) * cps + 1e-6))]


def ken(im, W, H, p, s0=1.0, s1=1.08, f0=(.5, .5), f1=None):
    """켄 번스·슬로 드리프트: 사진을 W×H 로. s=확대, f=초점(0~1). 소수점 자리까지 잘라 떨림이 없다"""
    p = _c(p); f1 = f1 or f0; s = mix(s0, s1, p); r = max(W / im.width, H / im.height) * s
    w, h = W / r, H / r
    x = _c(mix(f0[0], f1[0], p)) * (im.width - w); y = _c(mix(f0[1], f1[1], p)) * (im.height - h)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))


_V = {}
def vig(im, a=.35):
    """비네팅"""
    k = (im.size, a)
    if k not in _V:
        W, H = im.size; m = Image.new('L', (54, 96)); px = m.load()
        for y in range(96):
            for x in range(54):
                q = math.hypot((x / 53 - .5) * W, (y / 95 - .47) * H) / H
                px[x, y] = int(255 * a * _c((q - .28) / .4))
        _V[k] = m.resize((W, H), Image.BICUBIC)
    im = im.copy(); im.paste((0, 0, 0), (0, 0), _V[k]); return im
