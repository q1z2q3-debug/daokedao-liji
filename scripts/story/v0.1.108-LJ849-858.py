# -*- coding: utf-8 -*-
"""v0.1.104 批（LJ849-LJ858）图一·故事图"""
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















def f849a():
    s = S()
    s.t(380, 56, "三代致事：殡、葬、卒哭", 12, INK)
    s.ln(120, 320, 640, 320, BR, 1.4)
    for i, (x, la) in enumerate(((190, "夏·殡"), (380, "殷·葬"), (570, "周·卒哭"))):
        s.rc(x - 130, 282, 104, 30, INK if i < 2 else OCH, sw=1.2)
        s.t(x - 78, 303, la, 9, INK if i < 2 else OCH)
    for x in (190, 380, 570):
        s.body(x, 220, 330, arm_l=(-14, 12), arm_r=(14, 10))
    s.t(660, 232, "渐晚", 9, 9, LG)
    s.t(380, 366, "孝的分量，一代加一代", 9, LG)
    s.save("lj849a-san-dai-zhi-shi")


def f850a():
    s = S()
    s.t(380, 56, "鲁公伯禽有为为之", 12, INK)
    s.body(300, 230, 330, arm_l=(-16, 14), arm_r=(18, 10))
    s.t(300, 202, "伯禽·卒哭出征", 9, OCH)
    s.rc(430, 220, 90, 64, LINE, sw=1.0, dash="4,3")
    s.t(475, 250, "徐戎", 9, BR)
    s.t(475, 272, "东郊不开", 9, BR)
    s.arr(392, 252, 424, 252, BR, 0.9)
    s.rc(560, 268, 90, 46, LINE, sw=1.0, dash="4,3")
    s.t(605, 284, "从利", 9, BR)
    s.xmark(605, 292, 16, OCH)
    s.t(380, 366, "例外的资格，是缘由", 9, LG)
    s.save("lj850a-bo-qin-you-wei")


def f851a():
    s = S()
    s.t(380, 56, "朝于王季，日三", 12, INK)
    s.ln(430, 190, 430, 330, BR, 1.3)
    s.body(340, 210, 330, arm_l=(-18, 14), arm_r=(18, 6))
    s.t(340, 182, "文王", 9, LG)
    s.body(530, 210, 330, arm_l=(-16, 6), arm_r=(16, 10))
    s.t(530, 182, "王季", 9, BR)
    for i, y in enumerate((238, 268, 298)):
        s.ln(360, y, 418, y, INK, 0.8)
    s.t(400, 266, "三至", 9, 9, OCH)
    s.t(380, 366, "鸡鸣、日中、及莫", 9, LG)
    s.save("lj851a-chao-yu-wang-ji-ri-san")


def f852a():
    s = S()
    s.t(380, 56, "食上视寒暖，食下问所膳", 12, INK)
    s.ln(300, 300, 560, 300, BR, 1.4)
    s.rc(400, 274, 56, 26, INK, sw=1.1)
    s.t(428, 292, "馔", 9)
    s.body(250, 200, 310, arm_l=(-14, 10), arm_r=(16, 12))
    s.t(250, 300, "文王", 9, LG)
    s.body(600, 220, 330, arm_l=(-16, 10), arm_r=(14, 10))
    s.t(600, 192, "王季", 9, BR)
    s.arr(300, 270, 392, 270, OCH, 0.9)
    s.arr(460, 250, 540, 250, BR, 0.9)
    s.t(500, 236, "下问", 9, 9, BR)
    s.t(380, 366, "亲自察，不托付", 9, LG)
    s.save("lj852a-shi-shang-shi-xia")


def f853a():
    s = S()
    s.t(380, 56, "武王帅而行之，不敢有加", 12, INK)
    s.body(230, 210, 330, arm_l=(-16, 12), arm_r=(16, 8))
    s.t(230, 182, "文王", 9, BR)
    s.body(400, 210, 330, arm_l=(-16, 8), arm_r=(16, 12))
    s.t(400, 182, "武王·帅", 9, OCH)
    s.ln(230, 250, 400, 250, LINE, 0.9)
    s.t(340, 336, "循，不领", 9, 9, LG)
    s.rc(560, 244, 80, 44, LINE, sw=1.0, dash="4,3")
    s.t(600, 270, "加", 10, 9, BR)
    s.xmark(600, 262, 18, OCH)
    s.t(380, 366, "不敢加，才是帅", 9, LG)
    s.save("lj853a-shuai-er-xing-zhi")


def f854a():
    s = S()
    s.t(380, 56, "文王有疾，武王不说冠带", 12, INK)
    s.rc(232, 288, 170, 32, INK, sw=1.3)
    s.rc(248, 296, 16, 16, INK, sw=1.0)
    s.ln(266, 304, 372, 304, INK, 1.2)
    s.t(340, 282, "文王·卧", 9, LG)
    s.body(480, 210, 330, arm_l=(-18, 14), arm_r=(18, 8))
    s.t(480, 182, "武王·冠带不解", 9, OCH)
    s.rc(540, 296, 60, 26, OCH, sw=1.1)
    s.t(570, 314, "饭", 9, 9, OCH)
    s.arr(520, 284, 470, 272, BR, 0.9)
    s.t(380, 366, "同食，以量其力", 9, LG)
    s.save("lj854a-bu-shuo-guan-dai")


def f855a():
    s = S()
    s.t(380, 56, "女何梦矣：梦帝与我九龄", 12, INK)
    s.rc(180, 260, 150, 46, INK, sw=1.3)
    s.t(255, 288, "文王·疾间", 9, LG)
    s.body(560, 220, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(560, 192, "武王", 9, OCH)
    s.pg("M330,150 Q400,120 470,150", LINE, sw=1.2)
    s.t(400, 172, "九", 11, 9, OCH)
    s.arr(340, 250, 530, 250, BR, 0.9)
    s.t(430, 236, "问梦", 9, 9, BR)
    s.t(380, 366, "问梦，问的是交班", 9, LG)
    s.save("lj855a-nv-he-meng-yi")


def f856a():
    s = S()
    s.t(380, 56, "周公践阼，抗世子法于伯禽", 12, INK)
    s.ln(120, 330, 660, 330, BR, 1.4)
    s.body(230, 210, 330, arm_l=(-16, 12), arm_r=(16, 12))
    s.t(230, 182, "成王·观", 9, LG)
    s.body(400, 210, 330, arm_l=(-16, 12), arm_r=(16, 12))
    s.t(400, 182, "伯禽·行法", 9, OCH)
    s.body(570, 210, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(570, 182, "周公·摄", 9, BR)
    s.arr(300, 262, 372, 262, BR, 0.9)
    s.t(320, 366, "打伯禽，给成王看", 9, LG)
    s.save("lj856a-kang-shi-zi-fa-yu-bo-qin")


def f857a():
    s = S()
    s.t(380, 56, "春夏学干戈，秋冬学羽籥", 12, INK)
    s.ln(110, 330, 660, 330, BR, 1.4)
    s.body(300, 210, 330, arm_l=(-22, 16), arm_r=(20, 10))
    s.t(300, 182, "学干戈", 9, OCH)
    s.rc(196, 244, 40, 56, INK, sw=1.2)
    s.t(216, 274, "盾", 9)
    s.body(520, 210, 330, arm_l=(-18, 12), arm_r=(18, 12))
    s.t(520, 182, "学羽籥", 9, LG)
    s.rc(560, 250, 12, 44, LINE)
    s.t(606, 240, "籥", 9, 9, LG)
    s.t(380, 366, "动者春夏，静者秋冬", 9, LG)
    s.save("lj857a-chun-xia-xue-gan-ge")


def f858a():
    s = S()
    s.t(380, 56, "小乐正学干，大胥赞之", 12, INK)
    s.ln(140, 330, 640, 330, BR, 1.4)
    s.body(260, 210, 330, arm_l=(-18, 14), arm_r=(18, 8))
    s.t(260, 182, "小乐正", 9, OCH)
    s.body(400, 220, 330, arm_l=(-14, 10), arm_r=(14, 8))
    s.t(400, 192, "大胥·赞", 9, LG)
    s.body(560, 210, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(560, 182, "胥·鼓", 9, BR)
    s.rc(600, 288, 30, 30, INK, sw=1.1)
    s.t(615, 308, "鼓", 8)
    s.t(380, 366, "一教一赞，事有人担", 9, LG)
    s.save("lj858a-xiao-yue-zheng-xue-gan")


if __name__ == "__main__":
    for fn in (f849a, f850a, f851a, f852a, f853a, f854a, f855a, f856a, f857a, f858a):
        fn()
    print("done")
