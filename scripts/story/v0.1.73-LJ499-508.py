# -*- coding: utf-8 -*-
"""v0.1.73 批（LJ499–LJ508）图一·故事图：内联 SVG，输出 book/story/*.html"""
import os, sys, math

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import P, INK, OCH, BR, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "book", "story")
LINE = "#DCD5C8"
W, H = 760, 400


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

    def save(self, key):
        body = "\n".join(self.b)
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'
               '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
               f'<path d="M0,0 L7,3 L0,6 z" fill="{BR}"/></marker></defs>\n' + body + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


# 499 关讥：界上一门，吏持简，异服者过门，异言者被记
def f499():
    s = S()
    s.ln(400, 110, 400, 330, OCH, 1.4)
    s.ln(372, 236, 372, 330, OCH, 1.2)
    s.ln(428, 236, 428, 330, OCH, 1.2)
    s.ln(358, 236, 442, 236, OCH, 1.2)
    s.body(250, 150, arm_r=(28, 4))
    s.rc(278, 194, 30, 46)
    for y in (204, 216, 228):
        s.ln(284, y, 312, y, LG, 0.8)
    s.body(560, 150, arm_l=(-38, 10), arm_r=(38, 10))
    s.pg("M 552 166 L 516 186 L 524 226 Z", BR, sw=1.0)
    s.pg("M 568 166 L 604 186 L 596 226 Z", BR, sw=1.0)
    s.body(660, 158, arm_l=(-14, 14), arm_r=(18, 8))
    for dy in (0, 10, 20):
        s.pg(f"M 674 {146 + dy} Q 684 {140 + dy} 694 {146 + dy}", BR, sw=0.9)
    s.rc(688, 286, 28, 44)
    s.save("lj499a-guan-ji-yi-fu")

# 500 大史：执简记，奉讳恶
def f500():
    s = S()
    s.body(230, 150, arm_l=(-20, 18), arm_r=(30, -6))
    s.rc(296, 176, 150, 112)
    for i in range(5):
        s.ln(276, 194 + i * 20, 398, 194 + i * 20, LG, 0.8)
    s.rc(258, 188, 32, 44)
    for i in range(3):
        s.ln(308, 208 + i * 12, 336, 208 + i * 12, LG, 0.8)
    for i in range(3):
        s.rc(548 + i * 42, 168, 32, 54)
        s.ln(554 + i * 42, 190, 578 + i * 42, 190, LG, 0.7)
    s.ln(540, 296, 700, 296, BR, 1.0)
    s.ln(600, 282, 600, 296, OCH, 1.3)
    s.ln(650, 282, 650, 296, OCH, 1.3)
    s.save("lj500a-da-shi-zhang-ji")

# 501 岁成：三行牌上质，一赭下行报
def f501():
    s = S()
    for i in range(6):
        s.rc(200 + i * 46, 296, 30, 30)
    for i in range(3):
        s.rc(300 + i * 62, 236, 30, 30)
    s.rc(430, 176, 44, 30)
    for x in (315, 377, 439):
        s.arrow(x, 296, 270, BR)
        s.arrow(x, 236, 210, BR)
    s.ln(560, 176, 560, 316, OCH, 1.2)
    s.pg("M 556 308 L 560 316 L 564 308", OCH, sw=1.0)
    s.save("lj501a-sui-cheng-shou-zhi")

# 502 三代养老：燕（脱屦）飨（爵盈）食（饭）
def f502():
    s = S()
    for cx in (180, 380, 580):
        s.body(cx, 250, foot=330)
    s.pg("M 148 326 Q 160 312 172 326", BR, sw=1.1)
    s.pg("M 184 326 Q 196 312 208 326", BR, sw=1.1)
    s.rc(414, 282, 30, 48)
    s.ln(404, 282, 452, 282, OCH, 1.2)
    s.ln(440, 286, 452, 274, BR, 0.9)
    s.pg("M 622 288 Q 652 330 682 288", BR, sw=1.2)
    s.ln(622, 288, 682, 288, BR, 1.0)
    for i in range(3):
        s.dot(640 + i * 12, 304, 1.8, LG)
    s.save("lj502a-san-dai-yang-lao")

# 503 五十养乡：三级阶，人愈老愈小
def f503():
    s = S()
    s.rc(150, 270, 140, 60)
    s.rc(290, 230, 140, 100)
    s.rc(430, 190, 160, 140)
    s.body(220, 200, foot=270)
    s.body(360, 160, foot=230)
    s.body(510, 120, foot=190)
    s.rc(620, 186, 66, 144, OCH, sw=1.2)
    s.save("lj503a-wu-shi-yang-xiang")

# 504 八十拜命：一坐再至，食渐备
def f504():
    s = S()
    s.ring(180, 210, 8)
    s.ln(180, 218, 180, 258)
    s.ln(180, 258, 210, 282)
    s.ln(180, 258, 156, 288)
    s.ln(180, 232, 204, 248, INK, 1.0)
    s.dot(180, 288, 2.6, OCH)
    s.dot(180, 296, 2.6, OCH)
    s.body(280, 170, arm_l=(-30, 10), arm_r=(26, 8))
    s.rc(306, 214, 26, 40)
    s.ring(420, 210, 8)
    s.ln(420, 218, 420, 258)
    s.ln(420, 258, 446, 282)
    s.ln(420, 258, 398, 288)
    s.ln(420, 232, 444, 250, INK, 1.0, "3,3")
    s.save("lj504a-ba-shi-yi-zuo")

# 505 送终：棺在侧，四物待死
def f505():
    s = S()
    s.rc(300, 214, 300, 66)
    s.ln(310, 230, 690, 230, LG, 0.8)
    s.ln(310, 260, 690, 260, LG, 0.8)
    for i in range(4):
        s.rc(300 + i * 76, 296, 40, 26, OCH if i == 3 else INK)
    s.ln(110, 200, 246, 200, BR, 1.0)
    for x in (130, 190, 220, 236):
        s.ln(x, 186, x, 214, BR, 1.0)
    s.save("lj505a-song-zhong-zhi-bei")

# 506 杖于朝：四级线，尊者下就
def f506():
    s = S()
    for i, y in enumerate((176, 216, 256, 296)):
        s.ln(120, y, 600 - i * 40, y, BR, 1.0)
    s.body(200, 140, foot=176)
    s.ln(218, 152, 218, 176, OCH, 1.5)
    s.ln(218, 152, 218, 130, OCH, 1.2)
    s.rc(630, 128, 70, 48)
    s.ring(650, 150, 6, LG)
    s.ln(650, 156, 650, 176, LG, 0.9)
    s.ring(682, 150, 6, LG)
    s.ln(682, 156, 682, 176, LG, 0.9)
    s.arrow(560, 176, 292, OCH, 1.1)
    s.save("lj506a-zhang-yu-chao")

# 507 四代学：两列四屋
def f507():
    s = S()
    for i, (cx, cy) in enumerate(((250, 150), (250, 250), (520, 150), (520, 250))):
        s.rc(cx - 60, cy, 120, 46)
        s.pg(f"M {cx - 70} {cy} L {cx} {cy - 26} L {cx + 70} {cy}", BR, sw=1.1)
        s.dot(cx, cy + 24, 2.6, LG)
    s.ln(385, 120, 385, 320, LINE, 0.9, "4,4")
    s.save("lj507a-si-dai-xue")


# 508 引年：户册与免役
def f508():
    s = S()
    s.rc(120, 160, 120, 150)                           # 户册
    for i in range(4):
        s.ln(134, 184 + i * 30, 226, 184 + i * 30, LG, 0.8)
    for i in range(3):
        s.rc(320 + i * 70, 180, 50, 40)
        s.dot(345 + i * 70, 200, 3, LG)
    s.ln(470, 200, 520, 200, BR, 1.0)
    s.pg("M 512 196 L 520 200 L 512 204", BR, sw=1.0)
    s.rc(528, 172, 60, 60)
    s.ln(538, 182, 578, 222, OCH, 1.2)
    s.ln(578, 182, 538, 222, OCH, 1.2)
    s.save("lj508a-yin-nian-fu-chu")


for fn in (f499, f500, f501, f502, f503, f504, f505, f506, f507, f508):
    fn()
print("built 10 story svg")
