# -*- coding: utf-8 -*-
"""v0.1.151 批（LJ1270-LJ1279）图一·故事图"""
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

    def ring(self, x, y, r=8, c=INK, sw=1.1):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, c, sw))

    def save(self, key):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n"
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(svg)


def f1270a():
    s = S()
    s.t(380, 56, "天子之冕：十二旒前后垂", 15, INK)
    s.t(380, 84, "冕上的每一条旒都数得清", 10, LG)
    s.ln(250, 250, 250, 150, OCH, 1.4)
    s.ln(510, 250, 510, 150, OCH, 1.4)
    s.rc(270, 130, 220, 26, INK, 1.1)
    s.t(380, 148, "延", 10, INK)
    for i in range(12):
        x = 300 + i * 14
        s.ln(x, 156, x, 232 - (i % 3) * 6, BR, 0.8)
        s.dot(x, 232 - (i % 3) * 6, 1.8, BR)
    s.t(380, 262, "十二旒", 9, LG)
    s.t(220, 200, "前", 9, LG)
    s.t(540, 200, "后", 9, LG)
    s.t(380, 300, "龙卷以祭：衣上画龙", 9, BR)
    s.t(380, 320, "数即等差，垂亦见敬", 9, LG)
    s.save("lj1270a-yu-zao")


def f1271a():
    s = S()
    s.t(380, 56, "朝日东门，听朔南门", 15, INK)
    s.t(380, 84, "礼择方而朝，不择便而朝", 10, LG)
    s.rc(200, 118, 360, 160, INK, 1.1)
    s.t(380, 150, "国", 9, LG)
    s.t(196, 214, "东门", 9, BR, 'end')
    s.t(566, 214, "南门", 9, BR, 'start')
    s.dot(380, 214, 6, OCH)
    s.t(380, 240, "闰月立门中", 9, OCH)
    s.t(300, 182, "朝日", 9, BR)
    s.t(470, 258, "听朔", 9, BR)
    s.arr(373, 208, 306, 188, BR, 0.9)
    s.arr(387, 220, 464, 238, BR, 0.9)
    s.t(380, 302, "朝日者迎，听朔者受", 9, BR)
    s.t(380, 322, "礼择方而朝，不择便而朝", 9, LG)
    s.save("lj1271a-chao-ri")


def f1272a():
    s = S()
    s.t(380, 56, "天子一日：皮弁到底，食毕换服", 15, INK)
    s.t(380, 84, "敬在不换，息在换", 10, LG)
    rows = [("旦", "皮弁视朝・遂以食"), ("日中", "馂・奏而食"), ("食毕", "玄端而居")]
    for i, (a, b) in enumerate(rows):
        y = 116 + i * 52
        s.rc(210, y, 80, 36, INK if i < 2 else BR, 0.9)
        s.t(250, y + 24, a, 9)
        s.t(400, y + 24, b, 9, LG, 'start')
    s.t(380, 290, "五饮：上水，浆・酒・醴・酏", 9, BR)
    s.t(380, 314, "日少牢，朔月大牢", 9, LG)
    s.save("lj1272a-pi-bian")


def f1273a():
    s = S()
    s.t(380, 56, "左史记动，右史记言", 15, INK)
    s.t(380, 84, "连声音的高低，也有人听着", 10, LG)
    s.rc(300, 110, 160, 90, INK, 1.1)
    s.t(380, 162, "天子", 12, INK)
    s.rc(120, 230, 150, 54, BR, 0.9)
    s.t(195, 262, "左史・动", 9, BR)
    s.rc(490, 230, 150, 54, OCH, 0.9)
    s.t(565, 262, "右史・言", 9, OCH)
    s.rc(490, 120, 150, 54, BR, 0.9)
    s.t(565, 152, "御瞽・声", 9, BR)
    s.arr(340, 205, 250, 226, BR, 0.8)
    s.arr(420, 205, 510, 226, BR, 0.8)
    s.arr(455, 160, 486, 150, BR, 0.8)
    s.t(380, 306, "分记，才记得全", 9, LG)
    s.t(380, 326, "知道有人记，人才会慎", 9, BR)
    s.save("lj1273a-zuo-you-shi")


def f1274a():
    s = S()
    s.t(380, 56, "凶年天子：素服、素车、食无乐", 15, INK)
    s.t(380, 84, "灾不见于民，先见于上", 10, LG)
    s.rc(140, 116, 210, 120, INK, 1.0)
    s.t(245, 152, "素服", 11)
    s.t(245, 186, "去文饰", 9, LG)
    s.rc(410, 116, 210, 120, BR, 1.0)
    s.t(515, 152, "素车", 11, BR)
    s.t(515, 186, "不加饰", 9, LG)
    s.t(380, 268, "食无乐：食不奏乐", 11, OCH)
    s.t(380, 300, "礼先停最不必停的那一项", 9, BR)
    s.t(380, 322, "自贬不是自罚，是去文", 9, LG)
    s.save("lj1274a-su-fu")


def f1275a():
    s = S()
    s.t(380, 56, "诸侯三事三服", 15, INK)
    s.t(380, 84, "低得整齐，才是礼", 10, LG)
    rows = [("祭", "玄冕", "祭先君", INK), ("朝天子", "裨冕", "衮・鷩・毳", BR), ("听朔", "皮弁", "於大庙", OCH)]
    for i, (a, b, c, col) in enumerate(rows):
        y = 112 + i * 58
        s.rc(160, y, 90, 40, col, 0.9)
        s.t(205, y + 26, a, 9, col)
        s.rc(280, y, 100, 40, INK, 0.9)
        s.t(330, y + 26, b, 10)
        s.t(450, y + 26, c, 9, LG, 'start')
    s.t(380, 300, "形可降，事不可废", 9, BR)
    s.t(380, 322, "天子南门而冕，诸侯大庙而弁", 9, LG)
    s.save("lj1275a-san-fu")


def f1276a():
    s = S()
    s.t(380, 56, "一朝之序：臣先到，君后息", 15, INK)
    s.t(380, 84, "迟一步是敬，早一步是勤", 10, LG)
    seq = [("辨色", "臣入"), ("日出", "君视朝"), ("朝毕", "路寝听政"), ("大夫退", "释服")]
    for i, (a, b) in enumerate(seq):
        y = 108 + i * 46
        s.dot(150, y, 4, OCH if i == 3 else INK)
        s.t(180, y + 4, a, 9, INK, 'start')
        s.t(300, y + 4, b, 9, LG, 'start')
        if i < 3:
            s.ln(150, y + 8, 150, y + 42, LG, 0.8)
    s.t(470, 200, "内朝：见", 9, BR)
    s.t(470, 226, "路寝：办", 9, BR)
    s.t(470, 252, "小寝：息", 9, BR)
    s.t(380, 320, "先劳后逸，次序不可倒", 9, BR)
    s.save("lj1276a-shi-chao")


def f1277a():
    s = S()
    s.t(380, 56, "一日两食，一月有朔有忌", 15, INK)
    s.t(380, 84, "礼以食记时", 10, LG)
    rows = [("朝后", "特牲・三俎・祭肺", "朝服"), ("夕", "祭牢肉", "深衣"),
            ("朔月", "少牢・五俎四簋", "—"), ("子卯", "稷食・菜羹", "—")]
    for i, (a, b, c) in enumerate(rows):
        y = 106 + i * 48
        s.t(150, y + 22, a, 9, INK, 'start')
        s.rc(210, y, 230, 32, INK if i < 2 else BR, 0.8)
        s.t(325, y + 21, b, 8)
        s.t(520, y + 21, c, 8, LG, 'start')
    s.t(380, 306, "夫人与君同庖：不特杀", 9, BR)
    s.t(380, 326, "减与共，同一种礼的两个面", 9, LG)
    s.save("lj1277a-san-zu")


def f1278a():
    s = S()
    s.t(380, 56, "远庖厨：不亲见其死", 15, INK)
    s.t(380, 84, "仁不是不吃，是不忍见", 10, LG)
    s.rc(120, 130, 200, 130, INK, 1.0)
    s.t(220, 160, "庖厨", 11)
    s.t(220, 190, "杀牲之处", 9, LG)
    s.t(220, 218, "君子远之", 9, BR)
    s.rc(420, 130, 200, 130, BR, 1.0)
    s.t(520, 160, "君子", 11, BR)
    s.t(520, 190, "不亲杀", 9, LG)
    s.t(520, 218, "弗身践", 9, LG)
    s.arr(330, 195, 414, 195, LG, 0.9)
    s.t(380, 292, "君牛・大夫羊・士犬豕：杀须有名", 9, BR)
    s.t(380, 316, "至于八月不雨，君不举", 9, LG)
    s.save("lj1278a-yuan-pao-chu")


def f1279a():
    s = S()
    s.t(380, 56, "凶年之礼，是一串「不」", 15, INK)
    s.t(380, 84, "不饰、不征、不役、不新", 10, LG)
    items = ["衣布", "搢本", "关梁不租", "山泽不赋", "土功不兴", "不造车马"]
    for i, a in enumerate(items):
        x = 120 + (i % 3) * 180
        y = 116 + (i // 3) * 76
        s.rc(x, y, 150, 46, INK if i < 3 else BR, 0.9)
        s.t(x + 75, y + 30, a, 9, INK if i < 3 else BR)
    s.t(380, 300, "去饰不是寒酸，是把自己放低一格", 9, BR)
    s.t(380, 322, "减的是税，不是规矩", 9, LG)
    s.save("lj1279a-liu-bu")


for fn in (f1270a, f1271a, f1272a, f1273a, f1274a, f1275a, f1276a, f1277a, f1278a, f1279a):
    fn()
print("done 10 story 151")
