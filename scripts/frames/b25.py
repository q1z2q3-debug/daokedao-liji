# -*- coding: utf-8 -*-
"""图一·故事图 补绘 第 24 批（课 322–333）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import (t, vs, ln, rc, p, dot, ring, hatch, shade, table, mat, wall, door, steps,
                 dou, gui, zu, jue, yu, slips, board, ju, PAPER, INK, OCH, BR, LG, LINE)
from scene import base, put


def fig_back(x, y, s=1.0):
    o = ring(x, y - 62 * s, 7.4 * s, 1.0, INK)
    o += dot(x + 4 * s, y - 70 * s, 3.2 * s, INK)
    o += p(f"M{x-17*s:.1f},{y-50*s:.1f} l{34*s:.1f},0 l{4*s:.1f},{30*s:.1f} l{-42*s:.1f},0 Z", PAPER, INK, 1.1)
    o += ln(x - 13 * s, y - 19 * s, x - 15 * s, y, None, 1.3, INK) + ln(x + 13 * s, y - 19 * s, x + 15 * s, y, None, 1.3, INK)
    return o


def fig_side(x, y, s=1.0, stride=10, lean=0, arm=10, dirx=1):
    o = ring(x + 7 * s * dirx, y - 56 * s, 6.4 * s, 1.0, INK)
    o += ln(x + 4 * s * dirx, y - 50 * s, x + 1.5 * s * dirx, y - 38 * s, None, 2.2, INK)
    o += ln(x + 1.5 * s * dirx, y - 38 * s, x + lean * s, y - 24 * s, None, 2.2, INK)
    o += ln(x + lean * s, y - 24 * s, x - stride / 2 * s * dirx, y, None, 1.5, INK)
    o += ln(x + lean * s, y - 24 * s, x + stride / 2 * s * dirx, y, None, 1.5, INK)
    o += ln(x + 3 * s * dirx, y - 38 * s, x + arm * s * dirx, y - 18 * s, None, 1.1, INK)
    return o


def garb(x, y, w=70, h=110, fill=PAPER, stroke=INK, collar=None, coars=0):
    o = p(f"M{x-w*0.30:.1f},{y-h*0.72:.1f} L{x+w*0.30:.1f},{y-h*0.72:.1f} "
          f"L{x+w*0.39:.1f},{y:.1f} L{x-w*0.39:.1f},{y:.1f} Z", fill, stroke, 1.3)
    o += p(f"M{x-w*0.30:.1f},{y-h*0.70:.1f} L{x-w*0.64:.1f},{y-h*0.60:.1f} "
          f"L{x-w*0.58:.1f},{y-h*0.43:.1f} L{x-w*0.30:.1f},{y-h*0.52:.1f} Z", fill, stroke, 1.2)
    o += p(f"M{x+w*0.30:.1f},{y-h*0.70:.1f} L{x+w*0.64:.1f},{y-h*0.60:.1f} "
          f"L{x+w*0.58:.1f},{y-h*0.43:.1f} L{x+w*0.30:.1f},{y-h*0.52:.1f} Z", fill, stroke, 1.2)
    o += p(f"M{x-w*0.13:.1f},{y-h*0.72:.1f} L{x:.1f},{y-h*0.42:.1f} L{x+w*0.13:.1f},{y-h*0.72:.1f}", stroke=stroke, sw=1.2)
    if collar:
        o += p(f"M{x-w*0.13:.1f},{y-h*0.72:.1f} L{x:.1f},{y-h*0.42:.1f}", stroke=collar, sw=1.8)
        o += p(f"M{x+w*0.13:.1f},{y-h*0.72:.1f} L{x:.1f},{y-h*0.42:.1f}", stroke=collar, sw=1.8)
    for k in range(coars):
        yy = y - 6 - k * 7
        o += p(f"M{x-w*0.36:.1f},{yy:.1f} l8,-3 M{x+w*0.10:.1f},{yy:.1f} l8,-3", stroke=stroke, sw=0.6)
    return o


def hand(x, y, dirx=1, s=1.0):
    """只画手与袖：袖口一段，掌与指少许。"""
    o = p(f"M{x:.1f},{y:.1f} l{18*s*dirx:.1f},{-4*s:.1f} l{2*s*dirx:.1f},{8*s:.1f} l{-18*s*dirx:.1f},{4*s:.1f} Z", PAPER, INK, 1.1)
    o += p(f"M{x+20*s*dirx:.1f},{y-2*s:.1f} q{6*s*dirx:.1f},{2*s:.1f} {8*s*dirx:.1f},{5*s:.1f}", stroke=INK, sw=0.9)
    o += ln(x + 4 * s * dirx, y + 1, x + 7 * s * dirx, y + 5, None, 0.6, INK)
    return o


def case(x, y, w=70, h=40, open_lid=True):
    """箧：方箱带盖。"""
    o = rc(x - w / 2, y - h, w, h, PAPER, BR, 1.3)
    o += ln(x - w / 2, y - h * 0.7, x + w / 2, y - h * 0.7, None, 0.9, LG)
    if open_lid:
        o += p(f"M{x-w/2},{y-h} l-4,-14 l{w},0 l4,14", stroke=BR, sw=1.2)
        o += p(f"M{x-w*0.34},{y-h*0.86} q{w*0.3},6 {w*0.64},0", stroke=LG, sw=0.7)
    return o


def cap(x, y, kind="lian"):
    """冠：练冠（圆顶带梁）、缟冠（平顶宽檐带素缘）、空架。"""
    if kind == "none":
        o = ln(x - 16, y - 8, x - 16, y + 2, None, 1.0, BR) + ln(x + 16, y - 8, x + 16, y + 2, None, 1.0, BR)
        o += p(f"M{x-18},{y-8} q18,-10 36,0", stroke=BR, sw=1.2)
        o += ln(x - 18, y - 8, x + 18, y - 8, None, 0.8, LG)
        return o
    if kind == "lian":
        o = p(f"M{x-20},{y-4} q2,-22 20,-22 q18,0 20,22 Z", PAPER, INK, 1.3)
        o += p(f"M{x-12},{y-6} q4,-16 12,-18 M{x},{y-4} l0,-20 M{x+12},{y-6} q-4,-16 -12,-18", stroke=LG, sw=0.6)
    else:
        o = p(f"M{x-24},{y-6} q4,-14 24,-14 q20,0 24,14 Z", PAPER, INK, 1.3)
        o += p(f"M{x-20},{y-6} q20,-6 40,0", stroke=OCH, sw=1.6)
    o += ln(x - 24, y - 4, x + 24, y - 4, None, 1.4, INK)
    return o


def small_fig(x, y, s=1.0, dirx=1):
    """小像：冠、头、交领衣、侧身，供列班之用。"""
    o = ring(x, y - 34 * s, 4.6 * s, 1.0, INK)
    o += p(f"M{x-7*s:.1f},{y-32*s:.1f} l{14*s:.1f},0 l{3*s:.1f},{20*s:.1f} l{-20*s:.1f},0 Z", PAPER, INK, 1.0)
    o += p(f"M{x-5*s:.1f},{y-38*s:.1f} q5*s,-4 {10*s:.1f},0", stroke=INK, sw=1.0)
    o += ln(x - 6 * s, y - 12 * s, x - 8 * s, y, None, 1.0, INK)
    o += ln(x + 6 * s, y - 12 * s, x + 8 * s, y, None, 1.0, INK)
    o += ln(x + 2 * s * dirx, y - 30 * s, x + 9 * s * dirx, y - 20 * s, None, 0.9, INK)
    return o


def bell(x, y, s=1.0):
    """小磬悬而不用：横穿孔，绳系于上。"""
    o = p(f"M{x-22*s:.1f},{y:.1f} q4,-14 {22*s:.1f},-16 q18*s,2 {22*s:.1f},16", stroke=INK, sw=1.6)
    o += ln(x - 22 * s, y, x - 10 * s, y - 4 * s, None, 0.8, INK) + ln(x + 22 * s, y, x + 10 * s, y - 4 * s, None, 0.8, INK)
    o += ln(x, y - 16 * s, x, y - 52 * s, None, 0.8, LG)
    return o


def canopy(x1, x2, ytop, ybot, cords=True):
    """赐帟小幕：四角系绳，幕面微张、垂及 ybot。"""
    o = p(f"M{x1},{ytop} L{x2},{ytop} L{x2-6},{ybot} L{x1+6},{ybot} Z", PAPER, BR, 1.3)
    o += p(f"M{x1},{ytop} q{(x2-x1)/2:.1f},10 {(x2-x1):.1f},0", stroke=BR, sw=1.1)
    o += p(f"M{x1+6},{ybot} q{(x2-x1)/2-6:.1f},8 {(x2-x1)-12:.1f},0", stroke=BR, sw=1.0)
    for k in range(1, 5):
        xx = x1 + (x2 - x1) * k / 5
        o += p(f"M{xx:.1f},{ytop+2} q1,{(ybot-ytop)/2:.1f} 0,{ybot-ytop-2:.1f}", stroke=LG, sw=0.5)
    if cords:
        o += ln(x1 + 2, ytop, x1 - 10, ytop - 24, None, 1.0, OCH) + ln(x2 - 2, ytop, x2 + 10, ytop - 24, None, 1.0, OCH)
        o += ln(x1 + 12, ytop, x1 + 4, ytop - 20, None, 0.6, LG) + ln(x2 - 12, ytop, x2 - 4, ytop - 20, None, 0.6, LG)
    return o


def cart(x, y, w=44, h=20):
    o = rc(x - w / 2, y - h - 8, w, h, PAPER, BR, 1.2)
    o += ring(x - w * 0.3, y, 6, 1.1, BR) + ring(x + w * 0.3, y, 6, 1.1, BR)
    o += ln(x + w / 2, y - h * 0.6, x + w / 2 + 20, y - h * 0.8, None, 1.4, BR)
    return o


def meat(x, y, w=26):
    """折好的牲体一段。"""
    return p(f"M{x-w/2},{y} q{w*0.2},-10 {w*0.5},-8 q{w*0.35},2 {w*0.5},8 Z", PAPER, BR, 1.0)


def li_(y, x1=96, x2=684, sw=1.0):
    return ln(x1, y, x2, y, None, sw, LG)


# ---------- 322 ----------
o = base(322, "未仕者不敢税人", "案上箧开，门外一手来受，长者立槛侧。", "不敢税人", "", "授受")
o += [li_(322)]
o += [ln(104, 322, 104, 200, None, 1.4, BR), ln(104, 200, 300, 200, None, 1.0, BR)]
o += [table(140, 300, 300, 8, 22)]
o += [case(196, 300, 76, 40), ln(196 - 30, 300 - 30, 196 - 30, 300 - 24, None, 1.4, OCH)]
o += [p("M186,268 q14,-6 28,0", stroke=BR, sw=0.9)]
# 门槛
o += [rc(398, 312, 106, 10, PAPER, BR, 1.0), ln(400, 316, 502, 316, None, 0.6, LG)]
# 门与门外手
o += [ln(400, 322, 400, 198, None, 1.8, BR), ln(500, 322, 500, 198, None, 1.8, BR), p("M394,198 L450,186 L506,198", stroke=BR, sw=2.0)]
o += [p("M400,198 l28,4 l0,120 l-28,-4 Z", PAPER, LG, 0.9)]
o += [hand(494, 284, -1, 1.05)]
# 门内长者
o += [fig_side(364, 322, 1.0, 8, 0, 12, -1)]
o += [p("M345,258 l24,-3 l0,7 l-24,3 Z", PAPER, INK, 1.1)]
put(322, o)

# ---------- 323 ----------
o = base(323, "士备入而后朝夕踊", "阶上嗣君背向，阶下两排素衣，末位尚空。", "备入", "", "备入")
o += [li_(344)]
o += [p("M180,268 l0,-34 l220,0 l0,34", stroke=BR, sw=1.3)]
o += [ln(174, 234, 406, 234, None, 1.6, BR)]
for k, (x1, x2, y) in enumerate(((168, 412, 268), (156, 424, 280), (144, 436, 292))):
    o += [ln(x1, y, x2, y, None, 1.0, BR), ln(x1, y, x1, y - 12, None, 0.7, BR), ln(x2, y, x2, y - 12, None, 0.7, BR)]
o += [fig_back(286, 268, 0.82)]
o += [ln(268, 262, 304, 262, None, 1.6, OCH)]
o += [ln(180, 264, 392, 264, None, 1.2, OCH)]
# 阶下前后两排（后排最右尚缺一位）
for k in range(5):
    o += [small_fig(160 + k * 56, 334, 0.92, 1)]
for k in range(4):
    o += [small_fig(190 + k * 56, 350, 0.84, 1)]
put(323, o)

# ---------- 324 ----------
o = base(324, "祥而缟", "三冠渐浅：练、缟、空架；旁悬小磬不用。", "祥而缟", "", "三冠")
o += [li_(324)]
o += [table(210, 560, 306, 9, 22)]
o += [cap(266, 306, "lian"), cap(372, 306, "gao"), cap(486, 306, "none")]
o += [bell(146, 266, 1.15)]
o += [ln(116, 324, 116, 192, None, 1.4, BR), ln(176, 324, 176, 192, None, 1.4, BR), ln(112, 192, 180, 192, None, 1.8, BR)]
o += [p("M116,308 l60,0", stroke=LG, sw=0.8)]
put(324, o)

# ---------- 325 ----------
o = base(325, "君于士有赐帟", "小幕四角系梁，下垂正对素帷之柩；左侧二绳未系。", "赐帟", "", "赐帟")
o += [li_(330)]
o += [ln(140, 176, 620, 176, None, 1.8, BR)]
o += [canopy(300, 520, 178, 250)]
o += [p("M300,250 q6,10 2,18 M520,250 q-6,10 -2,18", stroke=BR, sw=0.8)]
# 左侧未系之二绳
o += [ln(240, 176, 236, 224, None, 0.9, LG), ln(262, 176, 266, 224, None, 0.9, LG)]
o += [p("M234,224 l4,4 M264,224 l4,4", stroke=LG, sw=0.8)]
# 幕下之柩（素帷）
o += [p("M336,322 l0,-46 l148,0 l0,46 Z", PAPER, LG, 1.2)]
o += [ln(332, 276, 488, 276, None, 2.0, BR)]
for k in range(6):
    o += [p(f"M{340+k*24},{276} q2,22 0,44", stroke=LG, sw=0.6)]
o += [p("M334,316 q10,6 20,0 q10,6 20,0 q10,6 20,0 q10,6 20,0 q10,6 20,0 q10,6 20,0 q10,6 20,0", stroke=LG, sw=0.6)]
put(325, o)

# ---------- 326 ----------
o = base(326, "君之适长殇，车三乘", "三组小车：左三、中一、右一，箱中各载折牲。", "车三乘", "", "三乘")
o += [li_(324)]
for x in (168, 230, 292):
    o += [cart(x, 324, 46, 20), meat(x, 292, 30)]
for x in (430,):
    o += [cart(x, 324, 46, 20), meat(x, 292, 30)]
for x in (566,):
    o += [cart(x, 324, 46, 20), meat(x, 292, 30)]
o += [ln(192, 312, 214, 306, None, 1.6, OCH)]
for x in (360, 496):
    o += [p(f"M{x-24},330 l48,0", stroke=LG, sw=0.6)]
o += [p("M440,262 q60,-18 120,-10 q60,8 124,-6", stroke=BR, sw=1.2)]
o += [p("M440,266 q60,-14 120,-8 q60,6 124,-4", stroke=LG, sw=0.5)]
for k in range(6):
    o += [p(f"M{470+k*34},{258} l-4,8", stroke=LG, sw=0.4)]
put(326, o)

# ---------- 327 ----------
o = base(327, "公之丧，诸达官之长杖", "左列三人持杖高于肩，右列三人无杖而衣略短。", "达官之长", "", "执杖")
o += [li_(324)]
for k in range(3):
    x = 180 + k * 62
    o += [fig_side(x, 324, 0.84, 8, 0, 10, 1)]
    o += [ln(x + 10, 322, x + 18, 236, None, 1.5, BR), dot(x + 18, 234, 2.6, OCH)]
for k in range(3):
    x = 470 + k * 62
    o += [fig_side(x, 324, 0.78, 8, 0, 8, 1)]
o += [ln(360, 250, 360, 324, "3 6", 0.6, LG)]
o += [p("M560,168 l0,-22 l96,0 l0,22", stroke=LG, sw=1.0), p("M552,146 L608,134 L664,146", stroke=LG, sw=1.1)]
put(327, o)

# ---------- 328 ----------
o = base(328, "君于大夫，将葬，吊于宫", "柩车出门，索端数手执之；车后三步一痕。", "吊于宫", "", "执绋")
o += [li_(340)]
# 殡宫之门
o += [ln(130, 332, 130, 206, None, 1.8, BR), ln(310, 332, 310, 206, None, 1.8, BR), p("M124,206 L220,192 L316,206", stroke=BR, sw=2.0)]
o += [p("M130,206 l28,4 l0,122 l-28,-4 Z", PAPER, LG, 0.9)]
o += [ln(130, 332, 310, 332, None, 1.0, LG)]
# 柩车（半出）
o += [rc(190, 292, 140, 30, PAPER, BR, 1.4)]
o += [ln(190, 302, 330, 302, None, 0.6, LG)]
o += [ring(216, 330, 13, 1.2, BR), ring(306, 330, 13, 1.2, BR)]
o += [p("M330,304 l40,-6", stroke=OCH, sw=2.0)]
o += [p("M330,298 l40,-6", stroke=BR, sw=1.4)]
# 索与执手
for k in range(3):
    o += [ln(370, 292 + k * 5, 448, 276 + k * 7, None, 0.8, LG)]
for k in range(3):
    o += [hand(448 + k * 6, 274 + k * 7, 1, 0.75)]
# 攀辕者
o += [fig_side(352, 332, 0.9, 8, 0, 14, 1), ln(364, 288, 344, 296, None, 1.0, INK)]
# 车后三步痕
for k, x in enumerate((130, 158, 186)):
    o += [p(f"M{x},340 l16,0", stroke=OCH if k == 0 else LG, sw=1.2 if k == 0 else 0.8)]
# 远处门框
o += [p("M540,300 l0,-62 l80,0 l0,62", stroke=LG, sw=1.0), p("M556,300 l0,-46 l20,0 l0,46", stroke=LG, sw=0.8)]
put(328, o)

# ---------- 329 ----------
o = base(329, "五十无车者，不越疆而吊人", "界上一石，杖者立于界内，界外素车淡虚。", "不越疆", "", "界石")
o += [p("M96,318 q120,-6 240,0 q120,6 240,0", stroke=LG, sw=0.7)]
o += [ln(96, 318, 684, 318, None, 0.8, LG)]
o += [p("M330,318 l0,-14 l58,0 l0,14 Z", PAPER, BR, 1.3), ln(330, 306, 388, 306, None, 1.6, OCH)]
o += [fig_side(270, 318, 1.0, 8, 0, 14, 1), ln(258, 318, 252, 252, None, 1.6, BR)]
o += [p("M380,306 l0,-46 l86,0 l0,46", stroke=LG, sw=1.0)]
o += [ln(376, 260, 470, 260, None, 1.0, OCH)]
o += [ring(398, 318, 9, 0.9, LG), ring(444, 318, 9, 0.9, LG)]
put(329, o)

# ---------- 330 ----------
o = base(330, "季武子寝疾，蟜固不说齐衰而入见", "门内一人齐衰而入，门外数人已脱衰立两侧。", "不说齐衰", "", "入见")
o += [li_(324)]
o += [ln(300, 324, 300, 196, None, 2.0, BR), ln(470, 324, 470, 196, None, 2.0, BR), ln(294, 196, 476, 196, None, 2.2, BR)]
o += [p("M300,196 l34,4 l0,124 l-34,-4 Z", PAPER, LG, 0.9)]
o += [ln(150, 324, 260, 324, None, 0.8, LG), ln(500, 324, 640, 324, None, 0.8, LG)]
# 门内：齐衰者迈步而入
o += [garb(378, 324, 74, 104, PAPER, INK, None, 10)]
o += [ring(378, 244, 7.2, 1.0, INK), p("M369,239 l18,-3 l0,6 l-18,3 Z", PAPER, INK, 1.1)]
o += [ln(346, 286, 412, 286, None, 1.8, OCH), ln(348, 290, 410, 290, None, 0.6, LG)]
o += [ln(362, 324, 358, 332, None, 1.3, INK), ln(394, 324, 398, 330, None, 1.3, INK)]
# 门外左右，已脱衰者
for (x, s) in ((196, 0.86), (238, 0.84), (552, 0.86)):
    o += [small_fig(x, 324, s, 1 if x < 300 else -1)]
put(330, o)

# ---------- 331 ----------
o = base(331, "大夫吊，当事而至，则辞焉", "堂上主人俯身尸侧，敛具散置；门外大夫执简致辞。", "则辞焉", "", "致辞")
o += [li_(326)]
o += [ln(150, 326, 150, 200, None, 1.6, BR), ln(430, 326, 430, 200, None, 1.6, BR), p("M144,200 L290,188 L436,200", stroke=BR, sw=2.0)]
o += [p("M150,200 l26,4 l0,122 l-26,-4 Z", PAPER, LG, 0.9)]
o += [p("M150,326 l280,0", stroke=LG, sw=1.0)]
# 主人俯身于尸侧
o += [p("M300,326 q0,-18 16,-20 l50,0 q16,2 16,20 Z", PAPER, LG, 1.0)]
o += [fig_side(280, 326, 0.9, 8, 4, 8, -1)]
o += [p("M290,266 q-10,6 -14,14", stroke=INK, sw=1.0)]
# 敛具散置
o += [rc(352, 296, 26, 12, PAPER, BR, 1.0), p("M386,306 q12,-4 24,0 l0,6 q-12,4 -24,0 Z", PAPER, BR, 1.0)]
o += [p("M412,300 l14,0 l0,8 l-14,0 Z", PAPER, LG, 0.9)]
# 门外大夫执简与摈者
o += [fig_side(520, 326, 0.92, 8, 0, 12, -1)]
o += [p("M508,272 l9,-1 l2,20 l-9,1 Z", PAPER, BR, 1.2), ln(510, 276, 515, 276, None, 0.5, LG), ln(510, 281, 515, 281, None, 0.5, LG)]
o += [p("M506,272 l9,-1", stroke=OCH, sw=1.4)]
o += [fig_back(590, 326, 0.86)]
put(331, o)

# ---------- 332 ----------
o = base(332, "妻之昆弟为父后者死", "东阶下子面西，门内夫面北稍后，门外使者向内。", "三处其位", "", "三位")
o += [li_(336)]
o += [ln(110, 336, 110, 208, None, 1.4, BR), ln(470, 336, 470, 208, None, 1.4, BR), ln(104, 208, 476, 208, None, 1.7, BR)]
o += [ln(110, 336, 470, 336, None, 1.0, LG)]
# 东阶三级
for k, (x1, x2, y) in enumerate(((196, 330, 336), (206, 320, 326), (216, 310, 316))):
    o += [ln(x1, y, x2, y, None, 1.0, BR), ln(x1, y, x1, y - 10, None, 0.7, BR), ln(x2, y, x2, y - 10, None, 0.7, BR)]
o += [ln(206, 314, 232, 314, None, 1.5, OCH)]
# 子（主位）面西立于阶下
o += [small_fig(280, 336, 1.05, -1)]
# 夫（门内右）面北稍后
o += [small_fig(420, 316, 1.0, 1)]
o += [p("M404,318 l34,0", stroke=LG, sw=0.5)]
# 门外使者
o += [small_fig(560, 336, 1.0, -1)]
o += [ln(546, 332, 576, 332, None, 1.5, OCH)]
put(332, o)

# ---------- 333 ----------
o = base(333, "子张死，曾子齐衰而往哭之", "门外齐衰者俯身扶门，门内素帷隐约，旁一人欲言。", "往哭之", "", "往哭")
o += [li_(332)]
o += [ln(300, 332, 300, 190, None, 2.0, BR), ln(470, 332, 470, 190, None, 2.0, BR), ln(294, 190, 476, 190, None, 2.2, BR)]
o += [p("M300,190 l0,142", stroke=BR, sw=1.0)]
o += [p("M406,190 l0,142", stroke=LG, sw=1.4)]
o += [p("M300,190 l30,4 l0,138 l-30,-4 Z", PAPER, LG, 0.9)]
# 门内素帷
o += [ln(408, 212, 466, 212, None, 1.6, BR)]
for k in range(3):
    o += [p(f"M{414+k*18},{212} q2,38 0,76", stroke=LG, sw=0.5)]
o += [p("M410,288 q9,5 17,0 q9,5 17,0 q9,5 17,0", stroke=LG, sw=0.6)]
# 门外齐衰者俯身扶门
o += [garb(356, 332, 78, 108, PAPER, INK, None, 9)]
o += [ring(348, 250, 7.2, 1.0, INK), p("M340,245 l16,-3 l0,6 l-16,3 Z", PAPER, INK, 1.1)]
o += [ln(354, 292, 404, 286, None, 1.3, INK), p("M404,286 l-4,-5 M404,286 l-4,5", stroke=INK, sw=1.0)]
o += [ln(384, 302, 402, 300, None, 1.6, OCH)]
o += [ln(350, 326, 346, 334, None, 1.2, INK), ln(386, 326, 390, 332, None, 1.2, INK)]
# 旁立一人，欲言又止
o += [fig_back(552, 332, 0.86)]
o += [ln(540, 284, 546, 272, None, 1.0, INK), p("M546,270 q5,0 5,5 q-5,2 -6,-3 Z", PAPER, INK, 1.0)]
put(333, o)

print("ok 322-333")
