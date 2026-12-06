# -*- coding: utf-8 -*-
"""图一·故事图 补绘 第 04 批（课 82–93）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import (t, vs, ln, rc, p, dot, ring, hatch, shade, table, mat, wall, shelf,
                 dou, gui, zu, jue, yu, slips, board, ju, PAPER, INK, OCH, BR, LG, LINE)
from scene import base, put, bowlw, dish, chopsticks


def hand(x, y, s=1.0, up=True, mirror=False):
    m = -1 if mirror else 1
    w, h = 46 * s, 16 * s
    o = rc(x - w / 2, y - h, w, h, PAPER, INK, 1.2, 7)
    for k in range(4):
        xx = x - w / 2 + 6 * s + k * 10 * s
        o += p(f"M{xx:.1f},{y-h:.1f} q{-1.2*s:.1f},{-6*s:.1f} {2.4*s:.1f},{-6*s:.1f} q{1.2*s:.1f},0 {1.2*s:.1f},{6*s:.1f}", PAPER, INK, 0.9)
    o += p(f"M{x+m*w/2:.1f},{y-h/2:.1f} l{14*s*m:.1f},{-4*s:.1f} l0,{8*s:.1f} Z", PAPER, INK, 1.1)
    return o


def platter(x, y, w=58, s=1.0):
    o = p(f"M{x-w/2:.1f},{y-7*s:.1f} Q{x:.1f},{y+3*s:.1f} {x+w/2:.1f},{y-7*s:.1f}", PAPER, INK, 1.0)
    o += ring(x, y - 7 * s, w / 2, 0.9, INK)
    return o


def melon(x, y, r=18, s=1.0, cut=0, bite=False, cloth=None):
    """瓜：cut=0 整只；1 半剖；2 四瓣横断"""
    o = ""
    if cut == 0:
        o += p(f"M{x-r:.1f},{y:.1f} a{r:.1f},{r*0.72:.1f} 0 1,0 {2*r:.1f},0 a{r:.1f},{r*0.72:.1f} 0 1,0 {-2*r:.1f},0 Z", PAPER, INK, 1.1)
        o += ln(x, y - r * 0.72, x - 3, y - r * 0.95, None, 1.0, BR)
        o += ln(x, y - r * 0.7, x + 4, y - r * 0.9, None, 0.7, BR)
        if bite:
            o += p(f"M{x+r*0.5:.1f},{y-r*0.4:.1f} l6,-3 l-2,4 l6,-2 l-3,5", stroke=INK, sw=0.9)
    elif cut == 1:
        o += p(f"M{x-r:.1f},{y:.1f} a{r:.1f},{r*0.85:.1f} 0 0,0 {2*r:.1f},0 Z", PAPER, INK, 1.1)
        for i in range(3):
            o += dot(x - 6 + i * 6, y - 5, 1.1, INK, 0.5)
    else:
        for i in range(4):
            xx = x - r + i * (r * 0.5)
            o += p(f"M{xx:.1f},{y:.1f} l{r*0.34:.1f},{-r*0.7:.1f} l{r*0.16:.1f},{r*0.7:.1f} Z", PAPER, INK, 1.0)
    if cloth:
        n = 3 if cloth == "coarse" else 9
        o += p(f"M{x-r-4:.1f},{y-r*0.8:.1f} q{r:.1f},{-6} {2*r+8:.1f},0 l0,{r*0.9:.1f} q{-r:.1f},5 {-2*r-8:.1f},0 Z", PAPER, BR, 0.9)
        for i in range(n):
            xx = x - r + i * (2 * r) / (n - 1)
            o += ln(xx, y - r * 0.85, xx, y - r * 0.05, None, 0.4 if cloth == "coarse" else 0.3, LG)
    return o


def qin(x, y, w=150, s=1.0, covered=True):
    o = rc(x - w / 2, y - 12 * s, w, 12 * s, PAPER, INK, 1.2, 3)
    if covered:
        o += p(f"M{x-w/2:.1f},{y-12*s:.1f} q{w/2:.1f},{-9*s:.1f} {w:.1f},0 l0,{4*s:.1f} q{-w/2:.1f},{-6*s:.1f} {-w:.1f},0 Z", PAPER, BR, 0.9)
        o += ln(x - w / 2 + 8, y - 4 * s, x + w / 2 - 8, y - 4 * s, None, 0.4, LINE)
    else:
        for i in range(5):
            o += ln(x - w / 2 + 6, y - 9 * s + i * 2 * s, x + w / 2 - 6, y - 9 * s + i * 2 * s, None, 0.35, LG)
    return o


def shoes(x, y, s=1.0, inward=True):
    o = ""
    for k in (-1, 1):
        xx = x + k * 14 * s
        o += p(f"M{xx-11*s:.1f},{y:.1f} l0,{-5*s:.1f} q{4*s:.1f},{-7*s:.1f} {10*s:.1f},{-4*s:.1f} l{2*s:.1f},{9*s:.1f} Z", PAPER, INK, 1.0)
    return o


def cage(x, y, w=64, h=74, s=1.0, hood=False, bird=True):
    o = p(f"M{x-w/2:.1f},{y:.1f} l0,{-h*0.62:.1f} q{w/2:.1f},{-h*0.5:.1f} {w:.1f},0 l0,{h*0.62:.1f} Z", PAPER, INK, 1.1)
    for i in range(1, 5):
        xx = x - w / 2 + i * w / 5
        o += ln(xx, y, xx, y - h * 0.62 - 2, None, 0.35, LG)
    o += rc(x - w / 2 - 3, y, w + 6, 5, PAPER, INK, 1.0)
    if bird:
        o += p(f"M{x-8:.1f},{y-16:.1f} q8,{-7} 16,0 q-2,6 -8,6 q-6,0 -8,-6 Z", PAPER, INK, 0.9)
        o += dot(x + 6, y - 22, 3.2, "none").replace("/>", ' stroke="%s" stroke-width="0.8"/>' % INK)
        o += ln(x - 8, y - 14, x - 16, y - 22, None, 0.9, BR)
    if hood:
        o += p(f"M{x+2:.1f},{y-30:.1f} q10,{-16} 22,0 Z", PAPER, OCH, 1.0)
        for i in range(2):
            o += ln(x + 6 + i * 8, y - 32, x + 12 + i * 8, y - 14, None, 0.6, OCH)
        o += ln(x - 14, y - 34, x - 4, y - 40, None, 0.8, BR)
    return o


def whip(x, y, s=1.0):
    o = ln(x - 22, y - 8, x + 16, y - 20, None, 1.3, BR)
    o += ln(x + 16, y - 20, x + 26, y - 8, None, 0.9, BR)
    o += ring(x + 26, y - 6, 4 * s, 0.8, BR)
    return o


def helmet(x, y, s=1.0):
    o = p(f"M{x-12*s:.1f},{y:.1f} q0,{-16*s:.1f} {12*s:.1f},{-16*s:.1f} q{12*s:.1f},0 {12*s:.1f},{16*s:.1f} Z", PAPER, INK, 1.1)
    o += ln(x, y - 16 * s, x, y - 26 * s, None, 1.0, OCH)
    o += p(f"M{x:.1f},{y-26*s:.1f} q{-6*s:.1f},{-5*s:.1f} {-10*s:.1f},{-1*s:.1f}", stroke=OCH, sw=0.8)
    return o


def sleeve(x, y, s=1.0):
    return p(f"M{x-18*s:.1f},{y:.1f} q{6*s:.1f},{-16*s:.1f} {26*s:.1f},{-10*s:.1f} l{6*s:.1f},{8*s:.1f} q{-14*s:.1f},{6*s:.1f} {-32*s:.1f},{2*s:.1f} Z", PAPER, BR, 1.0)


def tally(x, y, s=1.0):
    """半枚券契，左缘齿状"""
    return (p(f"M{x-10*s:.1f},{y:.1f} l4,{-4} l-2,{-5} l4,{-4} l-2,{-5} l{14*s:.1f},0 l0,{18*s:.1f} Z", PAPER, INK, 1.0)
            + ln(x - 4 * s, y - 12 * s, x + 6 * s, y - 12 * s, None, 0.5, INK))


def measure(x, y, s=1.0):
    return (p(f"M{x-8*s:.1f},{y:.1f} q{2*s:.1f},{-16*s:.1f} {8*s:.1f},{-16*s:.1f} q{6*s:.1f},0 {8*s:.1f},{16*s:.1f} Z", PAPER, INK, 1.0)
            + ln(x - 8 * s, y - 12 * s, x + 8 * s, y - 12 * s, None, 0.6, OCH))


def bow(x, y, s=1.0, strung=True):
    """竖执之弓：弧背向外，两端为弭"""
    h, bulge = 78 * s, 20 * s
    o = p(f"M{x:.1f},{y:.1f} q{bulge:.1f},{-h/2:.1f} 0,{-h:.1f}", stroke=INK, sw=2.0)
    for i in range(6):
        yy = y - i * h / 6
        o += ln(x + bulge * 0.72, yy - 2, x + bulge * 0.72 + 5, yy - 3, None, 0.4, BR)
    if strung:
        o += ln(x, y, x, y - h, None, 0.9, OCH)
    else:
        o += ln(x, y, x + 4, y + 6, None, 0.8, BR)
        o += ln(x, y - h, x + 4, y - h - 6, None, 0.8, BR)
    return o


def sword(x, y, s=1.0, w=120):
    o = ln(x - w / 2 + 18 * s, y - 6 * s, x + w / 2, y - 10 * s, None, 2.2, INK)
    o += ln(x - w / 2 + 18 * s, y - 1 * s, x + w / 2, y - 8 * s, None, 0.6, LG)
    o += rc(x - w / 2, y - 8 * s, 18 * s, 6 * s, PAPER, INK, 1.0)
    return o


def ge(x, y, s=1.0):
    o = ln(x - 40, y - 4, x + 40, y - 14, None, 1.6, BR)
    o += p(f"M{x+18:.1f},{y-9:.1f} l10,-12 l4,2 l-6,12 Z", PAPER, INK, 1.0)
    o += ln(x + 22, y - 12, x + 30, y - 6, None, 1.2, OCH)
    return o


def mao(x, y, s=1.0):
    o = ln(x - 40, y - 6, x + 34, y - 12, None, 1.6, BR)
    o += p(f"M{x+34:.1f},{y-12:.1f} l14,-4 l-10,6 Z", PAPER, INK, 1.0)
    return o


def ji_stand(x, y, s=1.0):
    """几：曲足低案"""
    o = rc(x - 34 * s, y - 14 * s, 68 * s, 7 * s, PAPER, INK, 1.2)
    o += p(f"M{x-28*s:.1f},{y-7*s:.1f} q{-2*s:.1f},{9*s:.1f} {4*s:.1f},{11*s:.1f}", stroke=INK, sw=1.1)
    o += p(f"M{x+28*s:.1f},{y-7*s:.1f} q{2*s:.1f},{9*s:.1f} {-4*s:.1f},{11*s:.1f}", stroke=INK, sw=1.1)
    o += ln(x - 34 * s, y - 14 * s, x + 34 * s, y - 14 * s, None, 0.5, OCH)
    return o


def coil(x, y, s=1.0):
    o = ""
    for i in range(3):
        o += ring(x, y - 4 * s, (14 - i * 3) * s, 0.9, BR)
    o += ln(x + 14 * s, y - 4 * s, x + 34 * s, y + 2 * s, None, 0.9, BR)
    return o


def birdstand(x, y, s=1.0, cloud=False):
    o = ""
    if cloud:
        o += p(f"M{x-20*s:.1f},{y:.1f} q{4*s:.1f},{-14*s:.1f} {20*s:.1f},{-14*s:.1f} q{16*s:.1f},0 {20*s:.1f},{14*s:.1f} Z", PAPER, BR, 1.0)
        for i in range(2):
            o += p(f"M{x-10+i*10:.1f},{y-8*s:.1f} q4,-4 8,0 q4,-4 8,0", stroke=OCH, sw=0.7)
    else:
        o += p(f"M{x-18*s:.1f},{y:.1f} q{18*s:.1f},{-16*s:.1f} {36*s:.1f},0 Z", PAPER, BR, 1.0)
    return o


def birdwood(x, y, s=1.0):
    o = p(f"M{x-16*s:.1f},{y-10*s:.1f} q{10*s:.1f},{-8*s:.1f} {26*s:.1f},{-4*s:.1f} q{6*s:.1f},{2*s:.1f} {2*s:.1f},{6*s:.1f} q{-14*s:.1f},{6*s:.1f} {-28*s:.1f},{4*s:.1f} Z", PAPER, INK, 1.0)
    o += dot(x - 14 * s, y - 14 * s, 3 * s, "none").replace("/>", ' stroke="%s" stroke-width="0.8"/>' % INK)
    o += ln(x - 6 * s, y - 6 * s, x - 12 * s, y + 2 * s, None, 0.9, BR)
    o += ln(x + 2 * s, y - 6 * s, x - 2 * s, y + 2 * s, None, 0.9, BR)
    return o


# ---------- 82 ----------
o = base(82, "为天子削瓜者副之，巾以絺", "五瓜五等：四瓣覆细葛，中剖覆粗葛，横断不覆，去蒂，带蒂有齿痕。", "削瓜有等，巾有粗细", "", "削瓜")
o += [wall(50, 690, 320, 64), table(100, 670, 284)]
o += [melon(160, 272, 18, cut=2, cloth="fine"), t(160, 302, "四瓣 · 细葛巾", 6.2, LG)]
o += [melon(270, 272, 18, cut=1, cloth="coarse"), t(270, 302, "中剖 · 粗葛巾", 6.2, LG)]
o += [melon(380, 272, 18, cut=1), t(380, 302, "横断 · 不覆", 6.2, LG)]
o += [melon(490, 272, 17, cut=0), t(490, 302, "整只去蒂", 6.2, LG)]
o += [melon(600, 272, 17, cut=0, bite=True), t(600, 302, "带蒂 · 齿痕", 6.2, LG)]
put(82, o)

# ---------- 83 ----------
o = base(83, "父母有疾，冠者不栉", "席未舒，琴覆布而不张，肉动几箸，爵浅降，鞋尖朝内。", "亲有疾，容不饰", "", "不栉")
o += [wall(50, 690, 320, 70), ln(50, 322, 690, 322, None, 0.9, BR)]
o += [rc(120, 296, 90, 22, PAPER, BR, 0.9), ln(120, 300, 210, 300, None, 0.4, LINE)]
o += [t(165, 336, "席：未舒", 6.3, LG)]
o += [qin(380, 300, 150, 1.0, True), t(380, 336, "琴：覆布，弦不张", 6.3, LG)]
o += [table(470, 660, 286)]
o += [dou(540, 276, 0.9), chopsticks(590, 272, 30)]
o += [jue(620, 278, 0.9, full=True)]
o += [t(590, 310, "肉动几箸 · 爵浅", 6.2, LG)]
o += [shoes(200, 322, 0.9), t(200, 344, "鞋尖朝内", 6.2, LG)]
put(83, o)

# ---------- 84 ----------
o = base(84, "有忧者侧席而坐，有丧者专席而坐", "三席对照：一人之面、宽而平、两层叠置。", "席有侧专，哀有轻重", "", "侧席")
o += [ln(40, 322, 720, 322, None, 0.9, BR)]
o += [rc(90, 300, 78, 22, PAPER, BR, 1.0), ln(90, 304, 168, 304, None, 0.4, LINE)]
o += [ln(60, 322, 78, 322, None, 0.5, LINE), ln(180, 322, 198, 322, None, 0.5, LINE)]
o += [t(129, 340, "侧席：一人之面", 6.3, LG)]
o += [mat(380, 322, 200, 22), t(380, 342, "常席：宽而平", 6.3, LG)]
o += [rc(560, 300, 160, 22, PAPER, BR, 1.0), rc(560, 292, 160, 8, PAPER, BR, 1.0)]
o += [ln(560, 292, 720, 292, None, 0.6, OCH)]
o += [t(640, 340, "重席：两层，缘边可数", 6.3, LG)]
put(84, o)

# ---------- 85 ----------
o = base(85, "水潦降，不献鱼鳖", "水涨及岸，泥痕新；鱼鳖在波，笥空而盖合。", "潦降不献，恐其非时", "", "不献")
o += [ln(40, 250, 720, 244, None, 0.9, BR), hatch(60, 252, 660, 30, 3)]
o += [t(380, 232, "岸：泥痕新", 6.4, LG)]
for i, (xx, yy) in enumerate([(180, 282), (250, 296), (430, 290), (520, 300)]):
    o += [p(f"M{xx-12:.1f},{yy:.1f} q6,{-5} 12,0 q6,5 12,0", stroke=BR, sw=1.2)]
o += [p("M300,306 q12,-8 26,0 q-2,10 -13,10 q-11,0 -13,-10 Z", PAPER, INK, 1.0)]
o += [ln(313, 306, 313, 300, None, 0.6, OCH)]
o += [t(380, 332, "水中鱼影 · 鳖背", 6.3, LG)]
o += [rc(600, 292, 56, 30, PAPER, BR, 1.0), ln(600, 296, 656, 296, None, 0.6, INK)]
o += [ln(604, 302, 652, 302, None, 0.35, LINE)]
o += [t(628, 338, "竹笥：空而盖合", 6.3, LG)]
put(85, o)

# ---------- 86 ----------
o = base(86, "献鸟者佛其首，畜鸟者则勿佛也", "左笼覆首，右笼首露；同制而异其罩。", "献者佛首，畜者不佛", "", "佛首")
o += [ln(50, 322, 710, 322, None, 0.9, BR)]
o += [cage(240, 322, 74, 80, 1.0, hood=True), t(240, 342, "献：首有罩", 6.4, LG)]
o += [cage(520, 322, 74, 80, 1.0, hood=False), t(520, 342, "畜：首外露", 6.4, LG)]
put(86, o)

# ---------- 87 ----------
o = base(87, "献车马者执策绥", "八物横列：策、兜鍪、杖、袖、半券、量器、酱碟、文书。", "献车马者，执其要", "", "执策")
o += [wall(40, 700, 322, 56), table(70, 700, 288)]
xs = [110, 195, 280, 365, 450, 535, 620, 690]
o += [whip(xs[0], 276), t(xs[0], 306, "策·绥", 6.0, LG)]
o += [helmet(xs[1], 280), t(xs[1], 306, "兜鍪", 6.0, LG)]
o += [ln(xs[2] - 2, 282, xs[2] + 2, 240, None, 1.5, BR), ln(xs[2] - 2, 240, xs[2] + 8, 240, None, 3.0, BR)]
o += [t(xs[2], 306, "杖·包布", 6.0, LG)]
o += [sleeve(xs[3], 282), t(xs[3], 306, "衣袖", 6.0, LG)]
o += [tally(xs[4], 282), t(xs[4], 306, "半券", 6.0, LG)]
o += [measure(xs[5], 282), t(xs[5], 306, "量器", 6.0, LG)]
o += [dish(xs[6], 284, 26), dot(xs[6], 276, 1.4, OCH), t(xs[6], 306, "酱碟", 6.0, LG)]
o += [slips(xs[7] - 6, 282, 3, 8, 3), t(xs[7] - 6, 306, "文书", 6.0, LG)]
put(87, o)

# ---------- 88 ----------
o = base(88, "凡遗人弓者，张弓尚筋，弛弓尚角", "左弓张而筋上，右弓弛而角上；素巾中垂。", "张尚筋，弛尚角", "", "张弛")
o += [ln(50, 322, 710, 322, None, 0.9, BR)]
o += [bow(230, 300, 1.0, strung=True), t(230, 340, "张弓：筋面朝上", 6.3, LG)]
o += [bow(520, 300, 1.0, strung=False), t(520, 340, "弛弓：角面朝上", 6.3, LG)]
o += [p("M370,150 q0,80 0,150", stroke=BR, sw=0.8, dash="5 4")]
o += [ln(348, 150, 392, 150, None, 1.0, BR), t(370, 142, "素巾中垂", 6.2, LG)]
put(88, o)

# ---------- 89 ----------
o = base(89, "主人自受，由客之左", "上手执梢，下手托把；两手之间，弓身平直。", "受由其左，授受有方", "", "自受")
o += [ln(50, 322, 710, 322, None, 0.9, BR)]
o += [ln(180, 250, 580, 250, None, 3.0, INK), ln(180, 250, 180, 240, None, 1.2, INK)]
o += [dot(576, 250, 2.4, OCH)]
o += [hand(250, 232, 1.0, up=False), t(250, 208, "上：执梢，手背朝上", 6.2, LG)]
o += [hand(470, 274, 1.0, up=True, mirror=True), t(470, 300, "下：托把，手背朝下", 6.2, LG)]
o += [shoes(330, 322, 0.9), t(330, 344, "两足并立、足尖同向", 6.2, LG)]
put(89, o)

# ---------- 90 ----------
o = base(90, "进剑者左首", "三兵横置：锋刃一律向右，柄端一律向左。", "进兵者，首向左", "", "左首")
o += [wall(40, 700, 322, 56), table(70, 700, 290)]
# 剑：首左，锋右
o += [p("M150,286 L246,282 L246,286 L150,290 Z", PAPER, INK, 1.0)]
o += [ln(150, 280, 150, 292, None, 1.6, INK), ring(142, 286, 4.6, 0.9, INK)]
o += [t(200, 314, "剑：首左锋右", 6.2, LG)]
# 戈：柄左，横刃右后
o += [ln(360, 290, 470, 278, None, 1.8, BR)]
o += [p("M462,280 L486,268 L492,276 L470,286 Z", PAPER, INK, 1.0)]
o += [ln(462, 280, 470, 286, None, 1.4, OCH)]
o += [t(430, 314, "戈：横刃向右后", 6.2, LG)]
# 矛：柄尾左，矛尖右
o += [ln(540, 292, 636, 282, None, 1.8, BR)]
o += [p("M636,282 L664,274 L640,288 Z", PAPER, INK, 1.0)]
o += [t(600, 314, "矛：柄尾左，矛尖右", 6.2, LG)]
put(90, o)

# ---------- 91 ----------
o = base(91, "进几杖者拂之", "几有拭痕，杖端包布；中缰成圈，右犬绳与短绳。", "进几杖者，先拂之", "", "拂之")
o += [wall(40, 700, 322, 56), table(80, 690, 290)]
o += [ji_stand(200, 278, 1.0), t(200, 306, "几：有拭痕", 6.2, LG)]
o += [ln(300, 280, 296, 238, None, 1.6, BR), ln(296, 238, 306, 238, None, 3.2, BR)]
o += [t(300, 306, "杖：端包布", 6.2, LG)]
o += [coil(450, 276, 1.0), t(450, 306, "缰：绕成圈", 6.2, LG)]
o += [ln(560, 280, 620, 272, None, 1.2, BR), ring(556, 280, 5, 0.9, BR)]
o += [ln(640, 292, 660, 268, None, 1.0, BR)]
o += [t(600, 316, "犬绳 · 备用短绳", 6.2, LG)]
put(91, o)

# ---------- 92 ----------
o = base(92, "执禽者左首，饰羔雁者以缋", "左鸟首向左，托下垫布；右二器覆布，一素一绘云气。", "执禽左首，饰以缋", "", "左首")
o += [wall(40, 700, 322, 56), table(90, 680, 290)]
o += [rc(120, 284, 110, 6, PAPER, BR, 0.8)]
o += [birdwood(175, 278, 1.0)]
o += [t(175, 308, "鸟形木托：首向左", 6.2, LG)]
o += [birdstand(400, 288, 1.0, cloud=False), t(400, 308, "素布覆器", 6.2, LG)]
o += [birdstand(560, 288, 1.0, cloud=True), t(560, 308, "绘云气之布", 6.2, LG)]
put(92, o)

# ---------- 93 ----------
o = base(93, "受珠玉者以掬，受弓剑者以袂", "掬手承珠，袂上承剑，玉爵正立无沥。", "珠玉以掬，弓剑以袂", "", "掬袂")
o += [wall(40, 700, 322, 56), table(80, 690, 292)]
o += [rc(96, 276, 120, 6, PAPER, BR, 0.8)]
o += [hand(140, 272, 0.9, up=True), hand(186, 272, 0.9, up=True, mirror=True)]
o += [dot(163, 262, 3.4, "none").replace("/>", ' stroke="%s" stroke-width="0.9"/>' % OCH)]
o += [t(156, 300, "掬手承珠", 6.2, LG)]
o += [sleeve(380, 284, 1.6), ln(330, 276, 430, 268, None, 2.2, INK)]
o += [t(380, 306, "袂上承剑", 6.2, LG)]
o += [jue(580, 284, 1.4, full=False), ln(580 - 14, 284 - 24, 580 + 14, 284 - 24, None, 0.8, OCH)]
o += [t(580, 306, "玉爵正立，口净无沥", 6.2, LG)]
put(93, o)

print("ok 82-93")
