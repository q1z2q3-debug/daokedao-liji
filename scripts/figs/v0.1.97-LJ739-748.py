# -*- coding: utf-8 -*-
"""v0.1.97 批（LJ739-LJ748）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


def f739b():
    f = Fig("天闭其房，人掩其身", "lj739b-yan-qi-shen")
    f.line(120, 330, 660, 330, color=LINE, lw=1.0)
    f.rect(150, 200, 130, 130, stroke=INK, lw=1.0)
    f.line(140, 200, 290, 200, color=BR, lw=1.2)
    f.t(215, 340, "天·房", 9, LG)
    f.rect(470, 200, 50, 130, stroke=INK, lw=1.0)
    f.path("M 452 206 Q 432 265 452 324", stroke=OCH, lw=1.2)
    f.t(495, 340, "人·身", 9, LG)
    f.line(300, 150, 450, 150, color=LINE, lw=0.9, dash="5 4")
    f.t(375, 142, "相拟", 9, LG)
    f.t(36, 390, "天地闭其房，君子掩其身：人以身拟天。", 10, LG, "start")
    f.concl("天在最深处，人把身子藏起来")
    f.save(OUT)


def f740b():
    f = Fig("礼在极处不做主，只等", "lj740b-li-bu-zuo-zhu")
    f.arr(180, 148, 352, 148, BR, 1.0)
    f.arr(560, 148, 388, 148, BR, 1.0)
    f.t(200, 132, "阴", 9, LG)
    f.t(540, 132, "阳", 9, LG)
    f.gap(352, 148, 388, 148, 10)
    f.t(370, 174, "争", 9, OCH)
    f.line(160, 250, 620, 250, color=LINE, lw=1.0)
    f.line(300, 300, 460, 300, color=INK, lw=1.2)
    f.t(380, 318, "待", 10, INK)
    f.t(380, 342, "不动", 9, LG)
    f.t(36, 390, "气在争，人不可替它决：待，是一主动的被动。", 10, LG, "start")
    f.concl("礼在极处不做主，只等")
    f.save(OUT)


def f741b():
    f = Fig("香是阳气最先露出的样子", "lj741b-xiang-wei-yang")
    f.line(120, 300, 660, 300, color=BR, lw=1.0)
    for x in (320, 420, 520):
        f.line(x, 300, x, 258, color=INK, lw=1.1)
        f.line(x, 276, x - 12, 262, color=INK, lw=0.9)
        f.line(x, 286, x + 12, 272, color=INK, lw=0.9)
        f.dot(x, 254, 3.0, OCH)
        f.path(f"M {x-8} 240 Q {x} 228 {x+8} 240", stroke=LINE, lw=1.0, dash="3 3")
    f.t(420, 320, "草出", 9, LG)
    f.t(36, 350, "冬至一阳生，先出来的不是花，是香。", 10, LG, "start")
    f.concl("香是阳气之验，不是审美")
    f.save(OUT)


def f742b():
    f = Fig("气不可见，水动可见", "lj742b-shui-dong-ke-jian")
    f.line(120, 236, 660, 236, color=LINE, lw=1.0, dash="6 5")
    f.path("M 300 200 Q 380 160 460 200", stroke=LINE, lw=1.2, dash="4 4")
    f.t(380, 146, "气：无迹", 9, LG)
    f.line(160, 330, 620, 330, color=BR, lw=1.1)
    f.t(380, 320, "水", 10, LG)
    f.arr(380, 322, 380, 266, OCH, 1.2)
    f.t(400, 292, "润上行", 9, OCH, "start")
    f.t(36, 390, "水本就下，此时被提了一提：这是全篇最好的一个可见证据。", 10, LG, "start")
    f.concl("气不可见，水动可见")
    f.save(OUT)


def f743b():
    f = Fig("同一棵树，冬至砍下最坚", "lj743b-jian-cheng-zhi-shi")
    f.rect(200, 150, 56, 180, stroke=LINE, lw=0.9)
    f.rect(480, 150, 56, 180, stroke=OCH, lw=1.2)
    for i in range(3):
        f.line(212 + i * 16, 168, 212 + i * 16, 312, color=LINE, lw=1.4, dash="5 6")
        f.line(492 + i * 16, 168, 492 + i * 16, 312, color=INK, lw=1.4)
    f.t(228, 356, "春伐·疏松", 9, LG)
    f.t(508, 356, "冬伐·坚实", 9, OCH)
    f.t(36, 396, "成不是做完，是到了最结实的那一刻。", 10, LG, "start")
    f.concl("取物取其极，不取其早")
    f.save(OUT)


def f744b():
    f = Fig("天地休息，人也该减几样", "lj744b-tian-di-xiu-ren-jian")
    f.rect(120, 140, 520, 20, stroke=INK, lw=1.0)
    f.t(380, 155, "天地闭藏，万物休", 10, INK)
    for i in range(8):
        f.dot(160 + i * 54, 250, 4.2, INK)
    for i in (5, 6, 7):
        f.xmark(160 + i * 54, 250, 9, OCH)
    f.t(380, 292, "官与器：权所建作者，可罢可去", 9, LG)
    f.t(36, 350, "不是缺钱才减，是到了该减的时候才减。", 10, LG, "start")
    f.concl("减也要有时辰")
    f.save(OUT)


def f745b():
    f = Fig("人不能替天闭，只能助天闭", "lj745b-zhu-tian-bi")
    f.line(280, 120, 280, 400, color=INK, lw=2.0)
    f.t(256, 110, "天·闭藏", 9, LG, "end")
    f.line(400, 300, 400, 400, color=BR, lw=1.6)
    f.t(400, 414, "人·助", 9, BR)
    f.arr(396, 350, 292, 350, OCH, 1.1)
    f.t(420, 236, "助不是代", 9, LG, "start")
    f.t(36, 132, "礼的姿态有三：乘、避、助。此为其三。", 10, LG, "start")
    f.concl("人只能助天，不能替天")
    f.save(OUT)


def f746b():
    f = Fig("冬天的雷，是阳没有藏住", "lj746b-dong-lei-yang-xie")
    f.rect(260, 210, 190, 120, stroke=INK, lw=1.0)
    f.arr(355, 322, 355, 150, OCH, 1.3)
    f.t(300, 352, "藏室", 9, LG)
    f.path("M 520 170 L 544 208 L 528 212 L 556 250", stroke=INK, lw=1.4)
    f.t(556, 272, "雷", 10, INK)
    f.t(560, 156, "阳泄", 9, OCH)
    f.t(36, 396, "该藏的气跑出来了，就是雷：雷不是天怒，是气错。", 10, LG, "start")
    f.concl("冬天的雷，是阳没有藏住")
    f.save(OUT)


def f747b():
    f = Fig("天上有瓜瓠四星，地上有瓜瓠", "lj747b-tian-shang-you-gua")
    f.line(120, 236, 660, 236, color=LINE, lw=1.0, dash="6 5")
    pts = [(300, 150), (356, 150), (300, 196), (356, 196)]
    for i, (x, y) in enumerate(pts):
        f.dot(x, y, 3.2, INK)
        if i + 1 < len(pts) and i % 2 == 0:
            f.line(x, y, pts[i + 1][0], pts[i + 1][1], color=BR, lw=0.9)
    f.line(300, 196, 300, 150, color=BR, lw=0.9)
    f.line(356, 196, 356, 150, color=BR, lw=0.9, dash="4 4")
    f.t(328, 122, "瓜瓠四星（危东）", 9, LG)
    f.ring(328, 320, 22, INK, 1.1)
    f.t(328, 366, "地上瓜瓠", 9, LG)
    f.t(36, 396, "不是比喻，是同一批星：天人同形，落实在名单上。", 10, LG, "start")
    f.concl("星与物，同一张名单")
    f.save(OUT)


def f748b():
    f = Fig("该睡的都醒了，水就干了", "lj748b-gai-shui-de-xing")
    f.line(140, 210, 620, 210, color=BR, lw=1.1)
    for x in (300, 380, 460):
        f.dot(x, 190, 3.2, INK)
        f.line(x, 232, x, 190, color=OCH, lw=1.1)
    f.t(380, 168, "当蛰者出", 9, OCH)
    for i, w in enumerate((320, 210, 110)):
        f.line(380 - w / 2, 296 + i * 34, 380 + w / 2, 296 + i * 34, color=INK, lw=1.2)
    f.t(560, 330, "水泉咸竭", 9, LG, "start")
    f.t(36, 396, "顺时水动（润上行），逆时水竭：顺逆之别，全在一个「时」字。", 10, LG, "start")
    f.concl("该睡的都醒了，水就干了")
    f.save(OUT)


for fn in (f739b, f740b, f741b, f742b, f743b, f744b, f745b, f746b, f747b, f748b):
    fn()
print("fig done 10")
