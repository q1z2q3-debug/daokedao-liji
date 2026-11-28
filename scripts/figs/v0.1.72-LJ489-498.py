# -*- coding: utf-8 -*-
"""v0.1.72 批（LJ489–LJ498）图二·义理图"""
import os, sys

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


def f489():
    f = Fig("三乱一杀", "lj489b-san-luan-yi-sha")
    f.t(96, 128, "析言破律", 10, INK, 'start')
    f.rect(200, 116, 190, 18)
    f.t(96, 184, "乱名改作", 10, INK, 'start')
    f.rect(200, 172, 240, 18)
    f.t(96, 240, "执左道", 10, INK, 'start')
    f.rect(200, 228, 290, 18)
    f.arr(495, 125, 545, 170)
    f.arr(495, 181, 545, 181)
    f.arr(495, 237, 545, 192)
    f.rect(548, 150, 84, 72, OCH, lw=1.3)
    f.line(590, 168, 590, 204, OCH, 1.8)
    f.t(590, 240, "三路同归", 9, LG)
    f.concl("乱法者，刑先及之")
    f.save(OUT)


def f490():
    f = Fig("四物两路", "lj490b-si-wu-liang-lu")
    f.rect(110, 112, 250, 170)
    f.rect(400, 112, 250, 170)
    f.line(380, 112, 380, 282, LINE, 0.9, "4,4")
    f.t(235, 134, "乱耳目", 11, INK)
    f.t(525, 134, "乱手眼", 11, INK)
    for i, y in enumerate((176, 226)):
        for r in (10, 16, 22):
            f.path(f"M {150 + r} {y} a {r} {r} 0 0 1 0 0", BR)
        f.ring(150, y, 22, BR, 0.9)
        f.rect(240, y - 8, 52, 16)
        f.line(240, y, 292, y, LINE, 0.9)
    f.ring(470, 190, 26, BR, 1.1)
    for k in range(8):
        import math
        a = math.radians(k * 45)
        f.line(470 + 26 * math.cos(a), 190 + 26 * math.sin(a),
               470 + 36 * math.cos(a), 190 + 36 * math.sin(a), BR, 0.9)
    f.ring(470, 190, 6, OCH)
    f.rect(520, 226, 68, 40)
    f.line(520, 246, 588, 246, LINE, 0.9)
    f.line(536, 240, 536, 260, OCH, 1.2)
    f.concl("乱耳目者不守常，乱手眼者不信常")
    f.save(OUT)


def f491():
    f = Fig("才与诚", "lj491b-cai-sheng-cheng-jian")
    labels = ["行伪而坚", "言伪而辩", "学非而博", "顺非而泽"]
    for i, (s, w) in enumerate(zip(labels, (160, 220, 280, 340))):
        y = 130 + i * 52
        f.t(96, y + 12, s, 10, INK, 'start')
        f.rect(210, y, w, 16)
    f.line(580, 116, 580, 356, OCH, 1.6)
    f.t(592, 122, "无诚", 9, OCH, 'start')
    f.arr(520, 246, 570, 246)
    f.concl("才愈足，愈可畏")
    f.save(OUT)


def f492():
    f = Fig("三假一众", "lj492b-san-jia-yi-zhong")
    for x, s in ((170, "鬼神"), (330, "时日"), (490, "卜筮")):
        f.t(x, 120, s, 10, LG)
        f.rect(x - 28, 130, 56, 34)
    f.path("M 200 168 Q 240 250 330 276", BR, lw=1.2)
    f.path("M 330 168 Q 330 230 348 268", BR, lw=1.2)
    f.path("M 460 168 Q 420 250 348 276", BR, lw=1.2)
    for x, y in ((330, 300), (350, 286), (368, 306), (386, 288), (404, 306)):
        f.dot(x, y, 3.2)
    f.ring(368, 300, 38, OCH, 1.1)
    f.concl("不可验者，最可为权")
    f.save(OUT)


def f493():
    f = Fig("听与不听", "lj493b-chang-ting-si-duan")
    f.t(210, 110, "常刑", 11, INK)
    for i, (y, s) in enumerate(((130, "三刺"), (184, "三宥"), (238, "参听"))):
        f.rect(150, y, 120, 26)
        f.t(210, y + 17, s, 9, LG)
    f.arr(210, 278, 210, 330)
    f.line(120, 330, 300, 330, BR, 1.1)
    f.t(210, 352, "成", 10, BR)
    f.t(560, 110, "四诛", 11, INK)
    for x in (470, 530, 590, 650):
        f.rect(x - 22, 124, 44, 30)
        f.rect(x - 22, 300, 44, 26)
        f.arr(x, 160, x, 196)
    f.rect(452, 200, 216, 26, LG, dash="4,4")
    f.t(560, 218, "听席虚置", 9, LG)
    f.concl("常刑以听成，四诛以不听成")
    f.save(OUT)


def f494():
    f = Fig("禁在必行", "lj494b-jin-wei-zai-bi")
    f.line(120, 210, 640, 210, OCH, 1.6)
    f.t(650, 214, "禁", 10, OCH, 'start')
    for x in (180, 230, 280, 330, 380, 430, 480):
        f.dot(x, 236, 4)
    f.dot(570, 236, 4)
    f.xmark(570, 236, 8, OCH)
    f.line(120, 300, 640, 300, LINE, 0.9)
    f.t(380, 268, "齐者同立于线内", 9, LG)
    f.concl("禁之威在必行，不在严惩")
    f.save(OUT)


def f495():
    f = Fig("尊物不入市", "lj495b-zun-wu-bu-ru-shi")
    for i, x in enumerate((130, 210, 290, 370, 450)):
        f.rect(x - 26, 190, 52, 34)
        if i == 0:
            f.rect(x - 12, 200, 24, 18, BR, lw=0.9)
        elif i == 1:
            f.path(f"M {x-14} 214 L {x} 198 L {x+14} 214", BR)
        elif i == 2:
            f.path(f"M {x-14} 202 Q {x} 232 {x+14} 202", BR)
        elif i == 3:
            f.line(x - 14, 210, x + 14, 210, BR, 0.9)
            f.dot(x - 8, 218, 2, BR); f.dot(x + 8, 218, 2, BR)
        else:
            f.line(x - 12, 202, x + 12, 218, BR, 1.0)
            f.line(x + 12, 202, x - 12, 218, BR, 1.0)
    f.line(500, 170, 500, 300, BR, 1.2)
    f.line(580, 170, 580, 300, BR, 1.2)
    f.line(490, 170, 590, 170, BR, 1.2)
    f.line(496, 260, 504, 260, OCH, 1.4)
    f.t(540, 288, "市", 10, LG)
    f.concl("名位所寄之物，不入市")
    f.save(OUT)


def f496():
    f = Fig("度先于易", "lj496b-du-xian-yu-yi")
    f.line(120, 170, 620, 170, OCH, 1.5)
    for k in range(11):
        x = 120 + k * 50
        f.line(x, 164, x, 180, BR, 0.9)
    f.t(620, 146, "度", 10, OCH, 'end')
    f.ring(220, 250, 20)
    f.rect(300, 232, 54, 36)
    f.path("M 400 238 Q 424 280 448 238", BR)
    f.rect(500, 232, 92, 36)
    f.line(514, 246, 578, 246, LINE, 0.9)
    f.xmark(546, 286, 7, OCH)
    f.t(400, 320, "不合度者不入市", 9, LG)
    f.concl("标准先于交易")
    f.save(OUT)


def f497():
    f = Fig("示即是教", "lj497b-shi-ji-shi-jiao")
    f.rect(300, 130, 150, 190)
    for i in range(1, 3):
        f.line(300 + i * 50, 130, 300 + i * 50, 320, LINE, 0.9)
        f.line(300, 130 + i * 63, 450, 130 + i * 63, LINE, 0.9)
    for x, y in ((490, 170), (516, 200), (490, 230)):
        f.dot(x, y, 4, BR)
    f.path("M 480 270 L 530 270 Q 542 300 516 306 Q 492 310 480 288 Z", BR)
    f.arr(292, 200, 206, 200, OCH, 1.3)
    for y in (170, 230, 290):
        f.dot(150, y, 3)
    f.t(150, 320, "众", 9, LG)
    f.concl("市上所见，即民所慕")
    f.save(OUT)


def f498():
    f = Fig("未成不入市", "lj498b-wei-cheng-bu-ru-shi")
    for i, (s, w) in enumerate(zip(("五谷", "木", "禽鱼"), (300, 260, 340))):
        y = 130 + i * 72
        f.t(96, y + 12, s, 10, INK, 'start')
        f.line(210, y + 8, 210 + w, y + 8, BR, 1.2)
        f.line(210 + w - 60, y, 210 + w - 60, y + 16, OCH, 1.3)
        f.line(210 + w - 56, y + 8, 210 + w - 4, y + 8, LG, 1.0, "3,3")
    f.rect(590, 120, 70, 200, BR, lw=1.1)
    f.t(625, 336, "市", 9, LG)
    f.line(596, 214, 654, 214, LG, 0.9)
    f.concl("物未成，不入市")
    f.save(OUT)


for fn in (f489, f490, f491, f492, f493, f494, f495, f496, f497, f498):
    fn()
print("built 10 yili svg")
