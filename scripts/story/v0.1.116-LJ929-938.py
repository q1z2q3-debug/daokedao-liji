# -*- coding: utf-8 -*-
"""v0.1.116 批（LJ929-LJ938）图一·故事图"""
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


def f929a():
    s = S()
    s.t(380, 56, "丧纪以服之轻重为序", 12, INK)
    s.t(380, 84, "爵位在场外，亲情在场内", 9, BR)
    for i, (nm, h) in enumerate((("斩衰", 96), ("齐衰", 74), ("大功", 52), ("小功", 34), ("缌", 22))):
        x = 150 + i * 100
        s.rc(x, 290 - h, 74, h, (OCH if i == 0 else LINE), sw=1.0)
        s.t(x + 37, 290 - h + 18, nm, 8, (OCH if i == 0 else LG))
    s.ln(120, 290, 640, 290, BR, 1.2)
    s.t(380, 314, "服之轻重，以本亲之旧恩定", 9, LG)
    s.t(380, 348, "丧次之上，爵位不许开口", 9, BR)
    s.t(380, 374, "服，是各人自己的账簿", 9, LG)
    s.save("lj929a-sang-ji-yi-fu")


def f930a():
    s = S()
    s.t(380, 56, "公与族燕：则以齿", 12, INK)
    s.ln(140, 290, 620, 290, LINE, 1.1)
    s.body(230, 190, 290)
    s.t(230, 166, "公", 9, BR)
    s.rc(300, 240, 70, 50, OCH, sw=1.0)
    s.t(335, 268, "齿一", 8, OCH)
    s.body(470, 200, 290)
    s.t(470, 176, "族兄", 9, LG)
    s.t(580, 268, "齿二", 8, LG)
    s.t(380, 320, "君在席上不列于亲之外", 9, BR)
    s.t(380, 348, "他降一格，一国学得会", 9, BR)
    s.t(380, 374, "尊不失，只一时降下", 9, LG)
    s.save("lj930a-gong-yu-zu-yan")


def f931a():
    s = S()
    s.t(380, 56, "族食：世降一等", 12, INK)
    for i, (w, nm) in enumerate(((330, "一世"), (250, "二世"), (170, "三世"), (110, "四世"))):
        y = 130 + i * 46
        s.rc(120, y, w, 30, (BR if i == 0 else LINE), sw=1.0)
        s.t(134, y + 21, nm, 9, (BR if i == 0 else LG), anchor='start')
        if i < 3:
            s.t(120 + w + 14, y + 21, "降一等", 8, OCH, anchor='start')
    s.t(380, 316, "近者稠，远者希　渐，不是绝", 9, BR)
    s.t(380, 348, "用速度定分寸，不必谁来判", 9, BR)
    s.t(380, 374, "亲仍不断，食则渐减", 9, LG)
    s.save("lj931a-shi-jiang-yi-deng")


def f932a():
    s = S()
    s.t(380, 56, "战则守于公祢", 12, INK)
    s.rc(130, 150, 170, 120, BR, sw=1.0)
    s.t(215, 176, "祢庙", 10, BR)
    s.body(215, 196, 270)
    s.t(215, 320, "守者留", 8, LG)
    s.rc(440, 150, 140, 56, OCH, sw=1.0)
    s.t(510, 178, "迁主", 9, OCH)
    s.arr(500, 210, 600, 262, OCH, 1.0)
    s.t(610, 282, "随军行", 9, OCH)
    s.t(380, 320, "一走一留：孝与爱各一", 9, BR)
    s.t(380, 348, "带上主，是不敢自专", 9, LG)
    s.t(380, 374, "留下守，是不敢庙空", 9, LG)
    s.save("lj932a-zhan-shou-gong-ni")


def f933a():
    s = S()
    s.t(380, 56, "正室守大庙", 12, INK)
    s.rc(160, 130, 200, 160, INK, sw=1.2)
    s.t(260, 156, "大庙", 10)
    s.body(260, 200, 290)
    s.t(260, 312, "適子", 9, BR)
    s.t(390, 190, "人正", 9, BR, anchor='start')
    s.t(390, 226, "庙正", 9, BR, anchor='start')
    s.t(390, 262, "两正相对", 9, OCH, anchor='start')
    s.t(380, 348, "不敢以庶守君所重", 9, BR)
    s.t(380, 374, "秩序从「不敢」起", 9, LG)
    s.save("lj933a-zheng-shi-shou-miao")


def f934a():
    s = S()
    s.t(380, 56, "贵者守贵室，子弟守下室", 12, INK)
    s.rc(140, 130, 200, 150, BR, sw=1.0)
    s.t(240, 154, "贵室", 9, BR)
    for i in range(3):
        s.dot(190 + i * 45, 200, 5, BR)
    s.t(240, 262, "诸父诸兄", 8, LG)
    s.rc(400, 190, 200, 110, LINE, sw=1.0)
    s.t(500, 214, "下室", 9, LG)
    for i in range(3):
        s.dot(450 + i * 45, 254, 5, LG)
    s.t(500, 284, "子弟", 8, LG)
    s.t(380, 340, "下让上，上亦不陵下", 9, BR)
    s.t(380, 374, "让道之达，在两头都守住", 9, LG)
    s.save("lj934a-ge-shou-qi-shi")


def f935a():
    s = S()
    s.t(380, 56, "五庙之孙：虽及庶人", 12, INK)
    s.rc(160, 120, 120, 56, BR, sw=1.0)
    s.t(220, 154, "祖庙", 9, BR)
    s.t(280, 152, "未毁", 8, LG)
    s.rc(400, 120, 120, 56, OCH, sw=1.1)
    s.t(460, 154, "庶人", 9, OCH)
    s.ln(286, 148, 394, 148, LINE, 0.9)
    for i, nm in enumerate(("冠", "取妻", "死")):
        s.rc(160 + i * 150, 220, 120, 44, INK, sw=0.9)
        s.t(220 + i * 150, 242, nm, 9, INK)
        s.t(220 + i * 150, 258, "必告 / 必赴", 7, LG)
    s.t(380, 292, "三事皆要「说一声」", 9, LG)
    s.t(380, 348, "位可以掉，告赴不能断", 9, BR)
    s.t(380, 374, "君仍统于亲，故告赴得行", 9, LG)
    s.save("lj935a-wu-miao-zhi-sun")


def f936a():
    s = S()
    s.t(380, 56, "敬吊、临、赙、赗", 12, INK)
    for i, (nm, sub) in enumerate((("吊", "到场"), ("临", "亲哭"), ("赙", "助财"), ("赗", "助送"))):
        x = 150 + i * 120
        s.rc(x - 40, 150, 80, 90, INK, sw=1.0)
        s.t(x, 190, nm, 11, INK)
        s.t(x, 216, sub, 8, LG)
    s.ln(150, 250, 610, 250, BR, 1.1)
    s.t(380, 272, "四事一层进一层", 9, LG)
    s.t(380, 348, "情要拆成动作，缺一件即阙", 9, BR)
    s.t(380, 374, "敬是四事的方式，不是第五件事", 9, LG)
    s.save("lj936a-jing-diao-lin-fu")


def f937a():
    s = S()
    s.t(380, 56, "庶子之官治：邦国有伦", 12, INK)
    s.body(180, 190, 300)
    s.t(180, 166, "庶子官", 9, BR)
    s.rc(300, 160, 150, 60, BR, sw=1.0)
    s.t(375, 186, "有伦", 10, BR)
    s.t(375, 208, "条理", 8, LG)
    s.arr(206, 220, 294, 200, BR, 0.9)
    s.rc(490, 160, 150, 60, OCH, sw=1.0)
    s.t(565, 186, "众乡方", 10, OCH)
    s.t(565, 208, "知所向", 8, LG)
    s.arr(456, 190, 484, 190, BR, 0.9)
    s.t(380, 280, "一官治好，一国各知方向", 9, BR)
    s.t(380, 348, "伦先是条理，不是先说教化", 9, BR)
    s.t(380, 374, "给方向，不替人走路", 9, LG)
    s.save("lj937a-shu-zi-guan-zhi")


def f938a():
    s = S()
    s.t(380, 56, "虽亲，不以犯有司正术", 12, INK)
    s.body(190, 180, 300)
    s.t(190, 156, "公族", 9, BR)
    s.rc(300, 170, 130, 60, LINE, sw=1.0)
    s.t(365, 196, "亲", 10, LG)
    s.t(365, 218, "可哭可宥", 7, LG)
    s.rc(490, 170, 130, 60, INK, sw=1.1)
    s.t(555, 196, "法", 10)
    s.t(555, 218, "不可干", 7, LG)
    s.t(380, 270, "不可干预", 9, OCH)
    s.ln(432, 200, 486, 200, BR, 1.0)
    s.ln(405, 246, 486, 246, P, 0)
    s.pg("M 410,238 L 486,238", P, sw=3.0)
    s.t(380, 290, "干一次，坏一片正路", 9, BR)
    s.t(380, 348, "亲可以令君哭，不可以令法让", 9, BR)
    s.t(380, 374, "同受一法，才成一体", 9, LG)
    s.save("lj938a-bu-yi-qin-fan-fa")


if __name__ == "__main__":
    for fn in (f929a, f930a, f931a, f932a, f933a, f934a, f935a, f936a, f937a, f938a):
        fn()
    print("done")
