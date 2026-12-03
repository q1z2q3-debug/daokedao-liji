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


def a1906():
    s = S()
    s.t(380, 44, "非听其铿鎗而已", 14, INK)
    s.t(380, 68, "听有两层：入耳、入志", 10, LG)
    s.cir(380, 170, 20, LINE, 0.9)
    s.t(380, 176, "耳", 8.5, LG)
    s.arr(380, 194, 380, 244, BR, 0.9)
    s.cir(380, 280, 26, OCH, 1.1)
    s.t(380, 286, "志", 9, OCH)
    s.t(380, 340, "止于入耳，则五德皆成空话", 9.5, LG)
    s.t(380, 368, "此声与我哪一处志相接", 9, BR)
    s.save("lj1906a-he-zhi")


def a1907():
    s = S()
    s.t(380, 44, "侍坐言乐", 14, INK)
    s.t(380, 68, "话到乐处，问便生出", 10, LG)
    s.cir(280, 210, 22, BR, 1.0)
    s.t(280, 216, "孔", 9, INK)
    s.cir(450, 210, 22, OCH, 1.0)
    s.t(450, 216, "贾", 9, OCH)
    s.ln(304, 210, 424, 210, LINE, 0.9, "4,3")
    s.t(380, 190, "侍坐", 7.5, LG)
    s.t(380, 262, "与之言", 8, LG)
    s.arr(340, 246, 420, 246, BR, 0.7)
    s.t(380, 316, "不设题，不限期", 9.5, LG)
    s.t(380, 344, "让「问」留在闲谈里", 9, BR)
    s.save("lj1907a-shi-zuo")


def a1908():
    s = S()
    s.t(380, 44, "备戒之久，病不得众", 14, INK)
    s.t(380, 68, "久是等众心，不是拖时日", 10, LG)
    for i in range(3):
        s.cir(340 + i * 40, 200, 12, BR, 0.9)
    s.t(380, 232, "鼓三通", 8, LG)
    s.arr(300, 250, 300, 300, BR, 0.8)
    s.t(380, 266, "等众心齐，然后举事", 8.5, LG)
    s.rc(330, 310, 180, 46, OCH, 1.1)
    s.t(420, 338, "众心未一，故不即出", 8, OCH)
    s.t(380, 386, "忧在己不在人，乃能得众", 8.5, LG)
    s.save("lj1908a-bei-jie")


def a1909():
    s = S()
    s.t(380, 44, "咏叹淫液，恐不逮事", 14, INK)
    s.t(380, 68, "缓是慎重，不是懈怠", 10, LG)
    s.p("M200,240 Q250,190 300,240 Q350,290 400,240", BR, 1.2)
    s.p("M380,240 Q440,210 520,240 Q560,258 600,240", OCH, 1.1)
    s.t(280, 214, "长言而叹", 8, LG)
    s.t(500, 226, "流连其声", 8, LG)
    s.t(380, 320, "把该说的说透，该戒的戒尽", 9.5, LG)
    s.t(380, 348, "真怕误事的人，反不肯草草", 9, BR)
    s.save("lj1909a-yong-tan")


def a1910():
    s = S()
    s.t(380, 44, "发扬蹈厉之已蚤", 14, INK)
    s.t(380, 68, "迟以聚，早以乘", 10, LG)
    s.ln(200, 240, 560, 240, LINE, 1.0)
    s.t(380, 224, "时", 8.5, LG)
    s.t(250, 300, "迟：待众", 8.5, LG)
    s.t(510, 300, "早：乘时", 8.5, BR)
    s.arr(250, 260, 250, 288, LINE, 0.8)
    s.arr(510, 288, 510, 258, BR, 0.8)
    s.t(380, 344, "该缓处缓到极，该疾处疾到极", 9.5, LG)
    s.t(380, 372, "无时之早，是躁", 8.5, BR)
    s.save("lj1910a-fa-yang")


def a1911():
    s = S()
    s.t(380, 44, "武坐致右宪左，非武坐", 14, INK)
    s.t(380, 68, "本无此事，讹自破", 10, LG)
    s.rc(230, 190, 120, 60, BR, 1.1)
    s.t(290, 216, "致右", 8.5, INK)
    s.t(290, 236, "膝至地", 8, LG)
    s.rc(410, 190, 120, 60, OCH, 1.1)
    s.t(470, 216, "宪左", 8.5, OCH)
    s.t(470, 236, "读为轩", 8, LG)
    s.t(380, 296, "《武》之事无坐", 10, OCH)
    s.t(380, 330, "不争其解，只问本有无", 9.5, LG)
    s.t(380, 358, "先问有无，再论是非", 8.5, BR)
    s.save("lj1911a-wu-zuo")


def a1912():
    s = S()
    s.t(380, 44, "声淫及商，非武音", 14, INK)
    s.t(380, 68, "音的偏差，多是志的偏差", 10, LG)
    s.rc(240, 190, 140, 60, BR, 1.1)
    s.t(310, 214, "正军", 9, INK)
    s.t(310, 234, "在正不在杀", 8, LG)
    s.arr(386, 210, 414, 210, LG, 0.8)
    s.rc(420, 190, 140, 60, OCH, 1.1)
    s.t(490, 214, "贪商", 9, OCH)
    s.t(490, 234, "杀伐之音", 8, LG)
    s.t(380, 302, "一心贪杀，声便自及于商", 9.5, LG)
    s.t(380, 330, "辨音即辨心", 9, BR)
    s.save("lj1912a-sheng-yin")


def a1913():
    s = S()
    s.t(380, 44, "有司失其传", 14, INK)
    s.t(380, 68, "坏的常是中间传的那一层", 10, LG)
    s.cir(260, 200, 20, BR, 1.0)
    s.t(260, 206, "作", 8, INK)
    s.cir(380, 240, 20, OCH, 1.1)
    s.t(380, 246, "传", 8, OCH)
    s.cir(500, 280, 20, BR, 1.0)
    s.t(500, 286, "听", 8, INK)
    s.arr(282, 208, 356, 232, LINE, 0.8)
    s.arr(402, 250, 478, 274, OCH, 0.9)
    s.t(380, 330, "上不失真，下不妄说", 9.5, LG)
    s.t(380, 358, "失传非失德，可补可正", 8.5, BR)
    s.save("lj1913a-you-si")


def a1914():
    s = S()
    s.t(380, 44, "两难：失传，或志荒", 14, INK)
    s.t(380, 68, "宁可责近，不轻诬远", 10, LG)
    s.cir(300, 200, 26, BR, 1.0)
    s.t(300, 206, "传", 9, INK)
    s.cir(460, 200, 26, OCH, 1.0)
    s.t(460, 206, "志", 9, OCH)
    s.ln(330, 200, 430, 200, LINE, 0.9, "4,3")
    s.t(380, 186, "二者之外无他", 7.5, LG)
    s.t(380, 280, "先尽可补救的一端", 9.5, LG)
    s.t(380, 308, "重话留到最后，非不得已不说", 9, BR)
    s.save("lj1914a-liang-nan")


def a1915():
    s = S()
    s.t(380, 44, "唯。亦若吾子之言", 14, INK)
    s.t(380, 68, "把善归人，教乃成", 10, LG)
    s.rc(230, 180, 120, 56, BR, 1.1)
    s.t(290, 204, "然其说", 8.5, INK)
    s.t(290, 224, "唯", 8, LG)
    s.rc(400, 180, 140, 56, BR, 1.1)
    s.t(470, 204, "出其源", 8.5, INK)
    s.t(470, 224, "苌弘", 8, LG)
    s.arr(380, 250, 380, 286, OCH, 0.9)
    s.rc(300, 292, 160, 46, OCH, 1.1)
    s.t(380, 320, "归其善：吾子", 8.5, OCH)
    s.t(380, 372, "把「你说得对」说实，并说出为什么", 8.5, LG)
    s.save("lj1915a-yin-ke")


a1906(); a1907(); a1908(); a1909(); a1910()
a1911(); a1912(); a1913(); a1914(); a1915()
print("ok")
