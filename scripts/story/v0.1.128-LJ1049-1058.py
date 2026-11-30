# -*- coding: utf-8 -*-
"""v0.1.128 批（LJ1049-LJ1058）图一·故事图"""
import os, sys, math
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import P, INK, OCH, BR, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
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

    def body(self, x, top=170, foot=320, arm_l=(-18, 20), arm_r=(20, 16)):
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


def f1049a():
    s = S()
    s.t(380, 56, "四　者　先　备", 15, INK)
    s.t(380, 84, "天时 · 地财 · 父生 · 师教", 10, LG)
    for i, (nm, wd) in enumerate((("天时", ""), ("地财", ""), ("父生", ""), ("师教", ""))):
        x = 118 + i * 148
        s.rc(x - 46, 112, 92, 46)
        s.t(x, 141, nm, 11, INK)
    s.t(380, 184, "四者皆在君之外", 9, LG)
    s.arr(380, 196, 380, 228, BR, 1.2)
    s.rc(300, 232, 160, 44, BR, "none", 1.2)
    s.t(380, 260, "君 · 以正用之", 11, BR)
    s.t(380, 292, "不与天争时　不夺地之利", 9, LG)
    s.t(380, 314, "不生民、不代师：只摆对，不代做", 9, LG)
    s.t(380, 348, "四者不属君，用之则属君", 9, BR)
    s.save("lj1049a-si-zhe")


def f1050a():
    s = S()
    s.t(380, 56, "君　为　所　尊", 15, INK)
    s.t(380, 84, "所明 · 所养 · 所事，皆下之事上", 10, LG)
    s.ring(380, 128, 20, BR, 1.3)
    s.t(380, 134, "君", 11, BR)
    for i in range(3):
        x = 190 + i * 190
        s.arr(x, 232, x, 186, BR, 1.0)
        s.rc(x - 52, 236, 104, 42)
        s.t(x, 263, ("所明", "所养", "所事")[i], 10, INK)
    s.ln(150, 300, 610, 300, LINE, 0.9)
    s.t(380, 314, "相反的三种失：有过 · 不足 · 失位", 9, BR)
    s.t(380, 348, "位置一倒转，三失同时到场", 9, BR)
    s.save("lj1050a-jun-suo-ming")


def f1051a():
    s = S()
    s.t(380, 56, "则　君　而　自　治", 15, INK)
    s.t(380, 84, "民不须君常在，须君可法", 10, LG)
    s.ring(180, 168, 22, BR, 1.3)
    s.t(180, 174, "君", 11, BR)
    s.arr(210, 168, 320, 168, BR, 1.1)
    s.t(265, 158, "为范", 9, LG)
    s.body(370, 150, 300)
    s.t(370, 168, "民", 8, LG, 'start')
    s.rc(412, 140, 118, 34)
    s.t(471, 162, "自治 · 身", 9, INK)
    s.rc(412, 184, 118, 34)
    s.t(471, 206, "自安 · 居", 9, INK)
    s.rc(412, 228, 118, 34)
    s.t(471, 250, "自显 · 名", 9, INK)
    s.t(300, 316, "撤手之后还剩下什么，是真本事", 9, LG)
    s.t(380, 348, "礼达而分定，生死才有分量", 9, BR)
    s.save("lj1051a-ze-jun-zi-zhi")


def f1052a():
    s = S()
    s.t(380, 56, "用　长　去　短", 15, INK)
    s.t(380, 84, "三长各有所用，三短各有所害", 10, LG)
    for i, (long_, short, harm) in enumerate((("知", "诈", "害信"), ("勇", "怒", "害命"), ("仁", "贪", "害财"))):
        y = 128 + i * 62
        s.rc(120, y, 96, 44, BR, "none", 1.2)
        s.t(168, y + 29, long_, 13, BR)
        s.arr(224, y + 22, 296, y + 22, BR, 1.0)
        s.rc(300, y, 96, 44, INK, "none", 1.0, "5 4")
        s.t(348, y + 29, short, 12, INK)
        s.xmark(410, y + 22, 9, OCH)
        s.t(470, y + 28, harm, 9, OCH, 'start')
    s.t(380, 314, "短处常是长处的过界", 9, LG)
    s.t(380, 348, "不要求完人，只要求长处到位", 9, BR)
    s.save("lj1052a-qu-san")


def f1053a():
    s = S()
    s.t(380, 56, "危　难　各　死　其　所", 15, INK)
    s.t(380, 84, "君死社稷，大夫死宗庙", 10, LG)
    s.ln(110, 292, 300, 292, INK, 1.4)
    s.ln(110, 292, 110, 214, INK, 1.4)
    s.ln(300, 292, 300, 214, INK, 1.4)
    for i in range(5):
        x = 110 + i * 45
        s.ln(x, 214, x, 202, INK, 1.0)
        s.ln(x - 7, 202, x + 7, 202, INK, 0.8)
    s.ln(300, 214, 305, 214, INK, 1.0)
    s.rc(142, 240, 126, 40, LINE, "none", 0.7, "5 4")
    s.t(205, 265, "社　稷", 10, BR)
    s.t(205, 316, "君 · 义", 10, BR)
    s.rc(392, 216, 132, 76, LINE, "none", 0.8)
    s.pg("M380 216 L458 182 L536 216", INK, "none", 1.0)
    s.t(458, 252, "宗　庙", 10, INK)
    s.t(458, 316, "臣 · 正", 10, INK)
    s.t(380, 352, "死得其所，先要有所守", 9, LG)
    s.t(620, 352, "", 9, LG)
    s.save("lj1053a-si-she-ji")


def f1054a():
    s = S()
    s.t(380, 56, "天　下　一　家", 15, INK)
    s.t(380, 84, "非意之也：必知其情", 10, LG)
    s.rc(300, 118, 160, 56, BR, "none", 1.3)
    s.t(380, 150, "一　家", 12, BR)
    for (hx, hy) in ((170, 120), (590, 120), (170, 208), (590, 208), (250, 262), (510, 262)):
        s.rc(hx - 11, hy - 2, 22, 15, INK, "none", 0.8)
        s.pg(f"M{hx-15} {hy-2} L{hx} {hy-16} L{hx+15} {hy-2}", INK, "none", 0.8)
    s.arr(220, 140, 296, 140, BR, 0.9)
    s.arr(540, 140, 464, 140, BR, 0.9)
    s.t(380, 292, "知　情　辟　义　明　利　达　患", 10, INK)
    s.t(380, 316, "四知先具，然后能为之", 9, LG)
    s.t(380, 348, "知在前，能在后", 9, BR)
    s.save("lj1054a-tian-xia-yi-jia")


def f1055a():
    s = S()
    s.t(380, 56, "七　情　十　义", 15, INK)
    s.t(380, 84, "七者弗学而能　十者待人而立", 10, LG)
    for i, nm in enumerate(("喜", "怒", "哀", "惧", "爱", "恶", "欲")):
        x = 96 + i * 92
        s.ring(x, 130, 16, INK, 1.0)
        s.t(x, 135, nm, 10, INK)
    s.t(380, 172, "弗学而能：先承认它天然存在", 9, LG)
    for i, nm in enumerate(("父慈", "子孝", "兄良", "弟悌", "夫义", "妇听", "长惠", "幼顺", "君仁", "臣忠")):
        x = 84 + (i % 5) * 148
        y = 202 + (i // 5) * 44
        s.rc(x - 44, y - 26, 88, 34, LINE, "none", 0.7)
        s.t(x, y - 3, nm, 9, INK)
    s.t(380, 322, "只讲一方的伦理，是残缺的伦理", 9, LG)
    s.t(380, 348, "由亲及疏：伦理的强度随距离递减", 9, BR)
    s.save("lj1055a-qi-qing")


def f1056a():
    s = S()
    s.t(380, 56, "舍　礼　何　以", 15, INK)
    s.t(380, 84, "人藏其心，不可测度", 10, LG)
    s.ring(300, 168, 34, INK, 1.0, )
    s.pg("M282 160 Q300 146 318 160 Q318 188 300 196 Q282 188 282 160", BR, "none", 1.0)
    s.t(300, 226, "心 · 藏", 9, INK)
    s.t(400, 150, "美恶在其心", 8, LG, 'start')
    s.t(400, 168, "不见其色", 8, LG, 'start')
    for i in range(9):
        x = 470 + i * 22
        s.ln(x, 210, x, 196, INK, 0.9)
    s.ln(462, 210, 660, 210, INK, 1.2)
    s.t(560, 236, "礼 · 刻度", 9, BR)
    s.t(380, 282, "中心有动，貌必见于外", 9, LG)
    s.t(380, 312, "能给看不见的东西做刻度的，只有可重复的行为", 9, LG)
    s.t(380, 348, "饮食男女为大欲，死亡贫苦为大恶", 9, BR)
    s.save("lj1056a-she-li-he-yi")


def f1057a():
    s = S()
    s.t(380, 56, "人　之　所　成", 15, INK)
    s.t(380, 84, "两气两性：德交为气，会秀为性", 10, LG)
    for i, (nm, tag) in enumerate((("天地之德", "气"), ("阴阳之交", "气"), ("鬼神之会", "性"), ("五行之秀", "性"))):
        y = 112 + i * 46
        s.rc(230, y, 200, 38, BR if i < 2 else INK, "none", 1.0)
        s.t(330, y + 24, nm, 10, INK)
        s.t(452, y + 24, tag, 9, LG, 'start')
    s.t(380, 318, "只讲气则成物，只讲性则成空", 9, LG)
    s.t(380, 346, "人被四重来源造成", 9, BR)
    s.save("lj1057a-ren-zhi-cheng")


def f1058a():
    s = S()
    s.t(380, 56, "天　垂　地　窍", 15, INK)
    s.t(380, 84, "天秉阳垂日星　地秉阴窍山川", 10, LG)
    s.pg("M120 168 Q380 96 640 168", INK, "none", 1.2)
    s.dot(300, 132, 4, BR)
    s.dot(380, 124, 4, BR)
    s.dot(460, 130, 4, BR)
    s.t(380, 158, "日　星", 9, BR)
    s.ln(90, 250, 670, 250, INK, 1.2)
    for i in range(5):
        x = 150 + i * 130
        s.pg(f"M{x-22} 248 L{x} 214 L{x+22} 248", INK, "none", 1.0)
    s.t(380, 274, "山川窍气，出纳五行", 9, LG)
    s.ring(694, 192, 11, BR, 1.0)
    s.pg("M683 192 A11 11 0 0 1 705 192 Z", BR, "none", 0.9)
    s.t(380, 318, "气和而后月生：先和，后生", 9, BR)
    s.t(380, 346, "土无正位，分寄四时，故曰播", 9, LG)
    s.save("lj1058a-tian-bing-yang")


for fn in (f1049a, f1050a, f1051a, f1052a, f1053a, f1054a, f1055a, f1056a, f1057a, f1058a):
    fn()
print("done")
