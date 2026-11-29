# -*- coding: utf-8 -*-
"""v0.1.110 批（LJ869-LJ878）图一·故事图"""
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

















def f869a():
    s = S()
    s.t(380, 56, "始立学：释奠先圣先师，必以币", 12, INK)
    s.rc(230, 170, 300, 130, INK, sw=1.3)
    s.t(380, 200, "始立之学", 10)
    s.rc(300, 216, 70, 46, OCH, sw=1.0)
    s.t(335, 244, "先圣", 9)
    s.rc(390, 216, 70, 46, LINE, sw=1.0)
    s.t(425, 244, "先师", 9)
    s.ln(120, 300, 640, 300, BR, 1.0)
    s.rc(330, 274, 100, 22, OCH, sw=1.1)
    s.t(380, 290, "币·束帛", 9, OCH)
    s.t(380, 366, "立学为重，故及先圣", 9, LG)
    s.save("lj869a-shi-li-xue-bi-shi-dian")


def f870a():
    s = S()
    s.t(380, 56, "无先圣先师，则与邻国合", 12, INK)
    s.rc(150, 210, 150, 90, LINE, sw=1.0)
    s.t(225, 244, "己国·无", 9, BR)
    s.rc(460, 210, 150, 90, LINE, sw=1.0)
    s.t(535, 244, "邻国·有", 9, BR)
    s.rc(330, 236, 100, 40, OCH, sw=1.2)
    s.t(380, 262, "共奉一奠", 9, OCH)
    s.ln(300, 256, 326, 256, BR, 0.9, dash="4,3")
    s.ln(434, 256, 460, 256, BR, 0.9, dash="4,3")
    s.t(380, 316, "遥合，不必往", 9, LG)
    s.t(380, 366, "没有，不是不祭的理由", 9, LG)
    s.save("lj870a-he-ji-lin-guo")


def f871a():
    s = S()
    s.t(380, 56, "有国故则否：各自奠之", 12, INK)
    for i, (x, la) in enumerate(((200, "本国·夔"), (380, "本国·周公"), (560, "本国·孔子"))):
        s.rc(x - 70, 230, 140, 60, INK, sw=1.2)
        s.t(x, 258, la, 9)
        s.t(x, 278, "自祭", 8, LG)
    s.ln(120, 320, 640, 320, BR, 1.0)
    s.t(380, 350, "有则不借", 9, 9, BR)
    s.t(380, 366, "借为无者设，不为有者备", 9, LG)
    s.save("lj871a-you-guo-gu")


def f872a():
    s = S()
    s.t(380, 56, "凡大合乐，必遂养老", 12, INK)
    s.rc(150, 200, 200, 100, INK, sw=1.2)
    s.t(250, 228, "大合乐·春合舞", 9)
    s.t(250, 252, "秋合声", 8, LG)
    s.t(250, 276, "天子视学", 8, OCH)
    s.rc(420, 200, 190, 100, LINE, sw=1.0)
    s.t(515, 228, "养老·明日", 9, BR)
    s.ring(510, 236, 8, INK)
    s.ln(510, 244, 510, 288, INK, 1.2)
    s.ln(510, 256, 490, 276, INK, 1.0)
    s.ln(510, 256, 530, 276, INK, 1.0)
    s.arr(354, 250, 416, 250, BR, 0.9)
    s.t(380, 340, "热闹之后隔一日，人才静得下来", 9, LG)
    s.t(380, 366, "乐是聚众的由头，养老才是正事", 9, LG)
    s.save("lj872a-da-he-yue-sui-yang-lao")


def f873a():
    s = S()
    s.t(380, 56, "语于郊者，必取贤敛才", 12, INK)
    for i in range(6):
        x = 160 + i * 44
        s.ring(x, 220, 8, LG)
    s.ring(292, 220, 11, OCH)
    s.t(292, 200, "取贤", 9, OCH)
    s.rc(360, 250, 160, 70, INK, sw=1.1)
    s.t(440, 242, "敛才", 9)
    for i in range(4):
        s.ring(392 + i * 34, 268, 6, INK)
    s.arr(300, 240, 380, 262, BR, 0.9)
    s.t(380, 340, "挑出来的要用，收拢来的要有着落", 9, LG)
    s.t(380, 366, "学能荐，不能授", 9, LG)
    s.save("lj873a-qu-xian-lian-cai")


def f874a():
    s = S()
    s.t(380, 56, "以德进、以事举、以言扬", 12, INK)
    s.ln(150, 330, 620, 330, BR, 1.4)
    for i, (x, h, la, c) in enumerate(((220, 130, "德·进", OCH), (380, 95, "事·举", INK), (540, 60, "言·扬", BR))):
        s.rc(x - 46, 330 - h, 92, h, c, sw=1.2)
        s.t(x, 318 - h, la, 10, c)
    s.t(380, 366, "次序就是分量", 9, LG)
    s.save("lj874a-de-shi-yan-san-men")


def f875a():
    s = S()
    s.t(380, 56, "曲艺皆誓之，以待又语", 12, INK)
    s.rc(160, 230, 120, 60, INK, sw=1.1)
    s.t(220, 258, "曲艺·小技", 9)
    s.t(220, 278, "医卜之属", 8, LG)
    s.arr(288, 260, 340, 260, BR, 0.9)
    s.rc(350, 240, 110, 40, LINE, sw=1.0)
    s.t(405, 266, "誓·谨习", 9)
    s.arr(464, 260, 516, 260, BR, 0.9)
    s.t(560, 236, "又语·再考", 9, OCH)
    for i in range(3):
        s.ring(536 + i * 28, 286, 7, INK if i == 1 else LG)
    s.dot(564, 286, 3, OCH)
    s.t(550, 314, "三而一有", 8, LG)
    s.t(380, 366, "一善即可，不必尽善", 9, LG)
    s.save("lj875a-qu-yi-jie-shi")


def f876a():
    s = S()
    s.t(380, 56, "谓之郊人，远之；亦取爵于上尊", 12, INK)
    s.ln(120, 300, 640, 300, BR, 1.2)
    s.rc(280, 232, 90, 46, LINE, sw=1.0)
    s.t(325, 260, "俊选", 9)
    s.rc(420, 254, 90, 46, INK, sw=1.1)
    s.t(465, 282, "郊人", 9)
    s.ln(370, 255, 418, 264, BR, 0.9, dash="4,3")
    s.t(394, 246, "远", 8, 9, BR)
    s.rc(300, 160, 40, 26, OCH, sw=1.1)
    s.t(320, 178, "尊", 8, OCH)
    s.arr(465, 250, 380, 190, OCH, 0.9)
    s.t(380, 336, "名分压一头，酒席抬一杯", 9, LG)
    s.t(380, 366, "远是隔一层，不是推出去", 9, LG)
    s.save("lj876a-jiao-ren-yuan-zhi")


def f877a():
    s = S()
    s.t(380, 56, "器成衅之，用币告；然后释菜", 12, INK)
    s.rc(230, 210, 90, 80, INK, sw=1.1)
    s.t(275, 250, "礼器", 9)
    s.t(275, 196, "衅", 9, OCH)
    s.rc(350, 236, 64, 30, LINE, sw=1.0)
    s.t(382, 256, "币", 9)
    s.arr(322, 250, 346, 250, BR, 0.9)
    s.rc(430, 226, 90, 34, LINE, sw=1.0)
    s.t(475, 248, "释菜", 9, BR)
    s.arr(416, 250, 426, 246, BR, 0.9)
    s.t(380, 320, "一告器成，二告将用", 9, LG)
    s.t(380, 366, "做成了与用上了，是两件事", 9, LG)
    s.save("lj877a-xin-qi-yong-bi")


def f878a():
    s = S()
    s.t(380, 56, "乃退，傧于东序，一献，无介", 12, INK)
    s.rc(180, 190, 180, 100, INK, sw=1.2)
    s.t(270, 220, "东序·礼宾", 9)
    s.rc(240, 236, 60, 24, OCH, sw=1.0)
    s.t(270, 253, "一献", 9, OCH)
    s.rc(430, 200, 120, 46, LINE, sw=1.0)
    s.t(490, 228, "介", 9)
    s.xmark(566, 223, 12, OCH)
    s.rc(430, 262, 120, 46, LINE, sw=1.0)
    s.t(490, 290, "语", 9)
    s.xmark(566, 285, 12, OCH)
    s.t(380, 330, "减到一献，是底", 9, LG)
    s.t(380, 366, "礼到末节要杀", 9, LG)
    s.save("lj878a-bin-yu-dong-xu")


if __name__ == "__main__":
    for fn in (f869a, f870a, f871a, f872a, f873a, f874a, f875a, f876a, f877a, f878a):
        fn()
    print("done")
