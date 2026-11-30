# -*- coding: utf-8 -*-
"""v0.1.138 批（LJ1143-LJ1152）图一·故事图"""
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


def f1143a():
    s = S()
    s.t(380, 56, "存二代", 15, INK)
    s.t(380, 84, "再往前，就学不了", 10, LG)
    for i, (x, lab, c) in enumerate(((200, "前二代", INK), (380, "前三代", LG), (560, "更远", LG))):
        s.rc(x - 70, 170, 140, 70, c, "none", 1.1)
        s.t(x, 196, lab, 10, c)
        s.t(x, 218, "封其后" if i == 0 else ("难法" if i == 1 else ""), 9, c)
    s.arr(270, 205, 300, 205, BR, 0.9)
    s.xmark(560, 205, 9, BR)
    s.t(380, 288, "所尊之贤，不过取二代", 9, BR)
    s.t(380, 312, "礼对传统的取舍：看可不可用", 9, LG)
    s.save("lj1143a-er-dai")


def f1144a():
    s = S()
    s.t(380, 56, "寓公", 15, INK)
    s.t(380, 84, "给了体面，不给世位", 10, LG)
    s.rc(140, 130, 190, 100, LINE, "none", 1.0, "5 4")
    s.t(235, 168, "失地之君", 10, LG)
    s.t(235, 196, "不臣（仍以君待）", 9, LG)
    s.t(500, 168, "其子", 10, BR)
    s.t(500, 196, "不继世", 9, BR)
    s.arr(350, 180, 420, 180, BR, 1.0)
    s.t(385, 168, "止於一身", 9, BR)
    s.t(380, 280, "恩遇是人的，不是家的", 9, BR)
    s.t(380, 308, "《丧服传》：寄公者，失地之君也", 9, LG)
    s.save("lj1144a-yu-gong")


def f1145a():
    s = S()
    s.t(380, 56, "南乡与北面", 15, INK)
    s.t(380, 84, "每一个朝向都是一句话", 10, LG)
    s.ln(380, 130, 380, 300, LINE, 1.0, "4 4")
    s.rc(320, 150, 120, 50, INK, "none", 1.1)
    s.t(380, 180, "君 南乡", 10, INK)
    s.t(470, 180, "答阳", 9, BR, 'start')
    s.rc(320, 240, 120, 50, INK, "none", 1.1)
    s.t(380, 270, "臣 北面", 10, INK)
    s.t(470, 270, "答君", 9, BR, 'start')
    s.t(250, 180, "南", 9, LG, 'end')
    s.t(250, 270, "北", 9, LG, 'end')
    s.t(380, 312, "家臣不稽首：一国不容两君", 9, BR)
    s.save("lj1145a-nan-xiang")


def f1146a():
    s = S()
    s.t(380, 56, "弗亲与不面拜", 15, INK)
    s.t(380, 84, "替你省一次回礼", 10, LG)
    s.rc(150, 160, 120, 70, INK, "none", 1.0)
    s.t(210, 200, "大夫", 10)
    s.rc(490, 160, 120, 70, BR, "none", 1.1)
    s.t(550, 200, "君", 10, BR)
    s.arr(280, 195, 470, 195, BR, 1.0)
    s.t(375, 182, "献（使人）", 9, BR)
    s.ln(470, 214, 300, 214, LINE, 1.0, "5 4")
    s.xmark(390, 214, 6, BR)
    s.t(375, 238, "答礼 · 省", 9, LG)
    s.t(380, 292, "我少一步，君就少一步", 9, BR)
    s.t(380, 316, "谢而不见，也是一种谢", 9, LG)
    s.save("lj1146a-fu-qin")


def f1147a():
    s = S()
    s.t(380, 56, "傩与存神", 15, INK)
    s.t(380, 84, "外面在逐鬼，里面在安神", 10, LG)
    s.rc(300, 140, 200, 150, INK, "none", 1.1)
    s.t(400, 168, "庙", 10)
    s.dot(340, 250, 4, BR)
    s.t(340, 274, "孔子立阼", 9, BR)
    for i in range(5):
        s.dot(90 + i * 40, 180, 3, LG)
        s.dot(90 + i * 40, 240, 3, LG)
    s.t(160, 288, "乡人禓", 9, LG)
    s.arr(240, 210, 292, 210, LG, 0.9)
    s.t(380, 312, "神依人：它需要一个站定的人", 9, BR)
    s.save("lj1147a-xiang-shen")


def f1148a():
    s = S()
    s.t(380, 56, "射与乐", 15, INK)
    s.t(380, 84, "何以听？何以射？", 10, LG)
    s.pg("M 200 150 Q 260 200 200 250", INK, "none", 1.2)
    s.ln(200, 150, 200, 250, LINE, 1.0)
    s.ln(170, 200, 230, 200, INK, 0.9)
    s.t(200, 280, "射", 10, LG)
    for i, x in enumerate((400, 460, 520, 580)):
        s.ring(x, 170 + (i % 2) * 40, 9, BR, 1.0)
        s.dot(x, 170 + (i % 2) * 40, 2, BR)
    s.t(490, 280, "乐节", 10, LG)
    s.arr(250, 200, 380, 195, BR, 0.9)
    s.t(380, 312, "容体合乐，两件难事同时成立", 9, BR)
    s.save("lj1148a-she-yue")


def f1149a():
    s = S()
    s.t(380, 56, "三日成一", 15, INK)
    s.t(380, 84, "两天的鼓，削掉两天", 10, LG)
    for i in range(3):
        x = 190 + i * 130
        s.rc(x, 160, 100, 100, INK if i == 0 else LINE, "none", 1.1)
        s.t(x + 50, 240, "日%d" % (i + 1), 9, INK if i == 0 else LG)
        if i > 0:
            s.xmark(x + 50, 190, 12, BR)
    s.t(240, 290, "存", 9, BR)
    s.t(500, 290, "伐鼓 · 散", 9, BR)
    s.t(380, 316, "斋不是仪式，是不许打断的时间", 9, LG)
    s.save("lj1149a-san-ri")


def f1150a():
    s = S()
    s.t(380, 56, "三处错位", 15, INK)
    s.t(380, 84, "只错一个方向词", 10, LG)
    s.rc(290, 140, 180, 40, INK, "none", 1.0)
    s.t(380, 166, "庙门", 9)
    s.rc(200, 210, 120, 60, INK, "none", 1.0)
    s.t(260, 236, "西室 · 祊", 9, BR)
    s.rc(440, 210, 120, 60, LINE, "none", 1.0)
    s.t(500, 236, "东方 · 误", 9, LG)
    s.xmark(500, 252, 8, BR)
    s.t(380, 300, "神位在西：求神在室，接尸在堂", 9, BR)
    s.save("lj1150a-yi-ze")


def f1151a():
    s = S()
    s.t(380, 56, "社：一间屋子的生死", 15, INK)
    s.t(380, 84, "大社不屋，丧社屋之", 10, LG)
    s.ln(160, 250, 340, 250, INK, 1.1)
    s.ln(180, 250, 180, 200, LINE, 1.0)
    s.ln(320, 250, 320, 200, LINE, 1.0)
    s.ln(180, 200, 320, 200, LINE, 1.0)
    s.dot(250, 240, 4, BR)
    s.ln(200, 168, 220, 120, LINE, 0.8)
    s.ln(300, 168, 280, 120, LINE, 0.8)
    s.t(250, 276, "大社 · 无顶受风雨", 9, BR)
    s.t(250, 106, "霜露风雨", 9, LG)
    s.rc(430, 170, 180, 80, INK, "none", 1.1)
    s.ln(400, 170, 435, 148, INK, 1.0)
    s.ln(605, 170, 640, 148, INK, 1.0)
    s.ln(435, 148, 605, 148, INK, 1.0)
    s.rc(560, 200, 26, 26, BR, "none", 1.0)
    s.t(573, 240, "北牖", 8, BR)
    s.t(520, 276, "丧社 · 屋之", 9, LG)
    s.t(380, 312, "达天地之气 ↔ 绝阳通阴", 9, BR)
    s.save("lj1151a-sha-tu")


def f1152a():
    s = S()
    s.t(380, 56, "田猎即练兵", 15, INK)
    s.t(380, 84, "把利益摆出来，看你守不守令", 10, LG)
    for i in range(3):
        for j in range(2):
            s.dot(200 + i * 60, 170 + j * 40, 4, INK)
    s.t(260, 268, "队：不乱", 9, LG)
    s.dot(520, 200, 4, BR)
    s.t(520, 236, "一兽", 9, BR)
    s.arr(390, 200, 480, 200, BR, 1.0)
    s.t(380, 312, "失伍而获，犹为犯命", 9, BR)
    s.save("lj1152a-chu-huo")


for fn in (f1143a, f1144a, f1145a, f1146a, f1147a, f1148a, f1149a, f1150a, f1151a, f1152a):
    fn()
print("ok")
