# -*- coding: utf-8 -*-
"""v0.1.100 批（LJ769-LJ778）图一·故事图"""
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






def f769a():
    s = S()
    s.t(380, 56, "胎夭多伤", 12, INK)
    for x in (240, 330):
        s.ln(x, 330, x, 268, INK, 1.3)
        s.ln(x, 268, x - 12, 254, BR, 1.1)
        s.ln(x, 268, x + 12, 254, BR, 1.1)
    s.ln(420, 330, 420, 306, INK, 1.3)
    s.ln(420, 294, 420, 268, INK, 1.3)
    s.ln(420, 268, 408, 254, BR, 1.1)
    s.ln(420, 268, 432, 254, BR, 1.1)
    s.xmark(446, 300, 7)
    s.t(330, 356, "生气早至，未足其性", 9, BR)
    s.t(560, 300, "国多固疾", 9, LG, "start")
    s.t(560, 322, "命之曰逆", 9, OCH, "start")
    s.save("lj769a-tai-yao")


def f770a():
    s = S()
    s.t(380, 56, "冰释而雪不至", 12, INK)
    s.rc(300, 250, 120, 80, INK, sw=1.2)
    s.ln(322, 286, 336, 274, OCH, 1.2, dash="6 4")
    s.ln(362, 288, 376, 276, OCH, 1.2, dash="6 4")
    s.rc(420, 236, 130, 14, LG, dash="5 4")
    s.t(485, 226, "时雪当降", 9, LG)
    s.t(300, 366, "时雪不降，冰冻消释", 9, BR)
    s.save("lj770a-bing-shi-xue-bu")


def f771a():
    s = S()
    s.t(380, 56, "卿大夫士从摄主", 12, INK)
    s.ln(160, 210, 160, 330, BR, 1.4)
    s.ln(240, 210, 240, 330, BR, 1.4)
    s.ln(152, 210, 248, 210, BR, 1.4)
    s.t(205, 352, "殡", 9, BR)
    s.body(330, 210, 330, arm_l=(-14, 18), arm_r=(14, 18))
    s.rc(312, 168, 36, 16, OCH, sw=1.2)
    s.t(330, 180, "摄主", 9, OCH)
    for x in (450, 500):
        s.body(x, 240, 330, arm_l=(-12, 14), arm_r=(12, 14))
    s.body(540, 240, 330, arm_l=(-12, 14), arm_r=(12, 14))
    s.t(495, 356, "北面于西阶南", 9, BR)
    s.save("lj771a-cong-she-zhu")


def f772a():
    s = S()
    s.t(380, 56, "尽等而不升堂", 12, INK)
    s.pg("M 120 210 L 330 210 L 330 250 L 420 250 L 420 290 L 510 290 L 510 330 L 700 330", INK, sw=1.2)
    s.t(220, 196, "堂", 9, BR)
    s.body(384, 188, 250, arm_l=(-14, 12), arm_r=(16, 8))
    s.rc(398, 214, 34, 14, OCH, sw=1.2)
    s.t(415, 202, "束帛", 8, OCH)
    s.t(596, 300, "不升堂", 9, LG, "start")
    s.t(470, 232, "命毋哭", 9, LG, "start")
    s.save("lj772a-da-zhu-xi-jie")


def f773a():
    s = S()
    s.t(380, 56, "祝声三，告曰某之子生", 12, INK)
    s.body(300, 210, 330, arm_l=(-16, 16), arm_r=(18, 12))
    for i, r in enumerate((6, 10, 14)):
        s.ring(300 + r + 8, 240 - i * 8, 2.2, OCH, 1.0)
    s.t(370, 214, "祝声三", 9, OCH, "start")
    s.rc(400, 288, 120, 18, INK, sw=1.2)
    s.t(460, 280, "几", 8, LG)
    s.t(460, 320, "奠币于殡东", 9, BR)
    s.body(600, 220, 330, arm_l=(-16, 16), arm_r=(-4, 34))
    s.rc(584, 252, 26, 14, INK, sw=1.1)
    s.t(600, 366, "小宰举币", 9, BR)
    s.save("lj773a-zhu-sheng-san")


def f774a():
    s = S()
    s.t(380, 56, "少师奉子以衰", 12, INK)
    s.ln(160, 210, 160, 330, BR, 1.4)
    s.ln(240, 210, 240, 330, BR, 1.4)
    s.ln(152, 210, 248, 210, BR, 1.4)
    s.t(190, 352, "殡宫门", 9, BR)
    s.body(400, 220, 330, arm_l=(-16, 26), arm_r=(16, 26))
    s.rc(380, 262, 42, 18, OCH, sw=1.2)
    s.t(400, 250, "子", 9, OCH)
    s.t(400, 356, "奉者与子皆著衰", 9, BR)
    s.save("lj774a-shao-shi-feng-zi")


def f775a():
    s = S()
    s.t(380, 56, "子升自西阶，殡前北面", 12, INK)
    s.pg("M 700 330 L 520 330 L 520 296 L 440 296 L 440 262 L 360 262 L 360 228 L 280 228", INK, sw=1.2)
    s.body(360, 192, 262, arm_l=(-14, 16), arm_r=(14, 16))
    s.rc(348, 226, 24, 14, OCH, sw=1.1)
    s.t(360, 182, "子", 9, OCH)
    s.ln(140, 150, 140, 300, BR, 1.4)
    s.ln(220, 150, 220, 300, BR, 1.4)
    s.ln(132, 150, 228, 150, BR, 1.4)
    s.t(180, 320, "殡", 9, BR)
    s.t(500, 352, "西阶", 9, LG)
    s.t(360, 352, "稽颡", 9, BR)
    s.save("lj775a-zi-sheng-xi-jie")


def f776a():
    s = S()
    s.t(380, 56, "三者三，袭衰杖", 12, INK)
    for j, yy in enumerate((200, 250, 300)):
        for i in range(3):
            s.dot(440 + i * 30, yy, 3.0, BR if j else INK)
    s.t(540, 254, "三节九踊", 9, BR, "start")
    s.body(300, 210, 330, arm_l=(-16, 8), arm_r=(16, 8))
    s.t(300, 356, "踊", 9, BR)
    s.ln(620, 220, 620, 330, OCH, 1.4)
    s.t(620, 352, "杖", 9, OCH)
    s.save("lj776a-san-zhe-san")


def f777a():
    s = S()
    s.t(380, 56, "以名遍告五祀山川", 12, INK)
    s.rc(310, 150, 140, 56, INK, sw=1.2)
    s.t(380, 184, "名", 13, INK)
    for x in (150, 240, 380, 520, 610):
        s.dot(x, 250, 3.0, INK)
    s.t(380, 274, "五祀", 8, LG)
    for x in (200, 380, 560):
        s.ring(x, 310, 8, BR, 1.1)
    s.t(380, 336, "山川", 8, BR)
    s.arr(380, 206, 380, 240, BR, 1.0)
    s.save("lj777a-ming-bian-gao")


def f778a():
    s = S()
    s.t(380, 56, "已葬，告于祢", 12, INK)
    s.rc(280, 170, 200, 160, BR, sw=1.3)
    s.ln(280, 200, 480, 200, LINE, 1.0, dash="5 4")
    s.rc(356, 208, 48, 92, INK, sw=1.2)
    s.t(380, 260, "主", 12, INK)
    s.t(380, 352, "祢庙", 9, BR)
    s.body(600, 220, 330, arm_l=(-16, 14), arm_r=(-6, 30))
    s.rc(598, 246, 36, 14, OCH, sw=1.2)
    s.t(640, 300, "执币", 9, OCH, "start")
    s.save("lj778a-gao-yu-mi")


if __name__ == "__main__":
    for fn in (f769a, f770a, f771a, f772a, f773a, f774a, f775a, f776a, f777a, f778a):
        fn()
    print("done")
