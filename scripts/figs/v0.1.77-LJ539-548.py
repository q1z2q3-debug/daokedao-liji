# -*- coding: utf-8 -*-
"""v0.1.77 批（LJ539–LJ548）图二·义理图：手写 SVG 760×540"""
import os, sys

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


# 539 王不亲耒：三牌以数递降（三/五/九推），耒在侧
def f539():
    f = Fig("王不亲耒", "lj539b-wang-bu-qin-lei")
    f.t(380, 112, "耒耜载于车右与御者之间，王但执之", 10, LG)
    rows = ((120, 140, "三", "天子", True), (262, 104, "五", "公", False),
            (404, 68, "九", "卿诸侯", False))
    for (x, h, big, who, og) in rows:
        k = OCH if og else BR
        f.rect(x, 150, 108, h, stroke=k, fill=P, lw=1.5 if og else 0.8)
        f.t(x + 54, 150 + h // 2 - 2, big, 18, OCH if og else INK)
        f.t(x + 54, 150 + h - 12, who, 9, LG)
    # 耒：柄一竖、耜头一横
    f.line(600, 158, 600, 252, OCH, 1.3)
    f.line(572, 256, 628, 256, OCH, 1.3)
    f.line(586, 236, 614, 256, OCH, 0.9)
    f.t(600, 282, "耒", 10, OCH)
    f.t(190, 316, "推者推其耒，非推其田", 10, INK)
    f.line(120, 300, 560, 300, LINE, 0.8)
    f.t(380, 344, "公五、卿诸侯九：数随爵增，而礼王之三为至", 9, LG)
    f.t(380, 380, "劳酒在大寝：耕为公事，酒为私礼", 9, LG)
    f.concl("王亲其耕，而不亲其耒")
    f.save(OUT)


# 540 泰卦先界：两列六爻，泰与否对
def f540():
    f = Fig("泰卦先界", "lj540b-tai-gua-xian-jie")
    f.t(380, 108, "正月建寅：三阳在下，天地交而为泰", 10, LG)

    def yao(cx, y, broken):
        if broken:
            f.rect(cx - 40, y, 34, 9, stroke=BR, fill=P)
            f.rect(cx + 6, y, 34, 9, stroke=BR, fill=P)
        else:
            f.rect(cx - 40, y, 80, 9, stroke=INK, fill=P)

    f.rect(166, 156, 128, 172, stroke=OCH, fill=P, lw=1.5)
    f.t(230, 146, "泰", 12, OCH)
    for i in range(6):          # 下三阳，上三阴
        yao(230, 300 - i * 24, i >= 3)
    f.rect(456, 156, 128, 172, stroke=BR, fill=P)
    f.t(520, 146, "否", 12, INK)
    for i in range(6):          # 下三阴，上三阳
        yao(520, 300 - i * 24, i < 3)
    f.t(230, 350, "小往大来", 9, OCH)
    f.t(520, 350, "大往小来", 9, LG)
    f.line(120, 366, 640, 366, LINE, 0.8)
    f.t(380, 392, "界先于均：封疆既正，乃可均田", 9, LG)
    f.concl("泰卦先界：先正其界，然后上下交")
    f.save(OUT)


# 541 护其未成：时间轴三段（未生／已生／已死）
def f541():
    f = Fig("护其未成", "lj541b-hu-qi-wei-cheng")
    f.t(380, 110, "是月之禁：不把还没长成的东西弄掉", 10, LG)
    segs = ((120, "未生", ("毋杀孩虫胎夭", "毋麛毋卵"), True),
            (300, "已生", ("禁止伐木", "毋覆巢毋飞鸟"), False),
            (480, "已死", ("掩骼", "埋胔"), False))
    for (x, name, lines, og) in segs:
        k = OCH if og else BR
        f.rect(x, 168, 160, 78, stroke=k, fill=P, lw=1.5 if og else 0.8)
        f.t(x + 80, 196, lines[0], 9, INK if og else LG)
        f.t(x + 80, 220, lines[1], 9, INK if og else LG)
        f.t(x + 80, 288, name, 10, OCH if og else INK)
    f.line(120, 320, 640, 320, BR, 1.1)
    for x in (200, 380, 560):
        f.line(x, 312, x, 328, BR, 0.9)
    f.t(380, 352, "生者护其未成，死者安其已尽", 9, LG)
    f.t(380, 388, "死气逆生，故掩之埋之", 9, LG)
    f.concl("护其未成：所禁者皆未成者也")
    f.save(OUT)


# 542 不可从我始：两格客主，中一断口
def f542():
    f = Fig("不可从我始", "lj542b-bu-ke-cong-wo-shi")
    f.t(380, 106, "我为主，彼为客：应则可，先则罪", 10, LG)
    f.rect(56, 128, 300, 104, stroke=OCH, fill=P, lw=1.5)
    f.t(206, 158, "我　主人", 12, OCH)
    f.t(206, 186, "守则应之", 9, LG)
    f.t(206, 210, "有名", 9, OCH)
    f.rect(404, 128, 300, 104, stroke=BR, fill=P)
    f.t(554, 158, "彼　客", 12, INK)
    f.t(554, 186, "来伐者", 9, LG)
    f.t(554, 210, "先则无名", 9, LG)
    f.line(352, 180, 388, 180, BR, 1.0)
    f.xmark(396, 180, 7, OCH, 1.3)
    f.line(404, 180, 440, 180, BR, 1.0)
    f.t(396, 206, "先则不可", 9, OCH)
    rows = (("天之道", "不可变（阴阳）"), ("地之理", "不可绝（柔刚）"), ("人之纪", "不可乱（仁义）"))
    for i, (a, b) in enumerate(rows):
        y = 292 + i * 28
        f.t(150, y, a, 10, INK, anchor="start")
        f.t(330, y, b, 9, LG, anchor="start")
        f.line(150, y + 8, 640, y + 8, LINE, 0.7)
    f.t(380, 386, "三个动词，三种犯法：变·绝·乱", 9, LG)
    f.concl("不可从我始：应则可，先则罪")
    f.save(OUT)


# 543 政失三时应：三行（令）三列（才）之格
def f543():
    f = Fig("政失三时应", "lj543b-zheng-shi-san-shi")
    f.t(380, 108, "失令之气，越位而来乘", 10, LG)
    cols = ((250, "天"), (405, "地"), (560, "人"))
    for (x, name) in cols:
        f.t(x + 72, 136, name, 10, BR)
    rows = ((150, "行夏令", ("雨水不时", "草木蚤落", "国时有恐")),
            (222, "行秋令", ("猋风暴雨", "藜莠蓬蒿", "民大疫")),
            (294, "行冬令", ("雪霜大挚", "水潦为败", "首种不入")))
    for ri, (y, name, cells) in enumerate(rows):
        f.t(128, y + 34, name, 10, OCH if ri == 0 else INK, anchor="start")
        for ci, (x, _) in enumerate(cols):
            k = OCH if (ri == 0 and ci == 0) else BR
            f.rect(x, y, 145, 62, stroke=k, fill=P, lw=1.4 if (ri == 0 and ci == 0) else 0.8)
            f.t(x + 72, y + 38, cells[ci], 9, INK if k == OCH else LG)
    f.t(380, 384, "灾分三层，而层无定序：按害之轻重书之", 9, LG)
    f.concl("政失一时，天以三时应之")
    f.save(OUT)


# 544 度宽举近：两带示井斗之宽，小星贴口
def f544():
    f = Fig("度宽举近", "lj544b-du-kuan-ju-jin")
    f.t(380, 110, "度多星体广，不可的指其中", 10, LG)
    f.rect(120, 164, 400, 26, stroke=BR, fill=P)
    f.t(140, 182, "井", 11, INK, anchor="start")
    f.t(560, 182, "井　三十三度", 9, LG, anchor="start")
    f.dot(510, 196, 3.2, BR)
    f.t(530, 200, "弧", 9, BR, anchor="start")
    f.rect(120, 220, 320, 26, stroke=BR, fill=P)
    f.t(140, 238, "斗", 11, INK, anchor="start")
    f.t(560, 238, "斗　二十六度", 9, LG, anchor="start")
    f.dot(430, 252, 3.2, BR)
    f.t(430, 270, "建", 9, BR)
    f.line(120, 156, 120, 262, LINE, 0.9)
    f.t(380, 306, "故举傍星以定其一线", 10, INK)
    f.t(380, 340, "非傍星之尊，乃其小而可指", 9, LG)
    f.t(380, 378, "小者为大者立标", 9, LG)
    f.concl("度宽则举傍星以定其中")
    f.save(OUT)


# 545 三春同德：左一德牌，右三律竖管
def f545():
    f = Fig("三春同德", "lj545b-san-chun-tong-de")
    f.t(380, 108, "同者以季计，异者以月计", 10, LG)
    f.rect(110, 150, 130, 140, stroke=BR, fill=P)
    f.t(175, 182, "春德", 13, INK)
    f.t(175, 210, "日·帝·神", 9, LG)
    f.t(175, 230, "虫·音·数", 9, LG)
    f.t(175, 250, "味·臭·祀·祭", 9, LG)
    f.t(175, 274, "九事同", 9, BR)
    for (x, name, month, og) in ((330, "大蔟", "正月", False),
                                 (430, "夹锺", "二月", True),
                                 (530, "姑洗", "三月", False)):
        k = OCH if og else BR
        f.rect(x, 150, 26, 140, stroke=k, fill=P, lw=1.5 if og else 0.8)
        f.t(x + 13, 310, name, 9, OCH if og else INK)
        f.t(x + 13, 328, month, 8, LG)
    f.t(640, 226, "律以月计", 9, LG, anchor="start")
    f.t(380, 360, "律是气的刻度，故最细", 9, LG)
    f.t(380, 392, "夹锺：夷则所生，长七寸又千七十五分", 9, LG)
    f.concl("三春同德，而律各一月")
    f.save(OUT)


# 546 物候不齐：一条时轴，四候错落
def f546():
    f = Fig("物候不齐", "lj546b-wu-hou-bu-qi")
    f.t(380, 110, "四候之序：由气而物而声而形", 10, LG)
    f.line(120, 296, 640, 296, BR, 1.1)
    marks = ((190, "始雨水", "气至", 240), (330, "桃始华", "物应", 240),
             (470, "仓庚鸣", "声出", 240), (590, "鹰化鸠", "形变", 240))
    for (x, a, b, ty) in marks:
        f.line(x, 288, x, 304, BR, 0.9)
        f.dot(x, 296, 3.2, BR)
        f.t(x, ty, a, 10, INK)
        f.t(x, ty + 20, b, 9, LG)
    f.t(380, 340, "《时训》五日一候；月令只记先后", 9, LG)
    f.t(380, 372, "《通卦验》仓庚在正月中：国土各异，气有早晚", 9, OCH)
    f.concl("物候不齐，故记其先后而不记其日")
    f.save(OUT)


# 547 阳生刑减：四环递减（囹圄·桎梏·肆掠·狱讼）
def f547():
    f = Fig("阳生刑减", "lj547b-yang-sheng-xing-jian")
    f.t(380, 110, "顺阳宽也：四事皆非免罪，乃减其苦", 10, LG)
    rings = ((150, 26, "省囹圄", "视其狱", True), (206, 20, "去桎梏", "松其械", False),
             (254, 14, "毋肆掠", "轻其笞", False), (296, 9, "止狱讼", "缓其决", False))
    for (y, r, a, b, og) in rings:
        f.ring(220, y, r, OCH if og else BR, 1.4 if og else 1.0)
        f.t(300, y - 2, a, 10, OCH if og else INK, anchor="start")
        f.t(300, y + 15, b, 9, LG, anchor="start")
    f.line(300, 322, 660, 322, LINE, 0.8)
    f.t(480, 348, "秋筑囹圄，春省囹圄：法同而时异", 9, LG)
    f.t(480, 382, "阳既生，则理无杀人", 9, LG)
    f.concl("阳既生，则刑宜减")
    f.save(OUT)


# 548 求子托鸟：三级台阶（先祀→嘉祥→立祠）
def f548():
    f = Fig("求子托鸟", "lj548b-qiu-zi-tuo-niao")
    f.t(380, 112, "先契之时已有禖祀，后王以嘉祥立祠", 9, LG)
    steps = ((140, 300, "禖氏祓除之祀", "南郊", True),
             (280, 256, "媒官嘉祥", "玄鸟遗卵", False),
             (420, 212, "立祠配帝", "谓之高禖", False))
    for (x, y, a, b, og) in steps:
        k = OCH if og else BR
        f.rect(x, y, 130, 40, stroke=k, fill=P, lw=1.5 if og else 0.8)
        f.t(x + 65, y + 18, a, 9, OCH if og else INK)
        f.t(x + 65, y + 33, b, 8, LG)
    f.t(618, 268, "玄鸟至之日", 9, INK)
    f.t(618, 286, "以大牢祠之", 9, LG)
    f.line(560, 258, 598, 262, LINE, 0.9, "3,3")
    f.t(380, 376, "变媒言禖，神之也：字不改音，义转一层", 9, LG)
    f.concl("求子托鸟至之日，而祀先于祥")
    f.save(OUT)


if __name__ == "__main__":
    f539(); f540(); f541(); f542(); f543(); f544(); f545(); f546(); f547(); f548()
    print("figs done")
