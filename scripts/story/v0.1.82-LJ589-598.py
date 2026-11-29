# -*- coding: utf-8 -*-
"""v0.1.82 批（LJ589-LJ598）图一·故事图：内联 SVG，输出 book/story/*.html"""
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

    def arrowh(self, x1, x2, y, c=INK, w=1.0):
        sgn = 1 if x2 > x1 else -1
        self.ln(x1, y, x2, y, c, w)
        self.pg(f"M {x2 - sgn * 7} {y - 4} L {x2} {y} L {x2 - sgn * 7} {y + 4}", c, sw=1.0)

    def xmark(self, x, y, r=16, c=INK):
        self.ln(x - r, y - r, x + r, y + r, c, 1.2)
        self.ln(x + r, y - r, x - r, y + r, c, 1.2)

    def save(self, key):
        body = "\n".join(self.b)
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'
               '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
               f'<path d="M0,0 L7,3 L0,6 z" fill="{BR}"/></marker></defs>\n' + body + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


# 589 草木蚤枯，后乃大水
def f589():
    s = S()
    s.t(380, 62, "草木蚤枯　后乃大水", 12, INK)
    # 树
    s.ln(150, 330, 150, 200, BR, 1.6)
    s.ln(150, 240, 116, 214, BR, 1.0)
    s.ln(150, 250, 186, 222, BR, 1.0)
    s.ln(150, 210, 124, 190, BR, 1.0)
    for (x, y) in ((110, 208), (188, 216), (120, 184), (176, 186)):
        s.dot(x, y, 2.4, BR)
    for (x, y) in ((196, 268), (208, 292), (180, 300)):
        s.pg(f"M {x} {y} L {x + 8} {y + 6}", BR, sw=0.9)
    s.t(150, 356, "草木蚤枯 · 地", 9, LG)
    # 水
    for i, y in enumerate((262, 284, 306)):
        s.pg(f"M 420 {y} Q 455 {y - 10} 490 {y} Q 525 {y + 10} 560 {y}", BR, sw=1.0)
    # 城
    s.rc(600, 220, 110, 110, BR, sw=1.1)
    for x in (600, 632, 664, 696):
        s.rc(x, 210, 16, 12, BR, sw=0.9)
    s.ln(620, 274, 620, 330, INK, 1.0)
    s.t(655, 356, "败其城郭", 9, LG)
    s.t(380, 96, "亥气乘夏", 9, BR)
    s.save("lj589a-cao-mu-zao-ku")


# 590 蝗虫为灾
def f590():
    s = S()
    s.t(380, 62, "蝗虫为灾　暴风来格", 12, INK)
    for x in (200, 260, 320, 380, 440, 500, 560):
        s.dot(x, 150 + (x % 3) * 14, 2.6, OCH)
        s.ln(x, 120 + (x % 4) * 10, x + 6, 140, BR, 0.7, "3,3")
    s.t(380, 108, "当蛰者大出", 10, OCH)
    # 暴风
    for y in (190, 210, 228):
        s.pg(f"M 120 {y} Q 200 {y - 14} 280 {y}", INK, sw=1.1)
    s.t(200, 252, "暴风来格", 9, LG)
    # 草开花不实
    for x in (470, 530, 590, 650):
        s.ln(x, 330, x, 270, BR, 1.0)
        s.ring(x, 264, 5, BR, 0.9, )
        s.ln(x, 264, x + 6, 258, BR, 0.7)
    s.t(560, 356, "秀草不实", 9, LG)
    s.save("lj590a-huang-chong-wei-zai")


# 591 日在东井
def f591():
    s = S()
    s.t(380, 62, "日在东井　昏亢中　旦危中", 12, INK)
    s.ring(160, 190, 26, OCH, 1.4)
    s.t(160, 236, "日", 10, OCH)
    s.ln(40, 268, 720, 268, BR, 1.0)
    s.t(680, 262, "地", 9, LG)
    for (x, y) in ((330, 176), (420, 158), (510, 176), (600, 152), (260, 152)):
        s.dot(x, y, 2.6)
    s.ring(380, 186, 7, BR, 0.9)
    s.t(380, 206, "亢", 9, BR)
    s.ring(600, 182, 7, BR, 0.9)
    s.t(600, 202, "危", 9, BR)
    s.t(160, 120, "东井之次", 9, BR)
    s.t(380, 96, "日月会于鹑首，斗建午", 9, LG)
    s.t(380, 356, "昏中去日一百一十九度", 9, LG)
    s.save("lj591a-ri-zai-dong-jing")


# 592 律中蕤宾
def f592():
    s = S()
    s.t(380, 62, "律中蕤宾", 12, INK)
    s.ln(120, 250, 640, 250, BR, 1.0)
    xs = (160, 210, 260, 310, 360, 410, 460, 500)
    for i, x in enumerate(xs):
        h = 60 + i * 9
        s.rc(x, 250 - h, 22, h, BR, sw=1.0)
    s.rc(548, 250 - 130, 26, 130, OCH, sw=1.4)
    s.t(561, 106, "蕤宾", 9, OCH)
    s.t(561, 272, "六寸八十一分寸之二十六", 8, LG)
    s.t(150, 272, "应钟", 9, LG)
    s.t(380, 318, "阳谢为宾：献 · 酢 · 酬", 9, BR)
    s.save("lj592a-lu-zhong-rui-bin")


# 593 反舌无声
def f593():
    s = S()
    s.t(380, 62, "反舌无声", 12, INK)
    # 鸟
    s.pg("M 300 200 Q 330 178 366 190 Q 390 198 380 212 Q 350 228 316 218 Z", INK, sw=1.3)
    s.pg("M 296 202 L 272 196 L 292 210 Z", INK, sw=1.1)
    s.ln(380, 212, 424, 228, INK, 1.1)
    s.dot(340, 194, 1.8)
    s.t(330, 252, "反舌（百舌）", 9, BR)
    # 无声：口前空白，划线示「无」
    s.ln(266, 184, 300, 176, LINE, 1.0, "3,3")
    s.t(232, 176, "无声", 9, LG)
    # 蛙被否
    s.pg("M 600 300 Q 620 276 646 288 Q 664 300 640 312 Q 612 316 600 300 Z", BR, sw=1.0)
    s.ring(620, 286, 2.2, BR, 0.8)
    s.ring(632, 286, 2.2, BR, 0.8)
    s.xmark(624, 264, 18, OCH)
    s.t(624, 340, "虾蟆 · 非反舌", 9, LG)
    s.t(380, 356, "春始鸣，至五月稍止，其声数转", 9, LG)
    s.save("lj593a-fan-she-wu-sheng")


# 594 明堂太庙
def f594():
    s = S()
    s.t(380, 62, "天子居明堂太庙", 12, INK)
    s.rc(200, 150, 360, 180, BR, sw=1.2)
    s.ln(290, 150, 290, 330, BR, 0.9)
    s.ln(470, 150, 470, 330, BR, 0.9)
    s.ln(200, 200, 560, 200, BR, 0.9, "4,3")
    s.t(245, 236, "左个", 9, LG)
    s.t(515, 236, "右个", 9, LG)
    s.rc(352, 240, 56, 90, OCH, sw=1.2)
    s.t(380, 142, "南堂 · 当太室", 9, BR)
    s.body(380, 258, 330, (-12, 16), (12, 16))
    s.t(380, 356, "养壮佼：助长气", 9, BR)
    s.save("lj594a-ming-tang-tai-miao")


# 595 修乐待雩
def f595():
    s = S()
    s.t(380, 62, "命乐师脩鞀鞞鼓", 12, INK)
    # 鼓
    s.pg("M 130 300 Q 130 244 176 244 Q 222 244 222 300 Q 222 322 176 322 Q 130 322 130 300 Z", BR, sw=1.2)
    s.ring(176, 274, 8, LINE, 0.9)
    s.t(176, 356, "鼓", 9, LG)
    # 钟
    s.pg("M 258 232 L 300 232 L 306 306 L 252 306 Z", BR, sw=1.1)
    s.ln(258, 232, 252, 306, BR, 0.9)
    s.ln(300, 232, 306, 306, BR, 0.9)
    s.t(279, 356, "钟", 9, LG)
    # 柷（方箱）
    s.rc(340, 250, 46, 56, BR, sw=1.1)
    s.ln(363, 250, 363, 306, BR, 0.8)
    s.t(363, 356, "柷", 9, LG)
    # 人
    s.body(450, 246, 330, (-22, 12), (24, -8))
    s.ln(474, 258, 496, 250, INK, 1.0)
    s.t(450, 356, "乐师", 9, LG)
    # 雩坛三级
    for i, (y, w) in enumerate(((306, 90), (318, 130), (330, 170))):
        s.ln(620 - w // 2, y, 620 + w // 2, y, BR, 1.1)
    s.ln(535, 330, 535, 306, BR, 0.9)
    s.ln(705, 330, 705, 306, BR, 0.9)
    s.t(620, 356, "大雩之坛", 9, LG)
    s.t(380, 96, "先治其器，后雩其帝", 9, BR)
    s.save("lj595a-xiu-yue-dai-yu")


# 596 以雏尝黍
def f596():
    s = S()
    s.t(380, 62, "以雏尝黍　羞以含桃", 12, INK)
    # 庙
    s.rc(560, 180, 150, 150, BR, sw=1.2)
    s.ln(560, 180, 635, 148, BR, 1.1)
    s.ln(635, 148, 710, 180, BR, 1.1)
    s.rc(618, 264, 34, 66, BR, sw=1.0)
    s.t(635, 356, "寝庙", 9, LG)
    # 案
    s.ln(180, 300, 420, 300, BR, 1.2)
    s.ln(196, 300, 196, 330, BR, 0.9)
    s.ln(404, 300, 404, 330, BR, 0.9)
    # 碗（黍）
    s.pg("M 226 300 Q 226 276 254 276 Q 282 276 282 300 Z", BR, sw=1.1)
    s.t(254, 322, "黍", 9, LG)
    # 雏
    s.pg("M 330 292 Q 348 272 364 286 Q 372 298 352 302 Q 334 302 330 292 Z", OCH, sw=1.0)
    s.t(350, 322, "雏", 9, OCH)
    # 含桃
    for x in (386, 400):
        s.dot(x, 288, 4.0, BR)
    s.t(393, 322, "含桃", 9, LG)
    # 人捧
    s.body(110, 200, 330, (24, 4), (26, -2))
    s.ln(136, 212, 200, 238, INK, 1.0)
    s.t(110, 356, "天子", 9, LG)
    s.t(380, 356, "先荐而后食", 9, BR)
    s.save("lj596a-yi-chu-chang-shu")


# 597 毋艾蓝
def f597():
    s = S()
    s.t(380, 62, "令民毋艾蓝以染", 12, INK)
    # 蓝丛
    for x in (180, 216, 252):
        s.ln(x, 330, x - 6, 250, BR, 1.1)
        s.pg(f"M {x - 6} 250 Q {x - 26} 236 {x - 30} 258", BR, sw=1.0)
        s.pg(f"M {x - 6} 250 Q {x + 10} 236 {x + 14} 260", BR, sw=1.0)
        s.pg(f"M {x - 6} 250 Q {x - 8} 226 {x + 4} 216", BR, sw=1.0)
    s.t(216, 356, "蓝丛 · 当分移", 9, BR)
    # 人持刀
    s.body(420, 220, 330, (-26, 6), (26, 10))
    s.ln(394, 232, 340, 262, BR, 1.2)
    s.ln(340, 262, 320, 286, BR, 1.0)
    s.t(420, 356, "欲割以染", 9, LG)
    # 止
    s.ln(470, 240, 520, 240, OCH, 1.4)
    s.ln(470, 228, 470, 252, OCH, 1.4)
    s.t(496, 222, "毋", 11, OCH)
    s.t(600, 300, "此月蓝始可别", 9, LG)
    s.t(600, 324, "启灌蓝蓼，分移使稀散", 9, LG)
    s.save("lj597a-wu-ai-lan")


# 598 毋烧灰、毋暴布
def f598():
    s = S()
    s.t(380, 62, "毋烧灰　毋暴布", 12, INK)
    # 灰堆
    s.pg("M 140 330 Q 160 296 196 300 Q 228 302 236 330 Z", BR, sw=1.1)
    for (x, y) in ((172, 312), (192, 306), (208, 316), (184, 322)):
        s.dot(x, y, 1.8, LG)
    s.t(188, 356, "灰 · 火之灭者", 9, LG)
    # 人提罐欲泼
    s.body(320, 220, 330, (-24, 8), (24, 16))
    s.pg("M 344 244 Q 344 230 358 230 Q 372 230 372 244 Z", BR, sw=1.0)
    # 晒布竹竿
    s.ln(500, 190, 700, 190, BR, 1.1)
    s.ln(510, 190, 510, 330, BR, 0.9)
    s.ln(690, 190, 690, 330, BR, 0.9)
    s.rc(540, 190, 50, 110, LINE, sw=1.0, dash="4,3")
    s.rc(610, 190, 50, 92, LINE, sw=1.0, dash="4,3")
    s.t(600, 356, "暴布 · 阴功干阳", 9, LG)
    s.t(414, 236, "止", 10, OCH)
    s.t(380, 96, "不以阴功干大阳之事", 9, BR)
    s.save("lj598a-wu-shao-hui")


for fn in (f589, f590, f591, f592, f593, f594, f595, f596, f597, f598):
    fn()
print("ok")
