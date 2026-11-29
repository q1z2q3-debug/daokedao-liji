# -*- coding: utf-8 -*-
"""v0.1.104 批（LJ819-LJ828）图一·故事图"""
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
        self.ln(x - r, y + r, x + r, y - r, c, 1.2)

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












def f819a():
    s = S()
    s.t(380, 56, "三年之丧：练不群立，不旅行", 12, INK)
    s.body(300, 200, 330, arm_l=(-14, 18), arm_r=(14, 18))
    s.t(300, 172, "练后", 9, LG)
    s.body(420, 220, 330, arm_l=(-18, 18), arm_r=(18, 18))
    s.body(490, 220, 330, arm_l=(-18, 18), arm_r=(18, 18))
    s.t(455, 176, "结伴而行", 9, BR)
    s.xmark(556, 172, 11, OCH)
    s.ln(330, 286, 400, 286, BR, 0.9, dash="4,3")
    s.t(360, 306, "群立", 9, BR)
    s.t(380, 366, "一哀不可分作两哀", 9, LG)
    s.save("lj819a-bu-qun-li-bu-lv-xing")


def f820a():
    s = S()
    s.t(380, 56, "有君丧服于身，不敢私服", 12, INK)
    s.ln(380, 190, 380, 330, BR, 1.3); s.ln(436, 190, 436, 330, BR, 1.3)
    s.ln(372, 186, 444, 186, BR, 1.2); s.t(408, 176, "君门", 9, LG)
    s.body(560, 200, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(560, 172, "臣", 9, LG)
    s.ln(540, 236, 580, 236, OCH, 2.4)
    s.ln(542, 258, 578, 258, BR, 1.2, dash="4,3")
    s.t(600, 232, "君服", 9, OCH, 'start')
    s.t(600, 262, "私服·不敢", 9, BR, 'start')
    s.arr(470, 250, 528, 250, BR, 0.9)
    s.t(380, 366, "重可压轻，恩可缓不可废", 9, LG)
    s.save("lj820a-you-jun-fu-bu-gan-chu")


def f821a():
    s = S()
    s.t(380, 56, "过时弗举，君子过时不祭", 12, INK)
    for i, n in enumerate(["春", "夏", "秋", "冬"]):
        s.rc(110 + i * 78, 210, 64, 46, INK, sw=1.1)
        s.t(142 + i * 78, 240, n, 10, INK)
    s.xmark(142, 233, 16, OCH)
    s.ln(452, 190, 452, 330, BR, 1.3); s.ln(508, 190, 508, 330, BR, 1.3)
    s.ln(444, 186, 516, 186, BR, 1.2); s.t(480, 176, "庙门", 9, LG)
    s.body(560, 210, 330, arm_l=(-14, 14), arm_r=(14, 12))
    s.t(560, 182, "主人", 9, LG)
    s.t(380, 366, "不除不是孝，是越制", 9, LG)
    s.save("lj821a-guo-shi-bu-ji")


def f822a():
    s = S()
    s.t(380, 56, "君殡既讫，归居于家；有殷事则之君所", 12, INK)
    s.ln(170, 190, 170, 330, BR, 1.3); s.ln(226, 190, 226, 330, BR, 1.3)
    s.ln(162, 186, 234, 186, BR, 1.2); s.t(198, 176, "家", 9, LG)
    s.body(300, 210, 330, arm_l=(-16, 14), arm_r=(16, 12))
    s.t(300, 182, "臣", 9, LG)
    s.ln(536, 190, 536, 330, BR, 1.3); s.ln(592, 190, 592, 330, BR, 1.3)
    s.ln(528, 186, 600, 186, BR, 1.2); s.t(564, 176, "君所", 9, LG)
    s.arr(340, 250, 520, 250, OCH, 1.2)
    s.t(430, 236, "殷事", 9, OCH)
    s.ln(340, 292, 400, 292, BR, 0.9, dash="4,3")
    s.t(370, 312, "朝夕否", 9, BR)
    s.t(380, 366, "两头都顾时，先看哪边真缺你", 9, LG)
    s.save("lj822a-gui-ju-yu-jia")


def f823a():
    s = S()
    s.t(380, 56, "君既启：归哭而反送君", 12, INK)
    s.rc(400, 268, 250, 34, INK, sw=1.1)
    s.t(525, 292, "君柩在路", 9, LG)
    s.ln(420, 302, 420, 330, BR, 1.2); s.ln(630, 302, 630, 330, BR, 1.2)
    s.body(180, 210, 330, arm_l=(-14, 10), arm_r=(14, 8))
    s.t(180, 182, "臣", 9, LG)
    s.arr(230, 268, 380, 268, BR, 0.9)
    s.arr(380, 240, 240, 240, OCH, 0.9)
    s.t(310, 228, "归哭", 9, OCH)
    s.t(310, 340, "哭毕仍返", 9, LG)
    s.t(380, 366, "许折返，不许退出", 9, LG)
    s.save("lj823a-gui-ku-er-fan-song")


def f824a():
    s = S()
    s.t(380, 56, "君未殡：归殡，反于君所", 12, INK)
    s.ln(150, 190, 150, 330, BR, 1.3); s.ln(206, 190, 206, 330, BR, 1.3)
    s.ln(142, 186, 214, 186, BR, 1.2); s.t(178, 176, "家", 9, LG)
    s.rc(150, 296, 96, 34, INK, sw=1.1)
    s.t(198, 318, "殡", 9, BR)
    s.body(380, 210, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(380, 182, "臣", 9, LG)
    s.ln(520, 190, 520, 330, BR, 1.3); s.ln(576, 190, 576, 330, BR, 1.3)
    s.ln(512, 186, 584, 186, BR, 1.2); s.t(548, 176, "君所", 9, LG)
    s.arr(410, 240, 504, 240, OCH, 1.2)
    s.t(432, 226, "反", 9, OCH)
    s.t(380, 366, "亲自做那件只有你能做的事", 9, LG)
    s.save("lj824a-gui-bin-fan-yu-jun-suo")


def f825a():
    s = S()
    s.t(380, 56, "大夫内子，有殷事亦之君所", 12, INK)
    s.ln(400, 190, 400, 330, BR, 1.3); s.ln(456, 190, 456, 330, BR, 1.3)
    s.ln(392, 186, 464, 186, BR, 1.2); s.t(428, 176, "君所", 9, LG)
    s.body(250, 210, 330, arm_l=(-18, 18), arm_r=(18, 16))
    s.t(250, 182, "内子", 9, LG)
    s.body(330, 214, 330, arm_l=(-18, 18), arm_r=(18, 16))
    s.t(330, 186, "夫", 9, LG)
    s.ln(150, 288, 210, 288, BR, 0.9, dash="4,3")
    s.t(180, 308, "舅姑之丧在家", 9, BR)
    s.ln(470, 260, 500, 260, OCH, 2.0)
    s.t(505, 256, "齐衰", 9, OCH, 'start')
    s.t(380, 366, "义务按身份算，不按感情算", 9, LG)
    s.save("lj825a-nei-zi-yi-zhi-jun-suo")


def f826a():
    s = S()
    s.t(380, 56, "君薨于外：入自阙，升自西阶", 12, INK)
    s.ln(360, 180, 360, 330, BR, 1.3)
    s.ln(440, 180, 440, 290, BR, 1.3)
    s.ln(352, 176, 448, 176, BR, 1.2)
    s.t(400, 166, "殡宫", 9, LG)
    s.t(440, 312, "阙（毁宗）", 9, OCH, 'start')
    s.rc(120, 272, 190, 32, INK, sw=1.1)
    s.t(215, 294, "柩", 9, LG)
    s.pg("M310,288 L352,288 L392,300", OCH, sw=1.4)
    s.body(560, 220, 330, arm_l=(-14, 16), arm_r=(14, 16))
    s.t(560, 192, "嗣子·麻弁绖", 9, OCH)
    s.ln(574, 214, 574, 286, BR, 1.2)
    s.t(380, 366, "分别的标准，是成没成棺", 9, LG)
    s.save("lj826a-ru-zi-que")


def f827a():
    s = S()
    s.t(380, 56, "君丧既引，闻父母之丧：遂既窆而归", 12, INK)
    s.rc(180, 262, 300, 32, INK, sw=1.1)
    s.t(330, 284, "君柩", 9, LG)
    s.ln(210, 294, 210, 330, BR, 1.2); s.ln(450, 294, 450, 330, BR, 1.2)
    s.ln(520, 248, 520, 300, OCH, 2.2)
    s.t(520, 236, "窆", 9, OCH)
    s.arr(500, 296, 470, 296, BR, 0.9)
    s.body(600, 220, 330, arm_l=(-14, 14), arm_r=(14, 12))
    s.t(600, 192, "臣", 9, LG)
    s.arr(590, 250, 540, 250, BR, 0.9)
    s.t(380, 366, "把义务终点说窄，人才走得开", 9, LG)
    s.save("lj827a-sui-ji-feng-er-gui")


def f828a():
    s = S()
    s.t(380, 56, "父母之丧既引，闻君薨：遂既窆，改服而往", 12, INK)
    s.rc(120, 262, 240, 32, INK, sw=1.1)
    s.t(240, 284, "亲柩在涂", 9, LG)
    s.ln(150, 294, 150, 330, BR, 1.2); s.ln(330, 294, 330, 330, BR, 1.2)
    s.ln(390, 248, 390, 300, OCH, 2.2); s.t(390, 236, "窆", 9, OCH)
    s.body(500, 220, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(500, 192, "臣", 9, LG)
    s.rc(516, 216, 12, 44, BR, sw=1.0, dash="4,3")
    s.rc(536, 216, 12, 44, OCH, sw=1.2)
    s.t(560, 232, "改服", 9, OCH, 'start')
    s.t(380, 366, "私事再重，也盖不住公义", 9, LG)
    s.save("lj828a-gai-fu-er-wang")


if __name__ == "__main__":
    for fn in (f819a, f820a, f821a, f822a, f823a, f824a, f825a, f826a, f827a, f828a):
        fn()
    print("done")
