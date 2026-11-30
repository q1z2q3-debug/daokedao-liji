# -*- coding: utf-8 -*-
"""v0.1.141 批（LJ1173-LJ1182）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "assets", "fig")


def f1173b():
    f = Fig("三代之尚：气、声、臭", "lj1173b-san-shang")
    cols = [("虞", "气", "血·腥·爓", INK), ("殷", "声", "乐三阕", BR), ("周", "臭", "灌鬯·焫萧", OCH)]
    for i, (a, b, c, col) in enumerate(cols):
        x = 150 + i * 190
        f.rect(x, 150, 140, 130, stroke=col, lw=1.1)
        f.t(x + 70, 186, a, 11, col)
        f.t(x + 70, 218, b, 15, col)
        f.t(x + 70, 250, c, 9, LG)
    f.t(380, 132, "皆四时常祭之法，非高下", 9, LG)
    f.line(120, 320, 660, 320, color=LG, lw=0.9)
    f.t(380, 306, "先唤起，再供养", 10, BR)
    f.concl("三条通路，各有其理")
    f.save(OUT)


def f1174b():
    f = Fig("臭味未成，涤荡其声", "lj1174b-san-que")
    f.line(160, 200, 600, 200, color=BR, lw=1.1)
    for i in range(4):
        f.line(160 + i * 146, 190, 160 + i * 146, 210, color=LG, lw=0.9)
    for i in range(3):
        f.t(233 + i * 146, 180, "第%d阕" % (i + 1), 10, INK if i < 2 else OCH)
    f.t(160, 230, "奏", 9, LG, 'start')
    f.t(600, 230, "止", 9, BR, 'end')
    f.t(380, 270, "阕，止也；三遍即止，然后出迎牲", 10, LG)
    f.t(380, 320, "声为阳，号呼告于天地之间", 10, BR)
    f.concl("求神也有收口")
    f.save(OUT)


def f1175b():
    f = Fig("一灌一燎：两程送达", "lj1175b-liang-lu")
    f.line(380, 120, 380, 400, color=LG, lw=1.0, dash="7 5")
    f.rect(320, 200, 120, 44, stroke=INK, lw=1.1)
    f.t(380, 227, "鬯（郁合）", 10, INK)
    f.arr(380, 196, 380, 132, OCH, 1.0)
    f.t(380, 122, "上：墙屋（阳）", 9, OCH)
    f.arr(380, 248, 380, 312, BR, 1.0)
    f.t(380, 334, "下：渊泉（阴）", 9, BR)
    f.t(380, 366, "既灌然后迎牲；既奠然后焫萧", 10, LG)
    f.concl("气味把话送到两头")
    f.save(OUT)


def f1176b():
    f = Fig("两半各求：先后之异", "lj1176b-liang-qiu")
    f.rect(310, 200, 90, 44, stroke=BR, lw=1.2)
    f.t(355, 228, "人", 11, BR)
    f.arr(315, 196, 210, 140, OCH, 1.0)
    f.t(210, 128, "魂气→天（阳）", 9, OCH)
    f.arr(395, 248, 500, 304, BR, 1.0)
    f.t(500, 324, "形魄→地（阴）", 9, BR)
    f.t(380, 366, "殷先阳，周先阴；两面俱求", 10, LG)
    f.concl("先求不等于只求")
    f.save(OUT)


def f1177b():
    f = Fig("四处设祭：空间的补法", "lj1177b-si-mian")
    pos = [("室", "诏祝·升首", 150, 150, OCH), ("堂", "坐尸", 330, 150, INK),
           ("庭", "用牲", 150, 260, INK), ("门", "索祭于祊", 330, 260, INK)]
    for n, d, x, y, col in pos:
        f.rect(x, y, 160, 66, stroke=col, lw=1.1)
        f.t(x + 80, y + 28, n, 11, col)
        f.t(x + 80, y + 50, d, 8, LG)
    f.line(120, 360, 660, 360, color=LG, lw=0.9)
    f.t(380, 348, "一场祭，四处摆", 10, BR)
    f.concl("不知道，就用空间补")
    f.save(OUT)


def f1178b():
    f = Fig("不知神之所在", "lj1178b-yuan-qiu")
    f.t(380, 130, "五个问，推出一次多设", 10, LG)
    qs = ["彼", "此", "室", "堂", "远"]
    for i, q in enumerate(qs):
        f.ring(160 + i * 100, 190, 20, INK if i < 4 else OCH, 1.0)
        f.t(160 + i * 100, 195, q, 10, INK if i < 4 else OCH)
    f.line(120, 250, 660, 250, color=LG, lw=0.9, dash="6 4")
    f.t(380, 282, "尚曰求诸远者与：连这句也不敢断言", 10, BR)
    f.t(380, 340, "「祭如在」是态度，「不知所在」是实情", 10, LG)
    f.concl("承认不知，才是礼")
    f.save(OUT)


def f1179b():
    f = Fig("七名七训：名即义的骨", "lj1179b-gu-jie")
    pairs = [("祊", "倞（索）"), ("肵", "敬"), ("富", "福"), ("首", "直"), ("相", "飨"), ("嘏", "长大"), ("尸", "主")]
    for i, (a, b) in enumerate(pairs):
        y = 132 + i * 28
        f.t(200, y, a, 11, INK, 'end')
        f.line(216, y - 4, 300, y - 4, BR, 0.9)
        f.t(316, y, b, 10, BR, 'start')
    f.t(520, 168, "声训：以音近字释义", 9, LG)
    f.t(520, 196, "每条名字，都藏一条义", 9, LG)
    f.t(520, 240, "旧训「尸＝陈」", 9, LG)
    f.t(520, 262, "注直驳之", 9, OCH)
    f.concl("礼之名，皆有其义")
    f.save(OUT)


def f1180b():
    f = Fig("毛告全，血告幽", "lj1180b-li-wai")
    f.rect(230, 130, 300, 200, stroke=LG, lw=1.1)
    f.t(380, 164, "外：毛｜全", 11, INK)
    f.t(380, 188, "色完具", 9, LG)
    f.line(250, 226, 510, 226, color=LG, lw=0.9, dash="6 4")
    f.t(380, 262, "内：血｜幽", 11, OCH)
    f.t(380, 286, "里美善", 9, LG)
    f.t(150, 190, "纯", 13, BR)
    f.t(150, 212, "中外", 8, LG)
    f.t(150, 226, "皆善", 8, LG)
    f.line(180, 200, 222, 200, BR, 0.9)
    f.t(380, 356, "血为盛气，肺肝心为气主", 10, LG)
    f.concl("里外都过关，才配得上祭")
    f.save(OUT)


def f1181b():
    f = Fig("报阴报阳：同类相还", "lj1181b-yin-yang")
    f.rect(150, 140, 180, 130, stroke=INK, lw=1.1)
    f.t(240, 176, "阴", 12, INK)
    f.t(240, 206, "黍稷加肺", 9, LG)
    f.t(240, 230, "五齐加明水", 9, LG)
    f.t(240, 254, "形魄归地", 9, BR)
    f.rect(430, 140, 180, 130, stroke=OCH, lw=1.1)
    f.t(520, 176, "阳", 12, OCH)
    f.t(520, 206, "膟膋燔燎", 9, LG)
    f.t(520, 230, "升首", 9, LG)
    f.t(520, 254, "魂气归天", 9, BR)
    f.arr(336, 205, 424, 205, BR, 1.0)
    f.t(380, 330, "用什么，报答什么", 10, BR)
    f.concl("祭不只是求，也是还")
    f.save(OUT)


def f1182b():
    f = Fig("明水之名，由人而成", "lj1182b-jie-xin")
    f.ring(180, 200, 30, LG, 1.0)
    f.t(180, 204, "月", 10, LG)
    f.arr(214, 200, 292, 200, BR, 1.0)
    f.rect(300, 172, 90, 56, stroke=INK, lw=1.1)
    f.t(345, 205, "鉴", 10, INK)
    f.arr(396, 200, 470, 200, BR, 1.0)
    f.rect(478, 172, 90, 56, stroke=OCH, lw=1.2)
    f.t(523, 196, "明水", 10, OCH)
    f.t(523, 216, "贵新", 8, OCH)
    f.t(380, 280, "主人之絜，著此水也：物以人成", 10, BR)
    f.t(380, 340, "凡涚，新之也；新之者，敬也", 10, LG)
    f.concl("把「新」排在「贵」前面")
    f.save(OUT)


for fn in (f1173b, f1174b, f1175b, f1176b, f1177b,
           f1178b, f1179b, f1180b, f1181b, f1182b):
    fn()
print("done 10 fig 141")
