# -*- coding: utf-8 -*-
# LJ1126–LJ1132 图二·义理图
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def f1126b():
    f = Fig("求而未得", "lj1126b-san-zhao")
    f.rect(120, 130, 160, 110, stroke=INK, lw=1.1)
    f.t(200, 156, "庭", size=10)
    f.t(200, 180, "纳牲", size=9, color=LG)
    f.rect(300, 130, 160, 110, stroke=INK, lw=1.1)
    f.t(380, 156, "室", size=10)
    f.t(380, 180, "血毛", size=9, color=LG)
    f.rect(480, 130, 160, 110, stroke=OCH, lw=1.1)
    f.t(560, 156, "堂", size=10)
    f.t(560, 180, "羹定", size=9, color=LG)
    f.t(380, 286, "三诏皆不同位", size=9, color=BR)
    f.t(380, 330, "於彼乎？於此乎？", size=11, color=OCH)
    f.t(380, 380, "不知神之所在，故把礼铺满整个空间", size=9, color=LG)
    f.concl("繁琐不是确信，是犹疑的补偿")
    return f


def f1127b():
    f = Fig("质文察神", "lj1127b-zhi-wen-cha-shen")
    for i, (lab, n, word) in enumerate((("一献", 1, "质"), ("三献", 3, "文"), ("五献", 5, "察"), ("七献", 7, "神"))):
        y = 140 + i * 62
        f.t(120, y + 16, lab, size=9, color=LG, anchor="end")
        for k in range(n):
            f.dot(200 + k * 46, y + 12, 4, INK if i < 3 else BR)
        f.t(560, y + 16, word, size=11, color=OCH)
    f.t(380, 400, "群小祀 → 社稷五祀 → 四望山川 → 先公", size=9, color=BR)
    f.concl("礼越往上，越有在场感")
    return f


def f1128b():
    f = Fig("庭实之序", "lj1128b-ting-shi")
    rows = (("龟", "先知"), ("金", "见情"), ("帛璧", "尊德"), ("杂物", "共财"))
    for i, (a, b) in enumerate(rows):
        y = 130 + i * 62
        f.rect(150, y, 260, 30, stroke=INK if i < 3 else LINE, lw=1.0)
        f.t(280, y + 20, a, size=10)
        f.t(440, y + 20, b, size=9, color=OCH, anchor="start")
    f.arr(120, 145, 140, 145, color=BR, lw=0.9)
    f.t(120, 130, "前列", size=9, color=LG, anchor="start")
    f.t(380, 400, "知在最先，情在其次，德在其上，财在其末", size=9, color=BR)
    f.concl("礼的排序，就是价值判断")
    return f


def f1129b():
    f = Fig("礼其本也", "lj1129b-ren-yi-zhi-ben")
    for x, lab in ((150, "敬"), (300, "仁"), (450, "忠"), (600, "义")):
        f.t(x, 160, lab, size=11, color=BR)
    f.line(150, 186, 600, 186, color=LINE, lw=1.0)
    f.arr(380, 190, 380, 232, color=BR, lw=1.0)
    f.rect(280, 236, 200, 90, stroke=INK, lw=1.2)
    f.t(380, 288, "礼", size=16)
    f.t(380, 366, "行合於礼则有仁义，不合则无", size=9, color=BR)
    f.concl("不看宣言，看行礼")
    return f


def f1130b():
    f = Fig("不偏故能受", "lj1130b-zhong-xin")
    f.ring(300, 190, 70, BR, 1.1)
    f.t(300, 196, "甘", size=12, color=OCH)
    f.t(300, 286, "不主一味", size=9, color=LG)
    f.rect(470, 140, 90, 90, stroke=INK, lw=1.1)
    f.t(515, 196, "白", size=12)
    f.t(515, 266, "不主一色", size=9, color=LG)
    f.arr(380, 190, 430, 190, color=LINE, lw=1.0)
    f.t(380, 330, "质素为本，故能包受众味与众采", size=9, color=BR)
    f.t(380, 380, "无忠信，则礼不虚道", size=9, color=LG)
    f.concl("礼不认才华，只认底子")
    return f


def f1131b():
    f = Fig("四重不足以", "lj1131b-si-bu-zu")
    rows = (("诵诗三百", 120, "不足一献"), ("一献", 200, "不足大飨"), ("大飨", 280, "不足大旅"), ("大旅", 360, "不足飨帝"))
    for i, (a, w, b) in enumerate(rows):
        y = 140 + i * 66
        f.rect(150, y, w, 26, stroke=INK, lw=1.0)
        f.t(140, y + 18, a, size=9, color=LG, anchor="end")
        f.t(150 + w + 12, y + 18, b, size=9, color=BR, anchor="start")
    f.t(380, 410, "越往上，礼越不是学会，是够得着", size=9, color=BR)
    f.concl("毋轻议礼")
    return f


def f1132b():
    f = Fig("交接口", "lj1132b-jiao-hu")
    f.rect(180, 130, 180, 110, stroke=INK, lw=1.0)
    f.t(270, 160, "室事", size=10)
    f.t(270, 196, "交乎户", size=9, color=OCH)
    f.line(360, 185, 380, 185, color=BR, lw=1.0)
    f.line(380, 170, 380, 200, color=OCH, lw=1.2)
    f.rect(400, 130, 180, 110, stroke=INK, lw=1.0)
    f.t(490, 160, "堂事", size=10)
    f.t(490, 196, "交乎阶", size=9, color=OCH)
    f.t(380, 290, "礼数一条未减，只把交接点挪了", size=9, color=BR)
    f.t(380, 340, "质明而始，晏朝而退", size=9, color=LG)
    f.concl("知礼的标准，是把礼办得成")
    return f


for fn in (f1126b, f1127b, f1128b, f1129b, f1130b, f1131b, f1132b):
    fn().save(OUT)
print("ok")
