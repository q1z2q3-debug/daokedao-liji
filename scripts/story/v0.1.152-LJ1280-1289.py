# -*- coding: utf-8 -*-
"""v0.1.152 批（LJ1280-LJ1289）图一·故事图"""
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"


class S:
    def __init__(self):
        self.b = ['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>' % (P, BR),
                  '<line x1="40" y1="330" x2="720" y2="330" stroke="%s" stroke-width="1.1"/>' % BR]

    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, c, w, d))

    def rc(self, x, y, w, h, c=INK, sw=1.1):
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, c, sw))

    def dot(self, x, y, r=3.0, c=INK):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c))

    def ring(self, x, y, r=8, c=INK, sw=1.1):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, c, sw))

    def ell(self, cx, cy, rx, ry, c=INK, sw=1.1):
        self.b.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (cx, cy, rx, ry, c, sw))

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x, y, size, c, anchor, FONT, s))

    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1, y1, x2, y2, c, w)
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L
        k = 7
        self.ln(x2, y2, x2 - ux * k + uy * k * 0.5, y2 - uy * k - ux * k * 0.5, c, w)
        self.ln(x2, y2, x2 - ux * k - uy * k * 0.5, y2 - uy * k + ux * k * 0.5, c, w)

    def save(self, key):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n"
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(svg)


def f1280a():
    s = S()
    s.t(380, 56, "卜：一龟三定", 15, INK)
    s.t(380, 84, "龟先选，兆次视，吉凶终定于君", 10, LG)
    s.ell(230, 205, 62, 44, INK, 1.2)
    s.ln(230, 168, 230, 242, BR, 0.8)
    s.ln(230, 205, 196, 190, BR, 0.8)
    s.ln(230, 205, 264, 196, BR, 0.8)
    s.t(230, 288, "卜人定龟", 9, LG)
    s.rc(340, 165, 60, 80, BR, 1.1)
    s.ln(370, 165, 370, 245, OCH, 1.4)
    s.t(370, 288, "史定墨", 9, LG)
    s.rc(470, 170, 70, 70, BR, 1.1)
    s.ln(505, 190, 480, 225, INK, 1.0)
    s.ln(505, 190, 530, 225, INK, 1.0)
    s.ln(505, 190, 505, 232, INK, 1.0)
    s.dot(505, 190, 3, OCH)
    s.t(505, 288, "君定体", 9, LG)
    s.arr(296, 203, 334, 203, BR, 0.9)
    s.arr(404, 203, 466, 203, BR, 0.9)
    s.t(380, 314, "三手各定其一，断语落在具体的人身上", 9, BR)
    s.save("lj1280a-bu-gui")


def f1281a():
    s = S()
    s.t(380, 56, "君之斋车：羔幦虎犆", 15, INK)
    s.t(380, 84, "覆轼者为幦，缘边者为犆", 10, LG)
    s.rc(300, 150, 170, 74, INK, 1.1)
    s.ring(330, 250, 22, INK, 1.1)
    s.ring(440, 250, 22, INK, 1.1)
    s.ln(330, 228, 330, 250, LG, 0.8)
    s.ln(440, 228, 440, 250, LG, 0.8)
    s.rc(300, 138, 170, 14, BR, 1.2)
    for i in range(9):
        s.ln(312 + i * 18, 140, 312 + i * 18, 150, LG, 0.6)
    s.t(485, 146, "羔幦", 9, BR, 'start')
    s.ln(300, 138, 300, 224, OCH, 1.3)
    s.ln(470, 138, 470, 224, OCH, 1.3)
    s.t(485, 176, "虎犆", 9, OCH, 'start')
    s.t(380, 296, "大夫士：鹿幦豹犆（饰降一等）", 9, BR)
    s.t(380, 316, "车有二用：斋戒与朝见，各有其饰", 9, LG)
    s.save("lj1281a-qi-che")


def f1282a():
    s = S()
    s.t(380, 56, "当户向明，寝则东首", 15, INK)
    s.t(380, 84, "常有一位，变有整服", 10, LG)
    s.rc(180, 130, 330, 160, INK, 1.1)
    s.ln(510, 190, 510, 230, INK, 1.4)
    s.t(524, 208, "户", 9, BR, 'start')
    s.rc(360, 196, 62, 30, BR, 1.0)
    s.dot(391, 211, 3.2, INK)
    s.arr(424, 211, 502, 211, BR, 0.9)
    s.t(463, 200, "向明", 9, LG)
    s.arr(391, 236, 391, 288, LG, 0.8)
    s.t(391, 304, "东首：首朝东", 9, LG)
    for i in range(3):
        s.ln(560 + i * 20, 150, 570 + i * 20, 182, LG, 0.8)
        s.ln(570 + i * 20, 182, 580 + i * 20, 150, LG, 0.8)
    s.t(585, 200, "疾风・迅雷", 9, BR)
    for i in range(4):
        s.ln(560 + i * 22, 216, 552 + i * 22, 240, LG, 0.8)
    s.t(600, 250, "甚雨", 9, BR)
    s.rc(556, 262, 60, 26, OCH, 1.1)
    s.t(586, 279, "衣服冠", 8, OCH)
    s.t(380, 314, "虽夜必兴：敬不因不便而打折", 9, BR)
    s.save("lj1282a-dang-hu")


def f1283a():
    s = S()
    s.t(380, 56, "日五盥，沐稷而靧粱", 15, INK)
    s.t(380, 84, "五度洗手，两段择物", 10, LG)
    for i in range(5):
        x = 120 + i * 62
        s.b.append('<path d="M %d,196 Q %d,232 %d,196" fill="none" stroke="%s" stroke-width="1.1"/>' % (x, x + 22, x + 44, INK))
        s.ln(x, 196, x + 44, 196, BR, 0.9)
        s.t(x + 22, 252, "盥", 8, LG)
    s.t(286, 300, "日五盥", 9, BR)
    s.rc(470, 176, 40, 40, BR, 1.1)
    s.t(490, 202, "絺", 9, INK)
    s.rc(470, 226, 40, 40, BR, 1.1)
    s.t(490, 252, "绤", 9, INK)
    s.t(490, 300, "浴用二巾：上细下粗", 9, LG)
    for i in range(2):
        s.rc(560 + i * 0, 176 + i * 50, 100, 40, LG, 0.9)
        for k in range(6):
            s.ln(566 + k * 16, 180 + i * 50, 566 + k * 16, 212 + i * 50, LG, 0.5)
    s.t(610, 300, "蒯席・蒲席", 9, LG)
    s.save("lj1283a-wu-guan")


def f1284a():
    s = S()
    s.t(380, 56, "将適公所：书思对命", 15, INK)
    s.t(380, 84, "前一夜斋，出门前先正容与声", 10, LG)
    s.rc(270, 140, 86, 150, INK, 1.2)
    for i, lab in enumerate(["思", "对", "命"]):
        y = 178 + i * 38
        s.ln(282, y, 344, y, BR, 0.8)
        s.t(360, y + 4, lab, 9, INK, 'start')
    s.t(313, 312, "象笏：书三事，为不失忘", 9, LG)
    s.rc(500, 150, 110, 140, BR, 1.0)
    s.ln(500, 150, 610, 150, OCH, 2.0)
    s.t(555, 176, "公所", 9, BR)
    s.arr(370, 215, 494, 215, BR, 0.9)
    s.dot(240, 216, 3, BR)
    s.dot(240, 244, 3, BR)
    s.ln(240, 216, 240, 244, LG, 0.7)
    s.t(240, 268, "佩玉：听声", 8, LG)
    s.t(380, 314, "净身・备言・正容，出门即俨然", 9, BR)
    s.save("lj1284a-xiang-hu")


def f1285a():
    s = S()
    s.t(380, 56, "三笏三首：方正与诎", 15, INK)
    s.t(380, 84, "首的折角，即让的深浅", 10, LG)
    s.rc(210, 150, 50, 150, INK, 1.1)
    s.rc(210, 128, 50, 22, INK, 1.1)
    s.t(235, 312, "天子：珽・方正", 9, LG)
    s.b.append('<path d="M 330,150 Q 330,128 352,128 L 380,128 L 380,300 L 330,300 Z" fill="none" stroke="%s" stroke-width="1.1"/>' % INK)
    s.t(355, 312, "诸侯：荼・前诎后直", 9, BR)
    s.b.append('<path d="M 500,150 Q 500,128 522,128 L 538,128 Q 560,128 560,150 L 560,300 L 500,300 Z" fill="none" stroke="%s" stroke-width="1.1"/>' % INK)
    s.t(530, 312, "大夫：前后皆诎", 9, LG)
    s.dot(330, 150, 3, OCH)
    s.t(300, 130, "所畏在前", 8, OCH)
    s.save("lj1285a-san-hu")


def f1286a():
    s = S()
    s.t(380, 56, "一席三界", 15, INK)
    s.t(380, 84, "升由下，坐留尺，豆去尺", 10, LG)
    s.rc(210, 130, 300, 170, BR, 1.1)
    for x, y in [(210, 130), (510, 130), (210, 300), (510, 300)]:
        s.ln(x - 8, y, x + 8, y, LG, 0.8)
        s.ln(x, y - 8, x, y + 8, LG, 0.8)
    s.ln(210, 168, 510, 168, LG, 0.8, "4,4")
    s.t(360, 160, "徒坐不尽席一尺", 8, LG)
    s.arr(406, 316, 406, 246, BR, 0.9)
    s.t(336, 300, "升必由下", 9, BR, 'end')
    s.rc(378, 205, 56, 26, LG, 0.9)
    s.t(406, 222, "坐", 8, LG)
    s.dot(570, 215, 7, INK)
    s.t(570, 240, "豆", 9, INK)
    s.ln(510, 215, 562, 215, OCH, 0.9, "4,3")
    s.t(536, 206, "一尺", 8, OCH)
    s.t(380, 320, "近前有由，不是亲昵", 9, BR)
    s.save("lj1286a-xi-jie")


def f1287a():
    s = S()
    s.t(380, 56, "先饭辩尝，饮而俟", 15, INK)
    s.t(380, 84, "君命之祭然后祭，非客则不祭", 10, LG)
    s.ring(240, 214, 30, INK, 1.2)
    s.t(240, 218, "饭", 9, INK)
    s.t(240, 288, "先饭", 9, LG)
    s.rc(330, 190, 56, 26, BR, 1.0)
    s.rc(330, 226, 56, 26, BR, 1.0)
    s.t(358, 208, "羞", 8, INK)
    s.t(358, 244, "羞", 8, INK)
    s.t(358, 288, "辩尝", 9, LG)
    s.b.append('<path d="M 440,200 Q 470,250 500,200" fill="none" stroke="%s" stroke-width="1.2"/>' % INK)
    s.ln(440, 200, 500, 200, BR, 0.9)
    s.t(470, 288, "饮", 9, LG)
    s.arr(272, 214, 324, 214, BR, 0.9)
    s.arr(388, 213, 434, 213, BR, 0.9)
    s.dot(570, 214, 8, LG)
    s.t(570, 190, "君", 9, LG)
    s.arr(506, 214, 558, 214, LG, 0.8)
    s.t(532, 236, "俟", 9, BR)
    s.t(380, 314, "先尝者臣之忠，后食者臣之分", 9, BR)
    s.save("lj1287a-xian-chang")


def f1288a():
    s = S()
    s.t(380, 56, "三步都晚半拍", 15, INK)
    s.t(380, 84, "未覆手不飧，既食才飧，既彻才收", 10, LG)
    s.ln(200, 160, 620, 160, BR, 1.1)
    for x, lab in [(300, "覆手"), (420, "既食"), (540, "既彻")]:
        s.ln(x, 150, x, 170, OCH, 1.3)
        s.t(x, 138, lab, 9, OCH)
    s.t(190, 164, "君", 9, LG, 'end')
    s.ln(200, 236, 620, 236, BR, 1.1)
    for x1, x2 in [(310, 410), (430, 530), (550, 700)]:
        s.ln(x1, 236, min(x2, 700), 236, LG, 3.0)
    s.t(190, 240, "臣", 9, LG, 'end')
    s.t(300, 216, "不飧", 8, LG)
    s.t(420, 216, "三饭", 8, LG)
    s.t(600, 216, "执饭酱授从者", 8, LG)
    s.t(380, 296, "君未食，臣饭饮而俟；有专司则不尝", 9, BR)
    s.t(380, 316, "权限一级一级放开，收尾自己动手", 9, LG)
    s.save("lj1288a-san-dai")


def f1289a():
    s = S()
    s.t(380, 56, "三处各让一分", 15, INK)
    s.t(380, 84, "劝人不自饱，受人不自足，礼不滥施", 10, LG)
    s.ln(180, 150, 600, 150, OCH, 0.9, "5,4")
    s.t(610, 154, "满", 9, OCH, 'start')
    rows = [("侑食不尽食", 380, 186), ("食於人不饱", 320, 226), ("水浆不祭", 240, 266)]
    for lab, w, y in rows:
        s.rc(180, y, w, 20, INK, 1.0)
        s.t(180 + w + 12, y + 15, lab, 8, BR, 'start')
    s.t(380, 312, "留一分，是谦；水浆不祭，是礼有量", 9, BR)
    s.save("lj1289a-bu-jin")


for fn in [f1280a, f1281a, f1282a, f1283a, f1284a, f1285a, f1286a, f1287a, f1288a, f1289a]:
    fn()
print("story done")
