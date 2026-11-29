# -*- coding: utf-8 -*-
"""v0.1.114 批（LJ909-LJ918）图一·故事图"""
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




















def f909a():
    s = S()
    s.t(380, 56, "内朝以齿：父兄在上", 12, INK)
    s.rc(140, 108, 210, 58, BR, sw=1.0)
    s.t(245, 132, "父兄·虽贱", 9, BR)
    s.t(245, 154, "位在上", 8, LG)
    s.rc(140, 188, 210, 58, OCH, sw=1.1)
    s.t(245, 212, "子弟·虽贵", 9, OCH)
    s.t(245, 234, "位在下", 8, LG)
    s.arr(245, 184, 245, 162, OCH, 0.9)
    s.t(245, 272, "序以昭穆长幼", 9, LG)
    s.ln(392, 100, 392, 290, BR, 1.0)
    s.t(512, 132, "同姓之臣", 9, BR)
    s.t(512, 164, "不得逾越父兄", 9, LG)
    s.t(512, 204, "齿是家内之序", 9, LG)
    s.t(512, 236, "出门则论官", 9, LG)
    s.t(380, 348, "同姓之内，爵让于伦", 9, BR)
    s.t(380, 374, "出了这道门就不行", 9, LG)
    s.save("lj909a-nei-chao-yi-chi")


def f910a():
    s = S()
    s.t(380, 56, "外朝以官：异姓在内", 12, INK)
    s.rc(86, 168, 74, 52, LINE, dash="5,4")
    s.t(112, 196, "齿", 10, LG)
    s.xmark(146, 196, 8, OCH)
    s.t(123, 240, "不复论年", 8, LG)
    s.ln(110, 268, 660, 268, BR, 1.2)
    for x, la in ((200, "上卿"), (310, "中"), (420, "下"), (530, "士")):
        s.rc(x - 45, 206, 90, 62, INK, sw=1.0)
        s.t(x, 232, la, 10)
        s.t(x, 254, "依官", 8, LG)
    s.t(380, 300, "官之上下，定其位次", 9, LG)
    s.t(380, 348, "与异姓同处，故不以齿", 9, BR)
    s.t(380, 374, "外朝位，司士主之", 9, LG)
    s.save("lj910a-wai-chao-yi-guan")


def f911a():
    s = S()
    s.t(380, 56, "庙中如外朝之位", 12, INK)
    s.ln(120, 110, 120, 290, INK, 1.1)
    s.ln(120, 290, 640, 290, INK, 1.1)
    s.ln(640, 290, 640, 110, INK, 1.1)
    s.ln(120, 110, 640, 110, INK, 1.1)
    s.t(380, 132, "宗庙", 10, BR)
    for i, x in enumerate((200, 320, 440, 560)):
        s.rc(x - 42, 176, 84, 56, LINE, sw=0.9)
        s.t(x, 200, "位", 9, LG)
        s.t(x, 222, "一" if i == 0 else "如外朝", 7, LG)
    s.t(380, 262, "立位所在，一如外朝", 9, LG)
    s.t(380, 348, "位相同，仪各有所本", 9, BR)
    s.t(380, 374, "庙中以德为尊，不以齿", 9, LG)
    s.save("lj911a-miao-zhong-ru-wai-chao")


def f912a():
    s = S()
    s.t(380, 56, "宗人授事：以爵以官", 12, INK)
    s.body(150, 170, 300)
    s.t(150, 146, "宗人", 9, BR)
    s.t(150, 320, "掌礼及宗庙", 8, LG)
    for y, la, zhu in ((110, "司徒", "牛"), (180, "司马", "羊"), (250, "司空", "豕")):
        s.rc(330, y, 190, 56, INK, sw=1.0)
        s.t(425, y + 24, la, 10)
        s.t(425, y + 46, "奉" + zhu, 9, OCH)
        s.arr(190, 232, 324, y + 28, BR, 0.8)
    s.t(560, 132, "官各有所掌", 9, LG)
    s.t(560, 202, "不以齿", 9, LG)
    s.t(560, 272, "以爵定先后", 9, OCH)
    s.t(380, 348, "爵管排队，官管做事", 9, BR)
    s.t(380, 374, "排在末的，可能干着最要紧的", 9, LG)
    s.save("lj912a-zong-ren-shou-shi")


def f913a():
    s = S()
    s.t(380, 56, "登馂、献、受爵：以上嗣", 12, INK)
    s.ln(150, 130, 470, 130, BR, 1.0)
    s.ln(150, 290, 470, 290, BR, 1.2)
    s.ln(150, 290, 150, 130, BR, 1.0)
    s.ln(470, 290, 470, 130, BR, 1.0)
    s.t(310, 150, "堂", 9, LG)
    s.body(310, 200, 290)
    s.t(310, 176, "上嗣", 9, OCH)
    s.t(310, 312, "適长子·祖之正统", 8, LG)
    s.t(560, 150, "馂（最重，先说）", 9, BR)
    s.t(560, 186, "献（酌酒以献）", 9, LG)
    s.t(560, 222, "受爵（受所举之奠）", 9, LG)
    s.t(560, 268, "一「登」包三事", 9, OCH)
    s.t(380, 348, "重担不是一次交，是一层层累上去", 9, BR)
    s.t(380, 374, "大夫之嗣无此礼，辟君也", 9, LG)
    s.save("lj913a-deng-jun-xian-shou-jue")


def f914a():
    s = S()
    s.t(380, 56, "死罪：磬于甸人", 12, INK)
    s.rc(110, 120, 200, 100, LINE, sw=1.0)
    s.t(210, 158, "市朝", 10, LG)
    s.t(210, 186, "众目之下", 8, LG)
    s.xmark(210, 208, 9, OCH)
    s.rc(450, 110, 200, 76, BR, sw=1.1)
    s.t(550, 140, "甸人·郊野", 10, BR)
    s.t(550, 168, "无人之处", 8, LG)
    s.body(550, 226, 310)
    s.t(380, 348, "同姓之死，不在国人眼前", 9, BR)
    s.t(380, 374, "隐的不是罪，是那层亲", 9, LG)
    s.save("lj914a-qing-yu-dian-ren")


def f915a():
    s = S()
    s.t(380, 56, "纤剸亦告：刑先读律", 12, INK)
    s.rc(150, 130, 130, 110, BR, sw=1.0)
    s.t(215, 156, "罪状之书", 9, BR)
    for i in range(4):
        s.ln(172, 176 + i * 16, 258, 176 + i * 16, LINE, 0.8)
    s.arr(286, 186, 380, 186, BR, 0.9)
    s.t(333, 172, "读", 9, OCH)
    s.rc(390, 130, 160, 110, INK, sw=1.1)
    s.t(470, 162, "法律", 10)
    s.t(470, 192, "平断其罪", 8, LG)
    s.arr(470, 244, 470, 272, BR, 0.8)
    s.t(470, 292, "推审到尽", 9, LG)
    s.t(380, 348, "纤读为歼，告读为鞠", 9, BR)
    s.t(380, 374, "读书·用法·令尽", 9, LG)
    s.save("lj915a-xian-zhuan-yi-gao")


def f916a():
    s = S()
    s.t(380, 56, "公族无宫刑", 12, INK)
    s.body(280, 170, 310)
    s.t(280, 146, "公族", 9, BR)
    s.t(400, 240, "髡去其发", 9, OCH)
    s.t(400, 268, "其罪仍在，其形不同", 8, LG)
    s.rc(510, 120, 150, 90, BR, dash="5,4")
    s.t(585, 152, "宫刑", 11, LG)
    s.t(585, 180, "绝人之后", 8, LG)
    s.xmark(585, 200, 9, OCH)
    s.t(380, 348, "诸刑损其形，宫刑断其类", 9, BR)
    s.t(380, 374, "罚一个人，不可罚一支血脉", 9, LG)
    s.save("lj916a-gong-zu-wu-gong-xing")


def f917a():
    s = S()
    s.t(380, 56, "狱成，有司谳于公", 12, INK)
    s.body(170, 190, 310)
    s.t(170, 166, "有司", 9, BR)
    s.arr(206, 226, 286, 200, BR, 0.8)
    s.rc(292, 140, 150, 62, BR, sw=1.0)
    s.t(367, 166, "某之罪", 9, BR)
    s.t(367, 188, "不称其人", 8, LG)
    s.rc(480, 116, 150, 56, INK, sw=1.0)
    s.t(555, 148, "大辟·死罪", 9)
    s.rc(480, 196, 150, 56, OCH, sw=1.0)
    s.t(555, 228, "小辟·刑罪", 9, OCH)
    s.t(380, 300, "先定性其罪，处置另说", 9, BR)
    s.t(380, 348, "狱成者，断而平也", 9, LG)
    s.t(380, 374, "谳者，白也，非判也", 9, LG)
    s.save("lj917a-yu-cheng-you-si-yan")


def f918a():
    s = S()
    s.t(380, 56, "三宥而后不对", 12, INK)
    for i in range(3):
        y = 96 + i * 56
        s.rc(120, y, 140, 40, OCH, sw=0.9)
        s.t(190, y + 26, "公曰宥之", 9, OCH)
        s.arr(264, y + 20, 300, y + 20, LINE, 0.7)
        s.rc(306, y, 160, 40, INK, sw=0.9)
        s.t(386, y + 26, "有司曰在辟", 9)
    s.rc(306, 258, 160, 40, BR, dash="5,4")
    s.t(386, 284, "不对", 9, BR)
    s.arr(230, 292, 300, 278, BR, 0.8)
    s.t(560, 128, "君每言宥", 9, LG)
    s.t(560, 154, "答以将更宽之", 9, LG)
    s.t(560, 196, "至于三", 9, OCH)
    s.t(560, 222, "罪定不复答", 9, OCH)
    s.t(380, 348, "不答，是为君之恩无已", 9, BR)
    s.t(380, 374, "走出，致刑于甸人", 9, LG)
    s.save("lj918a-san-you-bu-dui")


if __name__ == "__main__":
    for fn in (f909a, f910a, f911a, f912a, f913a, f914a, f915a, f916a, f917a, f918a):
        fn()
    print("done")
