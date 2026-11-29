# -*- coding: utf-8 -*-
"""v0.1.95 批（LJ719-LJ728）图一·故事图"""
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


def f719a():
    s = S()
    s.t(380, 58, "祈来年于天宗，大割祠公社，腊先祖五祀", 12, INK)
    for x in (300, 340, 380, 420, 460):
        s.dot(x, 108 + abs(x - 380) * 0.06, 2.8, OCH)
    s.t(380, 88, "天宗：日月星辰", 9, OCH)
    s.rc(300, 200, 160, 50, BR, sw=1.1)
    s.t(380, 232, "公社·门闾", 10, BR)
    s.rc(300, 268, 160, 40, OCH, fill="#EFEAE0", sw=1.0)
    s.t(380, 294, "先祖·五祀", 10, OCH)
    s.arr(380, 190, 380, 156, BR, 0.9)
    s.t(380, 150, "", 9, BR)
    s.t(380, 356, "一面祈来年，一面向后报：礼的时间是双向的", 9, LG)
    s.t(380, 384, "三名一祭，郑谓之「互文」", 9, LG)
    s.save("lj719a-qi-lai-nian")


def f720a():
    s = S()
    s.t(380, 58, "劳农以休息之", 12, INK)
    s.body(280, 180, 330, arm_l=(-26, -4), arm_r=(26, -2))
    s.t(280, 356, "劳：慰其一年", 9, BR)
    # 息：卧席
    s.rc(430, 292, 170, 34, BR, sw=1.0)
    s.ln(430, 309, 600, 309, LG, 0.9, "5 4")
    s.t(515, 356, "息：弛其一时", 9, LG)
    s.t(380, 384, "先立序，后尽欢：约束在前，放开在后", 9, LG)
    s.save("lj720a-lao-nong-xiu-xi")


def f721a():
    s = S()
    s.t(380, 58, "命将帅讲武：习射御，角力", 12, INK)
    for r, c in ((40, LG), (26, BR), (12, OCH)):
        s.ring(270, 220, r, c, 1.2)
    s.dot(270, 220, 3.4, OCH)
    s.t(270, 300, "射", 10, BR)
    s.body(150, 180, 330, arm_l=(-24, 4), arm_r=(24, 4))
    s.t(150, 356, "", 9, BR)
    s.ring(420, 306, 14, BR, 1.0)
    s.dot(420, 306, 2.4, BR)
    s.t(420, 344, "御", 9, BR)
    s.body(540, 200, 330, arm_l=(-26, 22), arm_r=(26, 22))
    s.body(600, 200, 330, arm_l=(-26, 22), arm_r=(26, 22))
    s.ln(520, 250, 620, 250, OCH, 1.0)
    s.t(570, 356, "角力", 9, OCH)
    s.t(380, 384, "射御力：器、术、身三层", 9, LG)
    s.save("lj721a-jiang-wu")


def f722a():
    s = S()
    s.t(380, 58, "收水泉池泽之赋，毋敢侵削", 12, INK)
    for k in range(4):
        s.pg(f"M 100 {286 + k * 12} Q 150 {278 + k * 12} 200 {286 + k * 12} Q 250 {294 + k * 12} 300 {286 + k * 12}", LG, sw=1.0)
    s.t(200, 356, "水泉池泽", 9, LG)
    # 网
    for k in range(5):
        s.ln(430 + k * 26, 200, 430 + k * 26, 300, LG, 0.9)
    for k in range(5):
        s.ln(430, 200 + k * 25, 534, 200 + k * 25, LG, 0.9)
    s.ln(430, 200, 534, 300, BR, 0.8, "4 4")
    s.t(482, 356, "渔师", 9, BR)
    # 量器
    s.pg("M 600 300 L 606 268 L 660 268 L 666 300 Z", BR, sw=1.1)
    s.t(633, 356, "赋", 9, OCH)
    s.arr(300, 240, 400, 240, BR, 1.0)
    s.t(380, 384, "取与不取写在同一条令里：收，但不得过", 9, LG)
    s.save("lj722a-shou-shui-ze")


def f723a():
    s = S()
    s.t(380, 58, "孟冬行春令：冻闭不密，地气上泄", 12, INK)
    for k in range(3):
        s.ln(110 + k * 34, 318 + k * 6, 240 + k * 34, 318 + k * 6, BR, 1.1)
    s.ln(150, 310, 196, 316, OCH, 0.9)
    s.t(230, 356, "冰不厚", 9, OCH)
    s.ln(360, 316, 700, 316, BR, 1.4)
    s.ln(360, 316, 380, 316, BR, 1.0)
    s.ln(500, 316, 700, 316, BR, 1.4)
    s.t(440, 340, "缝", 9, OCH)
    for k in range(3):
        s.dot(480 + k * 8, 288 - k * 20, 2.6, OCH)
    s.arr(500, 280, 500, 220, OCH, 0.9)
    s.t(560, 268, "气上泄", 9, OCH)
    s.t(380, 384, "冬的失败不是不冷，是漏气", 9, LG)
    s.save("lj723a-dong-bi-bu-mi")


def f724a():
    s = S()
    s.t(380, 58, "行夏令：国多暴风，方冬不寒，蛰虫复出", 12, INK)
    for k in range(3):
        s.ln(80 + k * 14, 140 + k * 26, 260 + k * 14, 118 + k * 26, BR, 1.2)
    s.t(180, 216, "暴风", 9, BR)
    s.pg("M 330 330 L 330 240 L 370 210 L 410 240 L 410 330", BR, sw=1.1)
    s.t(300, 200, "屋倾", 9, OCH, "end")
    for k in range(3):
        s.dot(520 + k * 26, 300, 3.2, OCH)
    s.arr(540, 300, 540, 262, OCH, 0.9)
    s.t(540, 250, "虫出", 9, OCH)
    s.t(380, 384, "以卦象解气候：巽为风；复出，是违其时", 9, LG)
    s.save("lj724a-guo-duo-bao-feng")


def f725a():
    s = S()
    s.t(380, 58, "行秋令：雪霜不时，小兵时起，土地侵削", 12, INK)
    for k in range(9):
        s.dot(150 + k * 18, 130 + (k % 3) * 16, 2.4, OCH)
    s.t(230, 196, "雪霜：不以时", 9, OCH)
    s.ln(430, 330, 430, 210, BR, 1.2)
    s.pg("M 430 210 Q 452 220 470 210", BR, sw=1.0)
    s.pg("M 430 210 Q 408 220 390 210", BR, sw=1.0)
    s.t(430, 356, "草木失候", 9, BR)
    s.ln(560, 330, 560, 200, BR, 1.0)
    s.pg("M 560 200 L 600 216 L 560 232", OCH, sw=1.1)
    s.t(576, 356, "小兵", 9, OCH)
    s.t(380, 384, "不是没有，是不该有的时候有", 9, LG)
    s.save("lj725a-xue-shuang-bu-shi")


def f726a():
    s = S()
    s.t(380, 58, "仲冬之月，日在斗", 12, INK)
    s.ring(150, 200, 22, OCH)
    s.t(150, 244, "日", 9, OCH)
    # 斗：勺形六星
    pts = [(430, 150), (470, 150), (500, 176), (500, 212), (470, 230), (430, 212)]
    for i in range(len(pts) - 1):
        s.ln(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], INK, 1.1)
    for (x, y) in pts:
        s.dot(x, y, 3.2, INK)
    s.ln(500, 176, 532, 140, INK, 1.0)
    s.dot(532, 140, 3.2, INK)
    s.ln(532, 140, 566, 118, INK, 1.0)
    s.dot(566, 118, 3.2, INK)
    s.t(470, 128, "斗宿", 10, INK)
    s.arr(180, 200, 380, 190, BR, 0.9)
    s.t(380, 320, "日月会于星纪，斗建子：冬至在此月", 9, BR)
    s.t(380, 384, "第五次同一句：格式已不必解释", 9, LG)
    s.save("lj726a-ri-zai-dou")


def f727a():
    s = S()
    s.t(380, 58, "一季三月，五行一套：九不变一变", 12, INK)
    for i, (label, hot) in enumerate([("孟冬", False), ("仲冬", True), ("季冬", False)]):
        x = 110 + i * 185
        s.rc(x, 150, 150, 130, BR, sw=1.1)
        s.t(x + 75, 178, label, 9, BR)
        for k in range(5):
            px = x + 15 + k * 26
            s.dot(px, 230, 3.0, OCH if (hot and k == 4) else LG)
        s.t(x + 75, 262, "日帝神虫音", 8, LG)
    s.t(110 + 185 + 75, 300, "律", 10, OCH)
    s.t(380, 356, "只改一处：律逐月换，其余一字不动", 9, BR)
    s.t(380, 384, "一个制度若每月都变，它就不是制度", 9, LG)
    s.save("lj727a-jiu-bu-bian-yi-bu-bian")


def f728a():
    s = S()
    s.t(380, 58, "律中黄锺：九寸，律之始", 12, INK)
    s.rc(200, 120, 34, 210, OCH, fill="#EFEAE0", sw=1.5)
    s.t(217, 110, "九寸", 9, OCH)
    for k in range(3):
        s.dot(217, 302 - k * 26, 2.6, BR)
    s.t(300, 300, "始萌黄泉中", 9, BR, "start")
    s.arr(217, 290, 217, 240, BR, 0.8)
    s.rc(350, 250, 26, 80, BR, sw=1.0)
    s.t(363, 244, "应锺", 8, BR)
    s.t(217, 356, "最长最浊最尊", 9, OCH)
    s.t(500, 300, "黄者中之色", 9, LG, "start")
    s.t(500, 322, "锺者，种也", 9, LG, "start")
    s.t(380, 384, "一律养六气九德：律不是乐，是政", 9, LG)
    s.save("lj728a-lv-zhong-huang-zhong")


for fn in (f719a, f720a, f721a, f722a, f723a, f724a, f725a, f726a, f727a, f728a):
    fn()
print("story done 10")
