# -*- coding: utf-8 -*-
"""v0.1.99 批（LJ759-LJ768）图一·故事图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import P, INK, OCH, BR, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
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

    def body(self, x, top=170, foot=330, arm_l=(-18, 20), arm_r=(20, 16)):
        self.b.append(f'<circle cx="{x}" cy="{top - 10}" r="8" fill="none" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top - 2}" x2="{x}" y2="{top + 46}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x - 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x + 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_l[0]}" y2="{top + arm_l[1]}" stroke="{INK}" stroke-width="1.0"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_r[0]}" y2="{top + arm_r[1]}" stroke="{INK}" stroke-width="1.0"/>')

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




def f759a():
    s = S()
    s.t(380, 56, "命乐师大合吹而罢", 12, INK)
    for x in (300, 390, 480):
        s.body(x, 210, 330, arm_l=(-14, 16), arm_r=(14, 16))
    s.ln(600, 200, 600, 330, BR, 1.2)
    s.ln(622, 200, 622, 330, BR, 1.2)
    s.ln(596, 196, 626, 196, BR, 1.0)
    s.t(611, 352, "管籥", 9, BR)
    s.t(300, 356, "族人燕饮", 9, BR)
    s.t(480, 356, "缀恩", 9, LG)
    s.t(680, 196, "罢", 12, OCH, "end")
    s.t(380, 384, "一年最盛的一次乐，用在族人之间", 9, LG)
    s.save("lj759a-zu-ren-da-yin")


def f760a():
    s = S()
    s.t(380, 56, "乃命四监收秩薪柴", 12, INK)
    s.ln(236, 330, 300, 258, BR, 1.2)
    s.ln(300, 330, 236, 258, BR, 1.2)
    s.ln(268, 330, 268, 250, BR, 1.2)
    s.t(280, 352, "薪", 9, BR)
    for i in range(4):
        s.ln(424 + i * 24, 236, 424 + i * 24, 330, INK, 1.0)
    s.ln(416, 296, 512, 296, BR, 1.2)
    s.t(465, 352, "柴", 9, BR)
    s.t(280, 222, "可析", 9, LG)
    s.t(465, 222, "合束", 9, LG)
    s.t(380, 384, "同出山林，因用法不同而有两个名字", 9, LG)
    s.save("lj760a-xin-chai")


def f761a():
    s = S()
    s.t(380, 56, "日穷于次，月穷于纪，星回于天", 12, INK)
    s.pg("M 140 268 Q 380 128 620 268", BR, sw=1.2)
    s.dot(240, 220, 3.0, INK)
    s.dot(380, 176, 3.2, OCH)
    s.dot(530, 220, 3.0, INK)
    s.ring(140, 268, 7, OCH)
    s.ring(620, 268, 7, BR)
    s.t(380, 156, "星", 9, OCH)
    s.t(380, 292, "故处", 9, LG)
    s.t(380, 384, "走完一圈，回到起点：穷不是尽", 9, LG)
    s.save("lj761a-ri-yue-xing-gui")


def f762a():
    s = S()
    s.t(380, 56, "岁且更始，专而农民，毋有所使", 12, INK)
    s.rc(230, 286, 300, 44, INK, sw=1.1)
    for i in range(1, 3):
        s.ln(230 + i * 100, 286, 230 + i * 100, 330, BR, 0.9)
    s.t(380, 274, "田", 9, BR)
    s.body(600, 200, 330, arm_l=(-16, 18), arm_r=(16, 18))
    s.t(600, 356, "农", 9, BR)
    s.rc(150, 262, 34, 68, OCH, sw=1.2)
    s.t(167, 296, "毋", 11, OCH)
    s.t(167, 352, "使", 9, OCH)
    s.t(380, 384, "年前不扰，年后才有人肯下田", 9, LG)
    s.save("lj762a-zhuan-nong")


def f763a():
    s = S()
    s.t(380, 56, "天子与公卿大夫共饬国典", 12, INK)
    s.rc(320, 180, 120, 150, INK, sw=1.2)
    for i in range(1, 5):
        s.ln(320, 180 + i * 30, 440, 180 + i * 30, LINE, 0.9)
    s.t(380, 350, "国典", 9, BR)
    s.body(230, 200, 330, arm_l=(-18, 16), arm_r=(22, 14))
    s.body(530, 200, 330, arm_l=(-22, 14), arm_r=(18, 16))
    s.t(230, 356, "天子", 9, BR)
    s.t(530, 356, "公卿大夫", 9, BR)
    s.t(380, 384, "一年下来，法还是那些法，只校一遍", 9, LG)
    s.save("lj763a-gong-chi-guo-dian")


def f764a():
    s = S()
    s.t(380, 56, "乃命太史次诸侯之列", 12, INK)
    s.rc(300, 240, 90, 90, INK, sw=1.0)
    for i in range(1, 3):
        s.ln(300, 240 + i * 30, 390, 240 + i * 30, LINE, 0.9)
    s.t(345, 356, "太史之册", 9, BR)
    for x, w, h in ((470, 46, 46), (540, 38, 38), (600, 30, 30)):
        s.rc(x, 330 - h, w, h, BR, sw=1.0)
    s.t(470, 352, "大", 9, LG)
    s.t(547, 352, "中", 9, LG)
    s.t(608, 352, "小", 9, LG)
    s.ln(400, 286, 462, 300, BR, 1.0)
    s.t(380, 384, "先排位次，后分牺牲", 9, LG)
    s.save("lj764a-tai-shi-ci-lie")


def f765a():
    s = S()
    s.t(380, 56, "同姓之邦，共寝庙之刍豢", 12, INK)
    s.rc(250, 200, 200, 130, INK, sw=1.2)
    s.ln(236, 200, 464, 200, BR, 1.4)
    s.ln(336, 250, 336, 330, BR, 1.0)
    s.ln(376, 250, 376, 330, BR, 1.0)
    s.ln(336, 250, 376, 250, BR, 1.0)
    s.t(350, 190, "寝庙", 9, BR)
    s.rc(500, 296, 56, 34, OCH, sw=1.2)
    s.t(528, 356, "刍豢", 9, OCH)
    s.t(380, 384, "祖的事，由祖的子孙出", 9, LG)
    s.save("lj765a-tong-xing-gong-miao")


def f766a():
    s = S()
    s.t(380, 56, "命宰历卿大夫至于庶民土田之数", 12, INK)
    s.rc(240, 220, 200, 110, INK, sw=1.1)
    s.ln(340, 220, 340, 330, LINE, 0.9)
    s.ln(240, 275, 440, 275, LINE, 0.9)
    s.rc(480, 240, 80, 90, INK, sw=1.0)
    for i in range(1, 3):
        s.ln(480, 240 + i * 30, 560, 240 + i * 30, LINE, 0.9)
    s.t(340, 352, "庶民受田", 9, BR)
    s.t(520, 352, "卿大夫采地", 9, BR)
    s.rc(600, 296, 30, 34, OCH, sw=1.1)
    s.t(615, 352, "民", 9, OCH)
    s.t(380, 384, "细到庶民的一块田，账才算平", 9, LG)
    s.save("lj766a-tu-tian-zhi-shu")


def f767a():
    s = S()
    s.t(380, 56, "凡在天下九州之民者，无不咸献其力", 12, INK)
    for x in (180, 300, 420):
        s.body(x, 210, 330, arm_l=(-16, 18), arm_r=(16, 18))
    s.t(180, 356, "民", 9, BR)
    s.t(300, 356, "民", 9, BR)
    s.t(420, 356, "民", 9, BR)
    s.rc(540, 286, 70, 44, OCH, sw=1.2)
    s.ln(452, 300, 532, 306, BR, 1.0)
    s.t(575, 356, "共祀", 9, OCH)
    s.t(380, 384, "一层一层的贡，落到最底下是同一双手", 9, LG)
    s.save("lj767a-jiu-zhou-min")


def f768a():
    s = S()
    s.t(380, 56, "季冬行秋令：四鄙入保", 12, INK)
    s.rc(420, 200, 220, 130, INK, sw=1.2)
    s.ln(485, 250, 485, 330, INK, 1.0)
    s.ln(575, 250, 575, 330, INK, 1.0)
    s.ln(485, 250, 575, 250, INK, 1.0)
    s.t(530, 190, "保", 9, BR)
    s.body(300, 210, 330, arm_l=(-18, 18), arm_r=(18, 14))
    s.arr(348, 300, 412, 300, BR, 1.0)
    s.dot(240, 140, 2.4, BR)
    s.dot(270, 158, 2.4, BR)
    s.dot(300, 140, 2.4, BR)
    s.t(270, 122, "白露早降", 9, LG)
    s.t(530, 356, "城门", 9, BR)
    s.t(380, 384, "兵与寒，共用一个动作", 9, LG)
    s.save("lj768a-si-bi-ru-bao")


for fn in (f759a, f760a, f761a, f762a, f763a, f764a, f765a, f766a, f767a, f768a):
    fn()
print("story done 10")
