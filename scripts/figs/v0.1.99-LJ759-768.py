# -*- coding: utf-8 -*-
"""v0.1.99 批（LJ759-LJ768）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


def f759b():
    f = Fig("一年之乐，以罢为礼", "lj759b-yi-ba-wei-li")
    f.line(130, 260, 610, 260, color=LINE, lw=1.0)
    for x, name in ((250, "季春"), (420, "仲秋"), (556, "季冬")):
        f.ring(x, 260, 14, INK, 1.1)
        f.t(x, 302, name, 9, BR)
        f.t(x, 320, "合乐", 9, LG)
    f.line(600, 240, 600, 280, color=OCH, lw=1.8)
    f.t(620, 264, "罢", 11, OCH, "start")
    f.path("M 600 232 Q 420 196 250 232", stroke=LINE, lw=1.0, dash="5 4")
    f.t(420, 188, "来年复起", 9, LG)
    f.t(36, 396, "用尽即止，才叫礼：罢是礼的一部分，不是乐的失败。", 10, LG, "start")
    f.concl("罢是歇，不是废")
    f.save(OUT)


def f760b():
    f = Fig("一物两名：薪与柴", "lj760b-xin-chai-liang-ming")
    f.line(160, 320, 620, 320, color=LINE, lw=1.0)
    for x, h, n in ((240, 96, "大"), (310, 74, "中"), (378, 52, "小")):
        f.line(x, 320, x, 320 - h, color=INK, lw=1.6)
        f.t(x, 320 - h - 10, n, 9, LG)
    f.t(300, 346, "薪·可析·炊爨", 9, BR)
    for i in range(5):
        x = 470 + i * 22
        f.line(x, 320, x, 240, color=INK, lw=1.0)
    f.line(470, 296, 566, 296, color=BR, lw=1.0)
    f.line(470, 268, 566, 268, color=BR, lw=1.0)
    f.t(518, 346, "柴·合束·燎", 9, OCH)
    f.t(36, 396, "同出山林，同是木头：按用法分两名，按等第收一份。", 10, LG, "start")
    f.concl("不是见柴就收，是按等收")
    f.save(OUT)


def f761b():
    f = Fig("日、月、星皆周匝于故处", "lj761b-san-zhe-gui-wei")
    for y, x0, name in ((170, 240, "日·次"), (230, 190, "月·纪"), (290, 140, "星·天")):
        f.line(x0, y, 620, y, color=INK, lw=1.0)
        f.t(x0 - 14, y + 4, name, 9, BR, "end")
    f.line(620, 156, 620, 304, color=OCH, lw=1.6)
    f.t(620, 144, "故处", 9, OCH)
    f.t(380, 340, "三者不同步，而皆归原处", 10, INK)
    f.t(36, 396, "穷不是用完，是走完一圈、回到起点。", 10, LG, "start")
    f.concl("穷不是尽，是绕回原处")
    f.save(OUT)


def f762b():
    f = Fig("岁且更始：专而农民，毋有所使", "lj762b-wu-shi-zhi-shi")
    f.line(380, 130, 380, 384, color=LINE, lw=1.0)
    f.rect(330, 200, 100, 110, stroke=LINE, lw=1.0, dash="5 4")
    f.t(380, 260, "农", 12, INK)
    f.t(380, 340, "毋使", 11, OCH)
    f.t(446, 260, "一段不许动", 9, LG, "start")
    f.t(36, 396, "徭役之，则志散失业：扰的不是工，是志。", 10, LG, "start")
    f.concl("不使，就是最大的使")
    f.save(OUT)


def f763b():
    f = Fig("国典六，一年一修", "lj763b-liu-dian-yi-xiu")
    f.rect(290, 158, 170, 216, stroke=INK, lw=1.1)
    names = ("治", "教", "礼", "政", "刑", "事")
    for i in range(1, 6):
        f.line(290, 158 + i * 36, 460, 158 + i * 36, color=LINE, lw=0.9)
    for i, n in enumerate(names):
        f.t(306, 182 + i * 36, n + "典", 10, INK, "start")
    f.arr(520, 356, 520, 176, OCH, 1.2)
    f.t(536, 300, "来岁之宜", 9, OCH, "start")
    f.t(36, 396, "岁终主在修不在立：法还是那些法，只校一遍。", 10, LG, "start")
    f.concl("一年一修，修而后待")
    f.save(OUT)


def f764b():
    f = Fig("先排后赋，赋不平均按等", "lj764b-xian-pai-hou-fu")
    for x, h, name in ((250, 76, "大国"), (390, 56, "中国"), (530, 38, "小国")):
        f.rect(x - 40, 290 - h, 80, h, stroke=INK, lw=1.0)
        f.line(x, 290, x, 344, color=BR, lw=0.9)
        f.t(x - 48, 272, name, 9, BR, "end")
        f.t(x, 286 - h, "出多" if h > 60 else ("出少" if h < 45 else "出中"), 9, LG)
    f.line(250, 344, 530, 344, color=INK, lw=1.2)
    f.dot(390, 344, 3.2, OCH)
    f.t(390, 372, "共皇天上帝社稷之飨", 9, BR)
    f.t(36, 396, "次序不定，东西分不下去；位定了，量自然出来。", 10, LG, "start")
    f.concl("赋不是平均，是按等")
    f.save(OUT)


def f765b():
    f = Fig("共的范围有两层", "lj765b-liang-ceng-zhi-gong")
    f.ring(380, 250, 110, INK, 1.1)
    f.ring(380, 250, 55, OCH, 1.3)
    f.t(380, 158, "天下·皇天社稷", 9, BR)
    f.t(380, 254, "同姓·寝庙", 10, INK)
    f.t(36, 396, "皇天社稷与天下共，寝庙先王与同姓共：祭的对象定出贡的人。", 10, LG, "start")
    f.concl("圈外的人，不必出这份")
    f.save(OUT)


def f766b():
    f = Fig("按土田之数赋牺牲，细到庶民", "lj766b-xi-dao-shu-min")
    f.rect(270, 190, 210, 150, stroke=INK, lw=1.1)
    f.line(340, 190, 340, 340, color=LINE, lw=0.9)
    f.line(410, 190, 410, 340, color=LINE, lw=0.9)
    f.line(270, 240, 480, 240, color=LINE, lw=0.9)
    f.line(270, 290, 480, 290, color=LINE, lw=0.9)
    f.dot(305, 215, 2.6, BR)
    f.dot(445, 265, 2.6, BR)
    f.t(375, 366, "庶民受田", 9, BR)
    f.rect(556, 200, 44, 44, stroke=INK, lw=1.0)
    f.rect(556, 262, 30, 30, stroke=OCH, lw=1.2)
    f.t(600, 226, "采地·大", 9, LG, "start")
    f.t(600, 282, "采地·小", 9, OCH, "start")
    f.t(36, 396, "有采地按采地，无采地按受田：两条路都要有。", 10, LG, "start")
    f.concl("越散的神，越要靠细账供")
    f.save(OUT)


def f767b():
    f = Fig("九州之民，各献其力", "lj767b-min-li-wei-chu")
    f.rect(140, 170, 480, 170, stroke=INK, lw=1.0)
    for i in range(4):
        for j in range(6):
            f.dot(200 + j * 70, 202 + i * 32, 2.8, BR)
    f.t(380, 162, "天下九州之民", 9, LG)
    f.line(380, 340, 380, 396, color=OCH, lw=1.6)
    f.t(380, 412, "力", 11, OCH)
    f.t(36, 380, "", 9, LG, "start")
    f.concl("一切祭品，最后的出处是民力")
    f.save(OUT)


def f768b():
    f = Fig("一令三报：天、地、人各得其一", "lj768b-yi-ling-san-bao")
    rows = ((160, "天　白露蚤降"), (240, "地　介虫为妖"), (320, "人　四鄙入保"))
    for y, name in rows:
        c = OCH if name.startswith("人") else INK
        f.rect(180, y, 440, 60, stroke=c, lw=1.1)
        f.t(200, y + 36, name, 10, c, "start")
    f.dot(540, 190, 2.6, BR)
    f.dot(566, 190, 2.6, BR)
    f.dot(592, 190, 2.6, BR)
    for i, x in enumerate((540, 566, 592)):
        f.ring(x, 270, 4, BR, 1.0)
    f.rect(560, 340, 30, 26, stroke=BR, lw=1.0)
    f.t(36, 396, "灾不在有无，在迟早：该迟的早了，就是警报。", 10, LG, "start")
    f.concl("三报落在天、地、人，最后一报最重")
    f.save(OUT)


for fn in (f759b, f760b, f761b, f762b, f763b, f764b, f765b, f766b, f767b, f768b):
    fn()
print("fig done 10")
