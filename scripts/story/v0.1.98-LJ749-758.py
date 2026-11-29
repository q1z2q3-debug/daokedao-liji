# -*- coding: utf-8 -*-
"""v0.1.98 批（LJ749-LJ758）图一·故事图"""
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



def f749a():
    s = S()
    s.t(380, 56, "季冬之月，日在婺女", 12, INK)
    s.body(400, 200, 330, arm_l=(-22, 6), arm_r=(22, 6))
    s.dot(300, 112, 3.0, BR)
    s.dot(356, 148, 3.0, BR)
    s.dot(452, 104, 3.0, BR)
    s.dot(524, 132, 3.4, OCH)
    s.t(540, 140, "婺女", 9, OCH, "start")
    s.t(400, 356, "仰观", 9, BR)
    s.t(380, 384, "一年的十二个格子，走到最后一个", 9, LG)
    s.save("lj749a-ri-zai-wu-nv")


def f750a():
    s = S()
    s.t(380, 56, "律中大吕，长八寸", 12, INK)
    s.rc(366, 140, 26, 190, INK, sw=1.2)
    for i in range(1, 8):
        y = 140 + i * 21
        c = OCH if i == 7 else LINE
        s.ln(366, y, 392, y, c, 1.0)
    s.t(404, 154, "大吕", 10, OCH, "start")
    s.t(404, 174, "八寸", 9, LG, "start")
    s.t(404, 194, "蕤宾上生", 9, LG, "start")
    s.t(404, 250, "律管", 9, BR, "start")
    s.t(380, 384, "十二律到此收束，长八寸", 9, LG)
    s.save("lj750a-lv-guan-da-lv")


def f751a():
    s = S()
    s.t(380, 56, "雁北乡，鹊始巢，雉雊，鸡乳", 12, INK)
    s.pg("M 150 230 L 180 190 L 210 230", BR, sw=1.2)
    s.t(180, 254, "雁", 9, BR)
    s.t(180, 270, "北乡", 9, LG)
    for i, y in enumerate((272, 284, 296)):
        s.pg("M %d %d Q %d %d %d %d" % (296, y, 320, y - 10, 344, y), BR, sw=1.0)
    s.t(320, 320, "鹊", 9, BR)
    s.t(320, 336, "始巢", 9, LG)
    s.dot(470, 234, 3.0, INK)
    s.ln(486, 232, 498, 232, LINE, 1.0)
    s.ln(486, 240, 504, 240, LINE, 1.0)
    s.ln(486, 248, 498, 248, LINE, 1.0)
    s.t(470, 258, "雉", 9, BR)
    s.t(470, 274, "雊", 9, LG)
    s.pg("M 580 306 Q 610 250 640 306", BR, sw=1.2)
    s.dot(602, 322, 2.8, INK)
    s.dot(622, 322, 2.8, INK)
    s.t(610, 322, "鸡", 9, BR)
    s.t(610, 338, "乳", 9, LG)
    s.t(380, 384, "冬之末，四候全是动", 9, LG)
    s.save("lj751a-si-hou-jie-dong")


def f752a():
    s = S()
    s.t(380, 56, "天子居玄堂右个", 12, INK)
    s.rc(140, 180, 480, 150, INK, sw=1.2)
    s.ln(300, 180, 300, 330, INK, 0.9)
    s.ln(460, 180, 460, 330, INK, 0.9)
    s.rc(460, 180, 160, 150, OCH, sw=1.2)
    s.t(220, 168, "左个·西偏", 9, BR)
    s.t(380, 168, "大室", 9, BR)
    s.t(540, 168, "右个·东偏", 9, OCH)
    s.body(540, 212, 330, arm_l=(-14, 18), arm_r=(14, 18))
    s.t(380, 384, "一季三月，在一间屋里挪三格", 9, LG)
    s.save("lj752a-yi-jian-wu-san-shi")


def f753a():
    s = S()
    s.t(380, 56, "命有司大难，旁磔，出土牛", 12, INK)
    s.rc(470, 200, 96, 130, INK, sw=1.2)
    s.ln(470, 200, 470, 330, INK, 1.2)
    s.t(518, 194, "门", 9, BR)
    s.rc(358, 286, 48, 44, OCH, sw=1.2)
    s.t(382, 276, "土牛", 9, OCH)
    s.body(300, 210, 330, arm_l=(-16, 16), arm_r=(20, 10))
    s.t(300, 356, "送", 9, BR)
    s.t(590, 300, "寒气出", 9, LG, "start")
    s.t(380, 384, "礼把寒气送到门外，不斩尽", 9, LG)
    s.save("lj753a-tu-niu-song-han")


def f754a():
    s = S()
    s.t(380, 56, "征鸟厉疾", 12, INK)
    s.pg("M 372 210 L 400 176 L 430 210", INK, sw=1.2)
    s.dot(400, 214, 3.2, INK)
    s.t(410, 236, "鹰", 9, BR, "start")
    s.t(410, 252, "厉疾", 9, LG, "start")
    s.ln(392, 222, 330, 296, LINE, 1.0, "4 3")
    s.dot(320, 306, 2.6, BR)
    s.t(320, 322, "雀", 9, LG)
    s.t(560, 196, "杀气当极", 9, LG)
    s.t(380, 384, "杀气到顶，鹰是最猛的那一下", 9, LG)
    s.save("lj754a-ying-li-ji")


def f755a():
    s = S()
    s.t(380, 56, "乃毕山川之祀", 12, INK)
    s.pg("M 130 330 L 180 210 L 230 330", BR, sw=1.2)
    s.pg("M 252 330 L 296 228 L 340 330", BR, sw=1.0)
    s.t(180, 352, "山", 9, BR)
    for i, y in enumerate((272, 292, 312)):
        s.pg("M 470 %d Q 500 %d 528 %d Q 556 %d 584 %d" % (y, y - 8, y, y + 8, y), BR, sw=1.0)
    s.t(528, 352, "川", 9, BR)
    s.rc(374, 280, 72, 20, OCH, sw=1.2)
    s.dot(410, 268, 3.4, OCH)
    s.t(410, 320, "祀", 9, OCH)
    s.t(380, 384, "四时之功成于冬，至此合上一年的账", 9, LG)
    s.save("lj755a-shan-chuan-zhi-si")


def f756a():
    s = S()
    s.t(380, 56, "命渔师始渔，天子亲往", 12, INK)
    s.ln(320, 170, 480, 170, INK, 1.4)
    s.t(400, 162, "网", 9, BR, "end")
    s.rc(330, 180, 140, 120, BR, sw=1.0)
    for i in range(1, 4):
        s.ln(330 + i * 35, 180, 330 + i * 35, 300, BR, 0.8)
        s.ln(330, 180 + i * 30, 470, 180 + i * 30, BR, 0.8)
    s.pg("M 196 316 Q 226 298 256 316", BR, sw=1.1)
    s.ln(256, 316, 274, 304, BR, 1.0)
    s.ln(256, 316, 274, 328, BR, 1.0)
    s.t(226, 348, "鱼", 9, LG)
    s.t(380, 384, "一年最好的那一口，先荐寝庙", 9, LG)
    s.save("lj756a-shi-yu-qin-wang")


def f757a():
    s = S()
    s.t(380, 56, "冰方盛，水泽腹坚，命取冰", 12, INK)
    s.rc(180, 230, 360, 100, BR, sw=1.1)
    for x in (250, 380, 510):
        s.ln(x, 250, x + 26, 288, BR, 1.0)
    s.t(360, 244, "水泽", 9, BR)
    s.rc(560, 296, 40, 32, OCH, sw=1.2)
    s.rc(620, 296, 40, 32, BR, sw=1.0)
    s.t(610, 286, "已取之冰", 9, OCH)
    s.t(380, 384, "冰厚到心里，才取", 9, LG)
    s.save("lj757a-zao-bing")


def f758a():
    s = S()
    s.t(380, 56, "冰以入，令告民出五种", 12, INK)
    s.rc(240, 210, 90, 120, INK, sw=1.1)
    s.rc(258, 232, 24, 24, LINE, BR, sw=0.9)
    s.rc(296, 232, 24, 24, LINE, BR, sw=0.9)
    s.t(285, 340, "冰窖", 9, BR)
    s.rc(470, 300, 42, 34, OCH, sw=1.2)
    s.t(491, 292, "种", 9, OCH)
    s.arr(340, 296, 458, 316, BR, 1.0)
    s.body(600, 200, 330, arm_l=(-16, 20), arm_r=(16, 20))
    s.ln(660, 236, 660, 330, BR, 1.1)
    s.ln(646, 330, 674, 330, BR, 1.0)
    s.t(660, 352, "耒耜", 9, BR)
    s.t(380, 384, "冰一入，种就出：岁末不是收，是转", 9, LG)
    s.save("lj758a-bing-ru-zhong-chu")


for fn in (f749a, f750a, f751a, f752a, f753a, f754a, f755a, f756a, f757a, f758a):
    fn()
print("story done 10")
