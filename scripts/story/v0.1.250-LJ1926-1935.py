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


def a1926():
    s = S()
    s.t(380, 44, "未及下车而封三代后", 14, INK)
    s.t(380, 68, "第一件事是续绝，不是分功", 10, LG)
    s.rc(250, 170, 110, 70, BR, 1.1)
    s.t(305, 194, "车", 8.5, LG)
    s.t(305, 216, "未下", 8, BR)
    for i, lab in enumerate(["蓟", "祝", "陈"]):
        s.cir(400 + i * 62, 205, 16, OCH, 0.9)
        s.t(400 + i * 62, 211, lab, 8, OCH)
    s.t(380, 300, "黄帝·尧·舜之后", 8.5, LG)
    s.t(380, 336, "改朝不改祀，天下乃信", 9.5, BR)
    s.save("lj1926a-wei-xia-che")


def a1927():
    s = S()
    s.t(380, 44, "下车而封二王后", 14, INK)
    s.t(380, 68, "轻重、急缓、远近：三层分寸", 10, LG)
    s.rc(250, 180, 120, 56, BR, 1.0)
    s.t(310, 204, "未下车", 8, INK)
    s.t(310, 224, "续绝·急", 7.5, LG)
    s.rc(410, 180, 120, 56, OCH, 1.0)
    s.t(470, 204, "下车", 8, OCH)
    s.t(470, 224, "宾礼·礼大", 7.5, LG)
    s.t(380, 300, "三恪二代，礼有轻重", 9.5, LG)
    s.t(380, 328, "不是随意排的次序", 9, BR)
    s.save("lj1927a-xia-che")


def a1928():
    s = S()
    s.t(380, 44, "封墓、释囚、复其位", 14, INK)
    s.t(380, 68, "释囚是去苦，复其位才是还分", 10, LG)
    s.cir(260, 200, 22, BR, 1.0)
    s.t(260, 206, "墓", 8, INK)
    s.cir(380, 200, 22, BR, 1.0)
    s.t(380, 206, "囚", 8, INK)
    s.cir(500, 200, 22, OCH, 1.0)
    s.t(500, 206, "位", 8, OCH)
    s.arr(282, 200, 358, 200, LINE, 0.7)
    s.arr(402, 200, 478, 200, OCH, 0.9)
    s.t(380, 300, "崇死、释生、还分", 9.5, LG)
    s.t(380, 328, "恩易给，位难还", 9, BR)
    s.save("lj1928a-feng-mu")


def a1929():
    s = S()
    s.t(380, 44, "弛政与倍禄", 14, INK)
    s.t(380, 68, "先宽民，后养士", 10, LG)
    s.rc(240, 180, 130, 60, BR, 1.0)
    s.t(305, 206, "庶民", 8.5, INK)
    s.t(305, 226, "弛政·减", 8, LG)
    s.rc(410, 180, 130, 60, OCH, 1.0)
    s.t(475, 206, "庶士", 8.5, OCH)
    s.t(475, 226, "倍禄·加", 8, LG)
    s.t(380, 300, "一减一增，皆复其旧", 9.5, LG)
    s.t(380, 328, "不先减负而先加赏，赏终成虚", 8.5, BR)
    s.save("lj1929a-chi-zheng")


def a1930():
    s = S()
    s.t(380, 44, "马散华山，牛散桃林", 14, INK)
    s.t(380, 68, "表态不在说什么，在停做什么", 10, LG)
    s.cir(300, 190, 15, BR, 0.9)
    s.t(300, 196, "马", 8, INK)
    s.cir(460, 190, 15, BR, 0.9)
    s.t(460, 196, "牛", 8, INK)
    s.arr(300, 210, 270, 258, LINE, 0.8)
    s.arr(460, 210, 490, 258, LINE, 0.8)
    s.t(250, 280, "华山之阳", 8, LG)
    s.t(510, 280, "桃林之野", 8, LG)
    s.t(380, 336, "弗复乘，弗复服", 9.5, BR)
    s.save("lj1930a-san-ma")


def a1931():
    s = S()
    s.t(380, 44, "衅而藏之，倒载干戈", 14, INK)
    s.t(380, 68, "兵在，而兵意已收", 10, LG)
    s.rc(280, 170, 200, 70, LINE, 1.1)
    s.t(380, 196, "府库", 8.5, LG)
    s.t(380, 218, "车甲·干戈", 8, LG)
    s.ln(330, 262, 330, 296, BR, 1.4)
    s.arr(330, 264, 330, 292, OCH, 0.9)
    s.t(452, 288, "倒载：刃向国", 8.5, OCH)
    s.t(380, 340, "藏其用，倒其锋，包其威", 9, BR)
    s.save("lj1931a-xin-cang")


def a1932():
    s = S()
    s.t(380, 44, "名之曰建櫜", 14, INK)
    s.t(380, 68, "信不是宣布来的，是做完长出来的", 10, LG)
    s.rc(240, 180, 130, 56, BR, 1.0)
    s.t(305, 204, "封帅为侯", 8.5, INK)
    s.t(305, 224, "报功", 7.5, LG)
    s.rc(410, 180, 130, 56, OCH, 1.0)
    s.t(475, 204, "键櫜", 8.5, OCH)
    s.t(475, 224, "闭藏兵甲", 7.5, LG)
    s.arr(380, 246, 380, 286, LG, 0.8)
    s.rc(300, 292, 160, 44, BR, 1.1)
    s.t(380, 318, "然后天下知", 8.5, BR)
    s.t(380, 368, "赏与藏并行，一动一静", 8.5, LG)
    s.save("lj1932a-jian-gao")


def a1933():
    s = S()
    s.t(380, 44, "散军而郊射", 14, INK)
    s.t(380, 68, "新的立起来，旧的自己息", 10, LG)
    s.rc(230, 180, 130, 60, BR, 1.0)
    s.t(295, 206, "贯革之射", 8, INK)
    s.t(295, 226, "穿甲为善", 7.5, LG)
    s.arr(368, 210, 392, 210, LG, 0.8)
    s.rc(400, 180, 150, 60, OCH, 1.0)
    s.t(475, 206, "郊射·歌节", 8, OCH)
    s.t(475, 226, "貍首／驺虞", 7.5, LG)
    s.t(380, 300, "不禁而息，因有所代", 9.5, BR)
    s.t(380, 328, "只禁不代，禁亦不止", 8.5, LG)
    s.save("lj1933a-jiao-she")


def a1934():
    s = S()
    s.t(380, 44, "裨冕搢笏，虎贲说剑", 14, INK)
    s.t(380, 68, "衣一变，气随之一变", 10, LG)
    s.ln(300, 220, 300, 320, BR, 1.0)
    s.t(280, 270, "衣", 8.5, LG)
    s.ln(460, 220, 460, 320, OCH, 1.0)
    s.t(482, 270, "剑", 8.5, OCH)
    s.arr(320, 270, 436, 300, LG, 0.8)
    s.t(380, 350, "猛者先解，余者自从", 9, BR)
    s.save("lj1934a-pi-mian")


def a1935():
    s = S()
    s.t(380, 44, "五者，天下之大教", 14, INK)
    s.t(380, 68, "教不是宣讲，是做给人看", 10, LG)
    labels = ["郊射", "裨冕", "明堂", "朝觐", "耕藉"]
    for i, lab in enumerate(labels):
        x = 200 + i * 90
        s.cir(x, 180, 17, BR if i % 2 == 0 else OCH, 0.9)
        s.t(x, 186, str(i + 1), 7.5, INK)
        s.t(x, 216, lab, 7.5, LG)
    s.t(380, 290, "民知孝·诸侯知臣·诸侯知敬", 9, LG)
    s.t(380, 318, "三个「知」，皆自见", 9.5, BR)
    s.save("lj1935a-wu-zhe")


a1926(); a1927(); a1928(); a1929(); a1930()
a1931(); a1932(); a1933(); a1934(); a1935()
print("ok")
