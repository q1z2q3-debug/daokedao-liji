# -*- coding: utf-8 -*-
"""v0.1.78 批（LJ549–LJ558）图一·故事图：内联 SVG，输出 book/story/*.html"""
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


# 549 雷未发声：木铎令兆民，天未雷
def f549():
    s = S()
    s.t(380, 76, "先雷三日，奋木铎以令兆民", 10, LG)
    s.body(200, 200, 330, arm_l=(-18, 22), arm_r=(24, 12))
    s.rc(216, 206, 18, 22, OCH, sw=1.3)      # 铎
    s.ln(225, 206, 225, 194, OCH, 1.2)
    s.t(200, 180, "执铎者", 9, LG)
    s.t(225, 258, "木铎", 9, OCH)
    # 云与未发之雷
    s.pg("M 470 140 Q 494 118 522 132 Q 548 112 578 132 Q 606 130 610 156 Q 616 178 590 180 L 486 180 Q 460 178 464 158 Q 462 146 470 140", BR, sw=1.0)
    s.ln(500, 196, 496, 224, LG, 0.8, "3,3")
    s.ln(556, 196, 560, 224, LG, 0.8, "3,3")
    s.t(540, 246, "雷未发", 9, LG)
    s.t(380, 300, "兆民皆闻：雷将发声", 9, LG)
    s.t(380, 356, "三日之期，非为避雷，为令先自收束", 9, LG)
    s.save("lj549a-lei-wei-fa-sheng")


# 550 权衡相生：天平一具，两盘齐
def f550():
    s = S()
    s.t(380, 76, "权与物钧而生衡：衡平则物平", 10, LG)
    s.ln(380, 190, 380, 320, BR, 1.2)        # 立柱
    s.ln(360, 320, 400, 320, BR, 1.1)        # 底座
    s.ln(280, 176, 480, 176, BR, 1.3)        # 横梁
    s.ln(384, 190, 380, 176, BR, 0.9)
    s.dot(380, 176, 3.0, OCH)
    for x in (300, 460):
        s.ln(x, 176, x - 18, 214, INK, 0.8)
        s.ln(x, 176, x + 18, 214, INK, 0.8)
    s.pg("M 268 214 Q 300 242 332 214", INK, sw=1.1)
    s.pg("M 428 214 Q 460 242 492 214", INK, sw=1.1)
    s.pg("M 286 212 L 296 194 L 306 212 Z", OCH, sw=1.0)   # 权
    s.t(300, 262, "权", 9, OCH)
    s.pg("M 446 212 L 456 194 L 466 212 Z", BR, sw=1.0)
    s.t(460, 262, "物", 9, LG)
    s.t(200, 300, "两盘齐平，则衡正", 9, LG)
    s.t(620, 176, "", 9, LG)
    s.t(380, 356, "度·量·钧·衡·石：五器一时而正", 9, LG)
    s.save("lj550a-quan-heng-xiang-sheng")


# 551 修门户：人修门扇，庙在侧
def f551():
    s = S()
    s.t(380, 76, "耕者少舍，乃修阖扇，寝庙毕备", 10, LG)
    s.rc(300, 176, 130, 154, BR)             # 门框
    s.rc(318, 192, 96, 138, OCH, sw=1.3)     # 门扇
    s.ln(318, 192, 414, 192, OCH, 0.9)
    s.body(240, 210, 330, arm_l=(-18, 22), arm_r=(26, 24))
    s.ln(266, 222, 300, 234, BR, 1.1)        # 手及门
    s.t(240, 176, "耕者", 9, LG)
    s.t(365, 164, "阖扇", 9, LG)
    s.rc(500, 200, 120, 130, BR)             # 寝庙
    s.pg("M 490 200 L 560 168 L 630 200", BR, sw=1.1)
    s.t(560, 240, "庙", 9, LG)
    s.t(560, 268, "前庙后寝", 9, LG)
    s.t(380, 356, "毋作大事，以妨农之事", 9, LG)
    s.t(380, 382, "少舍者，农事之隙；修门者，用此隙", 9, LG)
    s.save("lj551a-xiu-men-hu")


# 552 三毋之界：水、池、山各打叉
def f552():
    s = S()
    s.t(380, 76, "毋竭川泽，毋漉陂池，毋焚山林", 10, LG)
    for i in range(3):
        s.pg(f"M 110 {236 + i * 16} Q 136 {224 + i * 16} 162 {236 + i * 16} Q 188 {248 + i * 16} 214 {236 + i * 16}", BR, sw=1.0)
    s.t(162, 300, "川泽", 9, LG)
    s.ring(320, 240, 40, BR, 1.0)
    s.ln(292, 240, 348, 240, LINE, 0.8)
    s.t(320, 300, "陂池", 9, LG)
    s.pg("M 440 266 L 490 190 L 540 266 Z", BR, sw=1.0)
    s.t(490, 300, "山林", 9, LG)
    for x in (162, 320, 490):
        s.ln(x - 8, 178, x + 8, 194, OCH, 1.3)
        s.ln(x - 8, 194, x + 8, 178, OCH, 1.3)
    s.t(380, 356, "禁者三，其义一：顺阳养物", 9, LG)
    s.save("lj552a-san-wu-zhi-jie")


# 553 开冰荐庙：冰室开，一筐冰，庙受之
def f553():
    s = S()
    s.t(380, 76, "献羔启冰，先荐寝庙", 10, LG)
    s.rc(120, 176, 150, 154, BR)             # 冰室
    s.rc(150, 192, 70, 138, OCH, sw=1.2)     # 启开的门
    s.t(150, 164, "冰室", 9, LG)
    for (x, y) in ((162, 250), (184, 262), (168, 276)):
        s.rc(x, y, 20, 14, BR, sw=0.9)
    s.t(206, 306, "冰", 9, OCH)
    s.arrowh(292, 412, 250, BR, 1.0)
    s.rc(420, 208, 140, 122, BR)             # 庙
    s.pg("M 410 208 L 490 178 L 570 208", BR, sw=1.1)
    s.t(490, 248, "寝庙", 9, LG)
    s.t(490, 274, "先荐", 9, OCH)
    s.t(380, 356, "荐于宗庙，乃后赋之：先神后人", 9, LG)
    s.save("lj553a-kai-bing-jian-miao")


# 554 释菜合舞：先师牌前释菜，二人合舞
def f554():
    s = S()
    s.t(380, 76, "上丁释菜，天子亲往视合舞", 10, LG)
    s.rc(110, 196, 80, 96, OCH, sw=1.3)
    s.t(150, 226, "先", 11, OCH)
    s.t(150, 252, "师", 11, OCH)
    for i, x in enumerate((146, 158)):
        s.ln(x, 278, x - 4, 296, BR, 0.9)
    s.t(150, 314, "释菜", 9, LG)
    s.body(320, 200, 330, arm_l=(-34, 2), arm_r=(30, 10))
    s.body(420, 200, 330, arm_l=(-30, 10), arm_r=(34, 2))
    s.t(370, 176, "合舞", 9, LG)
    s.t(560, 240, "节奏齐同", 9, LG)
    s.t(560, 266, "谓之合舞", 9, LG)
    s.t(380, 356, "释菜不舞：先敬其师，后学其艺", 9, LG)
    s.save("lj554a-shi-cai-he-wu")


# 555 圭璧易牲：牲牌退，圭璧进
def f555():
    s = S()
    s.t(380, 76, "祀不用牺牲，用圭璧，更皮币", 10, LG)
    for i, y in enumerate((186, 224, 262)):
        s.rc(110, y, 78, 30, BR, sw=0.9)
        s.t(149, y + 20, "牲", 9, LG)
        s.ln(116, y + 4, 182, y + 26, LG, 1.1)
    s.t(149, 312, "不用", 9, LG)
    s.arrowh(200, 268, 240, BR, 1.0)
    # 圭
    s.pg("M 300 296 L 326 296 L 326 212 L 313 196 L 300 212 Z", OCH, sw=1.2)
    s.t(313, 314, "圭", 9, OCH)
    # 璧
    s.ring(420, 240, 40, OCH, 1.3)
    s.ring(420, 240, 16, OCH, 0.9)
    s.t(420, 314, "璧", 9, OCH)
    s.rc(534, 214, 52, 40, BR, sw=1.0)
    s.ln(546, 218, 546, 250, BR, 0.7)
    s.ln(560, 218, 560, 250, BR, 0.7)
    s.ln(574, 218, 574, 250, BR, 0.7)
    s.t(560, 272, "皮币", 9, LG)
    s.t(380, 356, "古以玉帛而已：去牲非降格，是返本", 9, LG)
    s.save("lj555a-gui-bi-yi-sheng")


# 556 三令三应：四层横带，箭头下贯
def f556():
    s = S()
    s.t(380, 74, "仲春行秋令·行冬令·行夏令", 10, LG)
    rows = ((120, "行秋令：大水·寒气·寇戎"), (186, "行冬令：阳不胜·麦不熟·相掠"),
            (252, "行夏令：大旱·暖早·虫螟"))
    for i, (y, txt) in enumerate(rows):
        s.rc(160, y, 440, 40, OCH if i == 0 else BR, sw=1.3 if i == 0 else 0.9)
        s.t(380, y + 25, txt, 9, INK)
    for y in (162, 228):
        s.arrow(380, y, y + 22, BR, 0.9)
    s.t(620, 144, "酉气", 8, LG)
    s.t(620, 210, "子气", 8, LG)
    s.t(620, 276, "午气", 8, LG)
    s.t(380, 356, "失令之气越位而乘：按同类而召", 9, LG)
    s.t(380, 382, "夏令行人已自乱，故不书人灾", 9, LG)
    s.save("lj556a-san-ling-san-ying")


# 557 星牛定中：七星与牵牛，各一中线
def f557():
    s = S()
    s.t(380, 76, "昏七星中，旦牵牛中", 10, LG)
    s.ln(250, 120, 250, 320, LINE, 1.0, "4,4")
    for i in range(7):
        s.dot(250, 150 + i * 24, 3.0, BR)
    s.t(250, 106, "七星", 10, LG)
    s.ln(530, 120, 530, 320, LINE, 1.0, "4,4")
    for i in range(4):
        s.dot(490 + i * 26, 200, 3.0, BR)
    for i in range(2):
        s.dot(560, 224 + i * 26, 3.0, BR)
    s.t(530, 106, "牵牛", 10, LG)
    s.t(250, 344, "南方之宿", 9, LG)
    s.t(530, 344, "北方之宿", 9, LG)
    s.t(380, 372, "日在胃：三月节，昏旦各举一正宿", 9, LG)
    s.save("lj557a-xing-niu-ding-zhong")


# 558 姑洗修洁：盆水涤物，三律牌在侧
def f558():
    s = S()
    s.t(380, 76, "姑洗：阳气洗物，姑洁之也", 10, LG)
    s.pg("M 180 250 Q 186 300 240 300 Q 294 300 300 250 Z", BR, sw=1.1)
    s.ln(180, 250, 300, 250, BR, 1.1)
    s.ln(196, 268, 284, 268, OCH, 0.9)       # 水
    s.t(240, 322, "修絜百物", 9, LG)
    s.body(360, 210, 330, arm_l=(-30, 26), arm_r=(34, 30))
    s.ln(326, 238, 300, 252, BR, 1.0)
    s.t(360, 188, "涤者", 9, LG)
    for i, (y, name) in enumerate(((180, "大蔟"), (216, "夹锺"), (252, "姑洗"))):
        k = OCH if name == "姑洗" else BR
        s.rc(520, y, 90, 28, k, sw=1.3 if name == "姑洗" else 0.9)
        s.t(565, y + 19, name, 9, OCH if name == "姑洗" else INK)
    s.t(565, 306, "考神纳宾", 9, LG)
    s.t(380, 368, "三春同德，一季三律：种·助·洁", 9, LG)
    s.save("lj558a-gu-xi-xiu-jie")


if __name__ == "__main__":
    f549(); f550(); f551(); f552(); f553(); f554(); f555(); f556(); f557(); f558()
    print("story done")
