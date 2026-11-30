# -*- coding: utf-8 -*-
"""v0.1.143 批（LJ1191-LJ1200）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "assets", "fig")


def f1191b():
    f = Fig("教自上降，及于兆民", "lj1191b-jiao-shi")
    for i, (lab, w) in enumerate([("后王", 300), ("冢宰・司徒", 360), ("众兆民", 420)]):
        f.rect(380 - w // 2, 100 + i * 76, w, 40, stroke=OCH if i == 2 else INK, lw=1.1)
        f.t(380, 126 + i * 76, lab, 11, OCH if i == 2 else INK)
        if i < 2:
            f.arr(380, 142 + i * 76, 380, 170 + i * 76, BR, 1.0)
    for i in range(7):
        f.dot(250 + i * 44, 350, 2.6, OCH if i == 0 else BR)
    f.t(380, 384, "降德者，降教令也；非施恩", 10, BR)
    f.concl("家里的规矩，自上有来处")
    f.save(OUT)


def f1192b():
    f = Fig("一身之整，四序不省", "lj1192b-san-shi-yi")
    rows = [("一", "盥・漱"), ("二", "栉・縰・笄・总"), ("三", "拂髦・冠・緌・缨"), ("四", "端・韡・绅・搢笏")]
    f.line(200, 108, 200, 330, color=INK, lw=1.1)
    for i, (n, w) in enumerate(rows):
        y = 132 + i * 52
        f.dot(200, y, 3.4, OCH if i == 3 else INK)
        f.t(180, y + 4, n, 9, LG, 'end')
        f.t(220, y + 4, w, 10, OCH if i == 3 else INK, 'start')
    f.t(560, 140, "依事先后", 10, BR)
    f.t(560, 172, "一步不省", 10, BR)
    f.t(380, 368, "縰以韬发，总以束发，笄以固髻", 9, LG)
    f.concl("整，是有工序的整")
    f.save(OUT)


def f1193b():
    f = Fig("左小右大，以用力为分", "lj1193b-zuo-you")
    f.rect(90, 100, 260, 260, stroke=INK, lw=1.0)
    f.rect(410, 100, 260, 260, stroke=INK, lw=1.0)
    f.t(220, 124, "左　佩小", 10, INK)
    f.t(540, 124, "右　佩大", 10, INK)
    for i in range(5):
        f.dot(150 + i * 34, 190, 3.0, INK)
    for i in range(3):
        f.dot(150 + i * 34, 250, 3.0, INK)
    f.t(220, 300, "纷帨・刀・砺・小觿・金燧", 8, LG)
    for i in range(6):
        f.ring(482 + i * 30, 190, 9, BR, 1.0)
    f.t(540, 300, "玦・捍・管・遰・大觿・木燧", 8, LG)
    f.t(380, 386, "用力不便者佩小物，用力为便者佩大物", 10, BR)
    f.concl("佩者，备尊者使令也")
    f.save(OUT)


def f1194b():
    f = Fig("同敬而异服", "lj1194b-yi-shi")
    f.rect(90, 100, 270, 250, stroke=INK, lw=1.0)
    f.rect(400, 100, 270, 250, stroke=OCH, lw=1.0)
    f.t(225, 126, "同", 12, INK)
    f.t(535, 126, "异", 12, OCH)
    for i, w in enumerate(("盥・漱", "栉・縰", "笄・总", "佩分左右")):
        f.t(225, 160 + i * 40, w, 9, LG)
        f.t(535, 160 + i * 40, w, 9, LG)
    f.t(535, 320, "无冠緌・无端韡・无搢笏・加箴线", 8, OCH)
    f.t(225, 320, "同一时辰、同一动作", 8, LG)
    f.t(380, 386, "异不在敬，在服饰之形", 10, BR)
    f.concl("礼不要求一样，只要求到位")
    f.save(OUT)


def f1195b():
    f = Fig("至亲之侧，五事相承", "lj1195b-wu-guan")
    f.line(150, 104, 150, 340, color=INK, lw=1.1)
    rows = [("声气", "下气怡声"), ("冷暖", "问衣燠寒"), ("痛痒", "敬抑搔之"), ("扶持", "或先或后"), ("颜色", "柔色以温之")]
    for i, (a, b) in enumerate(rows):
        y = 128 + i * 46
        f.dot(150, y, 3.2, OCH if i == 4 else INK)
        f.t(172, y + 4, a, 10, INK, 'start')
        f.t(300, y + 4, b, 9, LG, 'start')
    f.t(600, 128, "先降己", 9, BR, 'start')
    f.t(600, 174, "再问人", 9, BR, 'start')
    f.t(600, 266, "承人的，", 9, BR, 'start')
    f.t(600, 284, "不只是手", 9, BR, 'start')
    f.concl("孝的第一动作，是先看清此刻")
    f.save(OUT)


def f1196b():
    f = Fig("甘・滑・香，三路入口", "lj1196b-tiao-he")
    for i, (w, x, c) in enumerate([("甘", 200, INK), ("滑", 380, BR), ("香", 560, OCH)]):
        f.rect(x - 60, 110, 120, 44, stroke=c, lw=1.0)
        f.t(x, 138, w, 12, c)
        f.arr(x, 156, 380, 232, LG, 0.9)
    f.rect(300, 240, 160, 60, stroke=INK, lw=1.0)
    f.t(380, 266, "入口", 10, INK)
    f.t(380, 286, "唯所欲", 9, LG)
    f.t(380, 340, "枣栗饴蜜・堇荁枌榆・脂膏", 9, LG)
    f.concl("调和的功夫，全在「咽得下」")
    f.save(OUT)


def f1197b():
    f = Fig("童子之礼：更早，更具体", "lj1197b-rong-xiu")
    f.rect(120, 130, 240, 56, stroke=INK, lw=1.0)
    f.t(240, 154, "成人：天明而朝", 10, INK)
    f.t(240, 174, "问安而已", 8, LG)
    f.t(120, 214, "", 8, LG)
    f.rect(400, 130, 240, 56, stroke=OCH, lw=1.0)
    f.t(520, 154, "童子：昧爽而朝", 10, OCH)
    f.t(520, 174, "问「何食饮矣」", 8, OCH)
    f.line(360, 158, 400, 158, color=LG, lw=0.9, dash="5 4")
    f.t(380, 128, "更早", 8, LG)
    for i, w in enumerate(("总角", "衿缨", "容臭")):
        f.rect(230 + i * 100, 232, 80, 40, stroke=BR, lw=0.9)
        f.t(270 + i * 100, 258, w, 9, BR)
    f.t(380, 316, "容臭以缨佩之，为迫尊者，给小使也", 9, BR)
    f.concl("给孩子的，是办得到的礼")
    f.save(OUT)


def f1198b():
    f = Fig("共时而不共事", "lj1198b-ge-cong-qi-shi")
    f.line(110, 190, 650, 190, color=INK, lw=1.1)
    f.dot(110, 190, 4.0, OCH)
    f.t(110, 176, "鸡初鸣", 9, OCH)
    for i, w in enumerate(("盥漱", "敛枕簟", "洒扫", "布席", "各从其事")):
        x = 200 + i * 90
        f.line(x, 190, x, 226, color=LG, lw=0.9)
        f.t(x, 244, w, 8, LG)
    f.rect(240, 276, 280, 52, stroke=BR, lw=0.9)
    f.t(380, 298, "孺子：蚤寝晏起", 9, BR)
    f.t(380, 318, "唯所欲，食无时", 8, LG)
    f.concl("礼统一的是时刻，不是动作")
    f.save(OUT)


def f1199b():
    f = Fig("异宫：隔开而成敬", "lj1199b-mie-shuang")
    f.rect(120, 110, 190, 120, stroke=INK, lw=1.1)
    f.t(215, 138, "父宫", 10, INK)
    f.rect(450, 110, 190, 120, stroke=INK, lw=1.1)
    f.t(545, 138, "子宫", 10, INK)
    f.line(310, 172, 450, 172, color=LINE, lw=1.0, dash="7 5")
    f.t(380, 164, "异宫", 8, LG)
    f.arr(200, 240, 300, 288, BR, 0.9)
    f.arr(560, 240, 460, 288, BR, 0.9)
    f.t(380, 300, "昧爽而朝・日入而夕", 10, BR)
    f.t(380, 330, "日出而退，各从其事", 9, LG)
    f.concl("敬，有时以距离表达")
    f.save(OUT)


def f1200b():
    f = Fig("问而后动：坐向与卧向", "lj1200b-qing-he-xiang")
    f.rect(320, 100, 120, 44, stroke=INK, lw=1.0)
    f.t(380, 128, "将坐・将衽", 10, INK)
    f.arr(360, 144, 240, 186, BR, 0.9)
    f.arr(400, 144, 520, 186, BR, 0.9)
    f.t(200, 204, "奉席请何乡", 9, BR)
    f.t(560, 204, "奉席请何趾", 9, BR)
    f.rect(190, 220, 80, 34, stroke=LG, lw=0.9)
    f.t(230, 242, "长者", 8, LG)
    f.rect(490, 220, 80, 34, stroke=LG, lw=0.9)
    f.t(530, 242, "少者执床", 8, LG)
    for i, w in enumerate(("衾・县", "枕・箧", "簟・襡")):
        f.rect(240 + i * 100, 286, 80, 34, stroke=BR, lw=0.9)
        f.t(280 + i * 100, 308, w, 8, BR)
    f.t(380, 350, "须卧乃敷之", 9, LG)
    f.concl("礼的第一动作是请示，不是安排")
    f.save(OUT)


for fn in (f1191b, f1192b, f1193b, f1194b, f1195b,
           f1196b, f1197b, f1198b, f1199b, f1200b):
    fn()
print("done 10 fig 143")
