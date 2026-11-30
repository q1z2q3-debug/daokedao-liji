# -*- coding: utf-8 -*-
"""v0.1.132 批（LJ1089-LJ1095）图一·故事图"""
import os, sys, math
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import P, INK, OCH, BR, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "book", "story")
LINE = "#DCD5C8"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"


class S:
    def __init__(self):
        self.b = [f'<rect x="0.5" y="0.5" width="759" height="399" fill="{P}" stroke="{BR}" stroke-width="0.8"/>',
                  f'<line x1="40" y1="330" x2="720" y2="330" stroke="{BR}" stroke-width="1.1"/>']

    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{d}/>')

    def rc(self, x, y, w, h, c=INK, fill="none", sw=1.1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{d}/>')

    def pg(self, d, c=INK, fill="none", sw=1.1, dash=None):
        dd = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{dd}/>')

    def dot(self, x, y, r=3.0, c=INK):
        self.b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

    def ring(self, x, y, r=8, c=INK, sw=1.1):
        self.b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{sw}"/>')

    def xmark(self, x, y, r=7, c=OCH):
        self.ln(x - r, y - r, x + r, y + r, c, 1.2)
        self.ln(x - r, y + r, x + r, y - r, c, 1.2)

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-family="{FONT}">{s}</text>')

    def arr(self, x1, y1, x2, y2, c=BR, w=1.1):
        self.ln(x1, y1, x2, y2, c, w)
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L
        s = 8
        self.ln(x2, y2, x2 - ux * s + uy * s * 0.5, y2 - uy * s - ux * s * 0.5, c, w - 0.1)
        self.ln(x2, y2, x2 - ux * s - uy * s * 0.5, y2 - uy * s + ux * s * 0.5, c, w - 0.1)

    def save(self, key):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' +
               "\n".join(self.b) + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)




def f1089a():
    s = S()
    s.t(380, 56, "七　事　并　行", 15, INK)
    s.t(380, 84, "多、并、细、深、密、连、动", 10, LG)
    rows = [(112, "大积"), (146, "并行"), (180, "细行"), (214, "深"), (248, "茂"), (282, "连·动")]
    for i, (y, a) in enumerate(rows):
        s.ln(150, y, 560, y, INK, 1.1)
        s.dot(150, y, 2.6, BR)
        s.t(138, y + 4, a, 9, BR, "end")
        s.ring(560, y, 4, OCH if i % 2 else BR, 0.9)
    s.t(600, 200, "各得其分", 9, LG, "start")
    s.t(600, 220, "不相厕杂", 9, LG, "start")
    s.t(380, 310, "密而有间：秩序的高级形态", 9, BR)
    s.t(380, 322, "最好的秩序不是静止的整齐，是忙碌中彼此不撞", 9, BR)
    s.save("lj1089a-qi-shi")


def f1090a():
    s = S()
    s.t(380, 56, "守　危", 15, INK)
    s.t(380, 84, "安处之中，守着那一处会松的地方", 10, LG)
    s.rc(272, 120, 22, 190, INK, "none", 1.1)
    s.rc(466, 120, 22, 190, INK, "none", 1.1)
    s.ln(294, 214, 466, 214, LINE, 0.9, "5 4")
    s.ring(380, 214, 16, OCH, 1.2)
    s.t(380, 218, "危", 9, OCH)
    s.t(150, 214, "安", 16, INK)
    s.t(150, 240, "居安如危", 9, LG)
    s.t(600, 214, "危", 16, LG)
    s.t(600, 240, "小人居危如安", 9, LG)
    s.t(380, 300, "危，从「安其位」起", 9, BR)
    s.t(380, 322, "顺到极处，最易松手", 9, BR)
    s.save("lj1090a-shou-wei")


def f1091a():
    s = S()
    s.t(380, 56, "三　个　不", 15, INK)
    s.t(380, 84, "不同、不丰、不杀", 10, LG)
    for i, (w, a) in enumerate(((300, "天子"), (240, "诸侯"), (180, "士"))):
        s.rc(150, 116 + i * 34, w, 24, INK, "none", 1.0)
        s.t(160, 132 + i * 34, a, 9, LG, "start")
    s.t(150, 226, "不同：位分异数", 9, BR, "start")
    s.rc(150, 246, 260, 24, INK, "none", 1.0)
    s.arr(410, 258, 440, 258, INK, 0.8)
    s.xmark(456, 258, 6)
    s.t(470, 258, "不丰：不可求多", 9, OCH, "start")
    s.rc(150, 288, 200, 24, INK, "none", 1.0)
    s.arr(150, 300, 120, 300, INK, 0.8)
    s.xmark(106, 300, 6)
    s.t(96, 300, "不杀", 9, OCH, "end")
    s.t(380, 348, "礼的三个「不」，是三道刹车", 9, BR)
    s.save("lj1091a-san-bu")


def f1092a():
    s = S()
    s.t(380, 56, "不　夺　宿　习", 15, INK)
    s.t(380, 84, "山者居山，渚者居渚", 10, LG)
    blocks = [(110, "山", "禽兽"), (300, "渚", "鱼盐"), (490, "原", "五谷")]
    for x, a, b in blocks:
        s.rc(x, 140, 160, 120, INK, "none", 1.1)
        s.t(x + 80, 180, a, 14)
        s.t(x + 80, 208, b, 9, LG)
        for i in range(3):
            s.dot(x + 55 + i * 25, 240, 2.4, BR)
    s.arr(270, 200, 296, 200, LG, 0.8)
    s.xmark(283, 200, 5)
    s.arr(460, 200, 486, 200, LG, 0.8)
    s.xmark(473, 200, 5)
    s.t(380, 296, "民失其业则穷，穷则滥", 9, BR)
    s.t(380, 348, "顺不是平均，是让人留在他能活的地方", 9, BR)
    s.save("lj1092a-bu-duo-su-xi")


def f1093a():
    s = S()
    s.t(380, 56, "五　取　必　时", 15, INK)
    s.t(380, 84, "水火金木饮食，各当其候", 10, LG)
    xs = [80, 200, 320, 440, 560]
    nm = ["水", "火", "金", "木", "食"]
    sub = ["渔梁", "五木", "时取", "阳阴", "四齐"]
    for i, x in enumerate(xs):
        s.rc(x, 140, 100, 84, INK, "none", 1.0)
        s.t(x + 50, 176, nm[i], 16)
        s.t(x + 50, 204, sub[i], 9, LG)
    s.t(380, 254, "春取榆柳，夏取枣杏，季夏桑柘，秋柞楢，冬槐檀", 9, BR)
    s.t(380, 286, "不按节令取，取一次就少一年", 9, LG)
    s.t(380, 348, "礼不只在庙堂上，取一瓢水、砍一根木，都在礼里", 9, BR)
    s.save("lj1093a-wu-shi")


def f1094a():
    s = S()
    s.t(380, 56, "年　与　德", 15, INK)
    s.t(380, 84, "两件事不能提前", 10, LG)
    s.ln(100, 200, 340, 200, INK, 1.2)
    s.ln(220, 196, 220, 204, BR, 1.0)
    s.ln(280, 196, 280, 204, BR, 1.0)
    s.ring(220, 200, 5, INK, 0.9)
    s.ring(280, 200, 5, INK, 0.9)
    s.t(220, 176, "二十", 9, BR)
    s.t(280, 176, "三十", 9, BR)
    s.t(220, 226, "合男女：当年", 9, LG)
    for i in range(4):
        s.rc(470 + i * 40, 280 - i * 26, 34, 22, INK, "none", 0.9)
    s.t(540, 300, "禄随德进", 9, LG)
    s.t(470, 246, "颁爵位：当德", 9, LG, "start")
    s.t(380, 300, "德不是评语，是一份相应的养", 9, BR)
    s.t(380, 348, "婚要等到年，爵要等到德，役要等到闲", 9, BR)
    s.save("lj1094a-nian-de")


def f1095a():
    s = S()
    s.t(380, 56, "三　不　爱", 15, INK)
    s.t(380, 84, "不藏道、不藏宝、不藏情", 10, LG)
    xs = [120, 330, 540]
    nm = ["天", "地", "人"]
    sub = ["不爱其道", "不爱其宝", "不爱其情"]
    for i, x in enumerate(xs):
        s.rc(x, 130, 120, 76, INK, "none", 1.0)
        s.t(x + 60, 164, nm[i], 15)
        s.t(x + 60, 192, sub[i], 8, LG)
        s.pg(f"M{x + 20} 206 Q{x + 60} 224 {x + 100} 206", LG, "none", 1.0)
    s.t(380, 244, "开而不藏", 9, BR)
    for i in range(6):
        s.dot(140 + i * 96, 280, 2.6, OCH if i < 3 else BR)
    s.t(380, 306, "膏露·醴泉·器车·马图·麟凤·龟龙", 9, LG)
    s.t(380, 348, "顺的极致：鸟把巢做到低处，人低头就能看见蛋", 9, BR)
    s.save("lj1095a-san-bu-ai")


for fn in (f1089a, f1090a, f1091a, f1092a, f1093a, f1094a, f1095a):
    fn()
print("ok")
