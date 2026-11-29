# -*- coding: utf-8 -*-
"""v0.1.79 批（LJ559–LJ568）图一·故事图：内联 SVG，输出 book/story/*.html"""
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


# 559 桐华鼠化：桐一枝开，鼠穴开，鸟成于空
def f559():
    s = S()
    s.t(380, 62, "桐始华，田鼠化为鴽", 12, INK)
    # 桐：干与枝
    s.ln(150, 330, 150, 210, INK, 1.4)
    s.ln(150, 250, 116, 214, BR, 1.0)
    s.ln(150, 232, 184, 200, BR, 1.0)
    s.ln(150, 214, 130, 186, BR, 0.9)
    for (x, y) in ((112, 210), (186, 196), (128, 182), (152, 202)):
        s.ring(x, y, 4, OCH, 0.9)
    s.t(150, 352, "桐", 9, LG)
    # 鼠穴
    s.pg("M 340 330 Q 380 356 420 330", BR, sw=1.0)
    s.arrowh(416, 494, 296, BR, 0.9)
    s.t(380, 352, "田鼠", 9, LG)
    # 鴽
    s.pg("M 500 258 Q 520 236 540 258", BR, sw=1.0)
    s.pg("M 540 258 Q 560 236 580 258", BR, sw=1.0)
    s.ring(540, 246, 4, INK, 1.0)
    s.ln(540, 256, 540, 270, INK, 1.0)
    s.t(540, 300, "鴽", 9, LG)
    s.t(540, 316, "化者，越类而改", 9, LG)
    # 虹与萍，作旁注
    s.pg("M 60 120 Q 90 150 120 120", BR, sw=0.9, dash="3,3")
    s.t(90, 106, "虹始见", 9, LG)
    s.pg("M 656 286 Q 672 276 688 286", LINE, sw=0.9)
    s.pg("M 656 300 Q 672 290 688 300", LINE, sw=0.9)
    s.t(672, 320, "萍始生", 9, LG)
    s.save("lj559a-tong-hua-shu-hua")


# 560 青阳右个：一堂三格，居在最南一格
def f560():
    s = S()
    s.t(380, 62, "天子居青阳右个", 12, INK)
    s.rc(150, 186, 470, 144, BR, sw=1.1)
    s.ln(307, 186, 307, 330, BR, 0.9, "4,3")
    s.ln(464, 186, 464, 330, BR, 0.9, "4,3")
    s.rc(464, 186, 156, 144, OCH, sw=1.4)
    s.body(542, 214, 330, (-16, 18), (16, 14))
    s.t(228, 176, "左个", 9, LG)
    s.t(386, 176, "大庙", 9, LG)
    s.t(542, 176, "右个", 9, LG)
    s.arrowh(238, 440, 158, BR, 0.9)
    s.t(238, 148, "北", 9, LG)
    s.t(440, 148, "南", 9, LG)
    s.t(380, 352, "一季三居，由北而南；七事不改", 9, LG)
    s.save("lj560a-qing-yang-you-ge")


# 561 荐鞠衣：人持衣，置于神坐之上
def f561():
    s = S()
    s.t(380, 62, "天子荐鞠衣于先帝", 12, INK)
    s.body(190, 190, 330, (-14, 24), (48, 8))
    s.rc(238, 206, 46, 52, OCH, sw=1.1)
    s.t(261, 236, "鞠衣", 9, INK)
    s.rc(400, 236, 110, 94, BR, sw=1.1)
    s.ring(455, 264, 16, BR, 1.0)
    s.t(455, 268, "先帝", 9, LG)
    s.arrowh(292, 392, 240, BR, 1.0)
    s.t(330, 226, "荐", 9, LG)
    s.t(455, 306, "神坐", 9, LG)
    s.t(380, 356, "荐者陈衣，不进牲——为蚕求福", 9, LG)
    s.save("lj561a-jian-ju-yi")


# 562 覆舟简阅：一正一反，两舟相验
def f562():
    s = S()
    s.t(380, 62, "五覆五反，乃告备具", 12, INK)
    # 正舟
    s.pg("M 130 262 Q 210 306 290 262", BR, sw=1.2)
    s.ln(124, 262, 296, 262, BR, 1.0)
    s.ln(150, 262, 150, 240, BR, 0.9)
    s.t(210, 300, "正", 9, LG)
    # 反舟
    s.pg("M 470 262 Q 550 218 630 262", BR, sw=1.2)
    s.ln(464, 262, 636, 262, BR, 1.0)
    s.t(550, 292, "反", 9, LG)
    # 弧箭头
    s.pg("M 320 268 Q 380 216 448 262", BR, sw=0.9, dash="4,3")
    s.pg("M 448 256 L 460 262 L 448 270", BR, sw=0.9)
    s.t(380, 210, "覆其底，复其正", 9, LG)
    s.t(380, 352, "五过乃告备具——非礼数，是验法", 9, LG)
    s.save("lj562a-fu-zhou-jian-wei")


# 563 开仓发库：仓与库皆门开，物外流
def f563():
    s = S()
    s.t(380, 62, "发仓廪，开府库，周天下", 12, INK)
    # 仓：方身加折顶
    s.pg("M 96 200 L 176 168 L 256 200", BR, sw=1.1)
    s.rc(96, 200, 160, 130, BR, sw=1.1)
    s.ln(176, 200, 176, 330, LINE, 0.8, "3,3")
    s.t(176, 246, "仓廪", 10, INK)
    # 库
    s.rc(330, 200, 140, 130, BR, sw=1.1)
    s.t(400, 246, "府库", 10, INK)
    # 物出
    for y in (236, 258, 280):
        s.arrowh(476, 556, y, BR, 0.9)
    for i, y in enumerate((236, 258, 280)):
        s.dot(536, y, 2.4, OCH)
    s.t(600, 262, "币帛", 9, LG)
    s.body(628, 200, 330, (-14, 22), (10, 26))
    s.t(176, 300, "谷米", 9, LG)
    s.t(400, 300, "财", 9, LG)
    s.t(380, 356, "物既散，政亦散：不可以内", 9, LG)
    s.save("lj563a-kai-cang-fa-ku")


# 564 修隄通沟：隄、沟、路三事在野
def f564():
    s = S()
    s.t(380, 62, "修利隄防，道达沟渎，开通道路", 12, INK)
    # 隄
    s.pg("M 80 330 L 104 232 L 196 232 L 220 330", BR, sw=1.1)
    s.t(150, 218, "隄", 9, LG)
    # 沟
    s.ln(260, 262, 470, 262, BR, 1.0)
    s.ln(260, 296, 470, 296, BR, 1.0)
    s.ln(262, 279, 468, 279, LINE, 0.8, "3,3")
    s.t(365, 279, "沟渎", 9, LG)
    # 路：沟上一线
    s.ln(260, 248, 470, 248, BR, 0.9, "5,3")
    s.t(365, 234, "沟上有路", 9, LG)
    # 巡者
    s.body(600, 200, 330, (-16, 20), (26, 4))
    s.t(600, 168, "司空循行", 9, LG)
    s.t(380, 356, "时雨将降：先治其受", 9, LG)
    s.save("lj564a-xiu-di-tong-gou")


# 565 躬桑东向：后妃采桑，器具备于侧
def f565():
    s = S()
    s.t(380, 62, "后妃亲东乡躬桑", 12, INK)
    s.ln(560, 330, 560, 190, INK, 1.4)
    s.ln(560, 240, 522, 206, BR, 1.0)
    s.ln(560, 214, 596, 186, BR, 1.0)
    for (x, y) in ((518, 202), (600, 182), (560, 196), (576, 210)):
        s.ring(x, y, 4, OCH, 0.9)
    s.t(560, 352, "桑", 9, LG)
    s.body(430, 190, 330, (-30, 20), (100, 18))
    s.rc(330, 292, 44, 30, BR, sw=1.0)
    s.t(352, 282, "筐", 9, LG)
    s.arrowh(300, 356, 150, BR, 0.9)
    s.t(366, 142, "东", 9, LG)
    s.t(430, 176, "后妃", 9, LG)
    s.t(380, 372, "曲·植·籧·筐：养蚕之器先具", 9, LG)
    s.save("lj565a-gong-sang-dong-xiang")


# 566 工师审库：五库并列，工师点数
def f566():
    s = S()
    s.t(380, 62, "审五库之量，毋或不良", 12, INK)
    for i, x in enumerate((120, 216, 312, 408, 504)):
        s.rc(x, 176, 76, 76, OCH if i == 0 else BR, sw=1.1)
        s.t(x + 38, 220, ["金铁", "皮革筋", "角齿", "羽箭干", "脂胶丹漆"][i], 8, INK)
    s.body(650, 190, 330, (-22, 24), (18, 10))
    s.t(650, 176, "工师", 9, LG)
    s.ln(626, 210, 584, 214, INK, 1.0)
    s.t(380, 300, "量者，物善恶之旧法", 9, LG)
    s.t(380, 356, "毋悖于时——逆气则器不牢", 9, LG)
    s.save("lj566a-gong-shi-shen-wu-ku")


# 567 大合乐：众工并立，八音一合
def f567():
    s = S()
    s.t(380, 62, "大合乐，天子亲往视之", 12, INK)
    for x in (170, 240, 310, 380, 450):
        s.ln(x, 210, x, 330, INK, 1.1)
        s.ring(x, 198, 7, INK, 1.0)
        s.ln(x, 218, x - 14, 244, BR, 0.9)
        s.ln(x, 218, x + 14, 244, BR, 0.9)
    s.pg("M 150 160 Q 310 132 470 160", BR, sw=1.0, dash="3,3")
    s.t(310, 122, "八音俱作", 9, LG)
    s.body(560, 200, 330, (-14, 22), (14, 18))
    s.ln(560, 212, 540, 196, INK, 1.0)
    s.t(560, 186, "天子亲视", 9, LG)
    s.t(310, 356, "助阳达物，风化天下", 9, LG)
    s.save("lj567a-da-he-yue")


# 568 合牛逐疠：左栏游牝，右门磔攘
def f568():
    s = S()
    s.t(380, 62, "合累牛腾马，命国难磔攘", 12, INK)
    # 左：栏，牝在此
    s.ln(120, 330, 120, 208, BR, 1.1)
    s.ln(240, 330, 240, 208, BR, 1.1)
    s.ln(112, 214, 248, 214, BR, 1.1)
    s.dot(180, 268, 5, INK)
    s.t(180, 240, "牝", 9, LG)
    s.arrowh(256, 340, 268, BR, 1.0)
    s.t(296, 250, "就牡", 9, LG)
    # 中：厩（牡在厩）
    s.rc(344, 220, 96, 110, BR, sw=1.1)
    s.dot(392, 268, 6, INK)
    s.t(392, 240, "厩", 9, LG)
    # 右：九门之一，磔
    s.rc(520, 196, 150, 134, BR, sw=1.1)
    s.rc(566, 236, 58, 94, OCH, sw=1.4)
    s.dot(595, 300, 4, OCH)
    s.t(595, 322, "磔", 9, LG)
    s.t(380, 356, "一育一逐：春气于此毕", 9, LG)
    s.save("lj568a-he-niu-zhu-li")


for fn in (f559, f560, f561, f562, f563, f564, f565, f566, f567, f568):
    fn()
print("story done")
