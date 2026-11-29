# -*- coding: utf-8 -*-
"""v0.1.97 批（LJ739-LJ748）图一·故事图"""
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

    def xmark(self, x, y, r=7, c=OCH):
        self.ln(x - r, y - r, x + r, y + r, c, 1.2)
        self.ln(x - r, y + r, x + r, y - r, c, 1.2)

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


def f739a():
    s = S()
    s.t(380, 56, "君子齐戒，处必掩身，身欲宁", 12, INK)
    s.body(330, 190, 330, arm_l=(-18, 24), arm_r=(18, 24))
    s.pg("M 300 196 Q 268 260 300 324", BR, sw=1.3)
    s.pg("M 360 196 Q 392 260 360 324", BR, sw=1.3)
    s.t(330, 356, "掩身", 9, BR)
    s.t(470, 214, "斋", 12, OCH)
    s.t(470, 240, "不贺而敬", 9, LG)
    s.t(380, 384, "天在最深处，人把身子藏起来", 9, LG)
    s.save("lj739a-jun-zi-zhai-jie")


def f740a():
    s = S()
    s.t(380, 56, "去声色，禁耆欲，安形性，事欲静", 12, INK)
    s.rc(300, 240, 180, 30, INK, sw=1.0)
    for i in range(4):
        s.ln(312 + i * 44, 246, 312 + i * 44, 264, BR, 0.9)
    s.xmark(390, 255, 26, OCH)
    s.t(390, 300, "声色", 9, LG)
    s.body(200, 200, 330, arm_l=(-20, 6), arm_r=(24, -10))
    s.t(200, 356, "君子", 9, LG)
    s.t(560, 255, "待", 12, BR)
    s.t(380, 356, "禁乐而纬书云作乐五日：郑直书「相反」", 9, LG)
    s.save("lj740a-qu-sheng-se")


def f741a():
    s = S()
    s.t(380, 56, "芸始生，荔挺出", 12, INK)
    for x in (320, 420, 520):
        s.ln(x, 330, x, 232, BR, 1.1)
        s.ln(x, 276, x - 16, 254, BR, 0.8)
        s.ln(x, 288, x + 16, 264, BR, 0.8)
        s.dot(x, 226, 3.2, OCH)
        s.pg(f"M {x-9} 210 Q {x} 196 {x+9} 210", LINE, sw=1.0, dash="3 3")
    s.t(320, 356, "芸", 9, LG)
    s.t(420, 356, "荔挺", 9, LG)
    s.t(520, 356, "皆香草", 9, LG)
    s.t(380, 384, "香是阳气之验", 9, LG)
    s.save("lj741a-yun-shi-sheng")


def f742a():
    s = S()
    s.t(380, 56, "蚯蚓结，麋角解，水泉动", 12, INK)
    s.pg("M 150 346 Q 210 316 250 346", BR, sw=1.1)
    s.t(200, 372, "蚯蚓屈结", 9, LG)
    s.pg("M 388 236 Q 380 280 372 300", BR, sw=1.1)
    s.pg("M 432 236 Q 440 280 448 300", BR, sw=1.1)
    s.t(408, 356, "麋角解", 9, LG)
    s.ring(600, 320, 10, INK, 1.0)
    s.arr(600, 314, 600, 240, OCH, 1.1)
    s.t(600, 356, "水泉动", 9, LG)
    s.t(380, 384, "气不可见，水动可见", 9, LG)
    s.save("lj742a-qiu-yin-jie")


def f743a():
    s = S()
    s.t(380, 56, "日短至，则伐木，取竹箭", 12, INK)
    s.ln(250, 330, 250, 160, INK, 1.4)
    s.ln(250, 240, 226, 220, INK, 0.9)
    s.ln(250, 270, 276, 250, INK, 0.9)
    s.ln(196, 300, 232, 330, BR, 1.2)
    s.pg("M 232 330 L 250 322 L 250 336 Z", OCH, sw=1.0)
    s.t(250, 356, "伐木", 9, LG)
    for x in (520, 546, 572):
        s.ln(x, 330, x, 176, BR, 1.1)
        s.ln(x, 232, x + 12, 224, BR, 0.8)
        s.ln(x, 272, x - 12, 264, BR, 0.8)
    s.t(546, 356, "竹箭", 9, LG)
    s.t(380, 384, "此其坚成之极时", 9, LG)
    s.save("lj743a-fa-mu-qu-zhu")


def f744a():
    s = S()
    s.t(380, 56, "可以罢官之无事，去器之无用者", 12, INK)
    for i in range(5):
        x = 180 + i * 74
        s.rc(x, 200, 46, 130, INK if i < 3 else BR, sw=1.0, dash=None if i < 3 else "4 4")
        if i >= 3:
            s.xmark(x + 23, 264, 16, OCH)
    s.t(380, 356, "官：权所建作者可罢", 9, LG)
    s.t(380, 384, "不是缺钱才减，是到了才减", 9, LG)
    s.save("lj744a-ba-guan-qu-qi")


def f745a():
    s = S()
    s.t(380, 56, "涂阙廷门闾，筑囹圄，助天地之闭藏", 12, INK)
    s.rc(300, 190, 150, 140, INK, sw=1.1)
    s.ln(300, 236, 450, 236, LINE, 0.9)
    s.ln(375, 236, 375, 330, LINE, 0.9)
    s.ln(375, 236, 375, 268, LINE, 0.9)
    s.ln(375, 292, 375, 330, LINE, 0.9)
    s.ln(356, 280, 394, 280, OCH, 3.0)
    s.t(375, 182, "涂其缝", 9, OCH)
    s.rc(540, 230, 110, 100, BR, sw=1.0)
    for i in range(4):
        s.ln(556 + i * 26, 230, 556 + i * 26, 330, BR, 0.9)
    s.t(595, 356, "囹圄", 9, LG)
    s.t(380, 384, "人不能替天闭，只能助天闭", 9, LG)
    s.save("lj745a-tu-men-lv")


def f746a():
    s = S()
    s.t(380, 56, "仲冬行夏令：其国乃旱，雷乃发声", 12, INK)
    s.pg("M 420 120 L 452 176 L 428 182 L 466 240 L 440 248 L 470 300", INK, sw=1.4)
    s.t(470, 320, "冬雷", 9, LG)
    for k in range(3):
        s.ln(180 + k * 46, 236 + k * 18, 250 + k * 46, 210 + k * 18, BR, 0.9)
    s.t(240, 300, "氛雾冥冥", 9, LG)
    s.t(380, 384, "雷不是天怒，是气错", 9, LG)
    s.save("lj746a-dong-lei")


def f747a():
    s = S()
    s.t(380, 56, "天时雨汁，瓜瓠不成，国有大兵", 12, INK)
    for k in range(5):
        s.ln(180 + k * 34, 190, 168 + k * 34, 228, BR, 0.9)
    s.t(250, 246, "雨汁：水雪杂下", 9, LG)
    s.ring(470, 296, 16, INK, 1.0)
    s.ln(470, 312, 470, 330, LINE, 0.9)
    s.t(470, 356, "瓜瓠不成", 9, LG)
    s.ln(600, 230, 600, 330, INK, 1.2)
    s.pg("M 600 230 L 632 244 L 600 258", BR, sw=1.0)
    s.t(600, 356, "大兵", 9, LG)
    s.t(380, 384, "天上有瓜瓠四星，地上有瓜瓠", 9, LG)
    s.save("lj747a-yu-zhi-gua")


def f748a():
    s = S()
    s.t(380, 56, "蝗虫为败，当蛰者出，水泉咸竭", 12, INK)
    for x in (240, 320, 400):
        s.dot(x, 296, 3.2, INK)
        s.ln(x, 330, x, 296, OCH, 1.1)
    s.t(320, 274, "当蛰者出", 9, OCH)
    for i, w in enumerate((260, 170, 90)):
        s.ln(560 - w / 2, 262 + i * 30, 560 + w / 2, 262 + i * 30, INK, 1.1)
    s.t(560, 356, "水泉咸竭", 9, LG)
    s.t(380, 384, "该睡的都醒了，水就干了", 9, LG)
    s.save("lj748a-dang-zhe-zhe-chu")


for fn in (f739a, f740a, f741a, f742a, f743a, f744a, f745a, f746a, f747a, f748a):
    fn()
print("story done 10")
