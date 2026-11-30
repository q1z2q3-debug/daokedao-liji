# -*- coding: utf-8 -*-
"""v0.1.129 批（LJ1059-LJ1068）图一·故事图"""
import os, sys, math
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


def f1059a():
    s = S()
    s.t(380, 56, "迭　相　负　戴", 15, INK)
    s.t(380, 84, "当令者在前，退位者在后", 10, LG)
    names = ("春木", "夏火", "秋金", "冬水")
    for i, nm in enumerate(names):
        x = 132 + i * 152
        s.rc(x - 46, 118, 92, 40, BR if i == 0 else INK, "none", 1.1)
        s.t(x, 143, nm, 10, BR if i == 0 else INK)
    for i in range(3):
        x = 132 + i * 152
        s.arr(x + 54, 160, x + 98, 160, LG, 0.9)
    s.t(380, 190, "木王则水负，火王则木负", 9, LG)
    s.pg("M132 172 Q132 250 300 250", LINE, "none", 1.0, "6 4")
    s.pg("M456 250 Q556 250 556 172", LINE, "none", 1.0, "6 4")
    s.t(380, 274, "更相为始：起点是任意的", 9, BR)
    s.t(380, 304, "负戴不是推翻，是接住前人的重量", 9, LG)
    s.t(380, 348, "没有哪一气能独自当令", 9, BR)
    s.save("lj1059a-die-xiang-jie")


def f1060a():
    s = S()
    s.t(380, 56, "还　相　为　本", 15, INK)
    s.t(380, 84, "十二建：斗柄所指即月", 10, LG)
    for i in range(12):
        x = 116 + i * 47
        s.ln(x, 176, x, 132, INK, 1.0)
        s.t(x, 196, str(i + 1), 8, LG)
    s.rc(116 - 13, 118, 26, 74, BR, "none", 0.9, "5 4")
    s.t(116, 108, "寅", 9, BR)
    s.t(163, 108, "卯", 9, LG)
    s.t(380, 232, "孟春以建寅为本，仲春以建卯为本", 9, BR)
    s.t(380, 264, "本不是排在最前，是当下被依靠的", 9, LG)
    s.t(380, 296, "同一个句式连出五句，是在立柱", 9, LG)
    s.t(380, 348, "自由是在序里的自由", 9, BR)
    s.save("lj1060a-huan-xiang-wei-ben")


def f1061a():
    s = S()
    s.t(380, 56, "还　相　为　宫", 15, INK)
    s.t(380, 84, "十二管各为一次宫，凡六十声", 10, LG)
    for i in range(12):
        x = 108 + i * 46
        h = 30 + (i % 4) * 12
        s.rc(x - 12, 190 - h, 24, h, BR if i == 0 else INK, "none", 0.9)
        s.ln(x, 190, x, 200, LINE, 0.8)
    s.t(108, 216, "宫", 9, BR)
    s.t(380, 244, "黄锺为宫，大吕亦为宫：主音轮换", 9, BR)
    s.t(380, 276, "三分损益：一管的长度定下一管", 9, LG)
    s.t(380, 306, "不是音变了，是立场变了", 9, OCH)
    s.t(380, 348, "能算出来的东西，才谈得上传承", 9, BR)
    s.save("lj1061a-huan-xiang-wei-gong")


def f1062a():
    s = S()
    s.t(380, 56, "四　味　加　二", 15, INK)
    s.t(380, 84, "六和：四时之味各加滑与甘", 10, LG)
    for i, (nm, word) in enumerate((("春", "多酸"), ("夏", "多苦"), ("秋", "多辛"), ("冬", "多咸"))):
        x = 130 + i * 150
        s.rc(x - 48, 118, 96, 62)
        s.t(x, 146, nm, 11, INK)
        s.t(x, 168, word, 9, BR)
    s.rc(180, 204, 120, 36, LINE, "none", 0.8, "5 4")
    s.t(240, 228, "滑", 10, LG)
    s.rc(440, 204, 120, 36, LINE, "none", 0.8, "5 4")
    s.t(500, 228, "甘", 10, LG)
    s.t(380, 260, "六 = 四味 ＋ 滑甘", 10, BR)
    s.t(380, 292, "「多」是偏重，不是只用", 9, LG)
    s.t(380, 348, "顺时不是风雅，是把身体放回四季里", 9, BR)
    s.save("lj1062a-liu-he")


def f1063a():
    s = S()
    s.t(380, 56, "五　色　加　玄", 15, INK)
    s.t(380, 84, "六章：五方之正色，兼天玄", 10, LG)
    for i, nm in enumerate(("青", "赤", "黄", "白", "黑")):
        x = 150 + i * 92
        s.rc(x - 26, 118, 52, 52, INK, "none", 0.9)
        s.t(x, 150, nm, 10)
    s.t(610, 150, "＋", 12, LG)
    s.rc(636, 118, 52, 52, BR, "none", 1.0)
    s.t(662, 150, "玄", 10, BR)
    s.t(380, 200, "玄黑同色，通之则成六", 9, BR)
    s.t(380, 232, "初画曰画，成文曰缋", 9, LG)
    s.t(380, 264, "画土必黄而方，画火必圜", 9, LG)
    s.t(380, 300, "十二月的衣，各以一色为质", 9, BR)
    s.t(380, 348, "人把季节穿在身上", 9, BR)
    s.save("lj1063a-liu-zhang")


def f1064a():
    s = S()
    s.t(380, 56, "天　地　之　心", 15, INK)
    s.t(380, 84, "位在中央，职在动静", 10, LG)
    s.t(380, 126, "天", 10, LG)
    s.t(380, 226, "地", 10, LG)
    s.t(220, 178, "东", 9, LG)
    s.t(540, 178, "西", 9, LG)
    s.ring(380, 176, 26, BR, 1.3)
    s.t(380, 182, "人", 11, BR)
    s.ln(380, 138, 380, 150, LINE, 0.9)
    s.ln(380, 202, 380, 214, LINE, 0.9)
    s.t(380, 256, "如人腹内有心，动静应人", 9, BR)
    s.t(380, 288, "没有人，天地只是运转", 9, LG)
    s.t(380, 320, "有了人，天地才成岁时", 9, BR)
    s.t(380, 348, "人被放在中间，不是为了称王", 9, LG)
    s.save("lj1064a-tian-di-zhi-xin")


def f1065a():
    s = S()
    s.t(380, 56, "味　声　色", 15, INK)
    s.t(380, 84, "食味、别声、被色而生", 10, LG)
    s.ring(380, 196, 56, INK, 1.2)
    s.t(380, 186, "人", 12, INK)
    s.t(380, 210, "五行之端", 8, LG)
    s.arr(180, 130, 330, 168, BR, 1.0)
    s.t(170, 122, "味 · 食", 9, BR)
    s.arr(380, 112, 380, 138, BR, 1.0)
    s.t(380, 104, "声 · 别", 9, BR)
    s.arr(580, 130, 430, 168, BR, 1.0)
    s.t(592, 122, "色 · 被", 9, BR)
    s.t(380, 274, "味可并食，声须分辨，色则披带", 9, BR)
    s.t(380, 306, "听的能力，本质上是分辨力", 9, OCH)
    s.t(380, 348, "一切五行之理，在人身上才有实例", 9, LG)
    s.save("lj1065a-shi-wei-bie-sheng")


def f1066a():
    s = S()
    s.t(380, 56, "十　句　三　重", 15, INK)
    s.t(380, 84, "取象 · 政治 · 征报", 10, LG)
    s.rc(96, 106, 568, 58, LINE, "none", 0.9)
    s.t(380, 128, "天地 · 阴阳 · 四时 · 日星 · 月 · 鬼神 · 五行", 9, INK)
    s.t(380, 150, "取象：七句", 8, LG)
    s.rc(150, 176, 460, 50, LINE, "none", 0.9)
    s.t(380, 198, "礼义为器　人情为田", 9, BR)
    s.t(380, 216, "政治：二句", 8, LG)
    s.rc(280, 238, 200, 44, LINE, "none", 0.9)
    s.t(380, 260, "四灵为畜", 9, BR)
    s.t(380, 276, "征报：一句", 8, LG)
    s.t(380, 306, "有依据，有手段，有回响", 9, BR)
    s.t(380, 348, "礼义是农具，人情是田", 9, BR)
    s.save("lj1066a-shi-ju")


def f1067a():
    s = S()
    s.t(380, 56, "十　句　验　效", 15, INK)
    s.t(380, 84, "每立一条，换回一件能成的事", 10, LG)
    rows = (("天地为本", "物可举"), ("阴阳为端", "情可睹"), ("四时为柄", "事可劝"),
            ("日星为纪", "事可列"), ("月以为量", "功有艺"))
    for i, (a, b) in enumerate(rows):
        y = 112 + i * 34
        s.t(230, y + 14, a, 9, INK, 'end')
        s.arr(244, y + 10, 316, y + 10, LINE, 0.8)
        s.t(330, y + 14, b, 9, BR, 'start')
    for i, (a, b) in enumerate((("鬼神为徒", "事有守"), ("五行为质", "事可复"), ("礼义为器", "事有考"))):
        y = 112 + i * 34
        s.t(600, y + 14, a, 9, INK, 'end')
        s.arr(614, y + 10, 664, y + 10, LINE, 0.8)
        s.t(668, y + 14, b, 8, BR, 'start')
    s.t(380, 300, "劝是自动，不是劝告", 9, OCH)
    s.t(380, 326, "人民是田，圣人是田主", 9, BR)
    s.t(380, 348, "要催的事，多半本来不该那样做", 9, BR)
    s.save("lj1067a-shi-ying")


def f1068a():
    s = S()
    s.t(380, 56, "四　灵　其　族", 15, INK)
    s.t(380, 84, "长既安，则其属不畏", 10, LG)
    quads = ((220, 140, "龙", "鱼鲔不淰"), (540, 140, "凤", "鸟不獝"),
             (220, 236, "麟", "兽不狘"), (540, 236, "龟", "人情不失"))
    for (x, y, nm, eff) in quads:
        s.ring(x, y, 24, BR if nm == "龟" else INK, 1.2)
        s.t(x, y + 5, nm, 11, BR if nm == "龟" else INK)
        s.t(x, y + 44, eff, 9, LG)
    s.t(380, 196, "灵　在", 10, BR)
    s.t(380, 300, "三个怪字：淰 · 獝 · 狘，各是一种惊逃", 9, LG)
    s.t(380, 348, "不是命令，是气场", 9, BR)
    s.save("lj1068a-si-ling")


for fn in (f1059a, f1060a, f1061a, f1062a, f1063a, f1064a, f1065a, f1066a, f1067a, f1068a):
    fn()
print("done")
