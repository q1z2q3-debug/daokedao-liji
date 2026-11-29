# -*- coding: utf-8 -*-
"""v0.1.101 批（LJ779-LJ788）图一·故事图"""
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






def f779a():
    s = S()
    s.t(380, 56, "诸侯适天子，必告于祖，奠于祢", 12, INK)
    s.ln(120, 200, 120, 330, BR, 1.4)
    s.ln(230, 200, 230, 330, BR, 1.4)
    s.ln(112, 200, 238, 200, BR, 1.4)
    s.t(175, 352, "祖", 10, BR)
    s.ln(560, 200, 560, 330, BR, 1.4)
    s.ln(670, 200, 670, 330, BR, 1.4)
    s.ln(552, 200, 678, 200, BR, 1.4)
    s.t(615, 352, "祢", 10, BR)
    s.body(390, 200, 330, arm_l=(-16, 14), arm_r=(16, 12))
    s.rc(404, 226, 30, 12, OCH, sw=1.2)
    s.t(410, 216, "币", 8, OCH)
    s.ln(384, 176, 396, 176, BR, 1.2)
    s.t(390, 164, "冕", 8, BR)
    s.arr(290, 230, 372, 230, BR, 1.0)
    s.arr(488, 230, 548, 230, BR, 1.0)
    s.save("lj779a-gao-zu-dian-mi")


def f780a():
    s = S()
    s.t(380, 56, "命祝史告于社稷宗庙山川", 12, INK)
    s.body(380, 226, 330, arm_l=(-16, 10), arm_r=(16, 10))
    s.t(310, 186, "祝史", 9, OCH)
    for x, n in ((180, "社稷"), (380, "宗庙"), (580, "山川")):
        s.rc(x - 44, 130, 88, 34, BR, sw=1.1)
        s.t(x, 152, n, 9, BR)
    s.arr(380, 212, 380, 170, BR, 0.9)
    s.arr(362, 240, 226, 172, BR, 0.9)
    s.arr(398, 240, 534, 172, BR, 0.9)
    s.ln(140, 250, 620, 250, LINE, 1.0, dash="5 4")
    s.t(140, 272, "临行又遍告宗庙，乃命五官而后行", 9, BR, "start")
    s.save("lj780a-ming-zhu-shi")


def f781a():
    s = S()
    s.t(380, 56, "告者五日而遍", 12, INK)
    s.ln(120, 240, 640, 240, INK, 1.1)
    for i in range(5):
        s.dot(180 + i * 80, 240, 3.2, INK)
    s.t(180 + 0, 270, "一", 8, LG)
    s.t(500, 270, "五", 8, LG)
    s.ln(520, 210, 520, 270, OCH, 1.8)
    s.t(520, 200, "限", 10, OCH)
    s.t(580, 262, "过是非礼", 9, OCH)
    s.t(300, 320, "迁主已载，不敢久留", 9, BR)
    s.save("lj781a-wu-ri-er-bian")


def f782a():
    s = S()
    s.t(380, 56, "朝服而出视朝", 12, INK)
    s.ln(200, 210, 200, 330, BR, 1.4)
    s.ln(540, 210, 540, 330, BR, 1.4)
    s.ln(192, 210, 548, 210, BR, 1.4)
    s.t(370, 200, "朝", 10, BR)
    s.body(380, 230, 330, arm_l=(-16, 14), arm_r=(16, 14))
    s.rc(352, 258, 56, 12, BR, sw=1.1)
    s.t(380, 300, "朝服", 9, BR)
    s.t(380, 366, "降天子一等，服不敢冕", 9, LG)
    s.save("lj782a-chao-fu-shi-chao")


def f783a():
    s = S()
    s.t(380, 56, "并有丧，何先何后", 12, INK)
    s.rc(200, 130, 120, 34, BR, sw=1.1)
    s.t(260, 152, "一丧在殡", 9, BR)
    s.rc(440, 130, 120, 34, BR, sw=1.1)
    s.t(500, 152, "一丧当葬", 9, BR)
    s.body(380, 200, 330, arm_l=(-18, 18), arm_r=(18, 18))
    s.t(380, 190, "问：先？", 9, INK)
    s.ln(260, 176, 350, 250, LINE, 1.0, dash="5 4")
    s.ln(500, 176, 410, 250, LINE, 1.0, dash="5 4")
    s.t(380, 356, "葬先轻，奠先重", 9, OCH)
    s.save("lj783a-bing-you-sang")


def f784a():
    s = S()
    s.t(380, 56, "行葬不哀次", 12, INK)
    s.ln(100, 320, 700, 320, BR, 1.2)
    s.rc(250, 280, 70, 26, INK, sw=1.1)
    s.t(285, 298, "柩车", 8, INK)
    s.ln(420, 260, 420, 320, BR, 1.2)
    s.t(420, 250, "次", 9, BR)
    s.arr(330, 293, 580, 293, OCH, 1.1)
    s.t(500, 276, "遂行而去", 9, OCH)
    s.t(250, 356, "父丧在殡，不敢为母伸哀於次", 9, BR)
    s.save("lj784a-bu-ai-ci")


def f785a():
    s = S()
    s.t(380, 56, "其虞也，先重而后轻", 12, INK)
    s.rc(200, 200, 90, 60, INK, sw=1.2)
    s.t(245, 235, "重", 12, INK)
    s.rc(400, 200, 90, 60, INK, sw=1.2)
    s.t(445, 235, "轻", 12, INK)
    s.arr(296, 230, 392, 230, OCH, 1.3)
    s.t(360, 196, "虞", 9, OCH)
    s.t(360, 320, "既葬而安，重者先安", 9, BR)
    s.save("lj785a-yu-xian-zhong")


def f786a():
    s = S()
    s.t(380, 56, "族人之妇，不可无纪", 12, INK)
    s.ln(180, 250, 640, 250, OCH, 1.4)
    for i in range(6):
        s.ring(220 + i * 76, 250, 7, INK, 1.0)
    s.rc(120, 210, 44, 80, BR, sw=1.2)
    s.t(142, 250, "宗妇", 9, BR)
    s.ln(164, 250, 180, 250, BR, 1.2)
    s.t(380, 320, "一条线串起一族人：线断了，昭穆就散", 9, BR)
    s.save("lj786a-zong-fu-zhi-ji")


def f787a():
    s = S()
    s.t(380, 56, "外丧则冠而不醴", 12, INK)
    s.body(320, 200, 330, arm_l=(-16, 14), arm_r=(16, 12))
    s.ln(306, 186, 334, 186, INK, 1.2)
    s.t(320, 172, "冠", 9, INK)
    s.rc(420, 214, 90, 18, INK, sw=1.1)
    s.t(465, 246, "醴", 9, BR)
    s.ln(430, 208, 430, 238, OCH, 1.6)
    s.t(530, 228, "撤去", 9, OCH, "start")
    s.t(480, 300, "三加照行", 9, BR)
    s.t(320, 366, "形式可减，成人那一步不可减", 9, LG)
    s.save("lj787a-guan-er-bu-li")


def f788a():
    s = S()
    s.t(380, 56, "因丧服而冠", 12, INK)
    s.body(300, 200, 330, arm_l=(-14, 16), arm_r=(14, 16))
    s.ln(286, 186, 314, 186, INK, 1.2)
    s.t(300, 172, "冠", 9, INK)
    s.rc(284, 236, 34, 16, OCH, sw=1.2)
    s.t(300, 270, "丧服", 9, OCH)
    s.ln(440, 180, 440, 330, OCH, 1.6)
    s.t(460, 250, "不再改", 9, OCH, "start")
    s.t(300, 366, "一冠定终身：身分只能确立一次", 9, LG)
    s.save("lj788a-yin-sang-fu-er-guan")


if __name__ == "__main__":
    for fn in (f779a, f780a, f781a, f782a, f783a, f784a, f785a, f786a, f787a, f788a):
        fn()
    print("done")
