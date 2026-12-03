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


def a1896():
    s = S()
    s.t(380, 44, "钟磬竽瑟以和，干戚旄狄以舞", 13, INK)
    s.t(380, 68, "以华赞质，非以华代质", 10, LG)
    s.rc(240, 170, 110, 60, BR, 1.1)
    s.t(295, 194, "六器", 9, INK)
    s.t(295, 216, "质·本", 8, LG)
    s.arr(356, 200, 414, 200, BR, 0.9)
    s.rc(426, 170, 150, 60, OCH, 1.1)
    s.t(501, 194, "钟磬竽瑟", 8.5, OCH)
    s.t(501, 216, "和之·赞", 8, LG)
    s.arr(276, 236, 276, 300, BR, 0.8)
    s.t(276, 322, "舞之", 8, LG)
    s.t(380, 384, "质不可无，文不可无；次序不能倒", 8.5, LG)
    s.save("lj1896a-he-zhi")


def a1897():
    s = S()
    s.t(380, 44, "此所以祭先王之庙也", 14, INK)
    s.t(380, 68, "界在「入得入不得」", 10, LG)
    s.rc(200, 180, 160, 56, LINE, 1.1)
    s.t(280, 204, "郑宋卫齐", 8.5, LG)
    s.t(280, 226, "祭祀弗用", 8, LG)
    s.rc(420, 180, 160, 56, OCH, 1.1)
    s.t(500, 204, "此乐", 9, OCH)
    s.t(500, 226, "祭先王庙", 8, LG)
    s.t(380, 300, "用处由体定，体不备则无所用", 10, LG)
    s.t(380, 330, "乐须有一处可入之地，才不至散", 8.5, LG)
    s.t(380, 360, "我这一段东西，可入何处", 8.5, LG)
    s.save("lj1897a-ji-miao")


def a1898():
    s = S()
    s.t(380, 44, "献、酬、酳、酢", 14, INK)
    s.t(380, 68, "声不自主，随礼之节", 10, LG)
    for i, nm in enumerate(["献", "酬", "酳", "酢"]):
        s.cir(250 + i * 86, 210, 22, BR if i % 2 == 0 else OCH, 1.0)
        s.t(250 + i * 86, 216, nm, 9, INK if i % 2 == 0 else OCH)
        if i < 3:
            s.arr(272 + i * 86, 210, 306 + i * 86, 210, LINE, 0.8)
    s.t(380, 280, "宾入而奏《肆夏》，卒爵而乐阕", 9, LG)
    s.t(380, 330, "起于当起，止于当止", 10, LG)
    s.t(380, 360, "声愈响而礼愈散，是声自为主", 8.5, LG)
    s.save("lj1898a-xian-chou")


def a1899():
    s = S()
    s.t(380, 44, "官序贵贱，各得其宜", 14, INK)
    s.t(380, 68, "数一差，位即见", 10, LG)
    for i in range(6):
        s.cir(230 + i * 30, 210, 4, BR, 0.8)
    s.t(380, 240, "六佾", 8, LG)
    for i in range(8):
        s.cir(290 + i * 26, 280, 4, OCH, 0.8)
    s.t(380, 310, "八佾", 8, OCH)
    s.t(380, 356, "序不是压人，是使各安其数", 10, LG)
    s.t(380, 386, "上不僭，下不蹙，两不怨", 8.5, LG)
    s.save("lj1899a-guan-xu")


def a1900():
    s = S()
    s.t(380, 44, "示后世有尊卑长幼之序", 14, INK)
    s.t(380, 68, "序由共听而生", 10, LG)
    s.cir(300, 210, 40, BR, 1.0)
    s.t(300, 216, "同听", 8.5, INK)
    for i in range(4):
        ang = i * 1.5708
        import math
        s.ln(300 + 42 * math.cos(ang), 210 + 42 * math.sin(ang), 300 + 78 * math.cos(ang), 210 + 78 * math.sin(ang), LINE, 0.7)
    s.t(420, 176, "宗族", 8, LG)
    s.t(430, 216, "闺门", 8, LG)
    s.t(420, 254, "子孙", 8, LG)
    s.t(380, 330, "不是刻碑给后人看，是一处人同听", 9.5, LG)
    s.t(380, 360, "家里还有没有一件可同做的事", 8.5, LG)
    s.save("lj1900a-shi-hou")


def a1901():
    s = S()
    s.t(380, 44, "钟声铿：号、横、武", 14, INK)
    s.t(380, 68, "声→号→气→事，一级不可跳", 10, LG)
    for i, nm in enumerate(["铿", "号", "横", "武"]):
        s.rc(200 + i * 96, 190, 78, 50, BR if i < 2 else OCH, 1.0)
        s.t(239 + i * 96, 218, nm, 9.5, INK if i < 2 else OCH)
        if i < 3:
            s.arr(280 + i * 96, 215, 292 + i * 96, 215, BR, 0.7)
    s.t(380, 272, "思武臣", 9, LG)
    s.t(380, 330, "一声号角能聚人，一段喧腾只能散人", 9.5, LG)
    s.t(380, 360, "看一声引出的是什么", 8.5, LG)
    s.save("lj1901a-zhong-sheng")


def a1902():
    s = S()
    s.t(380, 44, "石声磬：辨以致死", 14, INK)
    s.t(380, 68, "先分明，才肯死", 10, LG)
    s.rc(240, 186, 120, 56, BR, 1.1)
    s.t(300, 210, "辨", 9.5, INK)
    s.t(300, 230, "各有部分", 8, LG)
    s.arr(366, 214, 424, 214, BR, 0.9)
    s.rc(436, 186, 130, 56, OCH, 1.1)
    s.t(501, 210, "致死", 9.5, OCH)
    s.t(501, 230, "守节不偷", 8, LG)
    s.t(380, 306, "勇不是血气，是分到极处", 10, LG)
    s.t(380, 336, "分不明，勇便是妄", 8.5, LG)
    s.t(380, 366, "那一条分，画清了没有", 8.5, LG)
    s.save("lj1902a-shi-sheng")


def a1903():
    s = S()
    s.t(380, 44, "丝声哀：立廉立志", 14, INK)
    s.t(380, 68, "柔中有棱，哀中有骨", 10, LG)
    s.p("M240,250 Q300,170 380,250 Q460,330 520,250", BR, 1.2)
    s.t(380, 196, "婉妙内收", 8, LG)
    s.ln(380, 206, 380, 252, LINE, 1.0)
    s.t(380, 282, "廉隅", 9, OCH)
    s.t(380, 330, "内收则不散，不散则有棱", 9.5, LG)
    s.t(380, 360, "我这份柔和里，还有没有一条边", 8.5, LG)
    s.save("lj1903a-si-sheng")


def a1904():
    s = S()
    s.t(380, 44, "竹声滥：会以聚众", 14, INK)
    s.t(380, 68, "此「滥」是揽聚，非泛滥", 10, LG)
    for i in range(5):
        s.ln(200 + i * 48, 180, 200 + i * 48, 276, LINE, 1.1)
        s.ln(206 + i * 48, 180, 206 + i * 48, 258, LINE, 0.9)
    s.arr(280, 292, 380, 316, BR, 0.8)
    s.arr(470, 292, 380, 316, BR, 0.8)
    s.t(380, 340, "会", 9, OCH)
    s.t(380, 380, "同一字，前后两训：字同而义随文变", 8.5, LG)
    s.t(380, 394, "聚的是一群人，还是一笔数", 8, LG)
    s.save("lj1904a-zhu-sheng")


def a1905():
    s = S()
    s.t(380, 44, "鼓鼙之声讙：动以进众", 14, INK)
    s.t(380, 68, "动须有率，否则为噪", 10, LG)
    s.cir(280, 216, 24, BR, 1.0)
    s.t(280, 222, "一", 9, INK)
    for i in range(5):
        s.cir(400 + i * 34, 216, 5, LINE, 0.9)
    s.arr(310, 216, 386, 216, BR, 0.9)
    s.t(380, 274, "一人动，众人进", 8.5, LG)
    s.t(380, 330, "无率之动只是噪，有率之噪乃成阵", 9.5, LG)
    s.t(380, 360, "我这一阵动，前头有人么", 8.5, LG)
    s.save("lj1905a-gu-pi")


a1896(); a1897(); a1898(); a1899(); a1900()
a1901(); a1902(); a1903(); a1904(); a1905()
print("ok")
