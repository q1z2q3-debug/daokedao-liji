# -*- coding: utf-8 -*-
"""v0.1.144 批（LJ1201-LJ1210）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "assets", "fig")


def f1201b():
    f = Fig("四种「不许」，界限自成", "lj1201b-bu-gan-yong")
    rows = [("衣衾簟席枕几", "不传"), ("杖屦", "勿敢近"), ("敦牟卮匜", "非馂不用"), ("恒食饮", "非馂不食")]
    for i, (a, b) in enumerate(rows):
        y = 112 + i * 52
        f.t(250, y + 4, a, 10, INK, 'end')
        f.line(272, y, 396, y, color=LG, lw=1.0)
        f.gap(330, y, 336, y, 5)
        f.t(412, y + 4, b, 10, OCH, 'start')
    f.t(380, 348, "杖屦之敬，比不动更进一层：不许靠", 10, BR)
    f.concl("界线立住了，亲近才不失礼")
    f.save(OUT)


def f1202b():
    f = Fig("馂：吃尽，不使有余", "lj1202b-wu-yuan")
    f.rect(290, 104, 180, 52, stroke=INK, lw=1.1)
    f.t(380, 128, "父母之食", 10, INK)
    f.t(380, 146, "不能尽", 8, LG)
    f.arr(380, 158, 380, 186, BR, 1.0)
    f.rect(290, 190, 180, 52, stroke=OCH, lw=1.1)
    f.t(380, 214, "子妇佐馂", 10, OCH)
    f.t(380, 232, "尽之", 8, LG)
    f.arr(380, 244, 380, 272, LG, 1.0)
    f.rect(290, 276, 180, 44, stroke=INK, lw=1.0)
    f.t(380, 302, "无余　→　不再进", 9, INK)
    f.t(560, 302, "末・无", 9, LG)
    f.t(200, 302, "原・再", 9, LG)
    f.concl("不剩，是不让老人再吃一遍")
    f.save(OUT)


def f1203b():
    f = Fig("身之四界：声、形、秽、体", "lj1203b-bu-gan")
    f.line(380, 100, 380, 336, color=INK, lw=1.1)
    rows = [("声", "哕・噫・嚏・咳・欠・伸", 130), ("形", "跛・倚・睇视", 186),
            ("秽", "唾・洟", 242), ("体", "袭・搔・袒裼・撅", 298)]
    for i, (a, b, y) in enumerate(rows):
        f.t(360, y + 4, a, 12, OCH if i == 3 else INK, 'end')
        f.t(402, y + 4, b, 9, LG, 'start')
        f.xmark(330, y - 4, 6, OCH)
    f.t(380, 366, "父母唾洟不见：辄刷去之", 9, BR)
    f.concl("列得越细，越难自欺")
    f.save(OUT)


def f1204b():
    f = Fig("洗有法，洁有期", "lj1204b-wu-ri")
    f.rect(120, 106, 220, 46, stroke=INK, lw=1.0)
    f.t(230, 134, "冠带　手漱", 9, INK)
    f.rect(420, 106, 220, 46, stroke=INK, lw=1.0)
    f.t(530, 134, "衣裳　足澣", 9, INK)
    f.t(230, 172, "用力浅", 8, LG)
    f.t(530, 172, "用力深", 8, LG)
    f.line(110, 200, 650, 200, color=INK, lw=1.1)
    for i, lab in enumerate(("五日", "三日", "其间")):
        x = 200 + i * 180
        f.line(x, 200, x, 214, color=INK, lw=1.0)
        f.t(x, 234, lab, 9, INK)
    f.t(200, 262, "浴", 9, BR)
    f.t(380, 262, "沐", 9, BR)
    f.t(560, 264, "靧面・洗足", 8, BR)
    f.rect(230, 290, 300, 40, stroke=OCH, lw=0.9)
    f.t(380, 315, "六「请」：好意也须经许可", 9, OCH)
    f.concl("孝在日常，是先问一句「让我来」")
    f.save(OUT)


def f1205b():
    f = Fig("四界与二例外", "lj1205b-shou-qi")
    cells = [("言", "男不言内　女不言外", 120), ("手", "不相授器　授则以篚", 296), ("居", "不共井・浴・席・假", 472)]
    for i, (a, b, x) in enumerate(cells):
        f.rect(x, 104, 160, 96, stroke=INK, lw=1.0)
        f.t(x + 80, 134, a, 12, INK)
        f.t(x + 80, 164, b, 8, LG)
    f.rect(120, 222, 330, 60, stroke=BR, lw=1.0)
    f.t(285, 246, "行：夜行以烛，无烛则止", 9, BR)
    f.t(285, 268, "男右　女左", 8, LG)
    f.rect(470, 222, 170, 60, stroke=OCH, lw=1.0)
    f.t(555, 246, "例外", 10, OCH)
    f.t(555, 268, "祭严・丧遽，不嫌", 8, LG)
    f.t(380, 330, "所防者，是可乘之隙", 10, BR)
    f.concl("禁有例外，原则反在例外里")
    f.save(OUT)


def f1206b():
    f = Fig("「姑」：让、待、复", "lj1206b-chang-er-dai")
    xs = [150, 330, 510, 650]
    for x in xs:
        f.dot(x, 170, 3.4, BR)
    f.line(150, 170, 650, 170, color=INK, lw=1.1)
    labs = [("受", 150), ("尝／服", 330), ("姑与之", 510), ("复之", 650)]
    for a, x in labs:
        f.t(x, 152, a, 9, INK)
        f.t(x, 196, "", 8, LG)
    f.t(330, 220, "待后命", 8, LG)
    f.t(510, 220, "且让代者", 8, LG)
    f.t(650, 220, "其休乃复", 8, LG)
    f.t(380, 258, "姑犹且也：暂让，不是永弃", 10, BR)
    f.t(380, 300, "远怼怨于劳事", 9, LG)
    f.concl("好人尤须立规矩")
    f.save(OUT)


def f1207b():
    f = Fig("教—怒—出：三级不可跳", "lj1207b-xian-jiao")
    steps = [("教之", 1, 0), ("怒之", 2, 1), ("出之", 3, 2)]
    for i, (a, n, k) in enumerate(steps):
        y = 120 + i * 62
        for j in range(n):
            f.rect(220 + j * 26, y, 20, 18, stroke=OCH if i == 2 else INK, lw=0.9)
        f.t(200, y + 14, a, 10, OCH if i == 2 else INK, 'end')
        if i < 2:
            f.arr(300, y + 22, 300, y + 50, LG, 0.9)
    f.line(440, 250, 560, 250, color=BR, lw=1.0, dash="6 4")
    f.t(500, 238, "不表礼：为之隐", 8, BR)
    f.t(380, 316, "爱此不可移苦于彼；休宜分数次", 9, LG)
    f.concl("惩处须有前两级作凭")
    f.save(OUT)


def f1208b():
    f = Fig("谏之四阶与两害", "lj1208b-shu-jian")
    rows = [("下气怡色柔声", 120), ("起敬起孝・说则复谏", 158), ("宁孰谏", 196), ("挞之流血，不敢疾怨", 234)]
    for i, (a, y) in enumerate(rows):
        f.rect(150, y, 460, 26, stroke=OCH if i >= 2 else INK, lw=1.0)
        f.t(380, y + 18, a, 9, OCH if i >= 2 else INK)
    f.rect(150, 276, 210, 40, stroke=INK, lw=0.9)
    f.t(255, 300, "父母一时不悦：轻", 8, LG)
    f.rect(400, 276, 210, 40, stroke=OCH, lw=0.9)
    f.t(505, 300, "得罪乡党州闾：重", 8, OCH)
    f.t(380, 340, "宁孰谏", 10, BR)
    f.concl("孝不是不争，是争得让人下得来台")
    f.save(OUT)


def f1209b():
    f = Fig("出与不出，标准在亲", "lj1209b-qi-chu")
    f.rect(300, 100, 160, 44, stroke=BR, lw=1.0)
    f.t(380, 128, "父母之评", 10, BR)
    f.arr(340, 144, 220, 186, INK, 0.9)
    f.arr(420, 144, 540, 186, INK, 0.9)
    f.rect(110, 192, 220, 90, stroke=INK, lw=1.0)
    f.t(220, 216, "子甚宜其妻", 9, INK)
    f.t(220, 240, "亲不悦", 9, LG)
    f.t(220, 268, "→ 出", 10, OCH)
    f.rect(430, 192, 220, 90, stroke=OCH, lw=1.0)
    f.t(540, 216, "子不宜其妻", 9, OCH)
    f.t(540, 240, "亲曰「是善事我」", 8, LG)
    f.t(540, 268, "→ 行夫妇之礼", 9, OCH)
    f.t(380, 320, "衣服饮食执事，毋敢视父母所爱", 9, LG)
    f.concl("古礼之条须标时代，取其不自专之意")
    f.save(OUT)


def f1210b():
    f = Fig("一念两端：必果与必不果", "lj1210b-bi-bu-guo")
    f.rect(280, 100, 200, 44, stroke=INK, lw=1.1)
    f.t(380, 128, "将有所为", 10, INK)
    f.rect(120, 180, 200, 34, stroke=INK, lw=0.9)
    f.t(220, 202, "思贻父母令名", 9, INK)
    f.rect(440, 180, 200, 34, stroke=OCH, lw=0.9)
    f.t(540, 202, "思贻父母羞辱", 9, OCH)
    f.arr(330, 212, 260, 258, INK, 0.9)
    f.arr(430, 212, 500, 258, OCH, 0.9)
    f.rect(180, 264, 160, 40, stroke=INK, lw=1.0)
    f.t(260, 290, "必果", 12, INK)
    f.rect(420, 264, 160, 40, stroke=OCH, lw=1.0)
    f.t(500, 290, "必不果", 12, OCH)
    f.t(380, 336, "父母虽没，孝的判断还在", 9, BR)
    f.concl("善要果断，不善也要果断地不做")
    f.save(OUT)


for fn in (f1201b, f1202b, f1203b, f1204b, f1205b,
           f1206b, f1207b, f1208b, f1209b, f1210b):
    fn()
print("done 10 fig 144")
