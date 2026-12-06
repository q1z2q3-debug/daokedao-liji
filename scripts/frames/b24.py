# -*- coding: utf-8 -*-
"""图一·故事图 补绘 第 23 批（课 310–321）。"""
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


def bendfig(x, y, s=1.0):
    """俯身背向：头低垂，腰折。"""
    o = ring(x - 6 * s, y - 42 * s, 6.0 * s, 1.0, INK)
    o += ln(x - 2 * s, y - 36 * s, x + 6 * s, y - 26 * s, None, 2.0, INK)
    o += p(f"M{x+6*s:.1f},{y-26*s:.1f} l{6*s:.1f},{26*s:.1f} l{-16*s:.1f},0 l{-4*s:.1f},{-22*s:.1f} Z", PAPER, INK, 1.0)
    o += ln(x + 8 * s, y - 20 * s, x + 16 * s, y - 8 * s, None, 1.1, INK)
    return o


def sun(cx, cy, r=26, rise=True):
    o = '<path d="M%.1f,%.1f A%d,%d 0 0 %d %.1f,%.1f" fill="none" stroke="%s" stroke-width="1.6"/>' % (
        cx - r, cy, r, r, 1 if rise else 0, cx + r, cy, OCH)
    for k in (-1.0, -0.5, 0.0, 0.5, 1.0):
        x2 = cx + (r + 16) * k
        y2 = cy - (r + 16) * 0.55 * (1 - abs(k) * 0.5) * (1 if rise else -1)
        o += ln(cx + r * k, cy - 2, x2, y2, None, 0.5, OCH)
    return o


def hut(x, y, w=150, h=86):
    """草庐：低门、茅顶。"""
    o = p(f"M{x},{y} l0,{-h*0.55:.0f} M{x+w},{y} l0,{-h*0.55:.0f}", stroke=BR, sw=1.4)
    o += p(f"M{x-12},{y-h*0.55:.0f} l{w*0.36:.0f},{-h*0.45:.0f} l{w*0.4:.0f},0 l{w*0.36:.0f},{h*0.45:.0f} Z", PAPER, BR, 1.4)
    for k in range(9):
        o += p(f"M{x-4+k*(w+8)/9:.0f},{y-h*0.55:.0f} l-4,-6", stroke=LG, sw=0.6)
    o += p(f"M{x+w*0.28:.0f},{y} l0,{-h*0.34:.0f} l{w*0.3:.0f},0 l0,{h*0.34:.0f}", stroke=INK, sw=1.2)
    o += ln(x, y, x + w, y, None, 1.0, LG)
    return o


def garb(x, y, w=70, h=110, fill=PAPER, stroke=INK, collar=None, coars=0):
    """衣形（无人面）：交领、两袖、下摆。coars>0 时加粗麻短划。"""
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


def cart(x, y, w=150, h=64):
    o = rc(x, y - h, w, h * 0.5, PAPER, BR, 1.4)
    o += ln(x, y - h * 0.5, x + w, y - h * 0.5, None, 0.9, LG)
    o += ring(x + w * 0.18, y, 12, 1.3, BR) + ring(x + w * 0.82, y, 12, 1.3, BR)
    o += ln(x + w, y - h * 0.72, x + w + 46, y - h * 0.8, None, 1.6, BR)
    return o


# ---------- 310 ----------
o = base(310, "既殡旬，而布材与明器", "庭中布材成垛，吏者贴牌；院外椁地已划。", "布材", "", "布材")
o += [ln(96, 322, 684, 322, None, 1.0, LG)]
# 木料垛（三四层，长短不齐）
for r in range(4):
    y = 316 - r * 15
    xs = 106 + (r % 2) * 6
    for k in range(3 - r % 2):
        w = 88 - k * 6
        o += [rc(xs + k * 96, y - 13, w, 13, PAPER, BR, 1.1)]
        o += ['<ellipse cx="%.1f" cy="%.1f" rx="4.2" ry="3.6" fill="none" stroke="%s" stroke-width="0.8"/>' % (xs + k * 96 + 3, y - 6.5, BR)]
o += [ln(112, 306, 128, 272, None, 1.1, BR), ln(210, 306, 226, 274, None, 1.1, BR)]
o += [ln(110, 316, 384, 316, None, 1.6, OCH)]
# 门与二吏
o += [ln(446, 322, 446, 210, None, 2.0, BR), ln(568, 322, 568, 210, None, 2.0, BR), p("M440,210 L507,196 L574,210", stroke=BR, sw=2.2)]
o += [p("M446,210 l32,6 l0,106 l-32,-4 Z", PAPER, LG, 0.9)]
o += [fig_side(602, 322, 0.88, 8, 0, 14, -1)]
o += [fig_back(414, 322, 0.9)]
o += [p("M402,270 l26,0 l0,14 l-26,0 Z", PAPER, BR, 1.0), dot(424, 272, 2.2, OCH)]
o += [ln(414, 286, 452, 300, None, 1.0, INK)]
# 院外空地浅坑线
o += [p("M470,336 l180,0", stroke=LG, sw=0.7), ln(470, 332, 470, 340, None, 0.7, LG), ln(650, 332, 650, 340, None, 0.7, LG)]
put(310, o)

# ---------- 311 ----------
o = base(311, "朝奠日出，夕奠逮日", "左日初升，右日将落；两案同器。", "日出逮日", "", "两奠")
o += [ln(380, 120, 380, 336, "3 5", 0.5, LG), ln(96, 322, 684, 322, None, 0.9, LG)]
for cx, rise in ((240, True), (520, False)):
    o += [sun(cx, 176, 24, rise)]
    o += [table(cx - 54, cx + 54, 306, 8, 20)]
    o += [yu(cx - 26, 300, 0.6), dou(cx + 22, 300, 0.55)]
o += [p("M214,296 q12,-4 24,0", stroke=OCH, sw=1.6), p("M494,296 q12,-4 24,0", stroke=OCH, sw=1.6)]
o += [bendfig(300, 322, 0.9), bendfig(580, 322, 0.9)]
put(311, o)

# ---------- 312 ----------
o = base(312, "父母之丧，哭无时", "庐前设奠，道上行者回身。", "哭无时", "", "无时")
o += [ln(96, 322, 684, 322, None, 1.0, LG)]
o += [ln(104, 322, 104, 196, None, 1.4, BR), ln(104, 196, 300, 196, None, 1.0, BR)]
o += [hut(120, 322, 142, 92)]
o += [bendfig(190, 322, 0.88)]
o += [table(286, 372, 316, 7, 16), yu(312, 312, 0.5), dou(350, 312, 0.5)]
o += [p("M300,306 q12,4 24,0", stroke=OCH, sw=1.4)]
# 道与行者
o += [p("M390,340 q120,-16 294,-40", stroke=LG, sw=0.6), p("M402,352 q120,-16 282,-40", stroke=LG, sw=0.4)]
o += [fig_back(520, 322, 0.92)]
o += [p("M508,276 q0,-16 12,-16 q12,0 12,16 q0,10 -12,10 q-12,0 -12,-10 Z", PAPER, BR, 1.1), ln(512, 268, 528, 268, None, 1.6, OCH)]
o += [ln(620, 322, 620, 268, None, 2.0, BR), ln(616, 276, 624, 276, None, 0.9, BR), ln(616, 268, 624, 268, None, 0.7, LG)]
put(312, o)

# ---------- 313 ----------
o = base(313, "练", "衰、中衣、鹿裘三层由外而内叠置，屦与角片在旁。", "练", "", "三层")
o += [ln(96, 324, 684, 324, None, 1.0, LG)]
o += [garb(158, 322, 118, 138, PAPER, INK, None, 9)]
o += [garb(214, 320, 100, 124, PAPER, INK, OCH, 0)]
o += [garb(266, 318, 84, 112, PAPER, BR, BR, 0)]
# 案：麻绳屦与角片
o += [table(430, 616, 316, 8, 20)]
for x in (456, 522):
    o += [p(f"M{x},304 q20,-9 40,0 l-5,11 q-15,-7 -30,0 Z", PAPER, BR, 1.2), ln(x + 4, 307, x + 36, 307, None, 0.6, LG)]
o += [ring(586, 306, 8, 1.2, OCH), ring(606, 306, 8, 1.2, OCH), dot(586, 306, 1.4, LG), dot(606, 306, 1.4, LG)]
put(313, o)

# ---------- 314 ----------
o = base(314, "有殡，闻远兄弟之丧", "堂上素帷覆柩，阶下一人将行。", "往哭", "", "将行")
o += [ln(96, 322, 684, 322, None, 1.0, LG)]
o += [ln(150, 322, 150, 216, None, 1.6, BR), ln(430, 322, 430, 216, None, 1.6, BR), ln(144, 216, 436, 216, None, 2.0, BR)]
o += [ln(150, 322, 430, 322, None, 1.4, BR)]
o += [ln(186, 254, 394, 254, None, 2.0, BR)]
for k in range(9):
    x = 190 + k * 24
    o += [p(f"M{x},254 q2,30 0,60", stroke=LG, sw=0.6)]
o += [p("M188,314 q10,6 20,0 q10,6 20,0 q10,6 20,0 q10,6 20,0 q10,6 20,0 q10,6 20,0 q10,6 20,0 q10,6 20,0 q10,6 20,0 q10,6 20,0", stroke=LG, sw=0.8)]
o += [p("M188,266 l204,0", stroke=LG, sw=0.5)]
# 阶下将行者（背身，腰间麻绖）
o += [fig_back(500, 322, 1.0)]
o += [ln(490, 288, 510, 288, None, 1.5, OCH), ln(492, 291, 508, 291, None, 0.6, LG)]
o += [ln(494, 320, 494, 322, None, 0.6, LG)]
# 远处虚门
o += [p("M580,322 l0,-52 l70,0 l0,52", stroke=LG, sw=1.0), p("M588,322 l0,-44 l24,0 l0,44", stroke=LG, sw=0.9), p("M612,278 l0,44", stroke=OCH, sw=1.2)]
put(314, o)

# ---------- 315 ----------
o = base(315, "天子之棺四重", "五样材自左而右依次加厚，成一阶梯。", "四重", "", "四重")
o += [ln(96, 324, 684, 324, None, 1.0, LG)]
o += [p("M104,310 l0,-14 q34,-8 66,0 l0,14 Z", PAPER, INK, 1.3), hatch(106, 296, 62, 12, 3, INK, 0.5)]
o += [p("M108,324 l0,-12 q30,-6 58,0 l0,12 Z", PAPER, INK, 1.2)]
o += [ln(104, 310, 170, 310, None, 1.6, OCH), ln(108, 324, 168, 324, None, 1.6, OCH)]
o += [rc(196, 296, 96, 28, PAPER, BR, 1.1), ln(200, 304, 288, 304, None, 0.4, LG), ln(200, 312, 288, 312, None, 0.4, LG)]
o += [rc(316, 288, 96, 36, PAPER, BR, 1.2), ln(320, 300, 408, 300, None, 0.5, LG), ln(320, 310, 408, 310, None, 0.5, LG)]
o += [rc(436, 276, 104, 48, PAPER, BR, 1.3), hatch(438, 278, 100, 44, 6, LG, 0.4)]
o += [p("M540,324 l4,-58 l70,0 l4,58 Z", PAPER, BR, 1.4), ln(546, 292, 618, 292, None, 0.5, LG)]
# 皮带束与榫
o += ['<ellipse cx="196" cy="320" rx="18" ry="5" fill="none" stroke="%s" stroke-width="1.1"/>' % BR]
o += [p("M182,312 q14,6 28,0", stroke=BR, sw=1.0), p("M186,306 q10,4 20,0", stroke=BR, sw=0.8)]
for k in range(3):
    x = 620 + k * 20
    o += [p(f"M{x},{318} l6,-6 l6,6 l-6,6 Z", PAPER, INK, 1.0)]
put(315, o)

# ---------- 316 ----------
o = base(316, "天子之哭诸侯也", "台上人背向远处，衣采无绖；城角淡而虚。", "爵弁", "", "爵弁")
o += [ln(96, 322, 684, 322, None, 1.0, LG)]
# 高台
o += [ln(150, 278, 620, 278, None, 2.0, BR)]
o += [p("M150,278 l0,44 M620,278 l0,44", stroke=BR, sw=1.6)]
o += [p("M150,292 l470,0", stroke=LG, sw=0.8), p("M150,306 l470,0", stroke=LG, sw=0.6)]
o += [p("M150,278 l18,-12 M620,278 l-18,-12", stroke=BR, sw=1.2)]
# 台上人（背向，丝衣细斜纹，爵弁，无绖）
o += [fig_back(370, 278, 1.02)]
for k in range(5):
    o += [p(f"M{358+k*3},{262-k*6} l7,-3", stroke=LG, sw=0.4)]
o += [p("M352,222 l18,-8 l18,8 l-4,7 l-28,0 Z", PAPER, INK, 1.3), ln(352, 222, 388, 222, None, 1.2, INK)]
o += [ln(348, 219, 392, 219, None, 1.4, INK), dot(392, 219, 1.8, INK)]
o += [p("M356,264 l28,0", stroke=OCH, sw=1.6)]
# 远处城角（淡）
o += [p("M540,206 l0,-30 l30,0 l0,-10 l34,0 l0,40", stroke=LG, sw=1.0)]
o += [p("M540,206 l124,0", stroke=LG, sw=0.8)]
o += [p("M604,202 l0,-22", stroke=OCH, sw=1.2)]
put(316, o)

# ---------- 317 ----------
o = base(317, "天子之殡也", "柩车居中，丛木围之齐顶，绣衣下送；上为四坡屋架涂泥。", "菆涂", "", "菆涂")
o += [ln(96, 324, 684, 324, None, 1.0, LG)]
# 柩车
o += [rc(292, 296, 180, 26, PAPER, BR, 1.4)]
o += [ln(292, 302, 472, 302, None, 0.6, LG)]
o += [ring(326, 324, 13, 1.3, BR), ring(438, 324, 13, 1.3, BR)]
o += [p("M472,300 q24,-6 46,-2", stroke=BR, sw=2.0)]
o += [p("M474,296 q12,-8 22,-2 q8,4 16,-2 q6,-6 14,-2", stroke=OCH, sw=1.8)]
# 丛立短木齐车顶
for k in range(9):
    x = 288 + k * 22
    o += [ln(x, 324, x, 252, None, 1.1, BR)]
o += [ln(284, 252, 466, 252, None, 1.0, BR), ln(284, 270, 466, 270, None, 0.6, LG)]
o += [ln(284, 288, 466, 288, None, 0.5, LG)]
# 一口之中，绣衣下送
o += [garb(346, 286, 74, 68, PAPER, INK, None, 0)]
o += [ln(358, 236, 358, 214, None, 0.8, LG), ln(400, 236, 400, 214, None, 0.8, LG)]
o += [p("M366,250 l0,16 M384,250 l0,16 M376,246 l0,4", stroke=OCH, sw=1.0)]
# 四坡屋架涂泥
o += [p("M300,192 L376,166 L452,192", stroke=BR, sw=1.8)]
o += [p("M300,192 l0,26 l152,0 l0,-26", stroke=BR, sw=1.4)]
o += [hatch(302, 194, 148, 22, 6, LG, 0.6)]
o += [ln(300, 218, 452, 218, None, 1.2, BR), p("M300,218 l-8,10 M452,218 l8,10", stroke=BR, sw=1.2)]
o += [ln(376, 166, 376, 148, None, 1.0, BR)]
put(317, o)

# ---------- 318 ----------
o = base(318, "唯天子之丧，有别姓而哭", "三班衣色由深而浅、由密而疏，间各留空。", "别姓", "", "三班")
o += [ln(96, 324, 684, 324, None, 1.0, LG)]
o += [p("M300,150 l0,-32 l166,0 l0,32", stroke=LG, sw=1.0), p("M290,118 L383,104 L476,118", stroke=LG, sw=1.2)]
for (x0, x1, step, s) in ((110, 240, 22, 0.6), (276, 420, 30, 0.64), (470, 630, 40, 0.68)):
    for x in range(x0, x1 + 1, step):
        o += [fig_back(x, 322, s)]
        o += [rc(x - 8 * s, 322 - 58 * s, 16 * s, 6, PAPER, INK, 0.9)]
o += [ln(252, 250, 252, 322, "2 5", 0.6, OCH), ln(442, 250, 442, 322, "2 5", 0.6, OCH)]
put(318, o)

# ---------- 319 ----------
o = base(319, "鲁哀公诔孔丘", "君在阶上侧身，几上空无一人，案上一卷展开。", "空几", "", "空几")
o += [ln(96, 322, 684, 322, None, 1.0, LG)]
# 三级阶
for k, (x1, x2, y) in enumerate(((120, 330, 322), (132, 318, 310), (144, 306, 298))):
    o += [ln(x1, y, x2, y, None, 1.0, BR), ln(x1, y, x1, y - 12, None, 0.7, BR), ln(x2, y, x2, y - 12, None, 0.7, BR)]
o += [p("M144,298 l0,-38 l162,0 l0,38", stroke=BR, sw=1.2)]
o += [fig_side(232, 298, 0.92, 8, 0, 26, 1)]
o += [p("M225,240 l20,-5 l0,8 l-20,5 Z", PAPER, INK, 1.2)]
# 空几
o += [p("M470,300 l0,-8 l90,0 l0,8", stroke=BR, sw=1.6)]
o += [ln(478, 300, 472, 320, None, 1.4, BR), ln(552, 300, 558, 320, None, 1.4, BR)]
o += [ln(480, 306, 480, 320, None, 0.8, BR), ln(550, 306, 550, 320, None, 0.8, BR)]
o += [p("M470,292 l90,0", stroke=LG, sw=0.6)]
# 案与展开之简
o += [table(576, 668, 318, 8, 18)]
o += [p("M586,306 q14,-4 28,0 M586,310 q14,-4 28,0", stroke=INK, sw=1.0)]
o += [ring(584, 308, 4, 1.2, BR), ring(650, 308, 4, 1.2, BR), p("M588,304 l60,0", stroke=LG, sw=0.5)]
o += [ln(586, 306, 650, 306, None, 1.6, OCH)]
put(319, o)

# ---------- 320 ----------
o = base(320, "国亡大县邑", "庙三门，中门一灯；阶下众臣素衣丧冠成列。", "哭于庙", "", "庙哭")
o += [ln(96, 324, 684, 324, None, 1.0, LG)]
o += [p("M120,324 l0,-96 l150,0 l0,96", stroke=BR, sw=1.4), p("M274,324 l0,-96 l150,0 l0,96", stroke=BR, sw=1.4),
      p("M428,324 l0,-96 l150,0 l0,96", stroke=BR, sw=1.4)]
o += [p("M110,228 L195,206 L280,228", stroke=BR, sw=1.8), p("M264,228 L349,206 L434,228", stroke=BR, sw=1.8),
      p("M418,228 L503,206 L588,228", stroke=BR, sw=1.8)]
o += [p("M300,324 l0,-52 l44,0 l0,52", stroke=BR, sw=1.0), ln(300, 272, 344, 272, None, 1.0, BR)]
o += [ln(322, 272, 322, 250, None, 1.0, BR), p("M310,250 l24,0 l-4,8 l-16,0 Z", PAPER, LG, 1.0), dot(322, 262, 2.4, LG)]
o += [ln(120, 236, 578, 236, None, 1.6, LG), p("M124,236 q6,10 2,20", stroke=LG, sw=0.7), p("M574,236 q6,10 2,20", stroke=LG, sw=0.7)]
# 阶
o += [p("M120,324 l560,0", stroke=BR, sw=1.2), p("M140,332 l520,0", stroke=BR, sw=1.0)]
for x in range(150, 620, 70):
    o += [fig_back(x, 336, 0.62), rc(x - 5, 336 - 36, 10, 5, PAPER, LG, 0.8), ln(x - 5, 301, x + 5, 301, None, 1.0, OCH)]
put(320, o)

# ---------- 321 ----------
o = base(321, "孔子恶野哭者", "埂上一人向空处，埂外一枯树数石，远处城垣。", "恶野哭", "", "野哭")
o += [p("M96,304 q90,-6 180,0 q84,6 160,0 q76,-4 248,0", stroke=LG, sw=0.7)]
o += [ln(96, 318, 684, 318, None, 0.8, LG)]
# 低矮土埂
o += [p("M118,318 l0,-9 q84,-16 168,0 l0,9 Z", PAPER, BR, 1.2)]
o += [p("M124,311 q80,-12 158,0", stroke=LG, sw=0.5)]
o += [fig_back(210, 309, 0.86)]
o += [p("M196,306 l28,0", stroke=OCH, sw=1.5)]
# 枯树与石
o += [p("M336,318 l0,-48 M336,290 l-18,-14 M336,296 l16,-16 M336,272 l-8,-10", stroke=BR, sw=1.4)]
o += [p("M354,318 q9,-8 20,0 Z", PAPER, LG, 1.0), p("M386,320 q7,-6 16,0 Z", PAPER, LG, 1.0)]
# 远处城垣：女墙与一门
o += [p("M500,318 l0,-56 l180,0 l0,56", stroke=LG, sw=1.0)]
o += [ln(500, 262, 680, 262, None, 1.0, LG)]
for k in range(9):
    o += [p(f"M{504+k*20},{262} l0,-7 l10,0 l0,7", stroke=LG, sw=0.7)]
o += [p("M556,318 l0,-34 l40,0 l0,34", stroke=LG, sw=0.9)]
o += [p("M552,284 l48,0", stroke=OCH, sw=1.4), ln(576, 284, 576, 318, None, 0.8, LG)]
put(321, o)

print("ok 310-321")
