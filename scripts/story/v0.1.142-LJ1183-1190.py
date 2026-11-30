# -*- coding: utf-8 -*-
"""v0.1.142 批（LJ1183-LJ1190）图一·故事图"""
import os, sys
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






def f1183a():
    s = S()
    s.t(380, 56, "君再拜稽首，肉袒亲割", 15, INK)
    s.t(380, 84, "敬不是说的，是把身子卸下来", 10, LG)
    steps = [("再拜", "服", 0), ("稽首", "服之甚", 1), ("肉袒", "服之尽", 2), ("亲割", "敬之至", 3)]
    for i, (a, b, k) in enumerate(steps):
        y = 120 + i * 48
        s.rc(180, y, 110, 36, OCH if k >= 2 else INK, "none", 1.1)
        s.t(235, y + 24, a, 10, OCH if k >= 2 else INK)
        s.t(310, y + 24, b, 9, LG, 'start')
        for j in range(k + 1):
            s.ln(330 + j * 14, y + 27, 330 + j * 14, y + 27, BR, 1.0)
    s.t(380, 316, "心内服而貌不尽，故去饰以尽之", 9, BR)
    s.save("lj1183a-bai-fu")


def f1184a():
    s = S()
    s.t(380, 56, "祭称孝孙、孝子", 15, INK)
    s.t(380, 84, "对着谁，就站到哪一辈", 10, LG)
    s.rc(300, 140, 160, 150, LG, "none", 1.0)
    s.t(380, 172, "祭者", 11, BR)
    s.t(200, 214, "孝子", 10, OCH)
    s.arr(238, 210, 288, 210, LG, 0.9)
    s.t(170, 250, "孝孙", 10, OCH)
    s.arr(238, 246, 288, 230, LG, 0.9)
    s.t(200, 286, "曾孙某", 10, OCH)
    s.arr(270, 282, 300, 252, LG, 0.9)
    s.t(490, 214, "祢", 9, LG, 'start')
    s.t(490, 246, "祖", 9, LG, 'start')
    s.t(490, 286, "曾祖以上", 9, LG, 'start')
    s.t(380, 316, "义者，宜也：名不是自谦，是定位", 9, BR)
    s.save("lj1184a-xiao-sun")


def f1185a():
    s = S()
    s.t(380, 56, "祭祀之相，无与让也", 15, INK)
    s.t(380, 84, "一种讲往来，一种讲奉事", 10, LG)
    s.rc(140, 130, 220, 110, INK, "none", 1.1)
    s.t(250, 160, "宾主", 11, INK)
    s.t(250, 186, "相告以揖让", 9, LG)
    s.t(250, 214, "往来", 8, LG)
    s.rc(400, 130, 220, 110, OCH, "none", 1.1)
    s.t(510, 160, "祭祀", 11, OCH)
    s.t(510, 186, "自致其敬，尽其嘉", 9, LG)
    s.t(510, 222, "无让", 8, OCH)
    s.t(380, 276, "让是对等之礼；祭中无人与神对等", 10, BR)
    s.t(380, 316, "仪可代办，敬不可", 9, LG)
    s.save("lj1185a-xiang-wu-rang")


def f1186a():
    s = S()
    s.t(380, 56, "腥、肆、爓、腍祭", 15, INK)
    s.t(380, 84, "四种都摆上，因为不知神吃哪一口", 10, LG)
    labels = ["腥·生", "肆·解剔", "爓·半熟", "腍·熟"]
    for i, l in enumerate(labels):
        y = 130 + i * 44
        s.rc(160, y, 120, 34, INK if i < 3 else OCH, "none", 1.1)
        s.t(220, y + 22, l, 9, INK if i < 3 else OCH)
        for j in range(i + 1):
            s.dot(320 + j * 16, y + 17, 2.6, LG)
    s.t(380, 296, "岂知神之所飨？主人自尽其敬而已矣", 10, BR)
    s.t(380, 318, "求索之心不一，故四荐皆备", 9, LG)
    s.save("lj1186a-si-xing")


def f1187a():
    s = S()
    s.t(380, 56, "举斝、角，诏妥尸", 15, INK)
    s.t(380, 84, "尸无事则立，有事而后坐", 10, LG)
    s.rc(300, 150, 70, 60, INK, "none", 1.1)
    s.t(335, 186, "立", 12, INK)
    s.rc(430, 150, 70, 60, OCH, "none", 1.1)
    s.t(465, 186, "坐", 12, OCH)
    s.arr(376, 180, 424, 180, BR, 1.0)
    s.t(380, 236, "祝诏主人拜，以妥之", 9, BR)
    s.t(380, 272, "斝（天子）／角（诸侯）", 10, INK)
    s.t(380, 316, "尸，神象也；祝，将命也", 9, LG)
    s.save("lj1187a-an-shi")


def f1188a():
    s = S()
    s.t(380, 56, "缩酌用茅，明酌也", 15, INK)
    s.t(380, 84, "越尊的酒，越用更清的滤", 10, LG)
    rows = [("醴齐（最浊）", "明酌＋茅", 0), ("盎齐（差清）", "清酒", 1), ("秬鬯（尊）", "盎齐", 2)]
    for i, (a, b, k) in enumerate(rows):
        y = 126 + i * 58
        s.rc(140, y, 170, 44, INK if k < 2 else OCH, "none", 1.1)
        s.t(225, y + 27, a, 9, INK if k < 2 else OCH)
        s.arr(318, y + 22, 400, y + 22, BR, 1.0)
        s.t(412, y + 27, b, 10, BR, 'start')
    s.t(380, 306, "以清制浊；五齐卑则用三酒，秬鬯尊则用五齐", 9, LG)
    s.save("lj1188a-suo-zhuo")


def f1189a():
    s = S()
    s.t(380, 56, "祭有祈焉，有报焉，有由辟焉", 15, INK)
    s.t(380, 84, "求、还、除", 10, LG)
    for i, (a, b, c) in enumerate([("祈", "求福祥・永贞", INK), ("报", "获福而报", BR), ("由辟", "弭灾兵・远罪疾", OCH)]):
        x = 130 + i * 180
        s.rc(x, 150, 150, 110, c, "none", 1.1)
        s.t(x + 75, 186, a, 13, c)
        s.t(x + 75, 218, b, 8, LG)
    s.t(380, 300, "三种处境，各有一祭相应", 10, BR)
    s.t(380, 322, "祭的一半，是还", 9, LG)
    s.save("lj1189a-qi-bao")


def f1190a():
    s = S()
    s.t(380, 56, "齐之玄也，以阴幽思也", 15, INK)
    s.t(380, 84, "斋不是戒口，是把人重新想出来", 10, LG)
    s.rc(320, 130, 120, 70, INK, "none", 1.2)
    s.t(380, 160, "玄服", 11, INK)
    s.t(380, 186, "阴色", 8, LG)
    s.arr(380, 204, 380, 236, BR, 1.0)
    s.t(380, 254, "三日之斋", 10, BR)
    s.t(380, 288, "思居处・思笑语・思志意・思所乐", 9, LG)
    s.t(380, 316, "必见其所祭者", 11, OCH)
    s.save("lj1190a-qi-xuan")


for fn in (f1183a, f1184a, f1185a, f1186a, f1187a,
           f1188a, f1189a, f1190a):
    fn()
print("done 8 story 142")
