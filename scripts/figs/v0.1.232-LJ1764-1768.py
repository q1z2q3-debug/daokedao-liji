# -*- coding: utf-8 -*-
import sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 1764 大事
f = Fig("悲伤也需要一个能安放它的形式", "lj1764b-da-shi")
f.rect(230, 160, 300, 96, LINE, P, 1.0, "5,4")
f.t(380, 200, "死丧", 13, INK)
f.t(380, 226, "哀：情之至痛", 8.5, LG)
f.line(380, 256, 380, 288, BR, 1.0)
f.rect(300, 288, 160, 46, OCH, P, 1.1)
f.t(380, 318, "礼：表其哀", 10.5, OCH)
f.t(380, 366, "表，不是禁：哭有节，服有等，日有限", 9, BR)
f.t(380, 392, "不是压情，是替情撑住", 9.5, OCH)
f.concl("是故先王有大事，必有礼以哀之")
f.save(FIG)

# 1765 大福
f = Fig("高兴也要有分寸，不然就成了疯", "lj1765b-da-fu")
f.line(120, 300, 640, 300, BR, 1.3)
f.path("M230,300 Q230,240 300,240 Q370,240 370,300", OCH, None, 1.2)
f.t(300, 276, "哀", 13, OCH)
f.path("M400,300 Q400,232 470,232 Q540,232 540,300", BR, None, 1.2)
f.t(470, 268, "乐", 13, INK)
f.line(190, 320, 620, 320, LINE, 0.9, "5,4")
f.t(380, 344, "同一「礼」字，管哭，也管笑", 9.5, BR)
f.rect(180, 356, 400, 30, LINE, P, 0.9, "4,3")
f.t(380, 376, "喜要有托，不然喜就散了", 8.5, LG)
f.concl("有大福，必有礼以乐之")
f.save(FIG)

# 1766 哀乐之分皆以礼终
f = Fig("情绪可以有，收场得有个样子", "lj1766b-ai-le-fen")
f.line(100, 240, 600, 240, BR, 1.2)
f.arr(600, 240, 640, 240, BR, 1.2)
f.dot(200, 240, 4, LG)
f.t(200, 220, "情起", 8.5, LG)
f.line(340, 240, 340, 220, LINE, 0.9)
f.line(340, 240, 340, 260, LINE, 0.9)
f.t(340, 206, "分", 9, LG)
f.dot(520, 240, 4.5, OCH)
f.t(520, 220, "礼终", 9, OCH)
f.t(380, 300, "情为之始，礼为之终", 9.5, BR)
f.t(380, 326, "情自己收不住，礼替它收", 9, LG)
f.rect(180, 342, 400, 30, LINE, P, 0.9, "4,3")
f.t(380, 362, "哭有卒哭，喜有撤俎", 8.5, LG)
f.t(380, 396, "礼不劝你想开，它给你一个「完」的形状", 9, OCH)
f.concl("哀乐之分，皆以礼终")
f.save(FIG)

# 1767 圣人所乐
f = Fig("自己先被打动，才谈得上打动别人", "lj1767b-sheng-ren")
f.ring(260, 240, 40, BR, 1.2)
f.t(260, 248, "圣", 20, INK)
f.t(260, 300, "先自乐于其中", 8.5, LG)
for i in range(3):
    f.path("M320,%d Q380,%d 440,%d" % (214 + i * 22, 198 + i * 30, 214 + i * 22), LG if i else BR, None, 1.1)
f.rect(470, 200, 100, 90, OCH, P, 1.1)
f.t(520, 252, "乐", 16, OCH)
f.t(380, 344, "「可以」二字：能善民心，非必然善", 9.5, BR)
f.rect(180, 356, 400, 30, LINE, P, 0.9, "4,3")
f.t(380, 376, "善在所用，不在其器", 8.5, LG)
f.concl("乐也者，圣人之所乐也")
f.save(FIG)

# 1768 著其教
f = Fig("风气可以改，但要有人长期去做", "lj1768b-zhu-jiao")
f.rect(280, 130, 200, 44, OCH, P, 1.1)
f.t(380, 158, "司乐 · 著其教", 10, OCH)
f.line(380, 174, 380, 200, BR, 1.0)
d = []
for i in range(0, 250, 4):
    d.append("%.0f,%.0f" % (140 + i, 244 - 24 * math.sin(i / 46.0)))
f.path("M" + " L".join(d), BR, None, 1.2)
f.t(264, 284, "风：水土之气，数代乃移", 8.5, BR)
f.line(130, 316, 620, 316, LINE, 0.9, "5,4")
d = []
for i in range(0, 240, 10):
    d.append("%.0f,%.0f" % (390 + i, 340 + (9 if (i // 10) % 2 else -9)))
f.path("M" + " L".join(d), OCH, None, 1.2)
f.t(504, 372, "俗：君上之情，一年可变", 8.5, OCH)
f.t(380, 400, "感人不难，难在使之常", 9.5, BR)
f.concl("其感人深，其移风易俗，故先王著其教焉")
f.save(FIG)
print("ok")
