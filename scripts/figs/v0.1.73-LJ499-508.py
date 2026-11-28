# -*- coding: utf-8 -*-
"""v0.1.73 批（LJ499–LJ508）图二·义理图：手写 SVG 760×540"""
import os, sys

SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


# 499 界外之察：市禁在内，关讥在界
def f499():
    f = Fig("界外之察", "lj499b-jie-wai-zhi-cha")
    for y in (150, 205, 260):
        f.rect(90, y, 290, 22, stroke=LINE, fill=P)
        f.arr(384, y + 11, 412, y + 11, BR, 0.8)
    f.t(235, 306, "市禁三道", 10, LG)
    f.line(420, 108, 420, 318, OCH, 1.4)
    f.line(420, 398, 420, 418, OCH, 1.4)
    f.rect(404, 320, 32, 76, stroke=OCH, fill=P, lw=1.0)
    f.t(420, 96, "关", 11, OCH)
    f.t(520, 140, "服", 10, LG)
    f.path("M 494 160 L 470 178 L 478 206 L 510 206 L 518 178 Z", stroke=BR, fill=P, lw=1.0)
    f.arr(434, 198, 466, 186, BR, 0.9)
    f.t(520, 216, "言", 10, LG)
    for y in (228, 242, 256):
        f.line(494, y, 512, y, BR, 0.9)
    f.arr(432, 300, 490, 300, BR, 0.9)
    f.t(520, 296, "记", 10, LG)
    f.rect(494, 306, 40, 46, stroke=BR, fill=P)
    f.dot(514, 330, 3, BR)
    f.concl("禁其示，记其口；禁在市可避，在关无所避")
    f.save(OUT)

# 500 所记所讳：策书与讳日
def f500():
    f = Fig("所记所讳", "lj500b-suo-ji-suo-hui")
    f.rect(110, 140, 190, 220, stroke=BR, fill=P)
    for i in range(6):
        y = 170 + i * 30
        f.line(130, y, 280, y, LG, 0.9)
    f.line(300, 352, 336, 300, OCH, 1.4)
    f.t(205, 388, "执简记", 11, LG)
    for i, x in enumerate((420, 490, 560)):
        f.rect(x, 140, 58, 96, stroke=BR, fill=P)
        f.t(x + 29, 186, "讳", 10, LG)
    f.t(519, 266, "讳，先王名", 10, LG)
    f.line(430, 320, 610, 320, BR, 1.0)
    for x in (470, 570):
        f.line(x, 306, x, 320, OCH, 1.3)
    f.t(519, 348, "恶，忌日", 10, LG)
    f.concl("所记者礼，所讳者名与日：一记一敬")
    f.save(OUT)


# 501 层层受质：三级带上行，一赭下行
def f501():
    f = Fig("层层受质", "lj501b-ceng-ceng-shou-zhi")
    f.rect(120, 330, 520, 26, stroke=BR, fill=P)
    f.rect(175, 262, 410, 26, stroke=BR, fill=P)
    f.rect(230, 194, 300, 26, stroke=BR, fill=P)
    f.t(380, 348, "百官之成", 10, LG)
    f.t(380, 280, "三官之成", 10, LG)
    f.t(380, 212, "天子之平", 10, LG)
    for x in (230, 530):
        f.arr(x, 328, x, 292, BR, 1.0)
        f.arr(x, 260, x, 224, BR, 1.0)
    f.arr(640, 200, 640, 356, OCH, 1.2)
    f.t(660, 284, "报", 10, OCH, 'start')
    f.concl("成自下上，报自上还；先有账，后有预算")
    f.save(OUT)

# 502 兼三代：三礼长短，四季各用
def f502():
    f = Fig("兼三代", "lj502b-jian-san-dai")
    bands = (("燕·亲", 230), ("飨·敬", 180), ("食·实", 140))
    for i, (name, w) in enumerate(bands):
        y = 140 + i * 50
        f.rect(100, y, w, 22, stroke=BR, fill=P)
        f.t(100 + w + 12, y + 15, name, 10, INK, 'start')
    f.t(100, 300, "礼有厚薄", 10, LG)
    f.rect(430, 136, 230, 96, stroke=BR, fill=P)
    f.t(545, 168, "春夏：燕、飨", 11, INK)
    f.arr(545, 232, 545, 264, OCH, 1.2)
    f.rect(430, 268, 230, 96, stroke=BR, fill=P)
    f.t(545, 322, "秋冬：食", 11, INK)
    f.concl("兼者非并施，各用其时：饮养阳，食养阴")
    f.save(OUT)

# 503 养随其衰：三级阶上三人递矮
def f503():
    f = Fig("养随其衰", "lj503b-yang-sui-qi-shuai")
    steps = ((160, 320, 140, 40), (300, 280, 140, 40), (440, 240, 160, 40))
    for x, y, w, h in steps:
        f.rect(x, y, w, h, stroke=BR, fill=P)
    for cx, base, h in ((230, 320, 54), (370, 280, 44), (520, 240, 36)):
        f.ring(cx, base - h - 8, 7, BR)
        f.line(cx, base - h - 1, cx, base - 10, BR, 1.1)
        f.line(cx, base - 10, cx - 7, base, BR, 1.0)
        f.line(cx, base - 10, cx + 7, base, BR, 1.0)
    for x, name in ((160, "乡"), (300, "国"), (440, "学")):
        f.t(x + 8, 384, name, 10, LG, 'start')
    f.concl("地随年升，养随年厚；养在学，则养即是教")
    f.save(OUT)

# 504 礼简而不废：拜之省与食之加
def f504():
    f = Fig("礼简而不废", "lj504b-li-jian-er-bu-fei")
    f.rect(110, 120, 230, 140, stroke=LINE, fill=P)
    f.dot(180, 168, 4, OCH)
    f.dot(180, 200, 4, OCH)
    f.line(200, 236, 300, 236, BR, 0.9)
    f.t(225, 274, "八十：一坐再至", 10, LG)
    f.rect(400, 120, 230, 140, stroke=LINE, fill=P)
    f.dot(515, 180, 4, OCH)
    f.t(515, 274, "九十：使人受", 10, LG)
    for i in range(4):
        w = 90 + i * 54
        f.rect(110, 300 + i * 24, w, 14, stroke=BR, fill=P)
    f.t(430, 412, "自五十至九十，食渐备", 10, LG)
    f.concl("减其劳，加其备：礼愈轻则养愈重")
    f.save(OUT)


# 505 备终不待终：刻度渐密，四物待死
def f505():
    f = Fig("备终不待终", "lj505b-bei-zhong-bu-dai-zhong")
    xs = (150, 350, 470, 530, 560)
    f.line(150, 210, 600, 210, BR, 1.0)
    for i, x in enumerate(xs):
        f.line(x, 196, x, 226, BR, 1.0)
        f.t(x, 186, ("六十", "七十", "八十", "九十", "")[i] if i < 4 else "", 9, LG)
    f.t(375, 254, "岁制 → 日修：刻度渐密", 10, LG)
    for i, x in enumerate((180, 290, 400, 510)):
        f.rect(x, 300, 52, 34, stroke=BR if i < 3 else OCH, fill=P)
        f.t(x + 26, 322, ("绞", "紟", "衾", "冒")[i], 10, LG)
    f.t(600, 322, "死而后制", 10, OCH, 'start')
    f.concl("难成者早备，易成者候时：备在不使其求")
    f.save(OUT)


# 506 不敢劳之：四线递扩，杖在其上
def f506():
    f = Fig("不敢劳之", "lj506b-bu-gan-lao-zhi")
    for i, (y, name) in enumerate(((150, "朝"), (200, "国"), (250, "乡"), (300, "家"))):
        f.line(150, y, 620 - i * 60, y, BR, 1.0)
        f.t(628 - i * 60, y + 4, name, 10, LG, 'start')
    f.line(250, 146, 250, 110, OCH, 1.4)
    f.dot(250, 104, 4, OCH)
    f.arr(340, 152, 340, 296, OCH, 1.0)
    f.concl("杖随其力，尊随其年；尊者下就，礼在减劳")
    f.save(OUT)

# 507 学有东西：两列八匾
def f507():
    f = Fig("学有东西", "lj507b-xue-you-dong-xi")
    f.t(250, 104, "西", 11, LG)
    f.t(520, 104, "东", 11, LG)
    f.line(380, 108, 380, 418, OCH, 0.9, "4,4")
    rows = ((120, "虞"), (200, "夏"), (280, "殷"), (360, "周"))
    west = (1, 0, 1, 0)
    for i, (y, name) in enumerate(rows):
        f.t(110, y + 28, name, 11, LG)
        if west[i]:
            f.rect(175, y, 130, 40, stroke=BR, fill=P)
            f.ring(240, y + 20, 4, BR)
            f.rect(470, y + 8, 110, 26, stroke=LINE, fill=P)
        else:
            f.rect(175, y + 8, 130, 26, stroke=LINE, fill=P)
            f.rect(470, y, 110, 40, stroke=BR, fill=P)
            f.ring(525, y + 20, 4, BR)
    f.t(380, 412, "圈：国老所在（大学）", 9, LG)
    f.concl("质者贵西，文者贵东；名变而用同")
    f.save(OUT)

# 508 推年及人：户册与免役之数
def f508():
    f = Fig("推年及人", "lj508b-tui-nian-ji-ren")
    f.rect(100, 140, 120, 200, stroke=BR, fill=P)
    for i in range(5):
        y = 170 + i * 34
        f.line(116, y, 204, y, LG, 0.9)
    f.t(160, 372, "引户校年", 10, LG)
    bands = (("八十", "一子"), ("九十", "全家"), ("废疾", "一人"))
    for i, (lab, val) in enumerate(bands):
        y = 148 + i * 54
        f.t(258, y + 17, lab, 10, LG, 'end')
        f.rect(268, y, 150, 24, stroke=BR, fill=P)
        f.t(432, y + 17, val, 10, INK, 'start')
    f.arr(490, 265, 540, 265, BR, 0.9)
    f.rect(548, 240, 52, 50, stroke=BR, fill=P)
    f.line(548, 240, 600, 290, OCH, 1.2)
    f.line(600, 240, 548, 290, OCH, 1.2)
    f.t(574, 306, "免役", 10, OCH)
    f.concl("免其侍者，非免其人：老而须人，故免其侍者")
    f.save(OUT)


for fn in (f499, f500, f501, f502, f503, f504, f505, f506, f507, f508):
    fn()
print("built 10 fig svg")
