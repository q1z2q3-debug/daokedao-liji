# -*- coding: utf-8 -*-
"""v0.1.103 批（LJ799-LJ808）图一·故事图"""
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










def f799a():
    s = S()
    s.t(380, 56, "不迁于祖，不祔于皇姑，归葬女氏之党", 12, INK)
    s.ln(80, 196, 80, 330, BR, 1.3)
    s.ln(196, 196, 196, 330, BR, 1.3)
    s.ln(80, 196, 196, 196, BR, 1.3)
    s.xmark(138, 196, 7)
    s.t(138, 182, "祖庙", 9, LG)
    s.ln(564, 196, 564, 330, BR, 1.3)
    s.ln(680, 196, 680, 330, BR, 1.3)
    s.ln(564, 196, 680, 196, BR, 1.3)
    s.xmark(622, 196, 7)
    s.t(622, 182, "皇姑", 9, LG)
    s.rc(300, 262, 120, 44, INK, sw=1.2)
    s.t(360, 290, "柩", 10, BR)
    s.body(430, 200, 330, arm_l=(-18, 14), arm_r=(16, 16))
    s.t(430, 162, "婿", 9, LG)
    s.rc(444, 214, 15, 40, BR, sw=1.0)
    s.t(451, 268, "齐衰", 8, BR)
    s.arr(296, 284, 208, 284, BR, 1.0)
    s.arr(424, 284, 556, 284, BR, 1.0)
    s.t(380, 366, "其实已成妇，礼偏要说「还不算」", 9, LG)
    s.save("lj799a-bu-qian-bu-fu")


def f800a():
    s = S()
    s.t(380, 56, "婿齐衰而吊，既葬而除之", 12, INK)
    s.pg("M230,330 Q330,246 430,330", BR, sw=1.3)
    s.ln(230, 330, 430, 330, BR, 1.2)
    s.t(330, 242, "既葬", 9, BR)
    s.body(160, 200, 330, arm_l=(-18, 14), arm_r=(16, 12))
    s.t(160, 162, "婿", 9, LG)
    s.rc(174, 214, 15, 38, BR, sw=1.0)
    s.t(560, 232, "除服", 9, OCH)
    s.ln(520, 210, 640, 210, BR, 1.1)
    s.rc(556, 214, 44, 52, OCH, sw=1.3, dash="7 5")
    s.arr(470, 286, 544, 266, BR, 0.9)
    s.ln(120, 300, 500, 300, LINE, 1.0, dash="5 4")
    s.t(120, 322, "葬毕即除：恩只有这么多，服也只有这么长", 9, BR, "start")
    s.t(380, 366, "礼的时间是被内容定的", 9, LG)
    s.save("lj800a-ji-zang-er-chu")


def f801a():
    s = S()
    s.t(380, 56, "作伪主以行，及反藏诸祖庙", 12, INK)
    s.ln(430, 170, 430, 330, BR, 1.4)
    s.ln(600, 170, 600, 330, BR, 1.4)
    s.ln(430, 170, 600, 170, BR, 1.4)
    s.t(515, 158, "祖庙", 9, LG)
    s.rc(462, 200, 30, 90, BR, sw=1.1)
    s.t(477, 254, "主", 9, BR)
    s.rc(530, 200, 30, 90, OCH, sw=1.3)
    s.t(545, 254, "主", 9, OCH)
    s.body(280, 210, 330, arm_l=(-18, 8), arm_r=(18, 6))
    s.t(280, 172, "桓公之使", 9, LG)
    s.rc(300, 216, 18, 26, OCH, sw=1.1, dash="6 4")
    s.arr(330, 250, 448, 250, BR, 1.0)
    s.t(380, 366, "为一时方便造的东西，回来就成了漏洞", 9, LG)
    s.save("lj801a-wei-zhu-cang-miao")


def f802a():
    s = S()
    s.t(380, 56, "公拜兴哭，康子拜稽颡于位", 12, INK)
    s.ln(90, 322, 690, 322, BR, 1.1)
    s.ln(470, 220, 690, 220, BR, 1.2)
    s.ln(470, 220, 470, 322, BR, 1.2)
    s.t(672, 214, "阶", 9, LG, "end")
    s.body(250, 210, 322, arm_l=(-18, 14), arm_r=(16, 10))
    s.t(250, 172, "哀公 · 为主", 9, LG)
    s.body(560, 132, 228, arm_l=(-16, 14), arm_r=(16, 8))
    s.t(560, 96, "客", 9, LG)
    s.body(380, 250, 330, arm_l=(-20, 18), arm_r=(20, 18))
    s.ln(378, 232, 382, 244, INK, 1.1)
    s.t(380, 300, "康子 · 稽颡", 9, OCH)
    s.t(150, 352, "执事者不敢正，两个主人就这么立住了", 9, BR, "start")
    s.t(380, 366, "多一个拜，就多一个主", 9, LG)
    s.save("lj802a-kang-zi-bai-qi-sang")


def f803a():
    s = S()
    s.t(380, 56, "以迁庙主行，载于齐车", 12, INK)
    s.ln(70, 322, 320, 322, BR, 1.1)
    s.ring(160, 302, 15, INK, 1.3)
    s.ring(260, 302, 15, INK, 1.3)
    s.rc(150, 250, 120, 30, INK, sw=1.1)
    s.rc(186, 218, 26, 34, OCH, sw=1.3)
    s.t(199, 210, "迁主", 8, OCH)
    s.ring(210, 238, 7, INK, 1.1)
    s.ln(210, 245, 210, 250, INK, 1.1)
    for i, x in enumerate((480, 570, 660)):
        s.ln(x, 200, x, 322, BR, 1.3)
        s.ln(x + 40, 200, x + 40, 322, BR, 1.3)
        s.ln(x, 200, x + 40, 200, BR, 1.3)
        s.rc(x + 7, 240, 26, 70, LG, sw=0.8)
        s.t(x + 20, 330, "守", 8, LG)
    s.arr(330, 266, 466, 266, BR, 1.0)
    s.t(380, 366, "带一枚是「有所尊」，带七枚是「无所守」", 9, LG)
    s.save("lj803a-zai-zhu-yu-qi-che")


def f804a():
    s = S()
    s.t(380, 56, "祝取群庙之主，藏诸祖庙", 12, INK)
    s.ln(300, 180, 300, 330, BR, 1.5)
    s.ln(460, 180, 460, 330, BR, 1.5)
    s.ln(300, 180, 460, 180, BR, 1.5)
    s.t(380, 168, "大祖庙", 9, BR)
    s.rc(336, 210, 26, 80, BR, sw=1.1)
    s.rc(400, 210, 26, 80, BR, sw=1.1)
    s.body(200, 220, 330, arm_l=(-16, 10), arm_r=(18, 8))
    s.t(200, 182, "祝", 9, LG)
    s.rc(216, 226, 16, 26, OCH, sw=1.1)
    s.t(224, 220, "主", 8, OCH)
    s.arr(244, 258, 292, 258, BR, 1.0)
    s.body(600, 220, 330, arm_l=(-18, 8), arm_r=(16, 12))
    s.t(600, 182, "祝", 9, LG)
    s.rc(580, 226, 16, 26, OCH, sw=1.1)
    s.arr(556, 258, 496, 258, BR, 1.0)
    s.t(380, 366, "凶事聚，吉事分：先合，后分", 9, LG)
    s.save("lj804a-zhu-cang-zhu-yu-zu-miao")


def f805a():
    s = S()
    s.t(380, 56, "以币帛皮圭告于祖祢，奉以出", 12, INK)
    s.ln(490, 176, 490, 330, BR, 1.5)
    s.ln(660, 176, 660, 330, BR, 1.5)
    s.ln(490, 176, 660, 176, BR, 1.5)
    s.t(575, 164, "祖祢之庙", 9, BR)
    s.rc(510, 220, 130, 16, BR, sw=1.0)
    s.ln(530, 236, 530, 330, BR, 0.9)
    s.ln(620, 236, 620, 330, BR, 0.9)
    s.body(320, 200, 330, arm_l=(-18, 6), arm_r=(18, 6))
    s.t(320, 162, "将出", 9, LG)
    s.rc(292, 206, 56, 20, OCH, sw=1.2)
    s.t(320, 240, "币帛皮圭", 8, OCH)
    s.arr(356, 232, 476, 232, BR, 1.0)
    s.t(380, 366, "不是拿了就走，是问过了才走", 9, LG)
    s.save("lj805a-feng-bi-er-chu")


def f806a():
    s = S()
    s.t(380, 56, "反必告：设奠，卒，藏诸两阶之间", 12, INK)
    s.ln(150, 300, 640, 300, BR, 1.2)
    s.ln(300, 300, 300, 330, BR, 0.9)
    s.ln(500, 300, 500, 330, BR, 0.9)
    s.rc(372, 296, 56, 8, OCH, sw=1.1)
    s.t(400, 286, "币玉", 8, OCH)
    s.t(400, 348, "两阶之间", 9, BR)
    s.body(240, 190, 300, arm_l=(-18, 12), arm_r=(16, 14))
    s.t(240, 152, "反", 9, LG)
    s.rc(256, 202, 16, 36, BR, sw=1.0)
    s.body(600, 200, 300, arm_l=(-18, 16), arm_r=(16, 16))
    s.t(600, 162, "祝", 9, LG)
    s.t(380, 366, "一件事没有「做完」，只有「收好」", 9, LG)
    s.save("lj806a-fan-bi-gao")


def f807a():
    s = S()
    s.t(380, 56, "男子外有傅，内有慈母，君命所使教子", 12, INK)
    s.ln(180, 176, 560, 176, BR, 1.2)
    s.rc(330, 182, 80, 30, BR, sw=1.1)
    s.t(370, 204, "君命", 9, BR)
    s.t(370, 164, "所使", 8, LG)
    s.body(250, 250, 330, arm_l=(-18, 12), arm_r=(18, 10))
    s.t(250, 212, "慈母", 9, BR)
    s.body(490, 250, 330, arm_l=(-18, 12), arm_r=(18, 10))
    s.t(490, 212, "子", 9, LG)
    s.ln(290, 288, 290, 250, BR, 0.9)
    s.t(380, 322, "职务：教子", 9, LG)
    s.ln(650, 240, 650, 258, LINE, 1.0, dash="5 5")
    s.ln(650, 276, 650, 292, LINE, 1.0, dash="5 5")
    s.t(686, 262, "无服", 9, OCH, "middle")
    s.t(380, 366, "礼先问这个人的身份从哪来", 9, LG)
    s.save("lj807a-jun-ming-suo-shi")


def f808a():
    s = S()
    s.t(380, 56, "公弗忍也，遂练冠以丧慈母", 12, INK)
    s.rc(180, 268, 130, 40, INK, sw=1.2)
    s.t(245, 294, "慈母之丧", 9, BR)
    s.body(470, 200, 330, arm_l=(-18, 14), arm_r=(16, 12))
    s.t(470, 162, "昭公", 9, LG)
    s.pg("M452,178 Q470,164 488,178", OCH, sw=1.4)
    s.t(470, 150, "练冠", 8, OCH)
    s.body(620, 210, 322, arm_l=(-16, 10), arm_r=(16, 8))
    s.t(620, 176, "有司", 9, LG)
    s.rc(632, 216, 9, 40, BR, sw=1.0)
    s.t(600, 330, "书之，以遗后世", 9, BR)
    s.arr(316, 288, 452, 288, BR, 0.9)
    s.t(380, 366, "一时的情，成了后世的例", 9, LG)
    s.save("lj808a-lian-guan-yi-sang-ci-mu")


if __name__ == "__main__":
    for fn in (f799a, f800a, f801a, f802a, f803a, f804a, f805a, f806a, f807a, f808a):
        fn()
    print("done")
