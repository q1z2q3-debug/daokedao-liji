# -*- coding: utf-8 -*-
import os, sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG, LINE
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"


class S:
    def __init__(self):
        self.b = ['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>' % (P, BR)]

    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, c, w, d))

    def rc(self, x, y, w, h, c=INK, sw=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, c, sw, d))

    def cir(self, x, y, r, c=BR, w=1.0):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, c, w))

    def p(self, d, c=BR, w=1.2, fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (d, fill, c, w))

    def pt(self, x, y, r=2.5, c=BR):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c))

    def t(self, x, y, s, size=10, c=LG, anchor='middle', ls=0):
        a = ' letter-spacing="%s"' % ls if ls else ''
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s"%s>%s</text>' % (x, y, size, c, anchor, FONT, a, s))

    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1, y1, x2, y2, c, w)
        ang = math.atan2(y2 - y1, x2 - x1)
        for k in (0.42, -0.42):
            self.ln(x2, y2, x2 - 9 * math.cos(ang - k), y2 - 9 * math.sin(ang - k), c, w)

    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")


def a1820():
    s = S()
    s.t(380, 44, "百度得数而有常", 14, INK)
    s.t(380, 68, "守时不是刻板，是合分", 10, LG)
    s.cir(300, 210, 80, BR, 1.1)
    for i in range(24):
        ang = i * math.pi / 12 - math.pi / 2
        s.ln(300 + 72 * math.cos(ang), 210 + 72 * math.sin(ang), 300 + 80 * math.cos(ang), 210 + 80 * math.sin(ang), LINE, 0.9)
    s.ln(300, 210, 300 + 44 * math.cos(-math.pi / 3), 210 + 44 * math.sin(-math.pi / 3), BR, 1.2)
    s.t(300, 314, "晷：百刻", 9, LG)
    s.t(520, 190, "昼夜各得其数", 9, BR)
    s.t(520, 216, "不失其正", 8.5, LG)
    s.t(380, 352, "常不在不动，在每一刻都合其分", 9.5, BR)
    s.save("lj1820a-bai-du")


def a1821():
    s = S()
    s.t(380, 44, "小大相成，终始相生", 14, INK)
    s.t(380, 68, "成全别人，才成全自己", 10, LG)
    s.rc(210, 150, 26, 170, BR, 1.0)
    s.rc(320, 210, 16, 110, LINE, 1.0)
    s.t(223, 336, "长：浊", 8.5, LG)
    s.t(328, 336, "短：清", 8.5, LG)
    s.arr(240, 186, 316, 226, BR, 0.9)
    s.t(300, 178, "为宫", 8, OCH)
    s.arr(316, 268, 240, 296, BR, 0.9)
    s.t(300, 300, "为羽", 8, OCH)
    s.t(600, 230, "一音不成乐", 9, BR)
    s.t(380, 360, "短者待长而成，始者待终而生", 9.5, LG)
    s.save("lj1821a-xiao-da")


def a1822():
    s = S()
    s.t(380, 44, "倡和清浊，迭相为经", 14, INK)
    s.t(380, 68, "常要能轮转", 10, LG)
    for i in range(6):
        s.ln(210 + i * 30, 170, 210 + i * 30, 190, OCH, 0.9)
    s.t(300, 156, "清：律短", 8.5, OCH)
    for i in range(6):
        s.ln(210 + i * 30, 240, 210 + i * 30, 288, LINE, 0.9)
    s.t(300, 306, "浊：律长", 8.5, LG)
    s.arr(400, 220, 470, 220, BR, 0.9)
    s.cir(540, 220, 44, BR, 1.0)
    s.t(540, 226, "还相为宫", 8, LG)
    s.t(380, 350, "十二律更相为常：定一宫则乐穷", 9.5, BR)
    s.save("lj1822a-chang-he")


def a1823():
    s = S()
    s.t(380, 44, "故乐行而伦清", 14, INK)
    s.t(380, 68, "好东西不施行，等于没有", 10, LG)
    s.rc(180, 170, 80, 40, BR, 1.0)
    s.t(220, 195, "乐", 10, INK)
    s.arr(272, 190, 330, 190, BR, 1.0)
    s.t(300, 176, "行", 8.5, OCH)
    for i in range(3):
        s.rc(340 + i * 52, 156 + i * 54, 60, 32, LINE, 0.9)
        s.t(370 + i * 52, 176 + i * 54, ["父子", "君臣", "夫妇"][i], 8, LG)
    s.t(380, 330, "乐之作止于钟鼓，乐之行及于人伦", 9.5, BR)
    s.t(380, 356, "伦，人道也", 9, LG)
    s.save("lj1823a-yue-xing")


def a1824():
    s = S()
    s.t(380, 44, "耳目聪明，血气和平", 14, INK)
    s.t(380, 68, "好的声音让人松而不散", 10, LG)
    s.cir(240, 190, 30, BR, 1.1)
    s.t(240, 196, "耳", 10, INK)
    s.cir(360, 190, 30, OCH, 1.1)
    s.t(360, 196, "目", 10, OCH)
    s.t(300, 246, "聪明：清而不浊", 8.5, LG)
    for i in range(3):
        y = 298 + i * 18
        s.p("M200,%d Q250,%d 300,%d Q350,%d 400,%d" % (y, y - 14, y, y - 14, y), LINE, 0.9)
    s.t(480, 300, "血气：平和", 8.5, LG)
    s.t(380, 372, "先耳目，次血气，后心：乐从外入", 9.5, BR)
    s.save("lj1824a-er-mu")


def a1825():
    s = S()
    s.t(380, 44, "移风易俗，天下皆宁", 14, INK)
    s.t(380, 68, "风气要用好东西去换", 10, LG)
    s.ln(330, 150, 330, 262, BR, 1.0)
    s.p("M330,168 L250,196 L330,208", LINE, 1.1)
    s.t(270, 240, "旧风", 8.5, LG)
    s.p("M330,236 L410,208 L330,196", OCH, 1.1)
    s.t(420, 240, "新风占位", 8.5, OCH)
    s.t(380, 320, "禁者遏其流，换者清其源", 9.5, BR)
    s.rc(180, 344, 400, 26, LINE, 0.9, "4,3")
    s.t(380, 362, "禁令一起，风暂止而根在", 8.5, LG)
    s.save("lj1825a-yi-feng")


for fn in (a1820, a1821, a1822, a1823, a1824, a1825):
    fn()
print("ok")
