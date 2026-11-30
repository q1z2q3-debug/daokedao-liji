# -*- coding: utf-8 -*-
"""v0.1.153 批（LJ1290-LJ1298）图二·义理图"""
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, INK, OCH, BR, LG, LINE, P

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"
os.makedirs(OUT, exist_ok=True)


def f1290b():
    f = Fig("三爵三容：一升一降", "lj1290b-san-jue")
    ys = [116, 186, 256]
    labs = ["一爵・色洒如也", "二爵・言言斯", "三爵・油油以退"]
    for i, (y, lab) in enumerate(zip(ys, labs)):
        cx = 300
        f.rect(cx - 46, y, 92, 34, stroke=INK if i < 2 else OCH, lw=0.9)
        f.line(cx - 32, y + 34, cx - 32, y + 46, INK, 0.9)
        f.line(cx + 32, y + 34, cx + 32, y + 46, INK, 0.9)
        f.line(cx - 32, y + 14, cx + 32, y + 14, LG, 0.7)
        f.t(cx, y + 28, ["一", "二", "三"][i], 12, INK)
        f.t(cx + 66, y + 24, lab, 9, BR if i < 2 else OCH, 'start')
    f.line(300, 92, 300, 116, BR, 0.9)
    f.line(300, 150, 300, 186, BR, 0.9)
    f.line(300, 220, 300, 256, BR, 0.9)
    f.arr(262, 290, 262, 360, OCH, 1.2)
    f.t(196, 330, "退", 10, OCH)
    f.rect(120, 352, 120, 40, stroke=OCH, lw=1.0)
    f.t(180, 377, "取屦・隐辟", 9, OCH)
    f.t(560, 130, "受爵", 10, LG)
    f.line(540, 136, 512, 136, LG, 0.8)
    f.t(560, 200, "卒爵而俟", 10, LG)
    f.line(540, 206, 470, 206, LG, 0.8)
    f.t(380, 300, "", 9, LG)
    f.concl("三爵之容一升一降：敬在始，悦在中，退在终")
    f.save(OUT)


def f1291b():
    f = Fig("尊有位：最淡者居上", "lj1291b-zun-wei")
    f.rect(280, 100, 110, 22, stroke=BR, lw=1.0)
    f.t(335, 115, "玄酒", 9, INK)
    f.rect(262, 126, 146, 72, stroke=INK, lw=0.9)
    f.rect(262, 126, 146, 16, stroke=LG, lw=0.7)
    f.t(335, 176, "酒", 10, INK)
    f.arr(408, 150, 520, 150, BR, 0.9)
    f.t(464, 138, "面尊", 8, LG)
    f.dot(548, 150, 6.5, LG)
    f.t(548, 176, "君", 9, LG)
    f.line(262, 210, 408, 210, LG, 0.8)
    f.t(335, 232, "君尊面向君・自尊", 9, LG)
    for cx, name, feet in [(300, "棜", False), (470, "禁", True)]:
        f.rect(cx - 38, 288, 76, 40, stroke=INK, lw=0.9)
        f.rect(cx - 38, 288, 76, 12, stroke=BR, lw=0.8)
        if feet:
            f.line(cx - 22, 328, cx - 22, 348, INK, 0.9)
            f.line(cx + 22, 328, cx + 22, 348, INK, 0.9)
        f.t(cx, 278, name, 9, BR)
        f.t(cx, 372, "大夫" if not feet else "士", 9, LG)
    f.t(385, 250, "侧尊：偶而不孤", 9, LG)
    f.concl("尊无二上：玄酒最淡而居上，故礼之尊不在厚味")
    f.save(OUT)


def f1292b():
    f = Fig("冠之三段：古、饰、素", "lj1292b-guan-san-duan")
    xs = [110, 300, 490]
    names = ["始冠", "常服", "丧变"]
    subs = ["缁布冠・冠而敝之", "玄冠・缨色即等", "缟冠・玄武不纯吉"]
    for i, x in enumerate(xs):
        f.rect(x, 108, 160, 250, stroke=INK if i != 2 else LG, lw=0.9)
        f.rect(x + 40, 148, 80, 40, stroke=INK, lw=0.9)
        if i == 0:
            f.line(x + 60, 148, x + 60, 132, BR, 0.8)
            f.line(x + 100, 148, x + 100, 132, BR, 0.8)
            f.line(x + 40, 148, x + 40, 200, LG, 0.6, '')
            f.line(x + 26, 196, x + 44, 214, OCH, 1.2)
            f.line(x + 44, 196, x + 26, 214, OCH, 1.2)
            f.t(x + 80, 248, "敝之", 8, OCH)
        elif i == 1:
            f.line(x + 62, 148, x + 62, 130, OCH, 1.0)
            f.line(x + 98, 148, x + 98, 130, OCH, 1.0)
            for k in range(3):
                f.dot(x + 62 + k * 18, 124, 2.6, OCH)
            f.t(x + 80, 246, "朱・缋・丹・綦", 8, BR)
        else:
            f.rect(x + 40, 148, 80, 12, stroke=BR, lw=0.9)
            f.t(x + 80, 140, "武", 8, BR)
            f.t(x + 80, 246, "素而不饰", 8, LG)
        f.t(x + 80, 222, names[i], 12, INK)
        f.t(x + 80, 272, subs[i], 9, BR)
        f.t(x + 80, 310, ["初加用古", "成人以饰", "丧则去饰"][i], 9, LG)
    f.arr(272, 232, 296, 232, BR, 0.8)
    f.arr(462, 232, 486, 232, BR, 0.8)
    f.concl("一顶冠把一生分成三段：始以古、常以饰、丧以素")
    f.save(OUT)


def f1293b():
    f = Fig("三减三由：緌,属武,大帛", "lj1293b-san-jian-guan")
    rows = [(126, "五十不散送", "老", 44), (200, "亲没不髦", "丧", 28), (274, "大帛不緌", "凶", 12)]
    for y, lab, why, w in rows:
        f.rect(96, y, 56, 40, stroke=INK, lw=0.9)
        f.t(124, y + 26, "冠", 9, INK)
        f.line(152, y + 12, 152 + w, y + 12, BR, 1.2)
        f.line(152 + w, y + 12, 152 + w, y + 28, BR, 1.0)
        f.t(150 + w + 8, y + 26, why, 9, OCH, 'start')
        f.t(300, y + 26, lab, 10, BR, 'start')
        f.line(96, y + 56, 620, y + 56, LG, 0.6)
    f.t(380, 344, "緌愈短，由愈重：老、丧、凶", 10, BR)
    f.t(380, 374, "闲者罚之，齿者辱之，各有其减", 10, LG)
    f.concl("礼之减法皆有由：减的不是饰，是身份")
    f.save(OUT)


def f1294b():
    f = Fig("深衣之数：五处皆可量", "lj1294b-shen-yi-zhi-shu")
    f.path("M 300,104 L 460,104 L 486,404 L 274,404 Z", stroke=INK, lw=0.9)
    f.line(300, 104, 300, 404, LG, 0.6)
    f.line(460, 104, 460, 404, LG, 0.6)
    f.line(300, 104, 460, 104, OCH, 1.6)
    f.t(380, 96, "袷二寸", 9, OCH)
    f.line(300, 200, 460, 200, BR, 0.9)
    f.t(380, 190, "要 七尺二寸", 9, BR)
    f.line(274, 404, 486, 404, OCH, 1.6)
    f.t(380, 424, "齐 丈四尺四寸", 9, OCH)
    f.t(508, 130, "三袪", 9, BR, 'start')
    f.t(508, 266, "衽当旁", 9, BR, 'start')
    f.t(508, 386, "缘寸半", 9, BR, 'start')
    f.line(504, 130, 470, 126, LG, 0.7)
    f.line(504, 266, 486, 262, LG, 0.7)
    f.line(504, 386, 486, 382, LG, 0.7)
    f.t(96, 176, "袪　尺二寸", 9, LG, 'start')
    f.t(96, 206, "袂可回肘", 9, LG, 'start')
    f.t(96, 232, "　二尺二寸", 9, LG, 'start')
    f.t(96, 268, "要　七尺二寸", 9, BR, 'start')
    f.t(96, 296, "齐　丈四尺四寸", 9, OCH, 'start')
    f.concl("三袪、倍要、袷袪缘——礼把合身写成了算术")
    f.save(OUT)


def f1295b():
    f = Fig("三不入：色、露、亵", "lj1295b-san-bu-ru")
    rows = [(120, "非列采", "色不正", 0), (204, "振絺绤", "形太露", 1), (288, "表裘", "衣太亵", 2)]
    for y, lab, why, k in rows:
        f.rect(120, y, 26, 76, stroke=INK, lw=0.9)
        f.rect(336, y, 26, 76, stroke=INK, lw=0.9)
        f.line(146, y, 336, y, LG, 0.6, '')
        f.line(146, y + 76, 336, y + 76, LG, 0.6)
        f.t(231, y + 18, "公门", 9, BR)
        f.line(198, y + 34, 264, y + 68, OCH, 1.4)
        f.line(264, y + 34, 198, y + 68, OCH, 1.4)
        f.t(380, y + 30, lab, 10, BR, 'start')
        f.t(380, y + 56, why, 9, LG, 'start')
    f.t(231, 382, "三者皆须「表之乃出」", 9, LG)
    f.concl("公门先管的是能不能进——礼在门限上最硬")
    f.save(OUT)


def f1296b():
    f = Fig("一衣四名：絮之新旧与里之有无", "lj1296b-si-ming")
    cells = [(100, "茧", "纊・新绵", 4), (270, "袍", "缊・旧絮", 2), (440, "絅", "襌・无里", 0), (610, "褶", "帛・无著", 1)]
    for x, name, sub, n in cells:
        f.rect(x - 60, 140, 120, 130, stroke=INK, lw=0.9)
        for i in range(n):
            f.line(x - 52, 168 + i * 30, x + 52, 168 + i * 30, LG, 0.7)
        if n == 0:
            f.line(x - 52, 200, x + 52, 200, BR, 0.7, '')
            f.t(x, 220, "无里", 8, BR)
        f.t(x, 156, "衣", 8, LG)
        f.t(x, 292, name, 13, INK)
        f.t(x, 314, sub, 8, BR)
    f.line(352, 120, 352, 300, LG, 0.6)
    f.line(522, 120, 522, 300, LG, 0.6)
    f.t(380, 350, "以新旧分者二，以有无分者二", 10, BR)
    f.t(380, 378, "名不是修辞，是把差别钉住", 10, LG)
    f.concl("同是衣中层物，四名各指一端——先正名，才谈合礼")
    f.save(OUT)


def f1297b():
    f = Fig("一日二服：朔毕乃朝", "lj1297b-yi-ri-er-fu")
    f.line(206, 170, 300, 170, LG, 1.0)
    f.line(300, 170, 330, 170, LG, 1.0)
    f.line(426, 170, 540, 170, LG, 1.0)
    f.rect(110, 136, 96, 68, stroke=INK, lw=0.9)
    f.t(158, 178, "皮弁", 10, INK)
    f.t(158, 126, "告朔", 9, BR)
    f.line(300, 132, 300, 208, OCH, 1.4)
    f.t(300, 224, "卒朔", 9, OCH)
    f.rect(330, 136, 96, 68, stroke=INK, lw=0.9)
    f.t(378, 178, "朝服", 10, INK)
    f.t(378, 126, "视朝", 9, BR)
    f.rect(540, 136, 96, 68, stroke=OCH, lw=0.9)
    f.t(588, 178, "布衣", 10, OCH)
    f.t(588, 126, "国未道", 9, OCH)
    f.arr(438, 170, 528, 170, LG, 0.9)
    f.t(486, 158, "不充其服", 8, LG)
    f.line(300, 236, 300, 300, BR, 0.0, '')
    f.t(230, 300, "常：事各服其服", 10, BR, 'start')
    f.t(230, 330, "变：国不合道，则减其服", 10, BR, 'start')
    f.t(230, 372, "一日常，一变局，礼皆有界", 10, LG, 'start')
    f.concl("服随事转亦随国减——正服可以让位于国势")
    f.save(OUT)


def f1298b():
    f = Fig("一许一不许：界在人亦在事", "lj1298b-yi-xu-yi-bu")
    f.rect(96, 110, 260, 240, stroke=INK, lw=0.9)
    f.rect(424, 110, 260, 240, stroke=BR, lw=0.9)
    for i in range(4):
        for j in range(2):
            if (i + j) % 2 == 0:
                f.rect(150 + i * 26, 150 + j * 26, 26, 26, stroke=INK, lw=0.8, fill=INK)
            else:
                f.rect(150 + i * 26, 150 + j * 26, 26, 26, stroke=INK, lw=0.8)
    f.t(226, 140, "黼裘", 11, BR)
    f.t(226, 250, "君・誓狝", 10, INK)
    f.t(226, 276, "许", 10, OCH)
    f.t(226, 306, "秋田誓众，须威", 9, LG)
    f.rect(500, 150, 108, 52, stroke=BR, lw=0.9)
    f.t(554, 182, "大裘", 11, BR)
    f.t(554, 250, "天子・郊天", 10, INK)
    f.line(536, 274, 572, 300, OCH, 1.6)
    f.line(572, 274, 536, 300, OCH, 1.6)
    f.t(554, 322, "诸侯服之则僭", 9, OCH)
    f.line(390, 100, 390, 360, LG, 0.8)
    f.t(390, 384, "唯君", 9, BR)
    f.t(160, 372, "许", 12, OCH, 'start')
    f.t(440, 372, "禁", 12, OCH, 'start')
    f.concl("礼给一事配一服：许的是誓狝，禁的是郊天")
    f.save(OUT)


for fn in [f1290b, f1291b, f1292b, f1293b, f1294b, f1295b, f1296b, f1297b, f1298b]:
    fn()
print("figs done")
