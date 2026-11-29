# -*- coding: utf-8 -*-
"""v0.1.76 批（LJ529–LJ538）图一·故事图：内联 SVG，输出 book/story/*.html"""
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

    def arrow(self, x, y1, y2, c=INK, w=1.0):
        sgn = 1 if y2 > y1 else -1
        self.ln(x, y1, x, y2, c, w)
        self.pg(f"M {x - 4} {y2 - sgn * 6} L {x} {y2} L {x + 4} {y2 - sgn * 6}", c, sw=1.0)

    def arrowh(self, x1, x2, y, c=INK, w=1.0):
        sgn = 1 if x2 > x1 else -1
        self.ln(x1, y, x2, y, c, w)
        self.pg(f"M {x2 - sgn * 6} {y - 4} L {x2} {y} L {x2 - sgn * 6} {y + 4}", c, sw=1.0)

    def save(self, key):
        body = "\n".join(self.b)
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'
               '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
               f'<path d="M0,0 L7,3 L0,6 z" fill="{BR}"/></marker></defs>\n' + body + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


# 529 斗建寅：北斗七点，柄指十二位之寅
def f529():
    s = S()
    s.t(380, 74, "观斗所建，一月一辰", 10, LG)
    pts = [(250, 108), (284, 116), (318, 130), (348, 148), (378, 168), (400, 190), (418, 214)]
    for i in range(len(pts) - 1):
        s.ln(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], BR, 1.0)
    for p in pts:
        s.dot(p[0], p[1], 3.0, INK)
    s.pg("M 250 108 L 348 148 L 318 130 Z", BR, fill="none", sw=0.7)
    zhi = "子丑寅卯辰巳午未申酉戌亥"
    for i in range(12):
        x = 120 + i * 50
        k = OCH if i == 2 else BR
        s.rc(x, 264, 40, 26, k, sw=1.4 if i == 2 else 0.8)
        s.t(x + 20, 282, zhi[i], 10, OCH if i == 2 else INK)
    s.ln(418, 220, 204, 256, OCH, 0.9, "4,3")
    s.t(330, 210, "斗柄所指", 9, OCH)
    s.body(660, 226, 330, arm_l=(-20, 18), arm_r=(14, 22))
    s.t(660, 366, "南面视时", 9, LG)
    s.t(380, 316, "子·丑·寅：一岁十二会，正月建寅", 9, LG)
    s.save("lj529a-dou-jian-yin")


# 530 甲乙名日：日大月小，十干列地
def f530():
    s = S()
    s.ring(240, 150, 46, OCH, 1.6)
    for i in range(8):
        import math
        a = i * math.pi / 4
        s.ln(240 + 46 * math.cos(a), 150 + 46 * math.sin(a),
             240 + 62 * math.cos(a), 150 + 62 * math.sin(a), OCH, 0.8)
    s.t(240, 154, "日", 11, OCH)
    s.t(240, 226, "行青道", 9, LG)
    s.ring(430, 172, 26, BR, 1.0)
    s.t(430, 176, "月", 10, INK)
    s.t(430, 216, "为之佐", 9, LG)
    s.arrowh(398, 292, 172, BR, 0.9)
    s.t(345, 160, "佐", 9, LG)
    s.t(380, 78, "其日甲乙：三春之日通名", 10, LG)
    gan = "甲乙丙丁戊己庚辛壬癸"
    for i in range(10):
        x = 118 + i * 56
        k = OCH if i < 2 else BR
        s.rc(x, 258, 38, 42, k, sw=1.4 if i < 2 else 0.8)
        s.t(x + 19, 284, gan[i], 10, OCH if i < 2 else INK)
    s.t(380, 318, "名独归日，不别立月名", 9, LG)
    s.save("lj530a-jia-yi-zhi-ri")


# 531 帝神相配：两门各立一牌，中合一线
def f531():
    s = S()
    s.t(380, 74, "生时立德立功，死后受祭", 10, LG)
    for x, lab, sub, k in ((190, "大皞", "著德", OCH), (450, "句芒", "立功", BR)):
        s.rc(x, 150, 120, 120, BR)
        s.pg(f"M {x + 35} 330 L {x + 35} 250 L {x + 85} 250 L {x + 85} 330", BR, sw=0.9)
        s.rc(x + 40, 176, 40, 54, k, sw=1.3)
        s.t(x + 60, 200, lab, 10, k)
        s.t(x + 60, 244, sub, 9, LG)
    s.ln(310, 292, 380, 292, BR, 0.9, "4,3")
    s.ln(450, 292, 380, 292, BR, 0.9, "4,3")
    s.ring(380, 292, 7, OCH, 1.2)
    s.t(380, 264, "合为一祀", 9, OCH)
    s.t(380, 366, "所配者非其同时，乃其同当于木", 9, LG)
    s.save("lj531a-di-shen-xiang-pei")


# 532 角为民：五带长短，中带赭，一人当之
def f532():
    s = S()
    s.t(380, 74, "五音之数：宫最浊，羽最清", 10, LG)
    rows = ((120, 300, "宫"), (150, 268, "商"), (180, 236, "角"), (210, 200, "徵"), (240, 164, "羽"))
    for (y, w, n) in rows:
        k = OCH if n == "角" else BR
        s.rc(110, y, w, 20, k, sw=1.4 if n == "角" else 0.8)
        s.t(126, y + 14, n, 9, INK, anchor="start")
    s.body(560, 190, 330, arm_l=(-24, 10), arm_r=(18, 8))
    s.t(560, 366, "民", 10, LG)
    s.pg("M 540 232 L 528 246 L 540 262", BR, sw=0.9)
    s.t(380, 300, "清浊居中者，其位为民", 9, LG)
    s.save("lj532a-jiao-wei-min")


# 533 律管灰飞：十二管埋地，寅管灰上扬
def f533():
    s = S()
    s.t(380, 74, "埋管实灰，气至则灰飞", 10, LG)
    for i in range(12):
        x = 130 + i * 46
        h = 90 if i in (0, 6) else 68
        k = OCH if i == 2 else BR
        s.rc(x, 330 - h, 14, h, k, sw=1.3 if i == 2 else 0.8)
    for j, (dx, dy) in enumerate(((0, -16), (-8, -34), (9, -30), (-4, -50), (12, -52))):
        s.dot(236 + dx, 330 - 90 + dy - 6, 2.2, OCH)
    s.t(236, 168, "灰飞", 9, OCH)
    s.t(236, 356, "寅·大蔟", 9, BR)
    s.body(640, 226, 330, arm_l=(-26, 26), arm_r=(12, 34))
    s.t(640, 366, "候气者", 9, LG)
    s.t(430, 356, "十二月各当一辰", 9, LG)
    s.save("lj533a-lu-guan-hui-fei")


# 534 生成数位：两排小格，五对相配
def f534():
    s = S()
    s.t(380, 74, "天一生水，地六成之：奇偶相并", 10, LG)
    names = "水火木金土"
    for i in range(5):
        x = 158 + i * 92
        for j in range(i + 1):
            s.rc(x - 30 + j * 12, 264, 10, 10, BR, sw=0.7)
        for j in range(i + 6):
            s.rc(x - 36 + (j % 4) * 12, 176 - (j // 4) * 12, 10, 10, BR, sw=0.7)
        s.ln(x, 256, x, 208, OCH if i == 2 else LINE, 0.8, "3,3" if i == 2 else None)
        s.t(x, 300, f"{i + 1}·{i + 6}", 9, OCH if i == 2 else INK)
        s.t(x, 318, names[i], 9, LG)
    s.t(300, 148, "成数", 9, LG)
    s.t(300, 244, "生数", 9, LG)
    s.t(380, 366, "举成数者，举其已成", 9, LG)
    s.save("lj534a-shu-cheng-wu-wei")


# 535 五候次第：五框各一符
def f535():
    s = S()
    s.t(380, 74, "正月物候：先言者在前", 10, LG)
    xs = (110, 232, 354, 476, 598)
    labs = ("东风解冻", "蛰虫始振", "鱼上冰", "獭祭鱼", "鸿雁来")
    for i, x in enumerate(xs):
        k = OCH if i == 0 else BR
        s.rc(x, 150, 92, 100, k, sw=1.3 if i == 0 else 0.8)
        s.t(x + 46, 268, labs[i], 9, INK)
    # 冰裂纹
    s.pg("M 130 226 L 148 206 L 162 226 L 176 204", INK, sw=0.9)
    # 土中虫点
    s.pg("M 250 236 L 306 236", BR, sw=0.9)
    s.dot(278, 224, 2.6, INK)
    # 水波
    s.pg("M 372 226 q 10 -10 20 0 q 10 10 20 0", INK, sw=0.9)
    s.pg("M 372 210 q 10 -10 20 0 q 10 10 20 0", BR, sw=0.9)
    # 陈三鱼（三短线）
    for j in range(3):
        s.ln(492 + j * 22, 214, 508 + j * 22, 214, INK, 0.9)
        s.dot(510 + j * 22, 214, 2.0, INK)
    # 雁 V 形
    s.pg("M 616 208 L 634 224 L 652 208", INK, sw=1.0)
    s.pg("M 646 200 L 664 216 L 682 200", BR, sw=1.0)
    s.t(380, 300, "五句皆可验，不待历", 9, LG)
    s.save("lj535a-wu-hou-ci-di")


# 536 青阳左个：明堂九室，东侧室赭
def f536():
    s = S()
    s.t(380, 74, "天子居青阳左个：明堂东堂北偏", 10, LG)
    for r in range(3):
        for c in range(3):
            cx, cy = 250 + c * 88, 142 + r * 62
            k = OCH if (c == 2 and r == 0) else BR
            s.rc(cx, cy, 84, 58, k, sw=1.4 if (c == 2 and r == 0) else 0.8)
    s.t(546, 176, "左个", 9, OCH)
    s.t(292, 256, "大寝", 9, LG)

    s.body(650, 210, 330, arm_l=(-20, 16), arm_r=(16, 16))
    s.t(650, 366, "天子", 9, LG)
    s.save("lj536a-qing-yang-zuo-ge")


# 537 东郊迎春：左坛，三人向东
def f537():
    s = S()
    s.t(380, 74, "先三日斋，立春之日迎于东郊", 10, LG)
    s.rc(90, 220, 96, 110, BR)
    s.rc(104, 196, 68, 24, BR, sw=0.9)
    s.t(138, 268, "东郊之兆", 9, LG)
    for i in range(3):
        s.ln(120 + i * 18, 150, 120 + i * 18, 176, BR, 0.9)
    s.t(138, 142, "前三日", 9, LG)
    for i, x in enumerate((300, 380, 460)):
        s.body(x, 218, 330, arm_l=(-22, 18), arm_r=(18, 14))
    s.t(300, 366, "天子", 9, LG)
    s.t(380, 366, "三公九卿", 9, LG)
    s.t(460, 366, "诸侯大夫", 9, LG)
    s.arrowh(266, 196, 250, BR, 1.1)
    s.t(560, 300, "还反，赏于朝", 9, LG)
    s.save("lj537a-dong-jiao-ying-chun")


# 538 三公布德：上三牌，下众点，右史观天
def f538():
    s = S()
    s.t(380, 74, "命相布德和令，命太史守典奉法", 10, LG)
    for i, x in enumerate((200, 300, 400)):
        s.rc(x - 26, 120, 52, 40, BR, sw=0.9)
        s.t(x, 146, ("德", "令", "惠")[i], 11, INK)
    s.t(300, 104, "三公", 9, LG)
    s.arrow(300, 166, 234, BR, 1.0)
    s.t(312, 196, "下及兆民", 9, LG, anchor="start")
    for i in range(9):
        s.dot(190 + i * 26, 250, 3.0, BR)
    s.t(300, 274, "兆民", 9, LG)
    s.body(600, 190, 330, arm_l=(-18, 26), arm_r=(20, 4))
    s.rc(586, 168, 22, 34, OCH, sw=1.3)
    for p in ((690, 110), (716, 132), (664, 126), (700, 88)):
        s.dot(p[0], p[1], 2.0, BR)
    s.ln(590, 172, 668, 128, LINE, 0.8, "3,3")
    s.t(600, 366, "太史", 9, LG)
    s.t(380, 318, "以初为常：法不变，变乃可见", 9, LG)
    s.save("lj538a-san-gong-bu-de")


for fn in (f529, f530, f531, f532, f533, f534, f535, f536, f537, f538):
    fn()
print("built 10 story html")
