# -*- coding: utf-8 -*-
"""v0.1.70 批（LJ469–LJ478）图一·故事图：内联 SVG，输出 book/story/*.html"""
import os, sys

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import P, INK, OCH, BR, LG   # 只取色值，画具另用本文件自绘

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "book", "story")
LINE = "#DCD5C8"
W, H = 760, 400


class S:
    def __init__(self):
        self.b = [f'<rect x="0.5" y="0.5" width="759" height="399" fill="{P}" stroke="{BR}" stroke-width="0.8"/>']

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

    def arr(self, x1, y1, x2, y2, c=BR, w=1.1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{d} '
                      f'marker-end="url(#ah)"/>')

    def xm(self, x, y, s=5, c=OCH, w=1.3):
        self.b += [f'<line x1="{x-s}" y1="{y-s}" x2="{x+s}" y2="{y+s}" stroke="{c}" stroke-width="{w}"/>',
                   f'<line x1="{x-s}" y1="{y+s}" x2="{x+s}" y2="{y-s}" stroke="{c}" stroke-width="{w}"/>']

    def man(self, x, y, h=54, robe=True, c=INK):
        self.ring(x, y - h, 8, c, 1.2)
        self.ln(x, y - h + 8, x, y - 24, c, 1.2)
        if robe:
            self.pg(f"M{x-12},{y-24} L{x+12},{y-24} L{x+16},{y} L{x-16},{y} Z", c, "none", 1.1)
        else:
            self.ln(x, y - 24, x - 9, y, c, 1.2)
            self.ln(x, y - 24, x + 9, y, c, 1.2)
        self.ln(x, y - h + 18, x - 13, y - h + 32, c, 1.0)
        self.ln(x, y - h + 18, x + 13, y - h + 32, c, 1.0)

    def save(self, key):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">\n'
               '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
               f'<path d="M0,0 L7,3 L0,6 z" fill="{BR}"/></marker></defs>\n' + "\n".join(self.b) + "\n</svg>\n")
        os.makedirs(OUT, exist_ok=True)
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(svg)
        return key



def s479():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    # 四方之境
    s.ln(300, 120, 300, 330, LG, 0.9, "4,4")
    s.ln(336, 120, 336, 330, LG, 0.9, "4,4")
    # 着衣者与臝者
    s.man(150, 330, 54)
    s.man(470, 330, 50, robe=False)
    s.ln(452, 296, 452, 274, INK, 1.0)
    s.ln(488, 296, 488, 274, INK, 1.0)
    # 靶与决射
    s.ring(600, 250, 40, BR, 1.2)
    s.ring(600, 250, 20, BR, 1.0)
    s.dot(600, 250, 3.4, OCH)
    s.arr(500, 300, 566, 262, OCH, 1.2)
    s.save("lj479a-zhi-ji-lun-li")


def s480():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    # 祝：爵
    s.pg("M78,300 L118,300 L110,324 L86,324 Z", BR, "none", 1.1)
    s.ln(118, 306, 136, 298, BR, 1.0)
    # 史：简
    s.rc(176, 276, 44, 54, BR, "none", 1.1)
    for y in (288, 300, 312):
        s.ln(186, y, 216, y, LG, 0.9)
    # 射：弓
    s.pg("M262,272 q34,27 0,54", BR, "none", 1.2)
    s.ln(262, 272, 262, 326, LG, 0.9)
    # 御：轮
    s.ring(352, 300, 30, INK, 1.2)
    s.ring(352, 300, 8, BR, 1.0)
    for k in range(4):
        a = k * 3.14159 / 2
        import math
        s.ln(352 + math.cos(a) * 8, 300 + math.sin(a) * 8,
             352 + math.cos(a) * 30, 300 + math.sin(a) * 30, BR, 0.9)
    # 医：臼
    s.pg("M418,300 L418,326 L462,326 L462,300" , BR, "none", 1.1)
    s.ln(414, 300, 466, 300, BR, 1.1)
    s.ln(446, 262, 430, 296, OCH, 1.1)
    # 卜：龟
    s.pg("M510,300 q28,-28 56,0 q-28,26 -56,0", BR, "none", 1.1)
    s.ln(538, 282, 538, 318, LG, 0.9)
    s.ln(524, 292, 552, 306, LG, 0.9)
    # 工：矩
    s.ln(600, 326, 600, 280, BR, 1.3)
    s.ln(600, 326, 648, 326, BR, 1.3)
    s.ln(612, 292, 612, 306, LG, 0.9)
    s.save("lj480a-qi-se-mu")


def s481():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    # 一人一器
    s.man(120, 330, 54)
    s.rc(104, 286, 32, 16, BR, "none", 1.0)
    # 贰器被禁
    s.rc(196, 300, 26, 26, BR, "none", 1.0)
    s.rc(232, 300, 26, 26, BR, "none", 1.0)
    s.xm(218, 313, 6, OCH)
    # 官不移：墙
    s.ln(300, 240, 300, 330, INK, 1.3)
    s.ln(300, 240, 360, 240, INK, 1.3)
    s.rc(314, 262, 32, 20, BR, "none", 1.0)
    # 出乡：界与士
    s.ln(440, 130, 440, 330, LG, 1.0, "4,4")
    s.man(520, 330, 50)
    s.pg("M504,282 L520,262 L536,282", OCH, "none", 1.2)
    s.xm(600, 300, 7)
    s.ln(560, 300, 588, 300, LG, 0.9)
    s.save("lj481a-bu-er-bu-yi")


def s482():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    # 堂
    s.pg("M470,180 L540,120 L610,180 Z", INK, "none", 1.3)
    s.rc(486, 180, 88, 68, INK, "none", 1.1)
    # 案
    s.rc(120, 280, 240, 18, BR, "none", 1.2)
    s.ln(140, 298, 140, 330, BR, 1.1)
    s.ln(260, 298, 260, 330, BR, 1.1)
    # 刑书
    s.rc(150, 210, 60, 68, OCH, "none", 1.3)
    for y in (226, 244, 262):
        s.ln(162, y, 198, y, LG, 0.9)
    # 权（秤）
    s.ln(360, 200, 360, 300, INK, 1.2)
    s.ln(310, 210, 410, 210, INK, 1.1)
    s.pg("M300,210 L320,210 L310,240 Z", BR, "none", 1.0)
    s.pg("M400,210 L420,210 L410,240 Z", BR, "none", 1.0)
    s.dot(360, 200, 3.2, OCH)
    s.save("lj482a-zheng-xing-ming-pi")


def s483():
    s = S()
    s.ln(40, 340, 720, 340, BR)
    # 案
    s.rc(330, 268, 100, 24, BR, "none", 1.2)
    s.ln(348, 292, 348, 340, BR, 1.0)
    s.ln(412, 292, 412, 340, BR, 1.0)
    s.dot(380, 258, 3.6, OCH)
    # 群臣、群吏、万民
    s.man(110, 340, 54)
    s.pg("M94,292 L110,272 L126,292", BR, "none", 1.2)
    s.man(186, 340, 42, robe=False)
    s.man(250, 340, 34, robe=False)
    s.man(306, 340, 34, robe=False)
    s.arr(130, 300, 320, 284, BR, 1.0)
    s.arr(474, 288, 336, 288, BR, 1.0)
    s.man(540, 340, 42, robe=False)
    s.man(620, 340, 42, robe=False)
    s.save("lj483a-san-ci")


def s484():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    # 天平
    s.ln(240, 140, 240, 300, INK, 1.2)
    s.ln(150, 160, 330, 160, INK, 1.2)
    s.ln(150, 160, 150, 200, LG, 0.9)
    s.ln(330, 160, 330, 214, LG, 0.9)
    s.pg("M128,200 L172,200 L160,230 L140,230 Z", BR, "none", 1.1)
    s.pg("M308,214 L352,214 L340,244 L320,244 Z", BR, "none", 1.1)
    s.rc(140, 206, 18, 14, OCH, "none", 1.2)
    s.rc(318, 226, 34, 22, BR, "none", 1.1)
    # 赦之门
    s.ln(470, 180, 470, 330, INK, 1.3)
    s.ln(560, 180, 560, 330, INK, 1.3)
    s.ln(446, 180, 584, 180, BR, 1.6)
    s.arr(590, 250, 680, 250, BR, 1.1)
    s.save("lj484a-fu-qing-she-zhong")


def s485():
    s = S()
    s.ln(40, 340, 720, 340, BR)
    # 天
    s.pg("M240,110 q40,-24 80,0 q40,-24 80,0", LG, "none", 1.1)
    s.ring(380, 74, 20, BR, 1.2)
    s.dot(380, 74, 3.4, OCH)
    # 即：一线垂下
    s.ln(380, 96, 380, 150, BR, 1.0, "6,4")
    # 案与听者
    s.rc(300, 200, 160, 20, BR, "none", 1.2)
    s.ln(320, 220, 320, 300, BR, 1.0)
    s.ln(440, 220, 440, 300, BR, 1.0)
    s.man(380, 300, 34, robe=False)
    for k in range(3):
        s.ln(120, 300 + k * 18, 210, 300 + k * 18, LG, 0.9)
    s.save("lj485a-ji-tian-lun")


def s486():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    # 父子相对
    s.man(150, 330, 54)
    s.man(230, 330, 30, robe=False)
    s.ln(180, 262, 202, 262, OCH, 1.6)
    # 义：秤
    s.ln(420, 170, 420, 300, INK, 1.2)
    s.ln(370, 190, 470, 190, INK, 1.1)
    s.pg("M358,190 L382,190 L370,222 Z", BR, "none", 1.0)
    s.pg("M458,190 L482,190 L470,222 Z", BR, "none", 1.0)
    s.dot(420, 170, 3.0, BR)
    # 六层
    for i in range(6):
        s.ln(540, 300 - i * 20, 640, 300 - i * 20, LG, 0.9)
    s.save("lj486a-yuan-qing-quan-ping")


def s487():
    s = S()
    s.ln(40, 340, 720, 340, BR)
    # 五级
    for i in range(5):
        x = 100 + i * 110
        h = 30 * (i + 1)
        s.rc(x, 340 - h, 88, h, BR, "none", 1.2)
    s.rc(636, 152, 76, 60, OCH, "none", 1.4)
    for k in range(3):
        s.dot(656 + k * 18, 182, 3.0, BR)
    s.man(60, 340, 40, robe=False)
    s.arr(100, 300, 140, 280, BR, 1.0)
    s.save("lj487a-yu-cheng-wu-ji")


def s488():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    s.ln(380, 140, 380, 330, LG, 1.0, "4,4")
    # 左：轻而加禁
    s.rc(140, 298, 30, 30, BR, "none", 1.1)
    s.rc(148, 290, 14, 10, BR, "none", 0.9)
    s.xm(210, 300, 7, OCH)
    # 右：一成不可变
    s.rc(496, 220, 72, 110, INK, "none", 1.3)
    s.ln(514, 246, 550, 246, LG, 0.9)
    s.ln(514, 268, 550, 268, LG, 0.9)
    s.ln(520, 196, 560, 156, OCH, 1.6)
    s.ln(552, 164, 566, 178, OCH, 1.3)
    s.ln(560, 156, 572, 168, OCH, 1.1)
    s.man(640, 330, 44, robe=False)
    s.save("lj488a-qing-wu-she")


if __name__ == "__main__":
    for fn in (s479, s480, s481, s482, s483, s484, s485, s486, s487, s488):
        print(fn())
