# -*- coding: utf-8 -*-
"""v0.1.80 批（LJ569–LJ578）图一·故事图：内联 SVG，输出 book/story/*.html"""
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


# 569 寒气草木：草木缩栗，人惊
def f569():
    s = S()
    s.t(380, 62, "寒气时发，草木皆肃", 12, INK)
    for x in (140, 190, 240):
        s.pg(f"M {x} 330 L {x} 232 Q {x - 12} 210 {x - 24} 240", BR, sw=1.0)
        s.pg(f"M {x} 320 L {x + 4} 240 Q {x + 20} 216 {x + 34} 244", BR, sw=1.0)
    s.t(190, 352, "草木皆肃：枝叶缩栗", 9, LG)
    s.pg("M 60 190 L 300 190", BR, sw=0.9, dash="4,3")
    for x in (90, 140, 190, 240, 290):
        s.ln(x, 190, x, 206, BR, 0.8, "2,2")
    s.t(80, 178, "寒气", 9, LG, 'start')
    s.body(600, 190, 330, (-30, -22), (30, -22))
    s.t(600, 352, "国有大恐（水讹）", 9, LG)
    s.pg("M 560 300 Q 580 282 600 300", LINE, sw=0.9)
    s.pg("M 600 300 Q 620 282 640 300", LINE, sw=0.9)
    s.t(600, 176, "大恐", 9, LG)
    s.save("lj569a-han-qi-cao-su")


# 570 民多疾疫：三人卧，地旱
def f570():
    s = S()
    s.t(380, 62, "民多疾疫，时雨不降", 12, INK)
    for x, y in ((220, 306), (360, 306), (500, 306)):
        s.ring(x, y - 10, 7, INK, 1.0)
        s.ln(x - 6, y, x + 52, y, INK, 1.1)
    for x in (300, 420, 560):
        s.pg(f"M {x} 330 L {x + 8} 344 L {x + 16} 330", BR, sw=0.9)
    s.t(300, 352, "地燥而裂", 9, LG)
    s.t(360, 268, "疾疫", 9, LG)
    s.pg("M 520 150 Q 560 132 600 150", BR, sw=0.9, dash="3,3")
    s.pg("M 548 138 L 572 162", OCH, sw=1.0)
    s.pg("M 572 138 L 548 162", OCH, sw=1.0)
    s.t(560, 178, "时雨不降", 9, LG)
    s.save("lj570a-min-duo-ji-yi")


# 571 淫雨兵革：雨斜，戈交叉
def f571():
    s = S()
    s.t(380, 62, "淫雨蚤降，兵革并起", 12, INK)
    for i in range(9):
        x = 120 + i * 56
        s.ln(x, 140, x - 10, 216, BR, 0.9, "5,4")
    s.t(120, 128, "淫雨（三日以上为霖）", 9, LG, 'start')
    s.ln(390, 236, 480, 320, INK, 1.4)
    s.ln(480, 236, 390, 320, INK, 1.4)
    s.ln(360, 232, 420, 232, BR, 1.0)
    s.t(435, 352, "兵革", 9, LG)
    s.ln(360, 232, 360, 320, BR, 1.1)
    s.dot(360, 232, 2.6, BR)
    s.save("lj571a-yin-yu-bing-ge")


# 572 毕宿定中：三星定其位，人仰观
def f572():
    s = S()
    s.t(380, 62, "日在毕，昏翼中，旦婺女中", 12, INK)
    for x, y in ((300, 150), (330, 138), (360, 150), (316, 168), (344, 168), (330, 186)):
        s.dot(x, y, 2.6, INK)
    s.t(330, 210, "毕", 9, LG)
    s.ring(500, 168, 14, BR, 1.0)
    s.t(500, 172, "翼", 9, LG)
    s.dot(620, 140, 2.6)
    s.dot(636, 152, 2.6)
    s.t(628, 176, "婺女", 9, LG)
    s.body(200, 252, 330, (-12, 18), (48, -18))
    s.t(200, 352, "仰观", 9, LG)
    s.t(380, 292, "日躔定其位，二星定其候", 9, LG)
    s.save("lj572a-bi-su-ding-zhong")


# 573 其数七：七点成列
def f573():
    s = S()
    s.t(380, 62, "其数七：火之成数", 12, INK)
    for i in range(7):
        s.dot(300, 130 + i * 26, 3.4)
    s.t(268, 240, "七", 16, INK, 'end')
    s.rc(430, 190, 90, 60, OCH, sw=1.1)
    s.t(475, 226, "炳", 14, OCH)
    s.t(475, 268, "丙之言炳", 9, LG)
    s.t(380, 320, "生数二，成数七；经举其成", 9, LG)
    s.t(380, 352, "夏之德：长到看得见", 9, LG)
    s.save("lj573a-qi-shu-qi-sheng")


# 574 蝼蝈鸣：地二声，蚓出
def f574():
    s = S()
    s.t(380, 62, "蝼蝈鸣，蚯蚓出", 12, INK)
    s.pg("M 220 296 Q 250 280 236 258", BR, sw=1.0)
    s.pg("M 240 300 Q 274 282 256 250", BR, sw=1.0)
    s.pg("M 262 304 Q 300 284 278 242", BR, sw=1.0)
    s.dot(210, 306, 3.0, BR)
    s.t(250, 352, "蝼蝈鸣", 9, LG)
    s.pg("M 420 340 Q 440 316 460 340 Q 480 316 500 340", BR, sw=1.0)
    s.ln(420, 340, 420, 356, BR, 0.9)
    s.t(460, 372, "蚯蚓出", 9, LG)
    s.pg("M 600 330 Q 590 292 610 268 Q 628 246 622 224", BR, sw=1.1)
    s.pg("M 610 268 Q 596 258 588 274", BR, sw=0.9)
    s.dot(622, 222, 3.4, BR)
    s.t(664, 240, "王瓜生", 9, LG)
    s.ln(600, 330, 600, 300, BR, 1.0)
    s.pg("M 594 300 Q 600 288 606 300", LINE, sw=0.9)
    s.dot(600, 286, 2.4, BR)
    s.t(664, 306, "苦菜秀", 9, LG)
    s.save("lj574a-lou-guo-ming")


# 575 明堂左个：南堂东偏，朱衣赤玉
def f575():
    s = S()
    s.t(380, 62, "天子居明堂左个", 12, INK)
    s.rc(160, 180, 420, 150, BR, sw=1.1)
    s.ln(360, 180, 360, 330, BR, 0.9, "4,3")
    s.rc(360, 180, 220, 150, OCH, sw=1.3)
    s.body(470, 206, 330, (-16, 20), (16, 14))
    s.rc(454, 214, 32, 52, OCH, sw=1.0)
    s.rc(500, 232, 14, 14, BR, sw=0.9)
    s.dot(507, 239, 2.0, BR)
    s.t(280, 172, "南堂", 9, LG)
    s.t(470, 172, "左个（东偏）", 9, LG)
    s.t(470, 352, "朱衣（深）　赤玉（浅）", 9, LG)
    s.save("lj575a-ming-tang-zuo-ge")


# 576 迎夏南郊：坛上迎日
def f576():
    s = S()
    s.t(380, 62, "迎夏于南郊", 12, INK)
    s.pg("M 300 330 L 330 268 L 430 268 L 460 330", BR, sw=1.1)
    s.ring(600, 160, 18, OCH, 1.2)
    s.t(600, 164, "日", 9, OCH)
    s.body(380, 190, 268, (-24, 4), (24, 4))
    s.body(300, 200, 268, (-16, 16), (18, 10))
    s.body(460, 200, 268, (-18, 10), (16, 16))
    s.t(380, 144, "天子", 9, LG)
    s.t(380, 352, "帅三公九卿大夫：还反行赏", 9, LG)
    s.save("lj576a-ying-xia-nan-jiao")


# 577 举长大：三长并立
def f577():
    s = S()
    s.t(380, 62, "赞桀俊，遂贤良，举长大", 12, INK)
    for x, top, h in ((230, 210, "桀俊"), (380, 190, "贤良"), (530, 170, "长大")):
        s.ring(x, top - 12, 8, INK, 1.1)
        s.ln(x, top - 4, x, top + 54, INK, 1.2)
        s.ln(x, top + 54, x - 10, 330, INK, 1.2)
        s.ln(x, top + 54, x + 10, 330, INK, 1.2)
        s.ln(x, top + 14, x - 20, top + 42, INK, 1.0)
        s.ln(x, top + 14, x + 20, top + 42, INK, 1.0)
        s.t(x, 352, h, 9, LG)
    s.t(380, 120, "三者并列：才、德、貌各取其一", 9, LG)
    s.save("lj577a-ju-zhang-da")


# 578 继长增高：三株递高，四毋打叉
def f578():
    s = S()
    s.t(380, 62, "继长增高，四毋防损", 12, INK)
    for i, (x, top) in enumerate(((170, 250), (240, 220), (310, 186))):
        s.ln(x, 330, x, top, BR, 1.2)
        s.pg(f"M {x} {top + 30} Q {x - 20} {top + 14} {x - 24} {top + 6}", BR, sw=0.9)
        s.pg(f"M {x} {top + 52} Q {x + 22} {top + 34} {x + 26} {top + 24}", BR, sw=0.9)
        s.dot(x, top, 3.0, BR)
    s.t(240, 352, "继长·增高", 9, LG)
    for i, s_ in enumerate(("坏堕", "土功", "大众", "大树")):
        x = 450 + (i % 2) * 110
        y = 190 + (i // 2) * 74
        s.rc(x, y, 84, 40, BR, sw=1.0)
        s.t(x + 42, y + 24, "毋" + s_, 9, INK)
        s.pg(f"M {x + 10} {y + 8} L {x + 74} {y + 32}", OCH, sw=1.3)
        s.pg(f"M {x + 74} {y + 8} L {x + 10} {y + 32}", OCH, sw=1.3)
    s.t(600, 362, "四毋", 9, LG)
    s.save("lj578a-ji-zhang-zeng-gao")


for fn in (f569, f570, f571, f572, f573, f574, f575, f576, f577, f578):
    fn()
print("story done")
