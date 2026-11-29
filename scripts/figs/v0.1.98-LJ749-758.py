# -*- coding: utf-8 -*-
"""v0.1.98 批（LJ749-LJ758）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


def f749b():
    f = Fig("日之十二格，走到了最后一格", "lj749b-shi-er-ge-ge-zi")
    f.t(380, 118, "复归", 9, LG)
    f.path("M 682 200 Q 650 132 380 128 Q 112 132 88 200", stroke=LINE, lw=1.0, dash="5 4")
    for i in range(12):
        x = 90 + i * 50
        c = OCH if i == 11 else INK
        f.rect(x, 210, 40, 56, stroke=c, lw=1.1)
        if i < 11:
            f.line(x + 46, 228, x + 46, 248, color=LINE, lw=0.9)
    f.t(110, 296, "孟春", 9, BR)
    f.t(110, 312, "日在营室", 9, LG)
    f.t(660, 296, "季冬", 9, OCH)
    f.t(660, 312, "日在婺女", 9, LG)
    f.t(380, 340, "十二个月，十二次", 10, INK)
    f.t(36, 390, "册子上只有格子：一格一月，走完即回原处。", 10, LG, "start")
    f.concl("十二个格子走完，走回原处")
    f.save(OUT)


def f750b():
    f = Fig("律走完十二位，长八寸", "lj750b-lv-dao-da-lv")
    f.t(380, 222, "大吕　八寸", 11, INK)
    for i in range(8):
        x = 160 + i * 55
        c = OCH if i == 7 else INK
        f.rect(x, 240, 55, 34, stroke=c, lw=1.1)
        f.t(x + 27, 290, "%d" % (i + 1), 9, LG)
    f.t(120, 262, "寸", 9, LG)
    f.line(160, 316, 600, 316, color=LINE, lw=0.9)
    f.t(36, 356, "三分益一：自蕤宾上生，非从黄钟直下。", 10, LG, "start")
    f.t(36, 382, "律之生成是一张往返的网，每律有父有子。", 10, LG, "start")
    f.concl("律到最后一位，长八寸")
    f.save(OUT)


def f751b():
    f = Fig("四候由远而近", "lj751b-si-hou-you-yuan-er-jin")
    f.line(200, 150, 200, 322, color=LINE, lw=1.0, dash="5 4")
    f.t(200, 140, "家", 10, BR)
    rows = [(168, 400, "雁　转北", "候鸟·最远"),
            (216, 300, "鹊　始巢", "留鸟"),
            (264, 200, "雉　雊", "野禽"),
            (312, 110, "鸡　乳", "家禽·至近")]
    for y, L, name, note in rows:
        f.rect(200, y, L, 16, stroke=INK, lw=1.0)
        f.t(208, y + 40, name, 9, BR, "start")
        f.t(208, y + 54, note, 9, LG, "start")
    f.dot(310, 320, 3.2, OCH)
    f.t(36, 396, "由野而家，由远而近：观物有次第，不是罗列。", 10, LG, "start")
    f.concl("冬之末，四候全是动")
    f.save(OUT)


def f752b():
    f = Fig("一季三室，最后走到东偏", "lj752b-yi-jian-wu-san-wei")
    f.t(206, 178, "孟冬", 9, BR)
    f.t(380, 178, "仲冬", 9, BR)
    f.t(553, 178, "季冬", 9, OCH)
    f.rect(120, 190, 520, 140, stroke=INK, lw=1.1)
    f.line(293, 190, 293, 330, color=INK, lw=0.9)
    f.line(467, 190, 467, 330, color=INK, lw=0.9)
    f.rect(467, 190, 173, 140, stroke=OCH, lw=1.2)
    f.t(206, 266, "左个", 10, INK)
    f.t(380, 266, "大室", 10, INK)
    f.t(553, 266, "右个", 10, INK)
    f.t(206, 352, "西偏", 9, BR)
    f.t(553, 352, "东偏", 9, OCH)
    f.t(380, 352, "北堂之中", 9, LG)
    f.t(36, 396, "九项服用一字不易，只动室与律两格：一季改动有上限。", 10, LG, "start")
    f.concl("一季三月，把一间屋走完")
    f.save(OUT)


def f753b():
    f = Fig("礼对恶气，用的是送客之礼", "lj753b-yi-song-dai-zhu")
    f.rect(120, 180, 520, 210, stroke=LINE, lw=1.0, dash="6 5")
    f.t(618, 370, "下及庶人", 9, LG, "end")
    f.rect(296, 258, 48, 44, stroke=OCH, lw=1.2)
    f.t(398, 310, "寒气·土牛", 9, BR, "start")
    f.arr(316, 256, 316, 196, BR, 1.0)
    f.arr(292, 280, 190, 280, BR, 1.0)
    f.arr(348, 280, 452, 280, BR, 1.0)
    f.arr(320, 304, 320, 360, BR, 1.0)
    f.t(320, 172, "送", 12, INK)
    f.t(36, 396, "不斩尽，只出境：四边各设一关，礼送寒气出门。", 10, LG, "start")
    f.concl("送，不是赶")
    f.save(OUT)


def f754b():
    f = Fig("一命两季：冬为鹰，春为鸠", "lj754b-yi-ming-liang-ji")
    f.line(300, 136, 300, 372, color=LINE, lw=1.0)
    f.dot(300, 190, 5.0, INK)
    for y in (182, 190, 198):
        f.line(312, y, 336, y, color=INK, lw=1.0)
    f.t(348, 186, "冬·鹰", 10, INK, "start")
    f.t(348, 204, "杀气当极", 9, LG, "start")
    f.t(300, 254, "同一命", 11, OCH)
    f.ring(300, 330, 9, OCH, 1.2)
    f.t(348, 326, "春·鸠", 10, INK, "start")
    f.t(348, 344, "化", 9, LG, "start")
    f.t(36, 396, "礼所记不是「什么鸟何时来」，是「这条命此时是什么」。", 10, LG, "start")
    f.concl("杀气到顶，鹰是最猛的那一下")
    f.save(OUT)


def f755b():
    f = Fig("先祭其宗，后祭其佐", "lj755b-xian-zong-hou-zuo")
    f.ring(380, 152, 16, OCH, 1.3)
    f.t(380, 122, "宗·帝", 9, BR)
    for x in (280, 380, 480):
        f.line(380, 168, x, 282, color=LINE, lw=0.9, dash="4 3")
        f.dot(x, 288, 4.5, INK)
    f.t(280, 318, "句芒", 9, LG)
    f.t(380, 318, "司命", 9, LG)
    f.t(480, 318, "风师", 9, LG)
    f.t(380, 350, "佐·属神", 10, INK)
    f.t(36, 396, "孟月祭正神，季月祭配神：祭有先后，不在一次全上。", 10, LG, "start")
    f.concl("一年之祭，到最后才轮到下属")
    f.save(OUT)


def f756b():
    f = Fig("一个「亲」字，定一件事的轻重", "lj756b-qin-zi-ding-qing-zhong")
    f.t(150, 168, "尝麻", 9, BR, "end")
    f.rect(200, 154, 420, 16, stroke=INK, lw=1.0)
    f.t(150, 228, "尝稻", 9, BR, "end")
    f.rect(200, 214, 420, 16, stroke=INK, lw=1.0)
    f.t(150, 288, "尝鱼", 9, OCH, "end")
    f.rect(200, 274, 240, 16, stroke=OCH, lw=1.3)
    f.t(456, 288, "天子亲往", 10, OCH, "start")
    f.t(36, 358, "前二者常，此独加「亲」：事便重了一等。", 10, LG, "start")
    f.t(36, 384, "取其时之极美者，先荐寝庙。", 10, LG, "start")
    f.concl("轻重常在一个字的有无上")
    f.save(OUT)


def f757b():
    f = Fig("冰厚到心里，才叫腹坚", "lj757b-bing-hou-dao-xin")
    f.t(380, 172, "厚", 9, OCH)
    f.rect(250, 182, 260, 168, stroke=INK, lw=1.2)
    f.rect(264, 196, 232, 140, fill=LINE, stroke=BR, lw=0.9)
    f.line(380, 182, 380, 198, color=OCH, lw=1.8)
    f.t(380, 274, "腹", 12, INK)
    f.t(96, 262, "水泽", 9, LG, "start")
    f.t(96, 284, "外", 9, LG, "start")
    f.t(546, 262, "冰", 9, BR, "start")
    f.t(36, 396, "不是面上结一层，是里外都实：一泄（723）一坚（757），冬之两面。", 10, LG, "start")
    f.concl("「方盛」是未极，「腹坚」才是实")
    f.save(OUT)


def f758b():
    f = Fig("冰一入，种就出", "lj758b-yi-jin-yi-chu")
    f.rect(330, 232, 100, 76, stroke=INK, lw=1.1)
    f.t(380, 330, "库", 9, BR)
    f.arr(150, 270, 318, 270, INK, 1.0)
    f.t(176, 254, "冰入", 10, INK, "start")
    f.arr(446, 270, 616, 270, OCH, 1.2)
    f.t(470, 254, "种出", 10, OCH, "start")
    f.line(90, 350, 670, 350, color=LINE, lw=0.9)
    f.t(36, 392, "先计耦耕（人），后修耒耜（器）：岁末不是收，是转。", 10, LG, "start")
    f.concl("一进一出：闭藏不是停工，是把活交给时间")
    f.save(OUT)


for fn in (f749b, f750b, f751b, f752b, f753b, f754b, f755b, f756b, f757b, f758b):
    fn()
print("fig done 10")
