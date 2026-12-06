# -*- coding: utf-8 -*-
"""图一·故事图 补绘 第 16 批（课 226–237）。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import (t, vs, ln, rc, p, dot, ring, hatch, shade, table, mat, wall, door, steps,
                 dou, gui, zu, jue, yu, slips, board, ju, PAPER, INK, OCH, BR, LG, LINE)
from scene import base, put


def fig_kneel(x, y, s=1.0):
    o = ring(x, y - 40 * s, 6.6 * s, 1.0, INK)
    o += ln(x, y - 33 * s, x, y - 28 * s, None, 0.9, INK)
    o += p(f"M{x-11*s:.1f},{y-28*s:.1f} l{22*s:.1f},0 l{4*s:.1f},{18*s:.1f} l{-30*s:.1f},0 Z", PAPER, INK, 1.1)
    o += ln(x - 13 * s, y - 10 * s, x - 22 * s, y, None, 1.3, INK)
    o += ln(x + 11 * s, y - 10 * s, x + 2 * s, y, None, 1.3, INK)
    o += ln(x - 9 * s, y - 8 * s, x - 2 * s, y - 2 * s, None, 1.0, INK)
    return o


def fig_back(x, y, s=1.0):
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


def shoe(x, y, w=34, h=9, trim=False):
    """屦：鞋身＋翘头；trim 为丝饰缝线。"""
    o = p(f"M{x:.1f},{y:.1f} q0,{-h:.1f} {w*0.34:.1f},{-h:.1f} q{w*0.5:.1f},0 {w*0.5:.1f},{h*0.5:.1f} q{w*0.16:.1f},{h*0.5:.1f} {-w*0.16:.1f},{h*0.5:.1f} Z", PAPER, INK, 1.1)
    o += ln(x + 3, y, x + w * 0.86, y, None, 1.2, INK)
    o += p(f"M{x + w * 0.86:.1f},{y:.1f} q5,-5 7,-10", stroke=INK, sw=1.3)
    o += ln(x + 2, y - 3, x + 2, y, None, 1.0, BR)
    if trim:
        o += ln(x + w * 0.42, y - h * 0.72, x + w * 0.42, y, None, 0.8, OCH)
    return o


def mound(x, y, w=64, h=34):
    return p(f"M{x-w/2:.1f},{y:.1f} q{w*0.12:.1f},{-h*1.15:.1f} {w/2:.1f},{-h*1.15:.1f} q{w*0.38:.1f},0 {w/2:.1f},{h*1.15:.1f} Z", PAPER, INK, 1.2)


def cap(x, y, w=64, h=44, seams=4, vertical=True):
    """冠：圆弧顶＋帽檐，缝线竖或横。"""
    o = p(f"M{x-w/2:.1f},{y:.1f} q0,{-h*1.2:.1f} {w/2:.1f},{-h*1.2:.1f} q{w/2:.1f},0 {w/2:.1f},{h*1.2:.1f} Z", PAPER, INK, 1.4)
    o += ln(x - w / 2 - 4, y, x + w / 2 + 4, y, None, 1.6, INK)
    if vertical:
        for k in range(seams):
            xx = x - w * 0.36 + k * (w * 0.72 / (seams - 1))
            o += '<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="0.6"/>' % (xx, y - 2, x, y - h * 1.4, xx + (xx - x) * 0.1, y - 2, LG)
    else:
        for k in range(seams):
            yy = y - (k + 1) * (h * 1.1 / (seams + 1))
            half = w / 2 * (0.96 - 0.02 * k)
            o += '<path d="M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" fill="none" stroke="%s" stroke-width="0.6"/>' % (x - half, yy + 2, x, yy - 4, x + half, yy + 2, LG)
    return o


# ---------- 226 ----------
o = base(226, "有子盖既祥而丝屦、组缨", "阶上二屦相隔一级；组缨一结在下屦。", "祥而稍饰", "", "丝屦")
o += [ln(110, 300, 380, 300, None, 1.8, BR), ln(380, 300, 380, 252, None, 1.8, BR)]
o += [ln(380, 252, 660, 252, None, 1.8, BR), ln(110, 300, 110, 340, None, 1.2, BR), ln(660, 252, 660, 340, None, 1.2, BR)]
o += [ln(380, 300, 660, 300, "2 8", 0.4, LG)]
# 下阶：丝屦一双，组缨结
o += [shoe(176, 296, 52, 10, True), shoe(238, 296, 52, 10, True)]
o += [ln(264, 292, 274, 280, None, 1.2, OCH), p("M276,276 q-10,-6 -4,-12 q8,4 4,12", stroke=OCH, sw=1.6), p("M278,278 q10,-8 4,-14 q-8,4 -4,14", stroke=OCH, sw=1.6), dot(276, 278, 2.2, OCH)]
# 上阶：素屦一双，旁素帛
o += [shoe(432, 248, 52, 10), shoe(494, 248, 52, 10)]
o += [rc(548, 228, 40, 18, PAPER, LG, 1.0), ln(548, 237, 588, 237, None, 0.6, LG)]
# 白冠挂架
o += [ln(614, 340, 614, 196, None, 1.5, BR), ln(590, 196, 664, 196, None, 1.5, BR)]
o += [cap(626, 246, 60, 40, 0, True), p("M640,246 q8,22 2,40", stroke=LG, sw=1.0)]
put(226, o)

# ---------- 227 ----------
o = base(227, "死而不吊者三", "畏、压、溺：三处皆无尸无血。", "不吊三者", "", "三死")
for x in (306, 496):
    o += [ln(x, 158, x, 322, None, 0.5, LG)]
o += [ln(96, 322, 668, 322, None, 1.0, LG)]
# 左：畏——夹巷，墙头持械者，巷口可走
o += [rc(112, 236, 62, 86, PAPER, BR, 1.2), rc(232, 236, 62, 86, PAPER, BR, 1.2)]
for x in (112, 232):
    o += [hatch(x + 2, 240, 58, 3, 7, LG, 0.45), ln(x, 236, x + 62, 236, None, 1.8, BR)]
o += ['<ellipse cx="204" cy="316" rx="24" ry="5" fill="none" stroke="%s" stroke-width="1.0"/>' % INK]
o += [fig_kneel(130, 234, 0.58), fig_kneel(258, 234, 0.58)]
o += [ln(140, 220, 160, 258, None, 1.2, INK), p("M160,258 l-3,8 l8,-4 Z", PAPER, INK, 0.9)]
o += [ln(262, 220, 240, 258, None, 1.2, INK), p("M240,258 l3,8 l-8,-4 Z", PAPER, INK, 0.9)]
o += [ln(190, 322, 218, 322, None, 2.6, OCH)]
# 中：压——崖覆，裂石，窄道压痕
o += [p("M316,322 L316,204 L392,192 L424,238 L400,322 Z", PAPER, BR, 1.3)]
o += [hatch(320, 200, 92, 4, 8, LG, 0.4)]
o += [p("M394,194 L446,222", stroke=BR, sw=2.0)]
o += [p("M360,214 l22,30 l-12,26", stroke=BR, sw=1.0), p("M378,206 l-8,40", stroke=BR, sw=0.8)]
o += [p("M424,268 l34,-8 l10,20 l-30,12 Z", PAPER, INK, 1.2), p("M436,272 l10,12", stroke=BR, sw=0.8)]
o += [ln(424, 322, 496, 322, None, 1.6, BR), ln(424, 308, 496, 308, "2 6", 0.5, LG)]
o += ['<ellipse cx="452" cy="318" rx="18" ry="4" fill="none" stroke="%s" stroke-width="1.1"/>' % INK]
# 右：溺——河、桥、船、涟漪
o += [p("M506,292 q40,-8 80,0 q40,8 80,0", stroke=BR, sw=0.9), p("M506,310 q40,-8 80,0 q40,8 80,0", stroke=BR, sw=0.9)]
o += [ln(512, 278, 664, 278, None, 2.0, BR)]
o += [ln(512, 258, 664, 258, None, 1.0, OCH)]
for x in (540, 580, 620, 656):
    o += [ln(x, 258, x, 278, None, 0.7, BR)]
o += [ln(520, 278, 520, 322, None, 1.2, BR), ln(656, 278, 656, 322, None, 1.2, BR)]
o += [p("M556,344 q24,10 48,0 l-8,11 l-32,0 Z", PAPER, BR, 1.2), ln(580, 344, 572, 280, None, 1.0, BR), ln(588, 344, 596, 280, None, 1.0, BR)]
o += ['<ellipse cx="614" cy="300" rx="26" ry="6" fill="none" stroke="%s" stroke-width="2.2"/>' % INK]
o += ['<ellipse cx="614" cy="300" rx="12" ry="2.4" fill="none" stroke="%s" stroke-width="1.0"/>' % INK]
put(227, o)

# ---------- 228 ----------
o = base(228, "子路有姊之丧，可以除之矣而弗除", "匣中麻服未收，二人对坐无言。", "弗忍除服", "", "姊丧")
o += [mat(380, 320, 470, 18)]
o += [rc(196, 274, 96, 40, PAPER, BR, 1.3), ln(196, 286, 292, 286, None, 1.8, OCH)]
o += [p("M196,274 L282,262 L288,244 L202,256 Z", PAPER, BR, 1.2), ln(200, 266, 284, 254, None, 0.5, LG)]
o += [hatch(204, 290, 78, 3, 5, LG, 0.45), p("M212,308 q20,-6 40,0 q20,6 34,-2", stroke=BR, sw=1.1)]
o += [fig_kneel(150, 300, 1.0), ln(166, 288, 190, 276, None, 1.4, INK)]
o += [fig_kneel(452, 300, 1.0)]
o += [ln(478, 290, 520, 300, None, 1.0, LG)]
o += [p("M120,190 l0,-70 l54,0", stroke=BR, sw=1.0), ln(174, 120, 196, 262, "2 8", 0.4, LG)]
put(228, o)

# ---------- 229 ----------
o = base(229, "大公封于营丘，比及五世皆反葬于周", "五丘同向朝西；第六处空留界痕。", "反葬于周", "", "五世")
o += [ln(90, 300, 680, 300, None, 1.1, LG)]
for k in range(5):
    x = 140 + k * 78
    o += [mound(x, 300, 66, 38)]
    o += [rc(x - 9, 276, 18, 24, PAPER, BR, 1.0), ln(x - 12, 300, x + 12, 300, None, 1.6, OCH)]
o += [ln(500, 300, 500, 280, None, 1.2, BR), ln(572, 300, 572, 280, None, 1.2, BR), ln(500, 280, 572, 280, "3 7", 0.5, LG), t(536, 270, "第六处未起坟", 5.2, LG)]
o += [p("M120,300 l0,-14", stroke=BR, sw=0.9)]
o += [p("M620,296 q0,-11 13,-12 q15,-1 19,9 q2,7 -6,7 Z", PAPER, INK, 1.1), p("M650,290 l10,-8 l2,10 Z", PAPER, INK, 1.0), ln(654, 282, 652, 276, None, 1.0, INK)]
o += [p("M652,294 q14,4 20,-2", stroke=OCH, sw=1.6)]
o += [ln(652, 284, 650, 278, None, 1.0, INK), ln(658, 282, 658, 277, None, 1.0, INK), ln(628, 296, 628, 302, None, 1.0, INK), ln(644, 296, 644, 302, None, 1.0, INK)]
o += [ln(90, 232, 540, 232, None, 0.4, LG)]
put(229, o)

# ---------- 230 ----------
o = base(230, "伯鱼之母死，期而犹哭", "席上空碗一双箸；青年背立，长者倚柱。", "过期犹哭", "", "期哭")
o += [ln(90, 306, 680, 306, None, 1.0, LG)]
o += [mat(219, 304, 118, 16)]
o += [p("M184,296 q0,-13 14,-13 q14,0 14,13 Z", PAPER, INK, 1.1)]
o += [ln(180, 298, 216, 298, None, 1.6, OCH)]
o += [ln(226, 296, 258, 288, None, 1.0, BR), ln(228, 299, 260, 291, None, 0.9, BR)]
o += [fig_back(410, 306, 1.3)]
o += [ln(548, 200, 548, 306, None, 2.0, BR), ln(526, 200, 660, 200, None, 1.6, BR), ln(548, 250, 572, 250, None, 2.4, OCH)]
o += [fig_side(606, 306, 0.95, 10, 0, 12, -1)]
o += [ln(596, 274, 566, 262, None, 1.2, INK)]
for (x, y, a) in ((300, 322, 18), (352, 328, -12), (256, 330, 6), (470, 330, 24), (640, 328, -8)):
    o += ['<g transform="rotate(%d %d %d)"><path d="M%d,%d q7,-4 13,0 q-6,4 -13,0" fill="none" stroke="%s" stroke-width="0.9"/></g>' % (a, x, y, x, y, BR)]
put(230, o)

# ---------- 231 ----------
o = base(231, "舜葬于苍梧之野，盖三妃未之从也", "上：孤坟与三小丘隔空；下：墓中缝对称。", "妃不衬葬", "", "苍梧")
o += [ln(100, 238, 660, 238, "2 6", 0.5, LG)]
o += [p("M110,224 q60,-26 130,-12 q70,14 150,-2", stroke=LG, sw=0.5), p("M420,226 q70,-16 140,-4 q60,10 100,2", stroke=LG, sw=0.5)]
o += [mound(330, 222, 96, 48), rc(320, 194, 20, 28, PAPER, BR, 1.0), ln(314, 222, 346, 222, None, 1.8, OCH)]
for k in range(3):
    o += [mound(566 + k * 34, 222, 30, 16)]
o += [ln(392, 220, 512, 220, "2 8", 0.4, LG), t(452, 212, "地无径", 5.2, LG)]
# 下：墓顶中缝，两石对称
o += [p("M180,320 L196,276 L584,276 L600,320 Z", PAPER, BR, 1.4)]
o += [hatch(206, 282, 370, 3, 8, LG, 0.25)]
o += [ln(390, 276, 390, 320, None, 1.8, BR), ln(396, 276, 396, 320, None, 1.8, BR)]
o += [rc(346, 244, 26, 32, PAPER, BR, 1.1), ln(340, 276, 378, 276, None, 2.0, OCH)]
o += [rc(420, 244, 26, 32, PAPER, BR, 1.1), ln(414, 276, 452, 276, None, 0.8, LG)]
o += [t(478, 306, "中缝分二", 5.2, LG)]
put(231, o)

# ---------- 232 ----------
o = base(232, "曾子之丧，浴于爨室", "左正寝：坎、垼、三器；右灶间：灶与旧盆。", "浴于爨室", "", "爨室")
o += [ln(378, 176, 378, 320, None, 2.0, BR), ln(378, 176, 378, 320, None, 0.8, LG)]
o += [ln(96, 320, 660, 320, None, 1.2, BR)]
o += [rc(132, 232, 130, 46, PAPER, INK, 1.3), ln(132, 246, 262, 246, None, 0.9, LG), ln(136, 278, 136, 292, None, 1.2, BR), ln(258, 278, 258, 292, None, 1.2, BR)]
o += [p("M282,320 l0,-18 l44,0 l0,18", stroke=BR, sw=1.2), ln(286, 306, 322, 306, "2 5", 0.5, LG)]
o += [hatch(300, 318, 8, 2, 3, LG, 0.4)]
o += [p("M182,320 q0,-16 12,-16 q12,0 12,16 Z", PAPER, BR, 1.0)]
o += [p("M214,320 q0,-12 10,-12 q10,0 10,12 Z", PAPER, INK, 1.0), ln(222, 308, 222, 302, None, 1.0, INK)]
o += [p("M246,320 q0,-22 9,-22 q9,0 9,22 Z", PAPER, INK, 1.1), ln(252, 298, 252, 292, None, 1.0, INK)]
o += [ln(270, 320, 276, 320, None, 1.6, OCH)]
o += [rc(420, 246, 140, 74, PAPER, BR, 1.3), ln(420, 258, 560, 258, None, 1.0, BR), p("M440,320 l0,-26 q22,-8 44,0 l0,26", PAPER, BR, 1.1), ln(436, 306, 492, 306, None, 1.8, OCH)]
o += [p("M470,258 q0,-18 16,-18 q16,0 16,18 Z", PAPER, INK, 1.1)]
for k in range(4):
    o += [ln(584 + k * 8, 320, 592 + k * 8, 288, None, 1.6, BR)]
o += [p("M520,320 q0,-14 12,-14 q12,0 12,14 Z", PAPER, INK, 1.0)]
put(232, o)

# ---------- 233 ----------
o = base(233, "大功废业；或曰大功诵可也", "左：简笔砚在案，席积尘；右：独一卷与水碗。", "废业与诵", "", "废业")
o += [rc(368, 180, 20, 136, PAPER, BR, 1.3), ln(368, 226, 388, 226, None, 1.0, BR), ln(368, 272, 388, 272, None, 1.0, BR)]
o += [ln(360, 316, 396, 316, None, 2.0, BR)]
o += [table(120, 300, 280, 8, 26)]
o += [slips(150, 264, 60, 12) if False else rc(152, 260, 66, 14, PAPER, BR, 0.9)]
for k in range(5):
    o += [ln(156 + k * 12, 261, 156 + k * 12, 273, None, 0.4, LG)]
o += [ln(232, 270, 256, 264, None, 2.0, OCH), p("M254,265 q8,-3 12,2 q-8,2 -12,-2 Z", PAPER, INK, 0.9)]
o += [p("M276,274 q10,-4 18,0 q-8,6 -18,0", stroke=BR, sw=1.0)]
o += [mat(205, 310, 92, 16), hatch(166, 300, 78, 2, 4, LG, 0.35)]
o += [table(430, 610, 280, 8, 26)]
o += [rc(456, 258, 90, 16, PAPER, BR, 0.9), ln(500, 258, 500, 274, None, 0.8, BR)]
for k in range(4):
    o += [ln(462 + k * 22, 259, 462 + k * 22, 273, None, 0.35, LG)]
o += [p("M566,274 q0,-14 12,-14 q12,0 12,14 Z", PAPER, INK, 1.0), ln(560, 276, 592, 276, None, 1.4, OCH)]
o += [mat(511, 310, 92, 16), hatch(472, 300, 78, 3, 4, BR, 0.45)]
put(233, o)

# ---------- 234 ----------
o = base(234, "子张病，召申祥而语之", "老者倚床，青年跪侧；灯在床脚。", "病中嘱", "", "子张")
o += [rc(292, 212, 12, 62, PAPER, BR, 1.2), ln(292, 220, 304, 220, None, 0.8, BR)]
o += [rc(296, 250, 204, 20, PAPER, INK, 1.3), ln(300, 270, 300, 302, None, 1.4, BR), ln(496, 270, 496, 302, None, 1.4, BR)]
o += [ring(348, 220, 8, 1.0, INK), p("M336,232 q12,-9 26,0 l6,16 q-19,6 -38,0 Z", PAPER, INK, 1.2)]
o += [p("M382,240 q54,-10 112,-2 l0,10 q-58,6 -112,2 Z", PAPER, LG, 1.0), ln(400, 240, 400, 252, None, 0.4, LG)]
o += [ln(356, 246, 376, 262, None, 1.5, INK), p("M374,260 q6,3 8,-1", stroke=INK, sw=1.1)]
o += [fig_kneel(572, 306, 1.0), ln(558, 284, 516, 264, None, 1.2, INK)]
o += [table(160, 240, 296, 8, 22)]
o += [ln(120, 186, 120, 306, None, 1.2, BR), ln(120, 186, 196, 186, None, 1.0, BR), rc(132, 196, 18, 72, PAPER, LG, 0.9)]
o += [ln(516, 302, 516, 284, None, 1.4, BR), p("M508,284 q8,10 16,0 Z", PAPER, BR, 1.1), p("M516,282 q-4,-8 0,-12 q5,4 1,10", stroke=OCH, sw=1.4)]
put(234, o)

# ---------- 235 ----------
o = base(235, "曾子曰：始死之奠，其馀阁也与", "空床未整；阁上豆与罐，席上一空盘。", "奠于阁", "", "馀阁")
o += [rc(160, 232, 170, 50, PAPER, INK, 1.3), p("M160,246 q42,-14 84,0 q46,14 86,-2", stroke=LG, sw=1.0), ln(164, 282, 164, 300, None, 1.3, BR), ln(326, 282, 326, 300, None, 1.3, BR)]
o += [ln(380, 300, 380, 196, None, 1.6, BR), ln(500, 300, 500, 196, None, 1.6, BR), ln(376, 244, 504, 244, None, 1.4, BR), ln(376, 208, 504, 208, None, 1.4, BR)]
o += [dou(410, 208, 0.9), ln(400, 208, 420, 208, None, 1.5, OCH)]
o += [p("M452,244 q0,-18 14,-18 q14,0 14,18 Z", PAPER, INK, 1.0), rc(458, 222, 18, 6, PAPER, OCH, 1.1)]
o += [mat(570, 304, 96, 16)]
o += ['<ellipse cx="588" cy="292" rx="24" ry="7" fill="none" stroke="%s" stroke-width="1.2"/>' % INK]
o += [dot(560, 216, 1.4, LG), dot(566, 222, 1.0, LG), dot(470, 232, 1.2, LG)]
put(235, o)

# ---------- 236 ----------
o = base(236, "小功不为位也者，是委巷之礼也", "左散席无次，右列席有序，前留空席。", "位有次", "", "为位")
o += [ln(378, 170, 378, 316, "2 8", 0.5, LG)]
for (x, y, a) in ((130, 232, -10), (216, 288, 14), (156, 300, 6), (250, 212, -6)):
    o += ['<g transform="rotate(%d %d %d)"><rect x="%d" y="%d" width="66" height="20" fill="none" stroke="%s" stroke-width="1.0"/></g>' % (a, x + 33, y + 10, x, y, BR)]
o += [p("M176,296 q12,-6 24,0 q-12,5 -24,0", stroke=BR, sw=1.2)]
for k in range(4):
    for m in range(2):
        x = 420 + m * 88 + (k % 2) * 10
        y = 300 - k * 34
        w = 74 if k > 2 else 64
        o += [rc(x, y, w, 20, PAPER, BR, 1.0), p(f"M{x+16},{y+12} q12,-6 24,0 q-12,5 -24,0", stroke=LG, sw=1.0)]
o += [rc(420, 178, 84, 22, PAPER, OCH, 1.4), p("M436,190 q16,-8 32,0", stroke=LG, sw=0.9)]
put(236, o)

# ---------- 237 ----------
o = base(237, "古者冠缩缝，今也衡缝", "左冠竖缝疏，右冠横缝密。", "冠缝之变", "", "缩衡")
o += [ln(120, 300, 660, 300, None, 1.1, LG)]
o += [cap(216, 254, 96, 62, 5, True)]
o += [dot(216, 226, 1.8, OCH)]
o += [ln(160, 254, 272, 254, None, 0.6, LG)]
o += [rc(170, 262, 92, 27, PAPER, LG, 0.9), p("M258,264 q22,14 6,26", stroke=LG, sw=1.0)]
o += [cap(506, 254, 104, 66, 6, False)]
o += [ln(454, 240, 558, 240, None, 1.2, OCH)]
o += [rc(454, 262, 104, 30, PAPER, LG, 0.9), p("M556,264 q24,16 6,28", stroke=LG, sw=1.0)]
put(237, o)

print("ok 226-237")
