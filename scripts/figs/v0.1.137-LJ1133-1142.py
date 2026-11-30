# -*- coding: utf-8 -*-
# LJ1133–LJ1142 图二·义理图
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def f1133b():
    f = Fig("无物可称", "lj1133b-gui-cheng")
    rows = (("社稷大牢", "报功", 300), ("郊特牲", "无物可称", 200), ("郊血", "至敬", 110))
    for i, (a, b, w) in enumerate(rows):
        y = 130 + i * 66
        f.rect(200, y, w, 26, stroke=INK if i < 2 else OCH, lw=1.0)
        f.t(190, y + 18, a, size=9, color=LG, anchor="end")
        f.t(200 + w + 14, y + 18, b, size=9, color=BR if i == 2 else LG, anchor="start")
    f.t(380, 372, "物的分量在减，敬的分量在加", size=9, color=BR)
    f.concl("敬到极处，是减法")
    return f


def f1134b():
    f = Fig("可以不降而降", "lj1134b-jiang-zun")
    f.rect(180, 120, 120, 60, stroke=INK, lw=1.1)
    f.t(240, 156, "三重席", size=10)
    f.rect(180, 210, 120, 30, stroke=OCH, lw=1.2)
    f.t(240, 231, "专席", size=10)
    f.arr(120, 150, 160, 150, color=LINE, lw=0.9)
    f.arr(240, 186, 240, 206, color=BR, lw=1.1)
    f.t(400, 150, "诸侯来 → 席同", size=9, color=LG, anchor="start")
    f.t(400, 232, "介至 → 自降一格", size=9, color=BR, anchor="start")
    f.t(380, 300, "降的价值，全在「可以不降」", size=9, color=BR)
    f.concl("肯撤一层，就是肯认对方一格")
    return f


def f1135b():
    f = Fig("声即阳", "lj1135b-yin-yang-yue")
    f.line(380, 120, 380, 350, color=LINE, lw=1.0)
    f.t(250, 140, "阳", size=12, color=BR)
    f.t(510, 140, "阴", size=12, color=LG)
    pairs = (("春禴（禘）", "秋尝"), ("飨孤子", "食耆老"), ("饮（清虚）", "食（体质）"), ("有乐", "无声"))
    for i, (a, b) in enumerate(pairs):
        y = 175 + i * 46
        f.t(250, y, a, size=9, color=INK)
        f.t(510, y, b, size=9, color=LG)
    f.t(380, 386, "凡声，阳也：一条公式管到底", size=9, color=BR)
    f.concl("乐不是装饰，是阳气的操作")
    return f


def f1136b():
    f = Fig("数法阴阳", "lj1136b-qi-ou")
    for i in range(3):
        f.rect(150 + i * 46, 130, 34, 34, stroke=INK, lw=1.0)
    f.t(220, 186, "鼎俎 · 奇 · 阳", size=9, color=INK)
    for i in range(4):
        f.ring(410 + i * 44, 148, 14, BR, 1.0)
    f.t(500, 186, "笾豆 · 偶 · 阴", size=9, color=BR)
    f.line(120, 224, 640, 224, color=LINE, lw=1.0)
    f.t(380, 258, "笾豆之实：水土之品，非人常食", size=9, color=BR)
    f.t(380, 300, "不敢用亵味，而贵多品", size=9, color=LG)
    f.t(380, 344, "神不尝味，只认品类", size=9, color=BR)
    f.concl("献上目录，不是一道菜")
    return f


def f1137b():
    f = Fig("乐阕", "lj1137b-yue-qie")
    f.line(140, 210, 620, 210, color=INK, lw=1.1)
    for x, lab in ((200, "入门"), (380, "卒爵"), (560, "奠酬")):
        f.line(x, 202, x, 218, color=INK, lw=1.1)
        f.t(x, 240, lab, size=9, color=LG)
    f.t(200, 186, "起", size=9, color=BR)
    f.t(380, 186, "止", size=9, color=BR)
    f.t(560, 186, "换人声", size=9, color=BR)
    f.t(380, 290, "乐随爵起止：礼的关节可数", size=9, color=BR)
    f.t(380, 330, "乐由阳来，礼由阴作", size=9, color=LG)
    f.concl("礼乐的极致是卡点，不是热闹")
    return f


def f1138b():
    f = Fig("庭实四格", "lj1138b-ting-shi-xu")
    cells = (("龟", "先知"), ("钟", "和"), ("虎豹皮", "服猛"), ("束帛加璧", "往德"))
    for i, (a, b) in enumerate(cells):
        x = 120 + i * 140
        f.rect(x, 150, 110, 70, stroke=INK, lw=1.0)
        f.t(x + 55, 180, a, size=10)
        f.t(x + 55, 204, b, size=9, color=OCH)
    f.t(380, 270, "无方：各出土地之宜　·　节远迩之期", size=9, color=BR)
    f.t(380, 314, "四种资格，四个位置", size=9, color=LG)
    f.concl("庭上摆的不是货，是能力清单")
    return f


def f1139b():
    f = Fig("数的越界", "lj1139b-jian")
    f.line(140, 300, 640, 300, color=INK, lw=1.1)
    for x, lab, h in ((200, "三十", 40), (300, "五十", 70), (400, "百", 130)):
        f.line(x, 300, x, 300 - h, color=INK, lw=1.0)
        f.t(x, 318, lab, size=9, color=LG)
    f.line(400, 300, 400, 140, color=OCH, lw=1.2)
    f.t(430, 150, "齐桓公：百燎", size=9, color=OCH, anchor="start")
    f.t(470, 260, "赵文子：大夫奏《肆夏》", size=9, color=BR)
    f.t(380, 366, "差的不只是亮度，是身份", size=9, color=BR)
    f.concl("僣不写在脸上，写在数目上")
    return f


def f1140b():
    f = Fig("信之所繫", "lj1140b-shen-xin")
    f.rect(330, 140, 26, 120, stroke=OCH, lw=1.2)
    f.t(343, 280, "圭", size=10, color=OCH)
    f.rect(150, 160, 130, 64, stroke=INK, lw=1.0)
    f.t(215, 186, "君亲来", size=9)
    f.t(215, 204, "信由君申", size=9, color=LG)
    f.rect(480, 160, 130, 64, stroke=LINE, lw=1.0)
    f.t(545, 186, "君命聘", size=9, color=LG)
    f.t(545, 204, "臣得私觌", size=9, color=LG)
    f.arr(292, 192, 324, 192, color=BR, lw=0.9)
    f.arr(472, 192, 372, 192, color=LINE, lw=0.9)
    f.t(380, 320, "多一次「见」，就多一重身分", size=9, color=BR)
    f.concl("信繫於命，不繫於人")
    return f


def f1141b():
    f = Fig("强且富", "lj1141b-qiang-fu")
    f.line(380, 150, 380, 300, color=LINE, lw=1.0)
    f.line(200, 200, 560, 240, color=INK, lw=1.2)
    f.line(200, 200, 200, 250, color=INK, lw=1.0)
    f.rect(160, 250, 80, 40, stroke=INK, lw=1.0)
    f.t(200, 275, "君", size=9)
    f.line(560, 240, 560, 270, color=BR, lw=1.0)
    f.rect(520, 270, 80, 40, stroke=OCH, lw=1.1)
    f.t(560, 295, "臣", size=9, color=OCH)
    f.t(300, 190, "礼（轻）", size=9, color=LG)
    f.t(470, 250, "强且富（重）", size=9, color=BR)
    f.t(380, 340, "主客一倒，礼就只剩记载", size=9, color=BR)
    f.concl("礼只约束有余力而不为的人")
    return f


def f1142b():
    f = Fig("六事俱越", "lj1142b-zhu-hou-jian")
    cells = (("宫县", "四面"), ("白牡", "殷牲"), ("玉磬", "玉"), ("朱干钖", "饰"), ("冕舞大武", "舞"), ("大路", "车"))
    for i, (a, b) in enumerate(cells):
        x = 100 + i * 100
        y = 160
        f.rect(x, y, 86, 66, stroke=INK, lw=1.0)
        f.t(x + 43, y + 28, a, size=9)
        f.t(x + 43, y + 50, b, size=8, color=OCH)
    f.t(380, 268, "乐 · 牲 · 器 · 饰 · 舞 · 车：六个门类，门门被越", size=9, color=BR)
    f.t(380, 312, "成套的越界，才是真的失序", size=9, color=LG)
    f.concl("僣不是一件事，是六件事")
    return f


for fn in (f1133b, f1134b, f1135b, f1136b, f1137b, f1138b, f1139b, f1140b, f1141b, f1142b):
    fn().save(OUT)
print("ok")
