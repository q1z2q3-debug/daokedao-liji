# -*- coding: utf-8 -*-
"""v0.1.104 批（LJ829-LJ838）图一·故事图"""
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













def f829a():
    s = S()
    s.t(380, 56, "以上牲祭于宗子之家", 12, INK)
    s.ln(360, 186, 360, 330, BR, 1.3); s.ln(416, 186, 416, 330, BR, 1.3)
    s.ln(352, 182, 424, 182, BR, 1.2); s.t(388, 172, "宗子之家", 9, LG)
    s.body(500, 210, 330, arm_l=(-14, 12), arm_r=(14, 10))
    s.t(500, 182, "宗子", 9, LG)
    s.body(230, 200, 330, arm_l=(-16, 14), arm_r=(16, 12))
    s.t(230, 172, "庶子·大夫", 9, OCH)
    s.rc(150, 236, 44, 30, OCH, sw=1.2)
    s.t(172, 288, "少牢", 9, OCH)
    s.arr(246, 250, 344, 254, OCH, 0.9)
    s.t(380, 366, "牲随爵升，庙随宗在", 9, LG)
    s.save("lj829a-yi-shang-sheng-ji-yu-zong-zi")


def f830a():
    s = S()
    s.t(380, 56, "祝曰：孝子某，使介子某执其常事", 12, INK)
    s.rc(90, 196, 120, 46, LINE, sw=1.0, dash="4,3")
    s.t(150, 224, "宗子在他国", 9, BR)
    s.ln(430, 200, 430, 330, BR, 1.3); s.ln(486, 200, 486, 330, BR, 1.3)
    s.ln(422, 196, 494, 196, BR, 1.2); s.t(458, 186, "庙", 9, LG)
    s.body(560, 220, 330, arm_l=(-14, 14), arm_r=(14, 12))
    s.t(560, 192, "介子·摄", 9, OCH)
    s.body(360, 240, 330, arm_l=(-12, 14), arm_r=(12, 12))
    s.t(360, 212, "祝", 9, LG)
    s.rc(372, 246, 10, 40, OCH, sw=1.0)
    s.arr(380, 250, 520, 250, OCH, 0.9)
    s.t(310, 366, "一句，把权转过去", 9, LG)
    s.save("lj830a-zhu-yue-shi-jie-zi")


def f831a():
    s = S()
    s.t(380, 56, "摄主不厌祭：祭末不为阳厌", 12, INK)
    s.ln(200, 268, 470, 268, BR, 1.4); s.ln(200, 268, 200, 330, BR, 1.2); s.ln(470, 268, 470, 330, BR, 1.2)
    for i in range(3):
        s.rc(224 + i * 74, 238, 46, 30, INK, sw=1.1)
    s.t(350, 226, "荐俎", 9, LG)
    s.body(600, 220, 330, arm_l=(-16, 16), arm_r=(16, 14))
    s.t(600, 192, "摄主", 9, LG)
    s.rc(500, 286, 70, 44, LINE, sw=1.0, dash="4,3")
    s.t(535, 314, "西北隅", 9, BR)
    s.xmark(556, 292, 10, OCH)
    s.t(380, 366, "不敢替神说一句「够了」", 9, LG)
    s.save("lj831a-bu-yan-ji")


def f832a():
    s = S()
    s.t(380, 56, "不旅：布奠于宾，宾奠而不举", 12, INK)
    s.ln(160, 292, 640, 292, BR, 1.4)
    s.rc(300, 244, 40, 30, INK, sw=1.1); s.t(320, 236, "觯", 9, LG)
    s.body(250, 210, 330, arm_l=(-16, 14), arm_r=(18, 10))
    s.t(250, 182, "主人", 9, LG)
    s.body(460, 210, 330, arm_l=(-18, 10), arm_r=(16, 14))
    s.t(460, 182, "宾", 9, LG)
    s.rc(400, 244, 40, 30, LINE, sw=1.0, dash="4,3"); s.t(420, 300, "荐南", 9, BR)
    s.arr(292, 258, 392, 258, BR, 0.9)
    s.xmark(420, 226, 10, OCH)
    s.t(380, 366, "杯放在那里，谁也不先举", 9, LG)
    s.save("lj832a-bu-lv")


def f833a():
    s = S()
    s.t(380, 56, "不嘏，不绥祭：不敢受福", 12, INK)
    s.body(180, 210, 330, arm_l=(-14, 14), arm_r=(16, 10))
    s.t(180, 182, "尸", 9, LG)
    s.rc(210, 210, 12, 46, INK, sw=1.0)
    s.rc(370, 214, 90, 42, LINE, sw=1.0, dash="4,3")
    s.t(415, 241, "嘏辞", 9, BR)
    s.xmark(478, 238, 10, OCH)
    s.body(580, 220, 330, arm_l=(-16, 14), arm_r=(16, 12))
    s.t(580, 192, "摄主", 9, LG)
    s.t(380, 366, "不敢接的福，别先做接的姿势", 9, LG)
    s.save("lj833a-bu-gu-bu-sui-ji")


def f834a():
    s = S()
    s.t(380, 56, "不配：祝辞不言以某妃配某氏", 12, INK)
    s.body(250, 220, 330, arm_l=(-14, 14), arm_r=(16, 10))
    s.t(250, 192, "祝", 9, LG)
    s.rc(270, 206, 14, 60, INK, sw=1.0)
    s.ln(286, 220, 460, 220, BR, 1.0)
    s.t(370, 208, "皇祖伯某", 9, LG)
    s.ln(286, 250, 400, 250, LINE, 1.0, dash="4,3")
    s.t(350, 272, "不云配某氏", 9, OCH)
    s.rc(480, 196, 40, 90, LINE, sw=1.0, dash="4,3")
    s.t(500, 250, "妣位", 9, BR)
    s.arr(300, 216, 470, 216, OCH, 0.9)
    s.t(380, 330, "请了祖，未请妣", 9, BR)
    s.save("lj834a-bu-pei")


def f835a():
    s = S()
    s.t(380, 56, "不归肉：留之共燕", 12, INK)
    s.ln(180, 300, 580, 300, BR, 1.4)
    s.rc(430, 272, 72, 28, INK, sw=1.1)
    s.t(466, 288, "俎肉", 9, LG)
    for x in (210, 340, 560):
        s.body(x, 210, 330, arm_l=(-16, 12), arm_r=(16, 12))
        s.t(x, 182, "与祭者", 9, LG)
    s.body(680, 220, 330, arm_l=(-14, 12), arm_r=(14, 10))
    s.t(680, 192, "宾", 9, BR)
    s.xmark(640, 240, 12, OCH)
    s.t(380, 366, "不能体面地送，就体面地一起吃", 9, LG)
    s.save("lj835a-bu-gui-rou")


def f836a():
    s = S()
    s.t(380, 56, "其辞于宾：宗兄、宗弟、宗子在他国", 12, INK)
    s.ln(420, 190, 420, 330, BR, 1.3); s.ln(476, 190, 476, 330, BR, 1.3)
    s.ln(412, 186, 484, 186, BR, 1.2); s.t(448, 176, "门", 9, LG)
    s.body(330, 220, 330, arm_l=(-16, 14), arm_r=(18, 8))
    s.t(330, 192, "使", 9, LG)
    s.rc(344, 226, 10, 40, INK, sw=1.0)
    s.body(560, 220, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(560, 192, "宾", 9, LG)
    s.arr(354, 244, 410, 244, BR, 0.9)
    s.t(380, 366, "先告一声，才敢用人家的礼", 9, LG)
    s.save("lj836a-qi-ci-yu-bin")


def f837a():
    s = S()
    s.t(380, 56, "望墓而为坛，以时祭", 12, INK)
    s.pg("M90,330 Q150,262 215,330", BR, sw=1.3)
    s.t(150, 258, "墓", 9, LG)
    s.rc(250, 302, 82, 28, OCH, sw=1.3)
    s.t(291, 322, "坛", 11, OCH)
    s.body(420, 210, 330, arm_l=(-16, 12), arm_r=(16, 10))
    s.t(420, 182, "庶子·无爵", 9, LG)
    s.ln(340, 288, 392, 282, BR, 0.9)
    s.rc(540, 200, 130, 100, LINE, sw=1.0, dash="4,3")
    s.t(605, 240, "庙", 11, BR)
    s.xmark(605, 254, 20, OCH)
    s.t(605, 322, "不祭于庙", 9, BR)
    s.t(380, 366, "没有条件，就换地点", 9, LG)
    s.save("lj837a-wang-mu-er-wei-tan")


def f838a():
    s = S()
    s.t(380, 56, "祭成丧者必有尸，尸必以孙", 12, INK)
    s.rc(180, 240, 120, 60, INK, sw=1.1)
    s.t(240, 232, "成人之位", 9, LG)
    s.t(240, 274, "虚位待尸", 9, BR)
    s.body(420, 230, 330, arm_l=(-18, 14), arm_r=(16, 12))
    s.t(420, 202, "孙·代尸", 9, OCH)
    s.rc(520, 250, 110, 50, LINE, sw=1.0, dash="4,3")
    s.t(575, 280, "殇·厌", 10, BR)
    s.arr(306, 270, 404, 270, BR, 0.9)
    s.t(380, 366, "有尸无尸，判的是成人未成人", 9, LG)
    s.save("lj838a-ji-cheng-sang-zhe-bi-you-shi")


if __name__ == "__main__":
    for fn in (f829a, f830a, f831a, f832a, f833a, f834a, f835a, f836a, f837a, f838a):
        fn()
    print("done")
