# -*- coding: utf-8 -*-
"""图一·故事图 补绘 第 15 批（课 214–225）。"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import (t, vs, ln, rc, p, dot, ring, hatch, shade, table, mat, wall, door, steps,
                 dou, gui, zu, jue, yu, slips, board, ju, PAPER, INK, OCH, BR, LG, LINE)
from scene import base, put


def fig_front(x, y, s=1.0):
    o = ring(x, y - 58 * s, 8.0 * s, 1.0, INK)
    o += ln(x, y - 50 * s, x, y - 44 * s, None, 0.9, INK)
    o += ln(x - 19 * s, y - 43 * s, x + 19 * s, y - 43 * s, None, 1.6, INK)
    o += p(f"M{x-19*s:.1f},{y-43*s:.1f} L{x+19*s:.1f},{y-43*s:.1f} L{x+22*s:.1f},{y:.1f} L{x-22*s:.1f},{y:.1f} Z", PAPER, INK, 1.1)
    o += ln(x - 9 * s, y, x - 9 * s, y + 4 * s, None, 1.1, INK) + ln(x + 9 * s, y, x + 9 * s, y + 4 * s, None, 1.1, INK)
    return o


def fig_back(x, y, s=1.0):
    """背身跪坐：圆髻、肩、背、臀、足跟。"""
    o = ring(x, y - 62 * s, 7.4 * s, 1.0, INK)
    o += dot(x + 4 * s, y - 70 * s, 3.2 * s, INK)
    o += p(f"M{x-17*s:.1f},{y-50*s:.1f} l{34*s:.1f},0 l{4*s:.1f},{30*s:.1f} l{-42*s:.1f},0 Z", PAPER, INK, 1.1)
    o += ln(x - 21 * s, y - 20 * s, x - 27 * s, y - 2 * s, None, 1.3, INK) + ln(x + 21 * s, y - 20 * s, x + 27 * s, y - 2 * s, None, 1.3, INK)
    o += ln(x - 27 * s, y - 2 * s, x - 14 * s, y, None, 1.2, INK) + ln(x + 27 * s, y - 2 * s, x + 14 * s, y, None, 1.2, INK)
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


def fig_kneel(x, y, s=1.0):
    o = ring(x, y - 40 * s, 6.6 * s, 1.0, INK)
    o += ln(x, y - 33 * s, x, y - 28 * s, None, 0.9, INK)
    o += p(f"M{x-11*s:.1f},{y-28*s:.1f} l{22*s:.1f},0 l{4*s:.1f},{18*s:.1f} l{-30*s:.1f},0 Z", PAPER, INK, 1.1)
    o += ln(x - 13 * s, y - 10 * s, x - 22 * s, y, None, 1.3, INK)
    o += ln(x + 11 * s, y - 10 * s, x + 2 * s, y, None, 1.3, INK)
    o += ln(x - 9 * s, y - 8 * s, x - 2 * s, y - 2 * s, None, 1.0, INK)
    return o


def coffin(x, y, w=80, h=34, lid=False):
    o = rc(x - w / 2, y - h, w, h, PAPER, INK, 1.3)
    if lid:
        o += ln(x - w / 2, y - h + 7, x + w / 2, y - h + 7, None, 1.2, BR)
    return o


def urn(x, y, w=54, h=60):
    return p(f"M{x-w/2:.1f},{y:.1f} q0,{-h:.1f} {w/2:.1f},{-h:.1f} q{w/2:.1f},0 {w/2:.1f},{h:.1f} Z", PAPER, INK, 1.2)


def brick(x, y, w, h):
    """砖层：交错短砖缝。"""
    o = rc(x, y, w, h, PAPER, BR, 1.1)
    rows_ = 3
    for r in range(1, rows_):
        yy = y + h * r / rows_
        o += ln(x, yy, x + w, yy, None, 0.6, BR)
    for r in range(rows_):
        yy = y + h * r / rows_
        n = 3 if r % 2 == 0 else 2
        for k in range(1, n + 1):
            xx = x + w * k / (n + 1)
            o += ln(xx, yy, xx, yy + h / rows_, None, 0.6, BR)
    return o


def qin(x, y, w=130):
    o = p(f"M{x-w/2:.1f},{y:.1f} q{w*0.1:.1f},{-10:.1f} {w/2:.1f},{-10:.1f} q{w*0.4:.1f},0 {w/2:.1f},{10:.1f} Z", PAPER, INK, 1.2)
    for k in range(3):
        o += ln(x - w / 2 + 8, y - 6 + k * 2, x + w / 2 - 8, y - 6 + k * 2, None, 0.4, LG)
    return o


def sheng(x, y, n=9):
    o = p(f"M{x-16:.1f},{y:.1f} l6,-26 l20,0 l6,26 Z", PAPER, BR, 1.1)
    for k in range(n):
        o += ln(x - 12 + k * 3, y - 4, x - 6 + k * 2, y - 40, None, 1.0, BR)
    return o


# ---------- 214 ----------
o = base(214, "有虞氏瓦棺，夏后氏堲周", "四葬器层数递增，末具前一小瓦棺。", "葬以世降", "", "四葬")
o += [ln(110, 300, 660, 300, None, 1.2, LG)]
# 一 瓦棺
o += [p("M148,300 q0,-54 26,-54 q26,0 26,54 Z", PAPER, INK, 1.3), ln(144, 248, 204, 248, None, 1.6, INK)]
o += [hatch(150, 290, 52, 3, 6, LG, 0.4)]
# 二 瓦棺＋堲周
o += [brick(262, 238, 80, 62), p("M278,300 q0,-50 24,-50 q24,0 24,50 Z", PAPER, INK, 1.2), ln(272, 250, 332, 250, None, 1.2, BR)]
# 三 棺＋椁（二重木）
o += [p("M392,300 q0,-56 52,-56 q52,0 52,56 Z", PAPER, BR, 1.3)]
o += [p("M416,300 q0,-38 28,-38 q28,0 28,38 Z", PAPER, INK, 1.2)]
o += [ln(416, 264, 472, 264, None, 1.0, BR)]
o += [ln(400, 292, 400, 258, None, 0.4, LG), ln(488, 292, 488, 258, None, 0.4, LG)]
# 四 棺＋椁＋帷＋二翣
o += [p("M544,300 q0,-56 52,-56 q52,0 52,56 Z", PAPER, BR, 1.3)]
o += [p("M568,300 q0,-38 28,-38 q28,0 28,38 Z", PAPER, INK, 1.2)]
o += [ln(568, 264, 624, 264, None, 1.0, BR)]
o += [p("M530,238 q28,9 56,0 q28,-9 56,0", stroke=LG, sw=1.2), p("M530,238 l0,54", stroke=LG, sw=0.9), p("M642,238 l0,54", stroke=LG, sw=0.9)]
for xx in (520, 672):
    o += [ln(xx, 300, xx, 214, None, 1.8, OCH), p(f"M{xx},214 q-13,-9 -17,-25 q15,-3 21,10 q6,-13 19,-9 q-1,17 -11,24 Z", PAPER, LG, 1.0)]
# 小瓦棺
o += [p("M684,320 q0,-26 13,-26 q13,0 13,26 Z", PAPER, INK, 1.1), ln(682, 296, 712, 296, None, 1.2, INK), t(697, 334, "殇棺", 5.2, LG)]
put(214, o)

# ---------- 215 ----------
o = base(215, "夏后氏尚黑", "三室同制：左暗、中白、右赤；各一棺一牲。", "三代异尚", "", "尚黑")
for i, x in enumerate((175, 380, 590)):
    o += [ln(x - 92, 172, x - 92, 300, None, 1.4, BR), ln(x - 92, 172, x + 92, 172, None, 1.4, BR), ln(x + 92, 172, x + 92, 300, None, 1.4, BR), ln(x - 92, 300, x + 92, 300, None, 1.2, BR)]
    o += [rc(x - 40, 264, 80, 36, PAPER, INK, 1.2)]
o += ['<rect x="83" y="172" width="184" height="128" fill="%s" opacity="0.08"/>' % INK]
o += [p("M104,282 l0,-10 l12,0", stroke=BR, sw=1.0), p("M102,264 q7,-7 14,0 q-7,5 -14,0", stroke=OCH, sw=1.2)]
o += [p("M146,300 q4,-22 18,-22 q14,0 16,22 Z", INK, INK, 1.0), ln(164, 278, 162, 270, None, 1.4, INK)]
o += [ln(312, 180, 336, 236, "2 5", 0.5, LG), ln(348, 178, 372, 236, "2 5", 0.5, LG), ln(384, 180, 408, 236, "2 5", 0.5, LG)]
o += [p("M356,300 q4,-18 14,-18 q10,0 12,18 Z", PAPER, INK, 1.2), ln(370, 282, 368, 274, None, 1.2, INK)]
o += [ln(490, 206, 606, 300, None, 2.0, OCH), ln(484, 198, 500, 214, None, 1.0, OCH)]
o += [p("M566,300 q4,-22 20,-22 q18,0 20,22 Z", PAPER, OCH, 1.3), ln(586, 278, 584, 268, None, 1.4, OCH)]
o += [t(175, 322, "尚黑：牲黑，室暗", 5.4, LG), t(380, 322, "尚白：牲白，室明", 5.4, LG), t(590, 322, "尚赤：牲赤，光斜", 5.4, LG)]
put(215, o)

# ---------- 216 ----------
o = base(216, "穆公之母卒", "棺覆缯帛有斧纹；左几碗粥，右席留跪痕。", "居丧之馈", "", "缯帛")
o += [p("M318,286 L482,286 L470,222 L330,222 Z", PAPER, INK, 1.4)]
o += [p("M306,220 q44,-8 88,0 q44,8 88,0 l0,-8 q-44,8 -88,0 q-44,-8 -88,0 Z", PAPER, LG, 1.0)]
o += [p("M312,222 q-4,26 2,50", stroke=LG, sw=0.9), p("M488,222 q4,26 -2,50", stroke=LG, sw=0.9)]
for k in range(4):
    o += [ln(324 + k * 4, 234 + k * 14, 476 - k * 4, 234 + k * 14, None, 0.35, LG)]
o += [p("M394,250 l12,8 l-16,0 Z", PAPER, OCH, 1.3), ln(388, 258, 412, 258, None, 1.4, OCH)]
o += [table(150, 246, 286, 8, 26)]
o += [p("M172,270 q0,-14 14,-14 q14,0 14,14 Z", PAPER, INK, 1.1), ln(168, 272, 208, 272, None, 1.4, OCH)]
o += [ln(214, 286, 238, 278, None, 1.0, BR), ln(218, 288, 242, 280, None, 0.8, BR)]
o += [mat(552, 302, 120, 16)]
o += [p("M588,298 q12,-8 24,0 q-12,6 -24,0", stroke=BR, sw=1.4), p("M582,296 q18,-10 36,0", stroke=LG, sw=0.7)]
o += [ln(122, 296, 122, 168, None, 1.4, BR), ln(122, 168, 152, 168, None, 1.2, BR), ln(152, 168, 208, 250, "2 6", 0.4, LG)]
put(216, o)

# ---------- 217 ----------
o = base(217, "晋献公将杀其世子申生", "世子独跪庭中；弟后在劝，侍从退于柱；地有牛绳。", "死不避", "", "世子")
o += [ln(120, 300, 660, 300, None, 1.2, LG)]
o += [fig_kneel(350, 300, 1.25)]
o += [fig_front(452, 320, 0.92)]
o += [ln(438, 272, 408, 284, None, 1.2, INK)]
o += [fig_front(596, 326, 0.72)]
o += [ln(560, 190, 560, 300, None, 1.6, BR), ln(560, 190, 600, 190, None, 1.4, BR)]
o += [p("M620,200 l0,100 l50,0 l0,-100 Z", PAPER, INK, 1.1), ln(620, 232, 670, 232, None, 1.4, OCH)]
o += [p("M420,306 q26,-6 34,10 q-18,10 -34,-2 q-6,-6 0,-8 Z", "none", OCH, 1.6), p("M430,308 q10,2 16,6", stroke=OCH, sw=1.0)]
put(217, o)

# ---------- 218 ----------
o = base(218, "鲁人有朝祥而莫歌者", "左朝：琴与旧缟；右暮：灯与空觞。", "朝祥暮歌", "", "朝暮")
o += [ln(378, 160, 378, 312, "3 6", 0.6, LG)]
o += [table(120, 262, 282, 8, 26)]
o += [qin(191, 272, 118), dot(150, 272, 1.6, INK), dot(232, 268, 1.6, INK)]
o += [mat(292, 300, 74, 14)]
o += [rc(306, 274, 44, 24, PAPER, LG, 1.1), ln(306, 286, 350, 286, None, 0.7, LG), ln(328, 274, 328, 298, None, 0.5, LG)]
o += [table(422, 566, 292, 8, 24)]
o += [ln(462, 292, 462, 274, None, 1.2, BR), p("M452,274 q10,10 20,0 Z", PAPER, BR, 1.1), p("M462,272 q-4,-7 0,-11 q5,4 1,9", stroke=OCH, sw=1.3)]
o += [jue(534, 284, 0.85)]
o += [ln(428, 310, 566, 310, None, 1.0, LG)]
for k in range(4):
    o += [rc(438 + k * 26, 312, 18, 5, PAPER, BR, 0.8)]
put(218, o)

# ---------- 219 ----------
o = base(219, "鲁庄公及宋人战于乘丘", "覆车、卸鞍之马、箭伤；圉人蹲而取矢。", "战余", "", "乘丘")
o += [ln(110, 310, 660, 310, None, 1.0, LG)]
# 覆车：箱侧翻，一轮立一轮倒，辕断
o += [p("M146,258 L268,244 L268,284 L146,298 Z", PAPER, INK, 1.2)]
o += [ln(152, 270, 262, 258, None, 0.5, LG), ln(152, 284, 262, 272, None, 0.5, LG)]
o += [ring(256, 286, 23, 1.6, BR), dot(256, 286, 3, PAPER), ln(256, 286, 256, 310, None, 0.7, BR)]
o += ['<ellipse cx="176" cy="306" rx="26" ry="7" fill="none" stroke="%s" stroke-width="1.6"/>' % BR]
o += ['<ellipse cx="176" cy="306" rx="7" ry="2" fill="none" stroke="%s" stroke-width="0.8"/>' % BR]
o += [ln(146, 268, 108, 250, None, 1.4, BR), ln(122, 258, 106, 262, None, 1.0, BR)]
# 卸鞍之马
o += [rc(376, 252, 112, 34, PAPER, INK, 1.3, 12)]
o += [p("M478,284 L492,242 Q496,232 506,231 L524,235 Q536,239 536,248 Q536,255 526,255 L514,252 L500,284 Z", PAPER, INK, 1.3)]
o += [ln(516, 231, 514, 222, None, 1.2, INK), dot(520, 244, 1.3, INK)]
o += [dot(516, 246, 1.4, INK)]
o += [ln(386, 286, 384, 310, None, 1.5, INK), ln(400, 286, 400, 310, None, 1.5, INK), ln(470, 286, 472, 310, None, 1.5, INK), ln(482, 286, 484, 310, None, 1.5, INK)]
o += [p("M374,260 q-14,12 -12,26", stroke=INK, sw=1.2)]
o += [ln(448, 256, 436, 250, None, 1.0, OCH), p("M442,258 l8,-4 l0,8 Z", PAPER, OCH, 1.1)]
# 圉人
o += [fig_kneel(556, 310, 1.05), ln(544, 294, 498, 284, None, 1.2, INK), dot(496, 284, 1.6, INK)]
o += ['<ellipse cx="512" cy="308" rx="12" ry="3.6" fill="none" stroke="%s" stroke-width="1.0"/>' % BR]
o += [p("M470,290 q100,-6 200,2", stroke=LG, sw=0.6), p("M120,270 q110,-22 240,-6", stroke=LG, sw=0.7)]
# 远处断旗
o += [p("M600,232 q24,8 28,20", stroke=OCH, sw=2.0), ln(600, 232, 600, 310, None, 1.8, BR)]
put(219, o)

# ---------- 220 ----------
o = base(220, "曾子寝疾", "席有彩画；床下跪者一，床尾坐者二，墙角执烛者。", "疾革", "", "寝疾")
o += [rc(300, 236, 170, 44, PAPER, INK, 1.3), ln(308, 248, 462, 248, None, 1.0, OCH), ln(308, 268, 462, 268, None, 0.9, LG)]
o += [ln(310, 280, 310, 300, None, 1.4, BR), ln(460, 280, 460, 300, None, 1.4, BR)]
o += [fig_kneel(268, 302, 0.86)]
o += [fig_kneel(500, 300, 0.8), fig_kneel(548, 302, 0.7)]
o += [fig_front(624, 300, 0.7)]
o += [p("M602,252 l10,-14", stroke=BR, sw=1.4), p("M600,238 q6,-8 12,0 q-6,6 -12,0", stroke=OCH, sw=1.4)]
o += [p("M252,306 q16,-8 30,0 q-16,8 -30,0", stroke=BR, sw=1.0)]
o += [shade(120, 700, 176, 12, 0.25)]
put(220, o)

# ---------- 221 ----------
o = base(221, "始死充充如有穷", "五小幅同室异时：伏、殡、望、支颐、空琴。", "哀有渐", "", "五时")
o += [ln(126, 164, 660, 164, None, 1.2, BR), ln(126, 296, 660, 296, None, 1.2, BR)]
for k in range(5):
    o += [ln(126 + k * 107, 164, 126 + k * 107, 296, None, 1.0, BR)]
for k in range(5):
    c = 180 + k * 107
    if k == 0:
        o += [mat(c - 30, 292, 62, 10), rc(c - 20, 280, 38, 10, PAPER, INK, 1.1, 5), ring(c - 26, 284, 4.6, 0.9, INK)]
        o += [ln(c + 18, 282, c + 25, 278, None, 1.1, INK), ln(c + 18, 288, c + 25, 290, None, 1.1, INK), ln(c - 14, 288, c - 20, 292, None, 1.0, INK)]
    elif k == 1:
        o += [coffin(c + 12, 286, 40, 22, True), fig_kneel(c - 22, 292, 0.6)]
    elif k == 2:
        o += [fig_front(c, 292, 0.6), p(f"M{c-16},266 q10,-10 22,-4", stroke=BR, sw=1.0)]
    elif k == 3:
        o += [fig_kneel(c, 292, 0.64), p(f"M{c+2},262 q8,-6 14,0", stroke=INK, sw=1.4)]
    else:
        o += [fig_kneel(c - 14, 292, 0.64), qin(c + 16, 284, 40), dot(c + 2, 278, 1.4, OCH)]
put(221, o)

# ---------- 222 ----------
o = base(222, "邾娄复之以矢", "上：门外断矢破衣，妇人独立；下：门内狼藉，众妇持帛。", "复而不生", "", "复矢")
# 上：门外
o += [ln(196, 178, 196, 244, None, 2.0, BR), ln(288, 178, 288, 244, None, 2.0, BR), ln(190, 178, 294, 178, None, 2.4, BR), ln(190, 178, 190, 244, None, 1.0, BR)]
o += [ln(128, 244, 560, 244, None, 1.2, LG)]
for k in range(7):
    x = 140 + k * 30
    o += [ln(x, 238, x + 13, 244, None, 1.1, LG), p(f"M{x+9},236 l6,-2 l-1,5 Z", PAPER, LG, 0.8)]
o += [p("M150,242 q12,-8 24,-2 q-6,6 -24,2", stroke=LG, sw=0.9)]
o += [fig_front(352, 244, 0.78)]
o += [p("M468,232 l30,-8 l30,8 Z", PAPER, LG, 1.0), ln(468, 232, 528, 232, None, 0.9, LG)]
o += [p("M486,196 q6,-14 2,-26", stroke=OCH, sw=0.8), p("M492,192 q8,-12 6,-24", stroke=OCH, sw=0.6)]
o += [ln(120, 258, 660, 258, "2 6", 0.5, LG)]
# 下：门内
o += [ln(196, 266, 196, 302, None, 2.0, BR), ln(288, 266, 288, 302, None, 2.0, BR)]
o += [ln(120, 302, 660, 302, None, 1.4, BR)]
o += [p("M140,298 q54,7 108,-2", stroke=LG, sw=0.8), p("M430,300 q46,4 96,-2", stroke=LG, sw=0.7)]
o += [ln(556, 302, 566, 240, None, 2.0, BR), p("M558,246 q16,10 20,18", stroke=OCH, sw=1.8)]
for k in range(4):
    x = 336 + k * 60
    o += [fig_front(x, 302, 0.6), rc(x - 10, 268, 20, 12, PAPER, LG, 1.0), dot(x, 280, 1.4, LG)]
put(222, o)

# ---------- 223 ----------
o = base(223, "南宫縚之妻之姑之丧", "妇人背坐，髻后垂布；几上榛笄、素布、旧栉。", "服以饰哀", "", "榛笄")
o += [mat(342, 302, 104, 15)]
o += [fig_back(392, 302, 1.45)]
o += [ln(402, 238, 414, 272, None, 2.2, OCH)]
o += [table(536, 664, 288, 8, 26)]
o += [ln(552, 280, 590, 274, None, 2.4, BR), dot(592, 273, 2.2, OCH)]
o += [rc(604, 270, 24, 14, PAPER, LG, 1.0)]
o += [rc(640, 272, 10, 18, PAPER, BR, 1.0), ln(642, 274, 642, 288, None, 0.5, BR), ln(645, 274, 645, 288, None, 0.5, BR), ln(648, 274, 648, 288, None, 0.5, BR)]
o += [p("M600,168 l28,44", stroke=LG, sw=0.5), p("M612,162 l22,36", stroke=LG, sw=0.4)]
put(223, o)

# ---------- 224 ----------
o = base(224, "孟献子禫，县而不乐，比御而不入", "钟磬在架无人；内室半掩；大夫背手而立。", "县而不乐", "", "禫")
o += [ln(150, 200, 430, 200, None, 2.2, BR), ln(150, 200, 150, 296, None, 1.6, BR), ln(430, 200, 430, 296, None, 1.6, BR)]
for k in range(4):
    o += [ln(178 + k * 66, 200, 178 + k * 66, 216, None, 1.0, BR), p(f"M{166+k*66},216 q12,12 24,0 Z", PAPER, INK, 1.5)]
o += [p("M410,216 q10,14 20,0 Z", PAPER, LG, 1.3)]
o += [ln(160, 202, 420, 202, None, 3.2, OCH)]
o += [ln(470, 176, 470, 300, None, 1.6, BR), ln(470, 176, 640, 176, None, 1.6, BR), ln(640, 176, 640, 300, None, 1.6, BR)]
o += [p("M470,232 l34,12 l0,56 l-34,-10 Z", PAPER, LG, 1.0)]
o += [rc(512, 262, 92, 20, PAPER, INK, 1.1), ln(512, 272, 604, 272, None, 1.0, LG)]
o += [fig_side(250, 300, 1.1, 6, 0.2, 6, 1)]
o += [ln(244, 262, 232, 278, None, 1.2, INK), ln(256, 262, 268, 278, None, 1.2, INK)]
o += [table(120, 180, 292, 8, 20)]
o += [p("M138,286 q-2,-16 10,-17 q12,0 11,12 q-1,6 -9,6 Z", PAPER, INK, 1.1), rc(142, 266, 12, 6, PAPER, OCH, 1.2)]
put(224, o)

# ---------- 225 ----------
o = base(225, "孔子既祥，五日弹琴而不成声", "空堂：素琴一弦松，笙在架，空爵；光落其间。", "情未及声", "", "不成声")
o += [table(180, 330, 282, 9, 30)]
o += [p("M184,272 L312,264 L314,276 L186,284 Z", PAPER, INK, 1.3)]
for k in range(4):
    o += [ln(188, 272 + k * 2.6, 310, 264 + k * 2.6, None, 0.35, LG)]
o += [dot(196, 280, 1.6, INK), dot(300, 272, 1.6, INK)]
o += [p("M196,274 Q248,296 300,270", stroke=OCH, sw=1.2)]
o += [mat(200, 306, 150, 16), ln(210, 306, 340, 306, "2 6", 0.5, LG)]
o += [ln(470, 296, 600, 296, None, 2.0, BR), ln(480, 296, 480, 316, None, 1.2, BR), ln(590, 296, 590, 316, None, 1.2, BR)]
o += [sheng(520, 292)]
o += [jue(620, 292, 0.8)]
o += [rc(430, 160, 62, 54, PAPER, BR, 1.2), ln(461, 160, 461, 214, None, 1.0, BR), ln(430, 187, 492, 187, None, 1.0, BR)]
o += [ln(438, 214, 470, 268, "1 5", 0.5, LG), ln(462, 214, 502, 266, "1 5", 0.5, LG)]
o += [shade(150, 380, 200, 10, 0.2), shade(420, 660, 200, 10, 0.12)]
o += [ln(470, 292, 600, 292, None, 2.4, OCH)]
put(225, o)

print("ok 214-225")
