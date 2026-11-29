# -*- coding: utf-8 -*-
"""v0.1.94 批（LJ709-LJ718）图一·故事图"""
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
        self.ln(x + r, y - r, x - r, y + r, c, 1.2)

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


def f709a():
    s = S()
    s.t(380, 58, "天子居玄堂左个：北堂西偏", 12, INK)
    s.rc(180, 150, 400, 170, BR, sw=1.3)
    for k in (1, 2):
        s.ln(180 + k * 133, 150, 180 + k * 133, 320, BR, 1.0)
    s.ln(180, 236, 580, 236, BR, 1.0)
    s.t(380, 138, "北：玄堂", 9, BR)
    s.t(246, 344, "东偏", 9, LG)
    s.t(380, 344, "大室", 9, LG)
    s.t(514, 344, "西偏", 9, OCH)
    s.ring(514, 274, 14, OCH, 1.3)
    s.dot(514, 274, 2.2, OCH)
    s.t(514, 302, "孟冬居此", 9, OCH)
    s.t(380, 384, "一季三室，十二月九室：空间是时间的刻度", 9, LG)
    s.save("lj709a-xuan-tang-zuo-ge")


def f710a():
    s = S()
    s.t(380, 58, "立冬之日，迎冬于北郊", 12, INK)
    s.ln(160, 320, 600, 320, BR, 1.6)
    for k in range(6):
        s.ln(170 + k * 72, 320, 170 + k * 72, 304, BR, 1.1)
    s.t(380, 344, "国", 9, BR)
    s.t(200, 250, "城", 9, LG, "start")
    # 北郊：上方
    s.ln(240, 130, 520, 130, OCH, 1.2, "6 4")
    s.t(380, 116, "北郊之兆", 9, OCH)
    s.ring(380, 162, 12, OCH, 1.3)
    s.t(380, 162 + 4, "帝", 10, OCH)
    s.body(300, 190, 320)
    s.body(460, 190, 320)
    s.arr(380, 182, 380, 216, BR, 0.9)
    s.t(196, 182, "三公九卿", 9, BR)
    s.t(380, 300, "先三日太史谒：斋", 9, BR)
    s.t(380, 384, "礼总是先事：斋有三日之期", 9, LG)
    s.save("lj710a-ying-dong-bei-jiao")


def f711a():
    s = S()
    s.t(380, 58, "衅龟筴，审卦吉凶", 12, INK)
    s.rc(150, 160, 180, 140, BR, sw=1.3)
    s.t(240, 148, "龟·筴", 9, BR)
    s.dot(210, 230, 4.0, OCH)
    s.dot(240, 230, 4.0, OCH)
    s.dot(270, 230, 4.0, OCH)
    s.t(240, 268, "血涂三处", 9, OCH)
    s.rc(450, 200, 180, 100, BR, sw=1.1)
    s.t(540, 188, "卦", 9, BR)
    for k in range(3):
        s.ln(490, 226 + k * 24, 590, 226 + k * 24, LG, 1.0)
    s.t(540, 284, "只审·不衅", 9, BR)
    s.t(240, 344, "兆之繇文亦涂", 9, BR)
    s.t(380, 384, "象比数贵：龟可衅而筮只可审", 9, LG)
    s.save("lj711a-xin-gui-shen-gua")


def f712a():
    s = S()
    s.t(380, 58, "察阿党，则罪无有掩蔽", 12, INK)
    s.ln(140, 130, 620, 130, BR, 1.4)
    s.t(380, 116, "上听", 9, BR)
    s.rc(300, 190, 160, 74, OCH, fill="#EFEAE0", sw=1.3)
    s.t(380, 222, "吏", 13, OCH)
    s.t(380, 248, "私恩曲桡", 9, BR)
    s.ring(240, 296, 12, INK)
    s.ring(520, 296, 12, INK)
    s.t(240, 330, "罪", 9, INK)
    s.t(520, 330, "罪", 9, INK)
    s.ln(360, 130, 360, 190, OCH, 1.0)
    s.t(320, 168, "掩", 9, OCH)
    s.t(380, 380, "罪的隐现不决于罪，决于吏", 9, LG)
    s.save("lj712a-cha-a-dang")


def f713a():
    s = S()
    s.t(380, 58, "天子始裘，闭塞而成冬", 12, INK)
    s.body(150, 170, 330, arm_l=(-16, 26), arm_r=(16, 26))
    s.pg("M 128 200 Q 150 184 172 200", BR, sw=1.2)
    s.pg("M 126 232 Q 150 214 174 232", BR, sw=1.2)
    s.t(150, 352, "始裘", 9, BR)
    # 屋：门闭、窗塞
    s.rc(330, 180, 280, 150, BR, sw=1.1)
    s.ln(470, 180, 470, 330, BR, 1.0)
    s.ln(330, 254, 470, 254, OCH, 1.3)
    s.t(400, 272, "门可闭", 9, OCH)
    s.rc(500, 196, 120, 44, LG, sw=1.0, dash="4 3")
    s.ln(500, 218, 620, 218, LG, 1.2)
    s.t(560, 264, "窗可塞", 9, LG)
    s.arr(240, 150, 240, 110, OCH, 0.9)
    s.t(240, 100, "气上腾", 9, OCH)
    s.arr(700, 250, 700, 290, BR, 0.9)
    s.t(690, 306, "气下降", 9, BR)
    s.t(380, 384, "十六字之令，落到门窗两件小事", 9, LG)
    s.save("lj713a-tian-qi-shang-teng")


def f714a():
    s = S()
    s.t(380, 58, "谨盖藏，循行积聚", 12, INK)
    s.pg("M 170 330 L 170 250 Q 250 196 330 250 L 330 330", BR, sw=1.2)
    s.ln(170, 282, 330, 282, LINE, 1.0)
    s.t(250, 348, "囷仓：守", 9, BR)
    s.t(250, 176, "盖", 9, OCH)
    # 柴束
    for k in range(5):
        s.ln(470 + k * 22, 330, 476 + k * 22, 268, BR, 1.0)
    s.ln(462, 290, 570, 290, OCH, 1.2)
    s.t(516, 348, "刍禾薪蒸", 9, OCH)
    s.body(660, 200, 330)
    s.t(660, 348, "司徒巡", 9, BR)
    s.arr(630, 240, 596, 240, BR, 0.9)
    s.t(380, 384, "收与藏是两道手续：守其已成，巡其未收", 9, LG)
    s.save("lj714a-jin-gai-cang")


def f715a():
    s = S()
    s.t(380, 58, "坏城郭：坏者，益也", 12, INK)
    s.ln(120, 250, 640, 250, BR, 1.6)
    s.ln(120, 292, 640, 292, BR, 1.6)
    s.ln(120, 250, 120, 292, BR, 1.0)
    s.ln(640, 250, 640, 292, BR, 1.0)
    for k in range(7):
        s.ln(140 + k * 80, 250, 140 + k * 80, 232, BR, 1.1)
    s.ln(120, 214, 640, 214, OCH, 1.0, "6 4")
    s.t(380, 202, "新增之厚", 9, OCH)
    s.t(380, 268, "旧址", 9, LG)
    s.arr(660, 292, 660, 250, BR, 0.9)
    s.t(380, 384, "培厚而非毁坏：字不变，义反转", 9, LG)
    s.save("lj715a-huai-cheng-guo")


def f716a():
    s = S()
    s.t(380, 58, "饬丧纪：衣、棺、土", 12, INK)
    s.pg("M 170 330 L 230 200 L 530 200 L 590 330", BR, sw=1.3)
    s.t(380, 348, "丘垄：大小高卑", 9, BR)
    s.rc(258, 224, 244, 96, BR, sw=1.1)
    s.t(624, 250, "棺：厚薄", 9, BR, "start")
    s.rc(286, 244, 188, 56, OCH, fill="#EFEAE0", sw=1.0)
    s.t(624, 282, "衣：袭敛", 9, OCH, "start")
    s.ring(380, 272, 8, INK, 1.0)
    s.t(380, 300, "身", 8, LG)
    s.t(380, 384, "冬主藏，故冬正丧：把「死」纳入「藏」的时令", 9, LG)
    s.save("lj716a-chi-sang-ji")


def f717a():
    s = S()
    s.t(380, 58, "命工师效功，物勒工名", 12, INK)
    s.body(190, 180, 330, arm_l=(-16, 24), arm_r=(30, 4))
    s.t(190, 352, "工师", 9, BR)
    s.rc(340, 190, 200, 120, BR, sw=1.2)
    for k in range(3):
        s.ln(370, 222 + k * 30, 470, 222 + k * 30, LG, 1.0)
    s.t(520, 226, "名", 9, OCH, "start")
    s.t(380, 164, "器", 9, BR)
    s.rc(590, 230, 90, 80, BR, sw=1.0)
    s.ln(600, 262, 670, 262, BR, 1.0)
    for k in range(4):
        s.ln(604 + k * 16, 258, 604 + k * 16, 266, BR, 0.9)
    s.t(635, 292, "度程", 9, BR)
    s.t(590, 220, "", 9, BR)
    s.t(380, 384, "器坏而名在：责任落到人，不落到制度", 9, LG)
    s.save("lj717a-ming-gong-shi-xiao-gong")


def f718a():
    s = S()
    s.t(380, 58, "大饮烝：饮于太学，以正齿位", 12, INK)
    s.pg("M 200 320 L 200 210 L 300 168 L 400 210 L 400 320", BR, sw=1.2)
    s.t(300, 344, "太学", 9, BR)
    s.rc(250, 240, 100, 80, BR, sw=1.0)
    s.t(300, 268, "公堂", 9, LG)
    # 酒器：壶
    s.pg("M 520 320 L 528 268 Q 520 252 528 240 L 572 240 Q 580 252 572 268 L 580 320", BR, sw=1.2)
    s.ln(510, 320, 590, 320, BR, 1.2)
    s.t(550, 344, "牲体为俎", 9, OCH)
    s.t(550, 224, "朋酒", 9, BR)
    # 齿位：等差座次
    for k in range(4):
        s.dot(620 + k * 28, 300 - k * 6, 3.0, OCH if k else BR)
    s.t(660, 344, "齿位", 9, BR)
    s.t(380, 384, "酒是手段，次序是目的", 9, LG)
    s.save("lj718a-da-yin-zheng")


for fn in (f709a, f710a, f711a, f712a, f713a, f714a, f715a, f716a, f717a, f718a):
    fn()
print("story done 10")
