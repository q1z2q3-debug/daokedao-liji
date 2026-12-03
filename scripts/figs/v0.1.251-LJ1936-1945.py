# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

f = Fig("尊之者劳", "lj1936b-san-lao")
f.rect(300, 150, 160, 46, BR, P, 1.0)
f.t(380, 178, "其位在上", 8.5, INK)
f.arr(380, 202, 380, 246, OCH, 1.0)
for i, a in enumerate(["袒", "割", "馈", "酳"]):
    x = 200 + i * 80
    f.rect(x, 260, 60, 40, OCH, P, 0.9)
    f.t(x + 30, 286, a, 9, OCH)
f.t(380, 330, "位愈高，所亲者愈下", 9, BR)
f.concl("天子袒而割牲，执酱而馈，执爵而酳")
f.save(FIG)

f = Fig("同列", "lj1937b-zong-gan")
for i in range(5):
    x = 220 + i * 80
    f.ring(x, 200, 16, LINE, 0.9)
f.ring(300, 200, 17, OCH, 1.5)
f.t(300, 206, "冕", 8, OCH)
f.line(220, 250, 540, 250, LINE, 0.8)
f.t(380, 276, "同一条线上，同一种节", 9, BR)
f.t(380, 302, "在上者肯入列，在下者才肯让", 9, LG)
f.concl("冕而总干，亲在舞位")
f.save(FIG)

f = Fig("两头皆通", "lj1938b-si-da")
f.rect(300, 180, 160, 70, BR, P, 1.0)
f.t(380, 210, "周道", 9, INK)
f.t(380, 232, "四达", 8, LG)
f.arr(380, 170, 380, 128, OCH, 0.9)
f.arr(380, 260, 380, 302, OCH, 0.9)
f.arr(290, 215, 236, 215, OCH, 0.9)
f.arr(470, 215, 524, 215, OCH, 0.9)
f.t(380, 330, "四方通达为一层", 8.5, LG)
f.t(380, 354, "礼乐互入为一层", 8.5, BR)
f.concl("周道四达，礼乐交通")
f.save(FIG)

f = Fig("程之长短", "lj1939b-chi-jiu")
f.t(210, 178, "小功", 8, LG)
f.line(250, 196, 330, 196, BR, 1.0)
f.dot(330, 196, 2.5, BR)
f.t(210, 250, "大功", 8.5, INK)
f.line(250, 268, 560, 268, OCH, 1.6)
for x in (330, 445, 560):
    f.dot(x, 268, 2.5, OCH)
f.t(290, 218, "一点即到", 7.5, LG)
f.t(400, 292, "须过数程", 7.5, LG)
f.t(380, 336, "所成者大，所须者久", 9, BR)
f.concl("《武》之迟久，不亦宜乎")
f.save(FIG)

f = Fig("不可去", "lj1940b-bu-li")
f.ring(380, 220, 80, BR, 1.4)
f.line(380, 140, 380, 148, P, 4, None)
f.t(380, 210, "身", 9, INK)
f.t(380, 250, "礼乐常在", 8, LG)
f.t(380, 176, "缺口", 7, OCH)
f.t(380, 330, "一有缺口，即非全人", 9, BR)
f.concl("礼乐不可斯须去身")
f.save(FIG)

f = Fig("自内生", "lj1941b-you-ran")
f.line(220, 300, 540, 300, LINE, 1.0)
stems = [(270, 70), (340, 96), (420, 88), (490, 62)]
for x, h in stems:
    f.path("M%d,300 C%d,%d %d,%d %d,%d" % (x, x - 9, 300 - h // 2, x - 4, 300 - h + 6, x, 300 - h), BR, P, 1.6)
    for k in (0, 1):
        yy = 300 - h + 10 + k * 16
        f.path("M%d,%d C%d,%d %d,%d %d,%d C%d,%d %d,%d %d,%d" % (
            x, yy, x + 12, yy - 4, x + 20, yy - 2, x + 22, yy + 4,
            x + 16, yy + 4, x + 8, yy + 4, x, yy), OCH, OCH, 0.8)
f.t(270, 322, "易", 7.5, LG)
f.t(340, 322, "直", 7.5, LG)
f.t(420, 322, "子", 7.5, LG)
f.t(490, 322, "谅", 7.5, LG)
f.t(380, 356, "四善从里长出来，不从外贴上去", 9, BR)
f.concl("易直子谅之心油然生矣")
f.save(FIG)

f = Fig("三级递", "lj1942b-an-jiu")
xs = [250, 340, 430, 520]
hs = [50, 74, 98, 122]
for i, (x, h) in enumerate(zip(xs, hs)):
    f.rect(x - 22, 300 - h, 44, h, BR if i % 2 == 0 else OCH, P, 0.9)
    f.t(x, 288 - h, ["生", "乐", "安", "久"][i], 9, INK)
f.line(230, 300, 540, 300, INK, 1.0)
f.t(380, 330, "一环扣一环，不跳级", 9, BR)
f.concl("生则乐，乐则安，安则久")
f.save(FIG)

f = Fig("无声之信", "lj1943b-bu-yan")
f.path("M330,190 C330,160 430,160 430,190 L450,190 L450,280 L310,280 L310,190 Z", BR, P, 1.1)
f.t(380, 246, "信", 11, INK)
f.arr(380, 300, 380, 322, OCH, 0.9)
f.t(472, 176, "不鸣", 8, OCH, anchor="start")
f.t(380, 344, "不鸣而四时不失，是为信", 9, BR)
f.concl("天则不言而信，神则不怒而威")
f.save(FIG)

f = Fig("隙生风", "lj1944b-jian-jie")
f.rect(250, 170, 100, 130, BR, P, 1.0)
f.rect(430, 170, 100, 130, OCH, P, 1.0)
f.t(300, 230, "心", 9, INK)
f.t(300, 254, "和乐", 7.5, LG)
f.t(480, 230, "貌", 9, OCH)
f.t(480, 254, "庄敬", 7.5, LG)
f.line(360, 240, 424, 240, P, 2, "4,3")
f.arr(224, 240, 246, 240, INK, 0.9)
f.t(220, 226, "鄙诈", 7.5, INK, anchor="end")
f.arr(546, 240, 524, 240, INK, 0.9)
f.t(550, 226, "易慢", 7.5, INK, anchor="start")
f.t(380, 344, "不和不乐，鄙诈入内；不庄不敬，易慢入内", 8, BR)
f.concl("心中斯须不和不乐，鄙诈之心入之矣")
f.save(FIG)

f = Fig("两层", "lj1945b-nei-wai")
f.ring(380, 220, 74, BR, 0.9)
f.ring(380, 220, 108, LINE, 0.8)
f.t(380, 212, "内和", 8.5, BR)
f.t(380, 234, "乐", 7.5, LG)
f.t(500, 214, "外顺", 8.5, OCH, anchor="start")
f.t(500, 236, "礼", 7.5, LG, anchor="start")
f.t(380, 340, "人不与争，不生轻慢", 9, BR)
f.concl("乐极和，礼极顺")
f.save(FIG)
print("ok")
