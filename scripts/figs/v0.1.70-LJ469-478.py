# -*- coding: utf-8 -*-
"""v0.1.70 批图二·义理图（LJ469–LJ478），760×540，纸墨五色，图内不写字。"""
import os, sys, math

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


def f469():
    f = Fig("八事四对", "lj469b-ba-shi-si-dui")
    for i, x in enumerate((80, 230, 380, 530)):
        f.rect(x, 186, 130, 30, BR, P, 1.1)
        f.rect(x, 238, 130, 30, BR, P, 1.1)
        f.line(x + 60, 216, x + 60, 238, LG, 1.0)
    f.line(505, 176, 505, 292, OCH, 1.8)
    f.line(60, 320, 700, 320, LINE, 0.9, "4,4")
    f.concl("节性兴德、防淫同俗、致孝逮不足，三对治民；崇德绌恶一对治官")
    return f.save(OUT)


def f470():
    f = Fig("告、观、移、再观", "lj470b-guan-er-hou-yi")
    ys = [330, 290, 250, 210]
    for i, (x, y) in enumerate(zip((110, 260, 410, 560), ys)):
        f.rect(x, y - 34, 96, 68, BR, P, 1.2)
        f.dot(x + 48, y - 14, 3.2, OCH if i == 2 else LG)
        f.line(x + 20, y + 12, x + 76, y + 12, LG, 1.0)
    for i in range(3):
        f.arr(212 + i * 150, ys[i] - 8, 250 + i * 150, ys[i + 1] - 8, BR, 1.0)
    f.line(60, 372, 700, 372, LINE, 0.9, "4,3")
    f.concl("一步一告，一步一观；三观不变乃移其居，移后又观")
    return f.save(OUT)


def f471():
    f = Fig("左右、郊、遂、远方", "lj471b-si-yi-si-duan")
    f.rect(120, 124, 520, 300, BR, "none", 0.9, "2,5")
    f.rect(186, 160, 388, 228, BR, "none", 0.9, "5,4")
    f.rect(250, 196, 260, 156, BR, "none", 1.0)
    f.rect(310, 226, 140, 96, OCH, "none", 1.4)
    f.xmark(664, 274, 6)
    f.dot(380, 274, 3.2, OCH)
    f.line(60, 452, 700, 452, LINE, 0.9, "4,4")
    f.concl("四移四级：左右乡、近郊、远郊之遂、九州之外；前三移礼不废")
    return f.save(OUT)


def f472():
    f = Fig("选士、俊士、造士", "lj472b-xuan-jun-zao")
    for i in range(3):
        x, h = 150 + i * 150, 74 * (i + 1)
        f.rect(x, 360 - h, 96, h, BR, P, 1.2)
        f.line(x + 16, 360 - h + 22, x + 80, 360 - h + 22, LG, 0.9)
    f.line(96, 360, 96, 300, LG, 1.0)
    f.arr(96, 372, 660, 372, BR, 1.0)
    f.line(120, 330, 128, 330, OCH, 1.6)
    f.line(120, 292, 128, 292, OCH, 1.6)
    f.line(120, 254, 128, 254, OCH, 1.6)
    f.dot(514, 236, 3.4, OCH)
    f.concl("名升为选士，身升为俊士，役免为造士；一级免一役")
    return f.save(OUT)


def f473():
    f = Fig("四术相成", "lj473b-si-shu-xiang-cheng")
    for (x, y) in ((150, 140), (500, 140), (150, 320), (500, 320)):
        f.rect(x, y, 110, 90, BR, P, 1.2)
    for dy in (0, 12, 24):
        f.line(172, 172 + dy, 238, 172 + dy, INK, 1.1)
    f.line(172, 166, 172, 196, BR, 0.9)
    f.line(238, 166, 238, 196, BR, 0.9)
    f.path("M528,190 q22,0 22,-14 q-11,-7 -22,0", BR, P, 1.1)
    f.line(528, 190, 528, 208, INK, 1.0)
    f.line(550, 190, 550, 208, INK, 1.0)
    f.line(518, 208, 560, 208, INK, 1.0)
    for x in (192, 208, 224):
        f.line(x, 342, x, 398, BR, 1.0)
    f.line(186, 364, 230, 364, LG, 0.9)
    f.rect(528, 340, 44, 44, BR, P, 1.1)
    f.line(538, 352, 562, 352, LG, 0.9)
    f.line(538, 366, 562, 366, LG, 0.9)
    f.line(260, 185, 500, 185, LINE, 0.9, "5,4")
    f.line(260, 365, 500, 365, LINE, 0.9, "5,4")
    f.line(380, 230, 380, 320, LINE, 0.9, "5,4")
    f.ring(380, 275, 14, OCH, 1.4)
    f.concl("春乐兼礼，秋礼兼乐，夏诗兼书，冬书兼诗：偏主而不偏废")
    return f.save(OUT)


def f474():
    f = Fig("皆造以齿", "lj474b-jie-zao-yi-chi")
    f.line(250, 128, 250, 350, INK, 1.5)
    f.line(520, 128, 520, 350, INK, 1.5)
    f.line(222, 128, 548, 128, OCH, 1.8)
    for i in range(5):
        f.line(290 + i * 48, 152, 290 + i * 48, 336, LINE, 0.8)
    for x in (306, 330, 354):
        f.dot(x, 296, 3.0, BR)
    for x in (416, 440, 464):
        f.dot(x, 296, 2.2, LG)
    f.line(60, 372, 700, 372, LINE, 0.9, "4,3")
    f.concl("贵贱同入一门，入则以年齿为序，不带尊卑入堂")
    return f.save(OUT)


def f475():
    f = Fig("四重而后屏", "lj475b-si-zhong-er-ping")
    for i in range(4):
        x = 120 + i * 120
        h = 46 * (i + 1)
        f.rect(x, 380 - h, 56, h, OCH if i == 3 else BR, P, 1.2)
    f.xmark(640, 300, 7)
    f.line(60, 400, 700, 400, LINE, 0.9, "4,4")
    f.concl("告王、命公卿入学、王亲视学、三日不举，四重而后屏")
    return f.save(OUT)


def f476():
    f = Fig("三处相验", "lj476b-san-chu-xiang-yan")
    for i, x in enumerate((110, 310, 510)):
        f.rect(x, 200, 120, 100, BR, P, 1.2)
        for k in range(3):
            f.dot(x + 40 + k * 18, 250, 2.6, LG)
    f.rect(680, 224, 44, 52, OCH, P, 1.3)
    for x in (236, 436, 636):
        f.arr(x, 250, x + 68, 250, BR, 1.0)
    f.concl("乐正论之、王受之、司马受之；三处相验而后名可用")
    return f.save(OUT)


def f477():
    f = Fig("论、官、爵、禄", "lj477b-lun-guan-jue-lu")
    for i in range(4):
        x = 110 + i * 150
        f.rect(x, 190, 110, 150, BR, P, 1.2)
        for k in range(i + 1):
            f.line(x + 18, 208 + k * 22, x + 92, 208 + k * 22, OCH if i == 2 else LG, 1.1)
    f.arr(60, 366, 700, 366, BR, 1.0)
    f.line(60, 400, 700, 400, LINE, 0.9, "4,3")
    f.concl("论定而后官之，任官而后爵之，位定而后禄之")
    return f.save(OUT)


def f478():
    f = Fig("退之两格，教之不绝", "lj478b-shi-li-che-jia")
    f.rect(70, 240, 60, 140, BR, P, 1.2)
    f.rect(190, 300, 60, 80, OCH, P, 1.3)
    f.line(84, 260, 116, 260, LG, 0.9)
    f.line(204, 320, 236, 320, LG, 0.9)
    f.line(290, 160, 290, 380, LINE, 0.9, "4,4")
    f.ring(430, 300, 42, INK, 1.4)
    f.ring(430, 300, 12, BR, 1.0)
    for k in range(6):
        a = k * math.pi / 3
        f.line(430 + math.cos(a) * 12, 300 + math.sin(a) * 12,
               430 + math.cos(a) * 42, 300 + math.sin(a) * 42, BR, 0.9)
    f.rect(540, 190, 96, 76, BR, P, 1.1)
    f.line(556, 208, 620, 208, LG, 0.9)
    f.line(556, 226, 620, 226, LG, 0.9)
    f.line(556, 244, 620, 244, LG, 0.9)
    f.concl("废其事者降以士礼，致仕者礼不降；有发则教士以车甲")
    return f.save(OUT)


if __name__ == "__main__":
    for fn in (f469, f470, f471, f472, f473, f474, f475, f476, f477, f478):
        print(fn())
