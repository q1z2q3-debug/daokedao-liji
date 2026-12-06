# -*- coding: utf-8 -*-
"""图一·故事图 补绘 第 25 批（课 334–345）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import (t, vs, ln, rc, p, dot, ring, hatch, shade, table, mat, wall, door, steps,
                 dou, gui, zu, jue, yu, slips, board, ju, PAPER, INK, OCH, BR, LG, LINE)
from scene import base, put


def garb(x, y, w=70, h=110, fill=PAPER, stroke=INK, collar=None, coars=0, larm=None, rarm=None):
    o = p(f"M{x-w*0.30:.1f},{y-h*0.72:.1f} L{x+w*0.30:.1f},{y-h*0.72:.1f} "
          f"L{x+w*0.39:.1f},{y:.1f} L{x-w*0.39:.1f},{y:.1f} Z", fill, stroke, 1.3)
    o += p(f"M{x-w*0.13:.1f},{y-h*0.72:.1f} L{x:.1f},{y-h*0.42:.1f} L{x+w*0.13:.1f},{y-h*0.72:.1f}", stroke=stroke, sw=1.2)
    if collar:
        o += p(f"M{x-w*0.13:.1f},{y-h*0.72:.1f} L{x:.1f},{y-h*0.42:.1f}", stroke=collar, sw=1.8)
        o += p(f"M{x+w*0.13:.1f},{y-h*0.72:.1f} L{x:.1f},{y-h*0.42:.1f}", stroke=collar, sw=1.8)
    for k in range(coars):
        yy = y - 8 - k * 8
        o += ln(x - w * 0.30, yy, x + w * 0.30, yy, "2 4", 0.7, stroke)
    for seg in (larm, rarm):
        if seg:
            o += ln(seg[0], seg[1], seg[2], seg[3], None, 1.6, stroke)
    return o


def hed(x, y, r=7.0, neck=True):
    if neck:
        return ring(x, y - r, r, 1.0, INK)
    return ring(x, y - r, r, 1.0, INK)


def back(x, y, s=1.0):
    o = ring(x, y - 60 * s, 7.2 * s, 1.0, INK)
    o += p(f"M{x-16*s:.1f},{y-50*s:.1f} L{x+16*s:.1f},{y-50*s:.1f} L{x+19*s:.1f},{y:.1f} L{x-19*s:.1f},{y:.1f} Z", PAPER, INK, 1.2)
    return o


def side(x, y, s=1.0, stride=10, lean=0, dirx=1):
    o = ring(x + 7 * s * dirx, y - 56 * s, 6.4 * s, 1.0, INK)
    o += ln(x + 4 * s * dirx, y - 50 * s, x + 1.5 * s * dirx, y - 38 * s, None, 2.2, INK)
    o += ln(x + 1.5 * s * dirx, y - 38 * s, x + lean * s, y - 24 * s, None, 2.2, INK)
    o += ln(x + lean * s, y - 24 * s, x - stride / 2 * s * dirx, y, None, 1.5, INK)
    o += ln(x + lean * s, y - 24 * s, x + stride / 2 * s * dirx, y, None, 1.5, INK)
    return o


def case_(x, y, w=64, h=34, lid=True):
    o = p(f"M{x-w/2:.1f},{y-h:.1f} L{x+w/2:.1f},{y-h:.1f} L{x+w/2:.1f},{y:.1f} L{x-w/2:.1f},{y:.1f} Z", PAPER, INK, 1.2)
    o += ln(x - w / 2, y - h + 4, x + w / 2, y - h + 4, None, 0.7, LG)
    if lid:
        o += p(f"M{x-w/2:.1f},{y-h:.1f} L{x-w/2-8:.1f},{y-h-14:.1f} L{x+w/2-2:.1f},{y-h-14:.1f} L{x+w/2:.1f},{y-h:.1f}", PAPER, INK, 1.1)
    o += ln(x - w / 2, y - h, x + w / 2, y - h, None, 1.5, OCH)
    return o


def footprint(x, y, dirx=1):
    o = p(f"M{x:.1f},{y:.1f} q{8*dirx:.1f},-5 {17*dirx:.1f},0 q{-4*dirx:.1f},6 {-17*dirx:.1f},0 Z", "none", INK, 0.8)
    o += dot(x + 20 * dirx, y - 2, 2.0, INK)
    return o


# ---------- 334 ----------
o = base(334, "有若之丧，悼公吊焉，子游摈，由左", "阶前宾主二位，引导者中央偏右，空地一道足印。", "由左", "", "由左")
o += [ln(96, 336, 684, 336, None, 1.2, BR), ln(96, 340, 684, 340, None, 0.6, LG)]
# 阶三级
for k, (x1, x2, y) in enumerate(((300, 480, 330), (312, 468, 322), (324, 456, 314))):
    o += [ln(x1, y, x2, y, None, 1.1, BR)]
    o += [ln(x1, y, x1, y + 7, None, 0.7, BR), ln(x2, y, x2, y + 7, None, 0.7, BR)]
# 门框一线
o += [ln(570, 336, 570, 200, None, 1.2, BR), ln(626, 336, 626, 200, None, 1.2, BR)]
o += [ln(560, 200, 636, 200, None, 1.4, BR), ln(570, 208, 626, 208, None, 0.6, LG)]
# 宾（左）、主（右）
o += [garb(252, 336, 62, 96)]
o += [ring(252, 336 - 78, 7.0, 1.0, INK)]
o += [garb(384, 336, 64, 100)]
o += [ring(384, 336 - 80, 7.2, 1.0, INK)]
# 引导者：侧倾，袖口抬起（赭）
o += [garb(468, 336, 66, 100)]
o += [ring(466, 258, 7.2, 1.0, INK)]
o += [p("M492,298 L502,286", stroke=INK, sw=3.2)]
o += [p("M502,286 L514,274", stroke=OCH, sw=4.0)]
o += [p("M516,272 q5,-1 6,3", stroke=INK, sw=1.4)]
# 左侧空地足印
o += [footprint(176, 334, 1), footprint(202, 337, 1)]
put(334, o)

# ---------- 335 ----------
o = base(335, "齐穀王姬之丧，鲁庄公为之大功", "两门并置，左门内女子背影出行，两门以名分链相连。", "主嫁", "", "主嫁")
# 左重门
o += [ln(150, 340, 150, 196, None, 1.5, BR), ln(292, 340, 292, 196, None, 1.5, BR)]
o += [ln(138, 196, 304, 196, None, 1.7, BR), ln(146, 206, 296, 206, None, 0.7, LG)]
o += [ln(148, 340, 294, 340, None, 2.4, OCH)]
o += [ln(150, 332, 292, 332, None, 0.6, LG)]
# 门内女子背影
o += [side(216, 340, 1.35, stride=16, dirx=1)]
o += [p("M180,300 L180,340", stroke=LG, sw=0.8), p("M262,300 L262,340", stroke=LG, sw=0.8)]
# 右远门（更小）
o += [ln(540, 340, 540, 236, None, 1.1, LG), ln(618, 340, 618, 236, None, 1.1, LG)]
o += [ln(532, 236, 626, 236, None, 1.2, LG)]
# 名分链
o += [ln(292, 268, 540, 268, "6 5", 0.7, LG)]
for x in (354, 416, 478):
    o += [ln(x, 264, x, 272, None, 1.0, BR)]
o += [ln(96, 340, 684, 340, None, 1.0, BR)]
put(335, o)

# ---------- 336 ----------
o = base(336, "晋献公之丧，秦穆公使人吊公子重耳", "荒居门外旷地，踞坐者与空箧；远路自画外斜入。", "弗受", "", "弗受")
o += [ln(96, 342, 684, 342, None, 1.1, BR)]
# 踞坐背影（低坐）
o += [ring(196, 264, 7.4, 1.0, INK)]
o += [p("M182,274 C176,286 174,296 178,304 L214,304 C218,294 216,282 210,274 Z", PAPER, INK, 1.3)]
o += [p("M178,304 L156,318 C150,322 152,328 160,328 L232,328 C240,328 240,320 234,316 L214,304 Z", PAPER, INK, 1.3)]
o += [ln(160, 316, 232, 316, None, 0.7, LG)]
o += [ln(150, 330, 240, 330, None, 1.4, BR)]
# 空箧
o += [case_(330, 328, 66, 34, True)]
o += [p("M300,296 L304,312 L356,312 L352,296", stroke=LG, sw=0.6)]
# 远路斜入
o += [ln(684, 176, 512, 224, None, 0.8, LG), ln(684, 196, 520, 236, None, 0.8, LG)]
# 车影
o += [rc(580, 190, 66, 22, PAPER, LG, 0.9, 3), dot(590, 214, 4.5, LG), dot(636, 214, 4.5, LG)]
o += [ln(640, 190, 660, 178, None, 0.8, LG)]
put(336, o)

# ---------- 337 ----------
o = base(337, "稽颡而不拜，哭而起，起而不私", "庭中一人跪伏额触地，身后立者；三步之次。", "三动", "", "三动")
o += [ln(96, 338, 684, 338, None, 1.1, BR)]
# 伏者
o += [p("M176,336 C176,322 186,314 200,312 L240,306 C262,302 278,304 288,312 L300,336 Z", PAPER, INK, 1.4)]
o += [ring(190, 322, 6.4, 1.0, INK)]
o += [p("M184,327 q-8,3 -12,7", stroke=INK, sw=1.2)]
o += [p("M196,314 L230,306", stroke=INK, sw=2.2)]
o += [p("M214,322 L186,334", stroke=INK, sw=1.9)]
o += [p("M222,318 L196,330", stroke=INK, sw=1.4)]
o += [ln(262, 312, 292, 332, None, 0.6, LG)]
# 三道平行短线
for k, x in enumerate((344, 368, 392)):
    o += [ln(x, 326, x + 20, 326, None, 1.4 if k == 0 else 1.0, OCH if k == 0 else BR)]
# 立者
o += [garb(470, 338, 64, 100)]
o += [ring(470, 338 - 80, 7.2, 1.0, INK)]
o += [p("M500,296 L516,316", stroke=OCH, sw=2.2)]
put(337, o)

# ---------- 338 ----------
o = base(338, "帷殡，非古也，自敬姜之哭穆伯始也", "堂上帷幕垂梁、帷后柩形；帷前跪坐，堂下立者。", "帷堂", "", "帷堂")
# 堂台
o += [ln(150, 306, 500, 306, None, 1.4, BR), ln(150, 306, 150, 250, None, 1.0, BR)]
# 帷幕
o += [ln(200, 306, 200, 156, None, 1.2, BR), ln(342, 306, 342, 156, None, 1.2, BR)]
o += [ln(194, 156, 348, 156, None, 1.5, BR)]
for x in (214, 250, 286, 322):
    o += [p(f"M{x},158 L{x-2},304", stroke=LG, sw=0.6)]
o += [ln(202, 170, 224, 176, None, 2.0, OCH)]
o += [ln(318, 170, 340, 176, None, 2.0, OCH)]
# 帷后柩
o += [p("M218,262 L326,262 L320,304 L224,304 Z", PAPER, LG, 1.1)]
o += [ln(214, 262, 330, 262, None, 1.3, LG), ln(218, 270, 326, 270, None, 0.6, LG)]
o += [ln(224, 296, 320, 296, None, 0.5, LG)]
# 帷前跪坐
o += [ring(386, 276, 7.2, 1.0, INK)]
o += [p("M374,284 L398,284 L404,312 L368,312 Z", PAPER, INK, 1.3)]
o += [p("M368,312 L356,330 L424,330 L404,312", PAPER, INK, 1.3)]
o += [ln(370, 316, 418, 316, None, 0.6, LG)]
o += [p("M372,292 L360,304", stroke=INK, sw=1.4)]
# 堂下
o += [ln(96, 338, 684, 338, None, 1.1, BR), ln(430, 338, 500, 338, None, 0.6, LG)]
o += [garb(560, 338, 62, 96)]
o += [ring(560, 338 - 78, 7.0, 1.0, INK)]
for k in range(3):
    y = 318 + k * 7
    o += [ln(432 + k * 7, y, 500 - k * 8, y, None, 0.9, BR)]
    o += [ln(432 + k * 7, y, 432 + k * 7, y + 7, None, 0.6, BR)]
put(338, o)

# ---------- 339 ----------
o = base(339, "丧礼，哀戚之至也。节哀，顺变也", "长阶自左最高处渐低渐缓，每三级一道横痕。", "顺变", "", "顺变")
x, y = 130.0, 148.0
for k in range(13):
    w = 42
    o += [ln(x, y, x + w, y, None, 1.2, OCH if k == 0 else BR)]
    o += [ln(x, y, x, y + 40, None, 0.9, BR)]
    if k % 3 == 2:
        o += [ln(x + 6, y + 10, x + w - 6, y + 10, None, 0.6, LG)]
    x += w
    y += 13.5 - k * 0.55
o += [ln(x, y, x, 342, None, 0.9, BR)]
o += [ln(96, 342, 684, 342, None, 1.0, LG)]
# 右侧极细平行线
o += [p("M300,118 L664,206", stroke=LG, sw=0.4)]
o += [p("M300,124 L664,212", stroke=LG, sw=0.4)]
put(339, o)

# ---------- 340 ----------
o = base(340, "复，尽爱之道也，有祷祠之心焉", "屋脊一线横过上方，脊上一人背影；院地空，地上一件叠衣。", "复", "", "复")
# 墨色渐暗（横向淡线渐密）
import random as _rd
_rd.seed(3)
for k in range(6):
    y = 108 + k * 8
    o += [ln(96 + _rd.randint(0, 40), y, 320 - _rd.randint(0, 30), y, None, 0.3 + k * 0.05, LG)]
    o += [ln(486 + _rd.randint(0, 30), y, 684 - _rd.randint(0, 40), y, None, 0.3 + k * 0.05, LG)]
# 屋脊与檐
o += [ln(150, 194, 640, 194, None, 2.4, BR)]
o += [ln(150, 202, 640, 202, None, 0.8, LG)]
for _x in range(156, 640, 22):
    o += [ln(_x, 194, _x, 201, None, 0.5, LG)]
o += [p("M150,194 q-8,-6 -6,-14", stroke=BR, sw=1.6), p("M640,194 q8,-6 6,-14", stroke=BR, sw=1.6)]
o += [p("M120,206 L104,214", stroke=LG, sw=0.6), p("M670,206 L686,214", stroke=LG, sw=0.6)]
# 脊上背影
o += [ring(400, 138, 7.4, 1.0, INK)]
o += [p("M384,150 L416,150 L422,192 L378,192 Z", PAPER, INK, 1.3)]
o += [p("M384,154 L366,168 L374,176", PAPER, INK, 1.0), p("M416,154 L434,168 L426,176", PAPER, INK, 1.0)]
o += [ln(396, 156, 390, 176, None, 1.8, OCH)]
o += [ln(406, 152, 412, 178, None, 0.8, LG)]
# 院地空白 + 叠衣
o += [ln(96, 336, 684, 336, None, 0.8, LG)]
o += [rc(292, 316, 64, 12, PAPER, INK, 1.1, 2), rc(298, 304, 52, 12, PAPER, INK, 1.1, 2)]
o += [ln(298, 316, 350, 316, None, 0.5, LG)]
o += [ln(298, 310, 350, 310, None, 0.5, LG)]
put(340, o)

# ---------- 341 ----------
o = base(341, "拜、稽颡，哀戚之至隐也", "素地一人伏形：背脊、散袖、额触地，衣摆摊开。", "至隐", "", "至隐")
o += [ln(96, 336, 684, 336, None, 0.5, LG)]
# 衣摆先摊（在人身之后）
# 衣摆（自髋向后摊开，不闭合）
o += [p("M300,312 L356,336", stroke=INK, sw=1.5)]
o += [p("M306,298 L360,328", stroke=INK, sw=1.1)]
o += [p("M318,306 L364,332", stroke=LG, sw=0.7)]
o += [p("M330,314 L370,336", stroke=OCH, sw=1.4)]
# 头（额触地）
o += [ring(236, 312, 8.6, 1.0, INK)]
o += [dot(230, 303, 3.2, INK)]
o += [p("M244,306 q8,-3 13,2", stroke=INK, sw=1.0)]
# 躯干（背脊）
o += [p("M246,318 C268,304 288,300 302,304", stroke=INK, sw=3.0)]
o += [ln(298, 300, 302, 314, None, 1.2, INK)]
# 前臂撑地
o += [p("M252,320 L222,330 L204,334", stroke=INK, sw=2.0)]
o += [p("M204,334 l-9,1", stroke=INK, sw=1.2)]
# 折腿：股平、胫回折
o += [p("M302,306 L332,312 L338,332", stroke=INK, sw=2.0)]
o += [ln(330, 312, 344, 330, None, 0.8, LG)]
o += [ln(186, 334, 214, 334, None, 0.4, LG)]
put(341, o)

# ---------- 342 ----------
o = base(342, "饭用米、贝，弗忍虚也", "素席上两小器：竹笲盛米、漆盒盛贝三枚。", "弗忍虚", "", "弗忍虚")
o += [rc(180, 190, 380, 148, "none", BR, 1.1, 2)]
o += [ln(186, 330, 554, 330, None, 0.6, LG)]
# 竹笲
o += [p("M252,236 L260,300 L336,300 L344,236 Z", PAPER, INK, 1.3)]
o += [p("M246,236 L350,236", stroke=INK, sw=1.7)]
o += [p("M252,244 L344,244", stroke=LG, sw=0.8)]
for k in range(6):
    o += [ln(254 + k * 15, 250, 256 + k * 15, 298, None, 0.5, LG)]
# 米粒
import random
random.seed(7)
for _ in range(26):
    xx = 266 + random.random() * 62
    yy = 258 + random.random() * 34
    o += [dot(xx, yy, 1.6, INK)]
# 漆小盒
o += [p("M404,258 L410,302 L520,302 L526,258 Z", PAPER, INK, 1.3)]
o += [p("M398,258 L532,258", stroke=INK, sw=1.6)]
o += [p("M398,252 L532,252", stroke=OCH, sw=1.8)]
# 贝三枚（扇形）
for k, bx in enumerate((436, 466, 496)):
    o += [p(f"M{bx},294 q-13,-16 0,-24 q13,8 0,24 Z", PAPER, INK, 1.0)]
    o += [ln(bx, 272, bx, 294, None, 0.5, LG)]
put(342, o)

# ---------- 343 ----------
o = base(343, "铭，明旌也", "庭中长旗一面，旗上墨痕示意名号；左侧短木为「重」。", "明旌", "", "明旌")
o += [ln(96, 338, 684, 338, None, 1.0, BR)]
# 旗杆
o += [ln(300, 338, 300, 138, None, 1.6, BR)]
o += [ln(296, 138, 306, 138, None, 1.2, BR)]
# 旗面
o += [p("M302,150 L392,158 L386,262 L302,258 Z", PAPER, INK, 1.3)]
o += [p("M338,156 L334,256", stroke=INK, sw=2.2)]
o += [p("M346,157 L342,257", stroke=INK, sw=0.9)]
# 旗角折（赭）
o += [p("M386,262 L370,250 L372,268 Z", PAPER, OCH, 1.4)]
o += [ln(340, 262, 372, 264, None, 0.5, LG)]
# 短木（重）
o += [ln(470, 338, 470, 300, None, 1.6, BR)]
o += [ln(462, 300, 478, 300, None, 1.4, BR)]
o += [ln(466, 306, 474, 306, None, 0.6, LG)]
put(343, o)

# ---------- 344 ----------
o = base(344, "奠以素器，以生者有哀素之心也", "地上两器同形：左素面无纹，右有三道回纹。", "哀素", "", "哀素")
o += [ln(96, 340, 684, 340, None, 1.1, BR)]
o += [ln(340, 318, 344, 340, None, 0.5, LG)]
for cx, deco in ((268, 0), (432, 1)):
    o += [p(f"M{cx-46},262 L{cx-38},322 L{cx+38},322 L{cx+46},262 Z", PAPER, INK, 1.4)]
    o += [p(f"M{cx-52},262 L{cx+52},262", stroke=INK, sw=1.7)]
    o += [p(f"M{cx-50},268 L{cx+50},268", stroke=LG, sw=0.7)]
    if deco:
        for k in range(3):
            yy = 282 + k * 13
            o += [p(f"M{cx-24},{yy} h11 v7 h-7 v-3", stroke=OCH if k == 1 else INK, sw=1.2)]
            o += [p(f"M{cx+6},{yy} h11 v7 h-7 v-3", stroke=OCH if k == 1 else INK, sw=1.2)]
    else:
        o += [p(f"M{cx-30},290 L{cx+30},290", stroke=LG, sw=1.4)]
put(344, o)

# ---------- 345 ----------
o = base(345, "辟踊，哀之至也，有算，为之节文也", "四组九点，组间留白；左侧四道短横示三、五、七、九。", "有算", "", "有算")
for g, gx in enumerate((258, 356, 454, 552)):
    for c in range(3):
        for r in range(3):
            o += [dot(gx + c * 14, 176 + r * 16, 2.6, INK)]
    o += [ln(gx - 12, 208, gx + 40, 208, None, 0.5, LG)]
lens = (18, 26, 34, 44)
for k, L in enumerate(lens):
    y = 180 + k * 18
    o += [ln(140, y, 140 + L, y, None, 1.6 if k == 3 else 1.1, OCH if k == 3 else BR)]
put(345, o)
print("ok 334-345")
