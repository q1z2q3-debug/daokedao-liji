# -*- coding: utf-8 -*-
import sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def f669():
    f = Fig("备·熟·授", "lj669b-ma-shu-er-yi-shi")
    segs = [("备", 150, 60), ("熟", 260, 130), ("授", 440, 60)]
    for lab, x, w in segs:
        f.rect(x, 170, w, 24, stroke=BR, lw=1.1)
        f.t(x + w / 2, 186, lab, 11, INK)
    f.line(150, 206, 500, 206, color=LINE, lw=1.0)
    f.t(150, 232, "655 备八月", 9, LG, 'start')
    f.t(300, 232, "669 麻始熟", 9, OCH, 'start')
    f.t(470, 232, "665 九月授衣", 9, LG, 'start')
    f.rect(330, 300, 120, 56, stroke=OCH, lw=1.2)
    f.t(390, 322, "秋材", 10, OCH)
    f.t(390, 344, "犬配麻", 9, BR)
    f.concl("尝的不是食，是衣")
    f.save(OUT)


def f670():
    f = Fig("城以护物", "lj670b-wei-cang-bu-wei-shou")
    f.rect(110, 130, 300, 200, stroke=BR, lw=1.3)
    f.t(260, 158, "城郭都邑", 10, BR)
    f.rect(150, 220, 90, 80, stroke=BR, lw=1.1)
    f.t(195, 264, "窦·隋", 9, LG)
    f.rect(270, 230, 60, 60, stroke=BR, lw=1.1)
    f.t(300, 264, "窖·方", 9, LG)
    f.path("M 414 268 L 462 268", stroke=OCH, lw=1.2)
    f.path("M 454 262 L 464 268 L 454 274", stroke=OCH, lw=1.0)
    f.t(438, 252, "物入", 9, OCH)
    f.rect(470, 240, 150, 60, stroke=OCH, lw=1.2)
    f.t(545, 266, "囷仓", 11, OCH)
    f.t(545, 288, "藏", 9, BR)
    f.concl("为民将入物当藏也")
    f.save(OUT)


def f671():
    f = Fig("三级加码", "lj671b-chu-wei-yu-dong")
    bars = [("趣·催", 200, 70), ("务·专", 300, 120), ("多·加", 400, 170)]
    for lab, x, h in bars:
        f.rect(x, 330 - h, 54, h, stroke=BR, lw=1.1)
        f.t(x + 27, 348, lab, 9, BR)
    f.line(180, 330, 480, 330, color=BR, lw=1.1)
    f.t(560, 200, "始为", 10, LG, 'start')
    f.t(560, 224, "御冬之备", 10, OCH, 'start')
    f.line(546, 160, 546, 330, color=LINE, lw=1.0, dash="4,4")
    f.t(380, 396, "收是对外，敛是对内", 9, LG)
    f.concl("一个始字，把秋天变成一场准备")
    f.save(OUT)


def f672():
    f = Fig("接绝续乏", "lj672b-jie-jue-xu-fa")
    f.line(120, 260, 640, 260, color=BR, lw=1.3)
    f.gap(380, 260, 470, 260, half=10)
    f.rect(376, 226, 96, 66, stroke=OCH, lw=1.3)
    f.t(424, 252, "麦", 12, OCH)
    f.t(424, 272, "夏熟", 9, BR)
    f.t(250, 232, "前穀已绝", 9, LG)
    f.t(600, 232, "后穀未登", 9, LG)
    f.t(424, 312, "空档", 9, OCH)
    f.t(120, 340, "疏：绝者断，乏者少；接其断，续其少", 9, LG, 'start')
    f.concl("麦不是一种穀，是一段补丁")
    f.save(OUT)


def f673():
    f = Fig("非也之笔", "lj673b-fei-ye-zhi-bi")
    for r in range(4):
        y = 140 + r * 46
        for k in range(6):
            w = 60 if k < 5 else 30
            f.line(140 + k * 78, y, 140 + k * 78 + w, y, color=LG if r < 3 else BR, lw=1.0)
        f.line(610, y, 640, y, color=LG, lw=1.0)
    f.rect(452, 250, 66, 34, stroke=OCH, lw=1.3)
    f.t(660, 268, "非也", 12, OCH, 'start')
    f.line(548, 268, 646, 268, color=OCH, lw=0.9, dash="3,3")
    f.t(140, 330, "郑引《周语》与《律历志》：水涸当在九月", 9, BR, 'start')
    f.t(140, 356, "八月宿直昴毕，毕主雨，雨气未止", 9, LG, 'start')
    f.concl("注家不是经的辩护人，是经的校对者")
    f.save(OUT)


def f674():
    f = Fig("平有天文", "lj674b-ping-you-tian-ri")
    f.ring(250, 210, 62, BR, 1.3)
    f.path("M 188 210 A 62 62 0 0 1 312 210", stroke=LINE, fill="none", lw=1.0)
    f.line(188, 210, 312, 210, color=BR, lw=1.1)
    f.t(250, 186, "夜", 10, INK)
    f.t(250, 240, "昼", 10, LG)
    f.t(250, 152, "日夜分", 10, OCH)
    f.line(380, 210, 430, 210, color=LINE, lw=1.0, dash="4,4")
    f.rect(440, 180, 190, 40, stroke=OCH, lw=1.3)
    f.t(535, 206, "度量权衡", 11, OCH)
    f.t(250, 316, "一年两日，昼夜相等", 9, BR)
    f.t(535, 316, "于是校器", 9, BR)
    f.concl("公平不是一个态度，是一组数字")
    f.save(OUT)


def f675():
    f = Fig("九环一链", "lj675b-jiu-huan-yi-lian")
    labs = ["轻税", "旅来", "货纳", "民便", "方集", "乡至", "财足", "上用", "事遂"]
    for k in range(9):
        x = 150 + k * 62
        f.ring(x, 220, 17, OCH if k == 0 else BR, 1.2)
        f.t(x, 224, str(k + 1), 9, OCH if k == 0 else INK)
        f.t(x, 262, labs[k], 8, LG)
    f.t(150, 300, "官只做一件：把门开大", 9, BR, 'start')
    f.t(150, 326, "余八环，市场自己走出来", 9, LG, 'start')
    f.concl("少为而多成：政令的力量在于它不做什么")
    f.save(OUT)


def f676():
    f = Fig("数·时·类", "lj676b-shu-shi-lei")
    f.rect(110, 140, 120, 200, stroke=BR, lw=1.2)
    f.rect(300, 168, 100, 172, stroke=BR, lw=1.2)
    f.rect(470, 196, 80, 144, stroke=OCH, lw=1.3)
    f.t(170, 250, "数", 16, INK)
    f.t(170, 280, "天之常", 9, LG)
    f.t(350, 258, "时", 14, INK)
    f.t(350, 284, "月之宜", 9, LG)
    f.t(510, 268, "类", 12, OCH)
    f.t(510, 292, "事之属", 9, LG)
    f.t(380, 372, "由远及近：一步比一步具体", 9, BR)
    f.concl("数对了、时对了，还要看这件事属于哪一类")
    f.save(OUT)


def f677():
    f = Fig("三报之末", "lj677b-san-bao-zhi-mo")
    steps = [("秋雨不降·天", 180, 190), ("草木生荣·地", 300, 145), ("国乃有恐·人", 420, 100)]
    for lab, x, h in steps:
        f.rect(x, 330 - h, 90, h, stroke=OCH if h == 100 else BR, lw=1.3 if h == 100 else 1.1)
        f.t(x + 45, 330 - h + 26, lab.split("·")[0], 9, BR)
        f.t(x + 45, 330 - h + 46, lab.split("·")[1], 9, LG)
    f.path("M 514 250 Q 556 238 588 234", stroke=OCH, lw=1.0, dash="3,3")
    f.t(604, 234, "讹", 12, OCH)
    f.t(380, 396, "火没烧，讹烧了", 9, LG)
    f.concl("灾的最后一站是传言")
    f.save(OUT)


def f678():
    f = Fig("同令异灾", "lj678b-tong-ling-yi-hai")
    f.rect(300, 100, 160, 40, stroke=OCH, lw=1.3)
    f.t(380, 126, "夏令", 12, OCH)
    f.line(380, 140, 380, 172, color=OCH, lw=1.1)
    f.rect(120, 180, 220, 170, stroke=BR, lw=1.1)
    f.rect(420, 180, 220, 170, stroke=BR, lw=1.1)
    f.t(230, 210, "孟秋", 10, LG)
    f.t(230, 240, "火灾·疟疾", 10, INK)
    f.t(530, 210, "仲秋", 10, LG)
    f.t(530, 240, "旱·不藏·复生", 10, INK)
    f.t(230, 300, "天、人", 9, BR)
    f.t(530, 300, "天、地", 9, BR)
    f.t(380, 396, "灾不是令自带的，是令与月相薄而生", 9, LG)
    f.concl("同一令，不同月，其灾不同：记的不是因果，是相遇")
    f.save(OUT)


for fn in (f669, f670, f671, f672, f673, f674, f675, f676, f677, f678):
    fn()
print("fig ok")
