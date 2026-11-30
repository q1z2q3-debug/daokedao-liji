# -*- coding: utf-8 -*-
"""v0.1.135 批（LJ1116-LJ1125）图一·故事图"""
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


def f1116a():
    s = S()
    s.t(380, 56, "九　事", 15, INK)
    s.t(380, 84, "同一「称」字，九种走法", 10, LG)
    labs = ("直", "曲", "经", "顺", "摲", "推", "放", "放不", "摭")
    for i, lab in enumerate(labs):
        x = 86 + i * 68
        s.ln(x, 140, x, 260, INK, 1.2)
        s.ln(x, 140, x + 12, 140, BR, 1.0)
        s.t(x, 278, lab, 9, LG)
    s.ln(86 + 3 * 68 + 34, 120, 86 + 3 * 68 + 34, 300, LINE, 1.0)
    s.ln(86 + 5 * 68 + 34, 120, 86 + 5 * 68 + 34, 300, LINE, 1.0)
    s.t(380, 312, "或收，或同，或布，或借", 9, BR)
    s.save("lj1116a-jiu-shi")


def f1117a():
    s = S()
    s.t(380, 56, "三代之礼", 15, INK)
    s.t(380, 84, "迹或素或青，心则一", 10, LG)
    rows = (("夏", "造", 300), ("殷", "因", 240), ("周", "因", 280))
    for i, (a, b, w) in enumerate(rows):
        y = 140 + i * 58
        s.rc(200, y, w, 26)
        s.t(186, y + 18, a, 10, INK, 'end')
        s.t(200 + w + 14, y + 18, b, 9, LG, 'start')
    s.t(380, 296, "损者损之，益者益之，一皆趋诚", 9, BR)
    s.save("lj1117a-san-dai")


def f1118a():
    s = S()
    s.t(380, 56, "立·坐·酬", 15, INK)
    s.t(380, 84, "夏立尸、殷坐尸、周旅酬六尸", 10, LG)
    s.ln(200, 230, 200, 160, INK, 1.2)
    s.t(200, 252, "立", 9, LG)
    s.rc(320, 190, 70, 46)
    s.t(355, 216, "坐", 9, LG)
    for i in range(3):
        s.rc(470 + i * 60, 196, 40, 34)
    s.arr(512, 213, 528, 213, BR, 1.0)
    s.arr(574, 213, 558, 213, BR, 1.0)
    s.t(540, 252, "酬", 9, LG)
    s.t(380, 302, "其道一也：皆主於孝", 9, BR)
    s.save("lj1118a-zuo-shi")


def f1119a():
    s = S()
    s.t(380, 56, "血·腥·爓·孰", 15, INK)
    s.t(380, 84, "越远人情，敬越重", 10, LG)
    for i, lab in enumerate(("血", "腥", "爓", "孰")):
        y = 146 + i * 26
        s.rc(150, y, 260 - i * 30, 22)
        s.t(150 + 260 - i * 30 + 12, y + 16, lab, 9, LG, 'start')
    s.arr(140, 296, 640, 296, BR, 1.0)
    s.t(140, 316, "远人情·至敬", 9, BR, 'start')
    s.t(640, 316, "近人情·敬薄", 9, BR, 'end')
    s.save("lj1119a-yuan-jin")


def f1120a():
    s = S()
    s.t(380, 56, "反本　脩古", 15, INK)
    s.t(380, 84, "有用的在，尚的却是无用的那个", 10, LG)
    s.ln(380, 120, 380, 300, LINE, 1.0)
    s.t(250, 128, "反本", 10, INK)
    s.t(250, 162, "凶事不诏", 9, LG)
    s.t(250, 190, "朝事以乐", 9, LG)
    s.t(510, 128, "脩古", 10, INK)
    for i, lab in enumerate(("玄酒之尚", "鸾刀之贵", "稿鞂之设")):
        s.t(510, 162 + i * 28, lab, 9, LG)
    s.t(380, 306, "不忘其初", 9, BR)
    s.save("lj1120a-fan-ben")


def f1121a():
    s = S()
    s.t(380, 56, "节　在　心", 15, INK)
    s.t(380, 84, "心无准节，则外物不可辨", 10, LG)
    s.rc(110, 140, 200, 150)
    pts = ((150, 180), (200, 220), (255, 175), (175, 250), (265, 245))
    for x, y in pts:
        s.dot(x, y, 3.5, LG)
    s.t(210, 306, "无节：乱", 9, BR)
    s.rc(430, 140, 200, 150)
    for i in range(2):
        s.ln(470, 170 + i * 45, 590, 170 + i * 45, LINE, 1.0)
    s.ln(530, 155, 530, 265, LINE, 1.0)
    s.t(530, 306, "有节：可察", 9, BR)
    s.save("lj1121a-jie-zai-xin")


def f1122a():
    s = S()
    s.t(380, 56, "因　借", 15, INK)
    s.t(380, 84, "不另造一个世界，只借已有的天地", 10, LG)
    s.ring(380, 140, 26, BR, 1.1)
    s.t(380, 118, "日", 9, LG)
    s.pg("M180 300 L260 200 L340 300", INK, "none", 1.2)
    s.t(260, 320, "丘陵：为高", 9, LG)
    for i in range(4):
        s.pg("M%d 268 Q%d 258 %d 268" % (410 + i * 50, 425 + i * 50, 440 + i * 50), BR, "none", 1.0)
    s.t(520, 320, "川泽：为下", 9, LG)
    s.save("lj1122a-yin-cai")


def f1123a():
    s = S()
    s.t(380, 56, "四　因", 15, INK)
    s.t(380, 84, "从天到土，一级一级借势", 10, LG)
    cells = ((250, 130, "天"), (430, 130, "山"), (250, 215, "地"), (430, 215, "土"))
    for x, y, lab in cells:
        s.rc(x, y, 80, 50)
        s.t(x + 40, y + 30, lab, 11, INK)
    s.arr(330, 155, 420, 155, BR, 0.9)
    s.arr(290, 190, 290, 205, BR, 0.9)
    s.arr(470, 190, 470, 205, BR, 0.9)
    s.t(380, 306, "尚有德·尊有道·任有能：先得人", 9, BR)
    s.save("lj1123a-shang-de")


def f1124a():
    s = S()
    s.t(380, 56, "一堂之位", 15, INK)
    s.t(380, 84, "君东妇西，礼上乐下", 10, LG)
    s.rc(120, 120, 220, 130)
    s.t(230, 112, "阼：罍尊", 9, LG)
    s.ring(180, 195, 14, INK)
    s.t(180, 232, "夫人东酌", 9, LG)
    s.rc(420, 120, 220, 130)
    s.t(530, 112, "西：牺尊", 9, LG)
    s.ring(560, 195, 14, BR)
    s.t(560, 232, "君西酌", 9, LG)
    s.t(380, 276, "县鼓在西 · 应鼓在东", 9, BR)
    s.save("lj1124a-lei-zun")


def f1125a():
    s = S()
    s.t(380, 56, "一往一庆", 15, INK)
    s.t(380, 84, "礼回溯它从哪儿来，乐欢庆它怎样成", 10, LG)
    s.arr(300, 175, 130, 175, BR, 1.2)
    s.t(130, 155, "礼：反其所自生", 9, INK, 'start')
    s.arr(460, 235, 640, 235, OCH, 1.2)
    s.t(460, 215, "乐：乐其所自成", 9, INK, 'start')
    s.t(380, 302, "观其礼乐，而治乱可知", 9, BR)
    s.save("lj1125a-fan-suo-zi")


for fn in (f1116a, f1117a, f1118a, f1119a, f1120a, f1121a, f1122a, f1123a, f1124a, f1125a):
    fn()
print("ok")
