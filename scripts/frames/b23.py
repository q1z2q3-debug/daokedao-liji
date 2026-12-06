# -*- coding: utf-8 -*-
"""图一·故事图 补绘 第 22 批（课 298–309）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import (t, vs, ln, rc, p, dot, ring, hatch, shade, table, mat, wall, door, steps,
                 dou, gui, zu, jue, yu, slips, board, ju, PAPER, INK, OCH, BR, LG, LINE)
from scene import base, put


def fig_front(x, y, s=1.0):
    o = ring(x, y - 58 * s, 8.0 * s, 1.0, INK)
    o += ln(x, y - 50 * s, x, y - 44 * s, None, 0.9, INK)
    o += p(f"M{x-19*s:.1f},{y-43*s:.1f} L{x+19*s:.1f},{y-43*s:.1f} L{x+22*s:.1f},{y:.1f} L{x-22*s:.1f},{y:.1f} Z", PAPER, INK, 1.1)
    o += ln(x - 9 * s, y, x - 9 * s, y + 4 * s, None, 1.1, INK) + ln(x + 9 * s, y, x + 9 * s, y + 4 * s, None, 1.1, INK)
    return o


def fig_back(x, y, s=1.0):
    o = ring(x, y - 62 * s, 7.4 * s, 1.0, INK)
    o += dot(x + 4 * s, y - 70 * s, 3.2 * s, INK)
    o += p(f"M{x-17*s:.1f},{y-50*s:.1f} l{34*s:.1f},0 l{4*s:.1f},{30*s:.1f} l{-42*s:.1f},0 Z", PAPER, INK, 1.1)
    o += ln(x - 13 * s, y - 19 * s, x - 15 * s, y, None, 1.3, INK) + ln(x + 13 * s, y - 19 * s, x + 15 * s, y, None, 1.3, INK)
    return o


def fig_kneel(x, y, s=1.0):
    o = ring(x, y - 40 * s, 6.6 * s, 1.0, INK)
    o += ln(x, y - 33 * s, x, y - 28 * s, None, 0.9, INK)
    o += p(f"M{x-11*s:.1f},{y-28*s:.1f} l{22*s:.1f},0 l{4*s:.1f},{18*s:.1f} l{-30*s:.1f},0 Z", PAPER, INK, 1.1)
    o += ln(x - 13 * s, y - 10 * s, x - 22 * s, y, None, 1.3, INK)
    o += ln(x + 11 * s, y - 10 * s, x + 2 * s, y, None, 1.3, INK)
    return o


def fig_side(x, y, s=1.0, stride=14, lean=0.0, arm=8, dirx=1):
    o = ring(x + 7 * s * dirx, y - 56 * s, 6.4 * s, 1.0, INK)
    hip = (x + lean * s, y - 24 * s)
    o += ln(x + 4 * s * dirx, y - 50 * s, x + 1.5 * s * dirx, y - 38 * s, None, 2.2, INK)
    o += ln(x + 1.5 * s * dirx, y - 38 * s, hip[0], hip[1], None, 2.2, INK)
    o += ln(hip[0], hip[1], x - stride / 2 * s * dirx, y, None, 1.5, INK)
    o += ln(hip[0], hip[1], x + stride / 2 * s * dirx, y, None, 1.5, INK)
    o += ln(x + 3 * s * dirx, y - 38 * s, x + arm * s * dirx, y - 16 * s, None, 1.1, INK)
    return o


def tree(x, y, h=60):
    o = ln(x, y, x, y - h, None, 1.8, OCH)
    for (dx, dy, r) in ((-12, -0.9, 12), (12, -0.98, 13), (0, -1.06, 11)):
        o += '<ellipse cx="%.1f" cy="%.1f" rx="%d" ry="%d" fill="none" stroke="%s" stroke-width="0.9"/>' % (x + dx, y + dy * h, r, r * 0.8, LG)
    return o


def li(y, x1=100, x2=684, sw=1.1):
    return ln(x1, y, x2, y, None, sw, LG)


def ding(x, y, w=46, h=26, lid=False, och=False):
    o = p(f"M{x-w/2},{y-h*0.6} q0,{h*0.6:.0f} {w*0.18:.0f},{h*0.6:.0f} l{w*0.64:.0f},0 q{w*0.18:.0f},0 {w*0.18:.0f},{-h*0.6:.0f}", PAPER, INK, 1.3)
    o += ln(x - w / 2, y - h * 0.6, x + w / 2, y - h * 0.6, None, 1.4, INK)
    o += ln(x - w * 0.28, y, x - w * 0.3, y + 8, None, 1.2, BR) + ln(x + w * 0.28, y, x + w * 0.3, y + 8, None, 1.2, BR)
    o += p(f"M{x-w/2},{y-h*0.62} q-4,-8 2,-12", stroke=OCH if och else INK, sw=1.8)
    o += p(f"M{x+w/2},{y-h*0.62} q4,-8 -2,-12", stroke=OCH if och else INK, sw=1.8)
    if lid:
        o += p(f"M{x-w*0.46},{y-h*0.62} q{w*0.46},-12 {w*0.92},0", stroke=INK, sw=1.2)
        o += dot(x, y - h * 0.62 - 12, 2.4, INK)
    return o


def pot(x, y, w=26, h=34):
    o = p(f"M{x-w*0.3},{y-h} l0,{h*0.28:.0f} q-{w*0.3:.0f},{h*0.22:.0f} -{w*0.24:.0f},{h*0.5:.0f} q{w*0.1:.0f},{h*0.22:.0f} {w*0.54:.0f},0 q{w*0.06:.0f},{-h*0.28:.0f} -{w*0.24:.0f},{-h*0.5:.0f} l0,{-h*0.28:.0f}", stroke=INK, sw=1.2)
    o += ln(x - w * 0.3, y - h, x + w * 0.3, y - h, None, 1.4, OCH)
    return o


def silh(x, y, s=1.0):
    """背影高举物（剪影）"""
    o = dot(x, y - 30 * s, 4.2 * s, INK)
    o += p(f"M{x-6*s:.1f},{y-26*s:.1f} l{12*s:.1f},0 l{3*s:.1f},{26*s:.1f} l{-18*s:.1f},0 Z", INK, INK, 0.8)
    o += ln(x - 4 * s, y - 22 * s, x - 10 * s, y - 42 * s, None, 1.6, INK)
    o += ln(x + 4 * s, y - 22 * s, x + 10 * s, y - 42 * s, None, 1.6, INK)
    o += p(f"M{x-12*s:.1f},{y-44*s:.1f} l{24*s:.1f},0 l0,{8*s:.1f} l{-24*s:.1f},0 Z", PAPER, OCH, 1.4)
    return o


# ---------- 298 ----------
o = base(298, "生于我乎馆，死于我乎殡", "门外三行者在望，阶上长者引客，偏舍灯已点。", "馆殡", "", "馆殡")
o += [li(322)]
o += [ln(300, 322, 300, 186, None, 2.0, BR), ln(420, 322, 420, 186, None, 2.0, BR), ln(294, 186, 426, 186, None, 2.4, BR)]
o += [p("M300,186 l44,8 l0,128 l-44,-6 Z", PAPER, LG, 1.0)]
o += [ln(300, 312, 420, 312, None, 1.0, LG)]
# 门外三行者
o += [fig_back(150, 322, 0.76), fig_back(186, 322, 0.8), fig_back(224, 322, 0.78)]
for (bx, by) in ((136, 292), (172, 290), (210, 292)):
    o += [p(f"M{bx-12},{by} q0,-14 12,-14 q12,0 12,14 q0,8 -12,8 q-12,0 -12,-8 Z", PAPER, BR, 1.1)]
    o += [ln(bx - 8, by - 6, bx + 8, by - 6, None, 1.4, OCH)]
o += [ln(236, 292, 252, 252, None, 1.3, BR)]
# 阶上长者引客
o += [ln(300, 312, 420, 312, None, 1.0, LG), ln(300, 306, 420, 306, None, 0.8, LG)]
o += [fig_side(382, 306, 0.96, 8, 0, 28, -1), ln(370, 268, 330, 262, None, 1.1, INK)]
o += [ln(330, 262, 336, 268, None, 0.9, INK)]
# 偏舍与灯
o += [rc(540, 306, 140, 10, PAPER, BR, 1.2)]
o += [ln(540, 306, 540, 208, None, 1.6, BR), ln(680, 306, 680, 208, None, 1.6, BR), p("M532,208 L610,184 L688,208", stroke=BR, sw=2.0)]
o += [mat(580, 306, 70, 9)]
o += [ln(640, 306, 640, 276, None, 1.1, BR), p("M628,276 l24,0 l-5,10 l-14,0 Z", PAPER, LG, 1.0), dot(640, 290, 2.6, OCH), p("M640,284 q2,-4 0,-6", stroke=LG, sw=0.6)]
put(298, o)

# ---------- 299 ----------
o = base(299, "葬也者，藏也", "剖面上四重：土、椁、棺、衣形。", "藏", "", "四重")
o += [li(236, 100, 684, 1.2)]
for r in range(9):
    for c in range(28):
        o += [dot(124 + c * 13.4, 246 + r * 11.6, 0.9, LINE)]
o += [ln(120, 240, 500, 240, None, 1.0, BR), ln(120, 348, 500, 348, None, 1.0, BR)]
o += [ln(120, 240, 120, 348, None, 1.0, BR), ln(500, 240, 500, 348, None, 1.0, BR)]
o += [rc(150, 250, 320, 90, "none", BR, 1.6)]
o += [rc(176, 268, 268, 60, "none", BR, 1.3)]
o += [p("M226,318 q0,-42 28,-46 l66,0 q28,4 28,46 Z", PAPER, OCH, 1.6)]
o += [ln(228, 296, 346, 296, None, 0.6, LG)]
# 地面上右端小丘与小树
o += [p("M520,236 q46,-52 96,0 Z", PAPER, BR, 1.5)]
o += [ln(514, 236, 622, 236, None, 1.6, BR)]
for k in range(3):
    o += [p(f"M{540+k*22},{232} q8,-4 16,0", stroke=LG, sw=0.5)]
o += [tree(590, 194, 50)]
o += [ln(96, 236, 500, 236, None, 1.0, LG)]
put(299, o)

# ---------- 300 ----------
o = base(300, "封之若斧，一日而三斩板", "新坟如斧刃，夹板与绳犹在侧。", "若斧", "", "斧封")
o += [p("M96,286 q140,-10 300,-2 q140,10 290,-2", stroke=LG, sw=0.7), ln(96, 286, 684, 286, None, 0.8, LG)]
# 斧刃形新坟：底宽、两侧斜收、顶为长脊
o += [p("M296,284 L332,242 L500,242 L536,284 Z", PAPER, BR, 1.6)]
o += [p("M332,242 q40,-8 84,-6 q50,2 84,6", stroke=BR, sw=2.0)]
o += [p("M332,242 L296,284", stroke=OCH, sw=2.0), p("M500,242 L536,284", stroke=OCH, sw=2.0)]
o += [p("M336,246 q82,10 160,0", stroke=OCH, sw=1.2)]
for k in range(7):
    o += [p(f"M{306+k*32},{276} q12,-4 22,0", stroke=LG, sw=0.4)]
# 夹板与绳
o += [p("M552,282 l26,-52 l9,4 l-26,52 Z", PAPER, BR, 1.2), p("M582,284 l22,-46 l9,4 l-22,46 Z", PAPER, BR, 1.2)]
o += [p("M554,272 q22,6 36,-6", stroke=BR, sw=1.4), dot(580, 262, 2.2, OCH)]
# 左前士人背向仰视
o += [fig_back(250, 322, 1.0), p("M238,290 q0,-14 12,-14 q12,0 12,14 q0,9 -12,9 q-12,0 -12,-9 Z", PAPER, BR, 1.1), ln(240, 285, 254, 285, None, 1.2, LG)]
o += [dot(250, 251, 2.0, LG)]
# 右后指坟脊者
o += [fig_front(614, 300, 0.82), ln(600, 262, 566, 246, None, 1.1, INK), tree(648, 300, 70)]
# 远处三方而高、平而长、卑而广旧坟
o += [rc(150, 240, 24, 18, PAPER, LG, 0.9), ln(162, 240, 162, 226, None, 0.8, LG)]
o += [p("M186,258 l52,0 l0,-7 l-52,0 Z", PAPER, LG, 0.8)]
o += [p("M620,268 q22,-14 44,0 l0,6 l-44,0 Z", PAPER, LG, 0.8)]
put(300, o)

# ---------- 301 ----------
o = base(301, "妇人不葛带", "男浅细葛，女深粗麻；两带一比。", "不葛带", "", "两带")
o += [li(322)]
o += [ln(104, 322, 104, 196, None, 1.2, BR), ln(104, 196, 640, 196, None, 1.0, BR)]
o += [fig_front(300, 322, 1.15)]
o += [rc(268, 274, 66, 8, PAPER, BR, 1.0), ln(270, 276, 332, 276, None, 0.5, LG), ln(270, 280, 332, 280, None, 0.5, LG), dot(330, 278, 2.0, OCH)]
o += [fig_front(430, 322, 1.0)]
o += [rc(404, 282, 54, 10, PAPER, INK, 1.4), hatch(406, 284, 50, 7, 4, BR, 0.6), ln(404, 282, 458, 282, None, 1.6, OCH)]
o += ['<ellipse cx="366" cy="302" rx="30" ry="8" fill="none" stroke="%s" stroke-width="1.4"/>' % INK]
o += [p("M336,302 q2,14 30,14 q28,0 30,-14", stroke=INK, sw=1.2)]
o += ['<ellipse cx="366" cy="304" rx="24" ry="5.6" fill="none" stroke="%s" stroke-width="0.7"/>' % LG]
o += [p("M348,306 q18,4 36,0", stroke=LG, sw=0.5), p("M354,301 q12,3 24,0", stroke=LG, sw=0.4)]
put(301, o)

# ---------- 302 ----------
o = base(302, "有荐新，如朔奠", "三鼎一盂一果，右端空鼎盖半开。", "荐新", "", "荐新")
o += [li(324)]
# 西阶与柩
o += [p("M130,324 l0,-22 l120,0 l0,22", stroke=BR, sw=1.2), ln(130, 312, 250, 312, None, 0.7, LG)]
o += [p("M140,302 l0,-26 l100,0 l0,26 Z", PAPER, INK, 1.3), ln(140, 276, 240, 276, None, 1.6, BR)]
o += [ln(146, 284, 234, 284, None, 0.6, LG)]
# 案与祭器
o += [table(258, 604, 300, 8, 22)]
o += [ding(300, 300, 38, 22), ding(352, 300, 38, 22), ding(414, 300, 50, 28, och=True)]
o += ['<ellipse cx="466" cy="294" rx="17" ry="5" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
o += [p("M456,292 q-2,-8 5,-6 q4,-6 9,-2 q6,-2 9,6", stroke=INK, sw=0.8)]
o += [ding(534, 300, 38, 22, lid=True), ln(534, 278, 544, 268, None, 1.0, BR)]
# 跪坐举盂者（背向）
o += [fig_back(636, 344, 0.86)]
o += [p("M616,262 l0,-10 l42,0 l0,10 Z", PAPER, BR, 1.2), ln(616, 262, 658, 262, None, 1.8, OCH)]
o += [ln(622, 296, 618, 266, None, 1.1, INK), ln(650, 296, 654, 266, None, 1.1, INK)]
put(302, o)

# ---------- 303 ----------
o = base(303, "既葬，各以其服除", "五人各持丧服相隔，最左已叠于地。", "各除其服", "", "除服")
o += [p("M96,300 q140,-8 300,-2 q130,6 288,0", stroke=LG, sw=0.7), ln(96, 300, 684, 300, None, 0.9, LG)]


def cloth(x, y, w=26, h=26, och=False):
    o = ln(x, y, x, y + 8, None, 0.9, INK)
    o += p(f"M{x-w/2},{y+8} l{w},0 l0,{h-8} q-{w*0.2:.0f},6 -{w*0.35:.0f},0 q-{w*0.2:.0f},-6 -{w*0.3:.0f},0 q-{w*0.15:.0f},6 -{w*0.35:.0f},0 Z", PAPER, OCH if och else INK, 1.2)
    o += ln(x - w * 0.3, y + 14, x - w * 0.3, y + h, None, 0.4, LG)
    return o


# 最左：已脱叠于地
o += [fig_side(160, 300, 0.86, 8, 0, 8, 1)]
o += [p("M196,296 q22,-4 44,0 l0,8 q-22,4 -44,0 Z", PAPER, BR, 1.2), p("M200,290 q20,-4 40,0 l0,6 q-20,4 -40,0 Z", PAPER, BR, 1.0)]
o += [ln(196, 296, 240, 296, None, 1.6, OCH)]
# 四人各持丧服
for (x, sh, och) in ((262, 0.8, False), (350, 0.82, False), (438, 0.8, False), (526, 0.82, False)):
    o += [fig_side(x, 300, sh, 8, 0, 12, 1)]
    o += [cloth(x + 16, 300 - 48 * sh, 24, 26)]
# 最前衣色最重者
o += [fig_side(612, 300, 0.92, 10, 0, 6, -1)]
o += [cloth(596, 300 - 44, 28, 30)]
# 空箱
o += [p("M634,308 l44,-4 l0,14 l-44,4 Z", PAPER, BR, 1.3), ln(634, 308, 678, 304, None, 1.4, OCH), dot(676, 306, 2.0, OCH)]
put(303, o)

# ---------- 304 ----------
o = base(304, "池视重霤", "檐四注水四道，柳车垂帷覆笼。", "重霤", "", "重霤")
o += [li(320)]
# 左：屋檐与四道下注
o += [p("M118,250 L300,242", stroke=BR, sw=2.2)]
o += [p("M118,250 l0,4 l180,-4 l0,-4", stroke=BR, sw=1.0)]
o += [p("M118,254 l0,66", stroke=BR, sw=1.6), p("M298,246 l0,74", stroke=BR, sw=1.6)]
o += [p("M118,320 l180,0", stroke=LG, sw=1.0)]
for k, x in enumerate((160, 200, 240, 280)):
    o += [p(f"M{x},246 l-4,10 l8,0 Z", PAPER, BR, 1.0)]
    o += [ln(x, 256, x, 314, None, 0.9, LG), ln(x - 4, 258, x - 4, 300, None, 0.4, LG)]
o += [p("M280,300 q2,10 0,14", stroke=OCH, sw=1.8)]
o += [hatch(300, 300, 130, 16, 7, LG, 0.2)]
# 右：柳车（甲形盖 + 垂帷 + 竹笼）
o += [p("M404,266 L470,246 L540,266", stroke=BR, sw=1.8)]
o += [p("M410,266 l0,34 l124,0 l0,-34", stroke=BR, sw=1.4)]
o += [p("M410,268 q62,8 124,0", stroke=LG, sw=0.8)]
o += [p("M404,300 l0,4 l136,0 l0,-4", stroke=BR, sw=1.2)]
for k in range(5):
    o += [p(f"M{416+k*28},{300} q3,8 0,16", stroke=LG, sw=0.6)]
o += [ln(404, 300, 540, 300, None, 1.0, LG)]
for k in range(3):
    o += [rc(424 + k * 38, 282, 32, 18, "none", LG, 0.9), ln(428 + k * 38, 284, 452 + k * 38, 298, None, 0.4, LG)]
o += [ln(424, 282, 456, 282, None, 1.4, OCH)]
o += [ring(430, 320, 13, 1.4, BR), ring(520, 320, 13, 1.4, BR)]
o += [fig_side(368, 320, 0.9, 10, 0, 16, 1), ln(380, 278, 398, 272, None, 1.0, INK)]
put(304, o)

# ---------- 305 ----------
o = base(305, "君即位而为椑", "内棺素木，逐年一漆，椟与帛在其底。", "为椑", "", "岁漆")
o += [li(322)]
o += [ln(100, 322, 100, 194, None, 1.2, BR), ln(100, 194, 660, 194, None, 1.0, BR)]
o += [p("M180,322 l0,-64 l300,0 l0,64", stroke=INK, sw=1.6)]
o += [ln(174, 258, 486, 258, None, 2.0, BR), ln(180, 266, 480, 266, None, 0.7, LG)]
for k in range(4):
    o += [ln(180, 276 + k * 11, 480, 276 + k * 11, None, 0.5, LG)]
o += [ln(180, 266, 480, 266, None, 1.8, OCH)]
o += [p("M260,306 l34,0 l0,14 l-34,0 Z", PAPER, BR, 1.1), p("M310,308 q16,-6 30,0 l0,10 q-14,6 -30,0 Z", PAPER, BR, 1.1)]
o += [fig_front(150, 322, 0.94), ln(164, 280, 190, 272, None, 1.1, INK)]
o += [fig_back(530, 322, 0.9), p("M516,286 l16,0 l-2,-10 l-12,0 Z", PAPER, BR, 1.0), p("M520,276 l0,-10 l4,0 l0,10", stroke=BR, sw=1.2), dot(520, 284, 1.8, OCH)]
put(305, o)

# ---------- 306 ----------
o = base(306, "复、楔齿、缀足、饭、设饰、帷堂，并作", "帷垂至地中留一缝，堂下四人各持一物。", "并作", "", "并作")
o += [li(324)]
o += [ln(104, 324, 104, 184, None, 1.4, BR), ln(104, 184, 664, 184, None, 1.2, BR)]
o += [ln(104, 192, 664, 192, None, 1.0, BR)]
# 帷（两幅，中留一缝）
o += [p("M286,192 l0,124 l176,0 l0,-124", stroke=BR, sw=1.2)]
o += [p("M476,192 l0,124 l172,0 l0,-124", stroke=BR, sw=1.2)]
for k in range(7):
    o += [p(f"M{296+k*24},{194} q3,60 0,120", stroke=LG, sw=0.5)]
for k in range(6):
    o += [p(f"M{486+k*28},{194} q3,60 0,120", stroke=LG, sw=0.5)]
o += [ln(286, 316, 462, 316, None, 1.0, LG), ln(476, 316, 648, 316, None, 1.0, LG)]
o += [p("M286,208 q10,4 0,10", stroke=OCH, sw=1.8)]
# 帷后隐约：席与人影
o += [ln(300, 300, 420, 300, None, 0.6, LG), ln(300, 296, 420, 296, None, 0.5, LG)]
o += [dot(340, 268, 5.0, LG), p("M330,276 q10,-6 20,0", stroke=LG, sw=0.7)]
o += [dot(392, 272, 4.4, LG), p("M384,279 q8,-5 16,0", stroke=LG, sw=0.6)]
# 堂下四人各持一物
o += [fig_back(160, 324, 0.84), ln(160, 272, 148, 244, None, 1.0, INK), p("M134,230 l28,0 l0,14 l-28,0 Z", PAPER, BR, 1.1), ln(138, 230, 156, 226, None, 0.6, LG)]
o += [fig_front(224, 324, 0.8), ln(210, 268, 196, 248, None, 1.0, INK), p("M182,240 q-8,0 -8,6 q0,6 8,6 q8,0 8,-6 q0,-6 -8,-6 Z", PAPER, BR, 1.0), ln(190, 250, 206, 260, None, 1.2, BR), dot(182, 240, 1.6, OCH)]
o += [fig_side(504, 324, 0.82, 8, 0, 10, 1), p("M520,300 l32,0 l0,6 l-32,0 Z", PAPER, BR, 1.0), ln(524, 306, 524, 316, None, 0.8, BR), ln(548, 306, 548, 316, None, 0.8, BR)]
o += [fig_front(600, 324, 0.82), p("M586,292 q14,-6 28,0 l0,10 q-14,-6 -28,0 Z", PAPER, BR, 1.2), ln(586, 292, 614, 292, None, 0.8, LG), ln(586, 300, 578, 288, None, 1.0, INK), ln(614, 300, 622, 288, None, 1.0, INK)]
put(306, o)

# ---------- 307 ----------
o = base(307, "父兄命赴者", "阶上老者指授，使者持简，丧者伏席。", "命赴", "", "命赴")
o += [li(322)]
o += [ln(380, 322, 380, 190, None, 1.8, BR), ln(540, 322, 540, 190, None, 1.8, BR), ln(374, 190, 546, 190, None, 2.2, BR)]
o += [p("M380,190 l52,10 l0,122 l-52,-6 Z", PAPER, LG, 1.0)]
o += [ln(380, 310, 540, 310, None, 1.6, BR)]
o += [rc(380, 306, 160, 10, PAPER, BR, 1.0)]
# 老者指授
o += [fig_side(470, 306, 0.98, 8, 0, 26, 1), ln(482, 262, 526, 250, None, 1.2, INK)]
# 使者持简
o += [fig_front(600, 322, 0.9), ln(586, 274, 570, 240, None, 1.1, INK), p("M559,224 l9,-1 l2,20 l-9,1 Z", PAPER, BR, 1.3), ln(561, 228, 566, 228, None, 0.5, LG), ln(561, 233, 566, 233, None, 0.5, LG), dot(564, 244, 1.6, OCH)]
# 左侧丧者伏席
o += [mat(180, 320, 100, 14), p("M196,308 q0,-16 18,-18 l44,0 q18,2 18,18", stroke=INK, sw=1.3)]
o += [ring(192, 292, 6.0, 1.0, INK), ln(198, 298, 210, 306, None, 0.9, INK)]
o += ['<ellipse cx="300" cy="304" rx="13" ry="4.5" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
o += [p("M287,304 q2,10 13,10 q11,0 13,-10", stroke=INK, sw=1.1), p("M292,302 q8,3 16,0", stroke=LG, sw=0.5), dot(300, 300, 1.4, OCH)]
put(307, o)

# ---------- 308 ----------
o = base(308, "君复于小寝、大寝、小祖、大祖、库门、四郊", "六处高处各举一衣，自近而远。", "六复", "", "六复")
o += [p("M96,300 q150,-8 300,-2 q140,8 288,-2", stroke=LG, sw=0.7)]
o += [ln(96, 300, 684, 300, None, 0.9, LG)]
# 近：寝
o += [p("M120,300 l0,-46 l96,0 l0,46", stroke=BR, sw=1.4), p("M112,254 L168,232 L224,254", stroke=BR, sw=1.8)]
o += [silh(168, 232, 0.9)]
# 次：庙（更高）
o += [p("M250,300 l0,-58 l86,0 l0,58", stroke=BR, sw=1.3), p("M242,242 L293,214 L344,242", stroke=BR, sw=1.8)]
o += [silh(293, 214, 0.85)]
# 宫门与库门
o += [p("M380,300 l0,-52 l18,0 l0,-8 l22,0 l0,8 l18,0 l0,52", stroke=BR, sw=1.2)]
o += [p("M372,240 L409,224 L446,240", stroke=BR, sw=1.6)]
o += [silh(409, 224, 0.8)]
o += [p("M470,300 l0,-44 l70,0 l0,44", stroke=BR, sw=1.1), p("M464,256 L505,238 L546,256", stroke=BR, sw=1.6)]
o += [silh(505, 238, 0.78)]
# 郊野：两处高树与一人
o += [tree(600, 300, 44), silh(564, 300, 0.72)]
o += [tree(674, 300, 38), silh(638, 300, 0.66)]
o += [ln(560, 288, 690, 284, None, 0.5, LG), ln(560, 296, 690, 292, None, 0.4, LG)]
put(308, o)

# ---------- 309 ----------
o = base(309, "丧不剥奠也与", "左覆右敞，中一空鼎。", "不剥奠", "", "剥奠")
o += [li(318)]
o += [ln(104, 318, 104, 196, None, 1.2, BR), ln(104, 196, 660, 196, None, 1.0, BR)]
o += [table(150, 330, 300, 8, 22)]
o += [ding(200, 300, 46, 26, lid=True)]
o += [p("M262,300 q-8,-26 4,-26 l44,0 q12,0 4,26 Z", PAPER, INK, 1.2)]
o += [p("M256,274 q32,-10 60,0", stroke=OCH, sw=1.8), p("M256,274 q-6,10 -2,16", stroke=OCH, sw=1.2), p("M316,274 q6,10 2,16", stroke=OCH, sw=1.2)]
o += [dot(286, 270, 2.0, OCH)]
o += [table(420, 600, 300, 8, 22)]
o += [dou(452, 300, 0.62), dou(500, 300, 0.62), pot(556, 300, 26, 34)]
o += [ding(356, 314, 40, 22), ln(340, 314, 406, 314, None, 0.6, LG)]
o += [ln(110, 264, 330, 264, None, 1.2, LG), hatch(112, 264, 216, 8, 6, LG, 0.2)]
o += [ln(420, 262, 660, 262, None, 1.0, LG)]
put(309, o)

print("ok 298-309")
