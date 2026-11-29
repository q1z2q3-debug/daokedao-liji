# -*- coding: utf-8 -*-
"""v0.1.77 批（LJ539–LJ548）图一·故事图：内联 SVG，输出 book/story/*.html"""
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


# 539 亲载耒耜：车两轮，天子左、御者中、车右右，耒在二者之间
def f539():
    s = S()
    s.t(380, 84, "耒耜措于参、保介之御间", 10, LG)
    s.ring(250, 296, 24, BR, 1.2)
    s.ring(470, 296, 24, BR, 1.2)
    s.rc(210, 246, 300, 44, BR)
    s.t(360, 262, "", 9, LG)
    s.body(280, 250, 288, arm_l=(-16, 18), arm_r=(14, 20))
    s.body(340, 250, 288, arm_l=(-14, 20), arm_r=(14, 20))
    s.body(460, 250, 288, arm_l=(-16, 18), arm_r=(16, 18))
    s.t(280, 226, "天子", 9, LG)
    s.t(340, 226, "御者", 9, LG)
    s.t(460, 226, "车右", 9, LG)
    # 耒：柄与耜头，立于御者车右之间
    s.ln(402, 202, 402, 258, OCH, 1.3)
    s.ln(378, 262, 426, 262, OCH, 1.3)
    s.ln(388, 244, 416, 262, OCH, 0.9)
    s.t(402, 192, "耒", 9, OCH)
    # 田间
    for i in range(3):
        s.ln(560, 300 + i * 12, 700, 300 + i * 12, LINE, 0.9)
    s.t(630, 284, "田", 9, LG)
    s.t(380, 356, "王执耒而三推，公五，卿诸侯九", 9, LG)
    s.t(380, 380, "劳酒于大寝：礼毕而后私相劳", 9, LG)
    s.save("lj539a-qin-zai-lei-si")


# 540 田畯准直：封疆四块、沟洫、田畯执绳
def f540():
    s = S()
    s.t(380, 84, "修封疆，审端径术，先定准直", 10, LG)
    s.rc(110, 152, 250, 176, BR)
    s.ln(235, 152, 235, 328, BR, 0.9)
    s.ln(110, 240, 360, 240, BR, 0.9)
    s.t(172, 200, "封疆", 9, LG)
    s.t(172, 288, "封疆", 9, LG)
    s.t(298, 200, "沟洫", 9, LG)
    s.t(298, 288, "径术", 9, LG)
    s.body(470, 214, 330, arm_l=(-16, 18), arm_r=(36, 36))
    s.t(470, 190, "田畯", 9, LG)
    # 绳：自其手向右拉直，两端打结
    s.ln(506, 250, 700, 250, OCH, 1.4)
    s.dot(506, 250, 2.6, OCH)
    s.dot(700, 250, 2.6, OCH)
    s.t(600, 238, "绳", 9, OCH)
    s.t(380, 362, "封疆既正，乃相丘陵阪险原隰", 9, LG)
    s.t(380, 386, "田事既饬，先定准直，而后农不惑", 9, LG)
    s.save("lj540a-tian-jun-zhun-zhi")


# 541 乐正习舞：乐正执节于左，四人起舞，右侧断枝示毋伐
def f541():
    s = S()
    s.t(380, 84, "命乐正入学习舞，先教身，后教义", 10, LG)
    s.body(200, 190, 330, arm_l=(-30, 26), arm_r=(22, 30))
    s.ln(222, 220, 248, 246, OCH, 1.3)     # 节
    s.t(196, 168, "乐正", 9, LG)
    for i, (x, al, ar) in enumerate(((330, (-30, 4), (30, 4)), (410, (-26, 30), (26, 8)),
                                     (490, (-30, 8), (30, 30)), (570, (-26, 30), (26, 12)))):
        s.body(x, 200, 330, arm_l=al, arm_r=ar)
    s.t(450, 172, "习舞者", 9, LG)
    # 断枝：树干与一截断去的枝
    s.ln(660, 190, 660, 330, BR, 1.2)
    s.ln(660, 232, 700, 214, BR, 1.0)
    s.ln(672, 238, 690, 226, BR, 0.7, "3,3")
    s.t(694, 280, "毋伐木", 9, OCH)
    s.t(380, 362, "正月习舞，为仲春释菜之备", 9, LG)
    s.t(380, 386, "修祭典，祀山林川泽，牺牲毋用牝", 9, LG)
    s.save("lj541a-yue-zheng-xi-wu")


# 542 守而不先：我持盾，彼举兵，中一断
def f542():
    s = S()
    s.t(380, 84, "兵戎不起，不可从我始", 10, LG)
    s.body(250, 200, 330, arm_l=(-18, 20), arm_r=(24, 14))
    s.rc(276, 214, 44, 58, OCH, sw=1.3)     # 盾
    s.t(250, 176, "我·主人", 9, OCH)
    s.body(540, 200, 330, arm_l=(-18, 20), arm_r=(-30, 26))
    s.ln(506, 232, 452, 246, BR, 1.2)       # 戈
    s.ln(452, 246, 442, 262, BR, 1.0)
    s.t(540, 176, "彼·客", 9, LG)
    s.ln(390, 190, 390, 300, LINE, 1.0)
    s.ln(382, 236, 398, 252, OCH, 1.4)
    s.ln(382, 252, 398, 236, OCH, 1.4)
    s.t(390, 314, "始", 9, OCH)
    s.t(380, 362, "守者有名，攻者无名：应则可，先则罪", 9, LG)
    s.t(380, 386, "毋变天之道，毋绝地之理，毋乱人之纪", 9, LG)
    s.save("lj542a-shou-er-bu-xian")


# 543 三才俱应：天·地·人三层，各一灾象
def f543():
    s = S()
    s.t(380, 84, "孟春行夏令：雨水不时，草木蚤落，国时有恐", 9, LG)
    # 天：雨点
    for i, x in enumerate((170, 200, 230, 260)):
        s.ln(x, 140 + (i % 2) * 6, x - 4, 166 + (i % 2) * 6, INK, 0.9)
    s.t(150, 128, "天", 10, LG)
    # 地：草三条，一片落
    for x in (170, 190, 210):
        s.ln(x, 214, x - 4, 190, BR, 0.9)
    s.pg("M 246 208 L 268 200 L 262 214 Z", BR, sw=0.8)
    s.t(150, 202, "地", 10, LG)
    # 人：两人相视而惊
    s.body(180, 258, 320, arm_l=(-16, 22), arm_r=(16, 22))
    s.body(240, 258, 320, arm_l=(-16, 22), arm_r=(16, 22))
    s.t(150, 280, "人", 10, LG)
    # 三层带
    for (y, a) in ((132, "雨水不时"), (196, "草木蚤落"), (262, "国时有恐")):
        s.rc(320, y, 330, 46, BR if a != "国时有恐" else OCH, sw=1.0)
        s.t(485, y + 28, a, 10, INK)
    s.t(380, 352, "一月的错令，用一年之气来还", 9, LG)
    s.t(380, 380, "巳乘寅：火欲来而畏水，讹言先至", 9, LG)
    s.save("lj543a-san-cai-ju-ying")


# 544 弧建定中：两竖中线，左井与弧，右斗与建
def f544():
    s = S()
    s.t(380, 84, "昏举弧，旦举建：非经星，而能定其中", 10, LG)
    s.ln(240, 120, 240, 320, LINE, 1.0, "4,4")
    s.ring(240, 214, 52, BR, 1.1)
    s.dot(240, 160, 3.0, OCH)
    s.t(240, 112, "弧", 10, OCH)
    s.t(240, 288, "井", 10, LG)
    s.ln(520, 120, 520, 320, LINE, 1.0, "4,4")
    pts = [(472, 246), (472, 272), (500, 292), (532, 296), (560, 280), (570, 254)]
    for i in range(len(pts) - 1):
        s.ln(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], BR, 1.0)
    for p in pts:
        s.dot(p[0], p[1], 3.0, INK)
    s.dot(520, 178, 3.0, OCH)
    s.t(520, 164, "建", 10, OCH)
    s.t(520, 316, "斗", 10, LG)
    s.t(380, 356, "度宽星体广，不可的指其中——故举近星", 9, LG)
    s.save("lj544a-hu-jian-ding-zhong")


# 545 三管一应：三管植地，中管灰飞
def f545():
    s = S()
    s.t(380, 84, "三春同德，而律各一月", 10, LG)
    for (x, name, month, og) in ((224, "大蔟", "正月", False),
                                 (376, "夹锺", "二月", True),
                                 (528, "姑洗", "三月", False)):
        k = OCH if og else BR
        s.rc(x, 172, 26, 158, k, sw=1.4 if og else 0.9)
        s.t(x + 13, 352, name, 9, OCH if og else INK)
        s.t(x + 13, 372, month, 8, LG)
    s.dot(389, 158, 2.4, OCH)
    s.dot(395, 146, 2.0, OCH)
    s.dot(381, 148, 1.8, OCH)
    s.t(432, 142, "灰飞管通", 9, OCH)
    s.save("lj545a-san-guan-yi-ying")


# 546 桃鸟之候：桃树花点，雨线，声弧，双羽
def f546():
    s = S()
    s.t(380, 84, "始雨水，桃始华，仓庚鸣，鹰化为鸠", 10, LG)
    # 雨
    for i, x in enumerate((110, 132, 154, 176)):
        s.ln(x, 168 + (i % 2) * 8, x - 5, 200 + (i % 2) * 8, INK, 0.9)
    s.t(146, 222, "雨水", 9, LG)
    # 桃
    s.ln(300, 186, 300, 330, BR, 1.3)
    s.ln(300, 226, 262, 208, BR, 1.0)
    s.ln(300, 244, 340, 222, BR, 1.0)
    for (x, y) in ((262, 204), (340, 218), (286, 210), (316, 198), (300, 236)):
        s.dot(x, y, 3.0, OCH)
    s.t(300, 182, "", 9, LG)
    s.t(300, 352, "桃始华", 9, LG)
    # 仓庚之声
    s.dot(430, 250, 2.6, INK)
    for i in range(3):
        s.pg(f"M {444 + i * 10} {232 - i * 8} Q {458 + i * 10} {250} {444 + i * 10} {268 + i * 8}", BR, sw=1.0)
    s.t(430, 352, "仓庚鸣", 9, LG)
    # 双羽：一长一短
    s.ln(596, 210, 632, 300, BR, 1.1)
    s.ln(596, 216, 628, 302, BR, 0.7)
    s.ln(608, 224, 636, 288, LINE, 0.8)
    s.t(616, 352, "鹰化为鸠", 9, LG)
    s.t(380, 380, "四候之序：由气而物而声而形", 9, LG)
    s.save("lj546a-tao-niao-zhi-hou")


# 547 释械而出：狱门一开，人出而械落
def f547():
    s = S()
    s.t(380, 84, "命有司省囹圄，去桎梏，毋肆掠，止狱讼", 9, LG)
    s.rc(180, 156, 260, 174, BR)
    s.t(180, 146, "囹圄", 9, LG)
    s.rc(288, 210, 76, 120, OCH, sw=1.4)
    s.ln(288, 210, 364, 210, OCH, 1.0)
    s.body(490, 200, 330, arm_l=(-18, 20), arm_r=(22, 26))
    s.t(490, 176, "释者", 9, LG)
    # 械落于地
    s.rc(508, 314, 26, 14, BR, sw=0.9)
    s.ln(508, 314, 508, 306, BR, 0.7, "2,2")
    s.t(560, 322, "桎梏", 9, LG)
    s.t(380, 366, "在手曰梏，在足曰桎：去其械，不去其罪", 9, LG)
    s.save("lj547a-shi-xie-er-chu")


# 548 玄鸟降坛：三级坛，坛上高禖之牌，燕自天来
def f548():
    s = S()
    s.t(380, 84, "玄鸟至之日，以大牢祠于高禖", 10, LG)
    s.rc(300, 306, 220, 26, BR)
    s.rc(320, 274, 180, 32, BR)
    s.rc(340, 238, 140, 36, BR)
    s.rc(372, 190, 76, 48, OCH, sw=1.4)
    s.t(410, 220, "高禖", 11, OCH)
    # 燕：两笔 V 形与尾
    s.pg("M 600 132 L 622 146 L 600 160", INK, sw=1.1)
    s.pg("M 600 146 L 626 168", INK, sw=0.8)
    s.t(640, 150, "玄鸟", 9, LG)
    # 天子与后妃在下
    s.body(140, 220, 330, arm_l=(-18, 22), arm_r=(18, 22))
    s.t(140, 194, "天子", 9, LG)
    s.body(210, 226, 330, arm_l=(-16, 24), arm_r=(16, 24))
    s.t(210, 200, "后妃", 9, LG)
    s.pg("M 226 250 Q 250 262 244 282", BR, sw=1.0)
    s.ln(226, 250, 244, 282, LINE, 0.9)   # 弓弦
    s.t(380, 366, "带以弓韣，授以弓矢于高禖之前", 9, LG)
    s.t(380, 388, "变媒为禖，神之也", 9, OCH)
    s.save("lj548a-xuan-niao-jiang-tan")


if __name__ == "__main__":
    f539(); f540(); f541(); f542(); f543(); f544(); f545(); f546(); f547(); f548()
    print("story done")
