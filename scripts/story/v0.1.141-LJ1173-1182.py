# -*- coding: utf-8 -*-
"""v0.1.141 批（LJ1173-LJ1182）图一·故事图"""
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






def f1173a():
    s = S()
    s.t(380, 56, "有虞氏之祭也，尚用气", 15, INK)
    s.t(380, 84, "先给神闻一口生的", 10, LG)
    rows = [("血", "诏神於室", "未熟", 0), ("腥", "荐於堂", "未熟", 1), ("爓", "沈湯次腥", "半熟", 2), ("熟", "馈食正祭", "熟", 3)]
    for i, (n, pos, du, k) in enumerate(rows):
        y = 130 + i * 46
        s.rc(140, y, 90, 36, OCH if k < 3 else INK, "none", 1.1)
        s.t(185, y + 24, n, 11, OCH if k < 3 else INK)
        s.t(260, y + 24, pos, 9, LG, 'start')
        for j in range(4 - k):
            s.dot(430 + j * 16, y + 18, 2.6, LG)
        s.t(520, y + 24, du, 9, LG, 'start')
    s.ln(120, 118, 120, 300, LG, 1.0)
    s.t(380, 316, "三者未熟，是「用气」；熟者后荐，是正祭", 9, BR)
    s.save("lj1173a-shang-qi")


def f1174a():
    s = S()
    s.t(380, 56, "殷人尚声，臭味未成", 15, INK)
    s.t(380, 84, "牲未到场，声先到场", 10, LG)
    for i in range(3):
        cx = 200 + i * 140
        for r in (18, 34, 50):
            s.ring(cx, 190, r, LG if i < 2 else OCH, 0.9)
        s.t(cx, 262, "第 %d 阕" % (i + 1), 9, OCH)
    s.rc(560, 160, 90, 60, INK, "none", 1.1)
    s.t(605, 186, "牲", 11, INK)
    s.t(605, 208, "未杀", 8, LG)
    s.arr(470, 190, 552, 190, BR, 1.0)
    s.t(380, 306, "乐三阕而止，然后出迎牲：求神也有收口", 9, BR)
    s.save("lj1174a-shang-sheng")


def f1175a():
    s = S()
    s.t(380, 56, "周人尚臭，一灌一燎", 15, INK)
    s.t(380, 84, "气味送到地下，也送到屋顶", 10, LG)
    s.rc(330, 150, 100, 50, INK, "none", 1.1)
    s.t(380, 181, "鬯", 12, INK)
    s.arr(380, 204, 380, 270, BR, 1.0)
    s.t(380, 292, "渊泉（阴）", 9, BR)
    s.arr(380, 146, 380, 116, OCH, 1.0)
    s.t(380, 108, "墙屋（阳）", 9, OCH)
    s.ln(120, 268, 640, 268, LG, 1.0, dash="6 4")
    s.t(380, 316, "灌用圭瓒、郁合鬯；既奠，乃焫萧合黍稷", 9, LG)
    s.save("lj1175a-guan-chang")


def f1176a():
    s = S()
    s.t(380, 56, "魂气归於天，形魄归於地", 15, INK)
    s.t(380, 84, "人分两半走，祭就分两路找", 10, LG)
    s.ln(120, 230, 640, 230, LG, 1.2, dash="8 5")
    s.rc(350, 216, 60, 28, BR, "none", 1.2)
    s.t(380, 235, "人", 11, BR)
    s.arr(368, 214, 268, 150, OCH, 1.1)
    s.t(268, 140, "魂气·天（阳）", 9, OCH)
    s.arr(408, 244, 492, 288, BR, 1.1)
    s.t(492, 306, "形魄·地（阴）", 9, BR)
    s.t(380, 316, "殷先求阳，周先求阴：只是先后，不是有无", 9, LG)
    s.save("lj1176a-hun-po")


def f1177a():
    s = S()
    s.t(380, 56, "诏祝於室，坐尸於堂", 15, INK)
    s.t(380, 84, "一室、一堂、一庭、一门", 10, LG)
    pos = [(190, 130, "室", "诏祝·升首"), (330, 130, "堂", "坐尸"), (330, 230, "庭", "用牲"), (470, 230, "门（祊）", "索祭")]
    for x, y, n, d in pos:
        s.rc(x, y, 110, 66, OCH if n == "室" else INK, "none", 1.1)
        s.t(x + 55, y + 28, n, 11, OCH if n == "室" else INK)
        s.t(x + 55, y + 50, d, 8, LG)
    s.t(380, 316, "神在何处不知，故四处皆设：这不是繁琐，是诚实", 9, BR)
    s.save("lj1177a-si-chu")


def f1178a():
    s = S()
    s.t(380, 56, "不知神之所在", 15, INK)
    s.t(380, 84, "礼承认自己不知道，并写进仪式", 10, LG)
    qs = ["於彼乎？", "於此乎？", "室与？", "堂与？", "或诸远人乎？"]
    for i, q in enumerate(qs):
        s.t(180 + (i % 3) * 190, 150 + (i // 3) * 60, q, 11, INK)
    s.ln(120, 262, 640, 262, BR, 1.0, dash="6 4")
    s.t(380, 286, "祭于祊：庶几求诸远者与", 10, OCH)
    s.t(380, 316, "连「求远」也不敢断言有用", 9, LG)
    s.save("lj1178a-bu-zhi")


def f1179a():
    s = S()
    s.t(380, 56, "祊之为言倞也", 15, INK)
    s.t(380, 84, "名里藏着义", 10, LG)
    pairs = [("祊", "倞（索）"), ("肵", "敬"), ("富", "福"), ("首", "直（正）"), ("相", "飨"), ("嘏", "长大"), ("尸", "主")]
    for i, (a, b) in enumerate(pairs):
        col, row = divmod(i, 4)
        x = 200 + col * 260
        y = 126 + row * 44
        s.t(x, y, a, 12, INK)
        s.ln(x + 20, y - 5, x + 90, y - 5, LG, 0.9)
        s.t(x + 110, y, b, 10, BR, 'start')
    s.t(380, 300, "注家于此直驳旧训：「尸」当为主，言陈非也", 9, BR)
    s.save("lj1179a-zhu-xun")


def f1180a():
    s = S()
    s.t(380, 56, "毛、血：告幽全之物", 15, INK)
    s.t(380, 84, "里外都过关，才配得上祭", 10, LG)
    s.rc(300, 130, 160, 130, INK, "none", 1.2)
    s.t(380, 158, "毛｜告全", 10, INK)
    s.t(380, 180, "外色完具", 8, LG)
    s.ln(316, 200, 444, 200, LG, 0.9, dash="5 4")
    s.t(380, 224, "血｜告幽", 10, OCH)
    s.t(380, 246, "内里美善", 8, LG)
    s.t(180, 160, "纯", 13, BR)
    s.t(180, 182, "＝中外皆善", 8, LG)
    s.ln(222, 168, 292, 168, LG, 0.9)
    s.t(380, 316, "血为盛气，肺肝心为气主：祭先用之", 9, LG)
    s.save("lj1180a-mao-xue")


def f1181a():
    s = S()
    s.t(380, 56, "祭黍稷加肺，报阴也", 15, INK)
    s.t(380, 84, "用什么报答什么", 10, LG)
    s.ln(380, 120, 380, 236, LG, 1.0)
    s.rc(160, 130, 130, 90, INK, "none", 1.1)
    s.t(225, 158, "阴", 11, INK)
    s.t(225, 180, "黍稷加肺", 9, LG)
    s.t(225, 200, "五齐加明水", 9, LG)
    s.rc(470, 130, 130, 90, OCH, "none", 1.1)
    s.t(535, 158, "阳", 11, OCH)
    s.t(535, 180, "膟膋燔燎", 9, LG)
    s.t(535, 200, "升首", 9, LG)
    s.ln(292, 175, 376, 175, LG, 0.9)
    s.ln(384, 175, 468, 175, OCH, 0.9)
    s.t(380, 268, "形魄归地｜魂气归天", 10, BR)
    s.t(380, 312, "报，是把同类还回去", 9, LG)
    s.save("lj1181a-bao-yin")


def f1182a():
    s = S()
    s.t(380, 56, "明水涚齐，贵新也", 15, INK)
    s.t(380, 84, "水之所以明，在取水的人干净", 10, LG)
    s.ring(200, 160, 22, LG, 1.0)
    s.t(200, 164, "月", 9, LG)
    s.arr(226, 160, 300, 160, BR, 1.0)
    s.rc(310, 136, 70, 48, INK, "none", 1.1)
    s.t(345, 165, "鉴", 10, INK)
    s.arr(386, 160, 450, 160, BR, 1.0)
    s.pg("M 470 138 Q 520 200 470 188 Q 440 170 470 138", INK, "none", 1.1)
    s.t(505, 214, "明水", 9, OCH)
    s.t(380, 258, "五齐本浊，泲之使清，谓之涚齐", 9, LG)
    s.t(380, 300, "凡涚，新之也；新之者，敬也", 10, BR)
    s.save("lj1182a-ming-shui")


for fn in (f1173a, f1174a, f1175a, f1176a, f1177a,
           f1178a, f1179a, f1180a, f1181a, f1182a):
    fn()
print("done 10 story 141")
