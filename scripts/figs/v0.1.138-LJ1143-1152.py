# -*- coding: utf-8 -*-
# LJ1143–LJ1152 图二·义理图
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def f1143b():
    f = Fig("可法之限", "lj1143b-zun-xian")
    f.line(140, 240, 620, 240, color=INK, lw=1.1)
    for x, lab, c in ((220, "一代", INK), (330, "二代", INK), (460, "三代", LG), (570, "更远", LINE)):
        f.line(x, 232, x, 248, color=c, lw=1.0)
        f.t(x, 268, lab, size=9, color=c)
    f.line(330, 240, 330, 150, color=BR, lw=1.1)
    f.t(350, 158, "存二王后：得祭始祖、自行正朔", size=8, color=BR, anchor="start")
    f.t(430, 200, "过此，远难为法", size=9, color=LG)
    f.concl("可以尊崇过去，不能让过去成为法律")
    return f


def f1144b():
    f = Fig("位与身的分离", "lj1144b-bu-chen")
    f.t(200, 150, "寓公", size=10, color=OCH)
    f.line(200, 172, 200, 250, color=INK, lw=1.0)
    f.t(200, 274, "不臣 · 位存", size=9, color=INK)
    f.t(520, 150, "其子", size=10, color=LG)
    f.line(520, 172, 520, 200, color=LINE, lw=1.0)
    f.t(520, 224, "不继世", size=9, color=BR)
    f.arr(260, 160, 460, 160, color=BR, lw=0.9)
    f.t(360, 146, "止於一身", size=9, color=BR)
    f.t(380, 330, "恩遇是人的，不是家的", size=9, color=BR)
    f.concl("礼给失败者体面，但体面不遗传")
    return f


def f1145b():
    f = Fig("一国无两君", "lj1145b-bi-jun")
    pts = ((180, "诸侯→天子"), (380, "大夫→诸侯"), (580, "家臣→大夫"))
    for i, (x, lab) in enumerate(pts):
        f.dot(x, 190, 5, INK if i < 2 else BR)
        f.t(x, 216, lab, size=8, color=LG)
        f.line(x, 200, x, 160, color=INK if i < 2 else LINE, lw=0.9)
        f.t(x, 150, "稽首", size=9, color=INK if i < 2 else LG)
    f.xmark(580, 190, 12, BR)
    f.t(380, 286, "多一次稽首，就多一个君", size=9, color=BR)
    f.concl("用少做一次，保唯一")
    return f


def f1146b():
    f = Fig("替对方省礼", "lj1146b-da-er")
    f.line(150, 180, 610, 180, color=INK, lw=1.0)
    f.arr(300, 180, 460, 180, color=BR, lw=1.0)
    f.t(380, 166, "献", size=9, color=BR)
    f.line(460, 210, 420, 210, color=LINE, lw=1.0)
    f.line(340, 210, 300, 210, color=LINE, lw=1.0)
    f.xmark(380, 210, 8, OCH)
    f.t(380, 236, "答礼被省去", size=9, color=LG)
    f.t(380, 286, "我少一步，君就少一步", size=9, color=BR)
    f.concl("真正的恭敬，是让对方不必再回")
    return f


def f1147b():
    f = Fig("存", "lj1147b-cun-shen")
    f.rect(280, 150, 200, 130, stroke=INK, lw=1.1)
    f.t(380, 172, "庙室", size=9, color=LG)
    f.line(330, 250, 330, 210, color=BR, lw=1.2)
    f.t(330, 274, "人立", size=9, color=BR)
    for i in range(6):
        f.dot(90 + i * 34, 200, 3, LINE)
    f.t(180, 280, "乡人逐鬼", size=9, color=LG)
    f.t(380, 330, "神不是自足的：它依人而安", size=9, color=BR)
    f.concl("驱鬼的热闹归众人，安神的静立归君子")
    return f


def f1148b():
    f = Fig("县弧", "lj1148b-xian-hu")
    f.line(200, 130, 200, 290, color=LINE, lw=1.0)
    f.path("M 260 150 Q 330 210 260 270", stroke=INK, lw=1.2)
    f.line(260, 150, 260, 270, color=LINE, lw=0.9)
    f.t(290, 300, "门左悬弓", size=9, color=LG)
    f.t(430, 190, "示有射道", size=9, color=BR, anchor="start")
    f.t(430, 216, "而未能", size=9, color=BR, anchor="start")
    f.t(380, 344, "可以无能，不可假冒", size=9, color=BR)
    f.concl("礼承认身体的无能，但不许假装")
    return f


def f1149b():
    f = Fig("三日成一日", "lj1149b-zhi-yi")
    for i in range(3):
        x = 170 + i * 130
        f.rect(x, 150, 100, 96, stroke=INK if i == 0 else LINE, lw=1.1)
        if i > 0:
            f.line(x, 150, x + 100, 246, color=BR, lw=1.1)
            f.line(x + 100, 150, x, 246, color=BR, lw=1.1)
    f.t(220, 274, "存", size=9, color=BR)
    f.t(480, 274, "伐鼓", size=9, color=BR)
    f.t(380, 316, "鼓属乐，斋中不乐不吊", size=9, color=LG)
    f.concl("斋不是仪式，是一段不许打断的时间")
    return f


def f1150b():
    f = Fig("错在方向", "lj1150b-san-shi")
    f.line(380, 120, 380, 300, color=LINE, lw=1.0)
    f.t(380, 112, "庙门", size=9, color=LG)
    f.t(250, 140, "西", size=11, color=BR)
    f.t(520, 140, "东", size=11, color=LG)
    f.t(250, 190, "祊 · 正位", size=9, color=BR)
    f.t(250, 214, "绎 · 正位", size=9, color=BR)
    f.t(520, 190, "祊 · 鲁在东方", size=9, color=LG)
    f.xmark(520, 212, 8, BR)
    f.t(380, 290, "神位在西，故求神在室、接尸在堂", size=9, color=BR)
    f.concl("礼的错，往往错在方向")
    return f


def f1151b():
    f = Fig("报本反始", "lj1151b-bao-ben")
    for i, (x, lab) in enumerate(((180, "家"), (380, "国"), (580, "丘乘"))):
        f.ring(x, 180, 40, INK if i == 1 else LG, 1.1)
        f.t(x, 186, lab, size=12, color=INK if i == 1 else LG)
        f.t(x, 240, ("中霤" if i == 0 else ("社" if i == 1 else "粢盛")), size=9, color=BR if i == 1 else LG)
    f.arr(222, 172, 338, 172, color=BR, lw=0.9)
    f.arr(422, 172, 538, 172, color=BR, lw=0.9)
    f.arr(538, 206, 222, 206, color=LINE, lw=0.9)
    f.t(380, 226, "报本", size=8, color=LINE)
    f.t(380, 288, "单出里 · 国人毕作 · 共粢盛", size=9, color=BR)
    f.t(380, 326, "把「谢土地」变成全民的年度结算", size=9, color=LG)
    f.concl("地载万物，天垂象：尊天而亲地")
    return f


def f1152b():
    f = Fig("失伍而获", "lj1152b-fan-ming")
    for i in range(3):
        for j in range(2):
            f.dot(230 + i * 60, 170 + j * 44, 4, INK)
    f.t(290, 260, "成阵", size=9, color=INK)
    f.dot(520, 190, 4, BR)
    f.t(520, 222, "一兽", size=9, color=BR)
    f.arr(390, 190, 480, 190, color=OCH, lw=1.0)
    f.t(435, 176, "诱", size=8, color=OCH)
    f.xmark(430, 240, 9, BR)
    f.t(430, 264, "乱伍者，虽获亦罚", size=8, color=BR)
    f.concl("宁可空手，不可乱阵")
    return f


for fn in (f1143b, f1144b, f1145b, f1146b, f1147b, f1148b, f1149b, f1150b, f1151b, f1152b):
    fn().save(OUT)
print("ok")
