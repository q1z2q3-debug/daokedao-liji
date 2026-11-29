# -*- coding: utf-8 -*-
"""v0.1.83 批（LJ599-LJ608）图一·故事图：内联 SVG，输出 book/story/*.html"""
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


# 599 大雩于南郊
def f599():
    s = S()
    s.t(380, 62, "大雩帝，用盛乐", 12, INK)
    for i, (y, w) in enumerate(((310, 110), (322, 160), (330, 210))):
        s.ln(300 - w // 2, y, 300 + w // 2, y, BR, 1.2)
    s.ln(200, 330, 200, 310, BR, 0.9)
    s.ln(400, 330, 400, 310, BR, 0.9)
    s.body(300, 190, 310, (-16, -18), (16, -20))
    s.t(300, 356, "雩坛于南郊", 9, LG)
    for y in (140, 160):
        s.pg(f"M 420 {y} Q 500 {y - 22} 580 {y} Q 660 {y + 16} 720 {y - 6}", BR, sw=1.1)
    s.t(560, 200, "山川百源，先祭其本", 9, BR)
    s.t(300, 120, "吁嗟求雨", 9, OCH)
    s.t(380, 96, "五精之帝，配以先帝", 9, LG)
    s.t(560, 300, "盛乐：自鞀鞞至柷敔皆作", 9, LG)
    s.save("lj599a-da-yu-yu-tan")


# 600 挺重囚益其食
def f600():
    s = S()
    s.t(380, 62, "挺重囚，益其食", 12, INK)
    s.rc(200, 160, 150, 170, BR, sw=1.2)
    s.rc(258, 240, 34, 90, OCH, sw=1.1)
    for y in (200, 222, 244, 266, 288):
        s.ln(210, y, 340, y, LINE, 0.9)
    s.ring(300, 200, 7, INK, 1.1)
    s.ln(300, 208, 300, 250, INK, 1.1)
    s.ln(300, 250, 292, 292, INK, 1.0)
    s.ln(300, 250, 308, 292, INK, 1.0)
    s.t(275, 356, "重囚 · 宽其禁系", 9, LG)
    s.pg("M 430 300 Q 430 268 466 268 Q 502 268 502 300 Z", BR, sw=1.2)
    s.ln(430, 300, 502, 300, BR, 1.2)
    s.t(466, 320, "益其食", 9, OCH)
    s.ln(466, 250, 466, 264, OCH, 0.9, "4,3")
    s.t(600, 240, "不释其罪", 9, BR)
    s.t(600, 268, "只宽其苦", 9, BR)
    s.save("lj600a-ting-qiu-yi-shi")


# 601 游牝别群
def f601():
    s = S()
    s.t(380, 62, "游牝别群，则絷腾驹", 12, INK)
    s.ln(120, 200, 320, 200, BR, 1.1)
    for x in (140, 170, 200, 230):
        s.ln(x, 200, x, 150, BR, 0.9)
    for x in (150, 180, 210):
        s.pg(f"M {x - 10} 250 Q {x} 236 {x + 10} 250", BR, sw=1.0)
    s.t(220, 356, "牝群别处 · 止孕妊之欲", 9, LG)
    s.ln(450, 330, 450, 200, BR, 1.2)
    s.ln(450, 210, 520, 230, BR, 0.9, "4,3")
    s.dot(520, 232, 3.2)
    s.t(520, 200, "絷", 10, OCH)
    for x in (560, 600, 640):
        s.pg(f"M {x - 10} 300 Q {x} 286 {x + 10} 300", BR, sw=1.0)
    s.t(600, 356, "腾驹系之 · 防相蹄齧", 9, LG)
    s.t(380, 96, "班马政：养马之政教", 9, BR)
    s.save("lj601a-bie-qun-zhi-ju")


# 602 日长至
def f602():
    s = S()
    s.t(380, 62, "日长至，阴阳争，死生分", 12, INK)
    s.ring(380, 170, 34, OCH, 1.4)
    s.ln(380, 204, 380, 330, LINE, 0.9, "4,3")
    s.body(380, 246, 330, (-20, 16), (20, 16))
    s.t(430, 300, "影短", 9, LG)
    for x in (120, 160, 200, 240):
        s.ln(x, 96, x, 130, BR, 1.1)
    s.t(180, 150, "昼六十五刻", 9, BR)
    for x in (520, 560, 600, 640):
        s.ln(x, 96, x, 116, BR, 1.1)
    s.t(580, 136, "夜三十五刻", 9, BR)
    s.t(380, 356, "阴阳争：阳方盛，阴欲起", 9, BR)
    s.save("lj602a-ri-chang-zhi")


# 603 君子齐戒
def f603():
    s = S()
    s.t(380, 62, "君子齐戒，处必掩身", 12, INK)
    s.pg("M 180 150 L 320 150 L 320 330 L 180 330", BR, sw=1.1)
    for y in range(160, 330, 18):
        s.ln(180, y, 320, y, LINE, 0.8)
    s.ring(250, 196, 7, INK, 1.1)
    s.ln(250, 204, 250, 250, INK, 1.1)
    s.t(250, 356, "掩身 · 居处不显露", 9, LG)
    s.ln(480, 160, 660, 160, BR, 1.2)
    for x in (510, 560, 610):
        s.pg(f"M {x - 12} 160 L {x - 16} 214 L {x + 16} 214 L {x + 12} 160 Z", BR, sw=1.0)
    s.rc(480, 160, 180, 60, BR, sw=0.9, dash="5,4")
    s.t(570, 240, "乐悬覆之", 9, LG)
    s.t(570, 268, "止声色 · 毋或进", 9, BR)
    s.t(380, 96, "阴极欲起，故身先静", 9, BR)
    s.save("lj603a-jun-zi-zhai-jie")


# 604 薄滋味
def f604():
    s = S()
    s.t(380, 62, "薄滋味，毋致和", 12, INK)
    s.ln(200, 280, 560, 280, BR, 1.2)
    s.pg("M 250 280 Q 250 244 290 244 Q 330 244 330 280 Z", BR, sw=1.2)
    s.t(290, 300, "厚味 · 致和", 9, BR)
    s.pg("M 400 280 Q 400 256 428 256 Q 456 256 456 280 Z", LINE, sw=1.1, dash="4,3")
    s.t(428, 300, "薄味 · 不致和", 9, LG)
    s.body(520, 190, 330, (-30, 8), (24, 20))
    s.t(520, 356, "推而去之", 9, LG)
    s.t(380, 340, "节耆欲，定心气：微阴扶精，不可散", 9, BR)
    s.save("lj604a-bo-zi-wei")


# 605 百官静事
def f605():
    s = S()
    s.t(380, 62, "百官静事毋刑", 12, INK)
    s.rc(180, 160, 300, 170, BR, sw=1.2)
    s.rc(300, 250, 60, 80, BR, sw=1.0)
    s.t(330, 356, "官府 · 静事", 9, LG)
    s.pg("M 560 200 Q 560 186 600 186 Q 640 186 640 200 L 640 270 Q 600 286 560 270 Z", BR, sw=1.2)
    s.ln(546, 214, 566, 244, BR, 1.1)
    s.ln(566, 244, 580, 240, BR, 1.0)
    s.t(600, 310, "刑具入囊", 9, LG)
    s.t(600, 336, "罪罚之事，不可以闻", 9, BR)
    s.t(380, 96, "晏，安也；阴称安", 9, BR)
    s.save("lj605a-bai-guan-jing-shi")


# 606 鹿角解
def f606():
    s = S()
    s.t(380, 62, "鹿角解　蝉始鸣　半夏生　木堇荣", 12, INK)
    for (x, y) in ((200, 250), (260, 262)):
        s.ln(x, y, x - 20, y - 46, BR, 1.3)
        s.ln(x - 12, y - 24, x - 30, y - 34, BR, 1.0)
        s.ln(x - 4, y - 12, x - 22, y - 14, BR, 1.0)
    s.ln(150, 300, 320, 300, LINE, 1.0)
    s.t(200, 320, "鹿角解 · 换而非落", 9, LG)
    s.dot(420, 250, 4.2, BR)
    s.ln(420, 246, 400, 224, BR, 0.9)
    s.ln(420, 246, 440, 224, BR, 0.9)
    s.t(420, 320, "蝉始鸣", 9, LG)
    s.ln(540, 296, 540, 250, BR, 1.1)
    s.dot(540, 244, 4.0, OCH)
    s.t(540, 320, "半夏生", 9, LG)
    s.dot(650, 250, 3.6, OCH)
    for a in ((646, 236), (654, 236), (640, 252), (660, 252)):
        s.ln(650, 250, a[0], a[1], BR, 0.9)
    s.t(650, 320, "木堇荣 · 朝生暮落", 9, LG)
    s.t(380, 356, "一花只开一日，而记入月令", 9, BR)
    s.save("lj606a-lu-jiao-jie")


# 607 居高明
def f607():
    s = S()
    s.t(380, 62, "可以居高明，远眺望", 12, INK)
    for i, (y, w) in enumerate(((310, 200), (322, 260), (330, 320))):
        s.ln(400 - w // 2, y, 400 + w // 2, y, BR, 1.2)
    s.rc(340, 230, 120, 80, BR, sw=1.2)
    s.ln(330, 230, 400, 200, BR, 1.1)
    s.ln(400, 200, 470, 230, BR, 1.1)
    s.body(400, 200, 232, (-18, -14), (20, -12))
    s.t(400, 356, "台榭 · 为望而设", 9, LG)
    s.ln(560, 330, 560, 180, LINE, 1.0, "4,3")
    s.ln(560, 180, 660, 150, LINE, 1.0)
    s.t(610, 140, "目所及", 9, BR)
    s.t(200, 240, "毋用火南方", 9, OCH)
    s.xmark(200, 218, 14, OCH)
    s.t(380, 96, "阳在上，故人所处亦上", 9, BR)
    s.save("lj607a-deng-gao-yuan-wang")


# 608 雹冻伤谷
def f608():
    s = S()
    s.t(380, 62, "雹冻伤谷，道路不通", 12, INK)
    s.pg("M 260 170 Q 320 138 380 160 Q 440 180 480 156", BR, sw=1.4)
    for (x, y) in ((330, 210), (360, 240), (390, 214), (415, 246), (440, 220)):
        s.ln(x, y, x + 6, y + 12, BR, 0.9)
        s.dot(x + 7, y + 14, 2.4, OCH)
    for x in (300, 340, 380):
        s.ln(x, 300, x, 330, BR, 1.1)
        s.ln(x - 12, 300, x + 12, 286, BR, 0.9)
        s.ln(x + 12, 286, x + 4, 276, BR, 0.9)
    s.t(340, 356, "谷倒 · 天灾", 9, LG)
    s.ln(600, 330, 600, 260, BR, 1.2)
    s.ln(600, 260, 660, 330, BR, 1.0, "4,3")
    s.xmark(600, 296, 12, BR)
    s.t(620, 356, "道路不通", 9, LG)
    s.t(380, 96, "子之气乘之：阳为雨，阴胁则凝", 9, BR)
    s.save("lj608a-bao-dong-shang-gu")


for fn in (f599, f600, f601, f602, f603, f604, f605, f606, f607, f608):
    fn()
print("ok")
