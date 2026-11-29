# -*- coding: utf-8 -*-
"""v0.1.75 批（LJ519–LJ528）图一·故事图：内联 SVG，输出 book/story/*.html"""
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

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-family="{FONT}">{s}</text>')

    def body(self, x, top=170, foot=330, arm_l=(-18, 20), arm_r=(20, 16), dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<circle cx="{x}" cy="{top - 10}" r="8" fill="none" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top - 2}" x2="{x}" y2="{top + 46}" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x - 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x + 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_l[0]}" y2="{top + arm_l[1]}" stroke="{INK}" stroke-width="1.0"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_r[0]}" y2="{top + arm_r[1]}" stroke="{INK}" stroke-width="1.0"{d}/>')

    def arrow(self, x, y1, y2, c=INK, w=1.0):
        sgn = 1 if y2 > y1 else -1
        self.ln(x, y1, x, y2, c, w)
        self.pg(f"M {x - 4} {y2 - sgn * 6} L {x} {y2} L {x + 4} {y2 - sgn * 6}", c, sw=1.0)

    def arrowh(self, x1, x2, y, c=INK, w=1.0):
        sgn = 1 if x2 > x1 else -1
        self.ln(x1, y, x2, y, c, w)
        self.pg(f"M {x2 - sgn * 6} {y - 4} L {x2} {y} L {x2 - sgn * 6} {y + 4}", c, sw=1.0)

    def save(self, key):
        body = "\n".join(self.b)
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'
               '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
               f'<path d="M0,0 L7,3 L0,6 z" fill="{BR}"/></marker></defs>\n' + body + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


# 519 封三十国：地籍之上划三十格，余者留白
def f519():
    s = S()
    s.rc(100, 110, 340, 220, BR)
    for r in range(6):
        for c in range(5):
            s.rc(108 + c * 66, 118 + r * 34, 58, 26, (OCH if (r, c) == (0, 0) else BR), sw=0.8)
    s.t(270, 100, "一州之地：三十国已封", 10, LG)
    s.rc(470, 118, 130, 180, BR, dash="4,3")
    s.t(535, 214, "余七十", 11, LG)
    s.body(660, 236, 330, arm_l=(-26, 20), arm_r=(16, 18))
    s.rc(620, 226, 26, 40, BR)
    s.t(660, 352, "司徒执图", 10, LG)
    s.save("lj519a-feng-san-shi-guo")


# 520 七十里六十国：一百里方容两国，余二
def f520():
    s = S()
    s.rc(120, 120, 220, 210, BR)
    s.t(230, 110, "方百里", 10, LG)
    s.rc(130, 128, 100, 100, OCH, sw=1.0)
    s.t(180, 182, "七十里", 9, LG)
    s.rc(240, 128, 100, 100, OCH, sw=1.0)
    s.t(290, 182, "七十里", 9, LG)
    s.rc(130, 240, 30, 30, BR, dash="3,2")
    s.rc(170, 240, 30, 30, BR, dash="3,2")
    s.t(150, 288, "余二", 9, LG)
    s.t(230, 288, "两国占九十八个十里方", 9, LG)
    s.body(470, 210, 330, arm_l=(-16, 20), arm_r=(24, 10))
    s.rc(496, 240, 60, 14, BR)
    s.t(470, 352, "封六十国", 10, LG)
    s.body(610, 210, 330, arm_l=(-16, 20), arm_r=(16, 20))
    s.t(610, 352, "侯", 10, LG)
    s.save("lj520a-qi-shi-li-liu-shi")


# 521 五十里百二十：方百里中四国，整齐无余
def f521():
    s = S()
    s.rc(120, 110, 210, 210, BR)
    for r in range(2):
        for c in range(2):
            s.rc(126 + c * 104, 116 + r * 104, 96, 96, OCH, sw=1.0)
    s.t(225, 100, "方百里＝四国", 10, LG)
    s.t(225, 352, "五十里之国，五十里之国，四国合一", 10, LG)
    for i, x in enumerate((470, 560, 650)):
        s.body(x, 240, 330, arm_l=(-14, 16), arm_r=(14, 16))
    s.t(560, 352, "百二十国", 10, LG)
    s.save("lj521a-wu-shi-li-bai-er-shi")


# 522 山泽不封：山泽有叉，间田有入有出
def f522():
    s = S()
    s.pg("M 120 300 L 180 200 L 240 300 Z", BR, sw=1.0)
    s.pg("M 250 300 Q 280 268 310 300", BR)
    s.pg("M 268 300 Q 298 278 328 300", BR)
    s.ln(196, 214, 224, 186, OCH, 1.4)
    s.ln(198, 186, 222, 214, OCH, 1.4)
    s.t(230, 322, "名山大泽不以封", 10, LG)
    s.rc(420, 190, 130, 110, BR)
    for r in range(3):
        for c in range(3):
            s.rc(432 + c * 40, 202 + r * 34, 30, 24, LINE, sw=0.7)
    s.t(485, 176, "附庸间田", 10, LG)
    s.arrowh(360, 412, 216, BR, 1.0)
    s.t(376, 204, "削", 9, LG)
    s.arrowh(556, 626, 216, BR, 1.0)
    s.t(592, 204, "赏", 9, LG)
    s.body(660, 240, 330, arm_l=(-30, 10), arm_r=(16, 18))
    s.t(660, 352, "有功者取之", 9, LG)
    s.save("lj522a-ming-shan-bu-feng")


# 523 畿内封国：大方九格，角上小格
def f523():
    s = S()
    s.rc(120, 100, 250, 230, BR)
    for r in range(3):
        for c in range(3):
            s.rc(126 + c * 80, 106 + r * 74, 74, 68, OCH, sw=0.8)
    s.t(245, 90, "天子县内方千里", 10, LG)
    s.t(245, 352, "封百里者九，余九十一", 10, LG)
    for i in range(3):
        s.rc(510, 140 + i * 54, 34, 34, BR, dash="3,2")
    s.t(527, 130, "七十里·二十一", 9, LG)
    for i in range(3):
        s.rc(590, 190 + i * 40, 26, 26, BR, dash="2,2")
    s.t(603, 180, "五十里·六十三", 9, LG)
    s.save("lj523a-xian-nei-feng-guo")


# 524 三分去一：田三行，上一行划去，余二行授民
def f524():
    s = S()
    for r in range(3):
        for c in range(4):
            s.rc(140 + c * 56, 150 + r * 60, 50, 54, BR, sw=0.9)
    s.ln(146, 204, 356, 152, OCH, 1.3)
    s.ln(146, 152, 356, 204, OCH, 1.3)
    s.t(250, 128, "山陵 川泽 城郭 涂巷：去一", 10, LG)
    s.t(250, 240, "授民", 10, INK)
    s.t(250, 300, "授民", 10, INK)
    s.body(470, 220, 330, arm_l=(-18, 22), arm_r=(20, 8))
    s.ln(492, 244, 540, 262, BR, 1.0)
    s.t(520, 352, "六十亿亩", 10, LG)
    s.save("lj524a-san-fen-qu-yi")


# 525 禄食六等：六人同高，各举一牌书数
def f525():
    s = S()
    xs = (100, 200, 300, 400, 500, 600)
    vals = ("九", "十八", "三十六", "七十二", "二百八十八", "二千八百八十")
    ws = (40, 40, 44, 50, 76, 90)
    for x, v, w in zip(xs, vals, ws):
        s.body(x, 226, 330, arm_l=(-14, 20), arm_r=(14, 20))
        s.rc(x - w / 2, 150, w, 40, BR)
        s.t(x, 176, v, 9, INK)
    s.t(380, 96, "皆以所养之人计", 10, LG)
    s.t(350, 352, "下士 中士 上士 下大夫 卿 君", 10, LG)
    s.save("lj525a-lu-shi-jiu-deng")


# 526 次国小国之卿：二门之前各立卿，三监居右
def f526():
    s = S()
    def gate(x, w, lab):
        s.ln(x, 160, x, 330, BR, 1.1)
        s.ln(x + w, 160, x + w, 330, BR, 1.1)
        s.ln(x - 8, 160, x + w + 8, 160, BR, 1.1)
        s.t(x + w / 2, 148, lab, 9, LG)
    gate(110, 90, "次国")
    gate(250, 90, "小国")
    s.body(150, 220, 330, arm_l=(-14, 20), arm_r=(14, 20))
    s.body(292, 220, 330, arm_l=(-14, 20), arm_r=(14, 20))
    s.t(150, 352, "二百一十六", 9, LG)
    s.t(292, 352, "百四十四", 9, LG)
    s.rc(450, 200, 30, 46, BR)
    s.body(465, 224, 330, arm_l=(-30, 10), arm_r=(18, 16))
    s.t(465, 352, "三监·天子大夫", 9, LG)
    s.t(610, 230, "禄视诸侯之卿", 9, LG)
    s.t(610, 252, "爵视次国之君", 9, LG)
    s.save("lj526a-ci-xiao-zhi-qing")


# 527 世国不世爵：门内两代相继，爵牌取下置于地
def f527():
    s = S()
    s.ln(110, 150, 110, 330, BR, 1.1)
    s.ln(250, 150, 250, 330, BR, 1.1)
    s.ln(100, 150, 260, 150, BR, 1.1)
    s.t(180, 138, "诸侯之国", 9, LG)
    s.body(150, 214, 330, arm_l=(-14, 22), arm_r=(16, 14))
    s.body(205, 254, 330, arm_l=(-12, 16), arm_r=(12, 16))
    s.t(180, 352, "世子世国", 9, LG)
    s.rc(390, 262, 34, 58, BR)
    s.t(407, 296, "爵", 9, LG)
    s.t(407, 352, "不世爵", 9, OCH)
    s.body(500, 224, 330, arm_l=(-24, 18), arm_r=(16, 16))
    s.t(500, 352, "使以德，爵以功", 9, LG)
    s.t(590, 236, "禄可世", 9, LG)
    s.t(590, 352, "位不可世", 9, LG)
    s.save("lj527a-shi-guo-bu-shi-jue")


# 528 六礼七教八政：三牌并立，各挂其数之点
def f528():
    s = S()
    for i, (lab, n) in enumerate((("六礼", 6), ("七教", 7), ("八政", 8))):
        x = 150 + i * 230
        s.rc(x - 60, 160, 120, 120, BR)
        s.t(x, 150, lab, 11, INK)
        for j in range(n):
            s.dot(x - 36 + (j % 3) * 36, 190 + (j // 3) * 30, 3.4, BR)
    s.t(380, 352, "礼行、教化、政用：三者相须", 10, LG)
    s.save("lj528a-liu-li-qi-jiao-ba-zheng")


for fn in (f519, f520, f521, f522, f523, f524, f525, f526, f527, f528):
    fn()
print("built 10 story html")
