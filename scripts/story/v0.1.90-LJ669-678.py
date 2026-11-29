# -*- coding: utf-8 -*-
"""v0.1.90 批（LJ669-LJ678）图一·故事图"""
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

    def body(self, x, top=170, foot=330, arm_l=(-18, 20), arm_r=(20, 16)):
        self.b.append(f'<circle cx="{x}" cy="{top - 10}" r="8" fill="none" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top - 2}" x2="{x}" y2="{top + 46}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x - 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x + 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_l[0]}" y2="{top + arm_l[1]}" stroke="{INK}" stroke-width="1.0"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_r[0]}" y2="{top + arm_r[1]}" stroke="{INK}" stroke-width="1.0"/>')

    def save(self, key):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' +
               "\n".join(self.b) + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


def f669():
    s = S()
    s.t(380, 62, "以犬尝麻，先荐寝庙", 12, INK)
    for k in range(3):
        s.ln(180 + k * 26, 330, 174 + k * 26, 230, BR, 1.3)
        s.ln(174 + k * 26, 258, 196 + k * 26, 250, BR, 0.9)
    s.t(200, 356, "麻始熟", 9, BR)
    s.pg("M 268 280 L 330 280", BR, sw=1.1)
    s.pg("M 322 274 L 332 280 L 322 286", BR, sw=0.9)
    s.pg("M 400 330 L 400 220 L 520 220 L 520 330", BR, sw=1.3)
    s.ln(440, 330, 440, 250, LINE, 0.9)
    s.ln(480, 330, 480, 250, LINE, 0.9)
    s.t(460, 212, "寝庙", 10, OCH)
    s.t(460, 356, "先荐后尝", 9, BR)
    s.t(380, 384, "尝的不是食，是衣", 9, LG)
    s.save("lj669a-yi-quan-chang-ma")


def f670():
    s = S()
    s.t(380, 62, "筑城郭，穿窦窖，脩囷仓", 12, INK)
    s.pg("M 150 330 L 150 200 L 360 200 L 360 330", BR, sw=1.4)
    s.rc(190, 250, 60, 80, BR, sw=1.1)
    s.t(220, 296, "窖", 9, LG)
    s.pg("M 286 330 L 286 276 L 344 276 L 344 330", OCH, sw=1.2)
    s.t(315, 310, "窦", 9, OCH)
    s.pg("M 400 280 L 470 280", BR, sw=1.1)
    s.pg("M 462 274 L 472 280 L 462 286", BR, sw=0.9)
    s.rc(490, 240, 120, 90, BR, sw=1.2)
    s.t(550, 274, "囷仓", 10, INK)
    s.t(550, 300, "藏", 9, OCH)
    s.t(380, 384, "为民将入物当藏也", 9, LG)
    s.save("lj670a-zhu-cheng-guo")


def f671():
    s = S()
    s.t(380, 62, "趣民收敛，务畜菜，多积聚", 12, INK)
    for k in range(3):
        x = 170 + k * 46
        s.pg(f"M {x} 330 L {x} 268", BR, sw=1.2)
        s.pg(f"M {x - 9} 292 Q {x} 276 {x + 9} 292", BR, sw=0.9)
        s.pg(f"M {x - 9} 310 Q {x} 294 {x + 9} 310", BR, sw=0.9)
    s.t(215, 356, "收敛", 9, BR)
    s.pg("M 320 280 L 400 280", BR, sw=1.1)
    s.pg("M 392 274 L 402 280 L 392 286", BR, sw=0.9)
    s.pg("M 440 330 L 440 240 L 500 220 L 560 240 L 560 330", OCH, sw=1.3)
    s.t(500, 300, "仓", 10, OCH)
    s.t(380, 384, "一个始字，把秋天变成一场准备", 9, LG)
    s.save("lj671a-qu-min-shou-lian")


def f672():
    s = S()
    s.t(380, 62, "乃劝种麦，毋或失时", 12, INK)
    for k in range(3):
        s.ln(180, 268 + k * 16, 420, 268 + k * 16, BR, 0.9)
        for j in range(5):
            x = 200 + j * 46
            s.ln(x, 268 + k * 16, x, 244 + k * 16, LINE, 0.8)
    s.t(300, 356, "三垄", 9, BR)
    s.rc(480, 220, 120, 80, OCH, sw=1.2)
    s.t(540, 254, "毋或失时", 9, OCH)
    s.ln(480, 268, 600, 268, OCH, 0.9)
    s.t(540, 320, "行罪无疑", 9, BR)
    s.t(380, 384, "麦不是一种穀，是一段补丁", 9, LG)
    s.save("lj672a-quan-zhong-mai")


def f673():
    s = S()
    s.t(380, 62, "雷始收声，水始涸", 12, INK)
    s.pg("M 170 290 Q 230 274 290 290 Q 350 306 410 290", LINE, sw=1.2)
    s.pg("M 170 312 Q 230 296 290 312 Q 350 328 410 312", BR, sw=1.2)
    s.ln(170, 290, 170, 312, BR, 1.0, "3,3")
    s.ln(410, 290, 410, 312, BR, 1.0, "3,3")
    s.t(290, 356, "水", 9, BR)
    s.ring(540, 200, 30, BR, 1.2)
    s.t(540, 205, "雷", 10, INK)
    s.pg("M 540 230 Q 540 260 540 286", BR, sw=1.0, dash="3,3")
    s.t(540, 320, "入地中", 9, BR)
    s.t(380, 384, "注家不是经的辩护人，是经的校对者", 9, LG)
    s.save("lj673a-shui-shi-he")


def f674():
    s = S()
    s.t(380, 62, "日夜分，则同度量", 12, INK)
    s.ring(250, 210, 56, BR, 1.2)
    s.pg("M 194 210 A 56 56 0 0 1 306 210", LINE, sw=0.9)
    s.ln(194, 210, 306, 210, BR, 1.1)
    s.t(250, 190, "夜", 9, INK)
    s.t(250, 236, "昼", 9, LG)
    s.pg("M 316 210 L 400 210", LINE, sw=1.0, dash="4,4")
    s.pg("M 410 240 L 610 240", OCH, sw=1.4)
    for k in range(5):
        s.ln(430 + k * 40, 240, 430 + k * 40, 258, OCH, 0.9)
    s.t(510, 288, "刻", 9, BR)
    s.t(380, 384, "公平不是一个态度，是一组数字", 9, LG)
    s.save("lj674a-tong-du-liang")


def f675():
    s = S()
    s.t(380, 62, "易关市，来商旅", 12, INK)
    s.pg("M 200 330 L 200 210", BR, sw=1.3)
    s.pg("M 300 330 L 300 210", BR, sw=1.3)
    s.pg("M 186 210 L 314 210", BR, sw=1.3)
    s.pg("M 200 210 L 300 246", OCH, sw=1.1, dash="5,4")
    s.t(250, 356, "门开", 9, OCH)
    for k in range(3):
        s.ring(420 + k * 54, 260, 14, BR, 1.1)
    s.pg("M 320 260 L 396 260", BR, sw=1.1)
    s.pg("M 388 254 L 398 260 L 388 266", BR, sw=0.9)
    s.t(490, 320, "货入", 9, BR)
    s.t(380, 384, "门槛一低，货自己会来", 9, LG)
    s.save("lj675a-yi-guan-shi")


def f676():
    s = S()
    s.t(380, 62, "毋逆大数，必顺其时", 12, INK)
    s.ring(300, 200, 54, BR, 1.2)
    s.t(300, 205, "数", 12, INK)
    s.pg("M 354 200 L 470 200", LINE, sw=1.0, dash="4,4")
    s.rc(480, 176, 90, 50, BR, sw=1.1)
    s.t(525, 208, "时", 10, BR)
    s.rc(200, 280, 90, 46, OCH, sw=1.2)
    s.t(245, 310, "事", 10, OCH)
    s.pg("M 270 280 L 290 256", OCH, sw=1.0)
    s.t(380, 384, "数对了、时对了，还要看属于哪一类", 9, LG)
    s.save("lj676a-wu-ni-da-shu")


def f677():
    s = S()
    s.t(380, 62, "国乃有恐：以火讹相惊", 12, INK)
    s.body(300, 200, 330, (-16, 22), (14, 14))
    s.pg("M 316 208 Q 370 190 400 208 Q 430 226 470 214", OCH, sw=1.0, dash="4,3")
    s.t(450, 200, "讹", 12, OCH)
    for k in range(3):
        s.pg(f"M {524 + k * 26} 330 Q {531 + k * 26} 306 {524 + k * 26} 288 Q {517 + k * 26} 306 {524 + k * 26} 330", OCH, sw=1.1)
    s.t(556, 356, "火（不能为害）", 9, BR)
    s.t(380, 384, "灾的最后一站是传言", 9, LG)
    s.save("lj677a-huo-e-jing")


def f678():
    s = S()
    s.t(380, 62, "蛰虫不藏，五穀复生", 12, INK)
    s.t(420, 356, "地", 9, LG)
    for k in range(4):
        s.dot(210 + k * 40, 350, 3.2, OCH)
    s.t(290, 380, "当藏而不藏", 9, OCH)
    for k in range(3):
        s.pg(f"M {470 + k * 40} 328 L {470 + k * 40} 262", BR, sw=0.9)
        s.pg(f"M {470 + k * 40} 274 Q {470 + k * 40 - 9} 266 {470 + k * 40} 258", BR, sw=0.8)
    s.t(510, 244, "既收而复生", 9, BR)
    s.t(380, 384, "两个字，都是反时", 9, LG)
    s.save("lj678a-zhe-chong-bu-cang")


for fn in (f669, f670, f671, f672, f673, f674, f675, f676, f677, f678):
    fn()
print("story ok")
