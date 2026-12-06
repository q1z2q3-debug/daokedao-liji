# -*- coding: utf-8 -*-
"""图一·故事图补绘器：按课稿内「图一提示词」抽器物、布景、出 760x400 纸墨白描。

用法：
  python3 scripts/frames/gen.py --dry        只报告抽取结果
  python3 scripts/frames/gen.py              生成并回写课稿占位
"""
import os, re, glob, sys, json

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
BOOK = os.path.join(ROOT, "book")
STORY = os.path.join(BOOK, "story")
INK, OCH, BR, LG, LINE, PAPER = "#25211D", "#994433", "#7C6D5C", "#9A9186", "#DCD5C8", "#F7F4EE"
F = 'font-family="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"'

def t(x, y, s, size=8.4, fill=INK, anchor="middle", op=1):
    o = ' opacity="%s"' % op if op != 1 else ""
    return '<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s"%s %s>%s</text>' % (
        x, y, size, fill, anchor, o, F, s)

def ln(x1, y1, x2, y2, dash=None, w=0.8, stroke=LINE):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, stroke, w, d)

def rc(x, y, w, h, fill="none", stroke=INK, sw=0.8, rx=0, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (
        x, y, w, h, rx, fill, stroke, sw, d)

def pth(d, fill="none", stroke=INK, sw=0.9, dash=None):
    da = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<path d="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (d, fill, stroke, sw, da)

def dot(x, y, r=2, fill=INK, op=1):
    o = ' opacity="%s"' % op if op != 1 else ""
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"%s/>' % (x, y, r, fill, o)

# ---------- 器形 ----------
def dou(x, y, s=1.0, fill=PAPER):
    """豆：盘+柄+圈足"""
    w = 26 * s
    return (pth("M%s,%s Q%s,%s %s,%s L%s,%s Q%s,%s %s,%s Z" % (
        x - w / 2, y - 12 * s, x, y - 4 * s, x + w / 2, y - 12 * s,
        x + w / 2 - 4 * s, y, x, y - 2 * s, x - w / 2 + 4 * s, y), PAPER, INK, 0.9)
        + ln(x, y, x, y + 12 * s, None, 0.9, INK)
        + pth("M%s,%s Q%s,%s %s,%s" % (x - 9 * s, y + 12 * s, x, y + 15 * s, x + 9 * s, y + 12 * s), stroke=INK, sw=0.9))

def gui(x, y, s=1.0):
    w = 34 * s
    return (pth("M%s,%s Q%s,%s %s,%s L%s,%s Q%s,%s %s,%s Z" % (
        x - w / 2, y - 16 * s, x, y - 6 * s, x + w / 2, y - 16 * s,
        x + w / 2 - 5 * s, y, x, y - 3 * s, x - w / 2 + 5 * s, y), PAPER, INK, 0.9)
        + ln(x - 6 * s, y, x - 8 * s, y + 8 * s, None, 0.9, INK)
        + ln(x + 6 * s, y, x + 8 * s, y + 8 * s, None, 0.9, INK))

def ding(x, y, s=1.0):
    w = 40 * s
    return (pth("M%s,%s Q%s,%s %s,%s Q%s,%s %s,%s Z" % (
        x - w / 2, y - 22 * s, x, y - 30 * s, x + w / 2, y - 22 * s,
        x + w / 2 - 4 * s, y, x - w / 2 + 4 * s, y), PAPER, INK, 0.9)
        + ln(x - 12 * s, y, x - 13 * s, y + 9 * s, None, 0.9, INK)
        + ln(x, y, x, y + 10 * s, None, 0.9, INK)
        + ln(x + 12 * s, y, x + 13 * s, y + 9 * s, None, 0.9, INK)
        + ln(x - w / 2 + 3 * s, y - 24 * s, x - w / 2 - 3 * s, y - 30 * s, None, 0.9, INK)
        + ln(x + w / 2 - 3 * s, y - 24 * s, x + w / 2 + 3 * s, y - 30 * s, None, 0.9, INK))

def zu(x, y, s=1.0):
    w = 62 * s
    return (rc(x - w / 2, y - 8 * s, w, 8 * s, PAPER, INK, 0.9)
        + ln(x - w / 2 + 5 * s, y, x - w / 2 + 2 * s, y + 14 * s, None, 0.9, INK)
        + ln(x + w / 2 - 5 * s, y, x + w / 2 - 2 * s, y + 14 * s, None, 0.9, INK)
        + pth("M%s,%s q%s,%s %s,0 q%s,%s %s,0 Z" % (
            x - 16 * s, y - 8 * s, 6 * s, -9 * s, 14 * s, 6 * s, 9 * s, 16 * s), OCH, OCH, 0.8))

def jue(x, y, s=1.0):
    w = 22 * s
    return (pth("M%s,%s L%s,%s L%s,%s Q%s,%s %s,%s Z" % (
        x - w / 2, y - 16 * s, x + w / 2, y - 16 * s, x + w / 2 + 7 * s, y - 20 * s,
        x + w / 2, y - 8 * s, x - w / 2 + 3 * s, y), PAPER, INK, 0.9)
        + ln(x - 6 * s, y, x - 8 * s, y + 7 * s, None, 0.8, INK)
        + ln(x + 5 * s, y, x + 7 * s, y + 7 * s, None, 0.8, INK))

def hu(x, y, s=1.0):
    return (rc(x - 12 * s, y - 28 * s, 24 * s, 28 * s, PAPER, INK, 0.9, 5)
        + ln(x - 12 * s, y - 30 * s, x + 12 * s, y - 30 * s, None, 1.4, OCH)
        + ln(x - 4 * s, y - 34 * s, x + 4 * s, y - 34 * s, None, 0.9, INK))


def yu(x, y, s=1.0):
    w = 34 * s
    return (pth("M%s,%s Q%s,%s %s,%s" % (x - w / 2, y - 12 * s, x, y + 4 * s, x + w / 2, y - 12 * s), PAPER, INK, 0.9)
        + ln(x - w / 2, y - 12 * s, x + w / 2, y - 12 * s, None, 0.9, INK))

def slips(x, y, s=1.0, tilt=-6):
    """简牍数片散置"""
    out = []
    n = 4
    for i in range(n):
        xx = x - 20 * s + i * 11 * s
        out.append(rc(xx, y - 16 * s, 8 * s, 16 * s, PAPER, INK, 0.7))
        out.append(ln(xx + 2 * s, y - 11 * s, xx + 6 * s, y - 11 * s, None, 0.4, LG))
    out.append(ln(x - 22 * s, y - 12 * s, x + 22 * s, y - 12 * s, None, 0.6, OCH))
    return "".join(out)

def mat(x, y, w=110, h=26):
    out = [rc(x - w / 2, y - h, w, h, PAPER, BR, 0.8)]
    for i in range(1, 6):
        out.append(ln(x - w / 2 + i * w / 6, y - h + 2, x - w / 2 + i * w / 6, y - 2, None, 0.4, LINE))
    return "".join(out)

def ju(x, y, s=1.0):
    out = []
    for i in (-1, 1):
        xx = x + i * 11 * s
        out.append(pth("M%s,%s q%s,%s %s,%s q%s,%s %s,%s Z" % (
            xx - 9 * s, y - 4 * s, 1 * s, -6 * s, 9 * s, -5 * s, 8 * s, 2 * s, 0, 7 * s), PAPER, INK, 0.8))
    return "".join(out)

def zhang(x, y, h=90, s=1.0):
    return (ln(x - 6 * s, y, x + 14 * s, y - h, None, 1.3, BR)
        + dot(x + 14 * s, y - h, 1.6, OCH))

def guan(x, y, s=1.0):
    """冠与冠架"""
    return (ln(x, y, x, y - 34 * s, None, 0.9, INK)
        + ln(x - 12 * s, y, x + 12 * s, y, None, 0.9, INK)
        + pth("M%s,%s l%s,%s l%s,%s l%s,%s Z" % (
            x - 14 * s, y - 30 * s, 3 * s, -8 * s, 28 * s, 0, 0, 8 * s), PAPER, INK, 0.9)
        + pth("M%s,%s l%s,%s" % (x - 14 * s, y - 30 * s, x - 22 * s, y - 20 * s), stroke=OCH, sw=0.9))

def ji(x, y, s=1.0):
    return (ln(x - 26 * s, y, x + 26 * s, y - 6 * s, None, 1.2, INK) + dot(x + 26 * s, y - 6 * s, 2, OCH))

def door(x, y, w=120, h=150):
    out = [rc(x - w / 2, y - h, w, h, "none", INK, 1.1),
           ln(x, y - h, x, y, None, 0.8, BR),
           rc(x - w / 2 - 8, y, w + 16, 7, PAPER, INK, 1.0),   # 门限
           ln(x - 7, y - h * 0.62, x - 7, y - h * 0.42, None, 0.9, BR),  # 门环
           dot(x - 7, y - h * 0.50, 2.4, "none"),
           dot(x - 7, y - h * 0.50, 2.4, OCH)]
    return "".join(out)

def step(x, y, w=150, n=3):
    out = []
    for i in range(n):
        out.append(ln(x - w / 2 + i * 8, y - i * 10, x + w / 2 - i * 8, y - i * 10, None, 1.0, BR))
    return "".join(out)

def tree(x, y, h=110):
    out = [ln(x, y, x, y - h * 0.62, None, 1.6, BR)]
    for i, (dx, dy, r) in enumerate([(-20, -0.52, 15), (18, -0.56, 16), (0, -0.74, 18),
                                     (-16, -0.78, 13), (16, -0.82, 12)]):
        out.append(dot(x + dx, y + h * dy, r, "none").replace(
            "/>", ' stroke="%s" stroke-width="0.8"/>' % BR))
    out.append(ln(x, y - h * 0.5, x - 18, y - h * 0.62, None, 0.7, BR))
    out.append(ln(x, y - h * 0.54, x + 18, y - h * 0.64, None, 0.7, BR))
    return "".join(out)

def well(x, y, s=1.0):
    return (rc(x - 34 * s, y - 22 * s, 68 * s, 22 * s, "none", INK, 0.9)
        + ln(x - 34 * s, y - 22 * s, x + 34 * s, y - 22 * s, None, 1.0, INK)
        + ln(x - 26 * s, y - 22 * s, x - 26 * s, y - 60 * s, None, 0.9, BR)
        + ln(x + 26 * s, y - 22 * s, x + 26 * s, y - 60 * s, None, 0.9, BR)
        + ln(x - 30 * s, y - 60 * s, x + 30 * s, y - 60 * s, None, 0.9, BR))

def gu(x, y, s=1.0):
    return (rc(x - 22 * s, y - 34 * s, 44 * s, 34 * s, PAPER, INK, 0.9, 4)
        + ln(x - 22 * s, y - 12 * s, x + 22 * s, y - 12 * s, None, 0.6, LINE)
        + ln(x - 24 * s, y - 34 * s, x - 24 * s, y - 44 * s, None, 1.0, OCH))

def zhong(x, y, s=1.0):
    return (pth("M%s,%s q%s,%s %s,%s l%s,%s q%s,%s %s,%s Z" % (
        x - 16 * s, y, 4 * s, -26 * s, 16 * s, -26 * s, 0, 22 * s, -4 * s, 4 * s, -16 * s, 4 * s), PAPER, INK, 0.9)
        + ln(x, y - 26 * s, x, y - 34 * s, None, 0.9, BR))

def qing(x, y, s=1.0):
    return (pth("M%s,%s l%s,%s l%s,%s l%s,%s Z" % (x - 20 * s, y - 20 * s, 44 * s, 8 * s, -4 * s, 14 * s, -40 * s, -22 * s), PAPER, INK, 0.9)
        + dot(x + 6 * s, y - 16 * s, 1.6, OCH))

def jade(x, y, s=1.0):
    return (rc(x - 8 * s, y - 40 * s, 16 * s, 40 * s, PAPER, INK, 0.9)
        + ln(x - 8 * s, y - 40 * s, x, y - 46 * s, None, 0.9, INK)
        + ln(x + 8 * s, y - 40 * s, x, y - 46 * s, None, 0.9, INK))

def bo(x, y, s=1.0):
    return (pth("M%s,%s q%s,%s %s,%s q%s,%s %s,%s Z" % (
        x - 20 * s, y, 4 * s, -14 * s, 20 * s, -14 * s, 4 * s, 8 * s, 20 * s, 14 * s), PAPER, BR, 0.9))

def lamp(x, y, s=1.0):
    out = [ln(x, y, x, y - 26 * s, None, 0.9, INK),
           pth("M%s,%s q%s,%s %s,0 q%s,%s %s,0 Z" % (x - 8 * s, y - 26 * s, 3 * s, -7 * s, 8 * s, 3 * s, 8 * s, 8 * s, 0), "none", OCH, 1.0)]
    return "".join(out)

def rain(x, y, n=14):
    out = []
    for i in range(n):
        xx = 90 + i * 42
        out.append(ln(xx, y - 70, xx - 8, y - 40, None, 0.5, LG))
    return "".join(out)

def bird(x, y, s=1.0):
    return (pth("M%s,%s q%s,%s %s,0 q%s,%s %s,0" % (x - 10 * s, y - 10 * s, 5 * s, -8 * s, 10 * s, -2 * s, 5 * s, 6 * s, 10 * s, 2 * s), PAPER, INK, 0.8)
        + ln(x + 8 * s, y - 12 * s, x + 8 * s, y, None, 0.5, BR))

def animal(x, y, s=1.0):
    """犬豕之属，侧影简写"""
    return (pth("M%s,%s q%s,%s %s,%s l%s,%s q%s,%s %s,%s Z" % (
        x - 18 * s, y - 12 * s, 4 * s, -8 * s, 18 * s, -5 * s, 16 * s, 4 * s, 4 * s, 0, 0, 12 * s), PAPER, INK, 0.8)
        + ln(x - 12 * s, y, x - 12 * s, y + 6 * s, None, 0.7, INK)
        + ln(x + 10 * s, y, x + 10 * s, y + 6 * s, None, 0.7, INK))

def cart(x, y, s=1.0):
    return (rc(x - 30 * s, y - 34 * s, 50 * s, 22 * s, PAPER, INK, 0.9)
        + dot(x - 20 * s, y, 9 * s, "none").replace("/>", ' stroke="%s" stroke-width="0.9"/>' % INK)
        + dot(x + 12 * s, y, 9 * s, "none").replace("/>", ' stroke="%s" stroke-width="0.9"/>' % INK)
        + ln(x - 30 * s, y - 34 * s, x - 44 * s, y - 30 * s, None, 0.9, BR))

def bow(x, y, s=1.0):
    return (pth("M%s,%s q%s,%s 0,%s" % (x - 14 * s, y - 30 * s, 16 * s, 15 * s, 30 * s), PAPER, INK, 1.0)
        + ln(x - 14 * s, y - 30 * s, x - 14 * s, y, None, 0.4, BR))

def board(x, y, s=1.0, mark="|"):
    """木牌，mark 示意刻痕"""
    out = [rc(x - 8 * s, y - 24 * s, 16 * s, 24 * s, PAPER, INK, 0.9),
           ln(x - 8 * s, y - 18 * s, x + 8 * s, y - 18 * s, None, 0.5, LINE)]
    if mark == "||":
        out.append(ln(x - 4 * s, y - 15 * s, x + 4 * s, y - 15 * s, None, 0.8, INK))
        out.append(ln(x - 4 * s, y - 10 * s, x + 4 * s, y - 10 * s, None, 0.8, INK))
    elif mark == "|":
        out.append(ln(x, y - 16 * s, x, y - 6 * s, None, 0.8, INK))
    elif mark == "@":
        out.append(dot(x, y - 11 * s, 3.4, "none").replace("/>", ' stroke="%s" stroke-width="0.8"/>' % INK))
    return "".join(out)

# ---------- 关键词 → 器物 ----------
KW = [
    ("鼎", ding), ("豆", dou), ("簋", gui), ("俎", zu), ("爵", jue), ("壶", hu),
    ("盂", yu), ("席", None), ("屦", ju), ("鞋", ju), ("杖", None), ("冠", guan),
    ("笄", ji), ("简", slips), ("牍", slips), ("门", None), ("阶", None),
    ("树", tree), ("木牌", board), ("井", well), ("鼓", gu), ("钟", zhong),
    ("磬", qing), ("圭", jade), ("玉", jade), ("璋", jade), ("帛", bo),
    ("灯", lamp), ("火", lamp), ("雨", None), ("鸡", bird), ("雁", bird),
    ("犬", animal), ("豕", animal), ("牛", animal), ("羊", animal),
    ("车", cart), ("弓", bow), ("矢", bow), ("琴", gu), ("瑟", gu),
    ("牌", board), ("丝", bo), ("绳", bo), ("席", None),
]

CN = {"一": 1, "二": 2, "两": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}
UNIT = "只具枚片顶双个根条张块"

MOTIFS = [("木牌", board), ("豆", dou), ("簋", gui), ("鼎", ding), ("俎", zu), ("爵", jue),
          ("壶", hu), ("盂", yu), ("席", None), ("屦", ju), ("鞋", ju), ("杖", None),
          ("冠", guan), ("笄", ji), ("简", slips), ("牍", slips), ("门", None),
          ("阶", None), ("树", tree), ("井", well), ("鼓", gu), ("钟", zhong),
          ("磬", qing), ("圭", jade), ("璋", jade), ("玉", jade), ("帛", bo),
          ("灯", lamp), ("鸡", bird), ("雁", bird), ("犬", animal), ("豕", animal),
          ("车", cart), ("弓", bow), ("绳", bo), ("丝", bo), ("案", None), ("牌", board)]


def count_near(prompt, kw):
    m = re.search(r"([一二两三四五六七八九十])\s*[%s]?[^，。；：]{0,4}?%s" % (UNIT, kw), prompt)
    if m:
        return min(3, CN.get(m.group(1), 1))
    m2 = re.search(r"%s[^，。；：]{0,4}?([一二两三四五六七八九十])\s*[%s]?" % (kw, UNIT), prompt)
    if m2:
        return min(3, CN.get(m2.group(1), 1))
    return 1


def pick(prompt):
    out = []
    for w, fn in MOTIFS:
        if w in prompt and w not in ("案",):
            for _ in range(count_near(prompt, w)):
                out.append((w, fn))
    # 去重同名器过多，总量封顶 6
    seen = {}
    res = []
    for w, fn in out:
        if seen.get(w, 0) >= 3:
            continue
        seen[w] = seen.get(w, 0) + 1
        res.append((w, fn))
    return res[:6]


def side_of(prompt, kw):
    """取关键词前 8 字内的左／右／内／外"""
    for m in re.finditer(kw, prompt):
        seg = prompt[max(0, m.start() - 8):m.start()]
        for k in ("左", "右", "内", "外"):
            if k in seg:
                return k
    return ""


def wrap_svg(body, title, sub, concl, note=""):
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">',
           rc(0.5, 0.5, 759, 399, PAPER, BR, 0.8),
           t(380, 40, title, 13.5)]
    for k, line in enumerate(sub.split("\n")[:2]):
        out.append(t(380, 62 + k * 16, line, 8.6, LG))
    out += body
    if note:
        out.append(t(380, 366, note, 7.2, LG))
    out.append(t(380, 386, concl, 8.2, INK))
    out.append("</svg>")
    return "\n".join(out)


def scene(kind_list, prompt):
    """按器物与场景词布置：门／阶／树／井作背景，案／几作台面，其余落地。"""
    b = []
    has_door = "门" in prompt
    has_step = "阶" in prompt
    has_tree = "树" in prompt
    has_well = "井" in prompt
    table = ("案" in prompt) or ("几" in prompt)
    b.append(ln(40, 318, 720, 318, None, 0.9, BR))          # 地平
    if has_door:
        b.append(door(112, 318, 128, 150))
    if has_tree:
        b.append(tree(682, 318, 116))
    if has_well:
        b.append(well(600, 318))
    if has_step:
        b.append(step(560, 318, 150, 3))
    if "席" in prompt:
        b.append(mat(400, 318, 210, 22))
    base_y = 314
    if table:
        b.append(rc(120, 262, 520, 10, PAPER, BR, 1.0))
        b.append(ln(150, 272, 144, 314, None, 1.0, BR))
        b.append(ln(610, 272, 616, 314, None, 1.0, BR))
        base_y = 260
    SL = {"左": [150, 220, 290], "内": [300, 380, 460], "右": [500, 560, 620], "外": [620, 660, 690]}
    slot = [190, 320, 450, 580, 660]
    used = {k: 0 for k in SL}
    for i, (w, fn) in enumerate(kind_list):
        sd = side_of(prompt, w)
        if sd:
            arr = SL[sd]
            x = arr[min(used[sd], len(arr) - 1)]
            used[sd] += 1
        else:
            x = slot[min(i, len(slot) - 1)]
        if fn is None:
            if w == "杖":
                b.append(zhang(x, base_y, 96))
            elif w == "席" or w in ("门", "阶"):
                pass
            else:
                b.append(dou(x, base_y))
        else:
            b.append(fn(x, base_y))
    if not kind_list:
        b.append(dou(380, base_y))
    return b


def wrap2(s, n=13):
    s = s.strip("。 　")
    if len(s) <= n:
        return s
    return s[:n] + "\n" + s[n:2 * n]


def from_md(md):
    """从课稿取「说什么事」为副题、章旨首句断语为图注"""
    j = ""
    m = re.search(r"\*\*说什么事\*\*[：:]([^\n]+)", md)
    if m:
        j = m.group(1)
    i = md.find("## 五　章旨")
    z = ""
    if i > 0:
        seg = md[i:md.find("\n## ", i + 4)] if md.find("\n## ", i + 4) > 0 else md[i:]
        b = re.findall(r"\*\*([^*\n]{4,40})\*\*", seg)
        if b:
            z = b[-1].strip()
    if not z:
        b = re.findall(r"\*\*([^*\n]{4,40})\*\*", md)
        z = b[0].strip() if b else ""
    return j, z


def title_of(raw_title):
    m = re.match(r"第[零一二三四五六七八九十百千0-9]+课[　 ]?(.*)", raw_title)
    s = (m.group(1) if m else raw_title).strip("　 ")
    return s[:18]


def sub_of(prompt):
    s = prompt.replace("不画人", "").replace("不写文字", "")
    s = re.sub(r"^画", "", s).strip("。； ")
    s = re.split(r"[：；。]", s)[0]
    return s[:26]


def concl_of(prompt):
    # 取提示词末句论赞意味者，无则用「器止于此，义亦止于此」
    parts = [x for x in re.split(r"[。；]", prompt) if x.strip()]
    cand = [p for p in parts if any(k in p for k in ("赭", "只在", "不越", "并置", "空处"))]
    return ""


def build(n, raw_title, prompt, key, md=""):
    ks = pick(prompt)
    body = scene(ks, prompt)
    title = title_of(raw_title)
    j, z = from_md(md)
    sub = wrap2(j or sub_of(prompt), 13)
    concl = z[:22] if z else "器止于此，义亦在其间"
    note = "图一 · " + "、".join(w for w, _ in ks) if ks else ""
    svg = wrap_svg(body, title, sub, concl, note)
    open(os.path.join(STORY, key + ".html"), "w", encoding="utf-8").write(svg)
    return ks, sub


def wire(path, key, cap):
    s = open(path, encoding="utf-8").read()
    s2 = re.sub(r'<div class="ph">图一[^<]*</div>', "{{story:%s|图一 · %s}}" % (key, cap), s, count=1)
    s2 = re.sub(r'<div class="ph">图一　场景位　留空待供图</div>', "{{story:%s|图一 · %s}}" % (key, cap), s2, count=1)
    if s2 == s:
        return False
    open(path, "w", encoding="utf-8").write(s2)
    return True


def main():
    dry = "--dry" in sys.argv
    rows = []
    for f in sorted(glob.glob(os.path.join(BOOK, "LJ*.md")),
                    key=lambda p: int(re.match(r"LJ(\d+)", os.path.basename(p)).group(1))):
        n = int(re.match(r"LJ(\d+)", os.path.basename(f)).group(1))
        s = open(f, encoding="utf-8").read()
        if not ('<div class="ph">图一' in s or "留空待供图" in s):
            continue
        m = re.search(r"图一提示词[^>]*>\s*(.*?)</details>", s, re.S)
        pr = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
        raw_title = s.split("\n")[0].lstrip("# ").strip()
        key = "lj%03da-tu1" % n
        ks, sub = build(n, raw_title, pr, key, s) if not dry else (pick(pr), sub_of(pr))
        if not dry:
            wire(f, key, title_of(raw_title))
        rows.append({"no": n, "key": key, "title": title_of(raw_title), "sub": sub,
                     "objects": [w for w, _ in ks]})
    json.dump(rows, open("/tmp/tu1_report.json", "w"), ensure_ascii=False, indent=1)
    print("done", len(rows), "dry" if dry else "written")
    import collections
    c = collections.Counter()
    for r in rows:
        c.update(r["objects"])
    print(c.most_common(20))
    empty = [r["no"] for r in rows if not r["objects"]]
    print("no-object lessons", len(empty), empty[:20])


if __name__ == "__main__":
    main()
