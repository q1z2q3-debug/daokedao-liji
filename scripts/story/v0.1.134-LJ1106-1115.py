# -*- coding: utf-8 -*-
"""v0.1.134 批（LJ1106-LJ1115）图一·故事图"""
import os, sys, math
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


def f1106a():
    s = S()
    s.t(380, 56, "内　心", 15, INK)
    s.t(380, 84, "礼之以少为贵者，以其内心者也", 10, LG)
    for i in range(5):
        s.rc(90 + i * 62, 130, 26, 96)
    s.t(230, 258, "豆·笾·牲牢：皆外物", 9, LG)
    s.ln(380, 118, 380, 282, LINE, 1.0)
    s.ring(520, 190, 56, BR, 1.2)
    s.dot(520, 190, 6, OCH)
    s.t(520, 262, "一心", 9, BR)
    s.t(380, 302, "观天下之物，无可以称其德者", 9, BR)
    s.save("lj1106a-nei-xin")


def f1107a():
    s = S()
    s.t(380, 56, "四　轴", 15, INK)
    s.t(380, 84, "内之为尊，外之为乐；少之为贵，多之为美", 10, LG)
    s.t(140, 140, "内之为尊", 11, INK)
    s.t(620, 140, "外之为乐", 11, INK)
    s.t(140, 250, "少之为贵", 11, INK)
    s.t(620, 250, "多之为美", 11, INK)
    s.arr(250, 185, 318, 185, BR)
    s.arr(510, 185, 442, 185, BR)
    s.ring(380, 185, 52, BR)
    s.t(380, 191, "称", 16, OCH)
    s.t(380, 302, "多则僣，寡则隘，唯其称也", 9, BR)
    s.save("lj1107a-nei-wai")


def f1108a():
    s = S()
    s.t(380, 56, "大牢之界", 15, INK)
    s.t(380, 84, "大夫用之为礼，匹士用之为攘", 10, LG)
    s.t(108, 166, "大夫", 9, LG, 'end')
    s.rc(120, 148, 260, 24)
    s.t(250, 165, "大牢", 9, INK)
    s.t(108, 236, "匹士", 9, LG, 'end')
    s.rc(120, 216, 170, 24)
    s.t(205, 233, "少牢", 9, INK)
    s.rc(290, 216, 100, 24, OCH, "none", 1.0, "4 3")
    s.xmark(340, 228, 10, BR)
    s.t(380, 288, "常祭少牢，遣奠卒哭祔用大牢", 9, LG)
    s.t(380, 310, "上限之内是礼，上限之外是攘", 9, BR)
    s.save("lj1108a-da-lao")


def f1109a():
    s = S()
    s.t(380, 56, "滥　", 15, INK)
    s.t(380, 84, "不是奢，是占用了不属于自己的等级", 10, LG)
    s.t(150, 130, "天子", 9, LG)
    s.ring(150, 168, 20, INK)
    s.t(150, 206, "玉", 9, LG)
    s.t(300, 130, "诸侯", 9, LG)
    s.ring(300, 168, 14, INK)
    s.t(300, 206, "象", 9, LG)
    s.t(450, 130, "大夫", 9, LG)
    s.ring(450, 168, 9, INK)
    s.t(450, 206, "龟", 9, LG)
    s.rc(560, 122, 110, 96, OCH, "none", 1.1, "4 3")
    for i in range(3):
        s.ln(585 + i * 30, 146, 585 + i * 30, 196, INK, 1.0)
    s.t(615, 242, "管仲", 9, OCH)
    s.xmark(700, 136, 8, BR)
    s.t(380, 288, "镂簋·朱纮·山节藻棁：器、冠、室三处皆越", 9, BR)
    s.t(380, 310, "君子以为滥矣", 9, LG)
    s.save("lj1109a-lian-lan")


def f1110a():
    s = S()
    s.t(380, 56, "隘　", 15, INK)
    s.t(380, 84, "豚肩不揜豆：不是穷，是气象褊狭", 10, LG)
    s.ring(220, 176, 76, INK, 1.2)
    s.rc(185, 168, 92, 18, INK)
    s.ln(202, 252, 186, 292, BR, 1.0)
    s.ln(238, 252, 254, 292, BR, 1.0)
    s.ln(176, 292, 264, 292, INK, 1.2)
    s.t(220, 118, "豆", 9, LG)
    s.t(330, 172, "肩宽不及豆径", 9, BR, 'start')
    s.t(540, 132, "澣衣濯冠", 10, INK)
    s.rc(500, 152, 170, 18)
    s.rc(500, 186, 140, 18)
    s.t(580, 228, "以朝", 9, BR)
    s.t(380, 306, "众之纪也，纪散而众乱", 9, BR)
    s.save("lj1110a-ai")


def f1111a():
    s = S()
    s.t(380, 56, "战与祭", 15, INK)
    s.t(380, 84, "得其道者，战则克，祭则受福", 10, LG)
    s.t(200, 120, "战", 12, INK)
    for x in (160, 200, 240):
        s.arr(x, 250, x, 200, BR)
    s.t(200, 276, "克", 10, BR)
    s.t(560, 120, "祭", 12, INK)
    for i, x in enumerate((520, 560, 600)):
        s.ring(x, 225, 12 - i * 2, BR)
    s.t(560, 276, "受福", 10, BR)
    s.t(380, 200, "得其道", 11, OCH)
    s.t(380, 302, "不多不少，随而称当", 9, LG)
    s.save("lj1111a-zhan-ji")


def f1112a():
    s = S()
    s.t(380, 56, "五　不", 15, INK)
    s.t(380, 84, "祭祀不祈：把功利的动机从祭里剔出去", 10, LG)
    rows = ((128, "不祈"), (163, "不麾蚤"), (198, "不乐葆大"), (233, "不善嘉事"), (268, "不美多品"))
    for y, lab in rows:
        s.rc(150, y, 370, 18)
        s.xmark(130, y + 9, 7, BR)
        s.t(535, y + 13, lab, 9, BR, 'start')
    s.t(380, 306, "祭为感霜露而思亲，不为就亲求福", 9, LG)
    s.save("lj1112a-bu-qi")


def f1113a():
    s = S()
    s.t(380, 56, "逆　祀", 15, INK)
    s.t(380, 84, "臣在君上：昭穆一倒，秩序跟着倒", 10, LG)
    for i in range(3):
        s.rc(210, 170 + i * 52, 54, 40)
        s.rc(490, 170 + i * 52, 54, 40)
    s.rc(210, 116, 54, 40, OCH, "none", 1.2)
    s.arr(480, 156, 272, 134, OCH)
    s.t(150, 196, "昭", 9, LG)
    s.t(612, 196, "穆", 9, LG)
    s.t(700, 134, "跻僖公", 9, OCH, 'end')
    s.t(380, 306, "新鬼大、故鬼小——一句谀辞改了次序", 9, BR)
    s.save("lj1113a-ni-si")


def f1114a():
    s = S()
    s.t(380, 56, "体与设", 15, INK)
    s.t(380, 84, "体不备不成人；设之不当，犹不备", 10, LG)
    for i in range(2):
        for j in range(2):
            s.rc(110 + i * 100, 130 + j * 78, 88, 68)
    for i, lab in enumerate(("发肤", "骨肉", "筋脉", "血")):
        s.t(154 + (i // 2) * 100, 168 + (i % 2) * 78, lab, 9, INK)
    s.t(200, 116, "体备", 9, LG)
    for i in range(2):
        for j in range(2):
            s.rc(430 + i * 100, 130 + j * 78, 88, 68)
    s.t(478, 168, "发肤", 9, INK)
    s.t(578, 168, "骨肉", 9, INK)
    s.t(478, 246, "筋脉", 9, INK)
    s.rc(530, 208, 88, 68, OCH, "none", 1.0, "4 3")
    s.xmark(534, 242, 9, BR)
    s.t(520, 116, "设不当", 9, LG)
    s.t(380, 304, "大不可损，小不可益", 9, BR)
    s.save("lj1114a-ti-bei")


def f1115a():
    s = S()
    s.t(380, 56, "一诚两形", 15, INK)
    s.t(380, 84, "竭情尽慎取于少，美而文取于多", 10, LG)
    s.arr(360, 176, 232, 142, BR)
    s.arr(400, 176, 528, 142, BR)
    s.rc(110, 112, 130, 40)
    s.t(175, 137, "少小下素", 9, INK)
    s.rc(510, 112, 160, 40)
    s.t(590, 137, "多大高文", 9, INK)
    s.dot(380, 176, 6, OCH)
    s.t(380, 204, "诚顺", 10, OCH)
    s.t(380, 280, "内行诚顺则以少，外行诚顺则以多", 9, LG)
    s.t(380, 306, "同一「若」字，两向皆通", 9, BR)
    s.save("lj1115a-jie-qing")


for fn in (f1106a, f1107a, f1108a, f1109a, f1110a, f1111a, f1112a, f1113a, f1114a, f1115a):
    fn()
print("ok")
