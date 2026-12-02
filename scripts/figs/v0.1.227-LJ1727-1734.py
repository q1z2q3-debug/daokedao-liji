# -*- coding: utf-8 -*-
import sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 1727 四时
f = Fig("给够时候，比催得紧要紧", "lj1727b-si-shi")
cx, cy, r = 300, 232, 92
for i, lab in enumerate(["春", "夏", "秋", "冬"]):
    a0 = -90 + i * 90 + 8
    a1 = -90 + (i + 1) * 90 - 8
    d = []
    for k in range(17):
        a = math.radians(a0 + (a1 - a0) * k / 16)
        d.append("%.1f,%.1f" % (cx + r * math.cos(a), cy + r * math.sin(a)))
    f.path("M" + " L".join(d), BR if i % 2 == 0 else LG, None, 1.3)
    a = math.radians(-90 + i * 90 + 45)
    f.t(cx + (r + 24) * math.cos(a), cy + (r + 24) * math.sin(a) + 4, lab, 10, OCH)
f.line(cx, cy + 18, cx, cy - 26, BR, 1.3)
f.line(cx, cy - 4, cx - 13, cy - 20, BR, 1.0)
f.line(cx, cy - 4, cx + 13, cy - 20, BR, 1.0)
f.t(cx, cy + 40, "随其候而生", 8.5, LG)
f.t(544, 208, "节", 10, INK, 'start')
f.t(562, 208, "定其候", 9, LG, 'start')
f.t(544, 240, "暖", 10, INK, 'start')
f.t(562, 240, "发其形", 9, LG, 'start')
f.t(544, 300, "非时而长", 9, BR, 'start')
f.t(544, 320, "谓之夭", 9, BR, 'start')
f.t(380, 360, "先鼓、再奋、再给节、再给暖，最后才谈兴", 9.5, BR)
f.concl("次序一乱，急也急不出东西来")
f.save(FIG)

# 1728 暖
f = Fig("温度对了，事情才发得出来", "lj1728b-nuan")
f.ring(380, 126, 24, OCH, 1.4)
f.t(380, 130, "日", 10, OCH)
f.path("M300,150 Q380,186 460,150", OCH, None, 1.2)
f.t(170, 196, "昼", 9, LG)
f.t(590, 196, "夜", 9, LG)
f.line(120, 206, 250, 206, LINE, 0.9)
f.line(510, 206, 640, 206, LINE, 0.9)
f.ring(380, 236, 17, BR, 1.1)
f.t(380, 240, "月", 9, BR)
f.path("M316,258 Q380,284 444,258", BR, None, 1.0)
f.t(380, 304, "一寒一暑，循环而不骤", 9, LG)
f.ring(380, 322, 7, BR, 1.0)
f.t(380, 348, "煦：温养，非炽烈", 9.5, BR)
f.rect(240, 360, 280, 32, LINE, P, 0.9, "4,3")
f.t(380, 382, "过了成旱，缺了成僵", 8.5, LG)
f.concl("要的是调，不是一味地加")
f.save(FIG)

# 1729 百化兴
f = Fig("条件备齐，等它自己兴", "lj1729b-bai-hua")
f.line(80, 300, 680, 300, BR, 1.4)
for i, lab in enumerate(["鼓", "奋", "动", "暖"]):
    x = 150 + i * 120
    f.dot(x, 300, 4, BR)
    f.t(x, 324, lab, 9, LG)
for i in range(12):
    x = 96 + i * 48
    h = 24 + (i * 37) % 48
    f.line(x, 298, x, 298 - h, BR if i % 3 == 0 else LG, 1.0)
    f.line(x, 298 - h, x - 7, 288 - h, LINE, 0.8)
    f.line(x, 298 - h, x + 7, 288 - h, LINE, 0.8)
f.t(380, 132, "兴", 16, OCH)
f.t(380, 162, "百物化生由天地", 9, LG)
f.t(380, 356, "四事少一件，兴得就勉强", 9.5, BR)
f.rect(230, 368, 300, 32, LINE, P, 0.9, "4,3")
f.t(380, 390, "人只备其条件，不能代其生长", 8.5, LG)
f.concl("「兴」不是「造」")
f.save(FIG)

# 1730 和
f = Fig("和是别后的合，不是混同", "lj1730b-he")
f.path("M110,318 Q250,138 380,226", BR, None, 1.4)
f.path("M650,318 Q510,138 380,226", BR, None, 1.4)
f.ring(380, 226, 11, OCH, 1.4)
f.t(380, 184, "法象", 10, OCH)
f.t(380, 256, "取法，不等于等同", 8.5, LG)
f.t(110, 340, "礼：天地之别", 9, LG, 'start')
f.t(650, 340, "乐：天地之和", 9, LG, 'end')
f.t(380, 300, "先分得清，才合得拢", 9.5, BR)
f.rect(200, 314, 360, 30, LINE, P, 0.9, "4,3")
f.t(380, 336, "分不清而强求合，是混，不是和", 8.5, LG)
f.t(380, 372, "两结并立，才见全书骨架", 9, BR)
f.concl("乐者，天地之和也")
f.save(FIG)

# 1731 化不时
f = Fig("错过时候，比做错事更难补", "lj1731b-bu-shi")
f.line(70, 306, 690, 306, BR, 1.4)
f.rect(280, 214, 200, 90, LINE, P, 1.0, "3,3")
f.t(380, 206, "其时", 9, OCH)
for i in range(4):
    x = 300 + i * 50
    h = 50 + (i % 2) * 12
    f.line(x, 304, x, 304 - h, BR, 1.1)
    f.line(x, 304 - h, x - 6, 294 - h, LINE, 0.8)
    f.line(x, 304 - h, x + 6, 294 - h, LINE, 0.8)
f.path("M168,304 Q182,272 176,250 Q170,238 162,236", LG, None, 1.1)
f.path("M582,304 Q596,272 590,250 Q584,238 576,236", LG, None, 1.1)
f.t(168, 224, "非其候", 8.5, LG)
f.t(590, 224, "非其候", 8.5, LG)
f.t(380, 356, "种子不坏，是落在错的时候", 9.5, BR)
f.rect(200, 368, 360, 32, LINE, P, 0.9, "4,3")
f.t(380, 390, "乐之职：调和变化，把节候调回来", 8.5, LG)
f.concl("不得其时则物不生")
f.save(FIG)

# 1732 无辨
f = Fig("界限不清，乱是慢慢长出来的", "lj1732b-wu-bian")
f.t(150, 116, "有辨：各有其分", 9.5, LG)
f.t(600, 116, "无辨：混杂无别", 9.5, LG)
for i in range(6):
    y = 146 + i * 30
    f.ring(126, y, 4, BR, 1.0)
    f.ring(186, y, 4, BR, 1.0)
    f.line(126, y, 186, y, LINE, 0.7)
for i in range(6):
    y = 146 + i * 30
    j = (i * 3) % 6
    f.ring(546 + (i % 2) * 44, y + (j - 3) * 7, 4, BR, 1.0)
    f.ring(604 - (i % 2) * 44, y - (j - 3) * 7, 4, BR, 1.0)
for i in range(5):
    f.line(520, 150 + i * 22, 640, 158 + i * 22, LINE, 0.6)
f.t(382, 196, "升：积而成", 9, OCH)
for i in range(4):
    f.line(318, 226 + i * 16, 318 + 10 * (i + 1), 226 + i * 16, BR, 1.3)
f.t(380, 344, "升者，成也：乱是积成的", 9.5, BR)
f.rect(180, 356, 400, 32, LINE, P, 0.9, "4,3")
f.t(380, 378, "别是各得其分，不是把人隔开", 8.5, LG)
f.t(380, 412, "一天模糊一点，某天才发现已经成了", 8.5, BR)
f.concl("男女无辨，则乱升")
f.save(FIG)

# 1733 天地之情
f = Fig("顺着实情走，才谈得上治", "lj1733b-tian-di-qing")
f.line(100, 136, 660, 136, BR, 1.4)
f.line(100, 322, 660, 322, BR, 1.4)
f.t(88, 140, "天", 9, LG, 'end')
f.t(88, 326, "地", 9, LG, 'end')
f.line(300, 136, 300, 184, BR, 1.0)
f.rect(232, 184, 136, 40, OCH, P, 1.0)
f.t(300, 208, "时则生", 9.5, OCH)
f.line(460, 322, 460, 274, BR, 1.0)
f.rect(392, 234, 136, 40, OCH, P, 1.0)
f.t(460, 258, "别则治", 9.5, OCH)
f.t(300, 246, "不时则物不生", 8.5, LG)
f.t(460, 296, "无别则乱成", 8.5, LG)
f.t(380, 360, "名目可改，实情改不得", 9.5, BR)
f.rect(200, 374, 360, 30, LINE, P, 0.9, "4,3")
f.t(380, 396, "天地无情，以人心而谓之耳", 8.5, LG)
f.concl("情者，实也：本来就是这样")
f.save(FIG)

# 1734 极蟠
f = Fig("一套规矩，要上得去也下得来", "lj1734b-ji-pan")
f.t(380, 108, "天", 9, LG)
f.line(296, 156, 296, 116, BR, 1.3)
f.path("M296,116 L290,130", BR, None, 1.0)
f.path("M296,116 L302,130", BR, None, 1.0)
f.t(282, 176, "至：往上去，到顶", 9, LG, 'end')
d = []
for k in range(70):
    a = k / 69.0 * 3.4 * math.pi
    rr = 54 * (1 - k / 90.0)
    d.append("%.1f,%.1f" % (540 + rr * math.cos(a), 268 + rr * math.sin(a) * 0.78))
f.path("M" + " L".join(d), BR, None, 1.2)
f.t(540, 344, "委：盘而附住，不走", 9, LG)
f.line(380, 150, 380, 338, LINE, 0.9, "5,4")
f.t(392, 248, "其间无所不之", 8.5, LG, 'start')
f.t(380, 360, "礼法高下，乐法升降", 9.5, BR)
f.rect(180, 368, 400, 32, LINE, P, 0.9, "4,3")
f.t(380, 390, "不是两头点一下，是其间无所不之", 8.5, LG)
f.concl("极乎天而蟠乎地")
f.save(FIG)
print("ok")
