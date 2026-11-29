# -*- coding: utf-8 -*-
"""v0.1.104 批（LJ809-LJ818）图一·故事图"""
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











def f809a():
    s = S()
    s.t(380, 56, "入门不得终礼，废者四", 12, INK)
    s.ln(360, 200, 360, 330, BR, 1.3); s.ln(410, 200, 410, 330, BR, 1.3)
    s.ln(352, 196, 418, 196, BR, 1.2)
    s.t(385, 186, "庙门", 9, LG)
    s.ring(200, 150, 13, OCH); s.t(200, 128, "日食", 9, OCH)
    s.ln(520, 168, 532, 140, OCH, 1.3); s.ln(540, 172, 552, 144, OCH, 1.3); s.ln(560, 168, 572, 140, OCH, 1.3)
    s.t(546, 128, "大庙火", 9, OCH)
    s.body(190, 240, 330, arm_l=(-14, 6), arm_r=(6, -14))
    s.t(190, 214, "后之丧", 9, LG)
    for i in range(4): s.ln(520 + i * 26, 236, 508 + i * 26, 282, BR, 1.0)
    s.t(556, 214, "雨霑服", 9, LG)
    s.t(380, 366, "礼已入门，只能问停在哪一步", 9, LG)
    s.save("lj809a-si-shi-ze-fei")


def f810a():
    s = S()
    s.t(380, 56, "诸侯皆在而日食，从天子救日", 12, INK)
    s.ring(560, 160, 18, OCH); s.t(560, 132, "日", 9, OCH)
    s.body(250, 210, 330, arm_l=(-16, 10), arm_r=(24, -6))
    s.t(250, 182, "诸侯", 9, LG)
    s.ln(274, 214, 300, 200, INK, 1.2)
    s.ln(300, 190, 300, 224, OCH, 1.6); s.ln(296, 206, 304, 206, OCH, 1.2)
    s.rc(110, 220, 44, 26, BR, sw=1.1, dash="4,3")
    s.t(132, 266, "方色之衣", 9, BR)
    s.ln(156, 232, 240, 222, BR, 0.9, dash="4,3")
    s.arr(330, 190, 520, 172, BR, 0.9)
    s.t(380, 366, "看见失序，就要站到秩序那一边", 9, LG)
    s.save("lj810a-cong-tian-zi-jiu-ri")


def f811a():
    s = S()
    s.t(380, 56, "诸侯相见，揖让入门，废者六", 12, INK)
    s.ln(140, 190, 140, 330, BR, 1.3); s.ln(196, 190, 196, 330, BR, 1.3)
    s.ln(132, 186, 204, 186, BR, 1.2); s.t(168, 176, "庙门", 9, LG)
    for i in range(6):
        x = 280 + i * 66
        s.rc(x, 262, 34, 52, INK, sw=1.1)
        s.t(x + 17, 302, ["崩", "火", "食", "后", "夫", "雨"][i], 9, INK)
    s.ln(280, 246, 620, 246, BR, 1.0)
    s.t(450, 236, "名六", 9, BR)
    s.arr(210, 250, 270, 262, BR, 0.9)
    s.t(380, 366, "数按名算，不按事算", 9, LG)
    s.save("lj811a-liu-ming-wu-shi")


def f812a():
    s = S()
    s.t(380, 56, "簠簋既陈，天子崩，则废", 12, INK)
    s.ln(200, 268, 470, 268, BR, 1.4); s.ln(200, 268, 200, 330, BR, 1.2); s.ln(470, 268, 470, 330, BR, 1.2)
    for i in range(3):
        s.rc(224 + i * 76, 236, 48, 32, INK, sw=1.1)
    s.t(350, 222, "簠簋牲器", 9, LG)
    s.body(600, 200, 330, arm_l=(-14, 10), arm_r=(18, 6))
    s.t(600, 172, "使人", 9, LG)
    s.rc(614, 214, 10, 46, OCH, sw=1.0)
    s.t(640, 300, "丧讯", 9, OCH)
    s.arr(590, 254, 490, 258, BR, 0.9)
    s.t(380, 366, "已投入，不是继续的理由", 9, LG)
    s.save("lj812a-ji-chen-er-fei")


def f813a():
    s = S()
    s.t(380, 56, "当祭而日食、庙火：接祭而已", 12, INK)
    s.rc(180, 236, 200, 32, INK, sw=1.1)
    s.t(280, 222, "已杀之牲", 9, LG)
    s.ln(410, 190, 410, 288, OCH, 2.0)
    s.t(410, 178, "一刀为界", 9, OCH)
    s.body(560, 210, 330, arm_l=(-22, 4), arm_r=(22, 4))
    s.t(560, 182, "疾行", 9, LG)
    s.arr(430, 252, 530, 252, BR, 0.9)
    s.rc(600, 236, 60, 30, BR, sw=1.0, dash="5,4")
    s.t(630, 288, "不迎尸", 9, BR)
    s.t(380, 366, "止不止，只看还有没有退路", 9, LG)
    s.save("lj813a-jie-ji-er-yi")


def f814a():
    s = S()
    s.t(380, 56, "自启至于反哭，奉帅天子", 12, INK)
    s.rc(300, 96, 160, 26, INK, sw=1.2)
    s.t(380, 114, "天子之礼", 9, INK)
    s.ln(380, 122, 380, 154, OCH, 1.4); s.ln(374, 144, 380, 156, OCH, 1.0); s.ln(386, 144, 380, 156, OCH, 1.0)
    s.body(380, 210, 330, arm_l=(-14, -16), arm_r=(14, -16))
    s.t(380, 196, "诸侯", 9, LG)
    s.t(430, 140, "奉而循之", 9, OCH, 'start')
    s.t(380, 366, "上位怎么行，下位就沿着走", 9, LG)
    s.save("lj814a-feng-shuai-tian-zi")


def f815a():
    s = S()
    s.t(380, 56, "既殡而祭：三饭不侑，酳不酢", 12, INK)
    s.ln(200, 270, 430, 270, BR, 1.4); s.ln(200, 270, 200, 330, BR, 1.2); s.ln(430, 270, 430, 330, BR, 1.2)
    for i in range(3): s.dot(250 + i * 56, 256, 5, INK)
    s.t(315, 240, "尸受三饭", 9, LG)
    s.rc(470, 236, 26, 36, INK, sw=1.1)
    s.t(483, 226, "爵", 9, LG)
    s.xmark(508, 254, 8, OCH)
    s.t(556, 262, "不酢", 9, OCH)
    s.body(620, 210, 330, arm_l=(-12, 22), arm_r=(12, 24))
    s.t(620, 182, "摄主", 9, LG)
    s.t(315, 352, "不侑：三饭即止，不劝至常数", 9, BR)
    s.t(380, 366, "减礼先减客套，后减实质", 9, LG)
    s.save("lj815a-san-fan-bu-you")


def f816a():
    s = S()
    s.t(380, 56, "已葬而祭，祝毕献而已", 12, INK)
    s.pg("M60,330 Q150,250 240,330", BR, sw=1.2)
    s.t(150, 262, "已葬", 9, LG)
    s.ln(400, 200, 400, 330, BR, 1.3); s.ln(456, 200, 456, 330, BR, 1.3)
    s.ln(392, 196, 464, 196, BR, 1.2); s.t(428, 186, "庙门", 9, LG)
    s.body(560, 210, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(560, 182, "摄主", 9, LG)
    s.rc(574, 224, 12, 40, INK, sw=1.1)
    s.t(598, 288, "献祝", 9, BR)
    s.t(380, 366, "最痛的时候，制度应许人停", 9, LG)
    s.save("lj816a-yi-zang-er-ji")


def f817a():
    s = S()
    s.t(380, 56, "大夫之祭，不得成礼，废者九", 12, INK)
    for i in range(3):
        x = 120 + i * 130
        s.rc(x, 250, 100, 44, INK, sw=1.1)
    s.t(230, 236, "鼎俎笾豆", 9, LG)
    for r in range(3):
        for c in range(3):
            s.dot(500 + c * 40, 200 + r * 40, 4, OCH)
    s.t(500, 322, "九", 11, OCH, "start")
    s.body(640, 220, 330, arm_l=(-16, 10), arm_r=(16, 10))
    s.t(640, 192, "大夫", 9, LG)
    s.t(380, 366, "位置越高，越不能轻易中断", 9, LG)
    s.save("lj817a-da-fu-jiu-fei")


def f818a():
    s = S()
    s.t(380, 56, "齐衰异门则祭；所祭于死者无服则祭", 12, INK)
    s.ln(240, 180, 240, 330, BR, 1.3); s.ln(296, 180, 296, 330, BR, 1.3)
    s.ln(232, 176, 304, 176, BR, 1.2); s.t(268, 166, "同门", 9, LG)
    s.body(330, 230, 330, arm_l=(-12, 20), arm_r=(12, 20))
    s.t(330, 202, "止", 9, BR)
    s.ln(470, 180, 470, 330, BR, 1.3); s.ln(526, 180, 526, 330, BR, 1.3)
    s.ln(462, 176, 534, 176, BR, 1.2); s.t(498, 166, "异门", 9, LG)
    s.ln(548, 296, 600, 296, BR, 1.4); s.ln(548, 296, 548, 330, BR, 1.1); s.ln(600, 296, 600, 330, BR, 1.1)
    s.t(574, 284, "祭", 9, OCH)
    s.body(640, 210, 330, arm_l=(-16, 10), arm_r=(16, 10))
    s.arr(300, 250, 456, 250, BR, 0.9)
    s.t(380, 366, "别把自己的服，当成事情的性质", 9, LG)
    s.save("lj818a-yi-men-zhi-ge")


if __name__ == "__main__":
    for fn in (f809a, f810a, f811a, f812a, f813a, f814a, f815a, f816a, f817a, f818a):
        fn()
    print("done")
