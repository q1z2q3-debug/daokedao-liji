# -*- coding: utf-8 -*-
"""v0.1.144 批（LJ1201-LJ1210）图一·故事图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import P, INK, OCH, BR, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "book", "story")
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

    def pg(self, d, c=INK, fill="none", sw=1.1):
        self.b.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')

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


def f1201a():
    s = S()
    s.t(380, 56, "父母舅姑之物，不传、不敢近", 15, INK)
    s.t(380, 84, "孝里有一半，是不许碰", 10, LG)
    s.rc(150, 112, 460, 130, INK, "none", 1.1)
    s.t(380, 134, "尊处　诸物停在常位", 9, LG)
    for i, w in enumerate(("衣衾", "簟席", "枕几", "杖屦", "敦牟卮匜")):
        x = 190 + i * 84
        s.rc(x, 156, 70, 40, OCH if i == 3 else INK, "none", 0.9)
        s.t(x + 35, 180, w, 8, OCH if i == 3 else INK)
    s.t(380, 226, "不传　・　勿敢近　・　非馂不用", 9, BR)
    s.ln(380, 258, 380, 284, LG, 1.0, "5 4")
    s.t(380, 302, "子妇立于此界之外", 9, LG)
    s.t(380, 316, "界限立住，亲近才不失礼", 9, BR)
    s.save("lj1201a-bu-chuan")


def f1202a():
    s = S()
    s.t(380, 56, "子妇佐馂：吃尽，不使有余", 15, INK)
    s.t(380, 84, "不剩，是不让老人再吃一遍", 10, LG)
    s.rc(190, 118, 380, 120, INK, "none", 1.1)
    s.t(380, 142, "父母之食", 10, INK)
    for i in range(3):
        s.ring(250 + i * 60, 176, 14, LG, 1.0)
    s.t(250, 176, "余", 8, LG)
    s.t(310, 176, "余", 8, LG)
    s.t(370, 176, "余", 8, LG)
    s.arr(380, 244, 380, 272, BR, 1.0)
    s.t(380, 292, "子妇佐而尽之", 10, BR)
    s.t(200, 292, "末：无", 8, LG)
    s.t(560, 292, "原：再", 8, LG)
    s.t(380, 316, "每食馂而尽之，末有原也", 9, LG)
    s.save("lj1202a-zuo-jun")


def f1203a():
    s = S()
    s.t(380, 56, "在尊者之所：一长串「不敢」", 15, INK)
    s.t(380, 84, "礼几乎不说话，只说不敢", 10, LG)
    s.rc(330, 118, 100, 150, INK, "none", 1.1)
    s.t(380, 150, "身", 11, INK)
    s.t(380, 180, "应唯・敬对", 8, LG)
    s.t(380, 206, "慎齐・周旋", 8, LG)
    s.t(380, 232, "不敢哕噫嚏咳", 8, LG)
    s.t(380, 258, "不敢唾洟", 8, OCH)
    for pos in ((250, 128), (510, 128), (250, 218), (510, 218)):
        s.xmark(pos[0], pos[1], 8, OCH)
    s.t(250, 112, "声", 8, LG)
    s.t(510, 112, "形", 8, LG)
    s.t(250, 240, "秽", 8, LG)
    s.t(510, 240, "体", 8, LG)
    s.t(380, 300, "寒不敢袭，痒不敢搔", 9, LG)
    s.t(380, 316, "父母唾洟不见：辄刷去之", 9, BR)
    s.save("lj1203a-ying-wei")


def f1204a():
    s = S()
    s.t(380, 56, "冠带垢，和灰请漱", 15, INK)
    s.t(380, 84, "六次「请」，好意也要经许可", 10, LG)
    s.rc(120, 130, 240, 60, INK, "none", 1.0)
    s.t(240, 156, "冠带　手漱", 10, INK)
    s.t(240, 178, "用力浅", 8, LG)
    s.rc(400, 130, 240, 60, BR, "none", 1.0)
    s.t(520, 156, "衣裳　足澣", 10, BR)
    s.t(520, 178, "用力深", 8, LG)
    s.t(240, 216, "和灰渍之", 8, LG)
    s.t(520, 216, "绽裂则纫箴补缀", 8, LG)
    s.ln(90, 244, 670, 244, LG, 0.9, "6 4")
    s.t(230, 272, "五日　燂汤请浴", 9, BR)
    s.t(380, 272, "三日　具沐", 9, BR)
    s.t(530, 272, "面用潘・足用汤", 9, BR)
    s.t(380, 316, "不是替尊者洗，是先请尊者许", 9, OCH)
    s.save("lj1204a-qing-shu")


def f1205a():
    s = S()
    s.t(380, 56, "男不言内，女不言外", 15, INK)
    s.t(380, 84, "先划事，再划言", 10, LG)
    s.rc(110, 116, 540, 160, INK, "none", 1.1)
    s.ln(380, 116, 380, 276, LG, 1.1)
    s.t(245, 142, "内", 11, INK)
    s.t(515, 142, "外", 11, INK)
    s.t(245, 172, "女不言外", 9, LG)
    s.t(515, 172, "男不言内", 9, LG)
    s.rc(300, 194, 160, 34, BR, "none", 0.9)
    s.t(380, 216, "授器以篚，无篚则奠地", 8, BR)
    s.t(245, 248, "不共井・不共浴", 8, LG)
    s.t(515, 248, "不通寝席・不通假", 8, LG)
    s.t(380, 300, "夜行以烛，无烛则止", 9, LG)
    s.t(380, 316, "此防古礼，读其立法之意，不读其条文", 9, OCH)
    s.save("lj1205a-nei-wai")


def f1206a():
    s = S()
    s.t(380, 56, "孝者敬者，命勿逆勿怠", 15, INK)
    s.t(380, 84, "越孝顺，越要防恃宠而慢", 10, LG)
    rows = [("饮食之", "虽不耆，必尝而待"), ("加之衣服", "虽不欲，必服而待"), ("加之事人代之", "姑与之，姑使之，而后复之")]
    for i, (a, b) in enumerate(rows):
        y = 120 + i * 56
        s.rc(130, y, 210, 40, INK, "none", 1.0)
        s.t(235, y + 25, a, 9, INK)
        s.arr(346, y + 20, 392, y + 20, BR, 0.9)
        s.t(400, y + 25, b, 9, OCH, 'start')
    s.t(380, 300, "恃其孝敬之爱，或则违解", 9, LG)
    s.t(380, 316, "好人尤须立规矩", 9, BR)
    s.save("lj1206a-wu-ni")


def f1207a():
    s = S()
    s.t(380, 56, "姑纵之，而宁数休之", 15, INK)
    s.t(380, 84, "爱这一个，不可把苦挪给那一个", 10, LG)
    s.rc(180, 130, 120, 80, INK, "none", 1.0)
    s.t(240, 160, "此", 11, INK)
    s.t(240, 186, "所爱者", 8, LG)
    s.rc(460, 130, 120, 80, BR, "none", 1.0)
    s.t(520, 160, "彼", 11, BR)
    s.t(520, 186, "不爱者", 8, LG)
    s.arr(306, 170, 456, 170, OCH, 1.1)
    s.xmark(380, 170, 10, OCH)
    s.t(380, 148, "移苦", 8, OCH)
    s.ln(200, 236, 560, 236, LG, 0.9, "6 4")
    for i in range(4):
        s.t(240 + i * 100, 264, "休", 9, LG)
        s.ln(200 + i * 100, 278, 280 + i * 100, 278, LG, 0.8)
    s.t(380, 300, "宁可数数休息，不可移此勤劳于彼", 9, BR)
    s.t(380, 316, "偏爱不许转嫁成本", 9, OCH)
    s.save("lj1207a-gu-zong")


def f1208a():
    s = S()
    s.t(380, 56, "父母有过，柔声以谏", 15, INK)
    s.t(380, 84, "争得让父母下得来台", 10, LG)
    for i, (w, x) in enumerate((("下气", 220), ("怡色", 380), ("柔声", 540))):
        s.rc(x - 55, 118, 110, 40, INK, "none", 1.0)
        s.t(x, 144, w, 10, INK)
    s.arr(380, 162, 380, 192, BR, 1.0)
    s.t(380, 212, "谏若不入", 9, LG)
    s.rc(280, 226, 200, 38, OCH, "none", 0.9)
    s.t(380, 250, "起敬起孝，说则复谏", 9, OCH)
    s.t(380, 292, "不说：与其得罪乡党，宁孰谏", 9, BR)
    s.t(380, 316, "挞之流血，不敢疾怨", 9, LG)
    s.save("lj1208a-jian")


def f1209a():
    s = S()
    s.t(380, 56, "爱亲所爱，没身不衰", 15, INK)
    s.t(380, 84, "连自己的偏爱，也让给父母的偏爱", 10, LG)
    s.rc(300, 112, 160, 50, OCH, "none", 1.1)
    s.t(380, 142, "父母所爱", 10, OCH)
    for i, (w, x) in enumerate((("婢子", 140), ("庶子", 250), ("庶孙", 510), ("所爱之妾", 620))):
        s.rc(x - 48, 196, 96, 36, BR, "none", 0.9)
        s.t(x, 218, w, 8, BR)
        s.arr(x, 168, x, 192, LG, 0.8)
    s.t(380, 260, "衣服・饮食・执事，毋敢视", 9, LG)
    s.rc(260, 274, 240, 34, INK, "none", 0.9)
    s.t(380, 296, "没身不衰", 9, INK)
    s.t(380, 316, "出与不出，标准在父母", 9, OCH)
    s.save("lj1209a-ai-qi-suo-ai")


def f1210a():
    s = S()
    s.t(380, 56, "父母虽没，思贻父母令名", 15, INK)
    s.t(380, 84, "孝的最后一道，是一个人做决定时", 10, LG)
    s.rc(300, 112, 160, 46, INK, "none", 1.1)
    s.t(380, 140, "将有所为", 10, INK)
    s.arr(330, 158, 210, 200, BR, 0.9)
    s.arr(430, 158, 550, 200, BR, 0.9)
    s.rc(120, 206, 180, 56, INK, "none", 1.0)
    s.t(210, 230, "为善", 10, INK)
    s.t(210, 250, "思贻令名", 8, LG)
    s.rc(460, 206, 180, 56, OCH, "none", 1.0)
    s.t(550, 230, "为不善", 10, OCH)
    s.t(550, 250, "思贻羞辱", 8, LG)
    s.t(210, 288, "必果", 10, BR)
    s.t(550, 288, "必不果", 10, OCH)
    s.t(380, 316, "从「后王命冢宰」收在这一念", 9, LG)
    s.save("lj1210a-ling-ming")


for fn in (f1201a, f1202a, f1203a, f1204a, f1205a,
           f1206a, f1207a, f1208a, f1209a, f1210a):
    fn()
print("done 10 story 144")
