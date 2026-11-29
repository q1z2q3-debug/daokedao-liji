# -*- coding: utf-8 -*-
"""v0.1.112 批（LJ889-LJ898）图一·故事图"""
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



















def f889a():
    s = S()
    s.t(380, 50, "周公摄政：践阼而治", 12, INK)
    s.ln(230, 300, 560, 300, BR, 1.2)
    s.ln(230, 300, 230, 280, BR, 1.0)
    s.ln(560, 300, 560, 280, BR, 1.0)
    s.body(300, 226, 300)
    s.t(300, 200, "代事者", 9, LG)
    s.body(450, 226, 300)
    s.t(450, 200, "有其名者", 9, LG)
    s.rc(320, 310, 190, 0, LINE, sw=0)
    s.t(380, 324, "阼：主人之阶", 8, LG)
    s.rc(596, 150, 96, 44, OCH, sw=1.1)
    s.t(644, 176, "摄·代也", 9, OCH)
    s.arr(586, 172, 520, 200, OCH, 0.9)
    s.t(380, 366, "事做了，名不取", 9, LG)
    s.save("lj889a-zhou-gong-she-zheng")


def f890a():
    s = S()
    s.t(380, 50, "抗世子法于伯禽", 12, INK)
    s.rc(290, 120, 240, 60, LINE, sw=1.0)
    s.t(410, 156, "世子之法", 10, LG)
    s.arr(410, 184, 410, 214, BR, 0.9)
    s.body(330, 236, 330)
    s.t(330, 212, "伯禽", 9, BR)
    s.body(470, 236, 330)
    s.t(470, 212, "成王", 9, OCH)
    s.ln(300, 300, 400, 300, LINE, 1.0)
    s.ln(440, 300, 540, 300, LINE, 1.0)
    s.t(330, 356, "受法者", 8, LG)
    s.t(470, 356, "受益者", 8, LG)
    s.t(380, 380, "法落在一人身上，效出在另一人身上", 9, LG)
    s.save("lj890a-kang-shi-zi-fa")


def f891a():
    s = S()
    s.t(380, 50, "杀其身而有益于君", 12, INK)
    s.body(300, 190, 330)
    s.t(300, 166, "臣", 9)
    s.rc(500, 180, 110, 90, INK, sw=1.1)
    s.t(555, 214, "君", 11)
    s.t(555, 240, "有益", 8, OCH)
    s.arr(346, 220, 494, 220, BR, 0.9)
    s.t(420, 240, "杀身", 9, OCH)
    s.rc(240, 262, 120, 34, BR, dash="5,4")
    s.t(300, 285, "无益则不为", 8, LG)
    s.t(380, 366, "忠在「益」，不在「从」", 9, LG)
    s.save("lj891a-sha-shen-yi-jun")


def f892a():
    s = S()
    s.t(380, 50, "古人益君与周公益君", 12, INK)
    s.body(240, 190, 300)
    s.t(240, 166, "古人", 9)
    s.xmark(240, 240, 16, OCH)
    s.t(240, 300, "身处危亡·勤苦", 8, LG)
    s.body(520, 190, 300)
    s.t(520, 166, "周公", 9, BR)
    s.rc(470, 240, 110, 34, LINE, sw=1.0)
    s.t(525, 262, "身居尊显", 8, LG)
    s.t(525, 300, "逸乐·德又广大", 8, LG)
    s.ln(380, 200, 380, 200, LINE, 0)
    s.t(380, 200, "同一件忠", 9, LG)
    s.t(380, 366, "两全：身不亏，德更增", 9, OCH)
    s.save("lj892a-zhou-gong-you-wei")


def f893a():
    s = S()
    s.t(380, 50, "先做过，才做得成", 12, INK)
    for i, (x, la, lb) in enumerate(((190, "子", "父"), (380, "臣", "君"), (570, "事人", "使人"))):
        s.rc(x - 46, 260, 92, 44, BR, sw=1.0)
        s.t(x, 288, la, 10, LG)
        s.rc(x - 46, 150, 92, 44, INK, sw=1.1)
        s.t(x, 178, lb, 10)
        s.arr(x, 254, x, 200, OCH, 0.9)
    s.t(380, 330, "下位是上位之师", 9, BR)
    s.t(380, 366, "没在下面待过，上面立不住", 9, LG)
    s.save("lj893a-san-zhi")


def f894a():
    s = S()
    s.t(380, 50, "成王幼：名到而实未到", 12, INK)
    s.rc(300, 200, 170, 96, LINE, sw=1.0, dash="5,4")
    s.t(385, 226, "世子之处", 9, LG)
    s.t(385, 246, "空", 10, OCH)
    s.body(220, 200, 330)
    s.t(220, 176, "幼君", 9, BR)
    s.ring(220, 130, 12, OCH)
    s.t(220, 134, "名", 8, OCH)
    s.arr(248, 216, 292, 236, BR, 0.9)
    s.t(270, 200, "无处可施", 8, LG)
    s.rc(500, 210, 130, 34, LINE, sw=1.0)
    s.t(565, 233, "若·当作世子", 8, LG)
    s.t(380, 366, "先说「实不是」，再行其权", 9, LG)
    s.save("lj894a-cheng-wang-you")


def f895a():
    s = S()
    s.t(380, 50, "使之与成王居", 12, INK)
    s.rc(220, 140, 350, 150, LINE, sw=1.0)
    s.t(395, 128, "同处一室", 8, LG)
    s.body(310, 210, 290)
    s.t(310, 186, "伯禽·学", 9, BR)
    s.body(440, 210, 290)
    s.t(440, 186, "成王·看", 9, OCH)
    s.arr(334, 250, 418, 210, LINE, 0.8)
    s.t(380, 320, "学的在明处，看的在暗处", 9, LG)
    s.t(380, 366, "同吃同住，礼才渗得进去", 9, LG)
    s.save("lj895a-yu-cheng-wang-ju")


def f896a():
    s = S()
    s.t(380, 50, "一人两重：亲则父，尊则君", 12, INK)
    s.body(380, 180, 330)
    s.rc(250, 110, 120, 34, OCH, sw=1.1)
    s.t(310, 133, "亲·父", 9, OCH)
    s.rc(410, 110, 120, 34, INK, sw=1.1)
    s.t(470, 133, "尊·君", 9)
    s.arr(370, 160, 330, 200, LINE, 0.8)
    s.arr(400, 160, 455, 200, LINE, 0.8)
    s.t(380, 300, "近不能教其子，其余不足观", 9, BR)
    s.t(380, 366, "先看最近处", 9, LG)
    s.save("lj896a-jun-fu-liang-mian")


def f897a():
    s = S()
    s.t(380, 50, "齿于学：让一步，三善得", 12, INK)
    for i in range(4):
        s.rc(180 + i * 90, 230, 70, 34, LINE, sw=0.9)
    s.rc(180, 200, 70, 34, OCH, sw=1.1)
    s.t(215, 222, "世子", 8, OCH)
    s.t(380, 290, "入座时按年齿，不按尊卑", 9, LG)
    for i, la in enumerate(("父子", "君臣", "长幼")):
        s.t(240 + i * 130, 326, la, 9, BR)
        s.t(240 + i * 130, 348, "众知", 8, LG)
    s.t(380, 380, "一人让一步，众人各得一句", 9, LG)
    s.save("lj897a-chi-yu-xue")


def f898a():
    s = S()
    s.t(380, 50, "国人观之，疑而发问", 12, INK)
    s.rc(120, 130, 120, 50, BR, dash="5,4")
    s.t(180, 160, "将君我，何也？", 8, LG)
    s.arr(246, 155, 300, 190, BR, 0.9)
    s.rc(300, 190, 160, 40, OCH, sw=1.1)
    s.t(380, 215, "有父在则礼然", 9, OCH)
    s.arr(464, 210, 520, 240, BR, 0.9)
    s.rc(520, 240, 140, 40, INK, sw=1.1)
    s.t(590, 265, "众知父子之道", 9)
    s.body(200, 230, 330)
    s.body(270, 230, 330)
    s.body(620, 250, 350)
    s.t(380, 330, "一问一答，礼就传下去了", 9, BR)
    s.save("lj898a-guo-ren-guan-zhi")


if __name__ == "__main__":
    for fn in (f889a, f890a, f891a, f892a, f893a, f894a, f895a, f896a, f897a, f898a):
        fn()
    print("done")
