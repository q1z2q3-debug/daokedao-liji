# -*- coding: utf-8 -*-
"""v0.1.146 批（LJ1221-LJ1230）图二·义理图"""
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def f1221b():
    f = Fig("三十一物，注自认不全", "lj1221b-bu-neng-ci-lu")
    for r in range(3):
        for c in range(10):
            f.dot(130 + c * 52, 138 + r * 42, 3.0, INK)
    f.dot(640, 222, 3.4, OCH)
    f.t(380, 100, "三十一物", size=9, color=LG)
    f.t(620, 226, "又其一", size=8, color=OCH, anchor='end')
    f.t(380, 272, "天子羞百二十品", size=10, color=BR)
    f.line(60, 292, 700, 292, color=LINE, lw=0.8)
    f.t(380, 318, "注云：记者不能次录", size=9, color=LG)
    f.t(380, 346, "记不全，就说不全", size=9, color=INK)
    f.concl("承认有阙，是文献的第一诚实")
    f.save(OUT)


def f1222b():
    f = Fig("不两设", "lj1222b-bu-er")
    f.rect(140, 130, 90, 130, stroke=INK, lw=1.1)
    f.t(185, 176, "脍", size=12, color=INK)
    f.t(185, 210, "细切生肉", size=8, color=LG)
    f.rect(530, 130, 90, 130, stroke=BR, lw=1.1)
    f.t(575, 176, "脯", size=12, color=BR)
    f.t(575, 210, "干肉", size=8, color=LG)
    f.line(250, 196, 366, 196, color=BR, lw=1.0)
    f.gap(300, 196, 316, 196, half=7)
    f.t(308, 178, "二者不并", size=9, color=OCH)
    f.t(380, 300, "士：不贰羹胾　庶人耆老：不徒食", size=9, color=BR)
    f.t(380, 330, "减的是重复的那一样，不是必需的那一样", size=9, color=LG)
    f.t(380, 366, "等级一级一级往下减，底线留住", size=9, color=INK)
    f.concl("节制删重复，不删底线")
    f.save(OUT)


def f1223b():
    f = Fig("两条坐标：时与物", "lj1223b-liang-zuo-biao")
    # 上：随时
    f.t(100, 104, "时", size=9, color=LG, anchor='start')
    f.rect(130, 112, 220, 96, stroke=INK, lw=0.9)
    f.t(240, 136, "春", size=10, color=INK)
    f.t(240, 162, "脍用葱", size=9, color=BR)
    f.t(240, 186, "豚用韭", size=9, color=BR)
    f.rect(420, 112, 220, 96, stroke=INK, lw=0.9)
    f.t(530, 136, "秋", size=10, color=INK)
    f.t(530, 162, "脍用芥", size=9, color=BR)
    f.t(530, 186, "豚用蓼", size=9, color=BR)
    f.line(60, 228, 700, 228, color=LINE, lw=0.8)
    # 下：随物
    f.t(100, 254, "物", size=9, color=LG, anchor='start')
    rows = [("脂", "葱", 260), ("膏", "薤", 288), ("三牲", "藙", 316), ("家畜", "醯", 344), ("野兽", "梅", 372)]
    for a_, b_, y in rows:
        f.t(150, y, a_, size=9, color=INK, anchor='start')
        f.arr(196, y - 4, 246, y - 4, BR, 0.9)
        f.t(262, y, b_, size=9, color=BR, anchor='start')
    f.t(560, 270, "春葱秋芥：同一物，两季两配", size=9, color=LG, anchor='start')
    f.t(560, 298, "通则之外，例外也写明", size=9, color=OCH, anchor='start')
    f.t(560, 326, "雉芗无蓼", size=9, color=OCH, anchor='start')
    f.concl("配味随时随物，不一套套遍")
    f.save(OUT)


def f1224b():
    f = Fig("去害与治择", "lj1224b-qu-ze")
    f.line(90, 110, 90, 330, color=INK, lw=1.3)
    f.t(90, 100, "去", size=10, color=INK)
    gones = ["狼肠", "狗肾", "狸脊", "兔尻", "狐首", "豚脑", "鱼乙", "鳖丑"]
    for i, g in enumerate(gones):
        y = 140 + i * 22
        f.t(110, y, g, size=8, color=INK, anchor='start')
    f.line(400, 110, 400, 330, color=OCH, lw=1.3)
    f.t(400, 100, "择", size=10, color=OCH)
    keeps = [("肉", "脱"), ("鱼", "作"), ("枣", "新"), ("栗", "撰"), ("桃", "胆"), ("梨", "攒")]
    for i, (a, b) in enumerate(keeps):
        y = 145 + i * 30
        f.t(420, y, a, size=9, color=LG, anchor='start')
        f.t(470, y, b, size=10, color=OCH, anchor='start')
        f.line(462, y - 3, 462, y + 3, color=LINE, lw=2)
    f.t(380, 360, "皆为不利人也——九条归一个理由", size=9, color=BR)
    f.concl("去害有由，治择有专名")
    f.save(OUT)


def f1225b():
    f = Fig("六征，六味", "lj1225b-yin-sheng-qiu-yi")
    rows = [("牛", "夜鸣", "庮", 122), ("羊", "泠毛毳", "膻", 158), ("狗", "赤股躁", "臊", 194),
            ("鸟", "皫色沙鸣", "郁", 230), ("豕", "望视交睫", "星", 266), ("马", "黑脊般臂", "蝼", 302)]
    f.line(120, 106, 120, 316, color=INK, lw=1.2)
    for a, b, c, y in rows:
        f.t(132, y, a, size=10, color=INK, anchor='start')
        f.arr(172, y - 4, 230, y - 4, BR, 0.9)
        f.t(246, y, b, size=9, color=LG, anchor='start')
        f.arr(340, y - 4, 396, y - 4, BR, 0.9)
        f.t(412, y, c, size=10, color=OCH, anchor='start')
    f.t(560, 140, "改读", size=9, color=OCH)
    f.t(560, 168, "腥→星", size=9, color=LG)
    f.t(560, 192, "漏→蝼", size=9, color=LG)
    f.t(560, 232, "弃", size=9, color=OCH)
    f.t(560, 256, "翠・胖・奥", size=8, color=LG)
    f.t(560, 278, "肝・肾・胃", size=8, color=LG)
    f.t(380, 360, "牲有病征，肉有其味——察肉先察畜", size=9, color=BR)
    f.concl("看征兆，不看单点")
    f.save(OUT)


def f1226b():
    f = Fig("四级切法：菹・轩・辟鸡・宛脾", "lj1226b-qie-fa-si-ji")
    ys = [110, 178, 246, 314]
    names = [("菹", "聂而不切"), ("轩", "聂而不切"), ("辟鸡", "聂而切之"), ("宛脾", "聂而切之")]
    for i, (a, b) in enumerate(names):
        y = ys[i]
        f.rect(150, y, 110, 34, stroke=OCH if i > 1 else INK, lw=1.1)
        f.t(205, y + 22, a, size=11, color=OCH if i > 1 else INK)
        f.t(276, y + 22, b, size=9, color=LG, anchor='start')
        if i < 3:
            f.line(205, y + 34, 205, ys[i + 1], color=BR, lw=0.9)
            f.line(205, y + 34, 205, ys[i + 1], color=P, lw=0.1)
    f.line(430, 110, 430, 348, color=LINE, lw=0.8)
    f.t(470, 130, "刀口一变", size=9, color=BR)
    f.t(470, 154, "名字就换", size=9, color=BR)
    f.t(380, 384, "脍必先轩：细切之前先大切", size=9, color=LG)
    f.concl("法随材变，名随法变")
    f.save(OUT)


def f1227b():
    f = Fig("无等与有等", "lj1227b-wu-deng")
    f.t(90, 118, "羹食", size=9, color=LG)
    f.rect(110, 128, 180, 22, stroke=INK, lw=1.0)
    f.rect(300, 128, 180, 22, stroke=INK, lw=1.0)
    f.t(370, 168, "等长：无等", size=9, color=BR)
    f.t(90, 210, "庶羞", size=9, color=LG)
    for i, (lab, w) in enumerate([("天子", 220), ("诸侯", 180), ("大夫", 140), ("士", 110)]):
        y = 222 + i * 30
        f.rect(110, y, w, 20, stroke=OCH, lw=0.9)
        f.t(110 + w + 10, y + 15, lab, size=9, color=LG, anchor='start')
    f.t(380, 360, "等级挪到「多余」上：庶羞乃异耳", size=9, color=BR)
    f.concl("必需平权，多余分等")
    f.save(OUT)


def f1228b():
    f = Fig("养老：十年一格", "lj1228b-shi-nian-yi-ge")
    f.line(100, 170, 700, 170, color=INK, lw=1.2)
    for i, lab in enumerate(["五十", "六十", "七十", "八十", "九十"]):
        x = 130 + i * 140
        f.line(x, 150, x, 190, color=INK, lw=1.4)
        f.t(x, 142, lab, size=9, color=LG)
    f.t(130, 214, "乡", size=9, color=BR)
    f.t(270, 214, "国", size=9, color=BR)
    f.t(410, 214, "学", size=9, color=BR)
    f.t(550, 214, "朝", size=9, color=BR)
    f.t(690, 214, "就室", size=9, color=BR)
    f.t(380, 258, "异粻・宿肉・二膳・常珍・不违寝", size=9, color=LG)
    f.t(380, 292, "岁制・时制・月制・日脩", size=9, color=LG)
    f.t(380, 334, "五十不从力政，七十致政", size=9, color=BR)
    f.t(380, 366, "此节皆《王制》文，记者重录而不删", size=9, color=OCH)
    f.concl("优待按年递增，仪节按体递减")
    f.save(OUT)


def f1229b():
    f = Fig("四层养：心最内", "lj1229b-si-ceng")
    layers = ["饮食", "寝处", "耳目", "心・志"]
    for i in range(4):
        x = 140 + i * 24
        y = 100 + i * 24
        wd = 480 - i * 48
        ht = 232 - i * 48
        f.rect(x, y, wd, ht, stroke=OCH if i == 3 else INK, lw=1.0)
        f.t(x + 12, y + 20, layers[i], size=9,
            color=OCH if i == 3 else LG, anchor='start')
    f.t(380, 214, "心", size=13, color=OCH)
    f.t(380, 240, "不违其志", size=9, color=OCH)
    f.t(380, 360, "乐其心为第一层，饮食为最外一层", size=9, color=BR)
    f.t(380, 388, "终身者，终孝子之身", size=9, color=LG)
    f.concl("养先养心，孝在一生")
    f.save(OUT)


def f1230b():
    f = Fig("宪与乞言", "lj1230b-wei-qi-li")
    f.rect(80, 118, 240, 190, stroke=INK, lw=1.0)
    f.rect(440, 118, 240, 190, stroke=OCH, lw=1.0)
    f.t(200, 146, "五帝", size=10, color=INK)
    f.t(200, 180, "宪", size=11, color=INK)
    f.t(200, 208, "养气体", size=9, color=LG)
    f.t(200, 244, "不乞言", size=10, color=BR)
    f.t(200, 278, "有善则为惇史", size=9, color=LG)
    f.t(560, 146, "三王", size=10, color=OCH)
    f.t(560, 180, "宪・乞言", size=11, color=OCH)
    f.t(560, 208, "养老而后求言", size=9, color=LG)
    f.t(560, 244, "微其礼", size=10, color=OCH)
    f.t(560, 278, "皆有惇史", size=9, color=LG)
    f.arr(320, 212, 440, 212, BR, 1.0)
    f.t(380, 198, "又", size=9, color=BR)
    f.t(380, 344, "依违言之，求而不切：问得太急，敬就变成取", size=9, color=BR)
    f.concl("求其言而能不留痕，才算敬")
    f.save(OUT)


for fn in (f1221b, f1222b, f1223b, f1224b, f1225b,
           f1226b, f1227b, f1228b, f1229b, f1230b):
    fn()
print("done 10 fig 146")
