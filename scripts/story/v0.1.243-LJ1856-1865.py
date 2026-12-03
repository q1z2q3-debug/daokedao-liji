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


def a1856():
    s = S()
    s.t(380, 44, "乐也者，施也", 14, INK)
    s.t(380, 68, "给了就给了：施者不问收", 10, LG)
    s.cir(250, 200, 34, BR, 1.1)
    s.t(250, 206, "乐", 10, INK)
    for i in range(5):
        ang = -0.6 + i * 0.3
        s.arr(288, 200, 288 + 80 * math.cos(ang), 200 + 90 * math.sin(ang), LINE, 0.8)
    s.t(380, 300, "声一发而众听，不问谁报", 10, LG)
    s.t(380, 328, "以乐求报者，非乐，是市", 9, LG)
    s.t(380, 356, "施者望报，则施已穷", 8.5, LG)
    s.save("lj1856a-shi-ye")


def a1857():
    s = S()
    s.t(380, 44, "礼也者，报也", 14, INK)
    s.t(380, 68, "往来一断，礼就没有了", 10, LG)
    s.rc(200, 178, 120, 56, BR, 1.1)
    s.t(260, 202, "往", 10, INK)
    s.t(260, 222, "受人礼事", 8, LG)
    s.arr(326, 206, 434, 206, BR, 0.9)
    s.rc(446, 178, 120, 56, OCH, 1.1)
    s.t(506, 202, "来", 10, OCH)
    s.t(506, 222, "必报之", 8, LG)
    s.arr(506, 256, 260, 256, OCH, 0.9)
    s.t(383, 274, "报", 8.5, OCH)
    s.t(380, 292, "往而不来，非礼；只来不往，亦无以续", 10, LG)
    s.t(380, 322, "报不是计较，是使往来不断", 9, LG)
    s.t(380, 352, "一头热的关系，不是谁记恨，是礼断了", 8.5, LG)
    s.save("lj1857a-bao-ye")


def a1858():
    s = S()
    s.t(1846, 44, "", 10, LG)
    s.t(380, 44, "乐，乐其所自生", 14, INK)
    s.t(380, 68, "名从实处来，虚名不成乐", 10, LG)
    s.rc(240, 170, 140, 60, LINE, 1.1, "4,3")
    s.t(310, 194, "武功", 9, LG)
    s.t(310, 214, "所由生", 8, LG)
    s.arr(386, 200, 430, 200, BR, 0.9)
    s.rc(442, 170, 140, 60, BR, 1.1)
    s.t(512, 194, "《武》", 11, INK)
    s.t(512, 214, "乐之名", 8, LG)
    s.t(380, 288, "王之乐名，从所受之处立", 10, LG)
    s.t(380, 318, "问名即问所自：名可验人", 9, LG)
    s.t(380, 348, "名字配不配，只看它由何而生", 8.5, LG)
    s.save("lj1858a-le-suo-zi")


def a1859():
    s = S()
    s.t(380, 44, "而礼，反其所自始", 14, INK)
    s.t(380, 68, "报要报到最先那一个", 10, LG)
    for i in range(4):
        s.pt(250 + i * 60, 230, 4.0, BR)
    s.pt(250, 230, 6.0, OCH)
    s.t(250, 258, "始祖", 8.5, OCH)
    s.t(490, 258, "今", 8.5, LG)
    s.arr(430, 208, 260, 208, OCH, 1.0)
    s.t(345, 194, "反·追", 8.5, OCH)
    s.rc(200, 286, 360, 40, LINE, 1.0, "4,3")
    s.t(380, 311, "追祭后稷，报其王业之由", 8.5, LG)
    s.t(380, 356, "报之深者报其始；忘本则礼浮", 9.5, LG)
    s.save("lj1859a-fan-shi")


def a1860():
    s = S()
    s.t(380, 44, "乐章德，礼报情，反始也", 14, INK)
    s.t(380, 68, "横着答人，竖着答来处", 10, LG)
    s.cir(300, 190, 26, BR, 1.0)
    s.t(300, 196, "我", 9, LG)
    s.arr(300, 220, 230, 268, BR, 0.9)
    s.arr(300, 220, 370, 268, OCH, 0.9)
    s.t(206, 286, "报情：答人", 8.5, LG)
    s.t(394, 286, "反始：答来处", 8.5, OCH)
    s.ln(180, 310, 580, 310, LINE, 0.8, "4,3")
    s.t(380, 336, "名二而实一：皆报其所受", 9, LG)
    s.t(380, 370, "记得帮过你的人，也记得让你存在的来处", 9, LG)
    s.save("lj1860a-zhang-de")


def a1861():
    s = S()
    s.t(380, 44, "大辂者，天子之车也", 14, INK)
    s.t(380, 68, "给什么车，就是认什么位", 10, LG)
    s.rc(230, 180, 120, 44, BR, 1.1)
    s.t(290, 206, "金辂", 9, INK)
    s.rc(230, 236, 120, 34, LINE, 1.0)
    s.t(290, 258, "象辂·异姓", 8, LG)
    s.rc(230, 280, 120, 34, LINE, 1.0)
    s.t(290, 302, "革辂·四卫", 8, LG)
    s.rc(230, 324, 120, 34, LINE, 1.0)
    s.t(290, 346, "木辂·蕃国", 8, LG)
    s.arr(360, 202, 430, 202, BR, 0.9)
    s.t(500, 196, "受于天子者", 9, LG)
    s.t(500, 220, "总谓之大辂", 9, LG)
    s.save("lj1861a-da-lu")


def a1862():
    s = S()
    s.t(380, 44, "龙旂九旒，天子之旌也", 14, INK)
    s.t(380, 68, "旗上的数目，就是位分", 10, LG)
    s.ln(250, 190, 250, 300, BR, 1.2)
    for i in range(9):
        s.ln(250, 196 + i * 11, 286, 196 + i * 11, BR, 0.8)
    s.t(250, 176, "九旒·上公", 8.5, LG)
    s.ln(410, 190, 410, 300, LINE, 1.1)
    for i in range(7):
        s.ln(410, 200 + i * 14, 444, 200 + i * 14, LINE, 0.8)
    s.t(410, 176, "七旒·侯伯", 8.5, LG)
    s.ln(550, 190, 550, 300, LG, 1.0)
    for i in range(5):
        s.ln(550, 208 + i * 17, 582, 208 + i * 17, LG, 0.7)
    s.t(550, 176, "五旒·子男", 8.5, LG)
    s.t(380, 330, "一面旗，垂饰的数目便是等级", 9.5, LG)
    s.t(380, 360, "规则不是虚荣，是秩序", 9, LG)
    s.save("lj1862a-long-qi")


def a1863():
    s = S()
    s.t(380, 44, "青黑缘者，天子之宝龟也", 14, INK)
    s.t(380, 68, "给的是一国之决疑之权", 10, LG)
    s.rc(250, 168, 130, 86, BR, 1.2)
    s.rc(262, 180, 106, 62, LINE, 0.8)
    s.t(315, 206, "龟甲", 9, INK)
    s.t(315, 226, "青黑为缘", 8, LG)
    s.arr(386, 210, 450, 210, BR, 0.9)
    s.t(520, 202, "赐龟", 9, LG)
    s.t(520, 226, "与以决疑之信", 8.5, LG)
    s.t(380, 300, "龟在手，责在身", 10, LG)
    s.t(380, 332, "所赐非玩好，皆有司", 9, LG)
    s.t(380, 364, "受者只见物，则轻其所司", 8.5, LG)
    s.save("lj1863a-bao-gui")


def a1864():
    s = S()
    s.t(380, 44, "从之以牛羊之群", 14, INK)
    s.t(380, 68, "名分与实惠，两样都要到", 10, LG)
    s.rc(220, 168, 130, 70, BR, 1.1)
    s.t(285, 194, "主", 9, INK)
    s.t(285, 216, "辂·旂·龟", 8, LG)
    s.rc(420, 178, 130, 50, OCH, 1.1)
    s.t(485, 200, "附", 9, OCH)
    s.t(485, 220, "牛羊之群", 8, LG)
    s.arr(354, 202, 416, 202, BR, 0.9)
    s.t(380, 274, "只给名分不给养，礼虚", 9.5, LG)
    s.t(380, 302, "只给养不给名，恩而无位", 9.5, LG)
    s.t(380, 340, "先定其分，再及其养", 10, BR)
    s.save("lj1864a-niu-yang")


def a1865():
    s = S()
    s.t(380, 44, "则所以赠诸侯也", 14, INK)
    s.t(380, 68, "送别那一下，最见分寸", 10, LG)
    s.cir(240, 196, 30, BR, 1.0)
    s.t(240, 202, "来", 9, INK)
    s.arr(276, 196, 360, 196, BR, 0.9)
    s.t(318, 180, "报之以物", 8, LG)
    s.cir(400, 196, 30, LINE, 1.0)
    s.t(400, 202, "朝", 9, LG)
    s.arr(436, 196, 500, 196, LINE, 0.9)
    s.cir(540, 196, 30, OCH, 1.0)
    s.t(540, 202, "去", 9, OCH)
    s.t(540, 250, "赠", 8.5, OCH)
    s.t(380, 300, "赠在去时，不在来时：礼有始终", 10, LG)
    s.t(380, 330, "来时热、去时冷，前功尽弃", 9, LG)
    s.t(380, 360, "难明者详之，易知者略之——记者之权衡", 8.5, LG)
    s.save("lj1865a-zeng-zhuhou")


a1856(); a1857(); a1858(); a1859(); a1860()
a1861(); a1862(); a1863(); a1864(); a1865()
print("ok")
