# -*- coding: utf-8 -*-
"""v0.1.148 批（LJ1241-LJ1250）图一·故事图"""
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


def f1241a():
    s = S()
    s.t(380, 56, "礼始於谨夫妇", 15, INK)
    s.t(380, 84, "先分空间，再谈规矩", 10, LG)
    s.ln(380, 112, 380, 300, BR, 1.6)
    s.rc(200, 120, 148, 180, INK, 1.0)
    s.rc(412, 120, 148, 180, OCH, 1.0)
    s.t(274, 150, "外", 12, INK)
    s.t(274, 186, "男子", 11, INK)
    s.t(274, 216, "阳", 9, LG)
    s.t(486, 150, "内", 12, OCH)
    s.t(486, 186, "女子", 11, OCH)
    s.t(486, 216, "阴", 9, LG)
    s.t(380, 316, "一条界，落在墙上——次序即观点", 9, BR)
    s.save("lj1241a-jin-fu-fu")


def f1242a():
    s = S()
    s.t(380, 56, "深宫・固门・阍寺守之", 15, INK)
    s.t(380, 84, "界要有人守", 10, LG)
    s.rc(250, 110, 260, 160, INK, 1.2)
    s.t(380, 136, "深宫", 10, INK)
    s.ln(310, 148, 450, 148, BR, 1.4)
    s.t(380, 172, "固门", 10, BR)
    s.dot(380, 208, 4, OCH)
    s.t(380, 234, "阍・寺", 10, OCH)
    s.t(380, 254, "刑余之人", 8, LG)
    s.arr(190, 190, 240, 190, BR, 1.0)
    s.t(180, 186, "男不入", 9, INK, 'end')
    s.arr(520, 190, 570, 190, BR, 1.0)
    s.t(580, 186, "女不出", 9, INK, 'start')
    s.t(380, 300, "只禁一边的，不叫界", 9, OCH)
    s.t(380, 316, "空间的安全性可以设计", 9, LG)
    s.save("lj1242a-hun-si")


def f1243a():
    s = S()
    s.t(380, 56, "一架・一箱・一浴", 15, INK)
    s.t(380, 84, "界限守到最细的器物", 10, LG)
    xs = [120, 320, 520]
    for x, a, b in [(xs[0], "楎椸", "不敢县己衣"), (xs[1], "箧笥", "不敢藏己物"), (xs[2], "湢", "不敢共浴")]:
        s.rc(x, 116, 130, 116, INK, 1.0)
        s.t(x + 65, 148, a, 11, INK)
        s.t(x + 65, 178, b, 8, LG)
    s.t(245, 260, "男", 10, BR)
    s.t(380, 260, "女", 10, BR)
    s.t(520, 260, "身", 10, BR)
    s.ln(120, 280, 640, 280, BR, 0.8)
    s.t(380, 306, "皆谓不相亵也", 9, OCH)
    s.t(380, 322, "最小单位守住，原则才不空", 9, LG)
    s.save("lj1243a-yi-jia")


def f1244a():
    s = S()
    s.t(380, 56, "夫不在：连卧具都收", 15, INK)
    s.t(380, 84, "无人时仍守，才算守", 10, LG)
    for i, m in enumerate(["枕", "箧", "簟", "席", "襡"]):
        s.rc(120, 130 + i * 34, 80, 26, INK, 0.9)
        s.t(160, 148 + i * 34, m, 9, INK)
    s.arr(214, 200, 268, 200, BR, 1.1)
    s.rc(280, 130, 150, 166, OCH, 1.2)
    s.t(355, 200, "藏", 14, OCH)
    s.t(355, 232, "不使人见", 8, LG)
    s.t(540, 160, "少事长", 9, INK, 'start')
    s.t(540, 190, "贱事贵", 9, INK, 'start')
    s.t(540, 226, "咸如之", 10, OCH, 'start')
    s.t(540, 254, "一「咸」字，省了无数条文", 8, LG, 'start')
    s.t(380, 316, "礼的扩张，靠类推", 9, LG)
    s.save("lj1244a-fu-bu-zai")


def f1245a():
    s = S()
    s.t(380, 56, "界限有年限", 15, INK)
    s.t(380, 84, "七十而开，五十而止", 10, LG)
    s.ln(120, 200, 640, 200, BR, 1.4)
    for x in (120, 380, 640):
        s.dot(x, 200, 3.4, INK)
    s.t(120, 184, "生", 9, LG)
    s.t(380, 184, "五十", 11, INK)
    s.t(640, 184, "七十", 11, OCH)
    s.rc(300, 216, 160, 48, INK, 1.0)
    s.t(380, 246, "未满五十・必与御", 9, INK)
    s.rc(560, 216, 160, 48, OCH, 1.0)
    s.t(640, 246, "同藏无间", 9, OCH)
    s.t(380, 292, "有期限的规矩，才不是酷的", 9, LG)
    s.t(380, 316, "亲密在此处是一种准予", 9, BR)
    s.save("lj1245a-qi-shi")


def f1246a():
    s = S()
    s.t(380, 56, "将御者九事：全是洁净", 15, INK)
    s.t(380, 84, "一件也不是取悦", 10, LG)
    items = ["齐", "漱澣", "慎衣服", "栉", "縰", "笄", "总", "拂髦", "衿缨", "綦屦"]
    for i, m in enumerate(items):
        c = i % 2
        r = i // 2
        x = 190 + c * 210
        y = 112 + r * 34
        s.rc(x, y, 130, 26, INK, 0.9)
        s.t(x + 65, y + 18, m, 9, INK)
    s.t(380, 300, "注于「角」断一句：衍字", 9, OCH)
    s.t(380, 316, "亲近之前先自洁——这是次序", 9, LG)
    s.save("lj1246a-jiu-shi")


def f1247a():
    s = S()
    s.t(380, 56, "先与避", 15, INK)
    s.t(380, 84, "位分不由宠而来，由次序而来", 10, LG)
    s.rc(160, 116, 180, 150, INK, 1.0)
    s.t(250, 142, "长者", 10, INK)
    s.t(250, 178, "衣服・饮食", 9, LG)
    s.t(250, 206, "在先", 9, BR)
    s.rc(420, 116, 180, 150, OCH, 1.0)
    s.t(510, 142, "婢妾", 10, OCH)
    s.t(510, 178, "衣服・饮食", 9, LG)
    s.t(510, 206, "在后", 9, OCH)
    s.arr(300, 190, 380, 190, BR, 0.8)
    s.t(380, 290, "妻不在，妾御亦不敢当夕——避嫡", 9, BR)
    s.t(380, 316, "「虽」字，是礼对最下者的承认", 9, LG)
    s.save("lj1247a-bi-hou")


def f1248a():
    s = S()
    s.t(380, 56, "月辰居侧室", 15, INK)
    s.t(380, 84, "亲而不亵", 10, LG)
    s.rc(90, 116, 180, 130, INK, 1.0)
    s.t(180, 145, "燕寝", 10, INK)
    s.t(180, 174, "正位", 9, LG)
    s.rc(400, 132, 150, 100, OCH, 1.2)
    s.t(475, 162, "侧室", 11, OCH)
    s.t(475, 190, "夹室・次燕寝", 8, LG)
    s.arr(274, 176, 396, 176, BR, 1.0)
    s.t(335, 164, "迁", 8, LG)
    s.t(600, 150, "日再问", 9, INK, 'start')
    s.t(600, 178, "作而自问", 9, INK, 'start')
    s.t(600, 206, "妻不敢见", 9, OCH, 'start')
    s.t(380, 276, "夫齐，则不入侧室之门", 9, BR)
    s.t(380, 306, "越急，越见分寸", 9, LG)
    s.t(380, 322, "特殊时期，换特殊空间", 9, LG)
    s.save("lj1248a-ze-shi")


def f1249a():
    s = S()
    s.t(380, 56, "子生三日：弧左帨右", 15, INK)
    s.t(380, 84, "最开头就把期望写在门上", 10, LG)
    s.ln(380, 112, 380, 292, BR, 1.6)
    s.rc(180, 116, 170, 160, INK, 1.0)
    s.t(265, 142, "门左（阳）", 9, LG)
    s.b.append('<path d="M 248 150 Q 292 178 248 206" fill="none" stroke="%s" stroke-width="1.8"/>' % INK)
    s.ln(248, 150, 248, 206, BR, 0.9)
    s.t(265, 240, "弧（弓）", 10, INK)
    s.t(265, 262, "主武事", 8, LG)
    s.rc(410, 116, 170, 160, OCH, 1.0)
    s.t(495, 142, "门右（阴）", 9, LG)
    s.rc(470, 168, 50, 44, OCH, 1.2)
    s.t(495, 240, "帨（佩巾）", 10, OCH)
    s.t(495, 262, "主女事", 8, LG)
    s.t(380, 306, "三日始负子；男射女否", 9, BR)
    s.t(380, 322, "期望要落到可见之物", 9, LG)
    s.save("lj1249a-hu-shui")


def f1250a():
    s = S()
    s.t(380, 56, "世子生：六事成礼", 15, INK)
    s.t(380, 84, "名分从第一天起", 10, LG)
    steps = [("告・接以大牢", 110), ("三日卜士负", 224), ("六矢射四方", 338),
             ("保受乃负", 452), ("宰礼・赐帛", 566)]
    for a, x in steps:
        s.rc(x, 118, 104, 60, INK, 1.0)
        s.t(x + 52, 144, a, 8, INK)
    for x in (214, 328, 442, 556):
        s.ln(x - 6, 148, x + 6, 148, BR, 0.9)
        s.dot(x, 148, 2.2, BR)
    s.rc(300, 210, 170, 52, OCH, 1.2)
    s.t(385, 242, "卜士之妻・大夫之妾食子", 8, OCH)
    s.t(380, 288, "桑木为弓，蓬为矢，六备天地四方之数", 9, BR)
    s.t(380, 308, "重子先重母：接以大牢，使补虚强气", 9, LG)
    s.t(380, 322, "注两改：接读捷，诗训承，醴当为礼", 8, LG)
    s.save("lj1250a-shi-zi")


for fn in (f1241a, f1242a, f1243a, f1244a, f1245a,
           f1246a, f1247a, f1248a, f1249a, f1250a):
    fn()
print("done 10 story 148")
