# -*- coding: utf-8 -*-
"""v0.1.78 批（LJ549–LJ558）图二·义理图：手写 SVG 760×540"""
import os, sys

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


# 549 先雷三日：两格，未雷有戒／已雷戒迟
def f549():
    f = Fig("先雷三日", "lj549b-xian-lei-san-ri")
    f.t(380, 110, "雷未发声而令已下，三日为期", 10, LG)
    f.rect(90, 150, 270, 176, stroke=OCH, fill=P, lw=1.5)
    f.t(225, 180, "未雷·三日", 11, OCH)
    f.rect(216, 236, 20, 26, stroke=OCH, fill=P, lw=1.2)
    f.line(226, 236, 226, 218, OCH, 1.2)
    f.line(210, 232, 242, 232, OCH, 1.0)
    f.t(225, 292, "奋木铎以令兆民", 9, INK)
    f.rect(400, 150, 270, 176, stroke=BR, fill=P)
    f.t(535, 180, "已雷", 11, INK)
    f.t(535, 216, "有不戒其容止者", 9, LG)
    f.t(535, 240, "生子不备", 9, INK)
    f.t(535, 264, "必有凶灾", 9, INK)
    f.t(380, 356, "戒在先，不在其至", 10, INK)
    f.t(380, 388, "三日之期，非为避雷，为令先自收束", 9, LG)
    f.concl("先雷三日：戒在先，不在其至")
    f.save(OUT)


# 550 平当平：平分线上四组器
def f550():
    f = Fig("平当平", "lj550b-ping-dang-ping")
    f.t(380, 106, "因昼夜等，而平当平", 10, LG)
    f.line(120, 168, 640, 168, BR, 1.1)
    f.dot(380, 168, 3.2, OCH)
    f.t(380, 150, "日夜分", 9, OCH)
    f.t(170, 152, "昼", 9, LG)
    f.t(170, 196, "夜", 9, LG)
    groups = ((120, "同", "度量", "丈尺·斗斛"), (260, "钧", "衡石", "三十斤·百二十斤"),
              (400, "角", "斗甬", "斗·斛"), (540, "正", "权概", "称锤·平斗"))
    for (x, verb, name, note) in groups:
        f.rect(x, 224, 110, 68, stroke=BR, fill=P, lw=0.9)
        f.t(x + 55, 250, verb, 12, INK)
        f.t(x + 55, 270, name, 9, INK)
        f.t(x + 55, 286, note, 8, LG)
    f.t(380, 336, "同、角、正，皆谓平之", 9, LG)
    f.t(380, 374, "度起于一黍，量起于一龠，衡起于十二铢", 9, LG)
    f.concl("天既均，则物之量亦宜均")
    f.save(OUT)


# 551 役不夺农：农事长带整，大事带被打叉
def f551():
    f = Fig("役不夺农", "lj551b-yi-bu-duo-nong")
    f.t(380, 108, "耕者少舍，治门户；毋作大事，以妨农之事", 9, LG)
    f.rect(120, 172, 520, 28, stroke=BR, fill=P, lw=0.9)
    f.t(140, 191, "少舍·修阖扇、寝庙毕备", 9, INK, anchor="start")
    f.t(680, 191, "农事", 9, LG, anchor="start")
    f.rect(120, 232, 520, 28, stroke=BR, fill=P, lw=0.9)
    f.t(140, 251, "兵役之属", 9, INK, anchor="start")
    f.xmark(420, 246, 9, OCH, 1.4)
    f.t(680, 251, "大事", 9, LG, anchor="start")
    f.line(120, 216, 640, 216, LINE, 0.7)
    f.t(380, 320, "所禁者有其类，所护者有其故", 10, INK)
    f.t(380, 356, "不写「毋扰民」，写「毋作大事，以妨农之事」", 9, LG)
    f.line(120, 380, 640, 380, LINE, 0.7)
    f.t(380, 406, "农隙用功，农时不用役", 9, LG)
    f.concl("役与农争时，故役须让农")
    f.save(OUT)


# 552 顺阳养物：三格三禁，下一牌统之
def f552():
    f = Fig("顺阳养物", "lj552b-shun-yang-yang-wu")
    f.t(380, 130, "取有其度，春月尤窄", 10, LG)
    cells = ((90, "川泽", "毋竭", "不尽其源"), (290, "陂池", "毋漉", "不沥其蓄"),
             (490, "山林", "毋焚", "不焚其生"))
    for (x, name, verb, note) in cells:
        f.rect(x, 158, 180, 148, stroke=BR, fill=P, lw=0.9)
        f.t(x + 90, 186, name, 11, INK)
        f.t(x + 90, 226, verb, 14, INK)
        f.t(x + 90, 258, note, 9, LG)
    f.rect(270, 336, 220, 44, stroke=OCH, fill=P, lw=1.5, dash="4,3")
    f.t(380, 364, "顺阳养物", 12, OCH)
    f.t(380, 406, "禁是末，顺是本", 9, LG)
    f.concl("取有其度，春月尤窄")
    f.save(OUT)


# 553 藏启各异祭：上下两格，藏与启
def f553():
    f = Fig("藏之以礼", "lj553b-cang-qi-ge-yi-ji")
    f.t(380, 108, "一冰而两祭：藏时祭寒，启时献羔", 10, LG)
    f.rect(110, 146, 540, 84, stroke=OCH, fill=P, lw=1.4)
    f.t(150, 178, "季冬·藏", 11, OCH, anchor="start")
    f.t(150, 204, "黑牡秬黍，以飨司寒", 9, INK, anchor="start")
    f.arr(380, 236, 380, 262, BR, 1.0)
    f.rect(110, 268, 540, 84, stroke=BR, fill=P)
    f.t(150, 300, "仲春·启", 11, INK, anchor="start")
    f.t(150, 326, "献羔，桃弧棘矢，以除其灾", 9, INK, anchor="start")
    f.t(380, 388, "荐于寝庙，乃后赋之：荐在仲春，赋在孟夏", 9, LG)
    f.concl("藏之以礼，出之以礼")
    f.save(OUT)


# 554 先师后艺：两步编号，再一牌
def f554():
    f = Fig("先师后艺", "lj554b-xian-shi-hou-yi")
    f.t(380, 108, "上丁释菜合舞，仲丁习乐", 10, LG)
    f.rect(130, 158, 230, 86, stroke=OCH, fill=P, lw=1.4)
    f.t(245, 184, "一　释菜于先师", 10, OCH)
    f.t(245, 212, "释菜不舞", 9, LG)
    f.rect(400, 158, 230, 86, stroke=BR, fill=P)
    f.t(515, 184, "二　习舞·合舞", 10, INK)
    f.t(515, 212, "节奏齐同", 9, LG)
    f.arr(366, 201, 394, 201, BR, 1.0)
    f.rect(270, 288, 220, 66, stroke=BR, fill=P, dash="4,3")
    f.t(380, 314, "仲丁：习乐（歌与八音）", 9, INK)
    f.t(380, 338, "身有余而后及声", 8, LG)
    f.t(380, 392, "次序不可倒：先敬其师，后学其艺", 9, LG)
    f.concl("先敬其师，后学其艺")
    f.save(OUT)


# 555 不杀为合：牲牌被划，玉帛代，季春合腾在后
def f555():
    f = Fig("不杀为合", "lj555b-bu-sha-wei-he")
    f.t(380, 108, "不用牺牲，用圭璧，更皮币", 10, LG)
    f.rect(100, 172, 150, 92, stroke=BR, fill=P)
    f.t(175, 200, "牺牲", 11, INK)
    f.t(175, 226, "不用", 9, LG)
    f.line(112, 184, 238, 252, LG, 1.2)
    f.arr(256, 218, 288, 218, BR, 1.0)
    f.rect(300, 172, 160, 92, stroke=OCH, fill=P, lw=1.5)
    f.t(380, 200, "圭璧·皮币", 10, OCH)
    f.t(380, 226, "古以玉帛而已", 9, LG)
    f.line(468, 218, 490, 218, BR, 1.0, "3,3")
    f.rect(496, 172, 160, 92, stroke=BR, fill=P)
    f.t(576, 200, "季春合腾", 10, INK)
    f.t(576, 226, "游牝于牧", 9, LG)
    f.t(380, 318, "不杀，非不敬，是留着它们生育", 10, INK)
    f.t(380, 352, "由择牡而尽去之：春之护生，一月严一月", 9, LG)
    f.t(380, 388, "蔡氏：此指小祀；大祀如高禖，仍用大牢", 9, LG)
    f.concl("春不杀牲，为下月之合")
    f.save(OUT)


# 556 气所必召：三行，卯受他月之气
def f556():
    f = Fig("气所必召", "lj556b-qi-suo-bi-zhao")
    f.t(380, 108, "失令之气，越位而来乘：卯受酉、子、午", 9, LG)
    rows = ((172, "酉", "大水·寒气·寇戎", "八月·毕好雨兼主兵", True),
            (248, "子", "阳不胜·麦不熟·相掠", "十一月·大阴", False),
            (324, "午", "大旱·暖早·虫螟", "五月·暑气", False))
    for (y, zhi, res, why, og) in rows:
        k = OCH if og else BR
        f.rect(110, y - 18, 54, 36, stroke=BR, fill=P, lw=0.9)
        f.t(137, y + 5, "卯", 12, INK)
        f.arr(176, y, 250, y, k, 1.0)
        f.rect(256, y - 18, 54, 36, stroke=k, fill=P, lw=1.4 if og else 0.9)
        f.t(283, y + 5, zhi, 12, OCH if og else INK)
        f.t(330, y - 2, res, 9, INK, anchor="start")
        f.t(330, y + 14, why, 8, LG, anchor="start")
    f.t(380, 384, "随应则书，不为义例；夏令行人已自乱，故不书人灾", 9, LG)
    f.concl("三令之应，各依其所乘之气")
    f.save(OUT)


# 557 三春三组：三行表
def f557():
    f = Fig("三春三组", "lj557b-san-chun-san-zu")
    f.t(380, 108, "正宿与傍星：随时而变，不为一格", 10, LG)
    head = ((120, "月"), (250, "昏中"), (390, "旦中"), (530, "取法"))
    for (x, h) in head:
        f.t(x, 148, h, 9, LG, anchor="start")
    rows = ((184, "孟春", "参", "尾", "正宿", False),
            (242, "仲春", "弧", "建星", "傍星·度宽", True),
            (300, "季春", "七星", "牵牛", "正宿", False))
    for (y, m, a, b, way, og) in rows:
        k = OCH if og else BR
        f.t(120, y, m, 10, OCH if og else INK, anchor="start")
        f.t(250, y, a, 9, INK, anchor="start")
        f.t(390, y, b, 9, INK, anchor="start")
        f.t(530, y, way, 9, LG, anchor="start")
        f.line(120, y + 10, 640, y + 10, k if og else LINE, 1.0 if og else 0.7)
    f.t(380, 352, "度不可指，则举近星；可指，则举正宿", 9, LG)
    f.t(380, 390, "三春三组，各组不同：定位之笔，随度而变", 9, LG)
    f.concl("三春三组，随时而变，不为一格")
    f.save(OUT)


# 558 三律三态：竖轴三段，各一牌
def f558():
    f = Fig("三律三态", "lj558b-san-lu-san-tai")
    f.t(380, 108, "春气由动而生，由生而助，由助而洁", 10, LG)
    f.line(150, 150, 150, 310, BR, 1.0)
    rows = ((158, "大蔟", "正月", "种", False), (216, "夹锺", "二月", "助", False),
            (274, "姑洗", "三月", "洁", True))
    for (y, name, month, act, og) in rows:
        f.line(144, y + 16, 156, y + 16, BR, 0.8)
        k = OCH if og else BR
        f.rect(190, y, 150, 36, stroke=k, fill=P, lw=1.4 if og else 0.9)
        f.t(265, y + 23, name, 10, OCH if og else INK)
        f.t(356, y + 23, month, 9, LG, anchor="start")
        f.t(430, y + 23, act, 14, OCH if og else INK, anchor="start")
    f.t(380, 350, "姑洗：南吕所生，长七寸九分寸之一", 9, LG)
    f.t(380, 386, "修絜百物，考神纳宾：末月之律始致用", 9, LG)
    f.concl("三春同德，一季三律")
    f.save(OUT)


if __name__ == "__main__":
    f549(); f550(); f551(); f552(); f553(); f554(); f555(); f556(); f557(); f558()
    print("figs done")
