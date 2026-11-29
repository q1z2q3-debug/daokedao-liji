# -*- coding: utf-8 -*-
"""v0.1.104 批（LJ839-LJ848）图一·故事图"""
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














def f839a():
    s = S()
    s.t(380, 56, "宗子为殇而死，庶子弗为后", 12, INK)
    s.rc(150, 210, 80, 90, LINE, sw=1.0, dash="4,3")
    s.t(190, 190, "殇·宗子", 9, BR)
    s.xmark(190, 258, 16, OCH)
    s.body(300, 210, 330, arm_l=(-16, 14), arm_r=(16, 12))
    s.t(300, 182, "庶子·弗为后", 9, OCH)
    s.body(470, 210, 330, arm_l=(-16, 12), arm_r=(16, 14))
    s.t(470, 182, "族人·以伦代", 9, LG)
    s.body(620, 220, 330, arm_l=(-14, 12), arm_r=(14, 10))
    s.t(620, 192, "祖", 9, BR)
    s.arr(384, 250, 440, 250, BR, 0.9)
    s.arr(500, 300, 596, 300, OCH, 0.9)
    s.t(380, 366, "准他办事，不许他做父", 9, LG)
    s.save("lj839a-zong-zi-wei-shang-shu-zi-fu-wei-hou")


def f840a():
    s = S()
    s.t(380, 56, "其吉祭特牲，尊宗子从成人", 12, INK)
    s.ln(180, 286, 600, 286, BR, 1.4)
    s.rc(196, 258, 70, 28, OCH, sw=1.2)
    s.t(231, 278, "特牲", 9, OCH)
    s.t(300, 250, "吉祭", 9, LG)
    s.rc(440, 258, 56, 28, INK, sw=1.1)
    s.t(468, 278, "特豚", 9)
    s.t(468, 240, "凡殇", 9, LG)
    s.body(600, 210, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(600, 182, "宗子", 9, LG)
    s.t(380, 366, "位不降，牲不少", 9, LG)
    s.save("lj840a-ji-ji-te-sheng")


def f841a():
    s = S()
    s.t(380, 56, "祭殇不举肺，无肵俎，无玄酒", 12, INK)
    s.ln(190, 292, 570, 292, BR, 1.4)
    for i, x in enumerate((240, 360, 480)):
        s.rc(x - 26, 264, 52, 26, LINE, sw=1.0, dash="4,3")
        s.t(x, 282, ["肺", "肵俎", "玄酒"][i], 9, BR)
    s.t(380, 244, "三样撤去", 9, LG)
    s.body(600, 210, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(600, 182, "摄主", 9, LG)
    s.t(380, 366, "无人可给，就不必摆", 9, LG)
    s.save("lj841a-bu-ju-fei")


def f842a():
    s = S()
    s.t(380, 56, "是谓阴厌：祭于祖庙之奥", 12, INK)
    s.rc(160, 190, 330, 140, INK, sw=1.3)
    s.rc(200, 258, 58, 28, OCH, sw=1.2)
    s.t(229, 277, "馔", 9, OCH)
    s.dot(192, 306, 5, OCH)
    s.t(238, 312, "奥·阴", 9, OCH)
    s.body(600, 210, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(600, 182, "宗子之殇", 9, LG)
    s.t(380, 366, "藏在最深的一角", 9, LG)
    s.save("lj842a-shi-wei-yin-yan")


def f843a():
    s = S()
    s.t(380, 56, "凡殇与无后者，祭于宗子之家", 12, INK)
    s.rc(140, 190, 200, 140, INK, sw=1.3)
    s.t(240, 176, "宗子之家", 9, LG)
    s.rc(160, 284, 60, 30, BR, sw=1.2)
    s.t(190, 304, "尊", 9, BR)
    s.t(190, 346, "东房", 9, BR)
    s.dot(300, 220, 5, INK); s.dot(266, 220, 5, INK); s.dot(300, 254, 5, INK)
    s.t(300, 330, "当室之白·阳", 9, OCH)
    for i, x in enumerate((470, 590)):
        s.body(x, 210, 330, arm_l=(-16, 12), arm_r=(16, 10))
        s.t(x, 182, ["凡殇", "无后者"][i], 9, LG)
    s.arr(430, 250, 350, 240, BR, 0.9)
    s.t(380, 366, "散在各家的，收进最亮的一角", 9, LG)
    s.save("lj843a-fan-shang-yu-wu-hou")


def f844a():
    s = S()
    s.t(380, 56, "止柩就道右，止哭以听变", 12, INK)
    s.ln(100, 330, 660, 330, BR, 1.4)
    s.rc(180, 286, 80, 44, INK, sw=1.3)
    s.t(220, 314, "柩", 10)
    s.t(220, 266, "原位", 9, BR)
    s.rc(420, 286, 80, 44, OCH, sw=1.2, dash="4,3")
    s.t(460, 314, "道右", 10, OCH)
    s.arr(266, 308, 412, 308, OCH, 1.0)
    s.body(320, 210, 330, arm_l=(-18, 14), arm_r=(18, 14))
    s.t(320, 182, "止哭", 9, LG)
    s.t(560, 250, "听变而后行", 9, LG)
    s.t(380, 366, "先止声，再挪位", 9, LG)
    s.save("lj844a-zhi-jiu-dao-you")


def f845a():
    s = S()
    s.t(380, 56, "公馆复，私馆不复", 12, INK)
    s.rc(150, 216, 170, 96, OCH, sw=1.4)
    s.t(235, 196, "公馆·复", 9, OCH)
    s.body(300, 220, 292, arm_l=(-14, 10), arm_r=(14, 10))
    s.rc(450, 216, 170, 96, LINE, sw=1.0, dash="4,3")
    s.t(535, 196, "私馆·不复", 9, BR)
    s.body(600, 220, 292, arm_l=(-14, 10), arm_r=(14, 10))
    s.xmark(535, 264, 14, BR)
    s.t(380, 366, "一声招魂，只在家名分到的地方", 9, LG)
    s.save("lj845a-gong-guan-fu")


def f846a():
    s = S()
    s.t(380, 56, "下殇土周，葬于园，舆机而往", 12, INK)
    s.ln(100, 330, 660, 330, BR, 1.4)
    s.rc(140, 292, 90, 38, LINE, sw=1.1, dash="4,3")
    s.t(185, 316, "园", 9, BR)
    s.rc(250, 296, 100, 34, OCH, sw=1.4)
    s.t(300, 318, "堲周", 10, OCH)
    s.rc(400, 272, 96, 24, INK, sw=1.1)
    s.t(448, 288, "机·绳床", 9)
    for i, x in enumerate((400, 448, 496)):
        s.ln(x, 296, x, 268, LINE, 0.9)
    s.body(560, 200, 310, arm_l=(-14, 12), arm_r=(14, 10))
    s.t(560, 300, "舆者", 9, LG)
    s.arr(350, 284, 392, 284, OCH, 0.9)
    s.t(380, 366, "抬到地方，抽一根绳", 9, LG)
    s.save("lj846a-yu-ji-er-wang")


def f847a():
    s = S()
    s.t(380, 56, "周公曰：岂，不可", 12, INK)
    s.body(180, 220, 330, arm_l=(-16, 12), arm_r=(16, 12))
    s.t(180, 192, "召公", 9, LG)
    s.body(560, 220, 330, arm_l=(-16, 12), arm_r=(16, 12))
    s.t(560, 192, "周公", 9, BR)
    s.rc(242, 236, 10, 46, INK, sw=1.0)
    s.rc(530, 236, 10, 46, INK, sw=1.0)
    s.arr(260, 250, 520, 250, BR, 0.9)
    s.rc(330, 286, 112, 26, LINE, sw=1.0, dash="4,3")
    s.t(386, 304, "不可·不许", 9, BR)
    s.t(386, 268, "史佚听作「岂不可」", 9, OCH)
    s.save("lj847a-qi-bu-ke")


def f848a():
    s = S()
    s.t(380, 56, "出舍于公馆以待事", 12, INK)
    s.rc(120, 200, 150, 110, LINE, sw=1.0, dash="4,3")
    s.t(195, 180, "自家·齐衰", 9, BR)
    s.rc(440, 200, 180, 110, OCH, sw=1.4)
    s.t(530, 180, "公馆", 9, OCH)
    s.body(530, 210, 292, arm_l=(-14, 10), arm_r=(14, 10))
    s.rc(320, 236, 86, 40, INK, sw=1.1)
    s.t(363, 262, "吉祭", 9)
    s.arr(410, 256, 436, 256, OCH, 0.9)
    s.t(240, 350, "等事毕，再归哭", 9, LG)
    s.t(530, 350, "吉凶不同处", 9, LG)
    s.save("lj848a-chu-she-gong-guan")


if __name__ == "__main__":
    for fn in (f839a, f840a, f841a, f842a, f843a, f844a, f845a, f846a, f847a, f848a):
        fn()
    print("done")
