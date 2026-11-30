# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 1029b 举一治之柄
f = Fig("柄　之　喻", "lj1029b-ju-yi-zhi-bing")
f.rect(200, 118, 130, 44, stroke=LINE, lw=0.9)
f.t(265, 146, "刃", size=10, color=LG)
f.rect(330, 118, 180, 44, stroke=BR, lw=1.3)
f.t(420, 146, "柄", size=12, color=BR)
f.t(265, 180, "发力处", size=8, color=LG)
f.t(420, 180, "握处", size=8, color=BR)
f.t(380, 214, "礼不在政之前后，在政之握处", size=9, color=BR)
f.t(380, 246, "没有柄，刃无处可施", size=9, color=LG)
f.t(380, 278, "握不稳，力气越大越伤己", size=9, color=OCH)
f.t(380, 312, "工具之喻，正言其不可缺", size=9, color=LG)
f.t(380, 348, "最好的定义，写在一串反例之后", size=9, color=BR)
f.concl("礼者，君之握，不是君之绳。")
f.save(OUT)

# 1030b 四事之用
f = Fig("四　事　用", "lj1030b-si-shi-zhi-yong")
rows = (("别嫌", "藏", "寡妇不夜哭"), ("明微", "显", "君子表微"), ("傧鬼神", "接", "以宾礼接神"), ("考制度", "成", "考者，成也"))
for i, (a, b, c) in enumerate(rows):
    y = 112 + i * 56
    f.rect(150, y, 120, 42, stroke=INK, lw=0.9)
    f.t(210, y + 28, a, size=10)
    f.t(300, y + 28, b, size=10, color=BR, anchor='start')
    f.t(400, y + 28, c, size=8, color=LG, anchor='start')
f.t(380, 352, "一藏一显，一接一成：用法相反，判在事", size=9, color=BR)
f.concl("同是礼，要知哪一件该藏、哪一件该显。")
f.save(OUT)

# 1031b 政与安
f = Fig("治政　安君", "lj1031b-zheng-yu-an")
f.rect(180, 116, 150, 56, stroke=BR, lw=1.1)
f.t(255, 146, "治政", size=11, color=BR)
f.t(255, 168, "向外", size=8, color=LG)
f.rect(410, 116, 150, 56, stroke=INK, lw=1.0)
f.t(485, 146, "安君", size=11)
f.t(485, 168, "向内", size=8, color=LG)
f.t(380, 206, "礼为之柄，故政得治、位得安", size=9, color=LG)
f.line(130, 234, 630, 234, color=LINE, lw=0.9)
f.t(380, 262, "不是加威，是减危", size=9, color=BR)
f.t(380, 294, "上不安，则民不可治", size=9, color=OCH)
f.t(380, 328, "真正的尊，从安里长出来", size=9, color=BR)
f.concl("制度若不能保护掌权者自身，也保不住别人。")
f.save(OUT)

# 1032b 七环之链
f = Fig("七环之链", "lj1032b-qi-huan-zhi-lian")
chain = ("政不正", "君位危", "臣倍窃", "刑肃", "法无常", "礼无列", "士不民散")
for i, nm in enumerate(chain):
    y = 96 + i * 38
    f.rect(300, y, 160, 28, stroke=(BR if i == 0 else (OCH if i == 6 else INK)), lw=(1.2 if i in (0, 6) else 0.8))
    f.t(380, y + 20, nm, size=9, color=(BR if i == 0 else (OCH if i == 6 else INK)))
    if i < 6:
        f.t(380, y + 34, "↓", size=8, color=LINE)
f.t(560, 130, "首环在政", size=8, color=BR, anchor='start')
f.t(560, 356, "末环在民", size=8, color=OCH, anchor='start')
f.concl("看一件事，先看它在链条的第几环。")
f.save(OUT)

# 1033b 上下二失
f = Fig("上　义　下　耻", "lj1033b-shang-xia-er-shi")
f.rect(170, 118, 180, 60, stroke=INK, lw=1.0)
f.t(260, 146, "大臣：倍", size=10)
f.t(260, 168, "背君行私，越关而去", size=8, color=LG)
f.rect(410, 118, 180, 60, stroke=INK, lw=1.0)
f.t(500, 146, "小臣：窃", size=10)
f.t(500, 168, "职暗位卑，盗府库", size=8, color=LG)
f.t(380, 210, "上层失义，下层失耻", size=9, color=BR)
f.t(380, 242, "信一失，上者走，下者偷", size=9, color=LG)
f.t(380, 276, "义的堤一决，耻的堤挡不住水", size=9, color=OCH)
f.t(380, 312, "不要说人坏，先看是什么让人不必好", size=9, color=BR)
f.concl("人心散的方式，各按其位。")
f.save(OUT)

# 1034b 法无常
f = Fig("愈　严　愈　乱", "lj1034b-fa-wu-chang")
f.rect(190, 116, 150, 56, stroke=OCH, lw=1.1)
f.t(265, 146, "刑肃", size=11, color=OCH)
f.t(265, 168, "急行刑罚", size=8, color=LG)
f.arr(350, 144, 400, 144, color=BR, lw=1.0)
f.rect(408, 116, 150, 56, stroke=INK, lw=1.0)
f.t(483, 146, "法无常", size=11)
f.t(483, 168, "无定准", size=8, color=LG)
f.t(380, 204, "愚君无奈此何，唯知暴怒", size=9, color=LG)
f.line(130, 232, 630, 232, color=LINE, lw=0.9)
f.t(380, 260, "手段的猛烈，与把握成反比", size=9, color=BR)
f.t(380, 292, "以情绪立法，法随情绪而变", size=9, color=OCH)
f.t(380, 326, "法要落在风俗上", size=9, color=LG)
f.t(380, 358, "最严的地方，常也是最破的地方", size=9, color=BR)
f.concl("刑罚越急，法越没有准。")
f.save(OUT)

# 1035b 两轴
f = Fig("横　轴　与　纵　轴", "lj1035b-liang-zhou")
f.line(120, 200, 640, 200, color=INK, lw=1.2)
f.line(380, 100, 380, 300, color=BR, lw=1.2)
f.t(560, 190, "法·横·可否", size=8, color=INK, anchor='start')
f.t(392, 112, "礼·纵·上下", size=8, color=BR, anchor='start')
f.dot(380, 200, 4, OCH)
f.t(380, 328, "两轴皆失，人无处定位", size=9, color=BR)
f.t(380, 360, "仪式的形还在，礼的骨已散", size=9, color=LG)
f.concl("看似并列的两件事，常是一件事的两端。")
f.save(OUT)

# 1036b 士之退
f = Fig("身　走　心　退", "lj1036b-shi-zhi-tui")
f.rect(160, 118, 170, 58, stroke=INK, lw=1.0)
f.t(245, 146, "大臣", size=10)
f.t(245, 168, "身走·可见", size=8, color=LG)
f.rect(430, 118, 170, 58, stroke=BR, lw=1.1)
f.t(515, 146, "士", size=10, color=BR)
f.t(515, 168, "心退·难测", size=8, color=BR)
f.t(380, 206, "礼无列，则士不事其事", size=9, color=LG)
f.t(380, 238, "无名之事，士不肯做", size=9, color=BR)
f.t(380, 272, "位乱→士退→事废→位更乱", size=9, color=OCH)
f.t(380, 310, "最懂的人最先沉默", size=9, color=BR)
f.concl("看不见的退出，是更彻底的退出。")
f.save(OUT)

# 1037b 服与归
f = Fig("服　畏　归　愿", "lj1037b-fu-yu-gui")
f.rect(190, 116, 150, 56, stroke=LG, lw=0.9)
f.t(265, 146, "服", size=12, color=LG)
f.t(265, 168, "畏", size=8, color=LG)
f.rect(410, 116, 150, 56, stroke=BR, lw=1.2)
f.t(485, 146, "归", size=12, color=BR)
f.t(485, 168, "愿", size=8, color=BR)
f.t(380, 204, "此处不再像家，故民弗归", size=9, color=LG)
f.line(130, 234, 630, 234, color=LINE, lw=0.9)
f.t(380, 262, "同因两果：法失，民散", size=9, color=LG)
f.t(380, 294, "留人容易，留心难", size=9, color=OCH)
f.t(380, 328, "所有道理的终点，是人还愿不愿留下", size=9, color=BR)
f.concl("不是不服管，是不肯把这里当家。")
f.save(OUT)

# 1038b 国之病
f = Fig("四　面　皆　病", "lj1038b-guo-zhi-bing")
for i, (a, b) in enumerate((("君危于上", "臣叛于下"), ("刑肃严重", "风俗凋敝"))):
    y = 112 + i * 56
    f.rect(160, y, 180, 42, stroke=INK, lw=0.9)
    f.t(250, y + 28, a, size=9)
    f.rect(400, y, 180, 42, stroke=INK, lw=0.9)
    f.t(490, y + 28, b, size=9)
f.rect(300, 240, 160, 40, stroke=BR, lw=1.2)
f.t(380, 266, "疵国", size=12, color=BR)
f.t(380, 306, "皆国之病：不是一处，是一身", size=9, color=OCH)
f.t(380, 338, "判得重，却留了救的口", size=9, color=BR)
f.concl("说病不说亡：国还可医。")
f.save(OUT)

print("done")
