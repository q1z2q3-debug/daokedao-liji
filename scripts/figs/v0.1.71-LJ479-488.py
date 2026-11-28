# -*- coding: utf-8 -*-
"""v0.1.71 批图二·义理图（LJ479–LJ488）"""
import os, sys

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


def f479():
    f = Fig("执技三条", "lj479b-san-tiao-zhi-ji")
    for i, y in enumerate((120, 220, 320)):
        f.rect(90, y, 560, 56, BR, P, 1.1)
    f.rect(130, 138, 34, 20, BR, P, 1.0)
    for k in range(7):
        f.dot(214 + k * 26, 248, 3.0, OCH if k == 6 else BR)
    f.xmark(450, 348, 8)
    f.line(60, 400, 700, 400, LINE, 0.9, "4,4")
    f.concl("上条课试、中条七色目、下条限禁；三条由试入列、由列入限")
    return f.save(OUT)


def f480():
    f = Fig("七者各专", "lj480b-qi-zhe-zhuan")
    xs = [90 + i * 82 for i in range(7)]
    for i, x in enumerate(xs):
        f.rect(x, 200, 62, 62, BR, P, 1.1)
        f.dot(x + 31, 230, 2.6, LG)
    f.path("M86,262 q260,54 520,0", BR, "none", 1.0, "4,3")
    f.dot(90 + 6 * 82 + 31, 230, 3.2, OCH)
    f.concl("七者各守一艺，共事其上；一弧贯之，示所事同而所执异")
    return f.save(OUT)


def f481():
    f = Fig("出乡不与士齿", "lj481b-chu-xiang-bu-chi")
    f.line(380, 120, 380, 380, INK, 1.4)
    for i in range(3):
        f.ring(280, 170 + i * 56, 8, BR, 1.0)
        f.line(280, 178 + i * 56, 280, 200 + i * 56, BR, 1.0)
    f.xmark(500, 250, 8)
    f.ring(560, 330, 8, LG, 1.0)
    f.line(560, 338, 560, 372, LG, 1.0)
    f.dot(280, 226, 3.0, OCH)
    f.concl("界内为士之齿序，界外技者不与；齿者录也，非年之长少")
    return f.save(OUT)


def f482():
    f = Fig("正、明、听", "lj482b-si-ke-zhi-fa")
    for i, x in enumerate((110, 320, 530)):
        f.rect(x, 190, 120, 110, OCH if i == 0 else BR, P, 1.2)
    for x in (236, 446):
        f.arr(x, 245, x + 78, 245, BR, 1.1)
    f.line(130, 220, 210, 220, LG, 0.9)
    f.line(130, 240, 210, 240, LG, 0.9)
    f.path("M356,246 q24,-28 48,0 q-24,28 -48,0", BR, "none", 1.2)
    f.ring(380, 246, 7, LG, 1.0)
    f.path("M566,240 q30,-14 52,10", BR, "none", 1.2)
    f.path("M572,256 q22,-6 40,8", LG, "none", 0.9)
    f.concl("正者定其条，明者昭其断，听者施于事；三序不可倒")
    return f.save(OUT)


def f483():
    f = Fig("三问而后断", "lj483b-san-ci-er-ting")
    f.rect(320, 250, 120, 80, BR, P, 1.2)
    f.dot(380, 225, 3.6, OCH)
    for i, (x, y) in enumerate(((150, 200), (150, 280), (150, 360))):
        f.ring(x, y, 8, BR, 1.0)
        f.arr(x + 14, y, 310, 290, BR, 0.9)
    f.line(60, 410, 700, 410, LINE, 0.9, "4,3")
    f.concl("群臣、群吏、万民三问归一，一断而后刑；问者众，断者一")
    return f.save(OUT)


def f484():
    f = Fig("从重入轻二路", "lj484b-qing-zhong-zhi-jian")
    f.arr(120, 160, 600, 226, BR, 1.2)
    f.arr(120, 330, 600, 274, BR, 1.2)
    f.ring(626, 232, 10, OCH, 1.2)
    f.ring(626, 268, 10, OCH, 1.2)
    f.line(120, 120, 120, 350, LINE, 0.9, "5,4")
    f.concl("上者施刑从轻，下者放赦从重；二路皆自重入轻，一在定刑、一在赦免")
    return f.save(OUT)


def f485():
    f = Fig("天意与本事", "lj485b-tian-lun-li-shi")
    f.ring(380, 120, 34, BR, 1.2)
    f.dot(380, 120, 3.4, OCH)
    f.rect(280, 300, 200, 90, BR, P, 1.2)
    f.line(380, 154, 380, 300, INK, 1.2, "6,4")
    f.line(300, 330, 460, 330, LG, 0.9)
    f.concl("上本天意，下本本事；一线贯通，生杀得中而不离其罪")
    return f.save(OUT)


def f486():
    f = Fig("六层听法", "lj486b-si-shen-er-jin")
    for i in range(6):
        f.rect(90 + i * 100, 320 - i * 34, 84, 30, BR, P, 1.1)
    f.dot(90 + 3 * 100 + 42, 320 - 3 * 34 + 15, 3.4, OCH)
    f.arr(70, 400, 700, 400, BR, 1.0)
    f.line(60, 424, 700, 424, LINE, 0.9, "4,3")
    f.concl("权之、别之、尽之，与众共、众疑赦，终以察比成之；六层由内而外而复内")
    return f.save(OUT)


def f487():
    f = Fig("五级与三宥", "lj487b-wu-ji-san-you")
    for i in range(5):
        x = 90 + i * 120
        h = 40 * (i + 1)
        f.rect(x, 400 - h, 96, h, BR, P, 1.2)
    f.rect(690, 180, 40, 40, OCH, P, 1.3)
    for k in range(3):
        f.dot(560 + k * 24, 170, 3.2, OCH)
    f.concl("史、正、司寇、三公、王，五级上达；至王犹三宥，刑不出一人之意")
    return f.save(OUT)


def f488():
    f = Fig("一成不可变", "lj488b-yi-cheng-bu-bian")
    f.ring(250, 260, 56, BR, 1.2)
    f.ring(250, 260, 18, OCH, 1.2)
    f.line(340, 140, 470, 140, INK, 1.5)
    f.line(510, 140, 640, 140, INK, 1.5)
    f.xmark(490, 140, 7)
    f.concl("已成者如环之闭，不可复开；断者如线之绝，不可复续")
    return f.save(OUT)


if __name__ == "__main__":
    for fn in (f479, f480, f481, f482, f483, f484, f485, f486, f487, f488):
        print(fn())
