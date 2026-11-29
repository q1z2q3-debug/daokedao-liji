# -*- coding: utf-8 -*-
"""v0.1.113 批（LJ899-LJ908）图一·故事图"""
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




















def f899a():
    s = S()
    s.t(380, 54, "有君在则礼然", 12, INK)
    s.rc(200, 230, 90, 40, OCH, sw=1.1)
    s.t(245, 255, "世子·让席", 8, OCH)
    s.rc(330, 230, 90, 40, LINE, sw=0.9)
    s.rc(450, 230, 90, 40, LINE, sw=0.9)
    s.t(375, 255, "国人", 8, LG)
    s.t(495, 255, "国人", 8, LG)
    s.t(300, 138, "君在", 10, BR)
    s.rect = None
    s.arr(300, 152, 260, 224, BR, 0.9)
    s.t(380, 306, "他让，不是他小；是他上面还有人", 9, LG)
    s.t(380, 366, "众人由「他让」看出「君尊」", 9, LG)
    s.save("lj899a-you-jun-zai")


def f900a():
    s = S()
    s.t(380, 54, "长长也", 12, INK)
    s.body(230, 190, 320, arm_l=(-14, 26), arm_r=(26, 4))
    s.t(230, 166, "少者", 9)
    s.ln(258, 232, 258, 320, BR, 1.1)
    s.t(230, 340, "扶杖·长者", 9, LG)
    s.body(520, 210, 320)
    s.t(520, 186, "长者", 9, BR)
    s.arr(292, 240, 470, 240, OCH, 0.9)
    s.t(380, 220, "让路", 9, OCH)
    s.t(380, 366, "答的是理，不是缘故", 9, LG)
    s.save("lj900a-chang-chang-ye")


def f901a():
    s = S()
    s.t(380, 54, "父在斯为子，君在斯谓之臣", 11, INK)
    s.body(380, 200, 330)
    s.rc(180, 120, 150, 44, OCH, sw=1.1)
    s.t(255, 148, "为子·事实", 9, OCH)
    s.rc(430, 120, 170, 44, INK, sw=1.1)
    s.t(515, 148, "谓之臣·名义", 9, INK)
    s.arr(300, 168, 340, 190, BR, 0.8)
    s.arr(470, 168, 420, 190, BR, 0.8)
    s.t(380, 300, "一个不用命名，一个要先命名", 9, LG)
    s.t(380, 366, "天性只能承认，义合可以规定", 9, LG)
    s.save("lj901a-wei-zi-yu-wei-zhi-chen")


def f902a():
    s = S()
    s.t(380, 54, "不敢自尊", 12, INK)
    s.rc(300, 110, 160, 60, OCH, sw=1.2)
    s.t(380, 148, "位近于君", 9, OCH)
    s.arr(380, 176, 380, 210, OCH, 0.9)
    s.body(380, 250, 330)
    s.t(380, 228, "守子臣之节", 8, LG)
    s.body(180, 250, 330); s.t(180, 226, "国人", 8, LG)
    s.body(580, 250, 330); s.t(580, 226, "国人", 8, LG)
    s.arr(214, 260, 336, 260, LINE, 0.8)
    s.arr(546, 260, 424, 260, LINE, 0.8)
    s.t(380, 366, "上面的人一让，下面才有可尊之处", 9, LG)
    s.save("lj902a-bu-gan-zi-zun")


def f903a():
    s = S()
    s.t(380, 54, "学之为父子焉：学读为教", 11, INK)
    for i, la in enumerate(("父子", "君臣", "长幼")):
        x = 190 + i * 190
        s.rc(x - 70, 200, 140, 60, BR, sw=1.0)
        s.t(x, 228, la, 10, LG)
        s.t(x, 252, "教之", 8, OCH)
        s.arr(x, 196, x, 168, OCH, 0.8)
    s.t(380, 158, "教者", 9, OCH)
    s.t(380, 320, "三伦都要教，缺一处人就站不稳", 9, LG)
    s.t(380, 366, "天性给起点，礼给分寸", 9, LG)
    s.save("lj903a-xue-wei-xiao")


def f904a():
    s = S()
    s.t(380, 54, "三道得而国治", 12, INK)
    s.rc(280, 150, 200, 110, INK, sw=1.1)
    s.t(380, 190, "国", 15)
    s.t(380, 216, "治", 11, BR)
    s.t(380, 240, "关系正", 8, LG)
    for i, la in enumerate(("父子", "君臣", "长幼")):
        x = 150 + i * 230
        s.t(x, 300, la, 9, LG)
        s.arr(x, 285, x, 266, BR, 0.8)
    s.t(380, 366, "不另有治国之术，三样做对就是治", 9, LG)
    s.save("lj904a-san-dao-de")


def f905a():
    s = S()
    s.t(380, 54, "乐正司业，父师司成", 12, INK)
    s.rc(160, 130, 180, 90, BR, sw=1.0)
    s.t(250, 162, "乐正", 11)
    s.t(250, 190, "司业·诗书可考", 8, LG)
    s.rc(420, 130, 180, 90, OCH, sw=1.1)
    s.t(510, 162, "父师", 11, OCH)
    s.t(510, 190, "司成·德行不可考", 8, LG)
    s.t(380, 260, "两半各有人管", 9, BR)
    s.t(380, 300, "可考的那半容易，不可考的那半难", 9, LG)
    s.t(380, 366, "分工是对「成」的保护", 9, LG)
    s.save("lj905a-si-ye-si-cheng")


def f906a():
    s = S()
    s.t(380, 54, "一有元良，万国以贞", 12, INK)
    s.body(380, 170, 260)
    s.t(380, 146, "世子·一人", 9, OCH)
    for i in range(6):
        x = 120 + i * 100
        s.t(x, 300, "○", 11, LG)
    s.arr(380, 262, 380, 288, BR, 0.8)
    s.t(380, 320, "一正，则万国有所向", 9, BR)
    s.t(380, 366, "贞是正，不是宁", 9, LG)
    s.save("lj906a-yi-you-yuan-liang")


def f907a():
    s = S()
    s.t(380, 54, "四字收一节", 12, INK)
    s.rc(120, 130, 520, 50, LINE, sw=1.0)
    s.t(380, 160, "三王教世子……一有元良，万国以贞", 9, LG)
    s.rc(300, 210, 160, 40, OCH, sw=1.1)
    s.t(380, 236, "周公践阼", 10, OCH)
    s.arr(380, 254, 380, 282, LINE, 0.8)
    s.t(380, 300, "先做，后名", 9, BR)
    s.t(380, 366, "题在末，是结论式的命名", 9, LG)
    s.save("lj907a-zhou-gong-jian-zuo")


def f908a():
    s = S()
    s.t(380, 54, "庶子治公族：正读为政", 12, INK)
    s.rc(120, 130, 160, 56, OCH, sw=1.1)
    s.t(200, 164, "庶子·主政令", 9, OCH)
    s.arr(288, 158, 330, 158, BR, 0.9)
    s.rc(330, 130, 150, 56, INK, sw=1.1)
    s.t(405, 164, "公族", 10)
    s.ln(405, 186, 300, 236, BR, 0.8)
    s.ln(405, 186, 405, 236, BR, 0.8)
    s.ln(405, 186, 510, 236, BR, 0.8)
    for x, la in ((300, "孝弟"), (405, "睦友"), (510, "子爱")):
        s.rc(x - 50, 236, 100, 36, LINE, sw=0.9)
        s.t(x, 259, la, 9, LG)
    s.t(380, 320, "教的四字，正对族内三层关系", 9, BR)
    s.t(380, 366, "教是手段，明是目的", 9, LG)
    s.save("lj908a-shu-zi-zhi-zheng")


if __name__ == "__main__":
    for fn in (f899a, f900a, f901a, f902a, f903a, f904a, f905a, f906a, f907a, f908a):
        fn()
    print("done")
