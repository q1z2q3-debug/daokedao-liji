# -*- coding: utf-8 -*-
"""v0.1.137 批（LJ1133-LJ1142）图一·故事图"""
import os, sys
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


def f1133a():
    s = S()
    s.t(380, 56, "特牲与大牢", 15, INK)
    s.t(380, 84, "祭天只用一头犊，祭社却牛羊豕俱备", 10, LG)
    s.ring(180, 200, 54, BR, 1.2)
    s.t(180, 206, "特牲", 12, OCH)
    s.t(180, 272, "郊 · 祭天", 9, LG)
    for i in range(3):
        s.ring(470 + i * 60, 200, 26, INK, 1.0)
    s.t(530, 206, "大牢", 12, INK)
    s.t(530, 272, "社稷", 9, LG)
    s.arr(300, 190, 400, 190, BR, 1.0)
    s.t(380, 176, "愈尊愈少", 9, BR)
    s.t(380, 300, "无物可称，故以少为敬", 9, LG)
    s.save("lj1133a-jiao-te")


def f1134a():
    s = S()
    s.t(380, 56, "三重席与专席", 15, INK)
    s.t(380, 84, "肯撤一层，就是肯认对方一格", 10, LG)
    for i in range(3):
        s.rc(150 + i * 6, 138 + i * 20, 200, 16, INK, "none", 1.0)
    s.t(250, 268, "诸侯相飨：三重席受酢", 9, LG)
    s.rc(480, 184, 200, 18, OCH, "none", 1.1)
    s.t(580, 268, "三献之介：彻为单席", 9, BR)
    s.arr(400, 200, 450, 200, BR, 0.9)
    s.t(380, 306, "降尊以就卑：可以不降而降", 9, LG)
    s.save("lj1134a-san-chong-xi")


def f1135a():
    s = S()
    s.t(380, 56, "饮与食", 15, INK)
    s.t(380, 84, "有乐者饮，无声者食", 10, LG)
    s.pg("M 158 148 L 242 148 L 222 240 L 178 240 Z", INK, "none", 1.0)
    s.t(200, 292, "饮 · 养阳气 · 有乐")
    s.ring(182, 112, 9, OCH, 1.0)
    s.ring(204, 100, 7, OCH, 1.0)
    s.pg("M 500 178 Q 560 250 620 178 Z", INK, "none", 1.0)
    s.t(560, 292, "食 · 养阴气 · 无乐")
    s.t(380, 306, "凡声，阳也", 9, BR)
    s.save("lj1135a-yin-shi")


def f1136a():
    s = S()
    s.t(380, 56, "奇与偶", 15, INK)
    s.t(380, 84, "牲属阳故奇，植物属阴故偶", 10, LG)
    for i in range(3):
        s.rc(170 + i * 52, 160, 34, 40, INK, "none", 1.0)
    s.t(248, 232, "鼎俎 · 九", 9, LG)
    for i in range(4):
        s.ring(440 + i * 46, 184, 15, BR, 1.0)
    s.t(509, 232, "笾豆 · 偶", 9, LG)
    s.t(380, 296, "笾豆所实：水土之品，非人常食", 9, BR)
    s.t(380, 314, "不敢用亵味而贵多品", 9, LG)
    s.save("lj1136a-ding-zu")


def f1137a():
    s = S()
    s.t(380, 56, "三个卡点", 15, INK)
    s.t(380, 84, "乐起于门，止于爵，发于歌", 10, LG)
    s.ln(120, 200, 640, 200, LINE, 1.0)
    for i, (x, lab, sub) in enumerate(((180, "入门", "奏《肆夏》"), (380, "卒爵", "乐阕"), (580, "奠酬", "工升歌"))):
        s.dot(x, 200, 5, OCH if i else INK)
        s.ln(x, 200, x, 168, INK, 0.9)
        s.t(x, 158, lab, 10, INK)
        s.t(x, 240, sub, 9, LG)
    s.t(380, 300, "贵人声：歌者在上，匏竹在下", 9, BR)
    s.save("lj1137a-si-xia")


def f1138a():
    s = S()
    s.t(380, 56, "庭实之列", 15, INK)
    s.t(380, 84, "先知、主和、服猛、往德", 10, LG)
    for i, lab in enumerate(("龟", "钟", "虎豹皮", "束帛加璧")):
        x = 120 + i * 155
        s.rc(x, 168, 110, 48, INK if i < 2 else BR, "none", 1.0)
        s.t(x + 55, 198, lab, 9, INK)
    s.t(380, 262, "龟为前列：信息最先", 9, BR)
    s.t(380, 288, "无方者，各出土地之宜", 9, LG)
    s.t(380, 310, "节远迩之期", 9, LG)
    s.save("lj1138a-lv-bi")


def f1139a():
    s = S()
    s.t(380, 56, "燎数", 15, INK)
    s.t(380, 84, "百 · 五十 · 三十", 10, LG)
    for row, (n, lab, c) in enumerate(((6, "天子百", INK), (4, "公五十", INK), (3, "侯伯子男三十", LG))):
        y = 130 + row * 56
        for i in range(n):
            s.dot(200 + i * 32, y, 3.2, c)
        s.t(120, y + 4, lab, 9, LG, 'start')
    s.t(380, 300, "齐桓公以百燎僣天子", 9, BR)
    s.save("lj1139a-ting-liao")


def f1140a():
    s = S()
    s.t(380, 56, "圭与私觌", 15, INK)
    s.t(380, 84, "君在，则信由君申", 10, LG)
    s.rc(300, 150, 20, 100, OCH, "none", 1.2)
    s.t(310, 200, "", 9)
    s.t(310, 272, "圭 · 申信", 9, BR)
    s.rc(120, 160, 120, 80, INK, "none", 1.0)
    s.t(180, 206, "君亲来", 10, INK)
    s.t(180, 286, "臣不敢私见", 9, LG)
    s.rc(520, 160, 120, 80, LINE, "none", 1.0)
    s.t(580, 206, "君命聘", 10, LG)
    s.t(580, 286, "则有私见", 9, LG)
    s.arr(250, 200, 292, 200, BR, 0.9)
    s.arr(512, 200, 470, 200, LINE, 0.9)
    s.t(380, 316, "信繫於命，不繫於人", 9, LG)
    s.save("lj1140a-si-di")


def f1141a():
    s = S()
    s.t(380, 56, "主客倒置", 15, INK)
    s.t(380, 84, "谁设席，谁在位", 10, LG)
    s.rc(160, 150, 180, 70, INK, "none", 1.0)
    s.t(250, 178, "想像：君飨大夫", 9, LG)
    s.t(250, 200, "主=君", 9, LG)
    s.rc(420, 150, 180, 70, BR, "none", 1.2)
    s.t(510, 178, "实况：大夫飨君", 9, BR)
    s.t(510, 200, "主=大夫", 9, BR)
    s.arr(390, 185, 370, 185, BR, 1.0)
    s.t(380, 268, "其飨君，由强且富也", 10, OCH)
    s.t(380, 306, "强而君杀之，义也", 9, LG)
    s.save("lj1141a-xiang-jun")


def f1142a():
    s = S()
    s.t(380, 56, "宫县与轩县", 15, INK)
    s.t(380, 84, "四面与三面：一条边之差", 10, LG)
    s.rc(180, 140, 150, 120, INK, "none", 1.0)
    for x in (180, 330):
        for y in (160, 190, 220):
            s.dot(x, y, 3, INK)
    for y in (140, 260):
        for x in (210, 255, 300):
            s.dot(x, y, 3, INK)
    s.t(255, 292, "宫县 · 天子 · 四面", 9, LG)
    s.rc(470, 140, 150, 120, BR, "none", 1.2)
    for y in (140, 260):
        for x in (500, 545, 590):
            s.dot(x, y, 3, BR)
    for y in (160, 190, 220):
        s.dot(470, y, 3, BR)
    s.t(545, 292, "轩县 · 诸侯 · 三面", 9, BR)
    s.t(380, 316, "诸侯用宫县，即僣", 9, LG)
    s.save("lj1142a-gong-xian")


for fn in (f1133a, f1134a, f1135a, f1136a, f1137a, f1138a, f1139a, f1140a, f1141a, f1142a):
    fn()
print("ok")
