# -*- coding: utf-8 -*-
"""v0.1.69 批图二·义理图（LJ459–LJ468），纸墨五色，760×540，图内不写字。"""
import os, sys, math

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


def man(f, x, y, h=60):
    f.ring(x, y - h, 8, INK, 1.2)
    f.line(x, y - h + 8, x, y - 24, INK, 1.2)
    f.line(x, y - 24, x - 10, y, INK, 1.2)
    f.line(x, y - 24, x + 10, y, INK, 1.2)
    f.line(x, y - h + 18, x - 13, y - h + 30, INK, 1.1)
    f.line(x, y - h + 18, x + 13, y - h + 30, INK, 1.1)


def f459():
    f = Fig("四量而后一兴", "lj459b-du-ju-shi-shi")
    labs_y = [130, 190, 250, 310]
    for y in labs_y:
        f.rect(70, y - 16, 120, 32, BR, P, 1.1)
        f.line(86 + (y % 40), y, 176, y, LG, 0.9)
    f.rect(440, 176, 160, 120, OCH, P, 1.4)
    f.line(456, 240, 584, 240, LG, 0.9)
    for y in labs_y:
        f.arr(196, y, 432, 236, BR, 0.9, )
    f.line(210, 236, 260, 236, BR, 0.9)
    f.dot(260, 236, 3, LG)
    f.t(300, 402, "", 0)
    f.concl("度、观、候、量四事在前，兴事任力一事在后")
    return f.save(OUT)


def f460():
    f = Fig("一宽一饶", "lj460b-yi-kuan-yi-rao")
    # 左斗：取半（赭条只及其半）
    f.rect(110, 210, 115, 54, OCH, OCH, 1.2)
    f.rect(110, 210, 230, 54, BR, "none", 1.2)
    f.line(225, 210, 225, 264, BR, 0.9)
    f.line(110, 264, 340, 264, BR, 1.0)
    # 右斗：予满（赭条尽底）
    f.rect(420, 210, 230, 54, OCH, OCH, 1.2)
    f.rect(420, 210, 230, 54, BR, "none", 1.2)
    f.line(420, 264, 650, 264, BR, 1.0)
    # 中：两斗各带一笔，示意一取一予
    f.arr(344, 237, 396, 237, BR, 1.0)
    f.line(150, 270, 150, 300, BR, 1.0)
    f.line(560, 270, 560, 300, BR, 1.0)
    f.concl("力取如老者之程，食给如壮者之料")
    return f.save(OUT)


def f461():
    f = Fig("四气与材相堪", "lj461b-si-qi-kan-cai")
    f.line(380, 96, 380, 396, LINE, 1.0, "4,4")
    f.line(80, 246, 680, 246, LINE, 1.0, "4,4")
    # 寒：十字雪
    for x, y in ((150, 140), (220, 140), (185, 190)):
        f.line(x - 8, y, x + 8, y, LG, 0.9)
        f.line(x, y - 8, x, y + 8, LG, 0.9)
    man(f, 190, 232, 56)
    # 暖：日
    f.ring(560, 150, 20, OCH, 1.2)
    for k in range(8):
        a = k * math.pi / 4
        f.line(560 + math.cos(a) * 27, 150 + math.sin(a) * 27,
               560 + math.cos(a) * 38, 150 + math.sin(a) * 38, OCH, 0.9)
    man(f, 560, 232, 56)
    # 燥：地裂
    f.line(90, 330, 260, 330, BR, 1.0)
    f.path("M120,330 l12,16 l-6,12 l14,12", OCH, P, 1.2)
    f.path("M196,330 l12,16 l-6,12 l14,12", OCH, P, 1.2)
    man(f, 150, 330, 56)
    # 湿：水
    for i in range(3):
        f.path(f"M300,{330+i*10} q26,-8 52,0 q26,8 52,0", BR, P, 0.9)
    man(f, 352, 336, 56)
    f.concl("寒暖燥湿各有其气，材能堪之则安，违之则病")
    return f.save(OUT)


def f462():
    f = Fig("六异归二总", "lj462b-liu-yi-er-zong")
    xs = [96, 190, 284, 378, 472, 566]
    for x in xs:
        f.rect(x, 130, 56, 56, LINE, P, 0.9)
    # 谷
    f.line(124, 176, 124, 146, INK, 1.1)
    for dy in (-10, 0, 10):
        f.line(124, 154 + dy, 136, 146 + dy, BR, 0.9)
        f.line(124, 154 + dy, 112, 146 + dy, BR, 0.9)
    # 川
    for i in range(2):
        f.path(f"M198,{158+i*12} q14,-8 28,0", BR, P, 0.9)
    # 心
    f.ring(316, 158, 11, BR, 1.0)
    f.ring(330, 158, 11, BR, 1.0)
    f.path("M306,162 L323,186 L340,162", BR, P, 1.0)
    # 味
    for x in (396, 412):
        f.path(f"M{x-7},170 q7,10 14,0 q-2,12 -7,12 q-5,0 -7,-12 Z", BR, P, 0.9)
    # 锤
    f.rect(486, 148, 24, 16, BR, P, 1.1)
    f.line(498, 164, 498, 180, INK, 1.1)
    # 衣
    f.path("M580,182 L580,156 L566,144 L556,154 L556,182 M580,156 L594,144 L604,154 L604,182 "
           "M580,182 L604,182", BR, P, 1.0)
    # 二总
    f.rect(150, 320, 140, 86, OCH, P, 1.3)
    f.rect(430, 320, 140, 86, OCH, P, 1.3)
    for x in (124, 212, 316):
        f.arr(x, 190, 220, 316, BR, 0.8)
    for x in (404, 498, 580):
        f.arr(x, 190, 500, 316, BR, 0.8)
    f.concl("刚轻速总为急，柔重迟总为缓；六目细，二总约")
    return f.save(OUT)


def f463():
    f = Fig("性不可推移", "lj463b-xing-bu-ke-tui")
    f.rect(340, 226, 80, 66, OCH, P, 1.3)
    for x in (348, 366, 384, 402, 416):
        f.rect(x, 218, 8, 8, OCH, P, 1.0)
    f.ring(380, 259, 150, BR, 0.9)
    for a in (0, 90, 180, 270):
        ang = a * math.pi / 180
        cx, cy = 380 + math.cos(ang) * 170, 259 + math.sin(ang) * 170
        man(f, int(cx), int(cy + 30), 42)
    for a in (45, 135, 225, 315):
        ang = a * math.pi / 180
        x1, y1 = 380 + math.cos(ang) * 152, 259 + math.sin(ang) * 152
        x2, y2 = 380 + math.cos(ang) * 196, 259 + math.sin(ang) * 196
        f.line(x1, y1, x2, y2, BR, 0.9)
        f.xmark(x2, y2, 5)
    f.concl("中心为城，四外为人之性；外至则断，故曰不可推移")
    return f.save(OUT)


def f464():
    f = Fig("形二事、食一事", "lj464b-xing-yu-shi")
    f.line(380, 100, 380, 340, LINE, 1.0, "4,4")
    f.rect(90, 110, 210, 110, BR, P, 1.0)
    f.rect(460, 110, 210, 110, BR, P, 1.0)
    f.rect(90, 300, 210, 60, OCH, P, 1.2)
    f.rect(460, 300, 210, 60, OCH, P, 1.2)
    # 发：三缕
    for dx, bend in ((-7, -14), (0, 0), (7, 14)):
        f.path(f"M{146+dx},146 q{bend},20 {bend*1.2},40", INK, P, 1.0)
    f.line(146, 152, 146, 196, INK, 1.1)
    f.line(138, 196, 154, 196, INK, 1.0)
    # 纹：格内三短划，居中偏右
    for dy in (0, 14, 28):
        f.line(214, 152 + dy, 236, 160 + dy, OCH, 1.6)
    # 额：一横一点
    f.line(492, 140, 528, 140, OCH, 2.0)
    f.dot(510, 131, 2.8, OCH)
    f.line(510, 148, 510, 200, INK, 1.1)
    f.line(502, 200, 518, 200, INK, 1.0)
    # 趾：两足交叉
    f.line(596, 200, 624, 188, INK, 1.3)
    f.line(608, 200, 636, 188, INK, 1.3)
    # 食：两处生食之符号
    f.path("M120,344 q20,-10 40,0 q-6,10 -20,10 q-14,0 -20,-10 Z", BR, P, 0.9)
    f.ring(536, 340, 9, BR, 1.0)
    f.concl("东南同近海而俱文身、俱可不火食；形二事，食一事")
    return f.save(OUT)


def f465():
    f = Fig("衣食居三事", "lj465b-yi-shi-ju-san-shi")
    f.line(120, 120, 120, 400, LG, 1.0)
    # 衣：肩背之斜线
    f.rect(180, 130, 420, 60, BR, P, 0.9)
    for x in (220, 260, 300):
        f.line(x, 172, x + 24, 138, INK, 1.1)
    # 食：不粒食，叉
    f.rect(180, 220, 420, 60, BR, P, 0.9)
    f.line(240, 236, 268, 264, INK, 1.2)
    f.line(240, 264, 268, 236, INK, 1.2)
    f.line(300, 250, 360, 250, LG, 0.9)
    # 居：穴
    f.rect(180, 310, 420, 80, OCH, P, 1.2)
    f.path("M280,382 q0,-52 44,-52 q44,0 44,52", BR, P, 1.3)
    f.line(280, 382, 368, 382, BR, 1.0)
    f.concl("西北以衣、食、居三事见其地：皮、羽、穴皆不得已")
    return f.save(OUT)


def f466():
    f = Fig("五事有序", "lj466b-wu-shi-you-xu")
    ys = [360, 320, 280, 240, 200]
    ws = [90, 130, 170, 210, 250]
    for i, (y, w) in enumerate(zip(ys, ws)):
        f.rect(140, y - 24, w, 48, OCH if i == 4 else BR, P, 1.2)
        f.line(156, y, 140 + w - 16, y, LG, 0.9)
    f.arr(410, 400, 410, 176, BR, 1.0)
    f.line(140, 404, 660, 404, LINE, 0.9, "4,4")
    f.concl("安居、和味、宜服、利用、备器，五者依次而备")
    return f.save(OUT)


def f467():
    f = Fig("达与通两路", "lj467b-da-yu-tong")
    f.ring(150, 280, 34, INK, 1.2)
    f.ring(610, 280, 34, INK, 1.2)
    f.arr(190, 262, 566, 262, BR, 1.2)
    f.arr(566, 300, 190, 300, BR, 1.2)
    f.line(190, 236, 566, 236, LINE, 0.9, "5,4")
    f.line(190, 322, 566, 322, LINE, 0.9, "5,4")
    for x in (270, 380, 490):
        f.dot(x, 262, 3, OCH)
        f.dot(x, 300, 3, LG)
    f.concl("己志上达为一路，人欲旁通为一路；两路俱开而后相解")
    return f.save(OUT)


def f468():
    f = Fig("十一事而后兴学", "lj468b-shi-yi-er-xing-xue")
    for i in range(11):
        x = 96 + i * 52
        f.line(x, 300, x, 280, BR, 1.0)
        f.dot(x, 306, 2.8, LG)
    f.rect(640, 220, 80, 80, OCH, P, 1.4)
    f.rect(652, 236, 56, 12, OCH, P, 1.0)
    f.rect(664, 252, 32, 30, OCH, P, 1.0)
    f.arr(600, 300, 636, 300, BR, 1.0)
    f.line(60, 300, 620, 300, LINE, 0.9, "4,4")
    f.concl("量地、制邑、居民以次及于安居乐事劝功尊君亲上，然后兴学")
    return f.save(OUT)


if __name__ == "__main__":
    for fn in (f459, f460, f461, f462, f463, f464, f465, f466, f467, f468):
        print(fn())
