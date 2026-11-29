# -*- coding: utf-8 -*-
"""v0.1.111 批（LJ879-LJ888）图一·故事图"""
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


















def f879a():
    s = S()
    s.t(380, 56, "教世子：题上事", 12, INK)
    s.rc(250, 120, 260, 180, INK, sw=1.2)
    for i in range(7):
        y = 148 + i * 20
        s.ln(270 + (i % 2) * 6, y, 490, y, LINE, 0.8)
    s.rc(330, 316, 100, 30, OCH, sw=1.2)
    s.t(380, 336, "教世子", 9, OCH)
    s.arr(380, 300, 380, 264, BR, 0.9)
    s.t(380, 366, "标题在下，所指在上", 9, LG)
    s.save("lj879a-jiao-shi-zi")


def f880a():
    s = S()
    s.t(380, 56, "乐修内，礼修外", 12, INK)
    s.rc(160, 150, 160, 120, LINE, sw=1.0)
    s.ring(240, 210, 34, INK)
    s.t(240, 214, "内", 10)
    s.rc(430, 150, 160, 120, INK, sw=1.2)
    s.t(510, 214, "外", 10)
    s.arr(258, 178, 462, 172, OCH, 0.9)
    s.t(360, 156, "乐·从中出", 8, OCH)
    s.arr(462, 208, 274, 220, BR, 0.9)
    s.t(360, 244, "礼·从外入", 8, BR)
    s.t(380, 302, "性情与容体，两面一途", 9, LG)
    s.t(380, 366, "乐从里面改人，礼从外面改人", 9, LG)
    s.save("lj880a-li-yue-xiu-nei-wai")


def f881a():
    s = S()
    s.t(380, 56, "交错于中，发形于外", 12, INK)
    s.rc(160, 130, 220, 170, LINE, sw=1.0)
    for i in range(5):
        s.ln(160, 160 + i * 30, 380, 160 + i * 30, BR, 0.7)
    for i in range(4):
        s.ln(200 + i * 45, 130, 200 + i * 45, 300, OCH if i == 1 else BR, 0.9)
    s.t(270, 322, "中·经纬相交", 8, LG)
    s.arr(392, 190, 470, 168, BR, 0.9)
    s.rc(480, 150, 120, 80, INK, sw=1.1)
    s.t(540, 190, "外·威仪", 9)
    s.t(540, 212, "和美", 8, LG)
    s.t(380, 366, "织过之后，才成一片", 9, LG)
    s.save("lj881a-li-yue-jiao-cuo")


def f882a():
    s = S()
    s.t(380, 56, "立大傅、少傅以养之", 12, INK)
    s.rc(150, 150, 130, 120, INK, sw=1.2)
    s.t(215, 174, "水", 12)
    for i in range(3):
        s.ln(166, 196 + i * 22, 264, 196 + i * 22, LINE, 0.8)
    s.rc(176, 230, 26, 34, BR, sw=1.0)
    s.t(215, 292, "浸", 8, LG)
    s.body(420, 190, 320, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(420, 162, "世子", 9, OCH)
    s.body(530, 190, 320, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(530, 162, "二傅", 9, BR)
    s.arr(310, 210, 396, 210, BR, 0.9)
    s.t(380, 366, "养，是浸进去，不是涂一层", 9, LG)
    s.save("lj882a-li-fu-shao-fu")


def f883a():
    s = S()
    s.t(380, 56, "大傅示之，少傅喻之", 12, INK)
    s.body(250, 190, 330, arm_l=(-18, 14), arm_r=(20, 6))
    s.t(250, 162, "大傅·行其礼", 9, OCH)
    s.body(470, 210, 330, arm_l=(-14, 8), arm_r=(16, 10))
    s.t(470, 182, "少傅·说其义", 9, BR)
    for i in range(3):
        s.ln(500, 226 + i * 10, 540, 226 + i * 10, BR, 0.7)
    s.arr(300, 240, 420, 250, BR, 0.9)
    s.t(360, 268, "观其德行", 8, LG)
    s.t(380, 340, "一个做样子，一个出意思", 9, LG)
    s.t(380, 366, "审而后示，审而后喻", 9, LG)
    s.save("lj883a-shi-zhi-yu-yu-zhi")


def f884a():
    s = S()
    s.t(380, 56, "前后出入，四人在侧", 12, INK)
    s.ring(380, 220, 15, OCH)
    s.t(380, 224, "世", 9, OCH)
    s.body(300, 200, 320, arm_l=(-16, 10), arm_r=(16, 10))
    s.t(300, 172, "大傅·前", 8, BR)
    s.body(460, 200, 320, arm_l=(-16, 10), arm_r=(16, 10))
    s.t(460, 172, "少傅·后", 8, BR)
    s.rc(344, 300, 72, 26, LINE, sw=1.0)
    s.t(380, 318, "入·保", 8, BR)
    s.rc(344, 128, 72, 26, LINE, sw=1.0)
    s.t(380, 146, "出·师", 8, BR)
    s.t(380, 366, "没有一处无人看管", 9, LG)
    s.save("lj884a-qian-hou-ru-chu")


def f885a():
    s = S()
    s.t(380, 56, "师喻诸德，保归诸道", 12, INK)
    s.rc(130, 140, 110, 44, INK, sw=1.0)
    s.t(185, 168, "事", 10)
    s.arr(246, 162, 300, 186, BR, 0.9)
    s.ring(330, 200, 18, OCH)
    s.t(330, 205, "德", 10, OCH)
    s.rc(430, 140, 120, 44, LINE, sw=1.0)
    s.t(490, 168, "身", 10)
    s.arr(440, 190, 390, 210, BR, 0.9)
    s.ln(300, 250, 580, 250, BR, 1.2, dash="4,3")
    s.t(440, 276, "道·通达", 9, BR)
    s.t(380, 320, "德在事上，道在身上", 9, LG)
    s.t(380, 366, "教而能喻，德乃成", 9, LG)
    s.save("lj885a-shi-bao-zhi-bie")


def f886a():
    s = S()
    s.t(380, 56, "记曰：虞夏商周，有师保，有疑丞", 12, INK)
    s.ln(120, 300, 640, 300, BR, 1.2)
    for i, la in enumerate(("虞", "夏", "商", "周")):
        x = 180 + i * 140
        s.rc(x - 44, 250, 88, 42, INK if i == 3 else BR, sw=1.1)
        s.t(x, 277, la, 10)
    s.t(380, 190, "师　保　疑　丞", 9, LG)
    s.t(380, 222, "四代皆有此制", 9, OCH)
    s.t(380, 340, "借旧记，钉四代", 9, LG)
    s.t(380, 366, "不是周人新立", 9, LG)
    s.save("lj886a-shi-bao-yi-cheng")


def f887a():
    s = S()
    s.t(380, 56, "不必备，唯其人", 12, INK)
    s.rc(160, 170, 120, 100, LINE, sw=1.0, dash="5,4")
    s.t(220, 224, "阙", 9, LG)
    s.rc(420, 170, 120, 100, LINE, sw=1.0)
    s.body(480, 190, 268, arm_l=(-12, 8), arm_r=(12, 8))
    s.xmark(480, 224, 20, OCH)
    s.t(480, 300, "小人", 8, BR)
    s.t(380, 330, "空着比错人好", 9, LG)
    s.t(380, 366, "位置为事而设", 9, LG)
    s.save("lj887a-bu-bi-bei")


def f888a():
    s = S()
    s.t(380, 56, "德→教→官→国", 12, INK)
    for i, la in enumerate(("德", "教", "官", "国")):
        x = 170 + i * 130
        s.ring(x, 220, 22, OCH if i == 0 else INK)
        s.t(x, 225, la, 11, OCH if i == 0 else INK)
        if i < 3:
            s.arr(x + 24, 220, x + 106, 220, BR, 0.9)
    s.t(380, 300, "环环相因，末一环结在君", 9, LG)
    s.t(380, 366, "名分给你，称号要挣", 9, LG)
    s.save("lj888a-de-cheng-er-jiao-zun")


if __name__ == "__main__":
    for fn in (f879a, f880a, f881a, f882a, f883a, f884a, f885a, f886a, f887a, f888a):
        fn()
    print("done")
