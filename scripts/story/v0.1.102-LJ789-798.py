# -*- coding: utf-8 -*-
"""v0.1.102 批（LJ789-LJ798）图一·故事图"""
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








def f789a():
    s = S()
    s.t(380, 56, "小祥练祭而不旅：宾弗举", 12, INK)
    s.body(250, 190, 330, arm_l=(-18, 20), arm_r=(24, 12))
    s.t(250, 152, "主人", 9, LG)
    s.body(520, 190, 330, arm_l=(-20, 14), arm_r=(20, 14))
    s.t(520, 152, "宾", 9, LG)
    s.ln(276, 202, 366, 216, BR, 1.2)
    s.rc(366, 210, 26, 12, OCH, sw=1.3)
    s.t(379, 204, "觯", 8, OCH)
    s.ln(392, 216, 424, 216, BR, 1.2)
    s.ln(452, 216, 486, 216, BR, 1.2)
    s.t(438, 200, "不举", 9, OCH)
    s.ln(120, 250, 620, 250, LINE, 1.0, dash="5 4")
    s.t(120, 272, "主人已奠酬，宾不接：礼就停在这一级", 9, BR, "start")
    s.t(380, 368, "丧中之礼，不是不做，是一级一级地还", 9, LG)
    s.save("lj789a-lian-ji-bu-lv")


def f790a():
    s = S()
    s.t(380, 56, "天子诸侯斩衰者奠，士则朋友奠", 12, INK)
    s.rc(330, 246, 110, 16, BR, sw=1.1)
    s.rc(352, 228, 26, 18, OCH, sw=1.2)
    s.t(365, 224, "奠", 8, OCH)
    s.ln(340, 262, 340, 330, BR, 1.0)
    s.ln(430, 262, 430, 330, BR, 1.0)
    s.body(200, 190, 330, arm_l=(-12, -6), arm_r=(12, -6))
    s.t(200, 152, "主人", 9, LG)
    s.ln(184, 178, 216, 178, INK, 1.1)
    s.body(560, 200, 330, arm_l=(-18, 14), arm_r=(14, 10))
    s.t(560, 162, "执事者", 9, LG)
    s.rc(572, 210, 10, 34, BR, sw=1.0)
    s.arr(430, 240, 470, 240, BR, 0.9)
    s.t(490, 272, "主人不奠", 9, OCH, "start")
    s.t(380, 366, "最痛的那一位，礼替他免了这一份差事", 9, LG)
    s.save("lj790a-kui-dian-zhi-ren")


def f791a():
    s = S()
    s.t(380, 56, "缌不祭，又何助于人", 12, INK)
    for x0 in (110, 490):
        s.ln(x0, 190, x0, 330, BR, 1.4)
        s.ln(x0 + 140, 190, x0 + 140, 330, BR, 1.4)
        s.ln(x0, 190, x0 + 140, 190, BR, 1.4)
    s.t(180, 178, "自家之庙", 9, LG)
    s.t(560, 178, "他人之祭", 9, LG)
    s.body(380, 180, 330, arm_l=(-16, 12), arm_r=(16, 12))
    s.rc(372, 214, 16, 16, OCH, fill=None, sw=1.3)
    s.t(380, 250, "缌", 8, OCH)
    s.arr(362, 232, 284, 232, BR, 0.9)
    s.xmark(322, 232, 8)
    s.arr(398, 232, 476, 232, BR, 0.9)
    s.xmark(438, 232, 8)
    s.t(380, 366, "身上带着丧，先祭自己的家", 9, LG)
    s.save("lj791a-zi-jia-zhi-ji")


def f792a():
    s = S()
    s.t(380, 56, "说衰与奠，非礼也；以摈相可也", 12, INK)
    s.rc(100, 180, 150, 100, BR, sw=1.0)
    s.t(175, 172, "馈奠", 9, LG)
    s.body(150, 210, 280, arm_l=(-14, 14), arm_r=(14, 14))
    s.rc(132, 234, 16, 16, BR, sw=1.0)
    s.t(140, 264, "新除服", 8, BR)
    s.xmark(236, 196, 8)
    s.body(560, 190, 330, arm_l=(-16, 14), arm_r=(16, 10))
    s.rc(572, 208, 9, 36, BR, sw=1.0)
    s.t(576, 258, "简", 8, BR)
    s.arr(260, 240, 520, 240, BR, 0.9)
    s.t(390, 232, "同一场丧，位置不同", 9, BR)
    s.t(380, 366, "重事不可，轻事可：禁令是有刻度的", 9, LG)
    s.save("lj792a-bin-xiang-ke-ye")


def f793a():
    s = S()
    s.t(380, 56, "使人吊：未成兄弟，礼先到", 12, INK)
    s.body(210, 190, 330, arm_l=(-18, 10), arm_r=(16, 14))
    s.t(210, 152, "使者", 9, LG)
    s.rc(216, 202, 9, 42, BR, sw=1.0)
    s.ln(470, 190, 470, 330, BR, 1.4)
    s.ln(610, 190, 610, 330, BR, 1.4)
    s.ln(470, 190, 610, 190, BR, 1.4)
    s.body(540, 210, 330, arm_l=(-12, -4), arm_r=(12, -4))
    s.t(540, 176, "女家", 9, LG)
    s.arr(230, 250, 452, 250, BR, 1.0)
    s.t(390, 242, "父丧称父，母丧称母", 9, BR)
    s.t(380, 366, "谁死，就由地位相当的那一位出名", 9, LG)
    s.save("lj793a-shi-ren-diao")


def f794a():
    s = S()
    s.t(380, 56, "葬后致命：不得嗣为兄弟", 12, INK)
    s.pg("M110,330 Q190,254 270,330", BR, sw=1.3)
    s.ln(110, 330, 270, 330, BR, 1.2)
    s.t(190, 250, "已葬", 9, BR)
    s.body(330, 196, 330, arm_l=(-16, 16), arm_r=(16, 16))
    s.t(330, 158, "婿之伯父", 9, LG)
    s.rc(462, 214, 34, 14, OCH, sw=1.2)
    s.t(479, 208, "辞", 8, OCH)
    s.ln(346, 236, 456, 236, BR, 0.9)
    s.ln(560, 190, 560, 330, BR, 1.4)
    s.ln(700, 190, 700, 330, BR, 1.4)
    s.ln(560, 190, 700, 190, BR, 1.4)
    s.t(630, 178, "女氏", 9, LG)
    s.ln(496, 236, 546, 236, BR, 0.6, dash="6 5")
    s.t(380, 366, "丧中最痛的时候，不谈别的事", 9, LG)
    s.save("lj794a-bo-fu-zhi-ming")


def f795a():
    s = S()
    s.t(380, 56, "婿免丧，女之父母使人请", 12, INK)
    s.body(200, 190, 330, arm_l=(-18, 12), arm_r=(18, 8))
    s.t(200, 152, "女家使者", 9, LG)
    s.rc(232, 196, 38, 12, BR, sw=1.0)
    s.t(251, 190, "请", 8, BR)
    s.body(590, 190, 330, arm_l=(-16, 20), arm_r=(16, -6))
    s.t(590, 152, "婿", 9, LG)
    s.arr(276, 238, 566, 238, OCH, 1.2)
    s.t(420, 230, "三年之后，把话送回去", 9, OCH)
    s.ln(140, 258, 660, 258, LINE, 1.0, dash="5 4")
    s.t(140, 280, "婿弗取，而后嫁之：给一道门，也留一条退路", 9, BR, "start")
    s.t(380, 366, "先开口的那一家，是把机会还给对方的那一家", 9, LG)
    s.save("lj795a-nv-jia-shi-ren-qing")


def f796a():
    s = S()
    s.t(380, 56, "亲迎女在涂：布深衣，缟总以趋丧", 12, INK)
    s.ln(60, 322, 700, 322, BR, 1.1)
    s.ring(260, 300, 15, INK, 1.3)
    s.ring(360, 300, 15, INK, 1.3)
    s.rc(250, 250, 120, 30, INK, sw=1.1)
    s.ring(310, 240, 7, INK, 1.1)
    s.ln(310, 247, 310, 250, INK, 1.1)
    s.t(310, 226, "女在途", 9, LG)
    s.pg("M468,242 L560,242", BR, sw=1.2)
    s.rc(486, 244, 46, 56, OCH, sw=1.3, dash="7 5")
    s.t(509, 316, "布深衣 · 缟总", 9, OCH)
    s.arr(386, 284, 470, 268, BR, 1.0)
    s.t(380, 366, "车还在路上，衣已经换了", 9, LG)
    s.save("lj796a-zai-tu-gai-fu")


def f797a():
    s = S()
    s.t(380, 56, "男不入改服于外次，女入改服于内次", 12, INK)
    s.ln(368, 186, 368, 330, BR, 1.4)
    s.ln(472, 186, 472, 330, BR, 1.4)
    s.ln(368, 186, 472, 186, OCH, 1.4)
    s.ln(368, 322, 472, 322, BR, 1.0)
    s.t(420, 350, "门", 9, BR)
    s.body(290, 186, 330, arm_l=(-16, 14), arm_r=(18, -10))
    s.t(290, 148, "婿 · 外次", 9, LG)
    s.rc(298, 224, 16, 44, BR, sw=1.0)
    s.body(556, 186, 330, arm_l=(-18, -10), arm_r=(16, 14))
    s.t(556, 148, "妇 · 内次", 9, LG)
    s.rc(484, 224, 16, 44, BR, sw=1.0)
    s.t(380, 366, "过一道门槛，身份就变了", 9, LG)
    s.save("lj797a-men-wai-men-nei")


def f798a():
    s = S()
    s.t(380, 56, "嫁女之家，三夜不息烛", 12, INK)
    s.ln(420, 184, 420, 330, BR, 1.4)
    s.ln(560, 184, 560, 330, BR, 1.4)
    s.ln(420, 184, 560, 184, BR, 1.4)
    s.rc(450, 286, 80, 12, BR, sw=1.0)
    s.ln(490, 262, 490, 286, INK, 1.1)
    s.pg("M490,240 L499,262 L481,262 Z", OCH, fill=OCH, sw=1.0)
    s.t(490, 310, "烛", 8, OCH)
    for i in range(3):
        s.dot(440 + i * 30, 140, 3.0, BR)
    s.t(440, 128, "三夜", 9, LG)
    s.body(320, 190, 330, arm_l=(-20, 10), arm_r=(14, 16))
    s.t(320, 152, "女", 9, LG)
    s.arr(342, 240, 404, 240, BR, 0.9)
    s.t(380, 366, "女儿走了，家里的灯还替她亮着", 9, LG)
    s.save("lj798a-san-ye-bu-xi-zhu")


if __name__ == "__main__":
    for fn in (f789a, f790a, f791a, f792a, f793a, f794a, f795a, f796a, f797a, f798a):
        fn()
    print("done")
