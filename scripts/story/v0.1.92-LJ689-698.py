# -*- coding: utf-8 -*-
"""v0.1.92 批（LJ689-LJ698）图一·故事图"""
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


def f689a():
    s = S()
    s.t(380, 62, "合诸侯制，百县为来岁受朔日", 12, INK)
    # 册在中
    s.rc(320, 150, 120, 90, BR, "#EFEAE0", 1.2)
    for k in range(3):
        s.ln(338, 176 + k * 22, 422, 176 + k * 22, BR, 0.9)
    s.t(380, 140, "制与朔", 9, OCH)
    # 两牌受之
    s.rc(120, 170, 120, 60, BR, sw=1.1)
    s.t(180, 206, "诸侯", 10, INK)
    s.rc(520, 170, 120, 60, BR, sw=1.1)
    s.t(580, 206, "百县", 10, INK)
    s.arr(316, 196, 246, 200, BR, 1.0)
    s.arr(444, 196, 514, 200, BR, 1.0)
    s.t(380, 276, "互文：诸侯亦受朔，百县亦合制", 9, BR)
    s.t(380, 304, "税轻重、贡多少，以远近土宜为度", 9, BR)
    s.t(380, 356, "无有所私：用途锁、算法锁、程序锁", 9, LG)
    s.t(380, 384, "制在上，受在下", 9, LG)
    s.save("lj689a-he-zhu-hou-zhi")


def f690a():
    s = S()
    s.t(380, 62, "教于田猎，以习五戎，班马政", 12, INK)
    # 天子持兵
    s.body(220, 190, 328, arm_l=(-26, 24), arm_r=(24, 10))
    s.ln(196, 216, 196, 120, BR, 1.4)
    s.t(220, 356, "习五兵", 9, BR)
    # 合围：三面箭头
    for (x, y) in [(470, 190), (540, 230), (470, 270)]:
        s.arr(x + 40, y, x, y, BR, 1.0)
        s.dot(x + 46, y, 2.4, LG)
    s.t(540, 300, "合围", 9, BR)
    # 三齐
    s.t(620, 170, "马政三齐", 9, BR)
    s.t(620, 192, "庙：齐豪", 9, LG)
    s.t(620, 212, "戎：齐色", 9, LG)
    s.t(620, 232, "猎：齐足", 9, LG)
    s.t(380, 384, "田猎是壳，战法是实", 9, LG)
    s.save("lj690a-tian-lie-jiao-zhan")


def f691a():
    s = S()
    s.t(380, 62, "七驺咸驾，载旌旐，授车以级", 12, INK)
    # 车厢
    s.rc(220, 230, 170, 60, BR, sw=1.3)
    s.t(305, 268, "车", 10, INK)
    # 两轮
    for x in (250, 380):
        s.ring(x, 300, 28, BR, 1.2)
        for a in (0, 45, 90, 135):
            rad = math.radians(a)
            s.ln(x - 26 * math.cos(rad), 300 - 26 * math.sin(rad), x + 26 * math.cos(rad), 300 + 26 * math.sin(rad), LINE, 0.8)
    # 三旗于车后
    for k in range(3):
        x = 430 + k * 46
        s.ln(x, 250, x, 150, BR, 1.2)
        s.pg(f"M {x} 152 L {x + 30} 162 L {x} 176 Z", BR, "#EFEAE0", 1.0)
    s.t(490, 136, "九旗：杂举其二", 9, BR)
    s.t(305, 356, "授车以级：按尊卑", 9, BR)
    s.t(380, 384, "旗是一张名册：看旗，便知其人", 9, LG)
    s.save("lj691a-qi-zou-xian-jia")


def f692a():
    s = S()
    s.t(380, 62, "司徒搢扑，北面誓之", 12, INK)
    s.body(300, 180, 328, arm_l=(-20, 34), arm_r=(18, 30))
    # 腰间的扑：短棒插于带
    s.ln(290, 246, 288, 288, OCH, 1.4)
    s.t(258, 300, "搢扑于带，不用", 9, OCH, "end")
    # 众：三列小竖
    for i in range(3):
        for j in range(3):
            x = 470 + i * 56
            s.ln(x, 330, x, 288 - j * 4, BR, 1.0)
            s.dot(x, 284 - j * 4, 3, BR)
    s.t(530, 356, "众：南面听誓", 9, BR)
    s.t(380, 384, "连军法之誓，也归在「教」的名下", 9, LG)
    s.save("lj692a-si-tu-jin-pu")


def f693a():
    s = S()
    s.t(380, 62, "天子乃厉饰，执弓挟矢以猎", 12, INK)
    s.body(300, 190, 328, arm_l=(-24, 22), arm_r=(24, 26))
    # 武弁：头上一横
    s.ln(284, 172, 316, 172, OCH, 1.6)
    s.t(300, 160, "厉饰（韦弁服）", 9, OCH)
    # 弓：弧
    s.pg("M 258 256 Q 226 214 258 172", OCH, sw=1.4)
    s.ln(258, 256, 258, 172, BR, 0.9, "3 3")
    s.t(214, 264, "执弓", 9, OCH, "end")
    # 箙
    s.rc(470, 190, 56, 80, BR, sw=1.1)
    for k in range(3):
        s.ln(486 + k * 14, 206, 486 + k * 14, 248, BR, 1.2)
    s.t(498, 288, "挟矢", 9, BR)
    s.t(380, 356, "不是引满，是待发：先立其容，后见其事", 9, BR)
    s.t(380, 384, "君之亲，是最贵的一件教具", 9, LG)
    s.save("lj693a-li-shi-zhi-gong")


def f694a():
    s = S()
    s.t(380, 62, "命主祠祭禽于四方", 12, INK)
    s.pg("M 300 320 L 300 286 L 460 286 L 460 320 Z", BR, "#EFEAE0", 1.2)
    s.t(380, 313, "郊 · 祭禽", 10, OCH)
    # 四方小牌
    for (x, y, n) in [(380, 150, "北"), (170, 230, "西"), (590, 230, "东"), (380, 250, "南")]:
        s.rc(x - 26, y - 18, 52, 36, BR, sw=1.0)
        s.t(x, y + 6, n, 9, INK)
    s.t(380, 356, "以所获之禽，还祭四方：这不是献，是还账", 9, BR)
    s.t(380, 384, "各就其位，不迁神以就人", 9, LG)
    s.save("lj694a-ji-qin-si-fang")


def f695a():
    s = S()
    s.t(380, 62, "草木黄落，乃伐薪为炭", 12, INK)
    # 树：干与枝（叶已落，枝稀疏）
    s.ln(180, 330, 180, 150, BR, 1.4)
    for (y, d) in [(190, -1), (220, 1), (250, -1)]:
        s.ln(180, y, 180 + d * 40, y - 30, BR, 1.1)
    s.t(180, 140, "黄落", 9, LG)
    # 人持斧
    s.body(300, 200, 328, arm_l=(-24, 20), arm_r=(26, 14))
    s.ln(326, 214, 348, 186, BR, 1.2)
    s.rc(340, 176, 18, 12, BR, "#EFEAE0")
    # 炭窑
    s.pg("M 470 330 L 470 250 Q 520 214 570 250 L 570 330", BR, sw=1.2)
    s.t(520, 214 - 10 + 10, "为炭", 9, BR)
    s.arr(380, 270, 460, 270, BR, 1.0)
    s.t(380, 356, "「因」不是因为，是乘、是贴着", 9, BR)
    s.t(380, 384, "天先动，人后动：礼的时间感藏在「乃」字里", 9, LG)
    s.save("lj695a-fa-xin-wei-tan")


def f696a():
    s = S()
    s.t(380, 62, "蛰虫咸俯在内，皆墐其户", 12, INK)
    # 土丘之洞
    s.pg("M 130 330 Q 130 220 250 220 Q 370 220 370 330", BR, sw=1.3)
    s.pg("M 210 330 Q 210 268 250 268 Q 290 268 290 330", LG, sw=1.1)
    for k in range(3):
        s.dot(232 + k * 14, 300, 3, BR)
    s.t(250, 356, "在内：垂头向下", 9, BR)
    # 涂泥：斜线填门
    for k in range(3):
        s.ln(213, 298 + k * 12, 287, 298 + k * 12, OCH, 1.0)
    s.t(420, 250, "墐：涂塞其户", 9, OCH)
    s.t(420, 274, "辟地上杀气", 9, BR)
    s.t(560, 200, "八月坏户", 9, LG)
    s.t(560, 222, "九月墐户", 9, OCH)
    s.t(560, 244, "先限其口", 9, BR)
    s.t(560, 266, "后封其口", 9, BR)
    s.t(380, 384, "同一气，人乘之，虫避之", 9, LG)
    s.save("lj696a-zhe-chong-jin-hu")


def f697a():
    s = S()
    s.t(380, 62, "乃趣狱刑，毋留有罪", 12, INK)
    # 狱：栅栏
    for k in range(5):
        s.ln(160 + k * 30, 330, 160 + k * 30, 200, BR, 1.2)
        s.dot(160 + k * 30, 196, 2.6, BR)
    s.body(220, 226, 328, arm_l=(-14, 26), arm_r=(14, 26))
    s.t(220, 356, "有罪者即决", 9, OCH)
    # 收禄秩
    s.rc(420, 180, 120, 60, BR, "#EFEAE0", 1.1)
    s.t(480, 216, "禄秩", 10, INK)
    s.rc(560, 180, 120, 60, BR, "#EFEAE0", 1.1)
    s.t(620, 216, "供养", 10, INK)
    s.t(410, 262, "收", 9, OCH)
    s.xmark(480, 268, 8)
    s.xmark(620, 268, 8)
    s.t(520, 300, "恩所增加 · 非常之膳", 9, BR)
    s.t(380, 384, "礼不夺人之常，只收人之余", 9, LG)
    s.save("lj697a-qu-yu-xing")


def f698a():
    s = S()
    s.t(380, 62, "以犬尝稻，先荐寝庙", 12, INK)
    # 稻穗三束
    for k in range(3):
        x = 170 + k * 44
        s.ln(x, 330, x, 190, BR, 1.3)
        for j in range(4):
            s.ln(x, 200 + j * 22, x - 12, 194 + j * 22, BR, 0.9)
            s.ln(x, 200 + j * 22, x + 12, 194 + j * 22, BR, 0.9)
    s.t(214, 356, "稻始孰", 9, OCH)
    # 犬：牌
    s.rc(300, 240, 70, 46, BR, "#EFEAE0", 1.1)
    s.t(335, 270, "犬", 13, BR)
    s.t(335, 306, "秋之通牲", 9, LG)
    # 寝庙
    s.pg("M 450 330 L 450 210 L 540 166 L 630 210 L 630 330", BR, sw=1.3)
    s.ln(450, 210, 630, 210, BR, 1.0)
    s.rc(510, 250, 60, 80, BR, sw=1.0)
    s.t(540, 356, "先荐后尝", 9, OCH)
    s.arr(380, 262, 446, 262, BR, 1.0)
    s.t(380, 384, "礼的次序，常是天时的次序，不是人心的次序", 9, LG)
    s.save("lj698a-yi-quan-chang-dao")


for fn in (f689a, f690a, f691a, f692a, f693a, f694a, f695a, f696a, f697a, f698a):
    fn()
print("story done 10")
