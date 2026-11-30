# -*- coding: utf-8 -*-
"""v0.1.119 批（LJ959-LJ968）图一·故事图"""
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


def f959a():
    s = S()
    s.t(380, 56, "一举事，而众皆知其德之备", 12, INK)
    s.t(380, 84, "看一件，足以知一人", 9, BR)
    s.ln(140, 210, 480, 210, BR, 2.0)
    s.t(150, 194, "本：虑之以大", 9, BR, 'start')
    s.t(470, 194, "末：终之以仁", 9, BR, 'end')
    for i in range(4):
        s.dot(220 + i * 60, 210, 3.6, INK)
    s.t(310, 240, "中间：爱以敬，行以礼", 9, LG)
    s.body(580, 170, 300)
    s.t(630, 168, "众", 9, BR)
    s.t(580, 306, "皆知其德", 8, BR)
    s.arr(500, 210, 540, 230, LINE, 0.9)
    s.t(380, 348, "一件做到位，德就露出来了", 9, BR)
    s.t(380, 374, "不宣讲，只办事；人看了，自己下结论", 9, LG)
    s.save("lj959a-yi-ju-shi")


def f960a():
    s = S()
    s.t(380, 56, "举大事必慎其终始", 12, INK)
    s.t(380, 84, "头慎，尾也慎", 9, BR)
    s.ln(120, 220, 640, 220, INK, 1.4)
    s.rc(100, 196, 46, 46, BR, sw=1.4)
    s.rc(614, 196, 46, 46, BR, sw=1.4)
    s.t(123, 186, "始", 10, BR)
    s.t(637, 186, "终", 10, BR)
    s.t(123, 262, "虑以大", 9, LG)
    s.t(637, 262, "终以仁", 9, LG)
    for i in range(5):
        s.dot(230 + i * 80, 220, 3.0, LINE)
    s.t(380, 300, "中段最易松，故始末加意", 9, OCH)
    s.t(380, 348, "起手低了，后面补不上来", 9, BR)
    s.t(380, 374, "收尾收好，事情才长出去", 9, LG)
    s.save("lj960a-ju-da-shi")


def f961a():
    s = S()
    s.t(380, 56, "《兑命》：念终始典于学", 12, INK)
    s.t(380, 84, "学，礼义之府", 9, BR)
    s.rc(180, 120, 400, 190, INK, sw=1.2)
    s.t(380, 144, "学", 12, INK)
    for i in range(3):
        s.ln(220, 176 + i * 46, 560, 176 + i * 46, LINE, 0.8)
    for i in range(4):
        s.rc(236 + i * 96, 186, 56, 26, BR, sw=0.9)
        s.t(264 + i * 96, 205, ("礼", "义", "乐", "诗")[i], 9, BR)
    s.t(380, 296, "要用的，都从这里取", 9, LG)
    s.t(380, 348, "不是把终始记在学里，是常在学里念着", 9, BR)
    s.t(380, 374, "人不是天生会行礼，行礼的东西得有个地方存着", 9, LG)
    s.save("lj961a-dui-ming")


def f962a():
    s = S()
    s.t(380, 56, "朝夕至于大寝之门外", 12, INK)
    s.t(380, 84, "《世子之记》：礼亡而记存", 9, BR)
    s.rc(430, 130, 180, 190, LINE, sw=1.0)
    s.t(520, 152, "大寝", 9, LG)
    s.ln(430, 190, 610, 190, LINE, 0.8)
    s.t(520, 220, "君", 10, INK)
    s.body(520, 240, 316)
    s.body(300, 160, 300)
    s.t(300, 142, "世子", 9, BR)
    s.arr(330, 250, 420, 250, BR, 1.0)
    s.t(375, 236, "问", 9, BR)
    s.t(380, 348, "朝一次，夕一次，日中又一次（文王过常）", 9, BR)
    s.t(380, 374, "孝的计量单位，是「今天」", 9, LG)
    s.save("lj962a-zhao-xi-zhi-men")


def f963a():
    s = S()
    s.t(380, 56, "内竖曰「今日安」，世子乃有喜色", 12, INK)
    s.t(380, 84, "喜在色，不在笑", 9, BR)
    s.ring(260, 210, 52, INK, 1.2)
    s.t(260, 216, "世子", 10)
    s.t(260, 292, "面上一松", 9, BR)
    s.body(560, 160, 300)
    s.t(560, 142, "内竖", 9, BR)
    s.arr(500, 210, 320, 210, OCH, 1.1)
    s.t(410, 196, "今日安", 10, OCH)
    s.t(380, 348, "话一落，色就变：真的东西在来不及掩饰处", 9, BR)
    s.t(380, 374, "好消息要说得短，才像真的", 9, LG)
    s.save("lj963a-jin-ri-an-xi-se")


def f964a():
    s = S()
    s.t(380, 56, "色忧不满容", 12, INK)
    s.t(380, 84, "忧先从神气走，再走到脸上", 9, BR)
    s.ring(260, 190, 52, INK, 1.2)
    s.pg("M216 232 Q260 250 304 232", OCH, sw=1.0)
    s.t(260, 196, "世子", 10)
    s.t(260, 292, "神气暗，面也塌", 9, BR)
    s.body(560, 160, 300)
    s.t(560, 142, "内竖", 9, BR)
    s.arr(500, 190, 320, 190, OCH, 1.1)
    s.t(410, 176, "有不安节", 10, OCH)
    s.t(380, 348, "注：此尚是「忧浅」，未到文王行不正履", 9, BR)
    s.t(380, 374, "看一个人，先看他为小事怎么变脸", 9, LG)
    s.save("lj964a-se-you-bu-man-rong")


def f965a():
    s = S()
    s.t(380, 56, "内竖言「复初」，然后亦复初", 12, INK)
    s.t(380, 84, "上头松了，下头才松", 9, BR)
    s.ln(110, 200, 650, 200, INK, 1.6)
    s.dot(170, 200, 6, BR)
    s.dot(590, 200, 6, BR)
    s.t(170, 178, "君·不安", 9, BR)
    s.t(590, 178, "君·复初", 9, BR)
    s.ln(110, 264, 650, 264, BR, 1.6)
    s.dot(300, 264, 6, OCH)
    s.dot(650, 264, 6, OCH)
    s.t(330, 292, "世子：跟到那一刻才复", 9, OCH, 'start')
    s.arr(600, 210, 630, 254, LINE, 0.9)
    s.t(380, 348, "有牵挂的人，作息不由自己定", 9, BR)
    s.t(380, 374, "「亦」这个字，是孝的语法", 9, LG)
    s.save("lj965a-fu-chu")


def f966a():
    s = S()
    s.t(380, 56, "食上视寒暖，食下问所膳", 12, INK)
    s.t(380, 84, "共膳之事，日日在场", 9, BR)
    s.ln(120, 250, 430, 250, INK, 1.4)
    s.ln(140, 250, 140, 290, INK, 0.8)
    s.ln(410, 250, 410, 290, INK, 0.8)
    for i in range(2):
        s.pg(f"M180 {250} L180 {224} Q180 214 192 214 L206 214 Q218 214 218 224 L218 250", LINE, sw=0.9)
        s.pg(f"M250 {250} L250 {228} Q250 218 260 218 L272 218 Q284 218 284 228 L284 250", LINE, sw=0.9)
    s.t(196, 202, "寒暖", 8, BR)
    s.body(500, 160, 300)
    s.t(500, 142, "世子", 9, BR)
    s.arr(462, 232, 430, 244, BR, 0.9)
    s.t(560, 232, "视→问→命→退", 9, OCH, 'start')
    s.t(380, 348, "所视不是味道，是冷热", 9, BR)
    s.t(380, 374, "能重复的才叫真，偶一为之只是感动", 9, LG)
    s.save("lj966a-shi-shang-shi-xia")


def f967a():
    s = S()
    s.t(380, 56, "亲齐玄而养，亲尝药", 12, INK)
    s.t(380, 84, "病中之事，别人替不了", 9, BR)
    s.body(260, 150, 300)
    s.t(260, 132, "世子·玄冠玄端", 9, BR)
    s.pg("M340 244 Q380 232 420 244 Q420 276 380 288 Q340 276 340 244", OCH, sw=1.2)
    s.t(380, 244, "药", 11, OCH)
    s.t(380, 312, "亲尝：试毒", 9, BR)
    s.body(560, 170, 300)
    s.t(560, 152, "君", 9, BR)
    s.arr(320, 232, 360, 226, BR, 0.9)
    s.t(380, 348, "一个「亲」字，差在「自己做」与「替人做」", 9, BR)
    s.t(380, 374, "有些爱，是用身体作担保的", 9, LG)
    s.save("lj967a-qin-qi-xuan")


def f968a():
    s = S()
    s.t(380, 56, "尝馔善则能食，寡则不能饱", 12, INK)
    s.t(380, 84, "两只碗，连在一起", 9, BR)
    s.pg("M150 250 Q190 236 230 250 Q230 288 190 300 Q150 288 150 250", BR, sw=1.2)
    s.t(190, 264, "君", 10, BR)
    s.t(190, 322, "多则同多，少则同少", 8, LG)
    s.pg("M470 250 Q510 236 550 250 Q550 288 510 300 Q470 288 470 250", OCH, sw=1.2)
    s.t(510, 264, "世子", 10, OCH)
    s.ln(240, 268, 460, 268, LINE, 1.0, "6 4")
    s.t(380, 248, "同", 10, LG)
    s.t(380, 348, "真正的牵挂，会改掉一个人的胃口", 9, BR)
    s.t(380, 374, "陪伴没有中途退出这一说", 9, LG)
    s.save("lj968a-chang-zhuan-tong-shi")


for fn in (f959a, f960a, f961a, f962a, f963a, f964a, f965a, f966a, f967a, f968a):
    fn()
print("story done")
