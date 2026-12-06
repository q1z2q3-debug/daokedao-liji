# -*- coding: utf-8 -*-
"""图一·故事图 补绘 第 12 批（课 178–189）。"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import (t, vs, ln, rc, p, dot, ring, hatch, shade, table, mat, wall, door, steps,
                 dou, gui, zu, jue, yu, slips, board, ju, PAPER, INK, OCH, BR, LG, LINE)
from scene import base, put


def arrow(x1, y1, x2, y2, col=INK, sw=1.2, head=7):
    ang = math.atan2(y2 - y1, x2 - x1)
    o = ln(x1, y1, x2, y2, None, sw, col)
    for sgn in (1, -1):
        a = ang + sgn * 0.42
        o += ln(x2, y2, x2 - head * math.cos(a), y2 - head * math.sin(a), None, sw, col)
    return o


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


def fig_side(x, y, s=1.0, stride=18, lean=0.0, arm=8, dirx=1):
    """侧影：头、背线、两腿（步幅）、一臂、足尖。y 为足底。"""
    o = ring(x + 5 * s * dirx, y - 64 * s, 6.6 * s, 1.0, INK)
    hip = (x + lean * s, y - 26 * s)
    o += ln(x + 3 * s * dirx, y - 57 * s, x + 1.5 * s * dirx, y - 42 * s, None, 2.2, INK)
    o += ln(x + 1.5 * s * dirx, y - 42 * s, hip[0], hip[1], None, 2.2, INK)
    o += ln(hip[0], hip[1], x - stride / 2 * s * dirx, y, None, 1.5, INK)
    o += ln(hip[0], hip[1], x + stride / 2 * s * dirx, y, None, 1.5, INK)
    o += ln(x - stride / 2 * s * dirx, y, x - stride / 2 * s * dirx + 6 * s * dirx, y, None, 1.2, INK)
    o += ln(x + 2 * s * dirx, y - 42 * s, x + arm * s * dirx, y - 22 * s, None, 1.1, INK)
    return o


# ---------- 178 ----------
o = base(178, "诸侯未及期相见曰遇", "五符同基：遇、会、聘、誓、盟，由轻而重。", "礼有轻重", "", "五等")
basey = 262
sy = [220, 220, 222, 222, 218]
o += [dot(160, 224, 9, BR), dot(192, 238, 9, BR)]
o += [dot(288, 222, 9, BR), dot(312, 222, 9, BR), ln(288, 234, 312, 234, None, 1.2, INK)]
o += [dot(402, 228, 9, BR), dot(452, 228, 9, LG, 0.6), ln(412, 228, 442, 228, "1 3", 0.8, INK)]
o += [ln(514, 210, 514, 246, None, 1.8, INK), ln(530, 210, 530, 246, None, 1.8, INK)]
o += [p("M592,242 q0,-18 18,-18 q18,0 18,18 Z", PAPER, INK, 1.1), ln(596, 242, 624, 242, None, 1.5, OCH)]
o += [ln(580, 252, 640, 252, None, 1.6, BR), ln(590, 252, 590, 244, None, 1.0, BR), ln(630, 252, 630, 244, None, 1.0, BR)]
o += [ln(110, 262, 650, 262, None, 1.0, LG)]
for x in (160, 300, 424, 522, 610):
    o += [ln(x, 250, x, 262, None, 0.8, LG)]
o += [t(176, 300, "遇", 6.4, LG), t(300, 300, "会", 6.4, LG), t(424, 300, "聘", 6.4, LG),
      t(522, 300, "誓", 6.4, LG), t(610, 300, "盟", 6.4, LG)]
put(178, o)

# ---------- 179 ----------
o = base(179, "诸侯见天子，曰臣某侯某", "九牌环列，皆系于一人；上一牌独高。", "名从所对", "", "九称")
o += [fig_front(380, 300, 1.05)]
for k in range(9):
    ang = math.radians(90 - k * 40)
    x, y = 380 + 170 * math.cos(ang), 238 - 92 * math.sin(ang)
    o += [rc(x - 17, y - 16, 34, 32, PAPER, OCH if k == 0 else INK, 1.1)]
    o += [ln(x - 9, y, x + 9, y, None, 1.3, OCH if k == 0 else INK)]
    o += [ln(x, y - 16 if y < 238 else y + 16, 380 + (x - 380) * 0.30, 238 + (y - 238) * 0.34, "3 5", 0.5, LG)]
put(179, o)

# ---------- 180 ----------
o = base(180, "天子穆穆，诸侯皇皇", "五影同高：自展而收，至末几成一直线。", "威仪有别", "", "五仪")
info = [(150, 30, 0.4, 14, 74), (250, 22, 0.5, 11, 60), (350, 15, 0.3, 8, 46), (450, 9, 0.2, 5, 32), (540, 2, 0.0, 0, 16)]
for i, (x, sd, ln_, arm, gw) in enumerate(info):
    o += [fig_side(x, 290, 1.0, sd, ln_, arm)]
    o += [ln(x - gw / 2, 300, x + gw / 2, 300, None, 2.2 if i == 0 else 1.4, OCH if i == 0 else BR)]
o += [t(160, 326, "穆穆", 5.8, LG), t(540, 326, "直行", 5.8, LG)]
put(180, o)

# ---------- 181 ----------
o = base(181, "天子之妃曰后", "上：五对相依；下：一人之内复有一人。", "称各有配", "", "后妃")
for i in range(5):
    x = 210 + i * 78
    h1, h2 = 54 - i * 4, 44 - i * 3
    o += [rc(x - 15, 214 - h1, 22, h1, PAPER, INK, 1.0), rc(x + 8, 214 - h2, 22, h2, PAPER, INK, 1.0)]
o += [ln(178, 202, 214, 202, "1 4", 0.8, LG), ln(196, 192, 232, 192, "1 4", 0.8, LG)]
o += [ln(160, 228, 600, 228, None, 0.8, LG)]
# 内人（陪臣）
o += [ring(380, 252, 11, 1.0, LG)]
o += [ln(380, 263, 380, 274, None, 0.9, LG)]
o += [p("M336,352 L350,274 L410,274 L424,352 Z", "none", LG, 1.2), ln(336, 352, 424, 352, None, 1.2, LG)]
o += [fig_front(380, 344, 0.72)]
o += [rc(410, 282, 10, 10, PAPER, OCH, 1.2)]
o += [t(288, 330, "陪臣", 5.6, LG)]
put(181, o)

# ---------- 182 ----------
o = base(182, "天子不言出，诸侯不生名", "牍上三绳，右侧一字被划；下二牌书名。", "讳而不书", "", "不言出")
o += [rc(300, 166, 96, 128, PAPER, INK, 1.2)]
for k in range(3):
    yy = 190 + k * 40
    o += [ln(300, yy, 396, yy, None, 3.0, BR), ln(298, yy - 3, 302, yy + 3, None, 0.8, LG), ln(394, yy - 3, 398, yy + 3, None, 0.8, LG)]
o += [rc(452, 190, 46, 46, PAPER, OCH, 1.3), ln(452, 190, 498, 236, None, 1.6, OCH)]
o += [tag(300, 340, 40, 36, True), tag(372, 340, 40, 36, True)]
o += [ln(120, 250, 236, 250, None, 1.4, BR), ln(246, 250, 272, 250, None, 1.4, BR)]
o += [t(196, 236, "不言", 5.4, LG), t(475, 258, "废", 5.4, LG)]
put(182, o)

# ---------- 183 ----------
o = base(183, "为人臣之礼，不显谏", "五线自细而粗，末圆被划；一线出幅。", "谏有五等", "", "五谏")
for i in range(5):
    y = 190 + i * 26
    o += [ln(180, y, 470, y, None, 0.5 + i * 0.55, OCH if i == 4 else INK)]
    o += [ring(486, y, 6.5, 1.0, OCH if i == 4 else INK)]
    if i == 4:
        o += [ln(478, y - 10, 494, y + 10, None, 1.4, OCH), ln(478, y + 10, 494, y - 10, None, 1.4, OCH)]
o += [ln(196, 172, 226, 190, None, 1.2, BR)]
o += [arrow(560, 320, 700, 320, OCH, 1.6)]
o += [t(200, 320, "上讽而下赣", 5.8, LG)]
put(183, o)

# ---------- 184 ----------
o = base(184, "子之事亲也，三谏而不听，则号泣而随之", "左：谏尽而出；右：随之不去。", "谏尽而随", "", "三谏")
o += [ln(378, 150, 378, 330, "4 4", 0.6, LG)]
o += [fig_side(200, 290, 1.0, 20, 0.4, 10)]
for k in range(3):
    o += [ln(118 + k * 15, 288, 118 + k * 15, 288 - (34 - k * 8), None, 1.6, BR)]
o += [arrow(246, 302, 352, 302, OCH, 1.5)]
o += [t(220, 330, "谏尽", 5.4, LG)]
o += [fig_side(470, 290, 1.0, 16, 0.3, 9), fig_side(520, 290, 0.86, 10, 0.2, 6)]
for k in range(3):
    o += [ln(574 + k * 13, 288, 574 + k * 13, 288 - (32 - k * 8), None, 1.6, BR)]
o += [t(520, 330, "随而不去", 5.4, LG)]
put(184, o)

# ---------- 185 ----------
o = base(185, "君有疾饮药，臣先尝之", "二碗先后，右碗引弧以就先；上三世。", "先尝而后进", "", "尝药")
o += [p("M250,246 q26,34 52,0 Z", PAPER, INK, 1.3), ln(246, 246, 306, 246, None, 1.6, INK)]
o += [p("M392,272 q26,34 52,0 Z", PAPER, INK, 1.3), ln(388, 272, 448, 272, None, 1.6, OCH)]
o += [p("M444,266 q-16,-12 -34,-8", stroke=OCH, sw=1.6)]
o += [ln(300, 208, 340, 208, None, 1.2, BR), ln(346, 196, 386, 196, None, 1.0, BR), ln(392, 186, 428, 186, None, 0.8, BR)]
o += [ln(180, 312, 560, 312, None, 1.8, BR)]
o += [t(276, 232, "君", 5.4, LG), t(420, 258, "臣", 5.4, LG), t(360, 176, "三世", 5.2, LG)]
put(185, o)

# ---------- 186 ----------
o = base(186, "儗人必于其伦", "左三牌同形相连；右一牌独高，以叉断比。", "比必于伦", "", "比伦")
for k in range(3):
    y = 236 + k * 0
    yy = 190 + k * 0
for k in range(3):
    o += [tag(230, 220 + k * 44, 46, 34, True)]
for k in range(3):
    o += [tag(470, 220 + k * 44, 46, (34 if k != 0 else 58), True)]
for k in range(2):
    o += [ln(230, 222 + k * 44, 230, 234 + k * 44, None, 1.6, BR)]
o += [ln(268, 206, 424, 190, None, 1.3, OCH), ln(414, 180, 432, 198, None, 1.4, OCH), ln(414, 198, 432, 180, None, 1.4, OCH)]
o += [t(230, 344, "同类相并", 5.6, LG), t(470, 344, "以贵比贱则不可", 5.6, LG)]
put(186, o)

# ---------- 187 ----------
o = base(187, "问天子之年，对曰闻之", "五牌递降，牌下各系一物；首为衣襟。", "对必以闻", "", "问年")
ys = [176, 196, 216, 236, 256]
for i, y in enumerate(ys):
    x = 190 + i * 96
    o += [rc(x - 26, y, 52, 62 - i * 8, PAPER, INK, 1.0)]
o += [ln(176, 300, 204, 300, None, 1.4, OCH), ln(176, 314, 204, 314, None, 1.4, OCH), ln(190, 300, 178, 314, None, 1.2, OCH), ln(190, 300, 202, 306, None, 1.0, OCH)]
o += [p("M272,300 q0,-16 16,-16 q16,0 16,16 Z", PAPER, LG, 1.1)]
o += [ln(378, 286, 378, 306, None, 1.4, INK), ln(366, 306, 390, 306, None, 1.4, INK)]
o += [ln(462, 300, 462, 332, None, 1.3, INK), ln(462, 300, 494, 300, None, 1.3, INK), ln(494, 300, 494, 332, None, 1.3, INK)]
for k in range(4):
    o += [ln(560 + k * 11, 332, 564 + k * 11, 300, None, 1.0, BR)]
o += [ln(556, 318, 600, 318, None, 1.8, BR)]
o += [t(190, 340, "衣襟", 5.2, LG)]
put(187, o)

# ---------- 188 ----------
o = base(188, "问国君之富，数地以对", "四格：地、邑、车、畜。", "富以其所有", "", "数地")
for i in range(4):
    x = 110 + i * 96
    o += [ln(x, 168, x, 300, None, 0.6, LG)]
o += [rc(126, 200, 76, 72, PAPER, BR, 1.1)]
for (cx, cy) in ((126, 200), (202, 200), (126, 272), (202, 272)):
    o += [ln(cx, cy, cx + (8 if cx == 126 else -8), cy, None, 1.4, BR), ln(cx, cy, cx, cy + (8 if cy == 200 else -8), None, 1.4, BR)]
o += [ln(222, 272, 286, 272, None, 1.8, BR), ln(222, 272, 222, 216, None, 1.8, BR), ln(222, 216, 286, 216, None, 1.8, BR), ln(286, 216, 286, 272, None, 1.0, BR)]
o += [rc(240, 236, 26, 36, PAPER, OCH, 1.3)]
o += [ring(340, 268, 12, 1.2, INK), ring(392, 268, 12, 1.2, INK), ln(340, 250, 392, 250, None, 1.8, BR), ln(340, 268, 340, 250, None, 1.2, BR), ln(392, 268, 392, 250, None, 1.2, BR)]
o += [p("M440,272 q6,-16 16,-16 q10,0 16,16", stroke=INK, sw=1.2), p("M462,272 q6,-14 15,-14 q9,0 15,14", stroke=INK, sw=1.2),
      p("M486,272 q5,-12 13,-12 q8,0 13,12", stroke=INK, sw=1.2)]
o += [t(160, 196, "地", 5.2, LG), t(250, 196, "邑", 5.2, LG), t(366, 226, "车", 5.2, LG), t(496, 226, "畜", 5.2, LG)]
put(188, o)

# ---------- 189 ----------
o = base(189, "天子祭天地，祭四方，祭山川，祭五祀，岁遍", "四层同心，外四圆，次二圆，内四块而一横。", "祭有等，岁遍之", "", "岁遍")
for i in range(4):
    w, h = 360 - i * 62, 180 - i * 32
    o += [rc(380 - w / 2, 244 - h / 2, w, h, PAPER, INK, 1.0)]
o += [dot(200, 244, 4.0, OCH), dot(560, 244, 4.0, OCH), dot(380, 154, 4.0, OCH), dot(380, 334, 4.0, OCH)]
o += [dot(234, 176, 3.4, BR), dot(380, 176, 3.4, BR)]
for k in range(4):
    o += [rc(330 + k * 26, 240, 12, 12, PAPER, LG, 1.0)]
o += [ln(356, 276, 404, 276, None, 1.6, BR)]
put(189, o)

print("ok 178-189")
