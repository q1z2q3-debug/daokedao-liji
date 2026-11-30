# -*- coding: utf-8 -*-
"""v0.1.152 批（LJ1280-LJ1289）图二·义理图"""
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, INK, OCH, BR, LG, LINE, P

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"
os.makedirs(OUT, exist_ok=True)


def f1280b():
    f = Fig("三定收口：物、兆、断", "lj1280b-san-ding")
    for y, w, lab, side in [(118, 380, "卜人定龟", "择物"), (206, 260, "史定墨", "视兆"), (294, 150, "君定体", "定断")]:
        x = 380 - w / 2
        f.rect(x, y, w, 40, stroke=INK if lab != "君定体" else OCH, lw=0.9)
        f.t(x + w / 2, y + 26, lab, 12, INK)
        f.t(x + w + 14, y + 26, side, 9, LG, 'start')
    f.arr(380, 160, 380, 200, BR, 0.9)
    f.arr(380, 248, 380, 288, BR, 0.9)
    f.t(380, 372, "三手所定，一物、一兆、一断", 10, BR)
    f.t(380, 400, "愈上愈简，愈上愈重", 10, LG)
    f.concl("一人不能兼三定：礼先分职，断语才落得下")
    f.save(OUT)


def f1281b():
    f = Fig("二车二饰：君能分，臣合一", "lj1281b-er-che-er-shi")
    for cx, who, shi, n in [(230, "君", "羔幦虎犆", 2), (530, "臣", "鹿幦豹犆", 1)]:
        f.rect(cx - 85, 150, 170, 110, stroke=INK, lw=0.9)
        f.rect(cx - 85, 132, 170, 18, stroke=BR, lw=1.0)
        for i in range(n):
            f.dot(cx - 20 + i * 40, 204, 5, OCH)
        f.t(cx, 122, who, 12, INK)
        f.t(cx, 278, shi, 9, BR)
        f.ring(cx - 50, 288, 14, LG, 0.9)
        f.ring(cx + 50, 288, 14, LG, 0.9)
    f.t(380, 340, "君：斋车、朝车各一饰；臣：二车同饰", 10, BR)
    f.t(380, 372, "等级不在饰多，在「能不能分」", 10, LG)
    f.concl("同是覆轼之皮，君分二等、臣合为一——等差写在「可分与否」上")
    f.save(OUT)


def f1282b():
    f = Fig("常与变：一位，一副整服", "lj1282b-chang-bian")
    f.rect(96, 110, 250, 250, stroke=INK, lw=0.9)
    f.line(346, 190, 346, 240, INK, 1.3)
    f.t(356, 220, "户", 10, BR, 'start')
    f.rect(150, 200, 70, 34, stroke=LG, lw=0.9)
    f.dot(185, 217, 3.4, INK)
    f.arr(226, 217, 336, 217, BR, 0.9)
    f.t(280, 208, "乡明", 9, LG)
    f.arr(185, 242, 185, 344, LG, 0.8)
    f.rect(398, 110, 270, 250, stroke=BR, lw=0.9)
    for i in range(3):
        f.line(430 + i * 40, 140, 448 + i * 40, 178, BR, 0.9)
        f.line(448 + i * 40, 178, 466 + i * 40, 140, BR, 0.9)
    for i in range(4):
        f.line(432 + i * 38, 196, 420 + i * 38, 226, LG, 0.7)
    f.rect(500, 260, 96, 34, stroke=OCH, lw=1.0)
    f.t(548, 283, "衣服冠", 9, OCH)
    f.t(221, 392, "常：当户・东首", 10, BR)
    f.t(533, 314, "变：风雨雷则兴", 9, BR)
    f.concl("平常有位，异常有服——礼在一日之内备了两副样子")
    f.save(OUT)


def f1283b():
    f = Fig("五步：从水到衣", "lj1283b-wu-bu")
    steps = [("盥", "日五盥"), ("沐", "沐稷・靧粱"), ("栉", "椫栉・象栉"),
             ("禨", "进禨进羞・升歌"), ("浴", "二巾・蒯席・晞身")]
    y = 104
    for i, (a, b) in enumerate(steps):
        f.rect(300, y, 170, 42, stroke=INK if i < 4 else OCH, lw=0.9)
        f.t(316, y + 27, a, 12, INK, 'start')
        f.t(384, y + 27, b, 9, BR)
        f.t(286, y + 27, str(i + 1), 9, LG, 'end')
        if i < 4:
            f.line(385, y + 42, 385, y + 56, BR, 0.9)
        y += 56
    f.t(380, 402, "每步各有其物：粗木去垢，象牙通发", 10, BR)
    f.concl("先洁、后温、终干——礼把「干净」拆成五件可做的事")
    f.save(OUT)


def f1284b():
    f = Fig("门前列四事：身、言、容、声", "lj1284b-men-qian")
    f.rect(540, 250, 110, 150, stroke=INK, lw=0.9)
    f.line(540, 250, 650, 250, OCH, 2.0)
    f.t(595, 276, "公所", 9, BR)
    cards = [("宿齐戒・外寝沐浴", 118), ("书思对命", 180), ("习容・观玉声", 242), ("揖私朝・登车", 304)]
    for lab, y in cards:
        f.rect(276, y, 200, 42, stroke=BR, lw=0.9)
        f.t(376, y + 27, lab, 9, INK)
    f.t(376, 392, "由身而器，由容而声", 10, BR)
    f.concl("见君之前，先把自己整理成可对的样子")
    f.save(OUT)


def f1285b():
    f = Fig("三笏三首：让有几重", "lj1285b-san-shou")
    # 天子：方正
    f.rect(150, 150, 56, 190, stroke=INK, lw=1.0)
    f.rect(150, 126, 56, 24, stroke=INK, lw=1.0)
    f.t(178, 356, "天子・珽", 10, INK)
    f.t(178, 380, "方正：无所屈", 9, LG)
    # 诸侯：前诎后直
    f.path("M 330,150 Q 330,126 352,126 L 386,126 L 386,340 L 330,340 Z", stroke=INK, fill="none", lw=1.0)
    f.dot(330, 150, 3.4, OCH)
    f.t(358, 356, "诸侯・荼", 10, INK)
    f.t(358, 380, "前诎后直：让一", 9, BR)
    # 大夫：前后皆诎
    f.path("M 540,150 Q 540,126 562,126 L 598,126 Q 620,126 620,150 L 620,340 L 540,340 Z", stroke=INK, fill="none", lw=1.0)
    f.t(580, 356, "大夫・笏", 10, INK)
    f.t(580, 380, "前后皆诎：无所不让", 9, LG)
    f.t(330, 110, "所畏在前", 9, OCH, 'start')
    f.t(380, 410, "首的折角即让的落处：让谁、让到哪，都在形上", 10, BR)
    f.concl("同一根笏，收一处角是一重让，收两处是两重让")
    f.save(OUT)


def f1286b():
    f = Fig("席与三界：前、下、豆", "lj1286b-xi-san-jie")
    f.rect(200, 118, 300, 230, stroke=BR, lw=1.0)
    for x, y in [(200, 118), (500, 118), (200, 348), (500, 348)]:
        f.line(x - 9, y, x + 9, y, LG, 0.8)
        f.line(x, y - 9, x, y + 9, LG, 0.8)
    f.line(200, 158, 500, 158, LG, 0.8, "4,4")
    f.t(350, 148, "前：徒坐不尽一尺", 9, BR)
    f.arr(350, 344, 350, 210, BR, 0.9)
    f.t(338, 300, "升必由下", 9, LG, 'end')
    f.rect(430, 246, 60, 30, stroke=LG, lw=0.9)
    f.t(460, 266, "坐", 9, LG)
    f.dot(576, 240, 7, INK)
    f.t(576, 266, "豆", 9, INK)
    f.line(500, 240, 566, 240, OCH, 0.9, "4,3")
    f.t(534, 230, "去席一尺", 9, OCH)
    f.t(380, 392, "近前有由，退后有守", 10, BR)
    f.concl("一席之上，前留一尺、升由下首、豆隔一尺——近前皆有由")
    f.save(OUT)


def f1287b():
    f = Fig("先尝后饮：尝在己，食在君", "lj1287b-liang-wan")
    f.ring(190, 210, 34, INK, 1.0)
    f.t(190, 214, "饭", 11, INK)
    f.rect(268, 176, 66, 30, stroke=BR, lw=0.9)
    f.rect(268, 216, 66, 30, stroke=BR, lw=0.9)
    f.t(301, 196, "羞", 9, LG)
    f.t(301, 236, "羞", 9, LG)
    f.path("M 396,196 Q 430,262 464,196", stroke=INK, fill="none", lw=1.1)
    f.line(396, 196, 464, 196, BR, 0.9)
    f.dot(556, 210, 8, LG)
    f.t(556, 246, "君", 10, LG)
    f.arr(226, 210, 262, 210, BR, 0.9)
    f.arr(336, 210, 390, 210, BR, 0.9)
    f.arr(470, 210, 544, 210, LG, 0.8)
    f.t(508, 198, "俟", 9, BR)
    f.t(190, 278, "先饭", 9, LG)
    f.t(301, 278, "辩尝", 9, LG)
    f.t(430, 278, "饮", 9, LG)
    f.t(380, 380, "祭须君命，饮以利喉，食待君先", 10, BR)
    f.concl("同是入口之物，先者为忠，后者为分")
    f.save(OUT)


def f1288b():
    f = Fig("三带三候：每一步都晚半拍", "lj1288b-san-hou")
    f.line(150, 150, 640, 150, BR, 1.1)
    for x, lab in [(300, "覆手"), (430, "既食"), (560, "既彻")]:
        f.line(x, 138, x, 162, OCH, 1.3)
        f.t(x, 128, lab, 9, OCH)
    f.t(140, 154, "君", 10, INK, 'end')
    f.line(150, 216, 640, 216, LINE, 0.9)
    for x1, x2, lab in [(312, 420, "饭饮而俟"), (442, 550, "三饭"), (572, 636, "执饭酱")]:
        f.rect(x1, 210, x2 - x1, 12, stroke=BR, lw=0.9)
        f.t((x1 + x2) / 2, 244, lab, 9, LG)
        f.gap(x1 - 8, 216, x1, 216, half=4)
    f.t(140, 224, "臣", 10, INK, 'end')
    f.t(340, 340, "君未食则俟，君既食则劝，君既彻则自执", 10, BR)
    f.concl("早一步是僭，晚一步是慢——侍食之礼全在「半拍」上")
    f.save(OUT)


def f1289b():
    f = Fig("三不满：三处各留一分", "lj1289b-san-bu-man")
    f.line(180, 132, 600, 132, OCH, 0.9, "5,4")
    f.t(612, 136, "满", 10, OCH, 'start')
    rows = [("侑食不尽食", 380, 172), ("食於人不饱", 320, 226), ("水浆不祭", 250, 280)]
    for lab, w, y in rows:
        f.rect(180, y, w, 22, stroke=INK, lw=0.9)
        f.t(180 + w + 14, y + 16, lab, 9, BR, 'start')
    f.t(380, 350, "留一分者为谦；水浆不祭者为礼有量", 10, BR)
    f.t(380, 380, "臣於君则祭：畏迫而祭，非礼之常", 10, LG)
    f.concl("三处都退一步：劝人不自饱，受人不自足，礼不滥施")
    f.save(OUT)


for fn in [f1280b, f1281b, f1282b, f1283b, f1284b, f1285b, f1286b, f1287b, f1288b, f1289b]:
    fn()
print("figs done")
