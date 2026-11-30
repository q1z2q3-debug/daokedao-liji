# -*- coding: utf-8 -*-
"""v0.1.145 批（LJ1211-LJ1220）图一·故事图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import P, INK, OCH, BR, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "book", "story")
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

    def dot(self, x, y, r=3.0, c=INK):
        self.b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

    def ring(self, x, y, r=8, c=INK, sw=1.1):
        self.b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{sw}"/>')

    def xmark(self, x, y, r=7, c=OCH):
        self.ln(x - r, y - r, x + r, y + r, c, 1.2)
        self.ln(x - r, y + r, x + r, y - r, c, 1.2)

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-family="{FONT}">{s}</text>')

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


def f1211a():
    s = S()
    s.t(380, 56, "適子、庶子，祇事宗子、宗妇", 15, INK)
    s.t(380, 84, "富贵在宗子门前失效", 10, LG)
    s.rc(60, 110, 240, 150, INK, "none", 1.0)
    s.t(180, 134, "门外", 9, LG)
    for i in range(4):
        s.rc(90 + i * 50, 168, 34, 22, LG, "none", 0.8)
        s.t(107 + i * 50, 183, "车", 7, LG)
    s.rc(470, 110, 230, 150, OCH, "none", 1.0)
    s.t(585, 134, "宗子之家", 10, OCH)
    s.t(585, 168, "以寡约入", 9, LG)
    s.rc(510, 190, 150, 46, BR, "none", 0.9)
    s.t(585, 212, "献其上", 9, BR)
    s.t(585, 230, "服用其次", 7, LG)
    s.arr(302, 172, 466, 172, BR, 1.0)
    s.t(384, 158, "舍于外", 8, LG)
    s.t(380, 296, "不敢以贵富加于父兄宗族", 9, BR)
    s.t(380, 316, "收族不靠权势，靠让", 9, OCH)
    s.save("lj1211a-zong-zi")


def f1212a():
    s = S()
    s.t(380, 56, "饭：六种与两种收法", 15, INK)
    s.t(380, 84, "同是饭，怎么收就是两样东西", 10, LG)
    for i, w in enumerate(("黍", "稷", "稻", "粱", "白黍", "黄粱")):
        x = 130 + i * 100
        s.ring(x, 150, 22, INK, 1.0)
        s.t(x, 155, w, 10, INK)
    s.ln(90, 200, 670, 200, LG, 0.9, "6 4")
    s.rc(180, 222, 180, 60, INK, "none", 1.0)
    s.t(270, 246, "稰", 11, INK)
    s.t(270, 268, "孰获", 8, LG)
    s.rc(400, 222, 180, 60, OCH, "none", 1.0)
    s.t(490, 246, "穛", 11, OCH)
    s.t(490, 268, "生获　敛缩", 8, LG)
    s.t(380, 310, "诸侯四簋；天子加麦、蓏为六", 9, BR)
    s.save("lj1212a-fan")


def f1213a():
    s = S()
    s.t(380, 56, "膳：庶羞二十豆", 15, INK)
    s.t(380, 84, "数得清，才看得见等第", 10, LG)
    for r in range(5):
        for c in range(4):
            x = 220 + c * 80
            y = 120 + r * 34
            s.ring(x, y, 11, OCH if r == 4 else INK, 1.0)
            s.t(x, y + 4, str(r * 4 + c + 1), 7, LG)
    s.t(140, 254, "上大夫", 9, BR, 'end')
    s.t(620, 254, "二十豆", 9, BR, 'start')
    s.t(380, 288, "以《公食大夫礼》校：删一「醢」，改「迟」为「鴽」", 9, LG)
    s.t(380, 310, "注家当着经文改字", 9, OCH)
    s.save("lj1213a-shan")


def f1214a():
    s = S()
    s.t(380, 56, "饮：重醴，清糟陪设", 15, INK)
    s.t(380, 84, "一种酒，做出两种待法", 10, LG)
    rows = [("稻醴", 132), ("黍醴", 194), ("粱醴", 256)]
    for a, y in rows:
        s.t(190, y + 4, a, 10, INK, 'end')
        s.ring(240, y, 12, INK, 1.0)
        s.t(240, y + 4, "清", 7, LG)
        s.ring(300, y, 12, OCH, 1.0)
        s.t(300, y + 4, "糟", 7, OCH)
    s.t(380, 210, "清：泲　糟：醇", 9, LG)
    s.t(380, 292, "以酏为醴・黍酏・浆・水・醷・滥", 9, BR)
    s.t(380, 316, "滥即凉，醷为梅浆", 9, OCH)
    s.save("lj1214a-yin")


def f1215a():
    s = S()
    s.t(380, 56, "酒：清、白", 15, INK)
    s.t(380, 84, "两个字，三种酒", 10, LG)
    s.rc(180, 130, 120, 90, INK, "none", 1.0)
    s.t(240, 160, "清", 12, INK)
    s.t(240, 186, "清酒", 8, LG)
    s.rc(360, 130, 110, 90, OCH, "none", 1.0)
    s.t(415, 160, "白", 12, OCH)
    s.rc(500, 132, 110, 42, OCH, "none", 0.9)
    s.t(555, 158, "事酒", 8, OCH)
    s.rc(500, 178, 110, 42, OCH, "none", 0.9)
    s.t(555, 204, "昔酒", 8, OCH)
    s.t(380, 264, "配清则三酒", 9, LG)
    s.t(380, 296, "无五齐：五齐是祭祀所用", 9, BR)
    s.t(380, 316, "读清单，也要读它省掉的", 9, OCH)
    s.save("lj1215a-jiu")


def f1216a():
    s = S()
    s.t(380, 56, "羞：糗饵、粉酏", 15, INK)
    s.t(380, 84, "六个字，注家走得比经文远", 10, LG)
    steps = [("疑", "此记似脱", 104), ("证", "引《周礼》羞笾羞豆", 172), ("改", "酏当为餰・以稻米狼臅膏为之", 240)]
    for i, (a, b, y) in enumerate(steps):
        s.rc(180, y, 90, 44, OCH if i == 2 else INK, "none", 1.0)
        s.t(225, y + 29, a, 11, OCH if i == 2 else INK)
        s.t(292, y + 29, b, 9, LG, 'start')
        if i < 2:
            s.arr(225, y + 46, 225, y + 64, BR, 0.8)
    s.t(380, 316, "改字不是猜，是推；每一步都写在明面上", 9, BR)
    s.save("lj1216a-xiu")


def f1217a():
    s = S()
    s.t(380, 56, "食：三组配法", 15, INK)
    s.t(380, 84, "一饭一羹一酱，配得准才叫食", 10, LG)
    rows = [("蓏食", "蜗醢", "雉羹", 122), ("麦食", "脯羹", "鸡羹", 178), ("析稌", "犬羹", "兔羹", 234)]
    for a, b, c, y in rows:
        s.rc(130, y, 130, 40, INK, "none", 0.9)
        s.t(195, y + 25, a, 9, INK)
        s.rc(290, y, 130, 40, BR, "none", 0.9)
        s.t(355, y + 25, b, 9, BR)
        s.rc(450, y, 130, 40, OCH, "none", 0.9)
        s.t(515, y + 25, c, 9, OCH)
    s.t(380, 292, "和糁不蓼：加米屑，减辛菜", 9, LG)
    s.t(380, 316, "味道的规矩，也写在「不」字上", 9, OCH)
    s.save("lj1217a-shi")


def f1218a():
    s = S()
    s.t(380, 56, "四濡，一个「实蓼」", 15, INK)
    s.t(380, 84, "变化里留一个定数", 10, LG)
    for i, (w, x) in enumerate((("濡豚", 150), ("濡鸡", 290), ("濡鱼", 430), ("濡鳖", 570))):
        s.rc(x - 55, 122, 110, 76, INK, "none", 1.0)
        s.t(x, 148, w, 10, INK)
        s.t(x, 172, "包苦" if i == 0 else ("卵酱" if i == 2 else "醢酱"), 8, LG)
        s.t(x, 190, "实蓼", 9, OCH)
    s.ln(90, 224, 670, 224, LG, 0.9, "6 4")
    s.t(380, 256, "腶脩蚳醢・脯羹兔醢・麋肤鱼醢", 9, BR)
    s.t(380, 282, "鱼脍芥酱・麋腥醢酱・桃诸梅诸卵盐", 9, BR)
    s.t(380, 316, "疏自承「其馔则乱」", 9, LG)
    s.save("lj1218a-ru")


def f1219a():
    s = S()
    s.t(380, 56, "食齐视春时：温凉比四时", 15, INK)
    s.t(380, 84, "冷热也进秩序", 10, LG)
    cells = [("食", "春・温", 152), ("羹", "夏・热", 272), ("酱", "秋・凉", 472), ("饮", "冬・寒", 592)]
    for a, b, x in cells:
        s.rc(x - 48, 112, 96, 56, OCH if a == "饮" else INK, "none", 1.0)
        s.t(x, 136, a, 10, OCH if a == "饮" else INK)
        s.t(x, 158, b, 8, LG)
    s.t(380, 196, "春多酸　夏多苦　秋多辛　冬多咸", 9, BR)
    s.t(380, 222, "调以滑甘", 9, OCH)
    s.t(380, 262, "牛宜稌・羊宜黍・豕宜稷", 8, LG)
    s.t(380, 284, "犬宜粱・雁宜麦・鱼宜蓏", 8, LG)
    s.t(380, 316, "四时与物性，两套坐标同时用", 9, BR)
    s.save("lj1219a-shi-qi")


def f1220a():
    s = S()
    s.t(380, 56, "春宜羔豚，膳膏芗", 15, INK)
    s.t(380, 84, "和，有时是靠制", 10, LG)
    rows = [("春", "羔豚", "牛膏・芗", 112), ("夏", "腒鱐", "犬膏・臊", 162), ("秋", "犊麛", "鸡膏・腥", 212), ("冬", "鲜羽", "羊膏・膻", 262)]
    for a, b, c, y in rows:
        s.t(150, y + 4, a, 11, INK, 'end')
        s.rc(180, y - 18, 130, 34, INK, "none", 0.9)
        s.t(245, y + 4, b, 9, INK)
        s.arr(316, y - 1, 356, y - 1, LG, 0.8)
        s.t(366, y + 4, c, 9, OCH, 'start')
    s.t(380, 316, "为其大盛，煎以休废之膏，节其气", 9, BR)
    s.save("lj1220a-si-shi")


for fn in (f1211a, f1212a, f1213a, f1214a, f1215a,
           f1216a, f1217a, f1218a, f1219a, f1220a):
    fn()
print("done 10 story 145")
