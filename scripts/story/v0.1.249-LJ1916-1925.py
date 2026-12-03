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


def a1916():
    s = S()
    s.t(380, 44, "免席而请", 14, INK)
    s.t(380, 68, "被许之后再问一层", 10, LG)
    s.rc(240, 180, 130, 60, BR, 1.1)
    s.t(305, 206, "既闻命", 8.5, INK)
    s.t(305, 226, "已受许", 8, LG)
    s.arr(380, 210, 410, 210, LG, 0.8)
    s.rc(420, 180, 150, 60, OCH, 1.1)
    s.t(495, 206, "敢问", 8.5, OCH)
    s.t(495, 226, "迟之迟", 8, LG)
    s.t(380, 300, "起·免席·再请", 9.5, LG)
    s.t(380, 328, "肯问，才是真懂", 9, BR)
    s.save("lj1916a-mian-xi")


def a1917():
    s = S()
    s.t(380, 44, "居，吾语汝", 14, INK)
    s.t(380, 68, "先有其成，然后象之", 10, LG)
    s.cir(300, 200, 22, BR, 1.0)
    s.t(300, 206, "成", 9, INK)
    s.arr(330, 200, 410, 200, OCH, 1.0)
    s.cir(450, 200, 26, OCH, 1.1)
    s.t(450, 206, "乐", 9, OCH)
    s.t(300, 250, "已成之事", 8, LG)
    s.t(450, 250, "象之", 8, LG)
    s.t(380, 320, "乐不是凭空作，是照事作", 9.5, LG)
    s.t(380, 348, "先有其成，后有声音", 9, BR)
    s.save("lj1917a-ju-zuo")


def a1918():
    s = S()
    s.t(380, 44, "总干而山立", 14, INK)
    s.t(380, 68, "先立得住，才动得起", 10, LG)
    s.ln(380, 170, 380, 300, BR, 1.6)
    s.ln(320, 300, 440, 300, LINE, 1.0)
    s.cir(380, 170, 7, OCH, 1.0)
    s.t(404, 200, "干", 8.5, LG)
    s.t(380, 330, "持盾·正立·待诸侯", 9.5, LG)
    s.t(380, 358, "不动，才等得住人", 9, BR)
    s.save("lj1918a-zong-gan")


def a1919():
    s = S()
    s.t(380, 44, "发扬蹈厉", 14, INK)
    s.t(380, 68, "勇出于志，不是躁", 10, LG)
    s.cir(300, 210, 18, BR, 1.0)
    s.t(300, 216, "志", 9, INK)
    s.arr(322, 210, 392, 210, OCH, 1.0)
    for i in range(3):
        s.ln(410 + i * 22, 190, 410 + i * 22, 232, OCH, 1.0)
    s.t(380, 250, "扬袂顿足，猛厉奋发", 8, LG)
    s.t(380, 320, "先立住，再发出，其勇不散", 9.5, LG)
    s.t(380, 348, "劲从哪一处志上来", 9, BR)
    s.save("lj1919a-fa-yang")


def a1920():
    s = S()
    s.t(380, 44, "《武》乱皆坐", 14, INK)
    s.t(380, 68, "乱时坐得下，才算打得完", 10, LG)
    for i in range(4):
        s.rc(250 + i * 60, 170, 30, 22, LINE, 0.9)
    s.t(380, 216, "行列散乱", 8, LG)
    s.arr(380, 234, 380, 276, BR, 0.9)
    for i in range(4):
        s.cir(270 + i * 60, 300, 9, OCH, 0.9)
    s.t(380, 336, "皆坐·以文止武", 9.5, OCH)
    s.t(380, 366, "能止，才算真能战", 8.5, BR)
    s.save("lj1920a-luan-zuo")


def a1921():
    s = S()
    s.t(380, 44, "《武》之六成", 14, INK)
    s.t(380, 68, "六成六事，次序不可乱", 10, LG)
    labels = ["北出", "灭商", "南", "疆", "分", "复缀"]
    for i, lab in enumerate(labels):
        x = 190 + i * 76
        s.cir(x, 180, 13, BR if i % 2 == 0 else OCH, 0.9)
        s.t(x, 186, str(i + 1), 8, INK)
        s.t(x, 216, lab, 8, LG)
        if i < 5:
            s.arr(x + 18, 180, x + 56, 180, LINE, 0.7)
    s.t(380, 296, "未战先观兵，胜后即反，还位而止", 9.5, LG)
    s.t(380, 324, "三处克制，全在六成里", 9, BR)
    s.save("lj1921a-liu-cheng")


def a1922():
    s = S()
    s.t(380, 44, "夹振而四伐", 14, INK)
    s.t(380, 68, "威之盛，在有节不在杀多", 10, LG)
    s.cir(300, 200, 16, BR, 1.0)
    s.t(300, 206, "天", 8, INK)
    s.cir(460, 200, 16, BR, 1.0)
    s.t(460, 206, "将", 8, INK)
    s.rc(360, 186, 40, 28, BR, 1.0)
    s.t(380, 206, "舞", 8, INK)
    s.t(380, 240, "振铎为节", 8.5, LG)
    s.t(380, 300, "一击一剌为一伐，四伐即止", 9.5, LG)
    s.t(380, 328, "以少为尚，以节为威", 9, BR)
    s.save("lj1922a-jia-zhen")


def a1923():
    s = S()
    s.t(380, 44, "分夹而进", 14, INK)
    s.t(380, 68, "分而不散，夹而不孤", 10, LG)
    for r in range(2):
        for c in range(3):
            x = 290 + c * 44
            y = 180 + r * 44
            s.cir(x, y, 10, BR if r == 0 else OCH, 0.9)
    s.t(380, 256, "部曲分列", 8, LG)
    s.arr(380, 274, 380, 306, BR, 0.9)
    s.t(380, 330, "务于早成·趁力未竭", 9.5, LG)
    s.t(380, 358, "久议不进与孤军深入，两失", 8.5, BR)
    s.save("lj1923a-fen-jia")


def a1924():
    s = S()
    s.t(380, 44, "久立于缀", 14, INK)
    s.t(380, 68, "久有所待，故久不为过", 10, LG)
    s.rc(320, 176, 120, 60, LINE, 1.1)
    s.t(380, 208, "缀·本位", 8, LG)
    s.arr(380, 240, 380, 280, BR, 0.9)
    s.cir(380, 306, 20, OCH, 1.1)
    s.t(380, 312, "诸", 8, OCH)
    s.t(316, 306, "待", 8, LG)
    s.t(380, 356, "鼓等众心，身等诸侯", 9, BR)
    s.save("lj1924a-jiu-li")


def a1925():
    s = S()
    s.t(380, 44, "牧野之语", 14, INK)
    s.t(380, 68, "不闻其事，舞只是舞", 10, LG)
    s.cir(300, 210, 24, BR, 1.0)
    s.t(300, 216, "舞", 9, INK)
    s.arr(330, 210, 400, 210, LG, 0.8)
    s.cir(440, 210, 24, OCH, 1.1)
    s.t(440, 216, "事", 9, OCH)
    s.t(380, 300, "乐之所象，终归是事", 9.5, LG)
    s.t(380, 328, "我所象的那件事，我闻之乎", 9, BR)
    s.save("lj1925a-mu-ye")


a1916(); a1917(); a1918(); a1919(); a1920()
a1921(); a1922(); a1923(); a1924(); a1925()
print("ok")
