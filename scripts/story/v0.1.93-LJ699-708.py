# -*- coding: utf-8 -*-
"""v0.1.93 批（LJ699-LJ708）图一·故事图"""
import os, sys, math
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
        self.ln(x + r, y - r, x - r, y + r, c, 1.2)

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


def f699a():
    s = S()
    s.t(380, 62, "季秋行夏令：国大水，冬藏殃败", 12, INK)
    # 屋两座
    for x in (150, 240):
        s.pg(f"M {x} 326 L {x} 240 L {x + 45} 206 L {x + 90} 240 L {x + 90} 326", BR, sw=1.1)
    s.ln(120, 300, 360, 300, OCH, 1.6)
    for k in range(4):
        s.pg(f"M {128 + k * 60} 310 Q {152 + k * 60} 300 {176 + k * 60} 310", LG, sw=1.0)
    s.t(240, 344, "大水", 9, OCH)
    # 囷仓，将败
    s.pg("M 450 330 L 450 250 Q 520 210 590 250 L 590 330", BR, sw=1.2)
    s.ln(450, 282, 590, 282, LINE, 1.0)
    s.t(520, 200, "冬藏", 9, BR)
    s.ln(495, 268, 495, 296, OCH, 1.0)
    s.ln(520, 262, 520, 300, OCH, 1.0)
    s.ln(545, 268, 545, 296, OCH, 1.0)
    s.t(620, 280, "殃败", 9, OCH)
    s.t(380, 384, "当季看着无事，坏在下一个月", 9, LG)
    s.save("lj699a-da-shui-yan-cang")


def f700a():
    s = S()
    s.t(380, 62, "季秋行冬令：边竟不宁，土地分裂", 12, INK)
    # 城墙
    s.ln(80, 250, 330, 250, BR, 1.6)
    s.ln(430, 250, 680, 250, BR, 1.6)
    for k in range(6):
        s.ln(84 + k * 50, 250, 84 + k * 50, 234, BR, 1.2)
    for k in range(5):
        s.ln(434 + k * 50, 250, 434 + k * 50, 234, BR, 1.2)
    # 缺口
    s.t(380, 226, "缺口", 9, OCH)
    s.arr(380, 270, 380, 300, OCH, 1.0)
    s.t(380, 320, "", 9, LG)
    # 地裂
    s.ln(470, 322, 470, 338, OCH, 1.1)
    s.ln(500, 320, 506, 338, OCH, 1.1)
    s.ln(534, 322, 530, 338, OCH, 1.1)
    s.t(500, 358, "地隆坼", 9, OCH)
    s.t(150, 300, "内：盗贼", 9, BR)
    s.t(620, 280, "外：不宁", 9, BR)
    s.t(380, 384, "阴在外，故边不宁；地冻裂，故土分裂", 9, LG)
    s.save("lj700a-bian-jing-bu-ning")


def f701a():
    s = S()
    s.t(380, 62, "季秋行春令：暖风来至，师兴不居", 12, INK)
    for k in range(3):
        s.ln(90 + k * 12, 150 + k * 22, 250 + k * 12, 128 + k * 22, BR, 1.2)
    s.t(200, 216, "暖风", 9, BR)
    # 人懈：弯腰
    s.pg("M 330 240 Q 350 214 372 236", INK, sw=1.2)
    s.pg("M 340 240 L 336 288 L 320 330", INK, sw=1.2)
    s.pg("M 340 240 L 352 288 L 372 328", INK, sw=1.2)
    s.pg("M 356 232 L 386 262", INK, sw=1.0)
    s.t(350, 356, "民气解惰", 9, OCH)
    # 兵不止：两个循环箭头
    s.arr(470, 230, 560, 230, BR, 1.1)
    s.arr(560, 230, 560, 194, BR, 0.9)
    s.arr(560, 194, 470, 194, BR, 1.1)
    s.t(520, 176, "师兴不居", 9, OCH)
    s.t(520, 258, "礼之动可止，乱之动不止", 9, BR)
    s.t(380, 384, "暖则人懈，风则兵不止：春令之害是一个「动」字", 9, LG)
    s.save("lj701a-nuan-feng-shi-xing")


def f702a():
    s = S()
    s.t(380, 62, "孟冬之月，日在尾", 12, INK)
    s.ring(120, 180, 26, OCH)
    s.t(120, 234, "日", 9, OCH)
    # 尾宿：钩形
    pts = [(430, 150), (470, 168), (492, 200), (486, 234), (458, 258)]
    for i in range(len(pts) - 1):
        s.ln(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], INK, 1.2)
    for (x, y) in pts:
        s.dot(x, y, 3.4, INK)
    s.t(500, 130, "尾宿", 10, INK)
    s.t(540, 190, "昏：危", 9, BR)
    s.t(600, 130, "旦：七星", 9, BR)
    s.arr(160, 176, 410, 156, BR, 1.0)
    s.t(380, 356, "日月会于析木之津，斗建亥", 9, BR)
    s.t(380, 384, "第四次同一句：一例行至四篇，便不再需要解释", 9, LG)
    s.save("lj702a-ri-zai-wei")


def f703a():
    s = S()
    s.t(380, 62, "其日壬癸：壬之言任，癸之言揆", 12, INK)
    s.ln(80, 250, 680, 250, BR, 1.1, "5 4")
    s.t(380, 236, "上：揆（人度于上）", 9, BR)
    s.t(380, 268, "下：任（物怀于下）", 9, OCH)
    s.ring(220, 300, 30, OCH, 1.2)
    s.t(220, 306, "任", 12, OCH)
    s.t(220, 356, "万物怀任于地下", 9, BR)
    # 尺
    s.ln(440, 180, 580, 180, BR, 1.2)
    for k in range(5):
        s.ln(440 + k * 35, 172, 440 + k * 35, 188, BR, 1.0)
    s.t(510, 162, "揆", 12, INK)
    s.t(510, 206, "揆然萌牙：揣度其将萌", 9, BR)
    s.t(380, 384, "十干之名不是符号，是话：一个说怀，一个说揣", 9, LG)
    s.save("lj703a-ren-gui-zhi-ming")


def f704a():
    s = S()
    s.t(380, 62, "其帝颛顼，其神玄冥", 12, INK)
    s.rc(260, 112, 200, 56, OCH, sw=1.3)
    s.t(360, 146, "帝：黑精之君", 11, OCH)
    s.arr(360, 176, 360, 200, BR, 1.0)
    s.rc(260, 204, 200, 56, BR, sw=1.1)
    s.t(360, 238, "神：水官之臣", 11, INK)
    # 家谱线
    s.ln(560, 140, 560, 238, BR, 1.0, "4 3")
    s.ln(530, 140, 560, 140, BR, 1.0)
    s.ln(560, 238, 530, 238, BR, 1.0)
    s.t(610, 140, "少皞（秋帝）", 9, BR, "start")
    s.t(610, 238, "脩、熙（水官）", 9, BR, "start")
    s.t(380, 300, "金生水：秋之子，为冬之官", 10, INK)
    s.t(380, 384, "帝是气的所有者，神是职的执行者", 9, LG)
    s.save("lj704a-zhuan-xu-xuan-ming")


def f705a():
    s = S()
    s.t(380, 62, "其虫介，其音羽", 12, INK)
    # 甲：半圆壳带纹
    s.pg("M 130 320 Q 130 230 220 230 Q 310 230 310 320", BR, sw=1.4)
    for k in range(3):
        s.pg(f"M {160 + k * 4} 320 Q {170 + k * 30} {244 + k * 8} {200 + k * 30} 320", LINE, sw=1.0)
    s.t(220, 356, "介：甲也，闭藏之象", 9, BR)
    # 五音递减
    data = [("宫", 81), ("商", 72), ("角", 64), ("徵", 54), ("羽", 48)]
    for i, (n, v) in enumerate(data):
        x = 400 + i * 40
        h = int(v * 1.1)
        s.ln(x, 320, x, 320 - h, BR, 1.0)
        s.t(x, 320 - h - 8, n, 9, OCH if i == 4 else BR)
    s.t(520, 356, "数少则清，清者最贱", 9, OCH)
    s.t(380, 384, "取象不取类：介取其闭，羽取其清", 9, LG)
    s.save("lj705a-jie-chong-yu-yin")


def f706a():
    s = S()
    s.t(380, 62, "律中应锺：闭而复始", 12, INK)
    # 两管相接
    s.rc(180, 150, 60, 150, BR, sw=1.2)
    s.rc(260, 160, 60, 140, BR, sw=1.2)
    s.t(210, 140, "无射（九月）", 9, BR)
    s.t(290, 150, "应锺（十月）", 9, BR)
    s.arr(240, 225, 260, 225, OCH, 1.0)
    # 闭：门
    s.pg("M 430 320 L 430 210 L 500 210 L 500 320", BR, sw=1.2)
    s.ln(465, 210, 465, 320, BR, 0.9)
    s.t(465, 196, "闭：该藏万物", 9, OCH)
    # 复：环回
    s.pg("M 540 300 Q 600 300 600 250 Q 600 200 540 200", BR, sw=1.2)
    s.arr(540, 200, 552, 196, BR, 0.9)
    s.t(575, 320, "复始", 9, OCH)
    s.t(380, 356, "杂阳阂种：冬不是死，是把生机封成种", 9, BR)
    s.t(380, 384, "外闭曰阂：不是灭，是闭", 9, LG)
    s.save("lj706a-ying-zhong-zhi-lv")


def f707a():
    s = S()
    s.t(380, 62, "其祀行，祭先肾", 12, INK)
    # 軷壤：土坛
    s.rc(330, 292, 100, 38, BR, "#EFEAE0", 1.2)
    s.t(380, 316, "軷壤", 9, BR)
    s.ln(360, 292, 360, 270, BR, 1.0)
    s.t(360, 258, "主", 9, OCH)
    # 道：两条线
    s.ln(120, 210, 640, 210, LG, 1.0, "6 4")
    s.ln(120, 228, 640, 228, LG, 1.0, "6 4")
    s.t(380, 200, "道", 9, LG)
    # 俎：肾一脾再
    s.rc(190, 250, 60, 40, BR, sw=1.0)
    s.t(220, 276, "肾一", 9, OCH)
    s.rc(520, 250, 60, 40, BR, sw=1.0)
    s.t(550, 276, "脾再", 9, BR)
    s.t(380, 356, "北面设主，奠于主南", 9, BR)
    s.t(380, 384, "季主闭，所祀主通：礼常反着配", 9, LG)
    s.save("lj707a-si-xing-ji-shen")


def f708a():
    s = S()
    s.t(380, 62, "水始冰，地始冻，虹藏不见", 12, INK)
    # 水：波纹转直线（冰）
    for k in range(3):
        s.pg(f"M 90 {300 + k * 12} Q 130 {292 + k * 12} 170 {300 + k * 12} Q 210 {308 + k * 12} 250 {300 + k * 12}", LG, sw=1.0)
    s.t(170, 356, "水始冰", 9, BR)
    # 地：裂纹
    s.ln(300, 330, 420, 330, BR, 1.4)
    s.ln(340, 324, 336, 336, OCH, 1.1)
    s.ln(368, 322, 374, 338, OCH, 1.1)
    s.ln(396, 324, 392, 336, OCH, 1.1)
    s.t(360, 356, "地始冻", 9, BR)
    # 虹：弧，被云遮
    s.pg("M 470 320 Q 530 220 590 320", OCH, sw=1.3)
    s.t(530, 356, "虹藏不见", 9, BR)
    s.t(380, 384, "虹之藏不是虹走了，是生虹的条件没有了", 9, LG)
    s.save("lj708a-shui-bing-di-dong")


for fn in (f699a, f700a, f701a, f702a, f703a, f704a, f705a, f706a, f707a, f708a):
    fn()
print("story done 10")
