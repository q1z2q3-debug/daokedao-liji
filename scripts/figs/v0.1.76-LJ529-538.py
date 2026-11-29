# -*- coding: utf-8 -*-
"""v0.1.76 批（LJ529–LJ538）图二·义理图：手写 SVG 760×540"""
import os, sys

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


# 529 辰分天度：十二辰之格，大数与实数两带
def f529():
    f = Fig("辰分天度", "lj529b-chen-fen-tian-du")
    f.t(380, 112, "一岁十二会：日月所会之处为辰", 10, LG)
    zhi = "子丑寅卯辰巳午未申酉戌亥"
    for i in range(12):
        x = 130 + i * 44
        k = OCH if i == 2 else BR
        f.rect(x, 150, 40, 26, stroke=k, fill=P, lw=1.4 if i == 2 else 0.8)
        f.t(x + 20, 168, zhi[i], 10, INK if i != 2 else OCH)
    f.t(204, 196, "斗建寅", 9, OCH)
    # 两带：大数 / 实数
    f.rect(130, 250, 360, 22, stroke=BR, fill=P)
    f.t(310, 266, "大数 三百六十五日四分日之一", 9, INK)
    f.rect(130, 290, 343, 22, stroke=LINE, fill=P)
    f.t(306, 306, "实数 三百五十四日", 9, LG)
    f.line(130, 240, 130, 320, LINE, 0.8)
    f.t(560, 266, "取整以立常", 9, LG)
    f.t(560, 306, "有零以校变", 9, LG)
    f.concl("经取大略以立常，历取精算以校变")
    f.save(OUT)


# 530 日名统功：日大月小，十干之名独归日
def f530():
    f = Fig("日名统功", "lj530b-ri-ming-tong-gong")
    f.t(380, 112, "日月并经天而行，月亦从青道", 10, LG)
    f.rect(196, 152, 130, 130, stroke=OCH, fill=P, lw=1.6)
    f.t(261, 214, "日", 12, OCH)
    f.t(261, 240, "行青道", 9, LG)
    f.rect(420, 190, 74, 74, stroke=BR, fill=P)
    f.t(457, 224, "月", 11, INK)
    f.t(457, 244, "为之佐", 9, LG)
    f.arr(400, 214, 340, 214, BR, 0.9)
    f.t(370, 202, "佐", 9, LG)
    f.t(330, 300, "名独归日，不别立月名", 10, INK)
    gan = "甲乙丙丁戊己庚辛壬癸"
    for i in range(10):
        x = 136 + i * 52
        k = OCH if i < 2 else BR
        f.rect(x, 336, 36, 40, stroke=k, fill=P, lw=1.4 if i < 2 else 0.8)
        f.t(x + 18, 362, gan[i], 10, INK if i >= 2 else OCH)
    f.t(380, 398, "十干皆取物态：解甲·抽轧·炳·成·茂·纪·更·新·任·揆", 9, LG)
    f.concl("同功而异名：名归其一，令乃有所出")
    f.save(OUT)


# 531 德帝功神：两牌并立，下合为一祀
def f531():
    f = Fig("德帝功神", "lj531b-de-di-gong-shen")
    f.t(380, 112, "帝者其德，神者其功，二者各当其气而合", 10, LG)
    f.rect(216, 146, 120, 96, stroke=OCH, fill=P, lw=1.5)
    f.t(276, 180, "大皞", 12, OCH)
    f.t(276, 206, "著德", 9, LG)
    f.t(276, 228, "宓戏氏", 9, LG)
    f.rect(424, 146, 120, 96, stroke=BR, fill=P)
    f.t(484, 180, "句芒", 12, INK)
    f.t(484, 206, "立功", 9, LG)
    f.t(484, 228, "木正·重", 9, LG)
    f.line(276, 242, 276, 300, LINE, 0.9)
    f.line(484, 242, 484, 300, LINE, 0.9)
    f.rect(216, 300, 328, 44, stroke=BR, fill=P, dash="4,3")
    f.t(380, 328, "合为一祀", 11, INK)
    f.t(380, 372, "所配者非其同时，乃其同当于木", 9, LG)
    f.concl("配不以同时，以同类：德者为帝，功者为神")
    f.save(OUT)


# 532 清浊中民：五带以数长短，居中之角赭
def f532():
    f = Fig("清浊中民", "lj532b-qing-zhong-wei-min")
    f.t(380, 112, "五音之数：宫八十一·商七十二·角六十四·徵五十四·羽四十八", 9, LG)
    rows = ((150, 324, "宫", "君", "81"), (188, 288, "商", "臣", "72"),
            (226, 256, "角", "民", "64"), (264, 216, "徵", "事", "54"), (302, 192, "羽", "物", "48"))
    for (y, w, name, role, num) in rows:
        k = OCH if name == "角" else BR
        f.rect(120, y, w, 22, stroke=k, fill=P, lw=1.5 if name == "角" else 0.8)
        f.t(132, y + 15, num, 9, LG, anchor="start")
        f.t(120 + w + 16, y + 15, name + "　" + role, 10, OCH if name == "角" else INK, anchor="start")
    f.line(120, 140, 120, 332, LINE, 0.9)
    f.t(300, 372, "数多者浊，数少者清；角居其中，故为民", 9, LG)
    f.concl("清浊居其中者为民：民不安，则声先乱")
    f.save(OUT)


# 533 候气吹灰：十二管埋地，气至者应
def f533():
    f = Fig("候气吹灰", "lj533b-hou-qi-chui-hui")
    f.t(380, 112, "以铜为管，实葭灰其中，气至则灰飞管通", 9, LG)
    for i in range(12):
        x = 132 + i * 46
        h = 96 if i in (0, 6) else 74
        k = OCH if i == 2 else BR
        f.rect(x, 340 - h, 16, h, stroke=k, fill=P, lw=1.5 if i == 2 else 0.8)
    f.line(120, 340, 650, 340, BR, 1.2)
    # 寅管：灰飞
    f.dot(236, 258, 3.0, OCH)
    f.line(236, 249, 236, 214, OCH, 0.9, "3,3")
    f.t(236, 204, "灰飞", 9, OCH)
    f.t(236, 366, "寅·大蔟", 9, BR)
    f.t(380, 398, "气不可见，故以灰使之可见", 9, LG)
    f.concl("气不可见，以灰见之；常不可失，以初守之")
    f.save(OUT)


# 534 生数成数：五对点，奇偶相并
def f534():
    f = Fig("生数成数", "lj534b-sheng-shu-cheng-shu")
    f.t(380, 112, "天奇地偶，孤阳不生，独阴不成", 10, LG)
    pairs = ((200, 1, 6, "水"), (290, 2, 7, "火"), (380, 3, 8, "木"), (470, 4, 9, "金"), (560, 5, 10, "土"))
    f.line(160, 306, 620, 306, LINE, 1.0)
    for (x, a, b, name) in pairs:
        k = OCH if name == "木" else BR
        for j in range(a):
            f.dot(x - 22 + (j % 3) * 15, 296 - (j // 3) * 14, 3.0, k)
        for j in range(b):
            f.dot(x - 26 + (j % 4) * 16, 248 - (j // 4) * 14, 3.0, k)
        f.arr(x, 286, x, 268, k, 0.8)
        f.t(x, 226, str(b), 9, k)
        f.t(x, 316, str(a), 9, k)
        f.t(x, 362, name, 9, INK)
    f.t(140, 216, "成数", 9, LG, anchor="start")
    f.t(140, 300, "生数", 9, LG, anchor="start")
    f.t(380, 400, "三与八并，而木乃成；举八者，举其已成", 9, LG)
    f.concl("孤阳不生，独阴不成：三与八并，而木乃成")
    f.save(OUT)


# 535 五候一时：五带依次，气由近而远
def f535():
    f = Fig("五候一时", "lj535b-wu-hou-yi-shi")
    f.t(380, 112, "正月物候五句，先言者气在前", 10, LG)
    rows = ((148, 460, "东风解冻", "气之至"), (186, 400, "蛰虫始振", "微动未出"),
            (224, 340, "鱼上冰", "逐暖近冰"), (262, 280, "獭祭鱼", "陈鱼如祭"),
            (300, 220, "鸿雁来", "自南将北"))
    for i, (y, w, a, b) in enumerate(rows):
        f.rect(120, y, w, 20, stroke=OCH if i == 0 else BR, fill=P, lw=1.5 if i == 0 else 0.8)
        f.t(132, y + 14, a, 9, INK, anchor="start")
        f.t(120 + w + 14, y + 14, b, 9, LG, anchor="start")
    f.line(120, 140, 120, 320, LINE, 0.9)
    f.t(380, 366, "由地而水而天：五句自成一条推气之线", 9, LG)
    f.concl("记候不记日：五句之中，无一年月日")
    f.save(OUT)


# 536 四时异服：四格各一牌，春赭
def f536():
    f = Fig("四时异服", "lj536b-si-shi-yi-fu")
    f.t(380, 112, "居处、车马、旗衣、玉食、器：七事皆随气而变", 9, LG)
    cells = ((64, "东", "春", "青"), (244, "南", "夏", "朱"), (424, "西", "秋", "白"), (604, "北", "冬", "玄"))
    for (x, d, s, c) in cells:
        k = OCH if s == "春" else BR
        f.rect(x, 146, 92, 150, stroke=k, fill=P, lw=1.6 if s == "春" else 0.8)
        f.rect(x + 26, 168, 40, 74, stroke=k, fill=P, lw=0.9)
        f.t(x + 46, 210, c, 12, OCH if s == "春" else INK)
        f.t(x + 46, 288, s, 10, LG)
        f.t(x + 46, 262, d, 9, LG)
    f.t(380, 330, "春言鸾，冬夏言色，互文见义", 9, LG)
    f.t(380, 366, "周礼朝祀戎猎各以其事，不以四时为异", 9, LG)
    f.concl("顺时者不待言说，唯使身先到其方")
    f.save(OUT)


# 537 三日而斋：周十秦三两带
def f537():
    f = Fig("三日而斋", "lj537b-san-ri-er-zhai")
    f.t(380, 112, "先立春三日，大史谒告，天子乃斋", 10, LG)
    f.rect(140, 158, 360, 26, stroke=BR, fill=P)
    for i in range(1, 10):
        f.line(140 + i * 36, 158, 140 + i * 36, 172, LINE, 0.7)
    f.t(320, 176, "周：前期十日", 9, INK)
    f.rect(140, 214, 108, 26, stroke=OCH, fill=P, lw=1.5)
    for i in range(1, 3):
        f.line(140 + i * 36, 214, 140 + i * 36, 228, OCH, 0.8)
    f.t(194, 228, "秦：三日", 9, OCH)
    f.line(140, 148, 140, 246, LINE, 0.9)
    f.t(380, 290, "散斋七日·致斋三日　→　散斋二日·致斋一日", 9, LG)
    f.concl("礼之隆杀，先变其数，后变其义")
    f.save(OUT)


# 538 守典奉法：左施于下，右守于上
def f538():
    f = Fig("守典奉法", "lj538b-shou-dian-feng-fa")
    f.t(380, 108, "赏毕而命官：一命相，一命太史", 10, LG)
    f.rect(48, 126, 330, 250, stroke=BR, fill=P)
    f.t(213, 152, "命相", 12, INK)
    for i, w in enumerate(("德·善教", "令·时禁", "庆·休善", "惠·恤不足")):
        y = 176 + i * 44
        f.rect(78, y, 174, 24, stroke=BR, fill=P, lw=0.8)
        f.t(165, y + 16, w, 10, INK)
    f.arr(300, 188, 300, 336, BR, 1.0)
    f.t(312, 262, "下及兆民", 9, LG, anchor="start")
    f.rect(392, 126, 330, 250, stroke=BR, fill=P)
    f.t(557, 152, "太史", 12, INK)
    for i, w in enumerate(("守六典", "奉八法", "司日月星辰")):
        y = 180 + i * 46
        f.rect(420, y, 200, 24, stroke=BR, fill=P, lw=0.8)
        f.t(520, y + 16, w, 10, INK)
    f.arr(628, 348, 628, 168, OCH, 1.0)
    f.t(640, 250, "宿离不贷", 9, OCH, anchor="start")
    f.t(380, 400, "以初为常：法不变，而后变可见", 9, LG)
    f.concl("一向下施以布德，一向上守以司天")
    f.save(OUT)


for fn in (f529, f530, f531, f532, f533, f534, f535, f536, f537, f538):
    fn()
print("built 10 fig svg")
