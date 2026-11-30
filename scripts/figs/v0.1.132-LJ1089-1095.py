# -*- coding: utf-8 -*-
# v0.1.132 LJ1089–LJ1095 图二·义理图
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1089b():
    f = Fig("密而有间", "lj1089b-mi-er-you-jian")
    for r in range(4):
        for c in range(11):
            x = 110 + c * 48
            f.dot(x, 150 + r * 44, r=4.0, color=BR)
    for i in range(2, 10, 3):
        f.line(110 + i * 48 - 8, 128, 110 + i * 48 - 8, 320, color=LINE, lw=1.0, dash=[4, 6])
    f.t(380, 340, "万国贡赋，庭实密茂，而国朝之间不自厕杂", size=9, color=BR)
    f.t(380, 108, "密而不挤", size=10, color=LG)
    f.concl("秩序的高级形态，是密而有间")
    return f

def f1090b():
    f = Fig("居安如危", "lj1090b-ju-an-ru-wei")
    f.line(380, 104, 380, 400, color=BR, lw=1.0, dash=[5, 5])
    f.t(230, 118, "君子", size=11)
    f.rect(170, 150, 120, 100)
    f.t(230, 196, "安", size=18)
    f.ring(230, 232, 8, OCH, 1.2)
    f.t(230, 270, "居安如危", size=9, color=OCH)
    f.t(530, 118, "小人", size=11)
    f.rect(470, 150, 120, 100)
    f.t(530, 196, "危", size=18)
    f.line(508, 232, 552, 232, color=INK, lw=1.2)
    f.t(530, 270, "居危如安", size=9, color=LG)
    f.t(380, 314, "危者安其位（郑引《易·系》）", size=9, color=BR)
    f.concl("最顺的时候，最要怕")
    return f

def f1091b():
    f = Fig("持情合危", "lj1091b-chi-qing-he-wei")
    f.line(110, 300, 650, 300, color=INK, lw=1.4)
    f.line(110, 170, 650, 170, color=BR, lw=1.0, dash=[6, 5])
    f.line(110, 380, 650, 380, color=BR, lw=1.0, dash=[6, 5])
    f.t(660, 174, "不丰", size=9, color=OCH, anchor="start")
    f.t(660, 384, "不杀", size=9, color=OCH, anchor="start")
    hs = [56, 76, 96, 116]
    nm = ["士", "大夫", "诸侯", "天子"]
    for i in range(4):
        x = 180 + i * 110
        f.rect(x, 300 - hs[i], 60, hs[i], stroke=INK, lw=1.0)
        f.t(x + 30, 300 - hs[i] + 18, nm[i], size=9, color=LG)
    f.t(380, 130, "不同：位分异数", size=10)
    f.t(380, 344, "情在其中，危有所归", size=9, color=LG)
    f.concl("礼的三个「不」，是三道刹车")
    return f

def f1092b():
    f = Fig("失业则滥", "lj1092b-shi-ye-ze-lan")
    f.rect(90, 200, 150, 70)
    f.t(165, 240, "失其业", size=12)
    f.arr(240, 235, 300, 235, color=OCH, lw=1.1)
    f.rect(300, 200, 150, 70, stroke=OCH, lw=1.2)
    f.t(375, 240, "穷", size=14, color=OCH)
    f.arr(450, 235, 510, 235, color=OCH, lw=1.1)
    f.rect(510, 200, 150, 70, stroke=OCH, lw=1.2)
    f.t(585, 240, "滥", size=14, color=OCH)
    f.t(380, 300, "各居其所安，则恒丰而不敝", size=9, color=BR)
    f.t(380, 326, "顺不顺，看人有没有被耗尽", size=9, color=LG)
    f.concl("滥不是道德败坏，是失业的后果")
    return f

def f1093b():
    f = Fig("五木五火", "lj1093b-wu-huo")
    rows = [("春", "榆柳", "青"), ("夏", "枣杏", "赤"), ("季夏", "桑柘", "黄"),
            ("秋", "柞楢", "白"), ("冬", "槐檀", "黑")]
    for i, (a, b, c) in enumerate(rows):
        y = 120 + i * 52
        f.t(120, y + 6, a, size=10, color=BR, anchor="start")
        f.rect(190, y - 12, 200, 26, stroke=INK, lw=1.0)
        f.t(290, y + 6, b, size=10)
        f.t(420, y + 6, c, size=10, color=LG, anchor="start")
    f.t(600, 176, "四时变国火", size=9, color=LG, anchor="start")
    f.t(600, 200, "以救时疾", size=9, color=LG, anchor="start")
    f.t(300, 400 - 20, "饮水必时，伐木有月", size=9, color=BR)
    f.concl("顺的另一半，是取用有节")
    return f

def f1094b():
    f = Fig("四时之禁", "lj1094b-si-shi-zhi-jin")
    items = [("合男女", "当年", "男三十·女二十"), ("颁爵位", "当德", "稽士任·进退爵禄"),
             ("用民", "不夺农时", "使之以时")]
    for i, (a, b, c) in enumerate(items):
        y = 130 + i * 84
        f.rect(90, y, 130, 56)
        f.t(155, y + 24, a, size=11)
        f.t(155, y + 44, b, size=9, color=OCH)
        f.t(240, y + 32, c, size=9, color=LG, anchor="start")
        f.t(380, 340, "人身上也有节令", size=9, color=BR)
    f.concl("婚要等到年，爵要等到德，役要等到闲")
    return f

def f1095b():
    f = Fig("顺之实", "lj1095b-shun-zhi-shi")
    xs = [130, 330, 530]
    nm = ["天不爱其道", "地不爱其宝", "人不爱其情"]
    for i, x in enumerate(xs):
        f.rect(x - 65, 132, 130, 42)
        f.t(x, 160, nm[i], size=10)
    for x in xs:
        f.arr(x, 176, x, 212, color=LG, lw=0.9)
    f.rect(110, 214, 540, 52, stroke=OCH, lw=1.2)
    f.t(380, 242, "膏露·醴泉·器车·马图·麟凤·龟龙", size=10, color=OCH)
    f.arr(380, 266, 380, 300, color=OCH, lw=1.0)
    f.t(380, 326, "脩礼以达义　体信以达顺", size=10)
    f.concl("瑞应不是奖赏，是诚尽之后自然长出来的")
    return f

for fn in (f1089b, f1090b, f1091b, f1092b, f1093b, f1094b, f1095b):
    fn().save(OUT)
print("ok")
