# -*- coding: utf-8 -*-
"""v0.1.109 批（LJ859-LJ868）图一·故事图"""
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
















def f859a():
    s = S()
    s.t(380, 56, "籥师学戈，籥师丞赞之", 12, INK)
    s.body(280, 210, 330, arm_l=(-18, 14), arm_r=(22, 8))
    s.t(280, 182, "籥师", 9, OCH)
    s.ln(380, 210, 380, 300, INK, 1.2)
    s.ln(368, 296, 392, 296, INK, 1.0)
    s.ln(380, 240, 402, 252, INK, 1.0)
    s.t(396, 232, "戈", 9, LG)
    s.body(480, 220, 330, arm_l=(-14, 10), arm_r=(14, 8))
    s.t(480, 192, "籥师丞·赞", 9, BR)
    s.rc(548, 246, 10, 54, LINE)
    s.t(553, 238, "籥", 9, LG)
    s.arr(452, 250, 408, 262, BR, 0.9)
    s.t(380, 366, "一人通两艺，一教一赞", 9, LG)
    s.save("lj859a-yue-shi-xue-ge")


def f860a():
    s = S()
    s.t(380, 56, "胥鼓《南》，以正舞位", 12, INK)
    s.rc(346, 250, 68, 40, INK, sw=1.3)
    s.t(380, 276, "鼓", 11)
    for x, y in ((220, 250), (220, 300), (540, 250), (540, 300)):
        s.ring(x, y, 9, LG)
    s.t(220, 236, "位", 8, LG)
    s.t(540, 236, "位", 8, LG)
    s.arr(342, 270, 306, 270, BR, 0.9)
    s.arr(418, 270, 490, 270, BR, 0.9)
    s.t(380, 366, "鼓定节，节定位", 9, LG)
    s.save("lj860a-xu-gu-nan")


def f861a():
    s = S()
    s.t(380, 56, "春诵夏弦，大师诏之", 12, INK)
    s.body(230, 200, 330, arm_l=(-16, 12), arm_r=(16, 8))
    s.t(230, 172, "口诵", 9, OCH)
    s.rc(330, 246, 130, 40, LINE)
    for i in range(4):
        s.ln(340, 258 + i * 7, 450, 258 + i * 7, BR, 0.8)
    s.t(395, 240, "丝·弦", 9, LG)
    s.t(300, 300, "春", 9, 9, BR)
    s.arr(300, 230, 322, 244, BR, 0.9)
    s.t(540, 300, "夏", 9, 9, BR)
    s.t(380, 366, "口先于指", 9, LG)
    s.save("lj861a-chun-yong-xia-xian")


def f862a():
    s = S()
    s.t(380, 56, "礼在瞽宗，书在上庠", 12, INK)
    s.rc(130, 210, 170, 110, INK, sw=1.2)
    s.t(215, 190, "瞽宗·秋", 9, OCH)
    s.t(215, 250, "礼", 12)
    s.t(215, 274, "执礼者诏", 8, LG)
    s.rc(460, 210, 170, 110, INK, sw=1.2)
    s.t(545, 190, "上庠·冬", 9, BR)
    s.t(545, 250, "书", 12)
    s.t(545, 274, "典书者诏", 8, LG)
    s.ln(330, 266, 436, 266, BR, 0.9)
    s.t(383, 256, "各在其宫", 8, LG)
    s.t(380, 366, "每门学问有自己的房子", 9, LG)
    s.save("lj862a-qiu-li-dong-shu")


def f863a():
    s = S()
    s.t(380, 56, "祭、养老乞言、合语，皆诏于东序", 12, INK)
    for i, la in ((0, "祭"), (1, "养老乞言"), (2, "合语")):
        y = 196 + i * 44
        s.rc(120, y, 150, 34, INK, sw=1.1)
        s.t(195, y + 22, la, 9)
        s.arr(274, y + 17, 480, 266, BR, 0.8)
    s.body(560, 200, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(560, 172, "小乐正·东序", 9, OCH)
    s.t(380, 366, "三事共一敬", 9, LG)
    s.save("lj863a-zhao-zhi-dong-xu")


def f864a():
    s = S()
    s.t(380, 56, "大乐正授数：舞、语、乞言", 12, INK)
    s.body(220, 200, 330, arm_l=(-16, 12), arm_r=(16, 12))
    s.t(220, 172, "大乐正", 9, OCH)
    s.rc(320, 200, 120, 46, INK, sw=1.1)
    s.t(380, 228, "威仪", 10)
    s.rc(320, 262, 120, 46, LINE, sw=1.0)
    s.t(380, 290, "义理·数", 10, 9, BR)
    s.arr(270, 236, 316, 224, BR, 0.9)
    s.arr(270, 250, 316, 274, BR, 0.9)
    s.t(470, 228, "浅", 9, LG)
    s.t(470, 292, "深", 9, BR)
    s.t(380, 366, "形一遍，意一遍", 9, LG)
    s.save("lj864a-da-yue-zheng-shou-shu")


def f865a():
    s = S()
    s.t(380, 56, "大司成论说：课深浅、量优劣", 12, INK)
    s.ln(150, 330, 610, 330, BR, 1.2)
    for i, x in enumerate((230, 380, 530)):
        h = (50, 90, 130)[i]
        s.rc(x - 24, 330 - h, 48, h, INK if i == 2 else LINE, sw=1.1)
    s.t(230, 316, "浅", 8, LG)
    s.t(380, 276, "中", 8, LG)
    s.t(530, 236, "深", 8, OCH)
    s.t(380, 366, "量人的尺子，先刻德与行", 9, LG)
    s.save("lj865a-da-si-cheng-lun-shuo")


def f866a():
    s = S()
    s.t(380, 56, "远近间三席，可以问", 12, INK)
    s.body(180, 200, 330, arm_l=(-18, 12), arm_r=(24, 6))
    s.t(180, 172, "大司成", 9, LG)
    for x in (270, 330, 390):
        s.rc(x - 26, 286, 52, 32, LINE, sw=1.0)
        s.t(x, 307, "席", 8, LG)
    s.body(480, 200, 330, arm_l=(-22, 6), arm_r=(16, 10))
    s.t(480, 172, "侍坐者", 9, OCH)
    s.arr(450, 250, 420, 276, BR, 0.9)
    s.t(436, 246, "指画", 8, 9, BR)
    s.t(380, 366, "三席函丈，够伸手指地", 9, LG)
    s.save("lj866a-san-xi-ke-yi-wen")


def f867a():
    s = S()
    s.t(380, 56, "终则负墙，列事未尽不问", 12, INK)
    s.ln(90, 140, 90, 330, INK, 2.0)
    s.t(90, 128, "墙", 9, BR)
    s.rc(150, 238, 96, 48, LINE, sw=1.0)
    s.t(198, 266, "问", 10)
    s.t(198, 228, "列事已终", 8, LG)
    s.body(430, 240, 330, arm_l=(-16, 12), arm_r=(-6, 10))
    s.t(430, 212, "退·负墙", 9, OCH)
    s.arr(300, 260, 392, 300, BR, 0.9)
    s.t(380, 366, "归位比提醒可靠", 9, LG)
    s.save("lj867a-fu-qiang-er-zuo")


def f868a():
    s = S()
    s.t(380, 56, "释奠于其先师：设荐馔，酌奠而已", 12, INK)
    s.ln(140, 306, 620, 306, BR, 1.4)
    s.rc(300, 210, 160, 66, INK, sw=1.3)
    s.ln(316, 276, 316, 306, INK, 1.0)
    s.ln(444, 276, 444, 306, INK, 1.0)
    s.t(380, 238, "先师", 12)
    s.t(380, 260, "有道有德", 8, LG)
    s.rc(250, 286, 56, 20, LINE)
    s.t(278, 300, "荐馔", 8)
    s.rc(454, 286, 34, 20, LINE)
    s.t(471, 300, "爵", 8)
    s.t(380, 366, "主于行礼，非报功也", 9, LG)
    s.save("lj868a-shi-dian-xian-shi")


if __name__ == "__main__":
    for fn in (f859a, f860a, f861a, f862a, f863a, f864a, f865a, f866a, f867a, f868a):
        fn()
    print("done")
