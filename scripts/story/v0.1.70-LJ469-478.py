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


def s469():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    # 三列：六、七、八
    for i, (x, n) in enumerate(((110, 6), (150, 7), (190, 8))):
        for k in range(n):
            s.dot(x, 322 - k * 15, 3.0, OCH if i == 1 else BR)
        s.ln(x, 334, x, 306 - (n - 1) * 15, LG, 0.8)
    # 司徒之堂
    s.pg("M300,300 L350,240 L400,300 Z", INK, "none", 1.3)
    s.rc(312, 300, 76, 30, INK, "none", 1.2)
    # 耆老持杖、孤幼
    s.man(470, 330, 46)
    s.ln(488, 296, 488, 330, INK, 1.2)
    s.man(516, 330, 24, robe=False)
    # 上贤（高冠）
    s.man(588, 330, 46)
    s.pg("M572,286 L588,266 L604,286", OCH, "none", 1.3)
    # 简不肖（低首加叉）
    s.man(672, 330, 40)
    s.xm(672, 292, 6)
    return s.save("lj469a-liu-li-qi-jiao")


def s470():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    # 靶与箭
    s.ring(120, 200, 46, BR, 1.2)
    s.ring(120, 200, 30, BR, 1.0)
    s.dot(120, 200, 6, OCH)
    s.arr(60, 150, 112, 194, INK, 1.2)
    # 两级坐位
    s.rc(240, 268, 66, 26, BR, "none", 1.1)
    s.rc(240, 300, 66, 26, BR, "none", 1.1)
    s.man(272, 266, 30, robe=False)
    s.ln(292, 244, 292, 266, BR, 1.0)
    s.man(272, 298, 22, robe=False)
    # 俊士执事
    s.man(380, 330, 52)
    s.ln(398, 268, 416, 288, INK, 1.2)
    s.rc(410, 284, 16, 8, BR, "none", 1.0)
    # 观者
    s.man(470, 330, 44, robe=False)
    s.dot(486, 292, 2.2, INK)
    # 移左移右
    s.rc(548, 214, 52, 40, BR, "none", 1.1)
    s.rc(640, 214, 52, 40, BR, "none", 1.1)
    s.arr(600, 226, 634, 226, OCH, 1.1)
    s.arr(634, 244, 600, 244, OCH, 1.1)
    return s.save("lj470a-xi-she-shang-chi")


def s471():
    s = S()
    s.rc(330, 170, 100, 70, OCH, "none", 1.3)
    for x in (338, 356, 374, 392, 410):
        s.rc(x, 162, 8, 8, OCH, "none", 1.0)
    s.rc(290, 140, 180, 130, BR, "none", 1.0)
    s.rc(240, 110, 280, 190, BR, "none", 1.0, "5,4")
    s.rc(180, 80, 400, 250, BR, "none", 0.9, "2,4")
    s.xm(596, 205, 7)
    s.man(492, 210, 40, robe=False)
    s.arr(438, 205, 476, 210, BR, 1.0)
    s.man(190, 300, 40, robe=False)
    s.arr(200, 270, 250, 190, BR, 1.0, "4,3")
    s.man(600, 300, 36, robe=False)
    s.arr(540, 300, 586, 300, BR, 1.0, "4,3")
    s.dot(380, 205, 3, OCH)
    return s.save("lj471a-si-yi-er-ping")


def s472():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    for i in range(3):
        x, y = 190 + i * 90, 330 - 46 * (i + 1)
        s.rc(x, y, 76, 46, BR, "none", 1.2)
        s.ln(x, y + 46, x + 76, y + 46, BR, 1.0)
    s.man(228, 284, 40, robe=False)
    s.man(318, 238, 44)
    s.man(408, 192, 48)
    for i in range(3):
        s.ln(150, 330 - 14 * (i + 1), 186, 330 - 14 * (i + 1), OCH if i == 0 else LG, 1.1)
    s.arr(100, 260, 180, 260, BR, 1.0)
    return s.save("lj472a-san-ji-sheng-jin")


def s473():
    s = S()
    s.rc(120, 110, 130, 110, BR, "none", 1.2)
    s.rc(510, 110, 130, 110, BR, "none", 1.2)
    s.rc(120, 240, 130, 110, BR, "none", 1.2)
    s.rc(510, 240, 130, 110, BR, "none", 1.2)
    # 琴：三弦
    for dy in (0, 12, 24):
        s.ln(150, 150 + dy, 220, 150 + dy, OCH, 1.2)
    s.ln(150, 144, 150, 180, INK, 1.0)
    s.ln(220, 144, 220, 180, INK, 1.0)
    # 俎豆
    s.pg("M540,180 q20,0 20,-12 q-10,-6 -20,0", BR, "none", 1.1)
    s.ln(540, 180, 540, 200, INK, 1.1)
    s.ln(560, 180, 560, 200, INK, 1.1)
    s.ln(530, 200, 570, 200, INK, 1.1)
    # 竹简
    for x in (166, 180, 194):
        s.ln(x, 270, x, 330, BR, 1.1)
    s.ln(160, 296, 200, 296, LG, 0.9)
    # 册
    s.rc(540, 276, 44, 44, BR, "none", 1.1)
    s.ln(550, 286, 574, 286, LG, 0.9)
    s.ln(550, 298, 574, 298, LG, 0.9)
    # 互言：四虚线相交成环
    s.ln(250, 165, 510, 165, LINE, 0.9, "5,4")
    s.ln(250, 295, 510, 295, LINE, 0.9, "5,4")
    s.ln(380, 110, 380, 350, LINE, 0.9, "5,4")
    return s.save("lj473a-si-shu-hu-yan")


def s474():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    s.ln(250, 130, 250, 300, INK, 1.4)
    s.ln(510, 130, 510, 300, INK, 1.4)
    s.ln(230, 130, 530, 130, INK, 1.6)
    for x in (300, 380, 460):
        s.ln(x, 150, x, 300, LINE, 0.8)
    for x in (294, 330):
        s.man(x, 300, 40)
        s.pg(f"M{x-14},262 L{x},244 L{x+14},262", OCH, "none", 1.2)
    for x in (426, 462):
        s.man(x, 300, 40, robe=False)
    s.ln(280, 316, 480, 316, BR, 1.0, "4,3")
    return s.save("lj474a-jie-zao-yi-chi")


def s475():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    s.ln(180, 140, 180, 320, INK, 1.3)
    s.ln(300, 140, 300, 320, INK, 1.3)
    s.ln(160, 140, 320, 140, INK, 1.5)
    s.man(240, 320, 46)
    # 四重印记
    for y in (110, 164, 218, 272):
        s.rc(380, y, 44, 34, BR, "none", 1.0)
    s.ln(390, 120, 414, 120, LG, 0.9)      # 简
    s.ln(390, 130, 414, 130, LG, 0.9)
    s.ring(402, 177, 8, BR, 1.0)          # 目
    s.dot(402, 177, 2.4, INK)
    s.rc(392, 222, 20, 26, BR, "none", 1.0)  # 笏
    s.ln(404, 240, 404, 250, INK, 1.0)
    s.ln(388, 282, 416, 282, LG, 0.9)     # 琴加叉
    s.xm(410, 290, 5, OCH)
    s.arr(340, 190, 372, 190, BR, 1.0)
    # 屏于远方
    s.man(650, 320, 40, robe=False)
    s.ln(600, 320, 620, 320, BR, 1.0, "4,3")
    s.xm(632, 274, 6)
    return s.save("lj475a-jiu-nian-chu-xue")


def s476():
    s = S()
    s.ln(40, 300, 720, 300, BR)
    s.rc(90, 200, 120, 100, BR, "none", 1.2)
    s.man(150, 290, 48)
    s.rc(300, 200, 120, 100, BR, "none", 1.2)
    s.pg("M336,246 L360,214 L384,246", OCH, "none", 1.4)
    s.ln(328, 246, 392, 246, OCH, 1.2)
    s.rc(510, 200, 120, 100, BR, "none", 1.2)
    s.ln(546, 278, 594, 232, INK, 1.4)
    s.ln(584, 232, 600, 226, INK, 1.2)
    s.rc(660, 236, 60, 44, OCH, "none", 1.3)
    s.man(690, 272, 30, robe=False)
    for x in (215, 425, 635):
        s.arr(x, 250, x + 78, 250, BR, 1.0)
    s.dot(120, 216, 3, OCH)
    return s.save("lj476a-zao-shi-jin-shi")


def s477():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    for i in range(4):
        x = 150 + i * 112
        h = 30 * (i + 1)
        s.rc(x, 330 - h, 88, h, BR, "none", 1.2)
    # 论：卷
    s.rc(180, 304, 22, 24, BR, "none", 1.0)
    s.ln(186, 312, 196, 312, LG, 0.9)
    # 官：印
    s.rc(296, 288, 26, 22, OCH, "none", 1.1)
    s.ln(309, 310, 309, 324, OCH, 0.9)
    # 爵：冠
    s.pg("M400,304 L416,268 L432,304", INK, "none", 1.3)
    s.ln(392, 304, 440, 304, INK, 1.1)
    # 禄：禾
    s.ln(520, 314, 520, 244, INK, 1.2)
    for dy in (0, 14, 28, 42):
        s.ln(520, 252 + dy, 534, 244 + dy, BR, 0.9)
        s.ln(520, 252 + dy, 506, 244 + dy, BR, 0.9)
    s.arr(120, 268, 660, 268, BR, 0.9)
    return s.save("lj477a-lun-guan-jue-lu")


def s478():
    s = S()
    s.ln(40, 330, 720, 330, BR)
    s.man(120, 330, 48)
    s.pg("M108,286 L120,268 L132,286", INK, "none", 1.2)
    s.man(220, 330, 40)
    s.ln(236, 300, 236, 330, INK, 1.1)
    s.arr(150, 300, 196, 300, BR, 1.0)
    # 墓
    s.pg("M320,330 q50,-46 100,0", BR, "none", 1.2)
    s.rc(356, 258, 24, 44, INK, "none", 1.2)
    s.ln(362, 270, 374, 270, LG, 0.9)
    # 车甲
    s.ring(560, 292, 26, INK, 1.4)
    s.ring(560, 292, 8, BR, 1.0)
    for a in range(6):
        import math
        ang = a * math.pi / 3
        s.ln(560 + math.cos(ang) * 8, 292 + math.sin(ang) * 8,
             560 + math.cos(ang) * 26, 292 + math.sin(ang) * 26, BR, 0.9)
    s.rc(620, 200, 52, 44, BR, "none", 1.1)
    s.ln(632, 212, 660, 212, LG, 0.9)
    s.ln(632, 226, 660, 226, LG, 0.9)
    s.man(660, 330, 44)
    s.dot(520, 200, 3, OCH)
    return s.save("lj478a-fei-shi-shi-li")


if __name__ == "__main__":
    for fn in (s469, s470, s471, s472, s473, s474, s475, s476, s477, s478):
        print(fn())
