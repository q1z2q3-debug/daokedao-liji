# -*- coding: utf-8 -*-
"""图一·故事图 补绘 精修批（课 47/48/54/55/56/57）。760×400 纸墨白描。"""
import os

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
INK, OCH, BR, LG, LINE, PAPER = "#25211D", "#994433", "#7C6D5C", "#9A9186", "#DDD6C9", "#F7F4EE"
F = 'font-family="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"'


def t(x, y, s, size=8.4, fill=INK, anchor="middle", sp=0.5):
    return ('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" letter-spacing="%s" %s>%s</text>'
            % (x, y, size, fill, anchor, sp, F, s))


def vs(x, y, s, size=7.6, fill=LG, gap=13):
    o = []
    for i, c in enumerate(s):
        o.append(t(x, y + i * gap, c, size, fill))
    return "".join(o)


def ln(x1, y1, x2, y2, dash=None, w=0.8, stroke=LINE):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, stroke, w, d)


def rc(x, y, w, h, fill="none", stroke=INK, sw=0.8, rx=0, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>'
            % (x, y, w, h, rx, fill, stroke, sw, d))


def p(d, fill="none", stroke=INK, sw=0.9, dash=None, cap="round"):
    da = ' stroke-dasharray="%s"' % dash if dash else ""
    return ('<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linecap="%s" stroke-linejoin="round"%s/>'
            % (d, fill, stroke, sw, cap, da))


def dot(x, y, r=2, fill=INK, op=1):
    o = ' opacity="%s"' % op if op != 1 else ""
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"%s/>' % (x, y, r, fill, o)


def ring(x, y, r=6, sw=0.8, stroke=BR):
    return '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, stroke, sw)


def hatch(x, y, w, n=7, h=5, stroke=LINE, sw=0.4):
    o = []
    for i in range(n):
        xx = x + w * i / max(1, n - 1)
        o.append(ln(xx, y, xx - h * 0.7, y + h, None, sw, stroke))
    return "".join(o)


def shade(x1, x2, y, n=26, sw=0.35):
    o = []
    for i in range(n):
        xx = x1 + (x2 - x1) * i / max(1, n - 1)
        o.append(ln(xx, y, xx, y + 3.5, None, sw, LINE))
    return "".join(o)


# ============ 家具 ============
def table(x1, x2, y=272, th=9, h=44):
    o = [rc(x1, y, x2 - x1, th, PAPER, BR, 1.1),
         ln(x1 + 5, y + th, x2 - 5, y + th, None, 0.45, LINE),
         p("M%s,%s L%s,%s" % (x1 + 30, y + th, x1 + 22, y + th + h), stroke=BR, sw=1.0),
         p("M%s,%s L%s,%s" % (x2 - 30, y + th, x2 - 22, y + th + h), stroke=BR, sw=1.0),
         shade(x1 + 40, x2 - 40, y + th + h + 1, 34)]
    return "".join(o)


def mat(x, y, w=180, h=22):
    o = [rc(x - w / 2, y - h, w, h, PAPER, BR, 0.9),
         ln(x - w / 2, y - h + 3, x + w / 2, y - h + 3, None, 0.4, LINE),
         ln(x - 2, y - h, x - 2, y, None, 0.45, OCH)]
    for i in range(1, 7):
        xx = x - w / 2 + i * w / 7
        o.append(ln(xx, y - h + 4, xx, y - 2, None, 0.3, LINE))
    return "".join(o)


def door(x, y, w=170, h=190, open_=False, limit=True):
    o = [p("M%s,%s L%s,%s L%s,%s L%s,%s" % (x - w / 2, y, x - w / 2, y - h, x + w / 2, y - h, x + w / 2, y), stroke=INK, sw=1.4),
         p("M%s,%s L%s,%s" % (x, y - h, x, y), stroke=BR, sw=0.9)]
    # 门簪＋铺首
    o += [ln(x - 26, y - h * 0.60, x - 26, y - h * 0.47, None, 0.9, BR),
          dot(x - 26, y - h * 0.535, 2.6, "none").replace("/>", ' stroke="%s" stroke-width="0.8"/>' % OCH),
          ring(x - 26, y - h * 0.535, 4.6, 0.6)]
    # 门枢
    o += [ln(x - w / 2 - 4, y - h * 0.5, x - w / 2, y - h * 0.5, None, 1.0, BR),
          ln(x + w / 2, y - h * 0.5, x + w / 2 + 4, y - h * 0.5, None, 1.0, BR)]
    if limit:
        o += [rc(x - w / 2 - 16, y, w + 32, 10, PAPER, INK, 1.1),
              ln(x - w / 2 - 16, y + 4, x + w / 2 + 16, y + 4, None, 0.4, LINE),
              hatch(x - w / 2 - 14, y + 10, w + 28, 12, 4)]
    return "".join(o)


def wall(x1, x2, y, h=120):
    return (ln(x1, y, x1, y - h, None, 1.0, BR) + ln(x2, y, x2, y - h, None, 1.0, BR)
            + ln(x1, y - h, x2, y - h, None, 0.9, BR)
            + hatch(x1 + 6, y - h + 4, x2 - x1 - 12, 10, 4))


def steps(x, y, w=170, n=3):
    o = []
    for i in range(n):
        o.append(ln(x - w / 2 + i * 8, y - i * 10, x + w / 2 - i * 8, y - i * 10, None, 1.0, BR))
        o.append(ln(x - w / 2 + i * 8, y - i * 10, x - w / 2 + i * 8, y - i * 10 - 10, None, 0.6, BR))
        o.append(ln(x + w / 2 - i * 8, y - i * 10, x + w / 2 - i * 8, y - i * 10 - 10, None, 0.6, BR))
    return "".join(o)


def shelf(x, y, w=180, h=146):
    o = [rc(x - w / 2, y - h, w, h, "none", BR, 1.1),
         ln(x - w / 2, y - h / 2, x + w / 2, y - h / 2, None, 1.0, BR),
         ln(x - w / 2 + 12, y - h, x - w / 2 + 12, y, None, 0.5, LINK) if False else "",
         hatch(x - w / 2 + 8, y - h + 6, w - 16, 4)]
    return "".join(o)


# ============ 器 ============
def dou(x, y, s=1.0, empty=False, lid=False):
    w = 30 * s
    o = p("M%s,%s Q%s,%s %s,%s L%s,%s Q%s,%s %s,%s Z" % (
        x - w / 2, y - 12 * s, x, y - 4 * s, x + w / 2, y - 12 * s,
        x + w / 2 - 5 * s, y, x, y - 2.5 * s, x - w / 2 + 5 * s, y), PAPER, INK, 1.0)
    o += ln(x - w / 2, y - 12 * s, x + w / 2, y - 12 * s, None, 1.0, INK)   # 口沿
    o += p("M%s,%s L%s,%s" % (x - 2.4 * s, y, x - 4 * s, y + 12 * s), stroke=INK, sw=1.0)
    o += p("M%s,%s L%s,%s" % (x + 2.4 * s, y, x + 4 * s, y + 12 * s), stroke=INK, sw=1.0)
    o += p("M%s,%s Q%s,%s %s,%s" % (x - 9 * s, y + 12 * s, x, y + 14.5 * s, x + 9 * s, y + 12 * s), stroke=INK, sw=1.0)
    o += ln(x - w / 2 + 2 * s, y - 6 * s, x + w / 2 - 2 * s, y - 6 * s, None, 0.35, LINE)
    if empty:
        o += dot(x, y - 9 * s, 1.6, "none").replace("/>", ' stroke="%s" stroke-width="0.6"/>' % OCH)
    else:
        o += dot(x - 3 * s, y - 8 * s, 1.5, INK, 0.35) + dot(x + 3 * s, y - 9 * s, 1.2, INK, 0.3)
    if lid:
        o += p("M%s,%s Q%s,%s %s,%s" % (x - w / 2, y - 12 * s, x, y - 20 * s, x + w / 2, y - 12 * s), stroke=INK, sw=0.9)
        o += dot(x, y - 21 * s, 1.8, "none").replace("/>", ' stroke="%s" stroke-width="0.7"/>' % OCH)
    o += hatch(x - w / 2 + 3, y + 15 * s, w - 6, 7, 3)
    return o


def gui(x, y, s=1.0, grain=0):
    w = 34 * s
    o = p("M%s,%s Q%s,%s %s,%s L%s,%s Q%s,%s %s,%s Z" % (
        x - w / 2, y - 16 * s, x, y - 5 * s, x + w / 2, y - 16 * s,
        x + w / 2 - 6 * s, y, x, y - 3 * s, x - w / 2 + 6 * s, y), PAPER, INK, 1.0)
    o += ln(x - w / 2, y - 16 * s, x + w / 2, y - 16 * s, None, 1.0, INK)
    # 双耳
    for sx in (-1, 1):
        o += p("M%s,%s q%s,%s 0,%s" % (x + sx * (w / 2 - 2 * s), y - 13 * s, sx * 8 * s, 4 * s, 8 * s), stroke=INK, sw=0.9)
    # 圈足
    o += ln(x - 11 * s, y, x - 10 * s, y + 8 * s, None, 0.9, INK)
    o += ln(x + 11 * s, y, x + 10 * s, y + 8 * s, None, 0.9, INK)
    o += ln(x - 10 * s, y + 8 * s, x + 10 * s, y + 8 * s, None, 0.9, INK)
    for i in range(grain):
        o += dot(x - 6 * s + i * 6 * s, y - 9 * s, 1.2, INK, 0.45)
    o += hatch(x - w / 2 + 4, y + 10 * s, w - 8, 7, 3)
    return o


def zu(x, y, s=1.0, meat=True, bone=False):
    w = 64 * s
    o = rc(x - w / 2, y - 7 * s, w, 7 * s, PAPER, INK, 1.0)
    for sx in (-1, 1):
        o += p("M%s,%s L%s,%s" % (x + sx * (w / 2 - 7 * s), y, x + sx * (w / 2 - 3 * s), y + 15 * s), stroke=INK, sw=1.0)
    o += ln(x - w / 2 + 4 * s, y + 4 * s, x + w / 2 - 4 * s, y + 4 * s, None, 0.4, LINE)
    if meat:
        o += p("M%.1f,%.1f q%.1f,%.1f %.1f,0 q%.1f,%.1f %.1f,0 Z" % (
            x - 17 * s, y - 7 * s, 4 * s, -9 * s, 12 * s, 6 * s, 5 * s, 12 * s), OCH, OCH, 0.75)
        o += p("M%s,%s q%s,%s %s,%s" % (x - 12 * s, y - 9 * s, 4 * s, -3 * s, 8 * s, 1 * s), stroke=PAPER, sw=0.5)
    if bone:
        o += p("M%s,%s l%s,0" % (x + 2 * s, y - 11 * s, 14 * s), stroke=INK, sw=1.4)
        o += dot(x + 17 * s, y - 11 * s, 2.0, "none").replace("/>", ' stroke="%s" stroke-width="0.9"/>' % INK)
        o += dot(x + 1 * s, y - 11 * s, 2.0, "none").replace("/>", ' stroke="%s" stroke-width="0.9"/>' % INK)
    o += hatch(x - w / 2 + 6, y + 16 * s, w - 12, 7, 3)
    return o


def jue(x, y, s=1.0, full=False, tipped=False):
    w = 22 * s
    if tipped:
        return (p("M%s,%s l%s,%s l%s,0" % (x - 11 * s, y, 4 * s, -7 * s, 20 * s), stroke=INK, sw=1.0)
                + p("M%s,%s l%s,%s" % (x - 7 * s, y, 2 * s, -7 * s, 2 * s), stroke=INK, sw=0.8)
                + ln(x - 6 * s, y - 1 * s, x + 8 * s, y - 6 * s, None, 0.5, LG)
                + ln(x + 2 * s, y - 1 * s, x + 2 * s, y - 6 * s, None, 0.8, INK))
    o = p("M%s,%s L%s,%s L%s,%s Q%s,%s %s,%s Z" % (
        x - w / 2, y - 15 * s, x + w / 2, y - 15 * s, x + w / 2 + 7 * s, y - 20 * s,
        x + w / 2 - 1 * s, y - 6 * s, x - w / 2 + 3 * s, y), PAPER, INK, 1.0)
    o += ln(x - w / 2, y - 15 * s, x + w / 2, y - 15 * s, None, 0.9, INK)
    for sx in (-1, 1):
        o += ln(x + sx * 5 * s, y, x + sx * 7 * s, y + 7 * s, None, 0.8, INK)
    if full:
        o += ln(x - w / 2 + 2 * s, y - 12 * s, x + w / 2 - 2 * s, y - 12 * s, None, 0.7, OCH)
    return o


def yu(x, y, s=1.0, water=False, cloth=False):
    w = 36 * s
    o = p("M%s,%s Q%s,%s %s,%s" % (x - w / 2, y - 12 * s, x, y + 3 * s, x + w / 2, y - 12 * s), PAPER, INK, 1.0)
    o += p("M%s,%s L%s,%s" % (x - w / 2, y - 12 * s, x - w / 2 - 3 * s, y - 15 * s), stroke=INK, sw=0.8)
    o += p("M%s,%s L%s,%s" % (x + w / 2, y - 12 * s, x + w / 2 + 3 * s, y - 15 * s), stroke=INK, sw=0.8)
    o += ln(x - w / 2, y - 12 * s, x + w / 2, y - 12 * s, None, 1.0, INK)
    if water:
        o += p("M%s,%s q%s,0 %s,0" % (x - 8 * s, y - 6 * s, 8 * s, 16 * s), stroke=LG, sw=0.7)
        o += p("M%s,%s q%s,0 %s,0" % (x - 4 * s, y - 3 * s, 4 * s, 8 * s), stroke=LG, sw=0.5)
    if cloth:
        o += p("M%s,%s q%s,%s %s,0 q%s,%s %s,0 Z" % (
            x - w / 2, y - 12 * s, 6 * s, -7 * s, 13 * s, 7 * s, 7 * s, 14 * s, 0), PAPER, LG, 0.8)
        o += hatch(x - w / 2 + 16 * s, y - 19 * s, 12 * s, 5, 3)
    o += hatch(x - w / 2 + 4, y + 5 * s, w - 8, 7, 3)
    return o


def slips(x, y, n=4, w=9, gap=4, tie=True):
    o = []
    for i in range(n):
        xx = x - (n * (w + gap) - gap) / 2 + i * (w + gap)
        o.append(rc(xx, y - 20, w, 20, PAPER, INK, 0.75))
        o.append(ln(xx + 2, y - 14, xx + w - 2, y - 14, None, 0.4, LG))
        o.append(ln(xx + 2, y - 9, xx + w - 2, y - 9, None, 0.3, LINE))
    if tie:
        o.append(ln(x - (n * (w + gap) - gap) / 2 - 3, y - 15, x + (n * (w + gap) - gap) / 2 + 3, y - 15, None, 0.8, OCH))
        o.append(ln(x - (n * (w + gap) - gap) / 2 - 3, y - 6, x + (n * (w + gap) - gap) / 2 + 3, y - 6, None, 0.5, BR))
    o.append(hatch(x - (n * (w + gap)) / 2, y + 2, n * (w + gap), 9, 4))
    return "".join(o)


def board(x, y, mark="|", s=1.0, struck=False):
    o = [rc(x - 9 * s, y - 30 * s, 18 * s, 30 * s, PAPER, INK, 1.0)]
    o.append(ln(x - 9 * s, y - 30 * s, x - 11 * s, y - 34 * s, None, 0.7, BR))
    if mark == "||":
        o += [ln(x - 4.5 * s, y - 21 * s, x + 4.5 * s, y - 21 * s, None, 0.7, INK),
              ln(x - 4.5 * s, y - 15 * s, x + 4.5 * s, y - 15 * s, None, 0.7, INK)]
    elif mark == "|":
        o.append(ln(x, y - 22 * s, x, y - 10 * s, None, 0.7, INK))
    elif mark == "@":
        o.append(ring(x, y - 17 * s, 4 * s, 0.7, INK))
        o.append(ln(x, y - 17 * s, x, y - 12 * s, None, 0.5, INK))
    if struck:
        o.append(ln(x - 13 * s, y - 24 * s, x + 13 * s, y - 10 * s, None, 1.6, OCH))
        o.append(ln(x - 13 * s, y - 24 * s, x + 13 * s, y - 24 * s, None, 0.5, OCH, ) if False else "")
    o.append(hatch(x - 9 * s, y + 2, 18 * s, 5, 8))
    return "".join(o)


def ju(x, y, s=1.0):
    o = []
    for sx in (-1, 1):
        xx = x + sx * 13 * s
        o.append(p("M%.1f,%.1f L%.1f,%.1f Q%.1f,%.1f %.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (
            xx - 11 * s, y, xx - 11 * s, y - 5 * s, xx - 7 * s, y - 12 * s, xx + 2 * s, y - 9 * s,
            xx + 11 * s, y - 4 * s, xx + 11 * s, y), PAPER, INK, 1.0))
        o.append(hatch(xx - 9 * s, y + 1.5, 18 * s, 5, 4))
    return "".join(o)


def zhang(x, y, h=110, lean=16):
    o = [p("M%s,%s Q%s,%s %s,%s" % (x - lean, y, x - lean / 2, y - h * 0.6, x + 5, y - h), stroke=BR, sw=1.8),
         dot(x + 5, y - h, 3.0, "none").replace("/>", ' stroke="%s" stroke-width="1.0"/>' % OCH),
         ln(x - lean + 4, y - 4, x - lean + 24, y - 2, None, 0.5, LINE)]
    return "".join(o)


def guan(x, y, h=30):
    o = [ln(x, y, x, y - h, None, 0.9, INK), ln(x - 12, y, x + 12, y, None, 0.9, INK)]
    o += [p("M%s,%s l5,-8 l30,0 l0,8 Z" % (x - 15, y - h), PAPER, INK, 1.0),
          ln(x - 15, y - h, x + 20, y - h, None, 0.5, LINE),
          ln(x - 18, y - h - 2, x - 26, y - h + 12, None, 1.0, OCH),
          ln(x - 16, y - h + 2, x - 23, y - h + 14, None, 0.6, BR)]
    return "".join(o)


def ji(x, y, l=58):
    return (p("M%s,%s L%s,%s" % (x - l / 2, y, x + l / 2, y - 8), stroke=INK, sw=1.4)
            + dot(x + l / 2, y - 8, 2.2, OCH) + dot(x - l / 2, y, 1.4, INK))


def bo(x, y, s=1.0):
    return (p("M%s,%s q%s,%s %s,%s q%s,%s %s,%s Z" % (
        x - 20 * s, y, 4 * s, -14 * s, 20 * s, -14 * s, 4 * s, 8 * s, 20 * s, 14 * s), PAPER, BR, 1.0)
        + ln(x - 6 * s, y - 13 * s, x - 6 * s, y - 1 * s, None, 0.4, LINE)
        + ln(x + 6 * s, y - 13 * s, x + 6 * s, y - 1 * s, None, 0.4, LINE))


def kuai(x, y, s=1.0):
    return (rc(x - 17 * s, y - 13 * s, 34 * s, 13 * s, PAPER, BR, 0.9)
            + ln(x - 17 * s, y - 9 * s, x + 17 * s, y - 9 * s, None, 0.4, LINE)
            + ln(x - 17 * s, y - 13 * s, x - 21 * s, y - 18 * s, None, 0.7, BR)
            + ln(x + 17 * s, y - 13 * s, x + 21 * s, y - 18 * s, None, 0.7, BR))


def sealclay(x, y, s=1.0):
    return (rc(x - 7 * s, y - 6 * s, 14 * s, 6 * s, PAPER, OCH, 0.9, 3)
            + ln(x - 3 * s, y - 3.6 * s, x + 3 * s, y - 3.6 * s, None, 0.4, OCH))


def spool(x, y, s=1.0):
    o = [ring(x, y - 10 * s, 9 * s, 0.9, BR), ring(x, y - 10 * s, 4 * s, 0.6, BR)]
    for a in (-40, -15, 20, 45):
        o.append(p("M%s,%s l%s,%s" % (x - 9 * s, y - 10 * s, 18 * s, 0), stroke=BR, sw=0.35))
    o += [p("M%s,%s q%s,%s %s,%s" % (x + 9 * s, y - 12 * s, 14 * s, 2 * s, 10 * s, 8 * s), stroke=OCH, sw=0.9),
          ln(x, y - 19 * s, x, y - 1, None, 0.4, LINE)]
    return "".join(o)


def comb(x, y, w=30, h=20):
    o = [rc(x - w / 2, y - h, w, h * 0.55, PAPER, INK, 0.9)]
    for i in range(9):
        xx = x - w / 2 + 3 + i * (w - 6) / 8
        o.append(ln(xx, y - h * 0.45, xx, y, None, 0.5, INK))
    return "".join(o)


def base(title, sub, concl, note, inset=""):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">',
         rc(0.5, 0.5, 759, 399, PAPER, BR, 0.9),
         rc(14, 14, 732, 372, "none", LINE, 0.6),
         t(380, 44, title, 13.8)]
    lines = [sub] if len(sub) <= 16 else [sub[:16], sub[16:32]]
    for i, L in enumerate(lines):
        o.append(t(380, 66 + i * 15, L, 8.4, LG))
    if inset:
        o.append(vs(714, 120, inset, 7.4, BR, 15))
    o.append(ln(250, 372, 510, 372, None, 0.5, LINE))
    o.append(t(380, 356, concl, 8.6, INK))
    if note:
        o.append(t(380, 92, note, 7.0, LG))
    return o


def save(no, o):
    open(os.path.join(OUT, "lj%03da-tu1.html" % no), "w", encoding="utf-8").write("\n".join(x for x in o if x) + "\n</svg>")


# ---------------- 47 ----------------
o = base("外言不入于梱", "外言不入，内言不出；一门之限，两不相越。", "物止门限，言止其分", "", "内外")
o += [door(330, 318, 180, 196), steps(330, 328, 150, 2)]
o += [ln(120, 318, 560, 318, None, 0.9, BR)]
o += [t(330, 336, "梱（门限）", 7.0, LG)]
# 门外：简牍＋封泥
o += [slips(614, 300, 4, 9, 5), sealclay(614, 306, 1.0)]
o += [t(614, 330, "外：简牍 · 封泥", 6.8, LG)]
# 门内：织筘＋线
o += [comb(118, 300, 34, 22), spool(178, 306, 0.85)]
o += [t(146, 330, "内：织筘 · 线", 6.8, LG)]
o += [ln(240, 240, 240, 318, None, 0.4, LINE, ) if False else ""]
save(47, o)

# ---------------- 48 ----------------
o = base("女子许嫁缨", "许嫁则系缨；门有阶，席有器，其位定矣。", "缨者，系之始也", "", "许嫁")
o += [ln(64, 318, 64, 196, None, 1.6, BR), ln(64, 196, 96, 196, None, 1.0, BR), ln(60, 318, 720, 318, None, 0.9, BR)]
o += [door(180, 318, 150, 170), steps(560, 318, 190, 3)]
o += [mat(560, 310, 170, 20), dou(520, 292, 0.95, lid=True), dou(620, 292, 0.95)]
o += [t(560, 336, "席：两豆，一有盖", 6.8, LG)]
# 缨：门上五色丝
for i, c in enumerate([OCH, BR, LG]):
    o += [p("M%s,%s q6,10 0,22" % (172 + i * 3, 200 + i * 6), stroke=c, sw=1.1)]
o += [t(180, 176, "缨", 7.0, LG)]
o += [ln(180, 318, 180, 240, None, 0.4, LINE) if False else ""]
save(48, o)

# ---------------- 54 ----------------
o = base("贫者不以货财为礼", "豆中一穗，杖与屦在侧；礼所有，不在货。", "礼许其俭，不责其无", "", "礼俭")
o += [wall(80, 680, 318, 96)]
o += [table(150, 640, 274)]
o += [dou(300, 264, 1.15, empty=False, lid=False)]
o += [p("M%s,%s q%s,%s %s,%s" % (300, 250, 3, -14, 8, -20), stroke=OCH, sw=1.0)]
for i in range(3):
    o += [ln(302 + i * 3, 240 - i * 3, 306 + i * 3, 250 - i * 3, None, 0.7, OCH)]
o += [t(300, 322, "豆：一把穗", 6.8, LG)]
o += [ln(486, 274, 502, 168, None, 1.8, BR), ln(502, 168, 510, 110, "3 4", 0.6, LG),
       ju(500, 276)]
o += [t(500, 322, "杖 · 屦", 6.8, LG)]
o += [dot(430, 266, 1.6, INK, 0.3), dot(446, 268, 1.4, INK, 0.25)]
save(54, o)

# ---------------- 55 ----------------
o = base("名子者不以国", "五牍并列，四牍见划；一名独存，不敢以国。", "名不以国：避其所尊", "", "命名义")
o += [wall(90, 670, 320, 80)]
o += [table(130, 640, 276)]
xs = [190, 290, 390, 490, 590]
ms = ["||", "@", "|", "||", ""]
for i, (x, m) in enumerate(zip(xs, ms)):
    o += [board(x, 276, m, 1.25, struck=(i < 4))]
o += [t(390, 330, "前四牍各加赭划，末牍不划", 6.9, LG)]
save(55, o)

# ---------------- 56 ----------------
o = base("男女异长", "冠在左架，笄在右架；素帛居间，不相杂。", "男女异长：器各有位", "", "异长")
o += [wall(70, 690, 322, 70)]
o += [ln(150, 322, 150, 190, None, 1.6, BR), ln(330, 322, 330, 190, None, 1.6, BR),
       ln(146, 250, 334, 250, None, 1.2, BR), ln(146, 190, 334, 190, None, 1.0, BR),
       ln(450, 322, 450, 190, None, 1.6, BR), ln(630, 322, 630, 190, None, 1.6, BR),
       ln(446, 250, 634, 250, None, 1.2, BR), ln(446, 190, 634, 190, None, 1.0, BR)]
o += [guan(240, 250, 28), ji(240, 316, 66), bo(240, 306, 0.8)]
o += [t(240, 340, "冠 · 笄 · 素帛", 6.9, LG)]
o += [board(505, 316, "||", 1.15), board(575, 316, "|", 1.15)]
o += [t(540, 340, "两牍：名与字", 6.9, LG)]
o += [ln(390, 200, 390, 322, "4 3", 0.5, LINE)]
save(56, o)

# ---------------- 57 ----------------
o = base("凡进食之礼，左殽右胾", "俎在左，豆在右；簋与羹器夹之，位即礼。", "陈器有位，位即礼", "", "陈器")
o += [wall(70, 690, 320, 84)]
o += [table(120, 650, 272)]
o += [zu(210, 272, 0.95, meat=True, bone=True)]
o += [dou(360, 272, 1.05)]
o += [gui(470, 272, 1.0, grain=3)]
o += [yu(580, 272, 1.0, water=True)]
o += [ln(290, 288, 290, 300, None, 0.4, LINE), ln(415, 288, 415, 300, None, 0.4, LINE)]
o += [t(210, 330, "左：俎（殽）", 6.9, LG), t(360, 330, "右：豆（胾）", 6.9, LG), t(525, 330, "簋 · 羹", 6.9, LG)]
save(57, o)
print("ok")
