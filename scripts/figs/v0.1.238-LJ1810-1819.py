# -*- coding: utf-8 -*-
import sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

f = Fig("声从源出，不从器出", "lj1810b-fa-sheng")
f.ring(210, 230, 26, BR, 1.1)
f.t(210, 236, "源", 10, INK)
f.line(236, 230, 320, 230, BR, 1.0)
f.line(236, 210, 320, 196, BR, 0.9)
f.line(236, 250, 320, 264, BR, 0.9)
f.rect(320, 176, 240, 120, LINE, P, 1.0, "4,3")
f.t(440, 148, "声", 9, LG)
for i in range(3):
    f.line(332, 196 + i * 30, 548, 196 + i * 30, LG, 0.8)
f.t(440, 292, "器只是渠", 8.5, LG)
f.t(380, 342, "无源而修渠，渠终是空的", 9.5, BR)
f.t(380, 368, "次序:养心在前，作声在后", 9, LG)
f.rect(180, 386, 400, 28, LINE, P, 0.9, "4,3")
f.t(380, 405, "听声可知其心，故乐不可以为伪", 8.5, LG)
f.concl("然后发以声音")
f.save(FIG)

f = Fig("文是让质显，不是让质隐", "lj1811b-wen-qin")
f.ring(330, 240, 74, BR, 1.0)
f.t(330, 246, "质", 12, INK)
f.ring(330, 240, 96, OCH, 1.1)
f.t(330, 120, "饰", 9, OCH)
f.t(500, 200, "饰而见质：文", 9, LG)
f.t(500, 230, "饰而掩质：伪", 9, OCH)
f.t(380, 356, "文饰之为文，在使本来有的东西更清楚", 9.5, BR)
f.t(380, 382, "今之包装，多反其道", 9, LG)
f.rect(180, 400, 400, 26, LINE, P, 0.9, "4,3")
f.t(380, 418, "先问:它让人看见东西，还是只看见包装", 8.5, LG)
f.concl("而文以琴瑟")
f.save(FIG)

f = Fig("乐不止于耳:耳、手、身", "lj1812b-dong-gan")
for i, (nm, note) in enumerate([("耳", "闻声"), ("手", "执器"), ("身", "动形")]):
    x = 200 + i * 140
    f.ring(x, 200, 28, BR if i < 2 else OCH, 1.1)
    f.t(x, 206, nm, 11, INK if i < 2 else OCH)
    f.t(x, 244, note, 8.5, LG)
    if i < 2:
        f.arr(x + 32, 200, x + 104, 200, BR, 0.9)
f.t(380, 300, "身动则血气行，气行则所存者落实", 9.5, BR)
f.t(380, 326, "只用耳，乐止于情绪", 9, LG)
f.rect(180, 344, 400, 28, LINE, P, 0.9, "4,3")
f.t(380, 363, "舞有节，故动不流于乱", 8.5, LG)
f.concl("动以干戚")
f.save(FIG)

f = Fig("主从定，乐乃成", "lj1813b-shi-yu")
for i, (nm, w, c) in enumerate([("主声", 180, BR), ("从声", 130, LINE), ("饰", 90, OCH)]):
    f.rect(380 - w / 2, 170 + i * 56, w, 30, c, P, 1.0)
    f.t(380, 190 + i * 56, nm, 9, INK if i < 2 else OCH)
f.t(380, 348, "人人要当主角，则处处加声而无乐", 9.5, BR)
f.t(380, 374, "从者不抢，却把主声托住", 9, LG)
f.rect(180, 392, 400, 28, LINE, P, 0.9, "4,3")
f.t(380, 411, "位有尊卑，非关高低", 8.5, LG)
f.concl("饰以羽旄，从以箫管")
f.save(FIG)

f = Fig("三所俱到，德乃全", "lj1814b-fen-guang")
f.ring(380, 240, 30, OCH, 1.3)
f.t(380, 246, "光", 10, OCH)
for i, (nm, x, y) in enumerate([("天神", 380, 150), ("地祇", 240, 300), ("祖考", 520, 300)]):
    f.ring(x, y, 22, BR, 1.0)
    f.t(x, y + 5, nm, 8.5, LG)
    f.line(x, y + (22 if y > 240 else -22), 380 + (x - 380) * 0.18, 240 + (y - 240) * 0.18, BR, 0.9)
f.t(380, 366, "至德本在，乐只是把它点着", 9.5, BR)
f.t(380, 392, "感通是德之交，不是交易", 9, LG)
f.rect(180, 410, 400, 28, LINE, P, 0.9, "4,3")
f.t(380, 429, "以术动者，愈切而德愈薄", 8.5, LG)
f.concl("奋至德之光")
f.save(FIG)

f = Fig("调一处，顺百处", "lj1815b-dong-si")
f.rect(340, 196, 80, 60, OCH, P, 1.1)
f.t(380, 232, "气", 11, OCH)
f.t(380, 180, "四时之气", 8.5, LG)
for i in range(4):
    x = 180 + i * 140
    f.line(380, 262, x, 320, BR, 0.8)
    f.rect(120 + i * 140, 320, 120, 26, LINE, P, 0.9)
    f.t(180 + i * 140, 338, ["春", "夏", "秋", "冬"][i], 8.5, LG)
f.t(380, 366, "乐和则气序不乱，风雨自顺", 9.5, BR)
f.t(380, 392, "秩序是顺出来的，不是管出来的", 9, LG)
f.concl("动四气之和，以著万物之理")
f.save(FIG)

f = Fig("象有两体:清者上，厚者下", "lj1816b-xiang-tian")
for i in range(3):
    f.line(220, 168 + i * 12, 540, 168 + i * 12, LINE, 0.9)
f.t(380, 156, "人声:清而明", 9, BR)
for i in range(3):
    f.rect(240, 262 + i * 14, 280, 10, BR, P, 0.9)
f.t(380, 244, "钟鼓:广而厚", 9, BR)
f.t(380, 344, "象是似，不是是", 9.5, BR)
f.t(380, 370, "声不真则象不立", 9, LG)
f.rect(180, 388, 400, 28, LINE, P, 0.9, "4,3")
f.t(380, 407, "象不立，则宏大为布景", 8.5, LG)
f.concl("清明象天，广大象地")
f.save(FIG)

f = Fig("循环不是重复", "lj1817b-zhong-shi")
f.ring(200, 240, 60, BR, 1.0)
for i in range(4):
    ang = i * math.pi / 2
    f.dot(200 + 60 * math.cos(ang), 240 + 60 * math.sin(ang), 2.2, BR)
f.t(200, 330, "环:终而复始", 8.5, LG)
xs = []
for i in range(70):
    a = i * math.pi / 18
    r = 10 + i * 0.9
    xs.append((560 + r * math.cos(a), 210 + r * math.sin(a)))
f.path("M" + " L".join("%.1f,%.1f" % p for p in xs), OCH, P, 1.1)
f.t(560, 330, "螺:每圈不同", 8.5, LG)
f.t(380, 362, "四时终而复始，而每一年不是前一年", 9.5, BR)
f.t(380, 388, "把循环做成照抄，是原地打转", 9, LG)
f.concl("终始象四时，周还象风雨")
f.save(FIG)

f = Fig("先定其位，再言其多", "lj1818b-wu-se")
for i in range(5):
    x = 170 + i * 90
    f.rect(x, 180, 64, 40, BR if i % 2 == 0 else LINE, P, 1.0)
    f.t(x + 32, 206, ["青", "赤", "黄", "白", "黑"][i], 9, LG)
    f.line(x + 32, 180, x + 32, 240, LG, 0.7, "3,3")
f.t(380, 262, "各依其行:有分", 8.5, LG)
f.t(380, 320, "多而无位，反谓之乱", 9.5, BR)
f.t(380, 346, "文之贵不在多，在各有其位", 9, LG)
f.concl("五色成文而不乱")
f.save(FIG)

f = Fig("准在节上，不在快慢", "lj1819b-ba-feng")
f.rect(160, 220, 440, 26, LINE, P, 1.0)
for i in range(9):
    x = 175 + i * 55
    f.line(x, 246, x, 266, BR, 1.0)
    f.t(x, 284, str(i * 45), 7.5, LG)
f.t(380, 200, "八节:四立、二分、二至", 8.5, LG)
f.arr(300, 322, 300, 300, OCH, 0.9)
f.t(360, 326, "应节而至", 8.5, OCH)
f.t(380, 366, "不先不后、不暴不烈，是最高的一种准", 9.5, BR)
f.t(380, 392, "乐得其度，则风气应节", 9, LG)
f.concl("八风从律而不奸")
f.save(FIG)
print("ok")
