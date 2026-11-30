# -*- coding: utf-8 -*-
"""v0.1.142 批（LJ1183-LJ1190）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "assets", "fig")


def f1183b():
    f = Fig("敬之三级：服、服之甚、服之尽", "lj1183b-san-fu")
    rows = [("再拜", "服", 1), ("稽首", "服之甚", 2), ("肉袒", "服之尽", 3), ("亲割", "敬之至", 3)]
    for i, (a, b, n) in enumerate(rows):
        y = 140 + i * 40
        f.t(200, y, a, 10, INK, 'end')
        for j in range(n):
            f.rect(222 + j * 30, y - 12, 24, 16, stroke=OCH if i >= 2 else INK, lw=0.9)
        f.t(348, y, b, 10, OCH if i >= 2 else INK, 'start')
    f.t(380, 320, "去饰，才交得出自己", 10, BR)
    f.concl("敬有刻度，不是表态")
    f.save(OUT)


def f1184b():
    f = Fig("称谓随所祭而变", "lj1184b-guo-jia")
    f.rect(300, 130, 160, 60, stroke=BR, lw=1.1)
    f.t(380, 166, "祭者", 10, BR)
    pairs = [("祢", "孝子", 210), ("祖", "孝孙", 250), ("曾祖以上", "曾孙某", 290)]
    for i, (a, b, y) in enumerate(pairs):
        f.t(160, y, a, 10, LG, 'end')
        f.arr(190, y - 4, 316 + i * 32, 196, LG, 0.8)
        f.t(500, y, b, 10, INK, 'start')
    f.t(380, 340, "国家之辞：诸侯曰国，卿大夫曰家", 10, LG)
    f.concl("名不是自谦，是定位")
    f.save(OUT)


def f1185b():
    f = Fig("两种礼法：往来与奉事", "lj1185b-zhi-jing")
    f.rect(140, 140, 200, 120, stroke=INK, lw=1.1)
    f.t(240, 172, "宾主", 11, INK)
    f.t(240, 200, "相告以揖让", 9, LG)
    f.t(240, 232, "有往来", 9, LG)
    f.rect(420, 140, 200, 120, stroke=OCH, lw=1.1)
    f.t(520, 172, "祭祀", 11, OCH)
    f.t(520, 200, "自致其敬", 9, LG)
    f.t(520, 232, "无与让", 9, OCH)
    f.t(380, 300, "仪可代办，敬不可", 10, BR)
    f.concl("礼的两套语法")
    f.save(OUT)


def f1186b():
    f = Fig("四种荐法，一个把握", "lj1186b-zi-jin")
    for i, lab in enumerate(("腥", "肆", "爓", "腍")):
        x = 150 + i * 110
        f.rect(x, 150, 80, 50, stroke=INK if i < 3 else OCH, lw=1.0)
        f.t(x + 40, 181, lab, 11, INK if i < 3 else OCH)
    f.line(120, 230, 660, 230, color=LG, lw=0.9, dash="6 4")
    f.t(380, 262, "不知神之所飨", 10, LG)
    f.t(380, 300, "主人自尽其敬而已矣", 11, BR)
    f.concl("守住自己能尽的那一份")
    f.save(OUT)


def f1187b():
    f = Fig("尸之立坐与安", "lj1187b-shen-xiang")
    f.rect(230, 150, 70, 90, stroke=INK, lw=1.1)
    f.t(265, 200, "立", 12, INK)
    f.rect(420, 190, 70, 50, stroke=OCH, lw=1.1)
    f.t(455, 220, "坐", 12, OCH)
    f.arr(304, 195, 412, 214, BR, 1.0)
    f.t(265, 262, "无事", 8, LG)
    f.t(455, 262, "有事", 8, LG)
    f.t(380, 320, "尸，神象也；祝，将命也", 10, BR)
    f.concl("安，也要由一拜授予")
    f.save(OUT)


def f1188b():
    f = Fig("以清制浊：三等配伍", "lj1188b-san-shai")
    rows = [("醴齐", "明酌＋茅"), ("盎齐", "清酒"), ("秬鬯", "盎齐")]
    for i, (a, b) in enumerate(rows):
        y = 140 + i * 56
        f.t(200, y, a, 10, INK, 'end')
        f.arr(220, y - 4, 340, y - 4, BR, 0.9)
        f.t(356, y, b, 10, OCH, 'start')
    f.t(380, 320, "越尊，越用清者滤之", 10, BR)
    f.concl("洁净靠减法")
    f.save(OUT)


def f1189b():
    f = Fig("祈、报、由辟", "lj1189b-san-shi")
    for i, (a, b) in enumerate([("祈", "福祥・永贞"), ("报", "获福而报"), ("由辟", "弭灾・远罪")]):
        x = 130 + i * 190
        f.rect(x, 150, 150, 120, stroke=INK if i == 0 else (BR if i == 1 else OCH), lw=1.1)
        f.t(x + 75, 190, a, 13, INK if i == 0 else (BR if i == 1 else OCH))
        f.t(x + 75, 222, b, 9, LG)
    f.t(380, 316, "求、还、除：人的三种处境", 10, BR)
    f.concl("祭的一半，是还")
    f.save(OUT)


def f1190b():
    f = Fig("三日之斋，见其所祭", "lj1190b-san-ri")
    f.rect(320, 140, 120, 60, stroke=INK, lw=1.2)
    f.t(380, 168, "玄服", 11, INK)
    f.t(380, 190, "阴色", 8, LG)
    f.arr(380, 206, 380, 250, BR, 1.0)
    f.t(380, 272, "三日致齐", 10, BR)
    for i, w in enumerate(("居处", "笑语", "志意", "所乐")):
        f.t(230 + i * 100, 316, w, 9, LG)
    f.t(380, 356, "思之既极，则如见其人", 10, OCH)
    f.concl("必见其所祭者")
    f.save(OUT)


for fn in (f1183b, f1184b, f1185b, f1186b,
           f1187b, f1188b, f1189b, f1190b):
    fn()
print("done 8 fig 142")
