# -*- coding: utf-8 -*-
"""v0.1.74 批（LJ509–LJ518）图二·义理图：手写 SVG 760×540"""
import os, sys

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


# 509 四者异名，共食一饩：一赭带垂四牌
def f509():
    f = Fig("四者一饩", "lj509b-si-que-yi-jiao")
    f.rect(110, 138, 510, 22, stroke=OCH, fill=P, lw=1.2)
    f.t(380, 154, "常饩", 11, INK)
    for x in (165, 310, 455, 600):
        f.line(x, 160, x, 200, BR, 0.9)
        f.rect(x - 36, 200, 72, 108, stroke=BR, fill=P)
    for x, s in ((165, "孤"), (310, "独"), (455, "矜"), (600, "寡")):
        f.t(x, 250, s, 13, INK)
    for x, s in ((165, "少无父"), (310, "老无子"), (455, "老无妻"), (600, "老无夫")):
        f.t(x, 292, s, 9, LG)
    f.concl("四者异名，同一饩：名以别之，饩以同之")
    f.save(OUT)


# 510 不问所缺，问其所能：同一起点，五条长短各异
def f510():
    f = Fig("问其所能", "lj510b-wen-neng-bu-wen-que")
    f.line(110, 130, 110, 400, OCH, 1.2)
    rows = (("瘖", 430, "书"), ("聋", 380, "屦"), ("跛", 310, "绳"), ("躃", 250, "管"), ("侏儒", 180, "尺"))
    for i, (lab, ln, neng) in enumerate(rows):
        y = 148 + i * 56
        f.t(96, y + 15, lab, 10, LG, 'end')
        f.rect(110, y, ln, 20, stroke=BR, fill=P)
        f.t(110 + ln + 12, y + 15, neng, 10, INK, 'start')
    f.t(380, 418, "缺在左名，能在其长", 10, LG)
    f.concl("不问其所缺，问其所能：一器授之，则人自食")
    f.save(OUT)


# 511 分而不隔：两道赭线分三途，线上无墙
def f511():
    f = Fig("分而不隔", "lj511b-fen-er-bu-ge")
    for x in (330, 510):
        f.line(x, 108, x, 386, OCH, 1.3, "7,5")
    for x in (250, 590):
        for y in (150, 210, 270):
            f.dot(x, y, 4.2, BR)
    f.rect(368, 214, 64, 32, stroke=BR, fill=P)
    f.ring(384, 258, 9, BR)
    f.ring(416, 258, 9, BR)
    f.t(230, 356, "妇人", 10, LG)
    f.t(400, 356, "车", 10, LG)
    f.t(576, 356, "男子", 10, LG)
    f.t(380, 122, "道中三丈", 10, LG)
    f.concl("分者有界，界上无墙：别其行，不隔其人")
    f.save(OUT)


# 512 以年定序：同一起点，后距可数
def f512():
    f = Fig("以年定序", "lj512b-yi-nian-ding-xu")
    rows = (("父之齿", 270, "随行·让一辈"), ("兄之齿", 242, "雁行·差半辈"), ("朋友", 220, "并肩·不越"))
    for i, (lab, end, note) in enumerate(rows):
        y = 168 + i * 92
        f.t(176, y + 4, lab, 11, INK, 'end')
        f.dot(190, y, 4.5, INK)
        f.dot(end, y, 4.5, INK)
        if i < 2:
            f.line(190, y, end, y, (OCH if i == 0 else BR), 1.2)
        f.t(end + 14, y + 4, note, 9, LG, 'start')
    f.t(380, 404, "同一段路，所让者以年", 10, LG)
    f.concl("敬不待识，唯年是从：让的是年，不是人")
    f.save(OUT)


# 513 按力不按均：轻则并，重则分
def f513():
    f = Fig("按力不按均", "lj513b-an-li-bu-an-jun")
    f.line(380, 108, 380, 420, LINE, 1.0)
    # 左：两小并一大
    f.rect(146, 150, 56, 52, stroke=BR, fill=P)
    f.rect(214, 150, 56, 52, stroke=BR, fill=P)
    f.arr(208, 214, 208, 258, OCH, 1.0)
    f.rect(146, 270, 124, 52, stroke=BR, fill=P)
    f.t(208, 356, "轻则并：予少者一人", 10, LG)
    # 右：一大分两小，重轻不等
    f.rect(466, 150, 124, 52, stroke=BR, fill=P)
    f.arr(528, 214, 528, 258, OCH, 1.0)
    f.rect(466, 270, 82, 52, stroke=BR, fill=P)
    f.rect(560, 270, 42, 52, stroke=BR, fill=P)
    f.t(466, 336, "重与少", 9, LG, 'start')
    f.t(602, 336, "轻与老", 9, LG, 'end')
    f.t(568, 356, "重则分：重与少，轻与老", 10, LG)
    f.concl("均者分之半，礼者分之称：平均不等于公道")
    f.save(OUT)


# 514 补其所缺：君子补其行，庶人补其食
def f514():
    f = Fig("补其所缺", "lj514b-bu-qi-suo-que")
    f.line(380, 108, 380, 420, LINE, 1.0)
    f.rect(150, 150, 84, 104, stroke=BR, fill=P)
    f.t(192, 202, "君子", 11, INK)
    f.t(192, 226, "耆老", 11, INK)
    f.rect(136, 302, 108, 30, stroke=BR, fill=P)
    f.ring(162, 344, 12, OCH)
    f.ring(222, 344, 12, OCH)
    f.t(192, 384, "不徒行：所补在行", 10, LG)
    f.rect(474, 150, 84, 104, stroke=BR, fill=P)
    f.t(516, 202, "庶人", 11, INK)
    f.t(516, 226, "耆老", 11, INK)
    f.rect(482, 310, 76, 10, stroke=BR, fill=P)
    f.path("M 490 290 Q 500 312 516 312 Q 532 312 542 290", stroke=OCH, fill=P, lw=1.2)
    f.t(516, 384, "不徒食：所补在食", 10, LG)
    f.concl("尊不在高，在其所缺：补其所恃，方为尊之")
    f.save(OUT)


# 515 先祭后燕：两条带，起点先后
def f515():
    f = Fig("先祭后燕", "lj515b-xian-ji-hou-yan")
    f.line(110, 300, 660, 300, BR, 1.0)
    for x in (140, 372):
        f.line(x, 292, x, 308, OCH, 1.6)
    f.rect(140, 168, 180, 22, stroke=BR, fill=P)
    f.t(230, 184, "祭器", 11, INK)
    f.line(140, 190, 140, 292, BR, 0.9, "3,3")
    f.rect(372, 232, 240, 22, stroke=BR, fill=P)
    f.t(492, 248, "燕器", 11, INK)
    f.line(372, 254, 372, 292, BR, 0.9, "3,3")
    f.t(140, 148, "先", 12, OCH)
    f.t(372, 356, "后", 11, LG)
    f.t(380, 398, "同一副财力，次序即心之所向", 10, LG)
    f.concl("先立其敬，后安其身：钱先花在哪，心先在哪")
    f.save(OUT)


# 516 边倍十倍，田倍百倍：四块底齐，级级以百
def f516():
    f = Fig("以百递进", "lj516b-yi-bai-jin-bai")
    f.t(380, 104, "方一里九百亩，逐级开方", 10, LG)
    for (x, s, lab) in ((110, 30, "900 亩"), (166, 60, "9 万亩"), (252, 120, "90 亿亩"), (400, 240, "9 万亿亩")):
        f.rect(x, 380 - s, s, s, stroke=BR, fill=P)
        f.t(x + s / 2, 396, lab, 9, LG)
    f.arr(286, 310, 330, 280, OCH, 0.9)
    f.arr(392, 250, 396, 210, OCH, 0.9)
    f.t(310, 344, "× 百", 9, LG)
    f.t(430, 220, "× 百", 9, LG)
    f.concl("边长十倍，其田百倍；亿为十万，字同而数异")
    f.save(OUT)


# 517 断长补短：四界在内，四角外补
def f517():
    f = Fig("断补成方", "lj517b-duan-bu-cheng-fang")
    f.rect(250, 150, 260, 190, stroke=OCH, fill=P, lw=1.3, dash="6,4")
    f.t(380, 250, "方三千里", 11, OCH)
    for (x, y, lab, a) in ((380, 132, "恒山", 'middle'), (380, 366, "衡山", 'middle'),
                           (238, 218, "流沙", 'end'), (522, 218, "东海", 'start')):
        if a == 'middle':
            f.line(x - 12, y, x + 12, y, BR, 1.2)
        else:
            f.line(x, y - 12, x, y + 12, BR, 1.2)
        f.t(x, y - 12, lab, 9, LG, a)
    f.rect(104, 240, 76, 16, stroke=BR, fill=P)
    f.t(142, 230, "长处", 9, LG)
    f.arr(184, 248, 244, 248, BR, 0.8)
    f.rect(598, 204, 18, 70, stroke=BR, fill=P, dash="3,2")
    f.t(607, 196, "缺处", 9, LG)
    f.concl("化曲为方：四至不必尽，总数不可虚")
    f.save(OUT)


# 518 先同其尺：两尺同起点，一田两数
def f518():
    f = Fig("先同其尺", "lj518b-xian-tong-qi-chi")
    f.line(110, 130, 110, 400, OCH, 1.2)
    f.rect(110, 146, 320, 22, stroke=BR, fill=P)
    for i in range(9):
        f.line(110 + i * 40, 146, 110 + i * 40, 168, BR, 0.7)
    f.t(438, 162, "古步：周尺八尺", 10, LG, 'start')
    f.rect(110, 194, 256, 22, stroke=BR, fill=P)
    for i in range(9):
        f.line(110 + i * 32, 194, 110 + i * 32, 216, BR, 0.7)
    f.t(374, 210, "今步：周尺六尺四寸", 10, LG, 'start')
    f.rect(110, 262, 200, 110, stroke=BR, fill=P)
    f.t(210, 322, "一块田", 10, LG)
    f.arr(316, 316, 372, 316, BR, 0.9)
    f.t(382, 306, "古百亩", 10, INK, 'start')
    f.t(382, 326, "今百四十六亩三十步", 9, LG, 'start')
    f.t(380, 404, "步变则亩变，里亦随之", 10, LG)
    f.concl("先同其尺，再论其数：尺不同，则数不同")
    f.save(OUT)


for fn in (f509, f510, f511, f512, f513, f514, f515, f516, f517, f518):
    fn()
print("built 10 fig svg")
