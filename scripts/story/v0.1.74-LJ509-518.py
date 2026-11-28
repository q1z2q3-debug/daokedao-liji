# -*- coding: utf-8 -*-
"""v0.1.74 批（LJ509–LJ518）图一·故事图：内联 SVG，输出 book/story/*.html"""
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

    def bag(self, x, y, w=30, h=26, c=INK):
        self.rc(x - w / 2, y, w, h, c)
        self.ln(x, y, x, y - 10, c, 0.9)

    def save(self, key):
        body = "\n".join(self.b)
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'
               '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
               f'<path d="M0,0 L7,3 L0,6 z" fill="{BR}"/></marker></defs>\n' + body + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


# 509 四类同饩：一条常线垂四牌，四人各得一袋
def f509():
    s = S()
    s.ln(90, 118, 670, 118, OCH, 1.3)
    for x, top in ((170, 218), (310, 196), (450, 196), (590, 196)):
        s.ln(x, 118, x, top - 34, BR, 1.0)
        s.dot(x, top - 26, 2.6, BR)
    s.body(170, 218, 300, arm_l=(-14, 18), arm_r=(14, 18))
    for x in (310, 450, 590):
        s.body(x, 196, 300, arm_l=(-16, 26), arm_r=(16, 26))
        s.ln(x + 26, 214, x + 26, 330, BR, 1.0)      # 杖
    for x in (170, 310, 450, 590):
        s.bag(x, 306, 32, 24, BR)
    for x, lab in ((170, "孤"), (310, "独"), (450, "矜"), (590, "寡")):
        s.t(x, 352, lab, 12, INK)
    s.t(380, 96, "皆有常饩", 11, LG)
    s.save("lj509a-si-qiong-chang-xi")


# 510 各以其器：五人并立，各配一具，长短不一
def f510():
    s = S()
    xs = (120, 240, 360, 480, 600)
    for x in xs:
        s.body(x, 236, 330, arm_l=(-16, 24), arm_r=(16, 24))
    # 各器：书、屦、绳、律管、尺——等大不同形，皆落 y=306..328
    s.rc(132, 306, 26, 22, BR)                        # 书册
    s.ln(145, 306, 145, 328, BR, 0.7)
    s.pg("M 252 328 L 252 306 Q 268 300 284 306 L 284 328 Z", BR)   # 屦
    for i in range(3):
        s.pg(f"M {372 + i * 10} 306 Q {380 + i * 10} 318 {372 + i * 10} 328", BR, sw=0.9)  # 绳
    s.ln(480, 304, 480, 328, BR, 1.0)                 # 律管
    s.ln(472, 304, 488, 304, BR, 0.8)
    for i in range(4):
        s.ln(614, 308 + i * 7, 650, 308 + i * 7, BR, 0.8)   # 尺
    s.t(380, 100, "各以其器", 11, LG)
    s.save("lj510a-ge-yi-qi-shi")


# 511 三途并行：两线分三道，女左、车中、男右
def f511():
    s = S()
    s.ln(290, 96, 290, 330, OCH, 1.2, "6,5")
    s.ln(470, 96, 470, 330, OCH, 1.2, "6,5")
    s.t(190, 88, "妇人由左", 10, LG)
    s.t(380, 88, "车从中央", 10, LG)
    s.t(575, 88, "男子由右", 10, LG)
    s.body(200, 244, 330, arm_l=(-14, 16), arm_r=(14, 16))
    s.body(556, 244, 330, arm_l=(-14, 16), arm_r=(14, 16))
    s.rc(330, 236, 100, 48, BR)                        # 车厢
    s.ln(330, 260, 430, 260, BR, 0.8)
    s.ring(356, 316, 14, BR)
    s.ring(404, 316, 14, BR)
    s.ln(344, 284, 356, 302, BR, 0.9)
    s.ln(416, 284, 404, 302, BR, 0.9)
    s.save("lj511a-san-tu-bing-xing")


# 512 随雁不逾：上行随后，下行并肩
def f512():
    s = S()
    s.arrowh(130, 300, 160, BR, 1.0)
    s.t(215, 148, "随行", 10, LG)
    s.body(180, 236, 330, arm_l=(-16, 22), arm_r=(16, 22))
    s.body(246, 252, 330, arm_l=(-14, 20), arm_r=(14, 20))
    s.arrowh(420, 600, 160, BR, 1.0)
    s.t(510, 148, "雁行", 10, LG)
    s.body(470, 244, 330, arm_l=(-16, 20), arm_r=(16, 20))
    s.body(540, 244, 330, arm_l=(-16, 20), arm_r=(16, 20))
    s.t(380, 366, "朋友不相逾", 11, INK)
    s.save("lj512a-sui-yan-bu-yu")


# 513 轻并重分：左两袋合一，右重轻各担
def f513():
    s = S()
    s.ln(380, 96, 380, 330, LINE, 1.0)
    # 左：少者一担两袋，老者空手随行
    s.body(160, 232, 330, arm_l=(-20, 18), arm_r=(20, 18))
    s.ln(112, 254, 208, 254, BR, 1.2)                  # 扁担
    s.bag(112, 258, 28, 24, BR)
    s.bag(208, 258, 28, 24, BR)
    s.body(300, 236, 330, arm_l=(-14, 30), arm_r=(14, 30))
    s.t(190, 352, "轻任并", 11, LG)
    # 右：老者担轻，少者担重
    s.body(470, 236, 330, arm_l=(-20, 18), arm_r=(20, 18))
    s.ln(432, 254, 508, 254, BR, 1.2)
    s.bag(432, 260, 20, 18, BR)
    s.body(600, 228, 330, arm_l=(-22, 18), arm_r=(22, 18))
    s.ln(552, 250, 648, 250, BR, 1.2)
    s.bag(648, 254, 34, 30, BR)
    s.t(555, 352, "重任分", 11, LG)
    s.save("lj513a-qing-bing-zhong-fen")


# 514 不徒行不徒食：左乘车，右佐食
def f514():
    s = S()
    s.ln(380, 96, 380, 330, LINE, 1.0)
    s.rc(110, 246, 104, 46, BR)
    s.ln(110, 268, 214, 268, BR, 0.8)
    s.ring(132, 316, 14, BR)
    s.ring(192, 316, 14, BR)
    s.ln(124, 292, 132, 302, BR, 0.9)
    s.ln(200, 292, 192, 302, BR, 0.9)
    s.body(258, 232, 330, arm_l=(-16, 22), arm_r=(-30, 24))
    s.body(302, 254, 330, arm_l=(-16, 18), arm_r=(16, 18))
    s.t(160, 352, "不徒行", 11, LG)
    s.body(470, 240, 330, arm_l=(-20, 30), arm_r=(20, 30))
    s.rc(534, 282, 74, 12, BR)                          # 案
    s.ln(544, 294, 544, 330, BR, 0.9)
    s.ln(598, 294, 598, 330, BR, 0.9)
    s.pg("M 548 282 Q 556 296 572 296 Q 588 296 596 282", BR)  # 碗
    s.t(555, 352, "不徒食", 11, LG)
    s.save("lj514a-bu-tu-xing-shi")


# 515 祭器不假：左三祭器，右燕居一室，中间先而后
def f515():
    s = S()
    # 左：鼎、豆、俎
    s.rc(126, 268, 52, 34, BR)
    for dx in (134, 152, 170):
        s.ln(dx, 302, dx, 330, BR, 1.0)
    s.ln(120, 264, 184, 264, BR, 1.0)
    s.pg("M 232 284 Q 242 268 252 284", BR)             # 豆盘
    s.ln(242, 284, 242, 322, BR, 1.0)
    s.rc(228, 322, 28, 8, BR)
    s.rc(288, 288, 72, 10, BR)                          # 俎
    s.ln(298, 298, 298, 330, BR, 0.9)
    s.ln(350, 298, 350, 330, BR, 0.9)
    s.t(210, 352, "祭器自备", 11, LG)
    # 右：燕居一室
    s.ln(530, 214, 530, 330, OCH, 1.2)
    s.ln(646, 214, 646, 330, OCH, 1.2)
    s.ln(516, 214, 660, 214, OCH, 1.2)
    s.rc(552, 268, 72, 10, BR)                          # 案
    s.rc(566, 240, 44, 24, BR, dash="3,3")              # 席
    s.t(588, 352, "燕器后之", 11, LG)
    s.arrowh(392, 496, 180, BR, 1.0)
    s.t(444, 168, "先", 12, OCH)
    s.save("lj515a-ji-qi-bu-jia")


# 516 方里开方：一里九格，逐级以百
def f516():
    s = S()
    s.rc(110, 150, 180, 180, INK)
    for x in (170, 230):
        s.ln(x, 150, x, 330, INK, 0.8)
    for y in (210, 270):
        s.ln(110, y, 290, y, INK, 0.8)
    s.t(200, 350, "方一里·九百亩", 11, INK)
    s.arrowh(310, 392, 222, BR, 1.0)
    s.rc(408, 150, 180, 180, INK, dash="4,3")
    for x in (468, 528):
        s.ln(x, 150, x, 330, LINE, 0.8)
    for y in (210, 270):
        s.ln(408, y, 588, y, LINE, 0.8)
    s.t(498, 350, "方十倍·田百倍", 11, INK)
    s.t(351, 208, "×百", 10, LG)
    s.save("lj516a-fang-li-kai-fang")


# 517 六界定九州：十字四界，中方断补
def f517():
    s = S()
    s.ln(380, 104, 380, 322, BR, 1.0)
    s.ln(168, 214, 594, 214, BR, 1.0)
    s.rc(310, 152, 140, 124, OCH, dash="5,4")
    s.t(380, 248, "方三千里", 11, OCH)
    s.ln(368, 96, 392, 96, BR, 1.6);  s.t(380, 84, "恒山", 10, LG)
    s.ln(368, 322, 392, 322, BR, 1.6); s.t(380, 344, "衡山", 10, LG)
    s.ln(152, 202, 152, 226, BR, 1.6); s.t(140, 210, "流沙", 10, LG, 'end')
    s.ln(610, 202, 610, 226, BR, 1.6); s.t(622, 210, "东海", 10, LG, 'start')
    # 四角补块：虚线小方块，与框角相贴
    for x, y in ((310, 152), (450, 152), (310, 276), (450, 276)):
        s.rc(x - 26, y - 26, 26, 26, BR, dash="3,2")
    s.t(380, 380, "断长补短", 11, LG)
    s.save("lj517a-liu-jie-liang-jiu-zhou")


# 518 古今步亩：两尺比步，一田两数
def f518():
    s = S()
    s.ln(110, 138, 430, 138, BR, 1.4)
    for i in range(9):
        s.ln(110 + i * 40, 130, 110 + i * 40, 146, BR, 0.9)
    s.t(270, 172, "古步·八尺", 11, LG)
    s.ln(110, 200, 366, 200, BR, 1.4)
    for i in range(9):
        s.ln(110 + i * 32, 192, 110 + i * 32, 208, BR, 0.9)
    s.t(238, 234, "今步·六尺四寸", 11, LG)
    s.rc(470, 180, 150, 150, INK)
    s.t(545, 250, "同一块田", 10, LG)
    s.t(545, 350, "古百亩／今百四十六亩三十步", 9, LG)
    s.arrowh(392, 456, 250, BR, 1.0)
    s.save("lj518a-gu-jin-bu-mu")


for fn in (f509, f510, f511, f512, f513, f514, f515, f516, f517, f518):
    fn()
print("built 10 story html")
