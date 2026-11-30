# -*- coding: utf-8 -*-
"""v0.1.122 批（LJ989-LJ998）图一·故事图"""
import os, sys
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


def f989a():
    s = S()
    s.t(380, 56, "夫礼之初，始诸饮食", 12, INK)
    s.t(380, 84, "礼不从观念起，从一顿饭起", 9, BR)
    s.rc(300, 120, 160, 52, BR, sw=1.1)
    s.t(380, 152, "礼", 13, BR)
    s.arr(380, 172, 380, 214, BR, 1.0)
    s.rc(290, 216, 180, 56, INK, sw=1.0)
    s.t(380, 236, "饮食", 11)
    s.t(380, 262, "祭祀之荐献", 8, LG)
    s.ln(120, 292, 640, 292, LINE, 1.0)
    s.t(240, 314, "人情之礼：起则远矣", 8, LG)
    s.t(540, 314, "祭祀之礼：始诸饮食", 8, OCH)
    s.t(380, 348, "敬要靠物来落", 9, BR)
    s.t(380, 374, "谈文明，先谈吃饭", 9, LG)
    s.save("lj989a-yin-shi-zhi-shi")


def f990a():
    s = S()
    s.t(380, 56, "犹若可以致其敬于鬼神", 12, INK)
    s.t(380, 84, "物到极简，敬仍成立", 9, BR)
    items = (("燔黍", "烧石"), ("污尊", "凿地"), ("抔饮", "手掬"), ("蕢桴", "土块"), ("土鼓", "筑土"))
    for i, (a, b) in enumerate(items):
        x = 140 + i * 120
        s.rc(x - 44, 150, 88, 56, INK, sw=0.9)
        s.t(x, 178, a, 10)
        s.t(x, 196, b, 8, LG)
    s.ln(96, 232, 664, 232, LINE, 1.0)
    s.t(380, 258, "没有釜甑、没有尊、没有杯、没有鼓", 9, LG)
    s.t(380, 288, "鬼神飨德，不飨味", 10, OCH)
    s.t(380, 348, "判准落在心，不落在物", 9, BR)
    s.t(380, 374, "供品的意义在代表的心", 9, LG)
    s.save("lj990a-fan-shu-pou-tun")


def f991a():
    s = S()
    s.t(380, 56, "升屋而号，告曰皋某复", 12, INK)
    s.t(380, 84, "人第一次对死亡说「不」", 9, BR)
    s.rc(290, 212, 180, 88, INK, sw=1.0)
    s.pg("M266 212 L380 148 L494 212", INK, sw=1.2)
    s.body(380, 108, 148)
    s.t(380, 244, "屋", 10, LG)
    s.t(380, 274, "升屋", 8, LG)
    s.arr(404, 124, 520, 134, LINE, 0.9)
    s.t(560, 140, "皋", 14, OCH)
    s.t(600, 168, "某", 14, INK)
    s.t(640, 196, "复", 14, OCH)
    s.t(380, 316, "一声引长，一个名字，一句回来", 9, BR)
    s.t(380, 348, "先做尽，再放手", 9, BR)
    s.t(380, 374, "形式跟着信念走", 9, LG)
    s.save("lj991a-sheng-wu-er-hao")


def f992a():
    s = S()
    s.t(380, 56, "饭腥而苴孰", 12, INK)
    s.t(380, 84, "生米与熟肉，一并放进嘴里", 9, BR)
    s.rc(180, 160, 150, 90, INK, sw=1.0)
    s.t(255, 190, "饭腥", 11)
    s.t(255, 216, "生稻之米", 8, LG)
    s.t(255, 236, "上古未有火化", 8, LG)
    s.rc(430, 160, 150, 90, OCH, sw=1.0)
    s.t(505, 190, "苴孰", 11, OCH)
    s.t(505, 216, "苞裹熟肉", 8, LG)
    s.t(505, 236, "法中古火化之利", 8, LG)
    s.arr(334, 205, 426, 205, LINE, 0.9)
    s.t(380, 288, "含用生，遣奠用熟", 9, BR)
    s.t(380, 318, "一个向后，一个向前", 9, LG)
    s.t(380, 348, "未竟之事最动人", 9, BR)
    s.t(380, 374, "骨架比节目长寿", 9, LG)
    s.save("lj992a-fan-xing-ju-shu")


def f993a():
    s = S()
    s.t(380, 56, "天望而地藏", 12, INK)
    s.t(380, 84, "两种动作，对着人的两种构成", 9, BR)
    s.t(380, 118, "天", 10, LG)
    s.arr(380, 186, 380, 138, BR, 1.0)
    s.t(404, 166, "知气在上·天望招魂", 9, BR, 'start')
    s.ln(90, 200, 670, 200, INK, 1.2)
    s.t(96, 218, "地", 10, LG, 'start')
    s.arr(380, 214, 380, 272, BR, 1.0)
    s.t(404, 252, "体魄则降·地藏葬尸", 9, BR, 'start')
    s.t(380, 300, "因为分了两处，所以要做两件事", 9, LG)
    s.t(380, 348, "仪式是信念的执行", 9, BR)
    s.t(380, 374, "能落实处就落实，不借题谈玄", 9, LG)
    s.save("lj993a-tian-wang-di-cang")


def f994a():
    s = S()
    s.t(380, 56, "死者北首，生者南乡", 12, INK)
    s.t(380, 84, "一条方位之制，各归其位", 9, BR)
    s.ln(90, 230, 670, 230, LINE, 1.0)
    s.t(84, 234, "北", 10, LG, 'start')
    s.t(676, 234, "南", 10, OCH, 'end')
    s.ring(300, 190, 14, INK, 1.2)
    s.t(300, 194, "死", 9, LG)
    s.arr(276, 190, 190, 190, BR, 0.9)
    s.t(240, 214, "首向北", 9, BR)
    s.ring(460, 190, 14, INK, 1.2)
    s.t(460, 194, "生", 9, OCH)
    s.arr(484, 190, 570, 190, OCH, 0.9)
    s.t(524, 214, "乡（向）南", 9, OCH)
    s.t(380, 274, "阴归阴，阳归阳", 9, LG)
    s.t(380, 348, "成对的规矩，比单条更难破", 9, BR)
    s.t(380, 374, "让人看见自己身上的古", 9, LG)
    s.save("lj994a-bei-shou-nan-xiang")


def f995a():
    s = S()
    s.t(380, 56, "未有宫室，未有火化，未有麻丝", 12, INK)
    s.t(380, 84, "三样都缺，人才「未成」", 9, BR)
    s.pg("M120 232 Q170 180 240 232", INK, sw=1.0)
    s.t(180, 252, "营窟·冬", 9, LG)
    s.pg("M300 232 L340 176 L382 232", INK, sw=1.0)
    s.ln(320, 214, 362, 214, LINE, 0.9)
    s.t(340, 252, "橧巢·夏", 9, LG)
    s.ln(440, 210, 620, 210, INK, 0.9)
    s.t(530, 200, "食腥·饮血·茹毛", 9, OCH)
    s.rc(440, 222, 180, 30, LINE, sw=0.9)
    s.t(530, 244, "衣其羽皮", 9, LG)
    s.t(380, 288, "住、食、衣——三样都缺", 9, BR)
    s.t(380, 318, "写尽匮乏，制作才见分量", 9, LG)
    s.t(380, 348, "能把远古与今事类比，才可信", 9, BR)
    s.t(380, 374, "没有技术时，人靠挪动自己", 9, LG)
    s.save("lj995a-ying-ku-ceng-chao")


def f996a():
    s = S()
    s.t(380, 56, "后圣有作，然后修火之利", 12, INK)
    s.t(380, 84, "不是发明，是把已有的火用足", 9, BR)
    for i, nm in enumerate(("范金", "合土", "宫室", "牖户")):
        s.rc(120 + i * 130, 130, 100, 46, (BR if i < 2 else INK), sw=0.9)
        s.t(170 + i * 130, 158, nm, 10)
    s.ln(96, 196, 664, 196, LINE, 0.9)
    for i, nm in enumerate(("炮", "燔", "亨", "炙")):
        x = 200 + i * 120
        s.dot(x, 240, 4, OCH)
        s.t(x, 268, nm, 11, OCH)
    s.t(380, 296, "四种与火相处的方式", 9, LG)
    s.t(380, 348, "进步常在广度，不在有无", 9, BR)
    s.t(380, 374, "有余裕，才有讲究", 9, LG)
    s.save("lj996a-hou-sheng-you-zuo")


def f997a():
    s = S()
    s.t(380, 56, "治其麻丝，以为布帛", 12, INK)
    s.t(380, 84, "一块布，兼济三界", 9, BR)
    s.ln(100, 160, 660, 160, OCH, 1.0)
    s.t(380, 146, "麻 → 丝 → 布 → 帛", 9, OCH)
    for i, nm in enumerate(("养生", "送死", "事鬼神")):
        x = 200 + i * 180
        s.arr(380, 176, x, 240, LINE, 0.9)
        s.rc(x - 56, 244, 112, 44, INK, sw=0.9)
        s.t(x, 272, nm, 10)
    s.t(380, 312, "同一物，不同用", 9, LG)
    s.t(380, 348, "同一样东西兼济三界，是节俭", 9, BR)
    s.t(380, 374, "称谓一升，礼的覆盖面就升", 9, LG)
    s.save("lj997a-zhi-ma-si-wei-bu-bo")


def f998a():
    s = S()
    s.t(380, 56, "玄酒在室，醴醆在户，粢醍在堂，澄酒在下", 12, INK)
    s.t(380, 84, "越古越近内，越今越靠外", 9, BR)
    rows = (("室", "玄酒（水）", "最古"), ("户", "醴、醆", ""), ("堂", "粢、醍", ""), ("下", "澄酒", "最今"))
    for i, (a, b, c) in enumerate(rows):
        y = 120 + i * 46
        s.rc(210, y, 320, 34, (BR if i == 0 else INK), sw=(1.2 if i == 0 else 0.9))
        s.t(226, y + 22, a, 9, LG, 'start')
        s.t(380, y + 22, b, 10, (BR if i == 0 else INK))
        if c:
            s.t(560, y + 22, c, 8, OCH, 'start')
    s.arr(196, 128, 196, 268, LINE, 0.9)
    s.t(182, 200, "尊", 8, LG, 'end')
    s.t(380, 320, "重古略近：尊重落在位置上", 9, OCH)
    s.t(380, 348, "看重视什么，看它放在哪里", 9, BR)
    s.t(380, 374, "空间的排列，可以是时间的排列", 9, LG)
    s.save("lj998a-wu-qi-zhi-chen")


for fn in (f989a, f990a, f991a, f992a, f993a, f994a, f995a, f996a, f997a, f998a):
    fn()
print("story done")
