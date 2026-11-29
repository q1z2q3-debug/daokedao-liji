# -*- coding: utf-8 -*-
"""v0.1.84 批（LJ609-LJ618）图一·故事图：内联 SVG，输出 book/story/*.html"""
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


def f609():
    s = S()
    s.t(380, 62, "仲夏行春令，则五穀晚熟", 12, INK)
    for i, (y, txt) in enumerate(((140, "五穀晚熟"), (200, "百螣时起"), (260, "其国乃饥"))):
        s.rc(150, y, 440, 40, BR, sw=1.0)
        s.t(370, y + 26, txt, 11, INK)
    s.t(120, 224, "卯", 14, OCH)
    s.t(620, 164, "天", 10, BR)
    s.t(620, 224, "地", 10, BR)
    s.t(620, 284, "人", 10, BR)
    s.t(380, 356, "春气加于夏月：穀不结，虫不蛰，人无食", 9, LG)
    s.save("lj609a-wu-gu-wan-shu")


def f610():
    s = S()
    s.t(380, 62, "仲夏行秋令，则草木零落", 12, INK)
    s.ln(110, 200, 650, 200, LINE, 0.9)
    for x in (180, 260, 340, 420, 500, 580):
        s.pg(f"M {x} 202 Q {x + 16} 250 {x + 10} 300 Q {x + 8} 314 {x + 2} 322", BR, sw=1.0)
        s.pg(f"M {x} 202 Q {x - 16} 250 {x - 10} 300 Q {x - 8} 314 {x - 2} 322", BR, sw=1.0)
        s.pg(f"M {x - 10} 262 Q {x} 252 {x + 10} 262", BR, sw=0.8)
    s.pg("M 300 318 Q 306 310 312 318 Q 306 324 300 318", OCH, sw=1.0)
    s.pg("M 452 322 Q 458 314 464 322 Q 458 328 452 322", OCH, sw=1.0)
    s.t(380, 348, "草木零落 · 果实早成", 10, BR)
    s.t(380, 372, "酉气之应：秋为收，收在仲夏则物早衰", 9, LG)
    s.save("lj610a-cao-mu-ling-luo")


def f611():
    s = S()
    s.t(380, 62, "季夏之月，日在柳，昏火中，旦奎中", 12, INK)
    s.ln(100, 220, 680, 220, BR, 1.1)
    for x, a, b in ((210, "日在柳", "斗建未"), (380, "昏", "火中"), (560, "旦", "奎中")):
        s.dot(x, 220, 4.0, INK)
        s.ln(x, 220, x, 190, BR, 0.9, "4,3")
        s.t(x, 182, a, 10, INK)
        s.t(x, 246, b, 9, LG)
    s.ring(210, 220, 13, OCH, 1.1)
    s.t(380, 300, "三坐标定一位：日所在、昏中、旦中", 9, BR)
    s.t(380, 326, "中星离日之度：一百一十九，去极一百一十六", 9, LG)
    s.save("lj611a-ri-zai-liu")


def f612():
    s = S()
    s.t(380, 62, "律中林钟：黄钟三分去一", 12, INK)
    s.rc(150, 180, 360, 44, BR, sw=1.2)
    s.t(330, 208, "黄钟 · 九寸", 11, INK)
    s.rc(150, 250, 240, 44, BR, sw=1.2)
    s.t(270, 278, "林钟 · 六寸", 11, INK)
    s.rc(390, 250, 120, 44, OCH, sw=0.9, dash="4,3")
    s.xmark(450, 272, 14, OCH)
    s.t(450, 320, "去一", 10, OCH)
    s.ln(510, 205, 510, 250, LINE, 0.9, "4,3")
    s.t(380, 356, "上生益一者生零分，下生去一者得整数", 9, LG)
    s.save("lj612a-lu-zhong-lin-zhong")


def f613():
    s = S()
    s.t(380, 62, "温风始至，蟋蟀居壁，鹰乃学习，腐草为萤", 12, INK)
    s.ln(430, 110, 430, 330, BR, 2.0)
    s.t(470, 108, "壁", 10, BR, 'start')
    for y in (150, 175, 200):
        s.ln(434, y, 520, y, LINE, 0.8)
    s.ring(398, 236, 8, INK, 1.1)
    s.ln(392, 242, 378, 256, INK, 0.9)
    s.ln(404, 242, 418, 258, INK, 0.9)
    s.t(330, 356, "居壁：未能远飞", 9, LG)
    s.dot(600, 180, 2.6, OCH)
    s.dot(620, 160, 2.2, OCH)
    s.t(610, 140, "腐草为萤", 9, OCH)
    s.pg("M 520 290 Q 560 270 570 240", BR, sw=1.0, dash="4,3")
    s.t(560, 300, "七月远飞", 9, LG)
    s.t(250, 200, "温风始至", 9, BR)
    s.save("lj613a-xi-shuai-ju-bi")


def f614():
    s = S()
    s.t(380, 62, "天子居明堂右个", 12, INK)
    s.pg("M 130 180 L 380 120 L 630 180", BR, sw=1.4)
    s.rc(130, 180, 500, 150, BR, sw=1.3)
    s.ln(297, 180, 297, 330, LINE, 1.0)
    s.ln(463, 180, 463, 330, LINE, 1.0)
    s.t(213, 260, "左个", 11, INK)
    s.t(380, 260, "太庙", 11, INK)
    s.t(546, 260, "右个", 11, OCH)
    s.dot(546, 200, 3.4, OCH)
    s.t(213, 300, "孟夏", 9, LG)
    s.t(380, 300, "仲夏", 9, LG)
    s.t(546, 300, "季夏", 9, LG)
    s.t(380, 356, "南堂三偏：由东而中而西；居随月移，服食器随季定", 9, LG)
    s.save("lj614a-ming-tang-you-ge")


def f615():
    s = S()
    s.t(380, 62, "命渔师伐蛟、取鼍、登龟、取鼋", 12, INK)
    for x, nm, act in ((190, "蛟", "伐"), (330, "鼍", "取"), (470, "龟", "登"), (610, "鼋", "取")):
        s.ring(x, 250, 26, BR, 1.2)
        s.t(x, 255, nm, 12, INK)
        s.t(x, 300, act, 10, OCH if act != "取" else BR)
        s.ln(x, 320, x, 306, LINE, 0.8, "3,3")
    s.xmark(190, 216, 11, OCH)
    s.t(380, 350, "四者甲类，秋乃坚成；四动词排四等", 9, LG)
    s.t(380, 372, "周之八月＝夏之六月：因书于此，似误也", 9, BR)
    s.save("lj615a-yu-shi-qu-jia")


def f616():
    s = S()
    s.t(380, 62, "命泽人纳材苇", 12, INK)
    for i, x in enumerate((160, 195, 230, 265, 300)):
        s.pg(f"M {x} 330 Q {x - 8} 260 {x - 4} 190", BR, sw=1.1)
    s.ln(140, 330, 330, 330, BR, 1.2)
    s.t(235, 356, "蒲苇之属，此时柔刃", 9, LG)
    s.rc(430, 210, 90, 120, BR, sw=1.2)
    s.ln(430, 240, 520, 240, OCH, 1.1)
    s.ln(430, 300, 520, 300, OCH, 1.1)
    s.t(475, 356, "纳：捆束入官", 9, OCH)
    s.pg("M 350 270 Q 390 260 420 265", BR, sw=1.0, dash="4,3")
    s.save("lj616a-ze-ren-na-cai-wei")


def f617():
    s = S()
    s.t(380, 62, "命四监大合百县之秩刍", 12, INK)
    for i, x in enumerate((150, 205, 260, 315)):
        s.ln(x, 330, x, 200, BR, 1.3)
        s.t(x, 190, ("山", "林", "川", "泽")[i], 9, BR)
    s.t(232, 356, "四监 · 秩，常也", 9, LG)
    s.pg("M 420 250 L 500 250 L 486 330 L 434 330 Z", BR, sw=1.2)
    s.t(460, 320, "刍", 11, INK)
    s.t(460, 356, "以养牺牲", 9, LG)
    s.pg("M 350 275 Q 385 265 412 262", BR, sw=1.0, dash="4,3")
    s.body(590, 180, 330, (-16, 18), (18, 14))
    s.t(590, 356, "令民咸出其力", 9, BR)
    s.save("lj617a-si-jian-he-zhi-chu")


def f618():
    s = S()
    s.t(380, 62, "命妇官染采，黼黻文章必以法故", 12, INK)
    for i, x in enumerate((170, 270, 370)):
        s.pg(f"M {x - 34} 300 L {x + 34} 300 L {x + 24} 330 L {x - 24} 330 Z", BR, sw=1.2)
        s.ln(x - 30, 288, x + 30, 288, BR, 0.9)
    s.t(270, 356, "染人 · 盛暑湿，染帛为宜", 9, LG)
    for i in range(5):
        s.rc(470 + i * 26, 170, 18, 150, BR, sw=0.9)
    s.t(540, 356, "已用谓之色", 9, OCH)
    s.t(540, 152, "未用谓之采", 9, BR)
    s.save("lj618a-fu-guan-ran-cai")


for fn in (f609, f610, f611, f612, f613, f614, f615, f616, f617, f618):
    fn()
print("ok")
