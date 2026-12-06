# -*- coding: utf-8 -*-
"""图一·故事图 补绘 第 01 批（课 47–70，24 幅）。760×400 纸墨白描，赭不过三处。"""
import os, math

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
INK, OCH, BR, LG, LINE, PAPER = "#25211D", "#994433", "#7C6D5C", "#9A9186", "#DCD5C8", "#F7F4EE"
F = 'font-family="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"'

def t(x, y, s, size=8.4, fill=INK, anchor="middle", op=1):
    o = ' opacity="%s"' % op if op != 1 else ""
    return '<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s"%s %s>%s</text>' % (x, y, size, fill, anchor, o, F, s)

def ln(x1, y1, x2, y2, dash=None, w=0.8, stroke=LINE):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, stroke, w, d)

def rc(x, y, w, h, fill="none", stroke=INK, sw=0.8, rx=0, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, rx, fill, stroke, sw, d)

def pth(d, fill="none", stroke=INK, sw=0.9, dash=None):
    da = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<path d="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (d, fill, stroke, sw, da)

def dot(x, y, r=2, fill=INK, op=1):
    o = ' opacity="%s"' % op if op != 1 else ""
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"%s/>' % (x, y, r, fill, o)

def head(title, sub):
    return ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">',
            rc(0.5, 0.5, 759, 399, PAPER, BR, 0.8),
            t(380, 40, title, 13.5)]
    # sub 由 tail 统一补两行

def sublines(sub):
    sub = sub.strip()
    if len(sub) <= 15:
        return [sub]
    return [sub[:15], sub[15:30]]

def tail(b, title, sub, concl, note=""):
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">',
         rc(0.5, 0.5, 759, 399, PAPER, BR, 0.8),
         t(380, 40, title, 13.5)] + list(b)
    for k, line in enumerate(sublines(sub)):
        s.append(t(380, 62 + k * 15, line, 8.4, LG))
    if note:
        s.append(t(380, 364, note, 7.2, LG))
    s.append(t(380, 385, concl, 8.2, INK))
    s.append("</svg>")
    return "\n".join(s)

def save(k, txt):
    open(os.path.join(OUT, k + ".html"), "w", encoding="utf-8").write(txt)

# ---------- 布景 ----------
def ground(y=318, x1=40, x2=720, w=0.9):
    return ln(x1, y, x2, y, None, w, BR)

def table(x1=110, y=262, x2=650, h=10, legs=True):
    out = [rc(x1, y, x2 - x1, h, PAPER, BR, 1.0)]
    if legs:
        out.append(ln(x1 + 26, y + h, x1 + 20, y + h + 42, None, 1.0, BR))
        out.append(ln(x2 - 26, y + h, x2 - 20, y + h + 42, None, 1.0, BR))
    return "".join(out)

def mat(x, y, w=150, h=20):
    out = [rc(x - w / 2, y - h, w, h, PAPER, BR, 0.8)]
    for i in range(1, 6):
        xx = x - w / 2 + i * w / 6
        out.append(ln(xx, y - h + 2, xx, y - 3, None, 0.35, LINE))
    return "".join(out)

def door(x, y, w=130, h=150, limit=True):
    out = [rc(x - w / 2, y - h, w, h, "none", INK, 1.1),
           ln(x, y - h, x, y, None, 0.7, BR),
           ln(x - 8, y - h * 0.66, x - 8, y - h * 0.44, None, 0.9, BR),
           dot(x - 8, y - h * 0.55, 2.3, "none").replace("/>", ' stroke="%s" stroke-width="0.9"/>' % OCH)]
    if limit:
        out.append(rc(x - w / 2 - 10, y, w + 20, 8, PAPER, INK, 1.0))
    return "".join(out)

def steps(x, y, w=140, n=3, up=True):
    out = []
    for i in range(n):
        out.append(ln(x - w / 2 + i * 7, y - i * 9, x + w / 2 - i * 7, y - i * 9, None, 1.0, BR))
    return "".join(out)

def tree(x, y, h=120):
    out = [ln(x, y, x, y - h * 0.6, None, 1.6, BR),
           ln(x, y - h * 0.42, x - 16, y - h * 0.58, None, 0.7, BR),
           ln(x, y - h * 0.5, x + 16, y - h * 0.64, None, 0.7, BR)]
    for dx, dy, r in [(-16, -0.62, 15), (14, -0.66, 16), (0, -0.82, 17), (-14, -0.86, 12), (16, -0.9, 11)]:
        out.append(dot(x + dx, y + h * dy, r, "none").replace("/>", ' stroke="%s" stroke-width="0.8"/>' % BR))
    return "".join(out)

# ---------- 器 ----------
def dou(x, y, s=1.0, fill=PAPER, grain=False):
    w = 24 * s
    out = (pth("M%s,%s Q%s,%s %s,%s L%s,%s Q%s,%s %s,%s Z" % (
        x - w / 2, y - 11 * s, x, y - 4 * s, x + w / 2, y - 11 * s,
        x + w / 2 - 4 * s, y, x, y - 2 * s, x - w / 2 + 4 * s, y), fill, INK, 0.9)
        + ln(x, y, x, y + 11 * s, None, 0.9, INK)
        + pth("M%s,%s Q%s,%s %s,%s" % (x - 8 * s, y + 11 * s, x, y + 14 * s, x + 8 * s, y + 11 * s), stroke=INK, sw=0.9))
    if grain:
        out += dot(x, y - 8 * s, 2.0, "none").replace("/>", ' stroke="%s" stroke-width="0.7"/>' % OCH)
        out += ln(x - 1, y - 8 * s, x - 1, y - 14 * s, None, 0.9, OCH)
    return out

def gui(x, y, s=1.0, hollow=False):
    w = 32 * s
    out = pth("M%s,%s Q%s,%s %s,%s L%s,%s Q%s,%s %s,%s Z" % (
        x - w / 2, y - 15 * s, x, y - 5 * s, x + w / 2, y - 15 * s,
        x + w / 2 - 5 * s, y, x, y - 3 * s, x - w / 2 + 5 * s, y), PAPER, INK, 0.9)
    out += ln(x - 5 * s, y, x - 7 * s, y + 7 * s, None, 0.9, INK)
    out += ln(x + 5 * s, y, x + 7 * s, y + 7 * s, None, 0.9, INK)
    out += ln(x - w / 2 + 2 * s, y - 12 * s, x + w / 2 - 2 * s, y - 12 * s, None, 0.5, LINE)
    return out

def zu(x, y, s=1.0, meat=True, bite=False):
    w = 58 * s
    out = rc(x - w / 2, y - 7 * s, w, 7 * s, PAPER, INK, 0.9)
    out += ln(x - w / 2 + 5 * s, y, x - w / 2 + 2 * s, y + 13 * s, None, 0.9, INK)
    out += ln(x + w / 2 - 5 * s, y, x + w / 2 - 2 * s, y + 13 * s, None, 0.9, INK)
    if meat:
        out += pth("M%s,%s q%s,%s %s,0 q%s,%s %s,0 Z" % (
            x - 15 * s, y - 7 * s, 5 * s, -8 * s, 13 * s, 5 * s, 8 * s, 15 * s), OCH, OCH, 0.7)
        if bite:
            out += pth("M%s,%s q%s,%s %s,0" % (x + 4 * s, y - 12 * s, 3 * s, -3 * s, 6 * s), stroke=PAPER, sw=1.6)
    return out

def jue(x, y, s=1.0, full=False, tipped=False):
    w = 20 * s
    if tipped:
        return (rc(x - 10 * s, y - 8 * s, 22 * s, 8 * s, PAPER, INK, 0.9, 3)
                + ln(x - 6 * s, y - 1 * s, x + 6 * s, y - 1 * s, None, 0.4, LG))
    out = pth("M%s,%s L%s,%s L%s,%s Q%s,%s %s,%s Z" % (
        x - w / 2, y - 14 * s, x + w / 2, y - 14 * s, x + w / 2 + 6 * s, y - 18 * s,
        x + w / 2, y - 7 * s, x - w / 2 + 3 * s, y), PAPER, INK, 0.9)
    out += ln(x - 5 * s, y, x - 7 * s, y + 6 * s, None, 0.8, INK)
    out += ln(x + 5 * s, y, x + 7 * s, y + 6 * s, None, 0.8, INK)
    if full:
        out += ln(x - w / 2 + 2 * s, y - 11 * s, x + w / 2 - 2 * s, y - 11 * s, None, 0.6, OCH)
    return out

def hu(x, y, s=1.0, cap=True):
    out = rc(x - 11 * s, y - 26 * s, 22 * s, 26 * s, PAPER, INK, 0.9, 5)
    if cap:
        out += ln(x - 11 * s, y - 28 * s, x + 11 * s, y - 28 * s, None, 1.4, OCH)
    return out

def yu(x, y, s=1.0, water=False, cloth=False):
    w = 32 * s
    out = pth("M%s,%s Q%s,%s %s,%s" % (x - w / 2, y - 11 * s, x, y + 3 * s, x + w / 2, y - 11 * s), PAPER, INK, 0.9)
    out += ln(x - w / 2, y - 11 * s, x + w / 2, y - 11 * s, None, 0.9, INK)
    if water:
        out += pth("M%s,%s q%s,0 %s,0" % (x - 6 * s, y - 6 * s, 5 * s, 12 * s), stroke=LINE, sw=0.6)
    if cloth:
        out += pth("M%s,%s q%s,%s %s,0 q%s,%s %s,0 Z" % (
            x - w / 2, y - 11 * s, 5 * s, -6 * s, 12 * s, 6 * s, 6 * s, 12 * s), PAPER, LG, 0.7)
    return out

def slips(x, y, n=4, w=8, gap=3, band=True):
    out = []
    for i in range(n):
        xx = x - (n * (w + gap)) / 2 + i * (w + gap)
        out.append(rc(xx, y - 16, w, 16, PAPER, INK, 0.7))
        out.append(ln(xx + 2, y - 11, xx + w - 2, y - 11, None, 0.4, LG))
    if band:
        out.append(ln(x - (n * (w + gap)) / 2 - 2, y - 12, x + (n * (w + gap)) / 2 + 2, y - 12, None, 0.6, OCH))
    return "".join(out)

def board(x, y, mark="|", s=1.0, struck=False):
    out = [rc(x - 8 * s, y - 25 * s, 16 * s, 25 * s, PAPER, INK, 0.9)]
    if mark == "||":
        out += ln(x - 4 * s, y - 16 * s, x + 4 * s, y - 16 * s, None, 0.7, INK)
        out += ln(x - 4 * s, y - 11 * s, x + 4 * s, y - 11 * s, None, 0.7, INK)
    elif mark == "|":
        out += ln(x, y - 17 * s, x, y - 8 * s, None, 0.7, INK)
    elif mark == "@":
        out += dot(x, y - 12 * s, 3.2 * s, "none").replace("/>", ' stroke="%s" stroke-width="0.7"/>' % INK)
    if struck:
        out += ln(x - 12 * s, y - 18 * s, x + 12 * s, y - 8 * s, None, 1.2, OCH)
    return "".join(out)

def ju(x, y, s=1.0):
    out = []
    for i in (-1, 1):
        xx = x + i * 10 * s
        out.append(pth("M%s,%s q0,%s %s,%s q%s,%s %s,%s Z" % (
            xx - 8 * s, y - 3 * s, -6 * s, 8 * s, -5 * s, 7 * s, 2 * s, -1, 7 * s), PAPER, INK, 0.8))
    return "".join(out)

def zhang(x, y, h=100, lean=10):
    return ln(x - lean, y, x + 6, y - h, None, 1.4, BR) + dot(x + 6, y - h, 1.8, OCH)

def guan(x, y, h=30):
    out = [ln(x, y, x, y - h, None, 0.8, INK), ln(x - 10, y, x + 10, y, None, 0.8, INK)]
    out += [pth("M%s,%s l4,-7 l28,0 l0,7 Z" % (x - 14, y - h), PAPER, INK, 0.9),
            ln(x - 16, y - h - 1, x - 24, y - h + 9, None, 0.8, OCH)]
    return "".join(out)

def ji(x, y, l=52):
    return ln(x - l / 2, y, x + l / 2, y - 7, None, 1.2, INK) + dot(x + l / 2, y - 7, 2.0, OCH)

def bo(x, y, s=1.0):
    return pth("M%s,%s q%s,%s %s,%s q%s,%s %s,%s Z" % (
        x - 18 * s, y, 3 * s, -12 * s, 18 * s, -12 * s, 3 * s, 7 * s, 18 * s, 12 * s), PAPER, BR, 0.9)

def bi(x, y, s=1.0, stick=True):
    """匕（勺）"""
    out = pth("M%s,%s q%s,%s %s,0 q%s,%s %s,0 Z" % (x - 9 * s, y - 4 * s, 4 * s, -8 * s, 9 * s, 4 * s, 9 * s, 9 * s), PAPER, INK, 0.9)
    if stick:
        out += ln(x + 8 * s, y - 6 * s, x + 40 * s, y - 14 * s, None, 1.0, OCH)
    return out

def kuang(x, y, w=54, h=26, empty=True):
    out = [rc(x - w / 2, y - h, w, h, PAPER, BR, 0.9)]
    for i in range(1, 4):
        out.append(ln(x - w / 2 + 2, y - h + i * h / 4, x + w / 2 - 2, y - h + i * h / 4, None, 0.3, LINE))
    out.append(ln(x - w / 2, y - h, x - w / 2 - 5, y - h - 6, None, 0.7, BR))
    out.append(ln(x + w / 2, y - h, x + w / 2 + 5, y - h - 6, None, 0.7, BR))
    return "".join(out)

def kuai(x, y, s=1.0):
    """篚／小筐"""
    return rc(x - 16 * s, y - 12 * s, 32 * s, 12 * s, PAPER, BR, 0.8) + ln(x - 16 * s, y - 9 * s, x + 16 * s, y - 9 * s, None, 0.4, LINE)

def meat(x, y, wet=True):
    if wet:
        return (pth("M%s,%s q4,-8 12,0 q6,4 0,7 q-8,4 -12,-2 Z" % (x - 12, y - 8), PAPER, OCH, 0.8)
                + pth("M%s,%s q6,5 12,1" % (x - 10, y - 2), stroke=OCH, sw=0.5))
    return (rc(x - 16, y - 7, 32, 7, PAPER, BR, 0.9)
            + ln(x - 12, y - 4, x + 12, y - 4, None, 0.4, BR)
            + ln(x - 10, y - 6, x + 10, y - 6, None, 0.3, BR))

def fingers(x, y, n=2):
    out = []
    for i in range(n):
        out.append(pth("M%s,%s q8,-5 16,0" % (x, y + i * 4), stroke=OCH, sw=0.9))
    return "".join(out)

def pan(x, y, s=1.0):
    return (pth("M%s,%s Q%s,%s %s,%s" % (x - 26 * s, y - 10 * s, x, y + 2 * s, x + 26 * s, y - 10 * s), PAPER, INK, 0.8)
            + ln(x - 26 * s, y - 10 * s, x + 26 * s, y - 10 * s, None, 0.8, INK))

def zun(x, y, s=1.0):
    out = rc(x - 14 * s, y - 34 * s, 28 * s, 34 * s, PAPER, INK, 0.9, 3)
    out += ln(x + 14 * s, y - 24 * s, x + 20 * s, y - 24 * s, None, 1.4, OCH)   # 鼻
    out += ln(x - 14 * s, y - 36 * s, x + 14 * s, y - 36 * s, None, 1.0, INK)
    return out

def dish(x, y, s=1.0):
    return (pth("M%s,%s Q%s,%s %s,%s" % (x - 18 * s, y - 6 * s, x, y + 2 * s, x + 18 * s, y - 6 * s), PAPER, INK, 0.8)
            + ln(x - 18 * s, y - 6 * s, x + 18 * s, y - 6 * s, None, 0.8, INK))

SPECS = []

def fig(no, title, sub, concl, note=""):
    def deco(fn):
        SPECS.append((no, title, sub, concl, note, fn))
        return fn
    return deco

@fig(47, "外言不入于梱", "外言不入，内言不出：门槛是一道界。", "物止门限，两不相越", "图一 · 门限、简牍、封泥、织筘")
def _(b):
    b.append(ground())
    b.append(door(190, 318, 150, 160))
    b.append(t(190, 336, "门限", 7.2, LG))
    b += [slips(330, 300, n=3, w=9, gap=4), dot(392, 297, 2.6, OCH)]
    b.append(t(360, 322, "外：简牍 · 封泥", 7.0, LG))
    # 内侧：织筘 + 线卷
    b.append(rc(470, 284, 26, 18, PAPER, INK, 0.9))
    for i in range(5):
        b.append(ln(472 + i * 5, 286, 472 + i * 5, 300, None, 0.4, LG))
    b.append(dot(520, 296, 8, "none").replace("/>", ' stroke="%s" stroke-width="0.8"/>' % BR))
    b.append(dot(520, 296, 3, "none").replace("/>", ' stroke="%s" stroke-width="0.6"/>' % BR))
    b.append(t(500, 322, "内：织筘 · 线", 7.0, LG))
    b.append(ln(300, 262, 300, 318, None, 0.5, LINE, ) if False else "")
    b.append(t(380, 350, "门槛两侧各止一堆，都不越过去", 7.4, LG))

@fig(48, "女子许嫁缨", "许嫁则系缨：一门之内，一席独坐。", "缨者，系之始也", "图一 · 院门、空阶、席、五色丝")
def _(b):
    b.append(ground())
    b.append(door(180, 318, 140, 150))
    b.append(steps(520, 318, 180, 3))
    b.append(mat(520, 300, 140, 18))
    b.append(dou(520, 282, 0.9))
    b.append(dou(660, 300, 0.8))
    b.append(ln(180 - 8, 318 - 150 * 0.7, 180 - 8, 318 - 150 * 0.55, None, 0.9, BR))
    for i, c in enumerate([OCH, BR, LG]):
        b.append(pth("M%s,%s q6,%s 0,%s" % (180 - 8, 318 - 150 * 0.68 + i * 3, 8, 20), stroke=c, sw=1.0))
    b.append(t(250, 336, "门上系缨", 7.2, LG))
    b.append(t(380, 350, "席上一器独置，一器在席外", 7.4, LG))

@fig(54, "贫者不以货财为礼", "豆中一穗，杖与屦：礼不在货。", "礼许其俭，不责其无", "图一 · 案、豆、谷穗、杖、屦")
def _(b):
    b.append(ground()); b.append(table(120, 268, 620))
    b.append(dou(280, 258, 1.05, grain=True))
    b.append(t(280, 320, "空豆 · 一穗", 7.0, LG))
    b.append(zhang(470, 268, 104, 14))
    b.append(ju(490, 262))
    b.append(t(500, 320, "杖与屦", 7.0, LG))
    b.append(t(380, 348, "案面朴素，无余器", 7.4, LG))

@fig(55, "名子者不以国", "五牌四划，一牌独存。", "名不以国：避其所尊", "图一 · 五枚木牌")
def _(b):
    b.append(ground()); b.append(table(110, 272, 650))
    xs = [190, 290, 390, 490, 590]
    marks = ["||", "@", "|", "||", ""]
    for i, (x, m) in enumerate(zip(xs, marks)):
        b.append(board(x, 270, m, 1.15, struck=(i < 4)))
    b.append(t(390, 330, "前四枚各被赭线划去，第五枚完好", 7.4, LG))

@fig(56, "男女异长", "冠与笄，分架而居。", "男女异长：各有其器", "图一 · 两格架、冠、笄、素帛")
def _(b):
    b.append(ground())
    b.append(rc(150, 170, 200, 148, "none", BR, 1.0))
    b.append(ln(150, 244, 350, 244, None, 0.9, BR))
    b.append(guan(250, 244, 26))
    b.append(t(250, 300, "上格：冠", 7.2, LG))
    b.append(ji(250, 316, 60))
    b.append(bo(300, 316, 0.8))
    b.append(t(250, 336, "下格：笄与未绾之发", 7.0, LG))
    b.append(rc(430, 200, 200, 118, "none", BR, 1.0))
    b.append(board(490, 312, "||", 1.1))
    b.append(board(570, 312, "|", 1.1))
    b.append(t(530, 336, "两牌：一示名，一示字", 7.0, LG))

@fig(57, "凡进食之礼，左殽右胾", "俎在左，豆在右，簋与羹夹之。", "陈器有位，位即礼", "图一 · 俎、豆、簋、羹器")
def _(b):
    b.append(ground()); b.append(table(110, 270, 650))
    b.append(zu(200, 264, 0.95))
    b.append(dou(360, 264, 1.0))
    b.append(gui(470, 264, 0.95))
    b.append(yu(580, 264, 0.95, water=True))
    b.append(t(200, 326, "左：俎（殽）", 7.0, LG))
    b.append(t(360, 326, "右：豆（胾）", 7.0, LG))
    b.append(t(525, 326, "簋 · 羹", 7.0, LG))

@fig(58, "脍炙处外，醯酱处内", "内酱外脍，一器一层。", "味有远近，礼有内外", "图一 · 豆三、酱勺、壶浆")
def _(b):
    b.append(ground()); b.append(table(100, 272, 660))
    b.append(dou(240, 266, 0.85))
    b.append(dot(240, 254, 2.0, OCH)); b.append(t(240, 322, "内：醯酱", 7.0, LG))
    b.append(dou(360, 266, 0.95)); b.append(t(360, 322, "脍", 7.0, LG))
    b.append(dou(460, 266, 0.95)); b.append(t(460, 322, "炙", 7.0, LG))
    b.append(dou(560, 266, 0.95)); b.append(t(560, 322, "外：烝葱", 7.0, LG))
    b.append(hu(640, 266, 0.85)); b.append(t(640, 322, "壶", 6.8, LG))

@fig(59, "以脯脩置者", "束脩横陈，绳束两道。", "束而后执，敬在其中", "图一 · 束脩、绳、小壶")
def _(b):
    b.append(ground()); b.append(table(120, 274, 620))
    b.append(pth("M170,264 q40,-10 90,-4 q60,6 120,0" % (), stroke=BR, sw=1.6) if False else
             pth("M170,264 q40,-10 90,-4 q60,6 120,0", stroke=BR, sw=1.6))
    b.append(ln(248, 252, 248, 268, None, 1.2, OCH))
    b.append(ln(340, 252, 340, 268, None, 1.2, OCH))
    b.append(t(300, 322, "束脩两道绳", 7.2, LG))
    b.append(hu(560, 268, 0.85))
    b.append(t(560, 322, "小壶", 6.8, LG))

@fig(60, "客若降等，执食兴辞", "两席相对，一器离席。", "执食而起，辞而后受", "图一 · 两席、饭器、屦")
def _(b):
    b.append(ground())
    b.append(mat(250, 318, 190, 22)); b.append(mat(540, 318, 190, 22))
    b.append(dou(280, 302, 0.9)); b.append(ln(268, 302, 264, 312, None, 0.6, LG))
    b.append(ju(520, 310))
    b.append(t(250, 340, "前席：器离其位", 7.0, LG))
    b.append(t(540, 340, "后席：屦并", 7.0, LG))
    b.append(ln(390, 316, 430, 316, None, 0.6, LG))
    b.append(t(410, 306, "起坐痕", 6.6, LG))

@fig(61, "主人延客祭", "一撮已拨，一盂未动。", "祭者，报本之始", "图一 · 两豆、饭粒、酱盂")
def _(b):
    b.append(ground()); b.append(table(120, 270, 620))
    b.append(dou(300, 264, 1.0)); b.append(dou(460, 264, 1.0))
    b.append(dot(380, 258, 1.6, OCH)); b.append(dot(386, 261, 1.3, OCH))
    b.append(yu(560, 264, 0.9))
    b.append(t(380, 322, "拨出之粒未收", 7.2, LG))
    b.append(t(560, 322, "盂中酱未动", 6.8, LG))

@fig(62, "三饭，主人延客食胾", "簋留三凹，豆减其半，俎骨尚整。", "三饭而后胾：节也", "图一 · 簋、豆、俎")
def _(b):
    b.append(ground()); b.append(table(110, 270, 650))
    b.append(gui(220, 264, 1.0, hollow=True))
    for i in range(3):
        b.append(dot(220 - 6 + i * 6, 254, 1.4, INK, 0.5))
    b.append(dou(380, 264, 1.0)); b.append(t(380, 322, "胾已半", 6.8, LG))
    b.append(zu(540, 264, 1.0))
    b.append(t(540, 322, "肩骨尚整", 6.8, LG))
    b.append(t(220, 322, "饭留三凹", 6.8, LG))

@fig(63, "主人未辩，客不虚口", "左爵空而侧，右爵尚满。", "主人未尽，客不敢尽", "图一 · 两爵、盂、俎")
def _(b):
    b.append(ground()); b.append(table(110, 270, 650))
    b.append(jue(230, 266, 1.1, tipped=True))
    b.append(jue(370, 266, 1.1, full=True))
    b.append(yu(470, 266, 0.85, water=True))
    b.append(zu(590, 266, 0.85))
    b.append(t(230, 322, "已空", 6.8, LG)); b.append(t(370, 322, "尚满", 6.8, LG))
    b.append(t(530, 322, "盂 · 俎", 6.6, LG))

@fig(64, "侍食于长者", "一案两段，左有手痕。", "侍食者，不为主", "图一 · 饭器、豆、手痕")
def _(b):
    b.append(ground()); b.append(table(110, 270, 650))
    b.append(ln(380, 262, 380, 280, None, 0.5, LINE))
    b.append(gui(240, 264, 0.95))
    b.append(fingers(300, 250, 2))
    b.append(dou(520, 264, 0.9))
    b.append(t(240, 322, "饭器", 6.8, LG)); b.append(t(520, 322, "小豆", 6.8, LG))
    b.append(t(380, 340, "案面压出的浅痕两道", 7.0, LG))

@fig(65, "共食不饱，共饭不泽手", "饭去一角，水面一圈未散。", "共器者，不敢自饱", "图一 · 共饭大器、水盂")
def _(b):
    b.append(ground()); b.append(table(110, 272, 650))
    b.append(gui(280, 266, 1.35))
    b.append(pth("M246,250 q20,-8 40,2" % (), stroke=OCH, sw=0.7) if False else pth("M246,250 q20,-8 40,2", stroke=OCH, sw=0.7))
    b.append(yu(500, 266, 1.0, water=True))
    b.append(dot(500, 258, 5, "none").replace("/>", ' stroke="%s" stroke-width="0.5"/>' % LINE))
    b.append(t(280, 326, "饭面取去一角", 7.0, LG)); b.append(t(500, 326, "水纹未散", 6.8, LG))

@fig(66, "毋抟饭，毋放饭，毋流歠", "饭团、散饭、弃饭，三处各据。", "三毋：手不造形", "图一 · 饭器、饭团、小篚")
def _(b):
    b.append(ground()); b.append(table(110, 270, 650))
    b.append(gui(210, 264, 1.0))
    b.append(pth("M215,250 q8,-9 16,0 q6,6 0,9 q-10,3 -16,-4 Z" % (), fill=OCH, stroke=OCH, sw=0.7) if False else
             pth("M215,250 q8,-9 16,0 q6,6 0,9 q-10,3 -16,-4 Z", fill=OCH, stroke=OCH, sw=0.7))
    b.append(dot(196, 248, 2.2, INK, 0.5))
    b.append(kuai(430, 268, 1.1))
    b.append(t(210, 322, "饭团", 6.8, LG)); b.append(t(430, 322, "小篚盛弃饭", 6.8, LG))
    b.append(t(380, 344, "一在器口，一在器沿，一在篚", 7.0, LG))

@fig(67, "毋咤食，毋齧骨", "骨整无咬，鱼肉无缺，犬器空。", "不啮骨者，让其余于人", "图一 · 俎、豆、犬食器")
def _(b):
    b.append(ground()); b.append(table(110, 270, 650))
    b.append(zu(250, 264, 1.1))
    b.append(dou(420, 264, 0.95))
    b.append(rc(560, 292, 56, 20, PAPER, INK, 0.8))
    b.append(t(560, 340, "犬器：干净无骨", 6.8, LG))
    b.append(t(250, 322, "骨体尚整", 6.8, LG)); b.append(t(420, 322, "鱼片无缺口", 6.6, LG))

@fig(68, "毋固获，毋扬饭", "黍面平整，匕箸未动。", "不扬不固：饭不以手争", "图一 · 簋、匕、箸、盂")
def _(b):
    b.append(ground()); b.append(table(110, 272, 650))
    b.append(gui(240, 266, 1.1))
    b.append(bi(330, 262, 0.95))
    b.append(ln(430, 262, 466, 260, None, 1.6, BR)); b.append(ln(432, 268, 468, 266, None, 1.6, BR))
    b.append(yu(580, 266, 0.9))
    b.append(t(240, 322, "黍面未翻", 6.8, LG)); b.append(t(560, 322, "盂中热气已散", 6.6, LG))

@fig(69, "毋嚃羹，毋絮羹", "羹面平静，盐梅未动，漱盂覆巾。", "羹不调，味不乱", "图一 · 羹器、盐梅碟、漱盂")
def _(b):
    b.append(ground()); b.append(table(110, 272, 650))
    b.append(yu(240, 266, 1.25, water=True))
    b.append(pth("M222,250 q10,-4 18,2" % (), stroke=LINE, sw=0.7) if False else pth("M222,250 q10,-4 18,2", stroke=LG, sw=0.9))
    b.append(dish(400, 266, 1.0))
    b.append(dot(394, 258, 1.8, OCH)); b.append(dot(406, 260, 1.6, BR))
    b.append(yu(560, 266, 0.9, cloth=True))
    b.append(t(240, 322, "羹：菜叶完整", 6.8, LG)); b.append(t(400, 322, "盐梅", 6.6, LG))
    b.append(t(560, 322, "漱器覆巾", 6.6, LG))

@fig(70, "客絮羹，主人辞不能亨", "左羹添盐未化，右醢有饮痕，中碟空。", "主人辞者，让之也", "图一 · 羹器、醢器、空碟")
def _(b):
    b.append(ground()); b.append(table(110, 272, 650))
    b.append(yu(240, 266, 1.15, water=True))
    b.append(dot(226, 254, 1.2, OCH)); b.append(dot(231, 257, 1.0, OCH))
    b.append(dou(400, 266, 1.0))
    b.append(pth("M390,254 q10,-3 20,0", stroke=LG, sw=0.6))
    b.append(dish(520, 266, 0.9))
    b.append(t(240, 322, "新盐未化", 6.8, LG)); b.append(t(400, 322, "醢有饮痕", 6.6, LG))
    b.append(t(520, 322, "空碟", 6.6, LG))

def run(only=None):
    for no, title, sub, concl, note, fn in SPECS:
        if only and no not in only:
            continue
        b = []
        fn(b)
        b = [x for x in b if x]
        key = "lj%03da-tu1" % no
        save(key, tail(b, title, sub, concl, note))
    print("figs", len(SPECS))

if __name__ == "__main__":
    run()
