# -*- coding: utf-8 -*-
# LJ1116–LJ1125 图二·义理图
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def f1116b():
    f = Fig("顺序而去", "lj1116b-shun-er-zhe")
    rows = (("天子", 480, "十二"), ("公", 360, "九"), ("侯伯", 280, "七"), ("子男", 200, "五"))
    for i, (lab, w, num) in enumerate(rows):
        y = 130 + i * 62
        f.rect(150, y, w, 26, stroke=INK, lw=1.0)
        f.t(140, y + 18, lab, size=9, color=LG, anchor="end")
        f.t(150 + w + 12, y + 18, num, size=9, color=BR, anchor="start")
    f.t(380, 400, "顺犹顺序，讨犹去也：转相降差", size=9, color=BR)
    f.concl("礼数是从一个数往下削出来的")
    return f


def f1117b():
    f = Fig("一以贯之", "lj1117b-su-qing")
    f.rect(150, 150, 420, 34, stroke=INK, lw=1.0)
    f.t(250, 172, "素：殷尚白", size=9, color=INK)
    f.rect(150, 220, 420, 34, stroke=INK, fill=INK, lw=1.0)
    f.t(250, 242, "青：夏尚黑", size=9, color=P)
    f.line(380, 120, 380, 300, color=OCH, lw=1.2)
    f.t(380, 108, "一", size=13, color=OCH)
    f.t(588, 196, "迹异", size=9, color=LG, anchor="start")
    f.t(380, 330, "所尚虽异，礼则相因；一者，俱趋诚也", size=9, color=BR)
    f.concl("改得了颜色，改不了归向")
    return f


def f1118b():
    f = Fig("六尸旅酬", "lj1118b-liu-shi")
    f.dot(380, 250, 7, OCH)
    f.t(380, 282, "后稷：发爵不受旅", size=9, color=OCH)
    import math
    for i in range(6):
        a = math.pi * 2 * i / 6 - math.pi / 2
        x, y = 380 + 130 * math.cos(a), 250 + 110 * math.sin(a)
        f.ring(x, y, 9, BR)
    for i in range(6):
        a1 = math.pi * 2 * i / 6 - math.pi / 2
        a2 = math.pi * 2 * (i + 1) / 6 - math.pi / 2
        x1, y1 = 380 + 130 * math.cos(a1), 250 + 110 * math.sin(a1)
        x2, y2 = 380 + 130 * math.cos(a2), 250 + 110 * math.sin(a2)
        ux, uy = x2 - x1, y2 - y1
        L = (ux * ux + uy * uy) ** 0.5
        ux, uy = ux / L, uy / L
        f.line(x1 + ux * 11, y1 + uy * 11, x2 - ux * 11, y2 - uy * 11, color=LINE, lw=1.0)
    f.t(380, 400, "聚群庙之主於太祖庙，更相次序以酬", size=9, color=BR)
    f.concl("文不是更繁，是更均")
    return f


def f1119b():
    f = Fig("敬之刻度", "lj1119b-si-deng-sheng")
    f.line(620, 120, 620, 360, color=BR, lw=1.2)
    f.t(620, 108, "神愈尊", size=9, color=BR)
    rows = (("郊", "血", 150), ("大飨", "腥", 210), ("三献", "爓", 270), ("一献", "孰", 330))
    for lab, sub, y in rows:
        f.line(150, y, 612, y, color=INK, lw=1.0)
        f.t(140, y + 4, lab, size=9, color=LG, anchor="end")
        f.t(640, y + 4, sub, size=9, color=INK, anchor="start")
    f.t(380, 400, "血最远人情，孰最近人情", size=9, color=BR)
    f.concl("越吃不下的，越是给尊神的")
    return f


def f1120b():
    f = Fig("用与尚", "lj1120b-yong-yu-shang")
    rows = (("醴酒", "玄酒", 150), ("割刀", "鸾刀", 240), ("莞簟", "稿鞂", 330))
    for use, shang, y in rows:
        f.rect(180, y, 360, 24, stroke=LINE, lw=1.0)
        f.t(170, y + 17, use, size=9, color=LG, anchor="end")
        f.rect(180, y - 34, 120, 20, stroke=INK, lw=1.1)
        f.t(180 + 60, y - 20, shang, size=9, color=INK)
        f.t(560, y + 17, "尚", size=9, color=OCH, anchor="start")
    f.t(380, 400, "有可用的在，尚的却是无用的那个", size=9, color=BR)
    f.concl("在的给便利，尚的给来处")
    return f


def f1121b():
    f = Fig("节即准", "lj1121b-wu-zhi-zhi")
    f.line(380, 110, 380, 360, color=OCH, lw=1.2)
    f.t(380, 98, "节：验", size=9, color=OCH)
    pts = ((220, 150), (300, 220), (240, 280), (330, 330))
    for x, y in pts:
        f.dot(x, y, 4, LG)
    f.t(270, 386, "无节：弗之察", size=9, color=BR)
    for i in range(4):
        f.dot(460, 150 + i * 56, 4, INK)
        f.dot(520, 150 + i * 56, 4, INK)
        f.dot(580, 150 + i * 56, 4, INK)
    f.t(520, 386, "有节：察而得之", size=9, color=BR)
    f.concl("礼不是外铄的规矩，是内置的刻度")
    return f


def f1122b():
    f = Fig("因形致义", "lj1122b-yuan-fang")
    f.ring(380, 160, 58, BR, 1.1)
    f.rect(300, 268, 160, 90, stroke=INK, lw=1.2)
    f.arr(300, 240, 250, 190, color=BR, lw=1.0)
    f.arr(460, 240, 510, 190, color=BR, lw=1.0)
    f.t(380, 145, "圆丘", size=10)
    f.t(380, 320, "方泽", size=10)
    f.t(210, 182, "为高", size=9, color=LG)
    f.t(552, 182, "为下", size=9, color=LG)
    f.t(380, 400, "不改地，只择地：因丘陵，因川泽", size=9, color=BR)
    f.concl("礼不另造世界，只借已有的天地")
    return f


def f1123b():
    f = Fig("四级借势", "lj1123b-si-yin")
    f.rect(150, 300, 140, 44, stroke=INK, lw=1.0)
    f.t(220, 328, "地", size=10)
    f.rect(470, 300, 140, 44, stroke=INK, lw=1.0)
    f.t(540, 328, "土", size=10)
    f.rect(150, 160, 140, 44, stroke=INK, lw=1.0)
    f.t(220, 188, "天", size=10)
    f.rect(470, 160, 140, 44, stroke=INK, lw=1.0)
    f.t(540, 188, "山", size=10)
    f.arr(220, 296, 220, 212, color=BR, lw=1.0)
    f.arr(540, 296, 540, 212, color=BR, lw=1.0)
    f.arr(300, 182, 460, 182, color=BR, lw=1.0)
    f.arr(300, 322, 460, 322, color=BR, lw=1.0)
    f.t(220, 152, "因天事天", size=9, color=LG)
    f.t(540, 152, "因山升中", size=9, color=LG)
    f.t(220, 370, "因地事地", size=9, color=LG)
    f.t(540, 370, "因吉土飨帝", size=9, color=LG)
    f.t(380, 405, "尚有德·尊有道·任有能：先得人", size=9, color=BR)
    f.concl("大治不是他干出来的，是结构自己运转")
    return f


def f1124b():
    f = Fig("上下交动", "lj1124b-jiao-dong")
    f.arr(200, 180, 340, 180, color=BR, lw=1.1)
    f.arr(560, 180, 420, 180, color=BR, lw=1.1)
    f.t(380, 160, "礼交动乎上", size=9, color=BR)
    f.line(120, 250, 640, 250, color=LINE, lw=1.0)
    f.arr(200, 320, 340, 320, color=INK, lw=1.1)
    f.arr(560, 320, 420, 320, color=INK, lw=1.1)
    f.t(380, 300, "乐交应乎下", size=9, color=INK)
    f.t(380, 400, "君东妇西，县鼓西应鼓东", size=9, color=LG)
    f.concl("和之至：上下两套，咬在同一拍上")
    return f


def f1125b():
    f = Fig("观器知工", "lj1125b-guan-qi")
    f.rect(160, 150, 70, 70, stroke=INK, lw=1.1)
    f.arr(240, 185, 300, 185, color=BR, lw=1.0)
    f.t(390, 192, "工之巧", size=10, color=BR)
    f.arr(380, 285, 320, 285, color=OCH, lw=1.0)
    f.t(400, 290, "人之知", size=10, color=OCH, anchor="start")
    f.t(380, 350, "器善则工巧，发中则人智", size=9, color=BR)
    f.t(380, 390, "礼乐亦犹是也", size=9, color=LG)
    f.concl("君子慎其所以与人者")
    return f


for fn in (f1116b, f1117b, f1118b, f1119b, f1120b, f1121b, f1122b, f1123b, f1124b, f1125b):
    fn().save(OUT)
print("ok")
