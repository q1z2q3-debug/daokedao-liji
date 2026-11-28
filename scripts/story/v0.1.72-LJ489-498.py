# -*- coding: utf-8 -*-
"""v0.1.72 批（LJ489–LJ498）图一·故事图：内联 SVG，输出 book/story/*.html"""
import os, sys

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

    def ring(self, x, y, r=9, c=INK, sw=1.1):
        self.b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{sw}"/>')

    def body(self, x, top=170, foot=330, arm_l=(-18, 20), arm_r=(20, 16), dash=None):
        """圆首直身两腿两臂定式"""
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<circle cx="{x}" cy="{top - 10}" r="8" fill="none" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top - 2}" x2="{x}" y2="{top + 46}" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x - 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x + 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_l[0]}" y2="{top + arm_l[1]}" stroke="{INK}" stroke-width="1.0"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_r[0]}" y2="{top + arm_r[1]}" stroke="{INK}" stroke-width="1.0"{d}/>')

    def save(self, key):
        body = "\n".join(self.b)
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'
               '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
               f'<path d="M0,0 L7,3 L0,6 z" fill="{BR}"/></marker></defs>\n' + body + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


# 489 析言破律：吏持刀剖一卷，卷分两读
def f489():
    s = S()
    s.body(180, 150)
    s.ln(205, 166, 250, 140, OCH, 1.6)          # 刀
    s.ln(250, 140, 262, 150, OCH, 1.2)
    s.rc(300, 196, 130, 38)
    s.ln(300, 215, 430, 215, LG, 0.9)
    s.ln(365, 190, 365, 240, OCH, 1.3, "3,3")    # 析
    s.pg("M 440 215 Q 470 190 486 170", BR, sw=1.2)
    s.pg("M 440 215 Q 470 240 486 262", BR, sw=1.2)
    s.dot(486, 170, 3, BR)
    s.dot(486, 262, 3, BR)
    s.save("lj489a-xi-yan-po-lv")


# 490 淫声异服奇技奇器：乐人吹管、异服宽袖、机枢
def f490():
    s = S()
    s.body(190, 160, arm_l=(-16, 22), arm_r=(26, 6))
    s.ln(216, 166, 268, 156, OCH, 1.5)           # 管
    for r in (26, 40, 54):
        s.pg(f"M 272 156 m -{r} -{r//2} a {r} {r} 0 0 1 0 {r}", LG, sw=0.9)
    # 异服者：宽袖三角
    s.body(400, 160, arm_l=(-40, 8), arm_r=(40, 8))
    s.pg("M 392 176 L 352 196 L 360 238 Z", BR, sw=1.1)
    s.pg("M 408 176 L 448 196 L 440 238 Z", BR, sw=1.1)
    s.ln(400, 208, 400, 300, OCH, 1.2)
    # 奇器：齿轮
    s.ring(580, 232, 30)
    for k in range(0, 360, 45):
        import math
        x1 = 580 + 30 * math.cos(math.radians(k)); y1 = 232 + 30 * math.sin(math.radians(k))
        x2 = 580 + 40 * math.cos(math.radians(k)); y2 = 232 + 40 * math.sin(math.radians(k))
        s.ln(x1, y1, x2, y2, BR, 1.0)
    s.ring(580, 232, 7, OCH)
    s.save("lj490a-yin-sheng-yi-fu")


# 491 四状一人：一人对四牌
def f491():
    s = S()
    s.body(190, 168)
    for i, x in enumerate((320, 400, 480, 560)):
        s.rc(x, 176, 58, 96)
        s.ln(x + 8, 176, x + 50, 176, OCH, 1.2)
    s.ln(336, 212, 336, 242, INK, 1.3)                                        # 坚
    s.ln(408, 226, 446, 214, INK, 1.0); s.ln(408, 232, 446, 244, INK, 1.0)   # 辩
    for dx in range(4):                                                       # 博
        for dy in range(3):
            s.dot(486 + dx * 12, 214 + dy * 14, 2.4)
    s.ln(568, 226, 626, 226, INK, 1.0); s.ln(568, 238, 616, 238, INK, 0.9)     # 泽
    s.dot(196, 196, 2.6, OCH)                                                 # 口
    s.save("lj491a-si-zhuang-yi-ren")


# 492 假于鬼神：案上三物，虚影，线牵众
def f492():
    s = S()
    s.rc(250, 214, 210, 46)
    s.ln(250, 238, 460, 238, LINE, 0.9)
    s.ring(300, 196, 14, LG, 0.8)                     # 鬼神虚位
    s.ring(355, 196, 12)                              # 日
    s.dot(355, 196, 2.4)
    s.pg("M 400 184 L 420 196 L 404 212 L 384 200 Z", LG, sw=0.9)   # 龟甲
    for x in (290, 360, 440):
        s.body(x, 120, 200, arm_l=(-10, 14), arm_r=(10, 14), dash="3,3")
    s.ln(460, 214, 560, 250, OCH, 1.4)                # 一假牵众
    s.dot(560, 254, 3, INK); s.dot(590, 262, 3, INK); s.dot(620, 268, 3, INK)
    s.ln(548, 292, 640, 292, BR, 1.0)
    s.save("lj492a-jia-yu-gui-shen")


# 493 四诛不听：四牌穿过空席直落于刑
def f493():
    s = S()
    for x in (232, 322, 412, 502):
        s.rc(x, 104, 56, 44)
        s.ln(x + 6, 126, x + 50, 126, OCH, 1.0)
    s.rc(300, 206, 180, 34, LG, dash="4,4")           # 听席虚置
    for x in (260, 350, 440, 530):
        s.ln(x, 152, x, 196, BR, 1.0)
        s.ln(x, 246, x, 268, BR, 1.0)
        s.pg(f"M {x-5} 262 L {x} 274 L {x+5} 262", BR, sw=1.0)
    s.ln(236, 306, 556, 306, BR, 1.2)
    s.ln(396, 292, 396, 306, OCH, 1.6); s.ln(378, 312, 414, 312, OCH, 1.3)
    s.save("lj493a-si-zhu-bu-ting")


# 494 执禁齐众：门内众人齐于一线，一人越线
def f494():
    s = S()
    s.ln(300, 130, 300, 330, BR, 1.2); s.ln(470, 130, 470, 330, BR, 1.2)
    s.ln(288, 130, 482, 130, BR, 1.2)
    s.body(230, 170, arm_l=(-14, 10), arm_r=(18, -34))
    s.ln(248, 124, 248, 160, BR, 1.1)                        # 旗杆
    s.pg("M 248 126 L 276 138 L 248 152 Z", OCH, sw=1.2)     # 旗
    for x in (330, 370, 410, 450):
        s.body(x, 214, arm_l=(-8, 12), arm_r=(8, 12))
    s.ln(306, 306, 464, 306, BR, 1.1)
    s.body(520, 250, arm_l=(-8, 12), arm_r=(8, 12))
    s.ln(508, 306, 534, 306, LINE, 1.2)                      # 越线处断开
    s.dot(520, 292, 2.6, OCH)
    s.save("lj494a-zhi-jin-qi-zhong")


# 495 五物不入市：市门外五物列地
def f495():
    s = S()
    s.ln(540, 130, 540, 330, OCH, 1.3); s.ln(660, 130, 660, 330, OCH, 1.3)
    s.ln(528, 130, 672, 130, BR, 1.2)
    for i, x in enumerate((150, 235, 320, 405, 490)):
        s.rc(x, 286, 48, 34)
        if i == 0:
            s.rc(x + 13, 294, 20, 18, BR, sw=0.9); s.ln(x + 13, 303, x + 33, 303, BR, 0.9)
        elif i == 1:
            s.pg(f"M {x+10} 300 L {x+24} 288 L {x+38} 300", BR, sw=0.9)
        elif i == 2:
            s.pg(f"M {x+10} 292 Q {x+24} 316 {x+38} 292", BR, sw=0.9)
        elif i == 3:
            s.ln(x + 12, 300, x + 36, 300, BR, 1.0); s.dot(x + 16, 306, 2, BR); s.dot(x + 32, 306, 2, BR)
        else:
            s.ln(x + 14, 296, x + 34, 310, BR, 1.0); s.ln(x + 34, 296, x + 14, 310, BR, 1.0)
    s.save("lj495a-wu-wu-bu-yu")


# 496 度量正市：一尺度物，不合度者拒于门外
def f496():
    s = S()
    s.ln(160, 250, 620, 250, OCH, 1.4)
    for k in range(12):
        x = 160 + k * 42
        s.ln(x, 244, x, 258, BR, 0.9)
    s.rc(150, 272, 54, 34)
    s.ring(250, 288, 18)
    s.pg("M 320 276 Q 344 316 368 276", BR, sw=1.0)
    s.ln(392, 280, 424, 300, INK, 1.1)                 # 逾度者引出
    s.ln(540, 130, 540, 330, BR, 1.2); s.ln(650, 130, 650, 330, BR, 1.2)
    s.ln(528, 130, 662, 130, BR, 1.2)
    s.body(110, 170, arm_l=(-12, 18), arm_r=(16, 4))
    s.save("lj496a-du-liang-zheng-shi")


# 497 锦文珠玉：肆内陈列，帷幕遮，一人背向
def f497():
    s = S()
    s.rc(300, 180, 110, 100)
    for i in range(1, 3):
        s.ln(300 + i * 37, 180, 300 + i * 37, 280, LINE, 0.9)
        s.ln(300, 180 + i * 33, 410, 180 + i * 33, LINE, 0.9)
    for x, y in ((470, 210), (492, 232), (470, 254)):
        s.dot(x, y, 4, BR)
    s.pg("M 470 292 L 510 292 Q 520 316 500 320 Q 480 324 470 306 Z", BR, sw=0.9)
    s.pg("M 560 150 Q 566 230 552 320 Q 590 240 588 150 Z", OCH, sw=1.1)   # 帷幕
    s.body(196, 168, arm_l=(-16, 18), arm_r=(-8, 26))
    s.dot(188, 196, 2.4, OCH)
    s.save("lj497a-jin-wen-zhu-yu")


# 498 五谷不时：田禾未熟，人持镰未割
def f498():
    s = S()
    for x in (200, 280, 360, 440):
        s.ln(x, 330, x, 236, BR, 1.0)
        for k in range(3):
            s.pg(f"M {x} {244 + k*12} Q {x-14} {232 + k*12} {x-18} {220 + k*12}", LG, sw=0.9)
            s.pg(f"M {x} {244 + k*12} Q {x+14} {232 + k*12} {x+18} {220 + k*12}", LG, sw=0.9)
    s.body(600, 190, arm_l=(-20, 16), arm_r=(10, -34))
    s.pg("M 610 158 Q 638 140 650 152", OCH, sw=1.5)     # 镰
    s.ln(610, 156, 600, 172, BR, 1.0)
    s.ln(630, 250, 700, 250, BR, 0.9); s.ln(630, 250, 630, 330, BR, 0.9)
    s.ln(700, 250, 700, 330, BR, 0.9)
    s.save("lj498a-wu-gu-bu-shi")


for fn in (f489, f490, f491, f492, f493, f494, f495, f496, f497, f498):
    fn()
print("built 10 story svg")
