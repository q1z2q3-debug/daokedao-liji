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


def a1936():
    s = S()
    s.t(380, 44, "食三老五更于大学", 15, INK)
    s.t(380, 66, "四个动作，天子都亲手", 9.5, LG)
    s.cir(250, 200, 26, BR, 1.2)
    s.cir(330, 200, 26, BR, 1.0)
    s.t(250, 206, "三老", 8.5, INK)
    s.t(330, 206, "五更", 8.5, INK)
    s.t(290, 250, "老者", 8, LG)
    acts = ["袒衣", "割牲", "执酱而馈", "执爵而酳"]
    for i, a in enumerate(acts):
        y = 168 + i * 34
        s.ln(400, y, 440, y, OCH, 0.9)
        s.t(452, y + 4, a, 8.5, OCH, anchor='start')
    s.t(480, 322, "亲执其劳，位高者反居下", 9, BR)
    s.save("lj1936a-shi-lao")


def a1937():
    s = S()
    s.t(380, 44, "冕而总干", 15, INK)
    s.t(380, 66, "天子也站进舞位", 9.5, LG)
    for i in range(5):
        x = 220 + i * 70
        s.cir(x, 230, 20, LINE, 0.9)
        s.t(x, 236, "舞", 8, LG)
    s.cir(290, 230, 22, OCH, 1.3)
    s.t(290, 276, "天子", 8, OCH)
    s.ln(290, 150, 290, 208, OCH, 0.9)
    s.t(290, 140, "冕", 10, OCH)
    s.t(380, 300, "戴着冕，持着盾，与舞者同列", 9, BR)
    s.t(380, 326, "教悌不靠讲，靠同做", 9, LG)
    s.save("lj1937a-zong-gan")


def a1938():
    s = S()
    s.t(380, 44, "周道四达", 15, INK)
    s.t(380, 66, "横的通与纵的通", 9.5, LG)
    s.rc(300, 180, 160, 80, BR, 1.0)
    s.t(380, 216, "周道", 10, INK)
    s.t(380, 238, "四达·交通", 8, LG)
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        s.arr(380 + dx * 80, 220 + dy * 40, 380 + dx * 118, 220 + dy * 66, OCH, 0.9)
    s.ln(200, 320, 260, 320, BR, 1.0)
    s.ln(500, 320, 560, 320, BR, 1.0)
    s.t(230, 338, "礼", 9, BR)
    s.t(530, 338, "乐", 9, BR)
    s.ln(266, 320, 494, 320, LG, 0.9, "5,4")
    s.t(380, 350, "备是都有，通是都走通", 9, LG)
    s.save("lj1938a-si-da")


def a1939():
    s = S()
    s.t(380, 44, "《武》之迟久", 15, INK)
    s.t(380, 66, "所成者大，故所须者久", 9.5, LG)
    s.t(200, 150, "小功", 8.5, LG)
    s.ln(230, 168, 320, 168, BR, 1.0)
    s.t(200, 210, "易就·速", 8, LG)
    s.t(200, 250, "大功", 8.5, INK)
    s.ln(230, 268, 560, 268, BR, 2.0)
    s.t(200, 300, "难成·久", 8, LG)
    s.rc(230, 150, 90, 30, LINE, 0.7, "4,3")
    s.rc(230, 246, 330, 44, OCH, 0.9)
    s.t(380, 340, "久不是毛病，是规模的影子", 9, BR)
    s.save("lj1939a-chi-jiu")


def a1940():
    s = S()
    s.t(380, 44, "礼乐不可斯须去身", 15, INK)
    s.t(380, 66, "片刻也不能离", 9.5, LG)
    s.ln(380, 120, 380, 330, LINE, 1.0)
    for i in range(9):
        y = 130 + i * 24
        s.pt(380, y, 2.2, LG)
    s.ln(340, 120, 340, 330, BR, 1.2)
    s.t(324, 234, "礼", 9, BR, anchor='end')
    s.ln(420, 120, 420, 330, BR, 1.2)
    s.t(436, 234, "乐", 9, BR, anchor='start')
    s.t(338, 250, "斯须之间", 7.5, OCH, anchor="end")
    s.t(380, 366, "离身的那一刻，露出的是真底子", 9, BR)
    s.save("lj1940a-bu-li")


def a1941():
    s = S()
    s.t(380, 44, "致乐以治心", 15, INK)
    s.t(380, 66, "四善油然自内生", 9.5, LG)
    s.p("M240,300 C280,262 320,246 380,242 C440,246 480,262 520,300", BR, 1.1)
    s.ln(200, 300, 560, 300, INK, 1.0)
    labs = ["易", "直", "子", "谅"]
    xs = [255, 335, 425, 505]
    hs = [46, 58, 64, 52]
    for x, h, l in zip(xs, hs, labs):
        s.ln(x, 300, x, 300 - h, BR, 1.0)
        s.cir(x, 296 - h, 5, OCH, 0.9)
        s.t(x, 322, l, 9.5, OCH)
    s.t(380, 356, "长出来的，不是贴上去的", 9, BR)
    s.save("lj1941a-you-ran")


def a1942():
    s = S()
    s.t(380, 44, "生则乐，乐则安，安则久", 14.5, INK)
    s.t(380, 66, "不跳级", 9.5, LG)
    labs = ["四善生", "乐", "安", "久"]
    for i, l in enumerate(labs):
        x = 230 + i * 90
        h = 40 + i * 30
        s.rc(x - 26, 300 - h, 52, h, BR if i % 2 == 0 else OCH, 0.9)
        s.t(x, 288 - h, l, 8.5, INK)
    s.arr(258, 250, 316, 226, LG, 0.8)
    s.arr(348, 236, 406, 212, LG, 0.8)
    s.arr(438, 222, 496, 198, LG, 0.8)
    s.t(380, 340, "乐不是兴奋，安不是静坐", 9, BR)
    s.save("lj1942a-an-jiu")


def a1943():
    s = S()
    s.t(380, 44, "不言而信，不怒而威", 15, INK)
    s.t(380, 66, "久而不改，攒出来的", 9.5, LG)
    cx, cy, r = 380, 220, 86
    s.cir(cx, cy, r, LINE, 0.8)
    for i in range(12):
        a = i * math.pi / 6
        x1, y1 = cx + (r - 6) * math.cos(a), cy + (r - 6) * math.sin(a)
        x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a)
        s.ln(x1, y1, x2, y2, BR, 0.9)
    s.t(cx, cy + 4, "久", 12, OCH)
    s.t(cx, cy + 24, "不改", 7.5, LG)
    s.t(380, 336, "信是一次不错的常年，威是从来不失的重", 9, BR)
    s.save("lj1943a-bu-yan")


def a1944():
    s = S()
    s.t(380, 44, "空处不会空着", 15, INK)
    s.t(380, 66, "松一刻，就有东西进来", 9.5, LG)
    s.rc(280, 150, 100, 140, BR, 1.0)
    s.t(330, 226, "心", 10, INK)
    s.t(330, 250, "和乐", 8, LG)
    s.ln(280, 200, 300, 200, P, 4, None)
    s.arr(232, 200, 276, 200, INK, 1.0)
    s.t(212, 204, "鄙诈", 7.5, INK, anchor="end")
    s.rc(440, 150, 100, 140, OCH, 1.0)
    s.t(490, 226, "貌", 10, OCH)
    s.t(490, 250, "庄敬", 8, LG)
    s.ln(540, 200, 520, 200, P, 4, None)
    s.arr(588, 200, 544, 200, INK, 1.0)
    s.t(608, 204, "易慢", 7.5, INK, anchor="start")
    s.t(380, 344, "不和不乐，鄙诈入内；不庄不敬，易慢入内", 8.5, BR)
    s.save("lj1944a-jian-jie")


def a1945():
    s = S()
    s.t(380, 44, "乐动于内，礼动于外", 15, INK)
    s.t(380, 66, "极和，极顺", 9.5, LG)
    s.rc(200, 138, 360, 140, LINE, 0.8)
    s.arr(330, 178, 372, 178, BR, 1.0)
    s.t(344, 168, "乐", 9, BR)
    s.arr(430, 240, 388, 240, OCH, 1.0)
    s.t(452, 236, "礼", 9, OCH)
    s.t(380, 208, "内和　外顺", 10, INK)
    s.t(380, 310, "人不与争，不生轻慢", 9, BR)
    s.t(380, 340, "内和才不争，外顺才不被慢", 9, LG)
    s.save("lj1945a-nei-wai")


for f in (a1936, a1937, a1938, a1939, a1940, a1941, a1942, a1943, a1944, a1945):
    f()
print("ok")
