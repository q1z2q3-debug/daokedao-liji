# -*- coding: utf-8 -*-
"""图一·故事图 补绘 第 14 批（课 202–213）。"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import (t, vs, ln, rc, p, dot, ring, hatch, shade, table, mat, wall, door, steps,
                 dou, gui, zu, jue, yu, slips, board, ju, PAPER, INK, OCH, BR, LG, LINE)
from scene import base, put


def tag(x, y, w=34, h=40, line=True, col=INK):
    o = rc(x - w / 2, y - h, w, h, PAPER, col, 1.1)
    if line:
        o += ln(x - w * 0.26, y - h * 0.5, x + w * 0.26, y - h * 0.5, None, 1.3, col)
    return o


def fig_front(x, y, s=1.0):
    o = ring(x, y - 58 * s, 8.0 * s, 1.0, INK)
    o += ln(x, y - 50 * s, x, y - 44 * s, None, 0.9, INK)
    o += ln(x - 19 * s, y - 43 * s, x + 19 * s, y - 43 * s, None, 1.6, INK)
    o += p(f"M{x-19*s:.1f},{y-43*s:.1f} L{x+19*s:.1f},{y-43*s:.1f} L{x+22*s:.1f},{y:.1f} L{x-22*s:.1f},{y:.1f} Z", PAPER, INK, 1.1)
    o += ln(x - 9 * s, y, x - 9 * s, y + 4 * s, None, 1.1, INK) + ln(x + 9 * s, y, x + 9 * s, y + 4 * s, None, 1.1, INK)
    return o


def fig_side(x, y, s=1.0, stride=16, lean=0.0, arm=8, dirx=1, bow=0.0):
    o = ring(x + 7 * s * dirx, y - 56 * s + bow, 6.4 * s, 1.0, INK)
    hip = (x + lean * s, y - 24 * s)
    o += ln(x + 4 * s * dirx, y - 50 * s + bow, x + 1.5 * s * dirx, y - 38 * s, None, 2.2, INK)
    o += ln(x + 1.5 * s * dirx, y - 38 * s, hip[0], hip[1], None, 2.2, INK)
    o += ln(hip[0], hip[1], x - stride / 2 * s * dirx, y, None, 1.5, INK)
    o += ln(hip[0], hip[1], x + stride / 2 * s * dirx, y, None, 1.5, INK)
    o += ln(x + 3 * s * dirx, y - 38 * s, x + arm * s * dirx, y - 16 * s, None, 1.1, INK)
    return o


def fig_kneel(x, y, s=1.0):
    """跪坐：头、背、屈腿、双手置膝。y 为膝着地。"""
    o = ring(x, y - 40 * s, 6.6 * s, 1.0, INK)
    o += ln(x, y - 33 * s, x, y - 28 * s, None, 0.9, INK)
    o += p(f"M{x-11*s:.1f},{y-28*s:.1f} l{22*s:.1f},0 l{4*s:.1f},{18*s:.1f} l{-30*s:.1f},0 Z", PAPER, INK, 1.1)
    o += ln(x - 13 * s, y - 10 * s, x - 22 * s, y, None, 1.3, INK)
    o += ln(x + 11 * s, y - 10 * s, x + 2 * s, y, None, 1.3, INK)
    o += ln(x - 9 * s, y - 8 * s, x - 2 * s, y - 2 * s, None, 1.0, INK) + ln(x + 9 * s, y - 8 * s, x + 2 * s, y - 2 * s, None, 1.0, INK)
    return o


def bowl(x, y, w=40, h=16, fill=PAPER, stroke=INK, sw=1.1):
    return p(f"M{x-w/2:.1f},{y:.1f} q{w/2:.1f},{h*1.9:.1f} {w:.1f},0 Z", fill, stroke, sw)


def mound(x, y, w=180, h=76, stroke=INK):
    return p(f"M{x-w/2:.1f},{y:.1f} q0,{-h:.1f} {w/2:.1f},{-h:.1f} q{w/2:.1f},0 {w/2:.1f},{h:.1f} Z", PAPER, stroke, 1.3)


def sheep(x, y, s=1.0):
    o = rc(x - 18 * s, y - 26 * s, 34 * s, 16 * s, PAPER, INK, 1.1, rx=7 * s)
    o += ring(x + 20 * s, y - 24 * s, 4.6 * s, 1.0, INK)
    o += p(f"M{x+18*s:.1f},{y-28*s:.1f} q{-2*s:.1f},{-4*s:.1f} {-6*s:.1f},{-2*s:.1f}", stroke=INK, sw=1.0)
    for dx in (-13, -5, 5, 12):
        o += ln(x + dx * s, y - 10 * s, x + dx * s, y, None, 1.2, INK)
    return o


def bird(x, y, s=1.0, tail=None, kind="goose"):
    """立鸟：身、颈、喙、双足；tail 给则可长尾（雉）。"""
    o = p(f"M{x-16*s:.1f},{y-16*s:.1f} q{8*s:.1f},{-10*s:.1f} {20*s:.1f},{-6*s:.1f} q{8*s:.1f},{4*s:.1f} {4*s:.1f},{8*s:.1f} q{-10*s:.1f},{4*s:.1f} {-24*s:.1f},{-2*s:.1f} Z", PAPER, INK, 1.1)
    o += ln(x + 8 * s, y - 20 * s, x + 12 * s, y - 34 * s, None, 1.4, INK)
    o += ring(x + 13 * s, y - 37 * s, 3.6 * s, 1.0, INK)
    o += ln(x + 16 * s, y - 37 * s, x + 22 * s, y - 36 * s, None, 1.1, INK)
    o += ln(x - 4 * s, y - 8 * s, x - 4 * s, y, None, 1.1, INK) + ln(x + 4 * s, y - 8 * s, x + 4 * s, y, None, 1.1, INK)
    if tail:
        o += p(f"M{x-16*s:.1f},{y-20*s:.1f} q{-16*s:.1f},{-4*s:.1f} {-22*s:.1f},{-22*s:.1f}", stroke=tail, sw=2.2)
    return o


def print_pair(x, y, s=1.0, col=LG):
    return (p(f"M{x:.1f},{y:.1f} q{3*s:.1f},{-4*s:.1f} {6*s:.1f},0 Z", stroke=col, sw=0.7)
            + p(f"M{x+9*s:.1f},{y-4*s:.1f} q{3*s:.1f},{-4*s:.1f} {6*s:.1f},0 Z", stroke=col, sw=0.7))


# ---------- 202 ----------
o = base(202, "凡挚，天子鬯", "六挚列案：卣、圭、羊、雁、雉、鸭；右几箭与臂衣。", "挚以见诚", "", "六挚")
o += [ln(110, 282, 640, 282, None, 3.0, BR), ln(128, 282, 128, 320, None, 1.4, BR), ln(622, 282, 622, 320, None, 1.4, BR)]
o += [p("M134,266 q0,-14 20,-14 q20,0 20,14 q0,12 -20,12 q-20,0 -20,-12 Z", PAPER, INK, 1.2),
      ln(134, 252, 174, 252, None, 1.4, INK), ln(148, 244, 160, 244, None, 1.8, INK),
      p("M136,240 q18,-14 36,0", stroke=INK, sw=1.3), ln(132, 282, 176, 282, None, 1.4, BR),
      ln(140, 278, 140, 282, None, 1.0, LG), ln(168, 278, 168, 282, None, 1.0, LG)]
o += [rc(212, 218, 16, 62, PAPER, BR, 1.2), ln(206, 282, 234, 282, None, 1.4, BR), dot(220, 224, 1.4, LG)]
o += [sheep(300, 282, 1.0)]
o += [bird(400, 282, 1.0, None, "goose")]
o += [bird(486, 282, 1.0, OCH, "pheasant")]
o += [bird(566, 282, 0.9, None, "duck")]
o += [rc(630, 250, 64, 8, PAPER, INK, 1.2), ln(638, 258, 638, 282, None, 1.2, BR), ln(686, 258, 686, 282, None, 1.2, BR)]
o += [ln(640, 240, 684, 240, None, 1.5, OCH), p("M684,240 l-8,3 l0,6 l8,3", stroke=OCH, sw=1.0)]
o += [p("M646,250 q0,-12 12,-12 q12,0 12,12 Z", PAPER, BR, 1.0)]
put(202, o)

# ---------- 203 ----------
o = base(203, "纳女，于天子曰备百姓", "门内一女使行礼，门外空；左几酒浆，右墙帚器。", "女家致之", "", "备百姓")
o += [ln(196, 172, 316, 172, None, 2.0, BR), ln(196, 172, 196, 306, None, 2.0, BR), ln(316, 172, 316, 306, None, 2.0, BR)]
o += [p("M196,172 L252,186 L252,306 L196,306 Z", PAPER, LG, 1.0), ln(252, 186, 252, 306, None, 1.2, BR)]
o += [ln(186, 306, 326, 306, None, 3.4, BR)]
o += [ln(326, 314, 700, 314, None, 1.2, BR)]
o += [ring(378, 246, 7.4, 1.0, INK), p("M369,255 L387,255 L394,290 L362,290 Z", PAPER, INK, 1.2)]
o += [p("M364,290 q14,4 28,0 l5,18 l-38,0 Z", PAPER, INK, 1.2)]
o += [ln(369, 262, 376, 274, None, 1.1, INK), ln(387, 262, 380, 274, None, 1.1, INK), p("M376,274 q4,4 8,0", stroke=INK, sw=1.1)]
o += [ln(362, 282, 394, 282, None, 2.4, OCH)]
o += [ln(370, 308, 364, 308, None, 1.3, INK), ln(386, 308, 392, 308, None, 1.3, INK)]
o += [ln(430, 284, 520, 284, None, 2.0, BR), ln(438, 284, 438, 314, None, 1.2, BR), ln(512, 284, 512, 314, None, 1.2, BR)]
o += [p("M456,284 q-4,-18 10,-19 q14,-1 12,12 q-2,7 -10,7 Z", PAPER, INK, 1.1), ln(466, 265, 464, 256, None, 1.3, INK)]
o += [p("M494,284 q-2,-13 8,-14 q10,0 9,9 q-1,5 -8,5 Z", PAPER, BR, 1.0)]
o += [ln(636, 312, 650, 244, None, 2.0, OCH)]
for k in range(6):
    o += [ln(626 + k * 4, 300, 620 + k * 4, 318, None, 0.8, BR)]
o += [ln(624, 300, 648, 302, None, 1.4, BR)]
o += [p("M596,314 q0,-16 10,-17 q10,0 10,17 Z", PAPER, INK, 1.1), ln(604, 298, 596, 290, None, 1.0, INK)]
o += [hatch(656, 310, 24, 3, 5, LG, 0.5)]
put(203, o)

# ---------- 204 ----------
o = base(204, "公仪仲子之丧，檀弓免焉", "门外一人著免面门，后者侧身相语。", "免而吊", "", "著免")
o += [ln(170, 316, 170, 166, None, 2.0, BR), ln(170, 166, 420, 166, None, 2.0, BR), ln(420, 166, 420, 316, None, 2.0, BR)]
o += [rc(212, 200, 96, 116, PAPER, LG, 1.0), ln(212, 200, 212, 316, None, 2.4, PAPER)]
o += [ln(308, 222, 308, 316, None, 1.0, BR)]
o += [fig_front(300, 300, 1.15)]
o += [ln(272, 244, 328, 244, None, 3.6, OCH), ln(272, 244, 264, 250, None, 1.6, OCH)]
o += [fig_side(478, 306, 1.0, 10, 0.3, 15, -1)]
o += [ln(470, 266, 442, 256, None, 1.2, INK)]
o += [ln(352, 200, 352, 300, "2 8", 0.5, LG)]
put(204, o)

# ---------- 205 ----------
o = base(205, "事亲有隐而无犯", "三区：就养、有方、心丧，中留空白。", "养与丧各有其方", "", "三事")
o += [ln(120, 286, 226, 286, None, 2.0, BR), ln(130, 286, 130, 314, None, 1.2, BR), ln(216, 286, 216, 314, None, 1.2, BR)]
o += [bowl(158, 270, 32, 12), ln(158, 266, 158, 258, None, 1.0, INK)]
o += [p("M190,286 l9,-22 l9,22 Z", PAPER, INK, 1.0), ln(199, 264, 199, 254, None, 1.4, BR)]
o += [p("M126,320 q4,-9 10,0 Z", PAPER, INK, 1.0), p("M140,320 q4,-9 10,0 Z", PAPER, INK, 1.0)]
o += [ln(300, 300, 410, 300, None, 2.0, BR), ln(310, 300, 310, 320, None, 1.2, BR), ln(400, 300, 400, 320, None, 1.2, BR)]
o += [slips(322, 276, 3, 10, 6, True), rc(376, 268, 13, 26, PAPER, INK, 1.0)]
o += [rc(424, 314, 26, 22, PAPER, BR, 1.1)]
o += [ln(500, 322, 660, 322, None, 1.6, BR), ln(500, 310, 660, 310, "2 5", 0.5, LG)]
o += [p("M556,318 q0,-30 30,-30 q30,0 30,30 Z", PAPER, INK, 1.2), ln(586, 288, 586, 318, None, 1.2, OCH),
      ln(550, 296, 586, 296, None, 1.0, BR), ln(586, 296, 622, 296, None, 1.0, BR)]
put(205, o)

# ---------- 206 ----------
o = base(206, "季武子成寝", "西阶下铲平之土；主东阶，客掩面未哭。", "入宫不敢哭", "", "成寝")
for k in range(3):
    x0 = 560 + k * 34
    o += [rc(x0, 300 - (k + 1) * 26, 124 - k * 34, 26, PAPER, BR, 1.0), ln(x0, 300 - (k + 1) * 26, 684 - k * 34, 300 - (k + 1) * 26, None, 1.6, BR)]
o += [ln(560, 300, 690, 300, None, 1.6, BR)]
o += [p("M436,300 L520,300 L516,282 L440,282 Z", "none", OCH, 1.2), hatch(440, 284, 74, 3, 12, OCH, 0.45)]
o += [fig_front(410, 300, 1.15)]
o += [ln(436, 256, 500, 284, None, 1.6, OCH), dot(504, 286, 2.4, OCH)]
o += [fig_front(292, 314, 0.8)]
o += [fig_front(230, 320, 0.74)]
o += [ln(230, 268, 246, 290, None, 2.0, BR), ln(212, 272, 248, 288, None, 2.0, BR)]
o += [ln(150, 300, 400, 300, None, 1.0, LG)]
put(206, o)

# ---------- 207 ----------
o = base(207, "子上之母死而不丧", "士人立而少年跪，中空一段；素帛未展。", "不为服", "", "不丧")
o += [ln(150, 158, 660, 158, None, 2.0, BR), ln(170, 158, 170, 314, None, 2.4, BR), ln(640, 158, 640, 314, None, 2.0, BR)]
o += [ln(170, 314, 640, 314, None, 1.2, BR)]
o += [fig_side(330, 314, 1.15, 10, 0.4, 9, 1)]
o += [fig_kneel(490, 314, 1.1)]
o += [rc(600, 180, 32, 104, PAPER, BR, 1.1), ln(598, 206, 632, 206, None, 1.6, OCH), ln(598, 258, 632, 258, None, 1.6, OCH)]
o += [p("M210,316 q50,8 96,0", stroke=LG, sw=0.8), p("M214,322 q40,6 80,0", stroke=LG, sw=0.6)]
o += [rc(596, 274, 44, 34, PAPER, INK, 1.1), rc(592, 266, 52, 10, PAPER, INK, 1.0)]
o += [hatch(466, 316, 34, 3, 6, OCH, 0.5)]
put(207, o)

# ---------- 208 ----------
o = base(208, "拜而后稽颡", "左先拜后颡，右先颡后拜；痕在而人同。", "先后之序", "", "拜稽")
o += [ln(380, 150, 380, 320, "4 4", 0.6, LG)]
o += [mat(120, 296, 130, 16), fig_kneel(196, 296, 1.0)]
o += [ln(178, 274, 158, 258, None, 1.1, INK), ln(214, 274, 234, 258, None, 1.1, INK), ln(190, 266, 202, 266, None, 1.0, INK)]
o += [hatch(238, 306, 34, 3, 6, OCH, 0.6), ln(238, 310, 272, 310, None, 0.8, OCH)]
o += [mat(430, 296, 130, 16)]
o += [p("M500,296 l0,-6", stroke=INK, sw=1.0), ring(500, 288, 8, 1.0, INK)]
o += [p("M474,300 q26,8 52,0", stroke=INK, sw=2.4), ln(482, 292, 518, 292, None, 1.0, INK)]
o += [hatch(430, 304, 36, 3, 6, OCH, 0.6)]
o += [hatch(524, 300, 24, 3, 5, LG, 0.5)]
put(208, o)

# ---------- 209 ----------
o = base(209, "孔子既得合葬于防", "新坟一道裂与一塌；履印自远而至。", "防墓崩", "", "防墓")
for k in range(9):
    o += [ln(120 + k * 62, 118, 108 + k * 62, 158, None, 0.4, LG)]
o += [mound(380, 302, 220, 74, INK)]
o += [p("M392,302 q8,-40 -2,-64", stroke=OCH, sw=2.0)]
o += [shade(398, 428, 288, 12, 0.55), ln(398, 288, 428, 288, None, 1.0, OCH)]
o += [rc(354, 306, 52, 10, PAPER, LG, 1.0)]
o += [ln(110, 318, 660, 318, None, 1.0, LG)]
for k in range(5):
    x, y = 120 + k * 34, 320 - k * 2
    o += [p(f"M{x-6:.1f},{y:.1f} a6,3 0 1,0 12,0 a6,3 0 1,0 -12,0", OCH, BR, 0.5), p(f"M{x+12:.1f},{y-7:.1f} a6,3 0 1,0 12,0 a6,3 0 1,0 -12,0", "none", BR, 0.6)]
for k in range(4):
    x, y = 552 + k * 34, 320 - k * 2
    o += [p(f"M{x-6:.1f},{y:.1f} a6,3 0 1,0 12,0 a6,3 0 1,0 -12,0", OCH, BR, 0.5), p(f"M{x+12:.1f},{y-7:.1f} a6,3 0 1,0 12,0 a6,3 0 1,0 -12,0", "none", BR, 0.6)]
o += [ln(110, 330, 660, 330, "2 6", 0.4, LG)]
put(209, o)

# ---------- 210 ----------
o = base(210, "孔子哭子路于中庭", "庭中一席有折痕；案上有器，案边湿痕。", "哭于中庭", "", "中庭")
o += [mat(330, 300, 170, 20)]
o += [p("M360,294 q10,-10 22,-4 q12,4 20,-2", stroke=LG, sw=1.0), p("M400,300 q10,-6 20,0", stroke=LG, sw=0.9)]
o += [ln(436, 286, 560, 286, None, 2.0, BR), ln(446, 286, 446, 314, None, 1.2, BR), ln(550, 286, 550, 314, None, 1.2, BR)]
o += [rc(462, 264, 44, 22, PAPER, INK, 1.1), rc(458, 256, 52, 9, PAPER, OCH, 1.2)]
o += [hatch(506, 306, 44, 4, 8, OCH, 0.55)]
o += [ln(140, 156, 140, 316, None, 2.0, BR), ln(140, 156, 208, 156, None, 2.0, BR), ln(208, 156, 208, 316, None, 1.2, BR)]
o += [p("M208,170 l38,10 l0,124 l-38,-6 Z", PAPER, LG, 1.0)]
o += [ln(150, 172, 250, 300, "2 8", 0.35, LG)]
o += [fig_side(178, 312, 1.0, 8, 0.2, 8, 1)]
put(210, o)

# ---------- 211 ----------
o = base(211, "朋友之墓，有宿草而不哭焉", "旧坟枯草倒伏，根土微露；路半掩。", "宿草则不哭", "", "宿草")
o += [mound(380, 306, 240, 60, BR)]
for k in range(20):
    x = 278 + k * 11
    top = 306 - 60 * math.sin(math.pi * (x - 260) / 240) * 0.92
    o += [p(f"M{x:.1f},{top+2:.1f} q3,-12 12,-15", stroke=BR, sw=0.9)]
for k in range(14):
    x = 292 + k * 13
    top = 306 - 52 * math.sin(math.pi * (x - 260) / 240)
    o += [p(f"M{x:.1f},{top+12:.1f} q2,-10 9,-12", stroke=LG, sw=0.7)]
o += [hatch(356, 296, 48, 4, 8, OCH, 0.55)]
o += [p("M470,308 q10,-8 22,-2 q10,4 18,-2", stroke=BR, sw=1.5), p("M486,300 l0,10", stroke=BR, sw=0.9)]
o += [p("M520,322 q60,4 110,-8", stroke=LG, sw=0.8)]
for k in range(8):
    o += [p(f"M{540 + k*13},{320} q4,-10 9,-13", stroke=LG, sw=0.6)]
put(211, o)

# ---------- 212 ----------
o = base(212, "丧三日而殡", "三段：衣衾、未盖之棺、空案一灯。", "三日而殡", "", "殡")
o += [rc(120, 256, 160, 18, PAPER, INK, 1.2), ln(130, 274, 130, 316, None, 1.4, BR), ln(270, 274, 270, 316, None, 1.4, BR)]
for k in range(3):
    o += [rc(140, 238 - k * 6, 110, 7, PAPER, BR, 1.0)]
o += [rc(292, 264, 40, 34, PAPER, INK, 1.1), ln(292, 280, 332, 280, None, 1.2, BR)]
o += [rc(430, 230, 130, 50, PAPER, INK, 1.4), ln(430, 246, 560, 246, None, 1.2, BR)]
o += [p("M454,262 q8,-10 18,0", stroke=BR, sw=1.1), ring(502, 268, 8, 1.0, LG), p("M524,262 q6,-8 12,0 q-6,6 -12,0", stroke=BR, sw=1.0)]
o += [p("M418,304 q16,-10 30,0 q-16,8 -30,0", stroke=BR, sw=1.0)]
o += [ln(590, 244, 660, 244, None, 2.0, BR), ln(600, 244, 600, 316, None, 1.2, BR), ln(650, 244, 650, 316, None, 1.2, BR)]
o += [p("M606,244 l0,-10 l16,0", stroke=BR, sw=1.2), p("M604,232 q8,-9 18,0 q-9,7 -18,0", stroke=OCH, sw=1.3)]
o += [rc(664, 292, 24, 24, PAPER, LG, 1.0)]
put(212, o)

# ---------- 213 ----------
o = base(213, "孔子少孤，不知其墓", "路中一棺覆赤帷，二索委地；行人指点。", "殡于路", "", "不知墓")
o += [ln(110, 210, 660, 210, None, 0.9, LG)]
o += [rc(270, 258, 160, 46, PAPER, INK, 1.3), rc(266, 246, 168, 14, PAPER, OCH, 1.3)]
o += [p("M282,304 q14,26 44,30", stroke=OCH, sw=1.6), p("M430,304 q-12,24 -36,28", stroke=OCH, sw=1.4)]
o += [ln(110, 316, 660, 316, None, 1.0, LG)]
o += [ln(590, 216, 590, 306, None, 1.4, BR), ln(590, 216, 700, 216, None, 1.2, BR), ln(590, 306, 700, 306, None, 1.2, BR),
      ln(640, 216, 640, 306, None, 1.0, LG), rc(586, 300, 28, 14, PAPER, LG, 1.0)]
o += [fig_side(190, 316, 0.95, 12, 0.2, 7, 1)]
o += [fig_side(240, 316, 0.95, 8, 0.2, 22, 1)]
o += [fig_side(510, 316, 0.9, 10, 0.2, 8, -1)]
o += [t(400, 340, "皆以为葬", 5.4, LG)]
put(213, o)

print("ok 202-213")
