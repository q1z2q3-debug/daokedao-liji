# -*- coding: utf-8 -*-
"""v0.1.75 批（LJ519–LJ528）图二·义理图：手写 SVG 760×540"""
import os, sys

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


# 519 百里为量：一条百单位之带，三十封闭、七十尚余
def f519():
    f = Fig("百里为量", "lj519b-bai-li-wei-liang")
    f.t(380, 116, "一州方千里 ＝ 百里之方百", 10, LG)
    f.rect(130, 190, 420, 30, stroke=BR, fill=P)
    f.line(256, 190, 256, 220, OCH, 1.6)
    for i in range(1, 10):
        x = 130 + i * 42
        f.line(x, 190, x, 200, LINE, 0.7)
    f.t(193, 210, "三十", 10, INK)
    f.t(403, 210, "七十", 10, INK)
    f.t(193, 176, "封三十国（公）", 9, LG)
    f.t(403, 176, "其馀七十：待封待禄", 9, LG)
    f.t(380, 268, "每格十里之方，十格为百里", 9, LG)
    f.t(380, 380, "封不尽其数，留七十以待用", 10, LG)
    f.concl("先有其数，后有封国：百中取三十，七十不为空")
    f.save(OUT)


# 520 大小折算：七×七为四十九，两国九十八余二
def f520():
    f = Fig("大小折算", "lj520b-da-xiao-zhi-deng")
    # 左：七×七网格
    n, s0 = 7, 24
    f.rect(110, 152, n * s0, n * s0, stroke=BR, fill=P)
    for i in range(1, n):
        f.line(110 + i * s0, 152, 110 + i * s0, 152 + n * s0, LINE, 0.8)
        f.line(110, 152 + i * s0, 110 + n * s0, 152 + i * s0, LINE, 0.8)
    f.t(194, 396, "七十里之国＝七×七＝四十九个十里方", 10, INK)
    # 右：两国九十八，余二
    f.arr(286, 236, 348, 236, BR, 0.9)
    for i in range(2):
        yy = 152 + i * 62
        f.rect(360, yy, 178, 52, stroke=BR, fill=P)
        f.t(449, yy + 32, "一国 四十九", 10, LG)
    f.rect(552, 274, 34, 34, stroke=LINE, fill=P, dash="3,3")
    f.t(569, 320, "余二", 9, LG)
    f.t(470, 132, "两国合九十八", 9, LG)
    f.t(380, 372, "以百为单位，则异等之国可加可减", 10, LG)
    f.concl("折成同一单位，异等乃可并计：二十九个百里又四十个十里方")
    f.save(OUT)


# 521 下多上少：三级柱，数愈下而愈多
def f521():
    f = Fig("下多上少", "lj521b-xiao-guo-zhi-shu")
    for (x, h, lab, num) in ((170, 60, "大国", "30"), (300, 120, "次国", "60"), (430, 180, "小国", "120")):
        f.rect(x, 380 - h, 60, h, stroke=BR, fill=P)
        f.t(x + 30, 380 - h - 10, num, 11, INK)
        f.t(x + 30, 396, lab, 10, LG)
    f.line(140, 380, 540, 380, BR, 1.0)
    f.t(380, 130, "国愈小，其数愈多；其土相若", 10, LG)
    f.t(380, 420, "四国当一，百二十国当三十个百里方", 9, LG)
    f.concl("上少下多，是为金字塔；土不加而国增，封建之常态")
    f.save(OUT)


# 522 赏罚一池：间田居中，削入赏出
def f522():
    f = Fig("赏罚一池", "lj522b-jian-tian-you-gui")
    f.rect(280, 180, 160, 120, stroke=BR, fill=P)
    f.t(360, 208, "间田", 11, INK)
    for r in range(3):
        for c in range(4):
            f.dot(304 + c * 30, 240 + r * 32, 3.2, BR)
    f.t(360, 336, "余十又六十", 9, LG)
    # 左：削地归之
    f.rect(110, 206, 108, 24, stroke=BR, fill=P)
    f.t(164, 222, "削地", 10, INK)
    f.arr(226, 218, 272, 218, OCH, 0.9)
    # 右：有功取之
    f.rect(524, 206, 108, 24, stroke=BR, fill=P)
    f.t(578, 222, "赏田", 10, INK)
    f.arr(444, 218, 516, 218, OCH, 0.9)
    # 上：山泽不封
    f.path("M 320 150 L 344 110 L 368 150 Z", stroke=BR, fill=P, lw=1.0)
    f.path("M 386 150 Q 402 128 418 150", stroke=BR, fill=P, lw=1.0)
    f.xmark(344, 168, 5, OCH)
    f.t(462, 140, "名山大泽不以封", 9, LG, 'start')
    f.concl("赏自此出，罚归于此：一池周转，总数不失")
    f.save(OUT)


# 523 内外之别：同法而数异，差三倍
def f523():
    f = Fig("内外之别", "lj523b-nei-wai-zhi-bie")
    f.line(380, 110, 380, 420, LINE, 1.0)
    f.t(200, 122, "畿外（九州之一州）", 10, LG)
    f.t(560, 122, "畿内（王畿千里）", 10, LG)
    k = 1.3
    for i, (lab, v, v2) in enumerate((("百里", 30, 9), ("七十里", 60, 21), ("五十里", 120, 63))):
        y = 168 + i * 74
        f.t(96, y + 15, lab, 9, LG, 'end')
        f.rect(100, y, v * k, 22, stroke=BR, fill=P)
        f.t(100 + v * k + 8, y + 15, str(v), 9, INK, 'start')
        f.rect(410, y, v2 * k, 22, stroke=OCH, fill=P, lw=1.0)
        f.t(410 + v2 * k + 8, y + 15, str(v2), 9, INK, 'start')
    f.t(380, 396, "畿外封多而余少；畿内封少而余多", 10, LG)
    f.concl("同一把尺，两种用心：畿外为封建，畿内供天子")
    f.save(OUT)


# 524 去三存七：三分之一划去，余者授民
def f524():
    f = Fig("去三存七", "lj524b-qu-san-cun-qi")
    f.rect(200, 140, 200, 240, stroke=BR, fill=P)
    f.line(200, 220, 400, 220, LINE, 1.0)
    f.line(200, 300, 400, 300, LINE, 1.0)
    # 上一条斜划去
    f.line(206, 214, 394, 146, OCH, 1.4)
    f.line(206, 146, 394, 214, OCH, 1.4)
    f.t(300, 258, "授民", 11, INK)
    f.t(300, 340, "授民", 11, INK)
    f.t(300, 128, "七类去一：山陵 林麓 川泽 沟渎 城郭 宫室 涂巷", 9, LG)
    f.t(430, 200, "去者不止山水", 9, LG, 'start')
    f.t(430, 216, "沟渎 城郭 宫室 涂巷", 9, LG, 'start')
    f.t(300, 412, "九十亿亩 → 六十亿亩", 11, INK)
    f.t(380, 394, "", 9, LG)
    f.concl("总土九十亿，去其三之一，实田六十亿：方是国土，亩是生计")
    f.save(OUT)


# 525 逐级倍之：六阶递升，倍与四与十
def f525():
    f = Fig("逐级倍之", "lj525b-shi-bei-er-shang")
    rows = (("下士", 9, 70), ("中士", 18, 104), ("上士", 36, 138),
            ("下大夫", 72, 172), ("卿", 288, 206), ("君", 2880, 246))
    for i, (lab, v, ln) in enumerate(rows):
        y = 352 - i * 44
        f.t(96, y + 15, lab, 10, LG, 'end')
        f.rect(104, y, ln, 20, stroke=(OCH if i == 5 else BR), fill=P)
        f.t(104 + ln + 10, y + 15, str(v), 10, INK, 'start')
    f.arc = None
    f.t(430, 150, "卿四倍于大夫", 9, LG, 'start')
    f.t(430, 130, "君十倍于卿", 9, LG, 'start')
    f.concl("禄以人计，逐级倍之；四倍十倍为关节")
    f.save(OUT)


# 526 爵禄分定：爵高而禄平
def f526():
    f = Fig("爵禄分定", "lj526b-san-jian-tang-mu")
    f.rect(150, 130, 96, 130, stroke=BR, fill=P)
    f.t(198, 172, "次国", 11, INK)
    f.t(198, 196, "之君", 11, INK)
    f.t(198, 246, "爵", 10, LG)
    f.rect(150, 280, 96, 96, stroke=BR, fill=P)
    f.t(198, 318, "诸侯", 11, INK)
    f.t(198, 342, "之卿", 11, INK)
    f.t(198, 360, "禄", 10, LG)
    f.rect(330, 180, 96, 120, stroke=OCH, fill=P, lw=1.2)
    f.t(378, 236, "三监", 11, OCH)
    f.t(378, 258, "天子大夫", 9, LG)
    f.arr(430, 236, 486, 180, BR, 0.9)
    f.arr(430, 250, 486, 320, BR, 0.9)
    f.t(560, 168, "爵视次国之君", 9, LG)
    f.t(560, 336, "禄视诸侯之卿", 9, LG)
    f.concl("爵可视其高，禄可比其平：位与食，分而定之")
    f.save(OUT)


# 527 未赐爵视元士：位在上，礼在下
def f527():
    f = Fig("位与礼", "lj527b-wei-ci-jue-shi-yuan-shi")
    f.rect(230, 270, 200, 40, stroke=BR, fill=P)
    f.t(330, 296, "元士之礼制", 10, INK)
    f.rect(230, 190, 200, 40, stroke=BR, fill=P, dash="5,4")
    f.t(330, 216, "世子之位", 10, INK)
    f.arr(200, 300, 200, 214, BR, 1.0)
    f.t(346, 176, "未赐爵，礼视元士", 9, LG)
    f.t(330, 344, "位已继而礼未备：既不空缺，亦不僭越", 9, LG)
    f.rect(500, 200, 130, 96, stroke=BR, fill=P, dash="4,3")
    f.t(565, 236, "大夫之爵", 10, INK)
    f.t(565, 262, "不世", 10, OCH)
    f.t(380, 388, "国可世，爵不可世；禄可传，位不可传", 10, LG)
    f.concl("使以德，爵以功：世禄而不世爵，为贤者留其路")
    f.save(OUT)


# 528 三纲相须：礼六教七政八，点即其数
def f528():
    f = Fig("三纲相须", "lj528b-san-li-zhi-gang")
    rows = (("礼", 6, 120), ("教", 7, 330), ("政", 8, 540))
    for lab, n, x in rows:
        for i in range(n):
            col = i // 4
            row = i % 4
            f.dot(x - 24 + col * 24, 200 + row * 26, 4.0, BR)
        f.rect(x - 56, 172, 112, 136, stroke=LINE, fill="none", lw=0.9)
        f.t(x, 330, "%s · %d" % (lab, n), 11, INK)
    f.t(380, 372, "礼者其节，教者其人，政者其器", 10, LG)
    f.concl("六礼七教八政，数不同而理一贯：制度之立，为行礼成教")
    f.save(OUT)


for fn in (f519, f520, f521, f522, f523, f524, f525, f526, f527, f528):
    fn()
print("built 10 fig svg")
