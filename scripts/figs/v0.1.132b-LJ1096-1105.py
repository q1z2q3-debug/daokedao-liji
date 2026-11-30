# -*- coding: utf-8 -*-
# LJ1096–LJ1105 图二·义理图
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1096b():
    f = Fig("筠与心", "lj1096b-yun-xin")
    f.line(110, 200, 650, 200, color=LINE, lw=1.0)
    f.t(190, 150, "竹箭有筠", size=11)
    for i in range(3):
        f.rect(140 + i * 34, 210, 26, 96, stroke=INK, lw=1.0)
    f.t(190, 330, "外柔：与物相谐", size=9, color=LG)
    f.line(420, 120, 420, 380, color=BR, lw=1.4)
    f.t(560, 150, "松柏有心", size=11)
    for i in range(4):
        f.line(420, 160 + i * 54, 470, 142 + i * 54, color=BR, lw=1.0)
        f.line(420, 160 + i * 54, 370, 142 + i * 54, color=BR, lw=1.0)
    f.t(560, 330, "内贞：与人无怨", size=9, color=LG)
    f.t(380, 372, "贯四时而不改柯易叶", size=9, color=BR)
    f.concl("能去不能增，是刑不是礼")
    return f

def f1097b():
    f = Fig("四重校验", "lj1097b-si-he")
    f.rect(250, 120, 260, 130, stroke=INK, lw=1.2)
    f.t(380, 190, "礼", size=20)
    f.t(380, 108, "合天时", size=10, color=BR)
    f.t(380, 272, "设地财", size=10, color=BR)
    f.t(120, 190, "合人心", size=10, color=BR)
    f.t(640, 190, "顺鬼神", size=10, color=BR)
    f.arr(380, 112, 380, 120, color=BR, lw=0.9)
    f.arr(380, 264, 380, 250, color=BR, lw=0.9)
    f.arr(248, 190, 200, 190, color=BR, lw=0.9)
    f.arr(512, 190, 560, 190, color=BR, lw=0.9)
    f.t(380, 300, "天时有生·地理有宜·人官有能·物曲有利", size=9, color=LG)
    f.t(380, 340, "忠信而不义理，礼不行；义理而不忠信，礼不立", size=9, color=BR)
    f.concl("不合时、不本地，礼就不行")
    return f

def f1098b():
    f = Fig("称之定义", "lj1098b-cheng-zhi-ding-yi")
    for i, (a, w) in enumerate((("天子", 60), ("诸侯", 110), ("大夫", 160), ("士", 210))):
        y = 150 + i * 52
        f.rect(600 - w, y, w, 30, stroke=INK, lw=1.0)
        f.t(590, y + 20, a, size=9, color=LG, anchor="end")
    f.t(380, 400, "", size=9, color=BR)
    f.t(380, 400, "礼数随份而增减，各得其足", size=9, color=LG)
    f.t(200, 118, "小而不缺", size=10, color=BR)
    f.t(560, 118, "大而不溢", size=10, color=BR)
    f.concl("称不是量少，是刚好")
    return f

def f1099b():
    f = Fig("宝与瑞", "lj1099b-bao-rui")
    f.rect(110, 150, 220, 150, stroke=INK, lw=1.1)
    f.t(220, 190, "宝：龟", size=12)
    f.t(220, 216, "自己守，问吉凶", size=9, color=LG)
    f.t(220, 262, "保土之重", size=9, color=BR)
    f.rect(430, 150, 220, 150, stroke=OCH, lw=1.2)
    f.t(540, 190, "瑞：圭", size=12, color=OCH)
    f.t(540, 216, "上给，证明所受封", size=9, color=LG)
    f.t(540, 262, "受命之信", size=9, color=BR)
    f.t(380, 340, "家不宝龟、不藏圭、不台门", size=9, color=BR)
    f.t(380, 366, "名器不可私有化", size=9, color=LG)
    f.concl("有守土之责，才配问国之吉凶")
    return f

def f1100b():
    f = Fig("多为贵", "lj1100b-duo-wei-gui")
    rows = [("天子", 7), ("诸侯", 5), ("大夫", 3), ("士", 1)]
    for i, (a, n) in enumerate(rows):
        y = 130 + i * 30
        f.t(112, y + 14, a, size=9, color=LG, anchor="start")
        f.rect(150, y, n * 60, 20, stroke=INK, lw=1.0)
        f.t(150 + n * 60 + 12, y + 14, str(n), size=9, color=BR)
    for i, n in enumerate((6, 8, 12, 26)):
        y = 280 + i * 26
        f.t(112, y + 13, "豆", size=9, color=LG, anchor="start")
        f.rect(150, y, n * 16, 18, stroke=BR, lw=1.0)
        f.t(150 + n * 16 + 12, y + 13, str(n), size=9, color=BR)
    f.t(380, 396, "礼数的加法，加的是承受力", size=9, color=BR)
    f.concl("多不是奢侈，是把尊翻译成数")
    return f

def f1101b():
    f = Fig("质与独", "lj1101b-zhi-yu-du")
    for i, a in enumerate(("无介", "特牲", "一就", "单席")):
        f.rect(90 + i * 150, 140, 120, 60, stroke=INK, lw=1.0)
        f.t(150 + i * 150, 176, a, size=11)
    f.t(380, 226, "质：去掉装饰", size=9, color=LG)
    f.rect(280, 250, 200, 56, stroke=OCH, lw=1.2)
    f.t(380, 286, "圭璋特", size=12, color=OCH)
    f.t(380, 330, "独：不必配物而能通", size=9, color=LG)
    f.t(380, 366, "琥璜不能独，故须附爵", size=9, color=BR)
    f.concl("礼在最高处，只剩一样东西")
    return f

def f1102b():
    f = Fig("器量与位", "lj1102b-qi-liang-yu-wei")
    hs = [30, 44, 58, 72]
    nm = ["爵", "角", "觯", "散"]
    for i in range(4):
        x = 200 + i * 100
        f.rect(x, 300 - hs[i], 50, hs[i], stroke=INK, lw=1.0)
        f.t(x + 25, 300 - hs[i] - 10, nm[i], size=9, color=LG)
    f.line(150, 300, 620, 300, color=INK, lw=1.4)
    f.t(380, 340, "一升至五升：器愈大，人愈卑", size=9, color=BR)
    f.t(380, 372, "宗庙里，器量与人位成反比", size=9, color=LG)
    f.concl("离敬最近处，一切从简")
    return f

def f1103b():
    f = Fig("高下", "lj1103b-gao-xia")
    f.path("M240 210 L280 160 L480 160 L520 210 Z", stroke=INK, lw=1.2)
    f.t(380, 192, "坛（迎神向上）", size=10)
    f.rect(200, 240, 360, 70, stroke=BR, lw=1.1)
    f.t(380, 282, "埽地（正祭向下）", size=10, color=BR)
    f.arr(380, 230, 380, 244, color=BR, lw=0.9)
    f.t(380, 336, "天子诸侯废禁，大夫士棜禁", size=9, color=LG)
    f.t(380, 366, "位越高，承托越少", size=9, color=BR)
    f.concl("能减，才是懂礼")
    return f

def f1104b():
    f = Fig("文与素", "lj1104b-wen-su")
    f.t(200, 130, "文", size=15)
    f.rect(140, 170, 180, 16, stroke=INK, lw=1.0)
    for i in range(9):
        x = 148 + i * 22
        f.line(x, 170, x, 214, color=BR, lw=0.9)
        f.dot(x, 216, 2.0, BR)
    f.t(200, 300, "龙衮·十二旒", size=9, color=LG)
    f.t(560, 130, "素", size=15)
    f.rect(480, 160, 160, 60, stroke=INK, lw=1.0)
    f.t(560, 196, "大圭不琢", size=9)
    f.t(560, 300, "大羹不和·素车蒲席", size=9, color=LG)
    f.line(400, 120, 400, 320, color=LINE, lw=1.0)
    f.t(380, 356, "不同·不丰·不杀：三条禁令，一个称字", size=9, color=BR)
    f.concl("礼不同、不丰、不杀，此之谓称")
    return f

def f1105b():
    f = Fig("乐其发", "lj1105b-le-qi-fa")
    f.ring(380, 300, 14, INK, 1.2)
    for r in (46, 78, 110):
        f.path("M%d 300 A%d %d 0 0 1 %d 300" % (380 - r, r, r, 380 + r), stroke=LG, lw=0.9)
    f.t(380, 146, "德发扬，诩万物", size=10, color=BR)
    f.t(380, 340, "用心于外：起自朝廷，广及四海", size=9, color=LG)
    f.t(380, 372, "乐其发，不乐其有", size=9, color=OCH)
    f.concl("多，是工作量的诚实反映")
    return f

for fn in (f1096b, f1097b, f1098b, f1099b, f1100b, f1101b, f1102b, f1103b, f1104b, f1105b):
    fn().save(OUT)
print("ok")
