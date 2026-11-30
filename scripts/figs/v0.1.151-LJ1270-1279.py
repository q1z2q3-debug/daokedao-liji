# -*- coding: utf-8 -*-
"""v0.1.151 批（LJ1270-LJ1279）图二·义理图"""
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, INK, OCH, BR, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"
os.makedirs(OUT, exist_ok=True)


def f1270b():
    f = Fig("十二旒：数即是位", "lj1270b-shi-er-liu")
    f.line(110, 250, 650, 250, BR, 1.2)
    for i in range(12):
        x = 150 + i * 40
        f.line(x, 250, x, 268, BR, 0.9)
        f.dot(x, 268, 2.2, OCH if i == 11 else INK)
    f.t(380, 210, "十有二旒", 12, INK)
    f.t(380, 300, "前后皆垂：转过身去，垂还在", 10, LG)
    f.t(380, 336, "礼不靠形容词表尊，靠数目", 10, BR)
    f.concl("冕上的每一旒都数得清——礼先把尊贵做成了可数的东西")
    f.save(OUT)


def f1271b():
    f = Fig("三方：东、南、中", "lj1271b-dong-nan")
    f.rect(180, 110, 400, 230, stroke=LG, lw=0.9)
    f.dot(380, 225, 7, OCH)
    f.t(380, 252, "闰月", 9, OCH)
    f.dot(220, 225, 5, INK)
    f.t(220, 252, "东门・朝日", 9, INK)
    f.dot(540, 225, 5, BR)
    f.t(540, 252, "南门・听朔", 9, BR)
    f.line(235, 225, 360, 225, LG, 0.8)
    f.line(400, 225, 525, 225, LG, 0.8)
    f.t(380, 300, "例外也有站处：立于门中", 10, BR)
    f.t(380, 336, "礼择方而朝，不择便而朝", 10, LG)
    f.concl("朝日向外，听朔向内，闰月立于门中——礼把方向做成了位置")
    f.save(OUT)


def f1272b():
    f = Fig("一服到底，一食有节", "lj1272b-yi-fu-dao-di")
    f.line(380, 120, 380, 380, LG, 1.0)
    f.t(380, 108, "换", 9, OCH)
    f.rect(150, 120, 200, 110, stroke=INK, lw=0.9)
    f.t(250, 156, "皮弁视朝", 10)
    f.t(250, 190, "遂以食・不复朝", 9, LG)
    f.rect(410, 120, 200, 110, stroke=INK, lw=0.9)
    f.t(510, 156, "日中而馂", 10)
    f.t(510, 190, "奏而食", 9, LG)
    f.rect(150, 270, 460, 54, stroke=BR, lw=0.9)
    f.t(380, 292, "卒食・玄端而居", 10, BR)
    f.t(380, 308, "食毕即息：礼连「何时可以松」都写了", 8, LG)
    f.concl("敬在不换，息在换——礼以「不改」示敬，以「改」示息")
    f.save(OUT)


def f1273b():
    f = Fig("动、言、声：三面皆被记", "lj1273b-dong-yan-sheng")
    f.ring(380, 150, 34, INK, 1.2)
    f.t(380, 154, "君", 12)
    for x, a, b in [(150, "左史", "动"), (380, "右史", "言"), (610, "御瞽", "声")]:
        f.rect(x - 60, 280, 120, 46, stroke=BR if a != "御瞽" else OCH, lw=0.9)
        f.t(x, 302, a, 10, OCH if a == "御瞽" else INK)
        f.t(x, 320, b, 9, LG)
        f.line(x, 286, 380, 186, LG, 0.7)
    f.t(380, 372, "分记，才记得全；被记，才肯慎", 10, BR)
    f.concl("一国之君，动与言各有其史——连口气的高低都有人听着")
    f.save(OUT)


def f1274b():
    f = Fig("凶年三减：去文、去饰、去声", "lj1274b-san-jian")
    bars = [("常", 300, LG), ("素服", 200, INK), ("素车", 200, BR), ("食无乐", 120, OCH)]
    y = 150
    for a, w, c in bars:
        f.rect(160, y, w, 30, stroke=c, lw=0.9)
        f.t(160 + w + 12, y + 20, a, 9, c, 'start')
        y += 50
    f.t(380, 340, "灾难先落在尊者身上：先减自己的排场", 10, BR)
    f.t(380, 372, "减的是文与声，不是实与食", 10, LG)
    f.concl("灾不见于民，先见于上——自贬不是自罚，是去文")
    f.save(OUT)


def f1275b():
    f = Fig("天子与诸侯：三事三服", "lj1275b-san-shi-san-fu")
    rows = [("祭", "冕", "冕"), ("朝", "—", "裨冕"), ("听朔", "南门・冕", "大庙・皮弁")]
    f.t(300, 120, "天子", 11, INK)
    f.t(520, 120, "诸侯", 11, BR)
    for i, (a, b, c) in enumerate(rows):
        y = 140 + i * 56
        f.t(150, y + 22, a, 9, LG, 'start')
        f.rect(230, y, 130, 40, stroke=INK, lw=0.9)
        f.t(295, y + 25, b, 9, INK)
        f.rect(450, y, 150, 40, stroke=BR, lw=0.9)
        f.t(525, y + 25, c, 9, BR)
    f.t(380, 330, "低得整齐，才是礼：形可降，事不可废", 10, BR)
    f.t(380, 364, "最近的一档，留给祖先", 10, LG)
    f.concl("三件事、三套服，诸侯的每一件都比天子低一档")
    f.save(OUT)


def f1276b():
    f = Fig("一朝四节：入、视、听、退", "lj1276b-yi-chao-si-jie")
    steps = [("辨色", "臣入", 190), ("日出", "君视朝", 300), ("朝毕", "路寝听政", 410), ("大夫退", "释服", 520)]
    base = 300
    for i, (a, b, x) in enumerate(steps):
        h = 40 + i * 30
        f.rect(x - 45, base - h, 90, h, stroke=INK if i < 3 else BR, lw=0.9)
        f.t(x, base - h - 10, a, 9)
        f.t(x, base + 22, b, 9, LG)
    f.line(120, base, 620, base, LG, 0.8)
    f.t(380, 366, "先劳后逸，次序不可倒", 10, BR)
    f.t(380, 396, "内朝见・路寝办・小寝息", 10, LG)
    f.concl("臣先到、君后出、君后息——迟一步是敬，早一步是勤")
    f.save(OUT)


def f1277b():
    f = Fig("一日两食，一月有朔有忌", "lj1277b-yi-ri-liang-shi")
    rows = [("朝", "特牲・三俎・祭肺", INK), ("夕", "祭牢肉・深衣", INK),
            ("朔月", "少牢・五俎四簋", OCH), ("子卯", "稷食・菜羹", BR)]
    for i, (a, b, c) in enumerate(rows):
        y = 110 + i * 52
        f.t(170, y + 22, a, 9, c, 'start')
        f.rect(220, y, 300, 36, stroke=c, lw=0.9)
        f.t(370, y + 24, b, 9, c)
    f.line(220, 320, 520, 320, LG, 1.0)
    f.t(370, 344, "丰简要按日子分", 10, BR)
    f.concl("一日两食，一丰一简；一月之内，有朔有忌——礼以食记时")
    f.save(OUT)


def f1278b():
    f = Fig("三级之杀，一条底线", "lj1278b-san-deng-zhi-sha")
    bars = [("君・牛", 200, INK), ("大夫・羊", 140, BR), ("士・犬豕", 90, LG)]
    for i, (a, w, c) in enumerate(bars):
        f.rect(180, 120 + i * 56, w, 34, stroke=c, lw=0.9)
        f.t(180 + w + 12, 143 + i * 56, a, 9, c, 'start')
    f.line(180, 320, 620, 320, OCH, 1.4)
    f.t(380, 344, "无故不杀：杀须有名", 10, BR)
    f.t(380, 372, "远庖厨：不忍见其死", 10, LG)
    f.concl("礼不是不杀，是不轻杀；不是不见，是不亲见其死")
    f.save(OUT)


def f1279b():
    f = Fig("六「不」：去饰、去征、去役、去新", "lj1279b-liu-ge-bu")
    cells = [("衣布", 120, 110), ("搢本", 330, 110), ("关梁不租", 540, 110),
             ("山泽不赋", 120, 210), ("土功不兴", 330, 210), ("不造车马", 540, 210)]
    for a, x, y in cells:
        f.rect(x, y, 150, 60, stroke=INK if y < 150 else BR, lw=0.9)
        f.t(x + 75, y + 38, a, 9, INK if y < 150 else BR)
    f.arr(380, 280, 380, 302, BR, 1.0)
    f.t(380, 330, "凶年的礼，是一串「不」", 10, BR)
    f.t(380, 362, "减的是税，不是规矩；先停添新，再谈救旧", 10, LG)
    f.concl("不是寒酸，是把自己放低一格——减自己的排场，护大家的活路")
    f.save(OUT)


for fn in (f1270b, f1271b, f1272b, f1273b, f1274b, f1275b, f1276b, f1277b, f1278b, f1279b):
    fn()
print("done 10 fig 151")
