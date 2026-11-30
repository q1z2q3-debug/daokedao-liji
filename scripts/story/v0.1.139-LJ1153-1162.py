# -*- coding: utf-8 -*-
"""v0.1.139 批（LJ1153-LJ1162）图一·故事图"""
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


def f1153a():
    s = S()
    s.t(380, 56, "迎长日之至", 15, INK)
    s.t(380, 84, "祭其始升，不祭其已盛", 10, LG)
    s.arr(100, 262, 656, 262, BR, 1.0)
    s.t(660, 268, "时", 9, LG, 'start')
    s.pg("M 130,254 L 230,246 L 330,226 L 430,206 L 530,192 L 620,182", LG, "none", 1.3)
    s.dot(190, 250, 3.4, OCH)
    s.ln(190, 250, 190, 296, OCH, 0.9, "4 3")
    s.t(200, 236, "郊祭·建寅（正月）", 9, OCH, 'start')
    s.dot(430, 206, 3.4, INK)
    s.ln(430, 206, 430, 296, INK, 0.9, "4 3")
    s.t(470, 194, "建卯（二月）昼夜分", 9, INK)
    s.t(190, 312, "日未最长，而已在长", 9, BR)
    s.t(520, 312, "「迎」是提前一步", 9, BR)
    s.save("lj1153a-ying-ri")


def f1154a():
    s = S()
    s.t(380, 56, "大报天而主日", 15, INK)
    s.t(380, 84, "最高的那位，不入席", 10, LG)
    s.ring(330, 192, 76, LINE, 0.9)
    s.ring(330, 192, 24, INK, 1.2)
    s.t(330, 209, "日", 11, INK)
    for a in ((-74, 0), (74, 0), (0, -70), (0, 70), (-52, -52), (52, -52), (-52, 52), (52, 52)):
        s.dot(330 + a[0], 192 + a[1], 2.8, LG)
    s.t(330, 100, "天之诸神（徧报）", 9, LG)
    s.rc(560, 175, 130, 62, BR, "none", 1.0, "5 4")
    s.t(625, 199, "所出之帝", 9, BR)
    s.t(625, 220, "不与诸神为宾主", 8, BR)
    s.t(470, 210, "×", 10, OCH)
    s.t(380, 296, "君燕群臣，使膳宰为主人", 9, BR)
    s.t(380, 314, "至尊者退居席外——礼容纳不了它", 9, LG)
    s.save("lj1154a-zhu-ri")


def f1155a():
    s = S()
    s.t(380, 56, "扫地而祭，於其质也", 15, INK)
    s.t(380, 84, "最尊的神，最贱的器", 10, LG)
    s.ln(90, 272, 670, 272, BR, 1.0)
    s.pg("M 170,272 L 182,214 L 224,214 L 236,272", INK, "none", 1.2)
    s.t(203, 292, "陶尊（瓦器）", 9, LG)
    s.pg("M 330,266 A 34,34 0 0 1 398,266", INK, "none", 1.2)
    s.ln(398, 266, 414, 272, INK, 1.2)
    s.t(364, 292, "匏爵", 9, LG)
    s.rc(548, 214, 96, 58, LG, "none", 1.0, "5 4")
    s.ln(558, 272, 558, 284, LG, 1.0)
    s.ln(634, 272, 634, 284, LG, 1.0)
    s.xmark(596, 243, 15, OCH)
    s.t(596, 292, "华器：不称其德", 9, LG)
    s.t(203, 196, "以象天地之性", 9, INK)
    s.t(380, 312, "天下之物，无一物配得上称说它", 9, BR)
    s.save("lj1155a-tao-pao")


def f1156a():
    s = S()
    s.t(380, 56, "卜郊：命从尊出", 15, INK)
    s.t(380, 84, "名分先于日子", 10, LG)
    s.rc(110, 148, 200, 126, INK, "none", 1.1)
    s.t(210, 182, "祖庙", 11, INK)
    s.t(210, 210, "受命（告）", 9, LG)
    s.t(210, 236, "命宜由尊者出", 8, LG)
    s.rc(450, 148, 200, 126, BR, "none", 1.1)
    s.t(550, 182, "祢宫", 11, BR)
    s.t(550, 210, "作龟（灼）", 9, BR)
    s.t(550, 236, "事宜就亲近者", 8, BR)
    s.arr(318, 210, 440, 210, BR, 1.0)
    s.t(379, 200, "尊 → 亲", 8, BR)
    s.t(380, 302, "郊事既尊，不敢专辄", 9, BR)
    s.t(380, 318, "同一桩事，拆给两位祖先", 9, LG)
    s.save("lj1156a-bo-jiao")


def f1157a():
    s = S()
    s.t(380, 56, "王立于泽，亲听誓命", 15, INK)
    s.t(380, 84, "择人比择日更难", 10, LG)
    s.ln(100, 268, 670, 268, LINE, 1.0)
    s.rc(200, 190, 34, 60, INK, "none", 1.0)
    s.dot(217, 178, 7, INK)
    s.rc(290, 190, 34, 60, BR, "none", 1.0)
    s.dot(307, 178, 7, BR)
    s.pg("M 240,236 Q 263,246 284,236", LG, "none", 1.1)
    s.t(252, 262, "揖", 8, LG)
    s.ring(600, 200, 40, LG, 1.0)
    s.ring(600, 200, 26, INK, 1.0)
    s.ring(600, 200, 12, OCH, 1.1)
    s.arr(340, 210, 552, 205, BR, 0.9)
    s.t(600, 262, "主皮射於泽宫", 9, LG)
    s.t(160, 142, "囿中：勇力之取", 8, LG)
    s.t(160, 160, "泽宫：揖让之取", 8, INK)
    s.t(380, 302, "王取学生位，立而听", 9, BR)
    s.t(380, 318, "告祖是受教，听誓是受谏", 9, LG)
    s.save("lj1157a-ze-gong")


def f1158a():
    s = S()
    s.t(380, 56, "献命：戒两遍", 15, INK)
    s.t(380, 84, "越亲，越要另戒一次", 10, LG)
    s.rc(100, 128, 560, 152, LINE, "none", 1.0, "5 4")
    s.t(150, 120, "库门之内", 9, LG)
    s.t(210, 182, "百官", 11, INK)
    s.t(210, 206, "公卿以下 · 疏", 8, LG)
    s.t(210, 232, "重戒", 9, BR)
    s.rc(360, 158, 280, 104, BR, "none", 1.1)
    s.t(500, 184, "大庙", 10, BR)
    s.t(500, 210, "百姓（王之亲）", 9, BR)
    s.t(500, 234, "入庙戒亲亲", 8, BR)
    s.arr(268, 200, 350, 200, BR, 1.0)
    s.t(380, 292, "戒毕即还斋路寝：说过的话，在静里落实", 9, BR)
    s.t(380, 312, "祭日皮弁听报——日常装束里的非常", 9, LG)
    s.save("lj1158a-jie-bai")


def f1159a():
    s = S()
    s.t(380, 56, "弗命而民听上", 15, INK)
    s.t(380, 84, "最好的教化，是不必下令", 10, LG)
    s.ln(60, 208, 700, 208, BR, 1.1)
    s.ln(60, 258, 700, 258, BR, 1.1)
    s.ln(60, 233, 700, 233, LG, 0.9, "6 5")
    for x in (180, 380, 580):
        s.pg(f"M {x-52},150 L {x},122 L {x+52},150", INK, "none", 1.1)
        s.ln(x - 44, 150, x + 44, 150, INK, 1.1)
        s.ln(x - 44, 150, x - 44, 208, INK, 0.7, "3 3")
        s.ln(x + 44, 150, x + 44, 208, INK, 0.7, "3 3")
    s.ring(180, 188, 6, OCH, 1.1)
    s.dot(180, 188, 1.8, OCH)
    s.t(198, 191, "烛", 8, OCH, 'start')
    s.rc(368, 160, 24, 48, INK, "none", 0.9)
    s.ln(372, 185, 392, 185, INK, 0.9)
    s.t(180, 288, "乡为田烛", 9, LG)
    s.t(380, 288, "丧者不哭", 9, LG)
    s.t(580, 288, "不敢凶服", 9, LG)
    s.t(380, 316, "记礼的人自己留了一句「未必实然」", 9, BR)
    s.save("lj1159a-bu-ku")


def f1160a():
    s = S()
    s.t(380, 56, "王被衮以象天", 15, INK)
    s.t(380, 84, "十二不是装饰，是把天数戴上头", 10, LG)
    s.rc(206, 138, 66, 11, INK, "none", 1.0)
    for i in range(12):
        x = 210 + i * 5.2
        s.ln(x, 149, x, 160, LG, 0.8)
    s.dot(239, 168, 10, INK)
    s.rc(212, 182, 54, 76, INK, "none", 1.1)
    s.t(239, 214, "衮", 10, INK)
    s.t(239, 234, "日月星辰", 8, LG)
    s.rc(410, 200, 160, 46, BR, "none", 1.1)
    s.ring(432, 262, 14, BR)
    s.ring(548, 262, 14, BR)
    s.t(490, 230, "素车", 9, BR)
    s.ln(640, 130, 640, 268, INK, 1.0)
    s.pg("M 640,132 L 700,142 L 700,186 L 640,178", BR, "none", 1.0)
    for i in range(6):
        s.ln(645 + i * 9, 138, 645 + i * 9, 176, LG, 0.7)
    s.t(668, 202, "旂十二旒·龙章日月", 8, BR)
    s.t(380, 294, "天垂象，圣人则之", 9, BR)
    s.t(380, 314, "同一场礼：对天用文，对地之质用简", 9, LG)
    s.save("lj1160a-bei-gun")


def f1161a():
    s = S()
    s.t(380, 56, "养牲必养二", 15, INK)
    s.t(380, 84, "给意外留一个已经洁净的位子", 10, LG)
    s.rc(110, 150, 220, 108, INK, "none", 1.1)
    s.t(220, 140, "帝牛 · 在涤三月", 9, INK)
    s.rc(150, 200, 60, 34, INK, "none", 1.0)
    s.dot(222, 200, 9, INK)
    s.ln(226, 186, 236, 176, INK, 0.9)
    s.ln(230, 186, 240, 178, INK, 0.9)
    s.rc(430, 150, 220, 108, BR, "none", 1.1)
    s.t(540, 140, "稷牛 · 唯具", 9, BR)
    s.rc(470, 200, 60, 34, BR, "none", 1.0)
    s.dot(542, 200, 9, BR)
    s.ln(546, 186, 556, 176, BR, 0.9)
    s.ln(550, 186, 560, 178, BR, 0.9)
    s.arr(336, 190, 424, 190, BR, 1.0)
    s.t(380, 180, "不吉则顶", 8, BR)
    s.t(380, 300, "替上去的那一头，也养过三月", 9, BR)
    s.t(380, 316, "两牛皆不吉，则止不郊——宁可停，不肯凑", 9, LG)
    s.save("lj1161a-di-niu")


def f1162a():
    s = S()
    s.t(380, 56, "万物本乎天，人本乎祖", 15, INK)
    s.t(380, 84, "两个本，不并作一个", 10, LG)
    s.rc(150, 112, 150, 52, INK, "none", 1.1)
    s.t(225, 133, "天", 11, INK)
    s.t(225, 154, "万物之本", 8, LG)
    s.rc(460, 112, 150, 52, BR, "none", 1.1)
    s.t(535, 133, "祖", 11, BR)
    s.t(535, 154, "人之本", 8, BR)
    s.ln(225, 164, 350, 250, LG, 1.1)
    s.ln(535, 164, 410, 250, LG, 1.1)
    s.pg("M 320,250 L 440,250 L 420,282 L 340,282", INK, "none", 1.1)
    s.t(380, 272, "配上帝", 9, INK)
    s.t(380, 298, "谢其所获曰报，归其所初曰反", 9, BR)
    s.t(380, 316, "礼的尽头，只剩两个词：本、始", 9, LG)
    s.save("lj1162a-ben-hu-tian")


for fn in (f1153a, f1154a, f1155a, f1156a, f1157a,
           f1158a, f1159a, f1160a, f1161a, f1162a):
    fn()
print("done 10 story")
