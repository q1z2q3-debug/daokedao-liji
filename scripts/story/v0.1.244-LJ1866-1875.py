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


def a1866():
    s = S()
    s.t(380, 44, "魏文侯问于子夏", 14, INK)
    s.t(380, 68, "端冕而听：先备其诚，然后开口", 10, LG)
    s.rc(220, 170, 110, 80, BR, 1.1)
    s.t(275, 196, "端", 10, INK)
    s.t(275, 216, "玄端", 8, LG)
    s.rc(350, 170, 110, 80, BR, 1.1)
    s.t(405, 196, "冕", 10, INK)
    s.t(405, 216, "玄冕", 8, LG)
    s.arr(470, 210, 520, 210, BR, 0.9)
    s.t(540, 210, "后问", 8.5, LG, 'start')
    s.t(380, 300, "君下问于士，且盛服而听", 10, LG)
    s.t(380, 330, "问者之诚，先于答者之辞", 9, LG)
    s.t(380, 360, "不备其礼，则听不入", 8.5, LG)
    s.save("lj1866a-duan-mian")


def a1867():
    s = S()
    s.t(380, 44, "唯恐卧；不知倦", 14, INK)
    s.t(380, 68, "快者不倦，慢者欲卧", 10, LG)
    s.rc(200, 172, 150, 74, BR, 1.1)
    s.t(275, 200, "古乐", 10, INK)
    s.t(275, 224, "唯恐卧", 8.5, LG)
    s.rc(420, 172, 150, 74, OCH, 1.1)
    s.t(495, 200, "郑卫", 10, OCH)
    s.t(495, 224, "不知倦", 8.5, LG)
    s.t(380, 288, "同一只耳朵，两种反应", 10, LG)
    s.t(380, 318, "这不是乐之罪，是耳之习", 9, LG)
    s.t(380, 348, "倦，是乐的问题，还是我未得其门", 8.5, LG)
    s.save("lj1867a-wei-wo")


def a1868():
    s = S()
    s.t(380, 44, "敢问古乐之如彼，何也", 14, INK)
    s.t(380, 68, "先问为什么，再问该不该", 10, LG)
    s.rc(240, 180, 140, 56, BR, 1.1)
    s.t(310, 204, "状", 10, INK)
    s.t(310, 224, "如彼·欲卧", 8, LG)
    s.arr(386, 208, 442, 208, BR, 0.9)
    s.rc(454, 180, 140, 56, OCH, 1.1)
    s.t(524, 204, "故", 10, OCH)
    s.t(524, 224, "何也·求因", 8, LG)
    s.t(380, 296, "不问是非，只问所以然", 10, LG)
    s.t(380, 326, "由状入理，非由理断状", 9, LG)
    s.t(380, 356, "先判是非者，自绝其入", 8.5, LG)
    s.save("lj1868a-ru-bi")


def a1869():
    s = S()
    s.t(380, 44, "新乐之如此，何也", 14, INK)
    s.t(380, 68, "把对面也摆上案", 10, LG)
    s.rc(200, 180, 150, 60, BR, 1.1)
    s.t(275, 204, "古乐", 9.5, INK)
    s.t(275, 224, "唯恐卧", 8, LG)
    s.rc(420, 180, 150, 60, OCH, 1.1)
    s.t(495, 204, "新乐", 9.5, OCH)
    s.t(495, 224, "不知倦", 8, LG)
    s.ln(380, 180, 380, 240, LINE, 0.9, "3,3")
    s.t(380, 300, "两问并列，不偏一偏", 10, LG)
    s.t(380, 330, "问者公，答者乃敢直言", 9, LG)
    s.t(380, 360, "求真之要，在肯把对面摆全", 8.5, LG)
    s.save("lj1869a-xin-le")


def a1870():
    s = S()
    s.t(380, 44, "进旅退旅，和正以广", 14, INK)
    s.t(380, 68, "齐一而后声可和", 10, LG)
    for i in range(4):
        s.cir(240 + i * 50, 200, 10, BR, 0.9)
    s.arr(200, 240, 400, 240, BR, 0.8)
    s.arr(400, 258, 200, 258, BR, 0.8)
    s.t(300, 276, "俱进俱退", 8.5, LG)
    s.rc(500, 180, 90, 60, OCH, 1.1)
    s.t(545, 204, "和正", 9, OCH)
    s.t(545, 224, "以广", 8, LG)
    s.t(380, 330, "古乐之难不在慢，在齐", 10, LG)
    s.t(380, 362, "众身如一，声乃和、乃正、乃广", 8.5, LG)
    s.save("lj1870a-jin-lv")


def a1871():
    s = S()
    s.t(380, 44, "弦匏笙簧，会守拊鼓", 14, INK)
    s.t(380, 68, "众声俱在，只守一个节", 10, LG)
    for i in range(4):
        s.ln(230 + i * 42, 180, 230 + i * 42, 246, LINE, 1.0)
        s.cir(230 + i * 42, 264, 8, LINE, 0.8)
    s.t(230, 288, "弦匏笙簧", 8, LG)
    s.arr(404, 210, 470, 210, BR, 0.9)
    s.cir(510, 210, 26, BR, 1.2)
    s.t(510, 216, "拊鼓", 9, INK)
    s.t(380, 330, "各奏其长，不如各守一节", 10, LG)
    s.t(380, 362, "拊鼓一面，众器数十：守者，乐乃立", 8.5, LG)
    s.save("lj1871a-hui-shou")


def a1872():
    s = S()
    s.t(380, 44, "始奏以文，复乱以武", 14, INK)
    s.t(380, 68, "开合各有所司", 10, LG)
    s.rc(210, 180, 130, 66, BR, 1.1)
    s.t(275, 204, "始奏", 9, INK)
    s.t(275, 226, "文：鼓", 8.5, LG)
    s.arr(346, 212, 410, 212, BR, 0.9)
    s.rc(422, 180, 130, 66, OCH, 1.1)
    s.t(487, 204, "复乱", 9, OCH)
    s.t(487, 226, "武：金铙", 8.5, LG)
    s.t(380, 296, "以鼓起者众乃聚，以金收者众乃退", 10, LG)
    s.t(380, 328, "一器到底，则起而无聚、终而无退", 9, LG)
    s.t(380, 358, "文与武，是分工，不是风格", 8.5, LG)
    s.save("lj1872a-shi-zou")


def a1873():
    s = S()
    s.t(380, 44, "治乱以相，讯疾以雅", 14, INK)
    s.t(380, 68, "乱了有相，疾了有雅", 10, LG)
    s.rc(210, 180, 130, 66, BR, 1.1)
    s.t(275, 204, "乱", 9.5, INK)
    s.t(275, 226, "以相节之", 8.5, LG)
    s.arr(346, 212, 410, 212, BR, 0.9)
    s.rc(422, 180, 130, 66, OCH, 1.1)
    s.t(487, 204, "疾", 9.5, OCH)
    s.t(487, 226, "以雅正之", 8.5, LG)
    s.t(380, 300, "和不在无失，在有以治之", 10, LG)
    s.t(380, 332, "古乐先备整乱之器，不假设无失", 9, LG)
    s.t(380, 362, "器者法度：不是斥责，是给节", 8.5, LG)
    s.save("lj1873a-zhi-luan")


def a1874():
    s = S()
    s.t(380, 44, "修身及家，平均天下", 14, INK)
    s.t(380, 68, "先修自己，再谈天下", 10, LG)
    for i, nm in enumerate(["身", "家", "天下"]):
        x = 260 + i * 110
        s.cir(x, 210, 28 + i * 6, BR if i < 2 else OCH, 1.0)
        s.t(x, 215, nm, 8.5, INK if i < 2 else OCH)
        if i < 2:
            s.arr(x + 30, 210, x + 80, 210, BR, 0.8)
    s.t(380, 300, "次第一层不可越：由一身及天下", 10, LG)
    s.t(380, 332, "乐能及天下，先从一身之节做起", 9, LG)
    s.t(380, 362, "一开口便谈天下者，身与家未及", 8.5, LG)
    s.save("lj1874a-xiu-shen")


def a1875():
    s = S()
    s.t(380, 44, "此古乐之发也", 14, INK)
    s.t(380, 68, "说不清落在哪件事上，就还没发", 10, LG)
    for i, nm in enumerate(["进退", "器", "节", "治乱", "所及"]):
        s.rc(180 + i * 78, 186, 66, 40, BR if i < 4 else OCH, 1.0)
        s.t(213 + i * 78, 210, nm, 8, LG)
    s.ln(160, 246, 600, 246, LINE, 0.8, "4,3")
    s.t(380, 270, "先列其事，再总一句", 8.5, LG)
    s.t(380, 322, "所谓古乐，是一串可见之事", 10, LG)
    s.t(380, 354, "有发乃有语：下句「语」之据", 8.5, LG)
    s.save("lj1875a-gu-le-zhi-fa")


a1866(); a1867(); a1868(); a1869(); a1870()
a1871(); a1872(); a1873(); a1874(); a1875()
print("ok")
