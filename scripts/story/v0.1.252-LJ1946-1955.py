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

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x, y, size, c, anchor, FONT, s))

    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1, y1, x2, y2, c, w)
        ang = math.atan2(y2 - y1, x2 - x1)
        for k in (0.42, -0.42):
            self.ln(x2, y2, x2 - 9 * math.cos(ang - k), y2 - 9 * math.sin(ang - k), c, w)

    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")


def a1946():
    s = S()
    s.t(380, 44, "举而错之天下", 15, INK)
    s.t(380, 66, "错是安置，不是宣布", 9.5, LG)
    s.rc(260, 150, 240, 140, BR, 1.0)
    s.t(380, 178, "天下", 9, LG)
    s.rc(336, 252, 88, 26, OCH, 0.9)
    s.t(380, 270, "礼　乐", 9, OCH)
    s.arr(380, 200, 380, 248, OCH, 0.9)
    s.t(380, 326, "放对了位置，难事自己变易", 9, BR)
    s.save("lj1946a-cuo-zhi")


def a1947():
    s = S()
    s.t(380, 44, "礼主其减，乐主其盈", 15, INK)
    s.t(380, 66, "两种趋向，不是两种多少", 9.5, LG)
    s.p("M250,150 L330,150 L310,236 L270,236 Z", BR, 1.1)
    s.t(290, 206, "礼", 10, BR)
    s.p("M430,150 L510,150 L530,300 L410,300 Z", OCH, 1.1)
    s.t(470, 240, "乐", 10, OCH)
    s.t(290, 262, "减·人所倦", 8, LG)
    s.t(470, 320, "盈·人所欢", 8, LG)
    s.t(380, 350, "一个逆着惰性，一个顺着欢心", 9, BR)
    s.save("lj1947a-jian-ying")


def a1948():
    s = S()
    s.t(380, 44, "以进为文，以反为文", 15, INK)
    s.t(380, 66, "礼往上扶，乐往下按", 9.5, LG)
    s.ln(300, 160, 300, 300, BR, 1.2)
    s.arr(300, 250, 300, 172, OCH, 0.9)
    s.t(300, 322, "礼·进", 8.5, BR)
    s.ln(460, 160, 460, 300, OCH, 1.2)
    s.arr(460, 212, 460, 290, OCH, 0.9)
    s.t(460, 322, "乐·反", 8.5, OCH)
    s.t(380, 350, "两味药，都下在「自」上", 9, BR)
    s.save("lj1948a-jin-fan")


def a1949():
    s = S()
    s.t(380, 44, "销与放", 15, INK)
    s.t(380, 66, "一种是自己没了，一种是一路滑出去", 9.5, LG)
    x0 = 180
    for i in range(6):
        a = 1 - i / 5
        s.pt(x0 + i * 26, 200, 1.6 + 3.4 * a, BR)
    s.t(180, 240, "销", 9, BR)
    s.t(240, 240, "渐尽，无声", 7.5, LG)
    s.rc(400, 170, 120, 60, OCH, 0.8)
    s.arr(470, 200, 620, 200, OCH, 1.2)
    s.t(470, 250, "放", 9, OCH)
    s.t(540, 250, "流荡，有声", 7.5, LG)
    s.t(380, 320, "销要人扶，放要人拽", 9, BR)
    s.save("lj1949a-xiao-fang")


def a1950():
    s = S()
    s.t(380, 44, "其义一也", 15, INK)
    s.t(380, 66, "方向相反，落点相同", 9.5, LG)
    s.pt(380, 220, 6, OCH)
    s.arr(220, 180, 366, 214, BR, 0.9)
    s.arr(540, 260, 394, 226, BR, 0.9)
    s.t(220, 168, "礼·褒进", 8.5, BR)
    s.t(540, 288, "乐·抑反", 8.5, BR)
    s.t(380, 244, "中和", 8, LG)
    s.t(380, 330, "一个往上推，一个往下按，指向同一点", 9, BR)
    s.save("lj1950a-yi-ye")


def a1951():
    s = S()
    s.t(380, 44, "乐者，乐也", 15, INK)
    s.t(380, 66, "人情本来就有的，止不住", 9.5, LG)
    for i, r in enumerate((26, 44, 62, 80)):
        s.cir(380, 230, r, BR if i % 2 == 0 else LINE, 0.9)
    s.t(380, 234, "欢", 10, OCH)
    s.t(380, 330, "不是造出来的，是先王后来给它定节", 9, BR)
    s.save("lj1951a-ren-qing")


def a1952():
    s = S()
    s.t(380, 44, "性术之变，尽于此矣", 14.5, INK)
    s.t(380, 66, "两个出口，也有它的边界", 9.5, LG)
    s.cir(380, 190, 22, BR, 1.0)
    s.t(380, 196, "欢", 8.5, INK)
    s.arr(380, 214, 300, 262, OCH, 0.9)
    s.arr(380, 214, 460, 262, OCH, 0.9)
    s.rc(258, 274, 84, 40, OCH, 0.9)
    s.t(300, 300, "声音", 8, OCH)
    s.rc(418, 274, 84, 40, OCH, 0.9)
    s.t(460, 300, "动静", 8, OCH)
    s.ln(380, 330, 380, 330, LINE)
    s.t(380, 348, "出口之内是欢，之外是乱", 9, BR)
    s.save("lj1952a-xing-shu")


def a1953():
    s = S()
    s.t(380, 44, "三个「不耐」", 15, INK)
    s.t(380, 66, "前两个是性，第三个是果", 9.5, LG)
    s.rc(180, 180, 120, 46, BR, 0.9)
    s.t(240, 208, "不能无乐", 8.5, INK)
    s.arr(304, 203, 340, 203, LG, 0.8)
    s.rc(344, 180, 120, 46, BR, 0.9)
    s.t(404, 208, "不能无形", 8.5, INK)
    s.arr(468, 203, 504, 203, LG, 0.8)
    s.rc(508, 180, 120, 46, OCH, 1.0)
    s.t(568, 208, "不能不乱", 8.5, OCH)
    s.t(404, 260, "形而不为道", 8, OCH)
    s.ln(404, 232, 404, 256, LINE, 0.8)
    s.t(380, 330, "乱不是欢的错，是没人定节的错", 9, BR)
    s.save("lj1953a-san-bu")


def a1954():
    s = S()
    s.t(380, 44, "制雅颂之声以道之", 15, INK)
    s.t(380, 66, "不是堵，是给它一条渠", 9.5, LG)
    s.p("M200,200 C260,150 300,250 360,200 C410,166 440,214 470,204", BR, 1.2)
    s.t(230, 300, "乱", 9, BR)
    s.ln(490, 180, 560, 180, LINE, 0.8)
    s.ln(490, 220, 560, 220, LINE, 0.8)
    s.arr(470, 204, 556, 200, OCH, 0.9)
    s.t(560, 260, "雅　颂", 9, OCH)
    s.t(380, 340, "声音够乐而不流，辞章够论而不息", 8.5, BR)
    s.save("lj1954a-zhi-ya")


def a1955():
    s = S()
    s.t(380, 44, "立乐之方", 15, INK)
    s.t(380, 66, "做到「够」，多出来的往往是入口", 9.5, LG)
    s.rc(290, 160, 180, 170, BR, 1.1)
    s.t(380, 210, "足以感善心", 9, INK)
    s.t(380, 240, "而已矣", 9, OCH)
    s.t(380, 286, "止", 8, LG)
    s.arr(230, 200, 282, 200, INK, 0.9)
    s.arr(530, 200, 478, 200, INK, 0.9)
    s.t(230, 186, "多", 7.5, INK, anchor='end')
    s.t(530, 186, "过", 7.5, INK, anchor='start')
    s.t(380, 360, "够即是止，过即是入口", 9, BR)
    s.save("lj1955a-li-fang")


for f in (a1946, a1947, a1948, a1949, a1950, a1951, a1952, a1953, a1954, a1955):
    f()
print("ok")
