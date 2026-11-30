# -*- coding: utf-8 -*-
"""v0.1.136 批（LJ1126-LJ1132）图一·故事图"""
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


def f1126a():
    s = S()
    s.t(380, 56, "三　诏", 15, INK)
    s.t(380, 84, "求而未之得，故於彼於此皆告", 10, LG)
    for i, (x, lab) in enumerate(((190, "庭：纳牲"), (380, "室：血毛"), (570, "堂：羹定"))):
        s.rc(x - 60, 150, 120, 90)
        s.t(x, 176, lab, 9, INK)
        s.dot(x, 214, 4, OCH)
    s.t(380, 286, "於彼乎？於此乎？", 11, BR)
    s.t(380, 312, "三诏不同位", 9, LG)
    s.save("lj1126a-tai-miao")


def f1127a():
    s = S()
    s.t(380, 56, "四　等", 15, INK)
    s.t(380, 84, "献数随神之尊而加", 10, LG)
    rows = (("一献", 110, "质"), ("三献", 150, "文"), ("五献", 190, "察"), ("七献", 230, "神"))
    for i, (lab, w, word) in enumerate(rows):
        y = 140 + i * 40
        s.rc(220, y, w, 22)
        s.t(210, y + 15, lab, 9, LG, 'end')
        s.t(220 + w + 12, y + 15, word, 9, OCH, 'start')
    s.t(380, 302, "质·文·察·神：礼愈上愈有在场感", 9, BR)
    s.save("lj1127a-qi-xian")


def f1128a():
    s = S()
    s.t(380, 56, "列　庭", 15, INK)
    s.t(380, 84, "龟先知，金见情，帛璧尊德，杂物共财", 10, LG)
    for i, lab in enumerate(("龟", "金", "帛璧", "杂物")):
        x = 130 + i * 140
        s.rc(x, 170, 80, 60)
        s.t(x + 40, 206, lab, 10, INK)
        s.t(x + 40, 254, ("先知", "见情", "尊德", "共财")[i], 9, LG)
    s.arr(90, 200, 120, 200, BR, 0.9)
    s.t(380, 300, "四海九州之味 · 四时之气", 9, BR)
    s.save("lj1128a-wang-shi")


def f1129a():
    s = S()
    s.t(380, 56, "五　至", 15, INK)
    s.t(380, 84, "五种关系，各到极处", 10, LG)
    items = (("郊", "敬"), ("庙", "仁"), ("丧", "忠"), ("服器", "仁"), ("宾币", "义"))
    for i, (a, b) in enumerate(items):
        x = 90 + i * 130
        s.rc(x, 150, 80, 50)
        s.t(x + 40, 180, a, 10, INK)
        s.t(x + 40, 226, b + "之至", 9, OCH)
    s.t(380, 290, "君子欲观仁义之道，礼其本也", 9, BR)
    s.t(380, 312, "不敢致：不添、不改、不解释", 9, LG)
    s.save("lj1129a-si-zhi")


def f1130a():
    s = S()
    s.t(380, 56, "甘与白", 15, INK)
    s.t(380, 84, "不偏，才盛得住", 10, LG)
    s.ring(230, 190, 62, BR, 1.1)
    s.t(230, 196, "甘", 12, OCH)
    s.t(230, 276, "众味之本", 9, LG)
    s.rc(400, 128, 124, 124)
    s.t(462, 196, "白", 12, INK)
    s.t(462, 276, "五色之底", 9, LG)
    s.t(380, 306, "忠信之人可以学礼", 9, BR)
    s.save("lj1130a-gan-bai")


def f1131a():
    s = S()
    s.t(380, 56, "不足以", 15, INK)
    s.t(380, 84, "知识不是能力：一级一级够不着", 10, LG)
    for i in range(3):
        s.rc(460 - i * 60, 130 + i * 52, 60 + i * 120, 22)
        s.t(380, 146 + i * 52, "", 9, LG)
    labels = ("诵诗三百", "一献", "大飨")
    for i, lab in enumerate(labels):
        s.t(120, 148 + i * 52, lab, 9, LG, 'start')
    s.t(120, 300, "大旅 → 飨帝", 9, OCH, 'start')
    s.arr(180, 300, 300, 300, BR, 0.9)
    s.t(380, 316, "毋轻议礼", 10, BR)
    s.save("lj1131a-song-shi")


def f1132a():
    s = S()
    s.t(380, 56, "继烛与晏朝", 15, INK)
    s.t(380, 84, "同一个祭：一个到天黑，一个到傍晚", 10, LG)
    s.ln(120, 140, 640, 140, LINE, 1.0)
    s.t(380, 128, "起", 9, LG)
    s.ln(380, 150, 380, 240, OCH, 1.2)
    s.t(380, 262, "季氏：日不足，继之以烛", 9, BR)
    s.ln(250, 190, 250, 240, INK, 1.1)
    s.t(250, 262, "子路：晏朝而退", 9, INK)
    s.t(380, 306, "有司跛倚以临祭——礼已失效", 9, BR)
    s.save("lj1132a-su-jing")


for fn in (f1126a, f1127a, f1128a, f1129a, f1130a, f1131a, f1132a):
    fn()
print("ok")
