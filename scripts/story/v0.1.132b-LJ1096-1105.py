# -*- coding: utf-8 -*-
"""v0.1.132+ 批（LJ1096-LJ1105）图一·故事图"""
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


def f1096a():
    s = S()
    s.t(380, 56, "成　器", 15, INK)
    s.t(380, 84, "礼如耒耜，耕的是人心这块田", 10, LG)
    for i in range(4):
        y = 150 + i * 34
        s.ln(90, y, 360, y, LINE, 0.9)
    s.ln(300, 120, 300, 250, BR, 1.2)
    s.pg("M300 250 L286 276 L314 276 Z", BR, "none", 1.1)
    s.t(300, 112, "耒耜", 9, BR)
    for i, x in enumerate((440, 500, 560, 620)):
        s.ln(x, 240, x, 190, INK, 1.0)
        s.pg("M%d 190 Q%d 176 %d 190" % (x - 12, x, x + 12), BR, "none", 1.0)
    s.t(530, 264, "释回·增美质", 9, BR)
    s.t(380, 296, "如竹箭之有筠，如松柏之有心", 9, LG)
    s.t(380, 318, "措则正，施则行", 9, LG)
    s.save("lj1096a-cheng-qi")


def f1097a():
    s = S()
    s.t(380, 56, "本　与　文", 15, INK)
    s.t(380, 84, "无本不立，无文不行", 10, LG)
    s.ln(380, 130, 380, 280, INK, 1.4)
    for i in range(4):
        y = 150 + i * 32
        s.ln(380, y, 470 - i * 12, y - 22, BR, 1.0)
        s.ln(380, y, 290 + i * 12, y - 22, BR, 1.0)
    s.pg("M380 280 Q340 296 316 318", INK, "none", 1.2)
    s.pg("M380 280 Q420 296 444 318", INK, "none", 1.2)
    s.pg("M380 280 L380 318", INK, "none", 1.2)
    s.t(250, 306, "根：忠信", 9, BR, "end")
    s.t(470, 130, "枝：义理", 9, BR, "start")
    s.save("lj1097a-ben-wen")


def f1098a():
    s = S()
    s.t(380, 56, "五　序", 15, INK)
    s.t(380, 84, "时　顺　体　宜　称", 10, LG)
    nm = ["时", "顺", "体", "宜", "称"]
    for i, a in enumerate(nm):
        h = 150 - i * 22
        s.rc(150 + i * 96, 270 - h, 72, h, INK, "none", 1.0)
        s.t(186 + i * 96, 270 - h + 22, a, 13)
    s.ln(140, 270, 640, 270, INK, 1.3)
    s.t(380, 296, "受命改制　伦　别体　义　足而不余", 9, LG)
    s.t(380, 318, "后一层补前一层之不足", 9, BR)
    s.save("lj1098a-wu-xu")


def f1099a():
    s = S()
    s.t(380, 56, "名　器", 15, INK)
    s.t(380, 84, "宝与瑞，都是责任的抵押", 10, LG)
    s.t(230, 122, "诸侯", 11)
    s.t(530, 122, "大夫之家", 11)
    for i, a in enumerate(("宝龟", "瑞圭", "台门")):
        s.rc(150, 140 + i * 44, 160, 34, INK, "none", 1.0)
        s.t(230, 163 + i * 44, a, 10)
        s.ln(360, 157 + i * 44, 400, 157 + i * 44, LINE, 0.9, "4 4")
    for i, a in enumerate(("不宝龟", "不藏圭", "不台门")):
        s.rc(450, 140 + i * 44, 160, 34, INK, "none", 1.0)
        s.t(530, 163 + i * 44, a, 10, LG)
    s.xmark(400, 200, 7)
    s.t(380, 296, "有保土之重，才配问国之吉凶", 9, BR)
    s.t(380, 318, "名器的本质，是不可私有化", 9, LG)
    s.save("lj1099a-ming-qi")


def f1100a():
    s = S()
    s.t(380, 56, "五　组　数", 15, INK)
    s.t(380, 84, "庙·豆·介牢·席·葬", 10, LG)
    rows = [("七庙", 260), ("五庙", 200), ("三庙", 140), ("一庙", 80)]
    for i, (a, w) in enumerate(rows):
        y = 130 + i * 40
        s.rc(150, y, w, 26, INK, "none", 1.0)
        s.t(160, y + 18, a, 9, BR, "start")
        s.t(150 + w + 12, y + 18, str(7 - 2 * i) if i < 4 else "1", 9, LG, "start")
    s.t(540, 148, "天子", 9, BR, "start")
    s.t(540, 188, "诸侯", 9, BR, "start")
    s.t(540, 228, "大夫", 9, BR, "start")
    s.t(540, 268, "士", 9, BR, "start")
    s.t(380, 318, "尊卑之差，落成可点的数目", 9, BR)
    s.save("lj1100a-wu-zu-shu")


def f1101a():
    s = S()
    s.t(380, 56, "特", 17, INK)
    s.t(380, 86, "祭天只用一牲", 10, LG)
    s.ring(380, 190, 26, BR, 1.2)
    s.dot(380, 190, 3.0, INK)
    s.t(380, 250, "一", 18, BR)
    for x in (200, 260, 500, 560):
        s.t(x, 190, "·", 9, LINE)
    s.t(380, 296, "再多也不足以称天，故以少示诚", 9, BR)
    s.t(380, 318, "礼在最高处，只剩一样东西", 9, LG)
    s.save("lj1101a-te-sheng")


def f1102a():
    s = S()
    s.t(380, 56, "大　与　小", 15, INK)
    s.t(380, 84, "所守者广则大，所亲者近则小", 10, LG)
    s.rc(130, 150, 150, 130, INK, "none", 1.1)
    s.t(205, 220, "宫室", 10)
    s.rc(520, 210, 70, 70, INK, "none", 1.1)
    s.t(555, 250, "爵", 10)
    s.ln(400, 140, 400, 300, LINE, 0.9, "5 5")
    s.t(205, 300, "大：容护之量", 9, BR)
    s.t(555, 300, "小：近敬之器", 9, BR)
    s.t(380, 322, "宗庙里，器量与人位成反比", 9, LG)
    s.save("lj1102a-da-xiao")


def f1103a():
    s = S()
    s.t(380, 56, "埽　地　而　祭", 15, INK)
    s.t(380, 84, "先燔柴于坛，再扫一块地", 10, LG)
    s.pg("M260 200 L300 150 L460 150 L500 200 Z", INK, "none", 1.2)
    s.t(380, 180, "坛", 10)
    s.rc(250, 214, 260, 64, INK, "none", 1.1)
    for i in range(5):
        s.ln(266 + i * 58, 224, 266 + i * 58, 268, LINE, 0.9, "4 3")
    s.t(380, 250, "埽地", 10, BR)
    s.t(380, 296, "迎神向上，正祭向下", 9, BR)
    s.t(380, 318, "礼的至高，是一块干净的地面", 9, LG)
    s.save("lj1103a-sao-di")


def f1104a():
    s = S()
    s.t(380, 56, "龙　衮　十　二　旒", 15, INK)
    s.t(380, 84, "德多则文备", 10, LG)
    s.pg("M300 130 L460 130 L480 240 L280 240 Z", INK, "none", 1.2)
    s.pg("M320 168 Q350 148 380 168 Q410 188 440 168", BR, "none", 1.1)
    for i in range(6):
        x = 320 + i * 20
        s.ln(x, 98, x + 6, 124, INK, 0.9)
        s.dot(x + 6, 126, 2.0, BR)
    s.t(380, 262, "六旒示意，实十二", 9, LG)
    s.t(380, 296, "文以表德：纹饰是德的读数", 9, BR)
    s.t(380, 318, "至敬无文——最高处要减", 9, LG)
    s.save("lj1104a-long-gun")


def f1105a():
    s = S()
    s.t(380, 56, "外　心", 15, INK)
    s.t(380, 84, "德发扬，诩万物", 10, LG)
    s.ring(380, 196, 14, INK, 1.1)
    s.dot(380, 196, 2.6, BR)
    for r in (46, 84, 124):
        s.pg("M%d 196 A%d %d 0 0 1 %d 196" % (380 - r, r, r, 380 + r), LG, "none", 0.9)
    s.arr(380, 210, 380, 268, BR, 0.9)
    s.t(380, 292, "用心于外，起自朝廷，广及四海", 9, BR)
    s.t(380, 318, "乐其发，不乐其有", 9, LG)
    s.save("lj1105a-wai-xin")


for fn in (f1096a, f1097a, f1098a, f1099a, f1100a, f1101a, f1102a, f1103a, f1104a, f1105a):
    fn()
print("ok")
