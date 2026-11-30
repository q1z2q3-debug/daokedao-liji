# -*- coding: utf-8 -*-
"""v0.1.145 批（LJ1211-LJ1220）图二·义理图"""
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def f1211b():
    f = Fig("宗子门前，富贵失效", "lj1211b-xian-shang")
    # 门：两柱一楣，赭
    f.rect(330, 120, 18, 170, stroke=OCH, lw=1.4)
    f.rect(522, 120, 18, 170, stroke=OCH, lw=1.4)
    f.rect(330, 120, 210, 16, stroke=OCH, lw=1.4)
    f.t(441, 112, "宗子之家", size=10, color=OCH)
    # 门外：车徒留在外
    f.t(160, 130, "门外", size=10, color=LG)
    for i in range(4):
        f.rect(70 + i * 46, 150, 30, 20, stroke=INK, lw=0.9)
    f.t(160, 190, "车徒舍于外", size=9, color=LG)
    # 门内：一牌（寡约），上有「献上」赭点
    f.rect(420, 190, 60, 100, stroke=INK, lw=1.1)
    f.t(450, 232, "寡约", size=11, color=INK)
    f.t(450, 262, "而", size=11, color=INK)
    f.t(450, 282, "入", size=11, color=INK)
    f.dot(450, 172, 3.2, OCH)
    f.t(450, 160, "献其上", size=9, color=OCH)
    # 下方注
    f.t(380, 322, "服用其次・非所献不入・不以富贵加父兄宗族", size=9, color=LG)
    f.t(380, 350, "具二牲，献其贤者；终事而后敢私祭", size=9, color=BR)
    f.line(60, 380, 700, 380, color=LINE, lw=0.8)
    f.t(380, 404, "宗法把身份换算停在家门口", size=10, color=INK)
    f.concl("收族不靠权势，靠让")
    f.save(OUT)


def f1212b():
    f = Fig("饭六种，收分两法", "lj1212b-pi-que")
    # 左右两格
    f.rect(60, 100, 300, 210, stroke=INK, lw=1.0)
    f.rect(400, 100, 300, 210, stroke=INK, lw=1.0)
    f.t(210, 126, "孰获：稰", size=11, color=INK)
    f.t(550, 126, "生获：穛", size=11, color=OCH)
    # 左：六环，饱满
    for i in range(6):
        f.ring(105 + i * 42, 170, 12, INK)

    # 右：六环，缩
    for i in range(6):
        f.ring(445 + i * 42, 170, 9, OCH)


    f.t(210, 234, "黍・稷・稻・粱", size=9, color=BR)
    f.t(550, 234, "白黍・黄粱", size=9, color=BR)
    f.t(210, 270, "六种皆熟而收", size=9, color=LG)
    f.t(550, 270, "敛缩之名", size=9, color=LG)
    f.t(380, 330, "六种之目同，收法异则物异", size=10, color=INK)
    f.t(380, 360, "诸侯四簋，天子加麦、蓏", size=9, color=LG)
    f.concl("名物的细，是把工序看在眼里")
    f.save(OUT)


def f1213b():
    f = Fig("庶羞二十豆：数即身份", "lj1213b-er-shi-dou")
    for r in range(5):
        for c in range(4):
            x = 250 + c * 78
            y = 126 + r * 42
            f.ring(x, y, 13, OCH if r == 4 else INK)
    f.t(130, 130, "下大夫", size=10, color=LG, anchor='end')
    f.t(130, 290, "上大夫", size=10, color=OCH, anchor='end')
    f.line(180, 130, 640, 130, color=LINE, lw=0.7)
    f.line(180, 286, 640, 286, color=LINE, lw=0.7)
    f.t(200, 150, "十六豆", size=9, color=LG, anchor='start')
    f.t(200, 322, "加四豆", size=9, color=OCH, anchor='start')
    f.t(380, 348, "注删一「醢」，改「迟」为「鴽」", size=9, color=BR)
    f.t(380, 382, "校勘有据，才敢动经", size=9, color=LG)
    f.concl("礼的等第，先落在可数的器上")
    f.save(OUT)


def f1214b():
    f = Fig("重醴清糟：一物两态", "lj1214b-liu-yin")
    # 左轴
    f.line(120, 110, 120, 300, color=INK, lw=1.4)
    f.t(120, 96, "三醴", size=9, color=LG)
    rows = [("稻醴", 140), ("黍醴", 196), ("粱醴", 252)]
    for a, y in rows:
        f.line(120, y, 140, y, color=INK, lw=0.9)
        f.t(150, y, a, size=11, color=INK, anchor='start')
        f.rect(230, y - 12, 90, 24, stroke=INK, lw=0.9)
        f.t(275, y + 4, "清・泲", size=9, color=INK)
        f.rect(340, y - 12, 90, 24, stroke=BR, lw=0.9)
        f.t(385, y + 4, "糟・醇", size=9, color=BR)
    f.t(310, 296, "陪设：一醴两态并陈", size=9, color=LG)
    f.t(380, 326, "以酏为醴・黍酏・浆・水・醷・滥", size=9, color=BR)
    f.t(380, 354, "滥即《浆人》之凉，醷为梅浆", size=9, color=LG)
    f.concl("一种东西做出两种待法，礼之丰在此")
    f.save(OUT)


def f1215b():
    f = Fig("两字三酒", "lj1215b-san-jiu")
    f.rect(200, 130, 70, 150, stroke=INK, lw=1.1)
    f.t(235, 160, "清", size=12, color=INK)
    f.t(235, 200, "清酒", size=9, color=LG)
    f.rect(330, 130, 70, 150, stroke=OCH, lw=1.1)
    f.t(365, 160, "白", size=12, color=OCH)
    f.rect(440, 130, 70, 80, stroke=BR, lw=1.0)
    f.t(475, 160, "事酒", size=9, color=BR)
    f.t(475, 196, "有事而酿", size=8, color=LG)
    f.rect(440, 220, 70, 60, stroke=BR, lw=1.0)
    f.t(475, 246, "昔酒", size=9, color=BR)
    f.t(475, 268, "久酿", size=8, color=LG)
    f.line(540, 130, 540, 280, color=LINE, lw=0.8)
    f.t(614, 152, "二酒俱白", size=9, color=LG)
    f.t(614, 172, "以一「白」标之", size=9, color=LG)
    f.t(380, 318, "配清则三酒；此无五齐，五齐是祭祀所用", size=9, color=BR)
    f.t(380, 348, "读清单，也要读它省掉的", size=9, color=LG)
    f.concl("分类可依可见之性，不必依时")
    f.save(OUT)


def f1216b():
    f = Fig("疑・证・改：注家的三步", "lj1216b-gai-zi")
    ys = [110, 190, 270]
    labs = [("疑", "此记似脱", LG), ("证", "《周礼》羞笾羞豆", BR), ("改", "酏当为餰", OCH)]
    for i, (a, b, c) in enumerate(labs):
        f.rect(130 + i * 0, ys[i], 90, 44, stroke=c, lw=1.2)
        f.t(175, ys[i] + 28, a, size=12, color=c)
        f.t(240, ys[i] + 28, b, size=9, color=LG if c == LG else c, anchor='start')
        if i < 2:
            f.arr(175, ys[i] + 44, 175, ys[i] + 58, BR, 0.8)
    f.t(560, 132, "字有缺", size=9, color=LG)
    f.t(560, 212, "有旁证", size=9, color=BR)
    f.t(560, 292, "有推法", size=9, color=OCH)
    f.t(380, 342, "以稻米与狼臅膏为餰", size=9, color=BR)
    f.t(380, 370, "改字不是猜，是推", size=9, color=LG)
    f.concl("敢疑经、须有据、留证据")
    f.save(OUT)


def f1217b():
    f = Fig("三组配法：饭・羹・酱", "lj1217b-san-zu")
    f.line(60, 126, 700, 126, color=INK, lw=1.0)
    f.t(90, 118, "配", size=9, color=LG)
    rows = [("蓏食", "蜗醢", "雉羹", 156, 150), ("麦食", "脯羹", "鸡羹", 226, 220), ("析稌", "犬羹", "兔羹", 296, 290)]
    for a, b, c, y, lx in rows:
        f.rect(90, y, 100, 30, stroke=INK, lw=0.9)
        f.t(140, y + 20, a, size=9, color=INK)
        f.arr(192, y + 15, 226, y + 15, BR, 0.9)
        f.rect(228, y, 100, 30, stroke=BR, lw=0.9)
        f.t(278, y + 20, b, size=9, color=BR)
        f.arr(330, y + 15, 364, y + 15, BR, 0.9)
        f.rect(366, y, 100, 30, stroke=OCH, lw=0.9)
        f.t(416, y + 20, c, size=9, color=OCH)
        f.line(lx + 0, y + 44, lx + 0, y + 44, color=LINE, lw=0.1)
    f.t(380, 360, "和糁不蓼：加米屑，减辛菜", size=9, color=BR)
    f.concl("配是规矩，不是凑合")
    f.save(OUT)


def f1218b():
    f = Fig("四濡一蓼", "lj1218b-si-ru")
    names = [("濡豚", "包苦"), ("濡鸡", "醢酱"), ("濡鱼", "卵酱"), ("濡鳖", "醢酱")]
    for i, (a, b) in enumerate(names):
        x = 90 + i * 148
        f.rect(x, 120, 120, 90, stroke=INK, lw=1.0)
        f.t(x + 60, 150, a, size=11, color=INK)
        f.t(x + 60, 176, b, size=9, color=LG)
    # 一条横线连四框下方，标「实蓼」
    f.line(150, 226, 610, 226, color=LINE, lw=0.9)
    for i in range(4):
        x = 150 + i * 148
        f.line(x, 210, x, 226, color=LINE, lw=0.9)
    f.t(380, 252, "皆实蓼", size=11, color=OCH)
    f.t(380, 300, "腶脩蚳醢・脯羹兔醢・麋肤鱼醢", size=9, color=BR)
    f.t(380, 326, "鱼脍芥酱・麋腥醢酱・桃诸梅诸卵盐", size=9, color=BR)
    f.t(380, 354, "疏自承「其馔则乱」", size=9, color=LG)
    f.concl("变化的末尾，礼留一个定数")
    f.save(OUT)


def f1219b():
    f = Fig("六宜：气味相成", "lj1219b-liu-yi")
    f.line(130, 106, 130, 330, color=INK, lw=1.4)
    f.t(130, 96, "肉", size=9, color=LG)
    f.t(230, 96, "谷", size=9, color=LG)
    rows = [("牛", "稌", 126), ("羊", "黍", 160), ("豕", "稷", 194),
            ("犬", "粱", 228), ("雁", "麦", 262), ("鱼", "蓏", 296)]
    for a, b, y in rows:
        f.line(130, y, 160, y, color=INK, lw=0.9)
        f.t(172, y + 4, a, size=11, color=INK, anchor='start')
        f.arr(200, y, 250, y, BR, 0.9)
        f.t(266, y + 4, b, size=11, color=BR, anchor='start')
    f.t(520, 150, "食齐视春（温）", size=9, color=LG)
    f.t(520, 178, "羹齐视夏（热）", size=9, color=LG)
    f.t(520, 206, "酱齐视秋（凉）", size=9, color=LG)
    f.t(520, 234, "饮齐视冬（寒）", size=9, color=LG)
    f.t(520, 274, "春多酸・夏多苦", size=9, color=BR)
    f.t(520, 298, "秋多辛・冬多咸", size=9, color=BR)
    f.t(380, 356, "四时与物性两套坐标并用，末以滑甘收之", size=9, color=LG)
    f.concl("饮食有一张时令表")
    f.save(OUT)


def f1220b():
    f = Fig("以制为和", "lj1220b-yi-zhi-wei-he")
    # 上带：当令肥美（长）
    f.rect(110, 130, 420, 26, stroke=INK, lw=1.0)
    f.t(320, 148, "四时肥美　大盛", size=9, color=INK)
    # 下带：休废之膏（短，反向）
    f.rect(290, 200, 250, 26, stroke=OCH, lw=1.0)
    f.t(415, 218, "休废之膏", size=9, color=OCH)
    f.arr(240, 200, 260, 200, OCH, 0.9)
    f.t(232, 174, "煎", size=9, color=OCH, anchor='end')
    f.t(620, 148, "盛", size=9, color=LG)
    f.t(620, 218, "制", size=9, color=OCH)
    # 右侧：四时四物一膏，四行
    rows = [("春", "羔豚", "芗"), ("夏", "腒鱐", "臊"), ("秋", "犊麛", "腥"), ("冬", "鲜羽", "膻")]
    for i, (a, b, c) in enumerate(rows):
        y = 268 + i * 30
        f.t(120, y, a, size=9, color=INK, anchor='start')
        f.t(180, y, b, size=9, color=BR, anchor='start')
        f.t(280, y, c, size=9, color=LG, anchor='start')
    f.t(380, 356, "为其大盛，煎以休废之膏，节其气", size=9, color=BR)
    f.concl("和，有时是靠制")
    f.save(OUT)


for fn in (f1211b, f1212b, f1213b, f1214b, f1215b,
           f1216b, f1217b, f1218b, f1219b, f1220b):
    fn()
print("done 10 fig 145")
