# -*- coding: utf-8 -*-
"""v0.1.117 批（LJ939-LJ948）图一·故事图"""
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


def f939a():
    s = S()
    s.t(380, 56, "刑于隐者", 12, INK)
    s.t(380, 84, "同姓行于甸师，异姓行于市", 9, BR)
    s.rc(90, 120, 260, 170, LINE, sw=1.0)
    s.t(220, 140, "市", 10, LG)
    for i in range(8):
        s.dot(120 + i * 28, 190, 3.0, LG)
    s.dot(220, 246, 4.0, INK)
    s.xmark(220, 246, 8, OCH)
    s.t(220, 276, "众目之下", 9, LG)
    s.rc(410, 120, 260, 170, BR, sw=1.1)
    s.t(540, 140, "甸师隐僻", 10, BR)
    s.ln(430, 176, 650, 176, LINE, 1.0)
    s.ln(430, 216, 650, 216, LINE, 1.0)
    s.body(540, 236, 290)
    s.xmark(600, 258, 7, OCH)
    s.t(540, 306, "不与国人虑兄弟", 9, BR)
    s.arr(360, 205, 400, 205, BR, 1.0)
    s.t(380, 190, "移其地", 8, BR)
    s.t(380, 348, "刑不废，只换一处行", 9, BR)
    s.t(380, 374, "殿外行刑，是不让议论替人定罪", 9, LG)
    s.save("lj939a-xing-yu-yin")


def f940a():
    s = S()
    s.t(380, 56, "弗吊·弗为服·哭于异姓之庙", 12, INK)
    s.t(380, 84, "三样都退，还留一声哭", 9, BR)
    s.rc(80, 130, 180, 120, LINE, sw=1.0)
    s.t(170, 154, "往吊其家", 9, LG)
    s.xmark(170, 200, 9, OCH)
    s.rc(290, 130, 180, 120, LINE, sw=1.0)
    s.t(380, 154, "为其服丧", 9, LG)
    s.pg("M340 195 L380 175 L420 195 L420 235 L340 235 Z", LINE, sw=1.0)
    s.xmark(380, 205, 9, OCH)
    s.rc(500, 130, 180, 120, BR, sw=1.1)
    s.t(590, 154, "异姓之庙", 9, BR)
    s.body(590, 190, 250)
    s.t(590, 268, "哭在此处", 8, BR)
    s.t(380, 348, "公法远其身，私恩不断其哭", 9, BR)
    s.t(380, 374, "忝的是祖名，远的是位置", 9, LG)
    s.save("lj940a-fu-diao-fu-fu")


def f941a():
    s = S()
    s.t(380, 56, "素服·居外·不听乐", 12, INK)
    s.t(380, 84, "公服已除，私丧未已", 9, BR)
    s.rc(90, 130, 200, 160, LINE, sw=1.0)
    s.t(190, 154, "内寝", 9, LG)
    s.t(190, 200, "不入", 9, LG)
    s.rc(400, 120, 200, 180, BR, sw=1.1)
    s.t(500, 144, "外寝", 9, BR)
    s.body(500, 190, 290)
    s.t(500, 306, "君素服", 8, BR)
    s.arr(280, 200, 380, 200, BR, 1.0)
    s.t(330, 186, "居外", 8, BR)
    s.t(190, 300, "常处", 8, LG)
    for i in range(3):
        s.ring(630, 190 + i * 30, 5, LG)
    s.ln(622, 176, 638, 200, LG, 0.8)
    s.xmark(630, 268, 7, OCH)
    s.t(630, 292, "不听乐", 8, LG)
    s.t(380, 348, "骨肉之亲，犯刑戮而无断绝之理", 9, BR)
    s.t(380, 374, "最深的哀，常常是「不做什么」", 9, LG)
    s.save("lj941a-su-fu-ju-wai")


def f942a():
    s = S()
    s.t(380, 56, "公族无宫刑·不翦其类", 12, INK)
    s.t(380, 84, "一枝可剪，一根不断", 9, BR)
    s.ln(380, 300, 380, 150, INK, 2.2)
    for i, (x, y) in enumerate(((330, 176), (300, 210), (316, 246), (430, 176), (460, 212), (444, 250))):
        c = OCH if i == 2 else INK
        s.ln(380, 260 if i < 3 else 268, x, y, c, 1.1)
        if i == 2:
            s.t(286, 262, "翦", 9, OCH)
    s.t(380, 320, "干在，类不绝", 9, BR)
    s.t(150, 200, "宫刑则断其嗣", 9, LG, 'start')
    s.arr(300, 200, 372, 200, LINE, 0.9)
    s.t(380, 348, "髡去其发，刑仍在，类尚存", 9, BR)
    s.t(380, 374, "罪止一人，不及一族之种", 9, LG)
    s.save("lj942a-bu-jian-qi-lei")


def f943a():
    s = S()
    s.t(380, 56, "大昕鼓征，所以警众", 12, INK)
    s.t(380, 84, "天将明，鼓先响", 9, BR)
    s.ring(200, 210, 22, BR, 1.4)
    s.ring(200, 210, 12, BR, 1.0)
    for i in range(3):
        s.pg(f"M245 {200 + i * 12} Q275 {190 + i * 22} 300 {205 + i * 8}", LG, sw=0.9)
        s.pg(f"M245 {220 - i * 12} Q275 {230 - i * 22} 300 {215 - i * 8}", LG, sw=0.9)
    s.t(200, 256, "击鼓", 9, BR)
    for i in range(6):
        s.dot(380 + i * 42, 250, 3.4, INK)
        s.ln(380 + i * 42, 250, 380 + i * 42, 214, INK, 0.9)
        s.dot(380 + i * 42, 210, 2.6, INK)
    s.t(505, 280, "学士闻鼓而起", 9, LG)
    s.t(380, 348, "礼的第一个动作，是把人叫起来", 9, BR)
    s.t(380, 374, "众先至，天子后至", 9, LG)
    s.save("lj943a-da-xin-gu-zheng")


def f944a():
    s = S()
    s.t(380, 56, "众至，然后天子至", 12, INK)
    s.t(380, 84, "先到的不是最尊的那个", 9, BR)
    for i in range(9):
        s.dot(140 + i * 30, 200, 3.6, INK)
        s.ln(140 + i * 30, 200, 140 + i * 30, 176, INK, 0.8)
    s.t(260, 226, "学士先集", 9, LG)
    s.rc(480, 150, 170, 130, BR, sw=1.1)
    s.body(565, 180, 280)
    s.t(565, 142, "天子", 9, BR)
    s.arr(420, 210, 470, 210, BR, 1.0)
    s.t(445, 196, "后至", 8, BR)
    s.t(380, 296, "乃命有司行事，举常礼祭先师先圣", 9, LG)
    s.t(380, 348, "大人物到场，章程不改一字", 9, BR)
    s.t(380, 374, "谁的事谁办，尊者只观礼", 9, LG)
    s.save("lj944a-zong-zhi-tian-zi-zhi")


def f945a():
    s = S()
    s.t(380, 56, "有司卒事反命", 12, INK)
    s.t(380, 84, "办完了，要回来讲一句", 9, BR)
    s.rc(120, 140, 150, 120, LINE, sw=1.0)
    s.t(195, 164, "有司", 9, LG)
    s.body(195, 190, 258)
    s.arr(280, 200, 430, 200, BR, 1.1)
    s.t(355, 186, "反命", 9, BR)
    s.rc(440, 140, 160, 140, INK, sw=1.1)
    s.t(520, 164, "天子", 9, INK)
    s.body(520, 200, 278)
    s.t(520, 306, "祭毕乃入", 8, BR)
    s.t(380, 348, "再小的礼，也要一句回话", 9, BR)
    s.t(380, 374, "明日乃之东序：礼肯分两天办", 9, LG)
    s.save("lj945a-zu-shi-fan-ming")


def f946a():
    s = S()
    s.t(380, 56, "始之养也", 12, INK)
    s.t(380, 84, "今日视学，明日养老", 9, BR)
    s.rc(70, 140, 180, 130, LINE, sw=1.0)
    s.t(160, 164, "虞庠·视学", 9, LG)
    s.t(160, 210, "释奠已毕", 9, LG)
    s.rc(480, 140, 190, 130, BR, sw=1.1)
    s.t(575, 164, "东序·养老", 9, BR)
    s.t(575, 210, "始立学之养", 9, BR)
    s.body(448, 180, 300)
    s.arr(400, 148, 468, 148, BR, 1.0)
    s.t(370, 136, "之：往", 9, BR)
    s.t(380, 348, "凡大合乐，必遂养老", 9, BR)
    s.t(380, 374, "聚与安，是同一场礼的两段", 9, LG)
    s.save("lj946a-shi-zhi-yang")


def f947a():
    s = S()
    s.t(380, 56, "适东序，释奠于先老", 12, INK)
    s.t(380, 84, "先敬已不在的老", 9, BR)
    s.rc(120, 130, 170, 150, LINE, sw=1.0, dash="6 4")
    s.t(205, 154, "先老之位", 9, LG)
    for i in range(3):
        s.ln(150 + i * 50, 200, 150 + i * 50, 240, LINE, 1.0)
    s.t(205, 264, "先世之老", 8, LG)
    s.body(430, 160, 290)
    s.t(430, 140, "天子亲奠", 9, BR)
    s.rc(500, 230, 120, 40, OCH, sw=1.1)
    s.t(560, 255, "醴馔", 9, OCH)
    s.arr(450, 210, 496, 236, OCH, 1.0)
    s.t(380, 348, "先师之祭，有司摄；先老之奠，天子亲", 9, BR)
    s.t(380, 374, "谁发起，谁落地", 9, LG)
    s.save("lj947a-shi-dong-xu")


def f948a():
    s = S()
    s.t(380, 56, "设三老五更群老之席位", 12, INK)
    s.t(380, 84, "三老一位，五更一位，群老无数", 9, BR)
    s.rc(140, 140, 120, 90, BR, sw=1.2)
    s.t(200, 166, "三老", 10, BR)
    s.t(200, 192, "宾", 9, LG)
    s.rc(320, 140, 120, 90, OCH, sw=1.1)
    s.t(380, 166, "五更", 10, OCH)
    s.t(380, 192, "介", 9, LG)
    s.rc(500, 140, 180, 90, LINE, sw=1.0)
    s.t(590, 166, "群老", 10, LG)
    s.t(590, 192, "众宾", 9, LG)
    s.ln(120, 258, 660, 258, INK, 1.2)
    s.body(390, 288, 320)
    s.t(306, 300, "天子下位", 8, BR)
    s.t(380, 348, "尊老不靠口号，靠把位置摆出来", 9, BR)
    s.t(380, 374, "年老·更事·致仕：三样缺一不可", 9, LG)
    s.save("lj948a-san-lao-wu-geng")


for fn in (f939a, f940a, f941a, f942a, f943a, f944a, f945a, f946a, f947a, f948a):
    fn()
print("story done")
