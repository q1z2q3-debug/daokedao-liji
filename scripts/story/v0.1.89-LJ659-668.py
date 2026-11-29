# -*- coding: utf-8 -*-
"""v0.1.89 批（LJ659-LJ668）图一·故事图：站内内联 SVG 760×400"""
import os, sys, math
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

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-family="{FONT}">{s}</text>')

    def body(self, x, top=170, foot=330, arm_l=(-18, 20), arm_r=(20, 16)):
        self.b.append(f'<circle cx="{x}" cy="{top - 10}" r="8" fill="none" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top - 2}" x2="{x}" y2="{top + 46}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x - 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x + 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_l[0]}" y2="{top + arm_l[1]}" stroke="{INK}" stroke-width="1.0"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_r[0]}" y2="{top + arm_r[1]}" stroke="{INK}" stroke-width="1.0"/>')

    def xmark(self, x, y, r=16, c=INK):
        self.ln(x - r, y - r, x + r, y + r, c, 1.2)
        self.ln(x + r, y - r, x - r, y + r, c, 1.2)

    def save(self, key):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' +
               "\n".join(self.b) + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


def f659():
    s = S()
    s.t(380, 62, "国多火灾，寒热不节", 12, INK)
    s.pg("M 200 330 L 200 220 L 300 220 L 300 330", BR, sw=1.3)
    s.pg("M 226 330 L 226 250 L 274 250 L 274 330", LINE, sw=0.9)
    for k in range(3):
        s.pg(f"M {215 + k * 30} 220 Q {222 + k * 30} 190 {215 + k * 30} 165 Q {208 + k * 30} 190 {215 + k * 30} 220", OCH, sw=1.2)
    s.t(250, 356, "火", 10, OCH)
    s.body(520, 180, 330, (-16, 22), (16, 22))
    s.pg("M 480 200 Q 492 214 480 228", LG, sw=1.0)
    s.pg("M 560 200 Q 572 214 560 228", LG, sw=1.0)
    s.t(520, 356, "寒热", 10, BR)
    s.t(380, 384, "病的名字，就是病的原因", 9, LG)
    s.save("lj659a-huo-zai-jian-re")


def f660():
    s = S()
    s.t(380, 62, "日在角，昏牵牛中，旦觜觿中", 12, INK)
    s.pg("M 150 300 Q 380 40 610 300", BR, sw=1.0, dash="4,4")
    s.ring(300, 200, 14, OCH, 1.3)
    for k in range(6):
        a = k * 60
        s.ln(300 + 20 * math.cos(math.radians(a)), 200 + 20 * math.sin(math.radians(a)),
             300 + 26 * math.cos(math.radians(a)), 200 + 26 * math.sin(math.radians(a)), OCH, 0.9)
    s.t(300, 240, "日", 9, OCH)
    s.dot(430, 150, 3.2, INK)
    s.dot(500, 210, 3.2, INK)
    s.dot(180, 240, 3.2, INK)
    s.t(380, 356, "日一处，昏旦各一处，三方相成", 9, BR)
    s.t(380, 384, "一句记三事：天时有三只眼睛", 9, LG)
    s.save("lj660a-ri-zai-jiao")


def f661():
    s = S()
    s.t(380, 62, "南吕者，赞阳秀物", 12, INK)
    for k in range(3):
        s.ln(260 + k * 44, 330, 254 + k * 44, 220, BR, 1.3)
        for j in range(3):
            s.pg(f"M {252 + k * 44} {230 + j * 22} Q {264 + k * 44} {222 + j * 22} {276 + k * 44} {230 + j * 22}", BR, sw=0.8)
    s.t(330, 356, "阳：秀物", 9, BR)
    s.ring(520, 190, 32, OCH, 1.3)
    s.t(520, 194, "阴", 11, OCH)
    s.pg("M 492 216 Q 460 240 430 256", OCH, sw=1.0)
    s.pg("M 438 250 L 428 258 L 438 266", OCH, sw=0.9)
    s.t(520, 356, "任事、佐成", 9, OCH)
    s.t(380, 384, "阴不是阳的敌人，是阳的助手", 9, LG)
    s.save("lj661a-nan-lv-zan-yang")


def f662():
    s = S()
    s.t(380, 62, "鸿雁来，玄鸟归", 12, INK)
    for k in range(3):
        x = 180 + k * 46
        s.pg(f"M {x} {150 + k * 8} L {x + 14} {138 + k * 8} L {x + 28} {150 + k * 8}", BR, sw=1.2)
    s.t(200, 108, "来", 10, BR)
    s.pg("M 170 200 L 320 200", BR, sw=1.0)
    s.pg("M 312 194 L 322 200 L 312 206", BR, sw=0.9)
    s.pg("M 520 150 L 540 168 L 520 186", BR, sw=1.0)
    s.pg("M 500 160 Q 540 158 560 176", BR, sw=1.0)
    s.pg("M 500 176 Q 540 180 560 196", BR, sw=1.0)
    s.t(545, 130, "归", 10, OCH)
    s.pg("M 600 200 L 470 200", OCH, sw=1.0)
    s.pg("M 478 194 L 468 200 L 478 206", OCH, sw=0.9)
    s.t(380, 356, "一个秋天：客来，主去", 9, BR)
    s.t(380, 384, "鸟随阴阳，不以中国为居", 9, LG)
    s.save("lj662a-yan-lai-yan-gui")


def f663():
    s = S()
    s.t(380, 62, "天子居总章大庙", 12, INK)
    s.pg("M 200 330 L 200 200 L 270 200 L 270 330", BR, sw=1.3)
    s.pg("M 320 330 L 320 160 L 440 160 L 440 330", OCH, sw=1.5)
    s.pg("M 490 330 L 490 200 L 560 200 L 560 330", BR, sw=1.3)
    s.t(235, 356, "左个", 9, BR)
    s.t(380, 356, "大庙", 10, OCH)
    s.t(525, 356, "右个", 9, BR)
    s.t(380, 132, "当大室", 9, BR)
    s.ln(320, 176, 440, 176, LINE, 1.0, "4,4")
    s.t(380, 384, "中月居中：中这件事，也要有位子", 9, LG)
    s.save("lj663a-zhong-yue-ju-zhong")


def f664():
    s = S()
    s.t(380, 62, "养衰老，授几杖，行縻粥饮食", 12, INK)
    s.body(250, 160, 330, (-14, 24), (18, 8))
    s.ln(236, 200, 262, 200, LG, 1.0)
    s.pg("M 300 330 L 300 250 L 360 250 L 360 330", BR, sw=1.2)
    s.ln(300, 262, 360, 262, BR, 0.9)
    s.t(330, 356, "几", 9, BR)
    s.ln(400, 330, 418, 180, OCH, 1.3)
    s.t(410, 356, "杖", 9, OCH)
    s.pg("M 486 306 Q 486 280 520 280 Q 554 280 554 306", BR, sw=1.2)
    s.t(520, 328, "粥", 9, BR)
    s.t(380, 384, "不是尊，不是敬，是补", 9, LG)
    s.save("lj664a-shou-ji-zhang")


def f665():
    s = S()
    s.t(380, 62, "画衣而绣裳", 12, INK)
    s.rc(300, 150, 160, 90, BR, sw=1.3)
    for k in range(4):
        s.ring(320 + k * 34, 176, 5, OCH, 0.9)
    s.t(380, 212, "画：轻，法天", 9, INK)
    s.rc(300, 240, 160, 70, BR, sw=1.3)
    for k in range(4):
        s.ln(320 + k * 34, 258, 336 + k * 34, 292, LG, 1.0)
        s.ln(336 + k * 34, 258, 320 + k * 34, 292, LG, 1.0)
    s.t(380, 328, "", 9)
    s.t(380, 356, "绣：重，法地", 9, BR)
    s.t(380, 384, "衣裳的上下，就是天地的上下", 9, LG)
    s.save("lj665a-hua-yi-xiu-shang")


def f666():
    s = S()
    s.t(380, 62, "斩杀必当", 12, INK)
    s.ln(200, 190, 560, 190, BR, 1.3)
    s.ln(380, 150, 380, 190, LG, 1.0)
    s.dot(380, 148, 2.6, BR)
    for x in (200, 560):
        s.ln(x, 190, x, 240, LG, 0.9)
        s.pg(f"M {x - 34} 240 Q {x} 268 {x + 34} 240", BR, sw=1.2)
    s.t(200, 290, "罪", 10, BR)
    s.t(560, 290, "刑", 10, BR)
    s.ln(200, 320, 560, 320, LINE, 1.0, "4,4")
    s.t(380, 356, "刑与罪两两相抵，不多一分", 9, BR)
    s.t(380, 384, "严不是重刑，是必当", 9, LG)
    s.save("lj666a-sha-zhi-bi-dang")


def f667():
    s = S()
    s.t(380, 62, "循行牺牲，皆中度", 12, INK)
    s.rc(150, 140, 120, 70, BR, sw=1.1)
    s.t(210, 182, "全具", 10, INK)
    s.rc(300, 140, 120, 70, BR, sw=1.1)
    s.t(360, 182, "物色", 10, INK)
    s.rc(450, 140, 120, 70, BR, sw=1.1)
    s.t(510, 182, "比类", 10, OCH)
    s.pg("M 150 300 L 570 300", OCH, sw=1.3)
    for k in range(3):
        s.ln(210 + k * 150, 212, 210 + k * 150, 300, LINE, 1.0, "4,4")
    s.t(380, 356, "视、案、瞻、察、比、量、视", 9, BR)
    s.t(380, 384, "好还要对：品质之外还有适配", 9, LG)
    s.save("lj667a-qi-dong-qi-wu")


def f668():
    s = S()
    s.t(380, 62, "天子乃难，以达秋气", 12, INK)
    for k in range(3):
        x = 170 + k * 78
        s.pg(f"M {x} 330 L {x} 200 Q {x + 30} 176 {x + 60} 200 L {x + 60} 330", BR, sw=1.2)
    s.t(215, 356, "九门", 9, BR)
    s.ring(470, 226, 26, OCH, 1.3)
    s.t(470, 230, "陈", 10, OCH)
    s.pg("M 496 214 Q 545 198 600 210", BR, sw=1.1)
    s.pg("M 592 202 L 602 210 L 592 218", BR, sw=1.0)
    s.t(556, 186, "发", 10, BR)
    s.t(380, 384, "秋气新至，旧气未去，故发之", 9, LG)
    s.save("lj668a-nan-yang-qi")


for fn in (f659, f660, f661, f662, f663, f664, f665, f666, f667, f668):
    fn()
print("story ok")
