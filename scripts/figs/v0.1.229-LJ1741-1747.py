# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 1741 南风
f = Fig("自己先做到，再拿它教人", "lj1741b-nan-feng")
f.rect(96, 152, 78, 180, BR, P, 1.2)
for i in range(5):
    f.line(104, 172 + i * 34, 166, 172 + i * 34, BR, 0.9)
f.t(135, 356, "五弦之琴", 8.5, LG)
for i in range(3):
    f.path("M230,%d Q330,%d 430,%d" % (232 + i * 26, 216 + i * 26, 232 + i * 26), OCH if i == 0 else LG, None, 1.2)
f.t(330, 208, "南风：长养之风", 9, OCH)
f.line(500, 306, 500, 262, BR, 1.2)
f.line(500, 262, 486, 244, LINE, 0.9)
f.line(500, 262, 514, 244, LINE, 0.9)
f.t(500, 328, "教天下之孝", 9, BR)
f.line(560, 128, 560, 372, LINE, 0.8, "5,4")
for i, lab in enumerate(["行", "歌", "教"]):
    y = 150 + i * 96
    f.rect(524, y, 72, 40, BR if i == 0 else LINE, P, 1.0)
    f.t(560, y + 26, lab, 12, OCH if i == 0 else INK)
    if i < 2:
        f.line(560, y + 40, 560, y + 96, BR, 1.0)
f.t(650, 170, "先", 8.5, LG, 'start')
f.t(650, 362, "后", 8.5, LG, 'start')
f.t(380, 398, "琴不是重点，行才是：没有那个行，歌就是空的", 9, BR)
f.concl("郑云「其辞未闻」：不传就不补")
f.save(FIG)

# 1742 夔
f = Fig("好东西要有人做成能传的样子", "lj1742b-kui-zhi")
f.ring(380, 152, 14, BR, 1.2)
f.line(380, 166, 380, 216, BR, 1.2)
f.line(348, 192, 412, 192, BR, 1.1)
f.t(380, 132, "夔：典乐之官", 9.5, OCH)
f.line(380, 216, 380, 246, BR, 1.0)
for i in range(3):
    x = 200 + i * 150
    f.line(380, 246, x, 290, BR, 0.9)
    f.rect(x - 30, 290, 60, 40, LINE, P, 1.0)
    f.t(x, 316, "诸侯", 8.5, LG)
f.t(190, 262, "制乐以颁", 9, BR, 'start')
f.t(380, 372, "一个人的好，要有人把它做成能颁下去的样子", 9, BR)
f.rect(150, 386, 460, 30, LINE, P, 0.9, "4,3")
f.t(380, 406, "乐之始亦不正在夔：是始用，非始创", 8.5, LG)
f.concl("赏者，颁其所同，非私其所宠")
f.save(FIG)

# 1743 三备
f = Fig("奖励要有门槛，而且不止一道", "lj1743b-san-bei")
labels = ["德盛", "教尊", "穀熟"]
hs = [110, 78, 56]
for i in range(3):
    x = 240 + i * 90
    f.rect(x - 26, 310 - hs[i], 52, hs[i], BR if i < 2 else OCH, P, 1.1)
    f.t(x, 332, labels[i], 9.5, LG)
f.line(150, 310, 560, 310, BR, 1.4)
f.rect(586, 292, 100, 36, OCH, P, 1.0)
f.t(636, 315, "赏乐", 10, OCH)
f.t(380, 178, "三者备，乃以乐赏之", 9.5, BR)
f.t(380, 206, "缺一则不与", 8.5, LG)
f.t(380, 372, "最实的是「穀熟」：民不聊生，德无从谈起", 9.5, BR)
f.rect(180, 386, 400, 30, LINE, P, 0.9, "4,3")
f.t(380, 406, "先看三样，再定与不与", 8.5, LG)
f.concl("德盛而教尊，五穀时熟")
f.save(FIG)

# 1744 缀远
f = Fig("排场稀疏，有时正说明底气不足", "lj1744b-lao-yuan")
for i in range(3):
    f.ring(250 + i * 120, 226, 7, BR, 1.1)
    f.line(250 + i * 120, 233, 250 + i * 120, 274, LINE, 0.8)
f.line(180, 274, 580, 274, BR, 1.2)
for i in range(3):
    f.line(250 + i * 120, 274, 250 + i * 120, 292, LINE, 0.8)
f.t(380, 316, "缀远：人少则位宽", 9.5, OCH)
f.t(380, 360, "民劳则德薄，舞人少，位反疏", 9.5, BR)
f.t(380, 388, "远不是阔气，是薄的记号", 8.5, LG)
f.t(380, 414, "德之厚薄，不看自述，看民劳不劳", 9, BR)
f.concl("其治民劳者，其舞行缀远")
f.save(FIG)

# 1745 缀短
f = Fig("规矩不动而人挤得下，才是真的盛", "lj1745b-yi-duan")
for i in range(11):
    f.ring(190 + i * 36, 226, 6, BR, 1.0)
    f.line(190 + i * 36, 232, 190 + i * 36, 274, LINE, 0.8)
f.line(160, 274, 600, 274, BR, 1.2)
for i in range(0, 11, 2):
    f.line(190 + i * 36, 274, 190 + i * 36, 292, LINE, 0.8)
f.t(380, 316, "缀短：人多则位密", 9.5, OCH)
f.t(380, 360, "民逸则德盛，舞人多，其位反密", 9.5, BR)
f.t(380, 388, "位制只一种：只加人数，不改规矩", 8.5, LG)
f.t(380, 414, "规矩一改，数字就好看，但那是假的", 9, BR)
f.concl("其治民逸者，其舞行缀短")
f.save(FIG)

# 1746 观舞知德
f = Fig("看他被怎样对待，比听他自己说准", "lj1746b-guan-wu")
f.rect(80, 168, 230, 140, LINE, P, 1.0)
for i in range(3):
    f.dot(130 + i * 60, 210, 4, BR)
f.t(195, 152, "所赏之舞：有定数", 9, LG)
f.t(195, 336, "可观、可比", 8.5, BR)
f.arr(330, 238, 424, 238, BR, 1.1)
f.t(377, 224, "表", 9.5, OCH)
f.rect(440, 168, 230, 140, BR, P, 1.1)
f.t(555, 250, "德", 20, OCH)
f.t(555, 152, "由表及里", 9, LG)
f.t(380, 372, "看热闹不算观，看其制才算；位置做不了假", 9.5, BR)
f.rect(180, 386, 400, 30, LINE, P, 0.9, "4,3")
f.t(380, 406, "前提是：赏由公论，不出于私", 8.5, LG)
f.concl("观其舞，知其德")
f.save(FIG)

# 1747 谥
f = Fig("名可饰，迹不可饰", "lj1747b-shi-xing")
f.rect(310, 116, 140, 78, OCH, P, 1.2)
f.t(380, 158, "谥", 24, OCH, 'middle', 2)
f.t(380, 184, "一字定之", 8.5, LG)
f.line(380, 194, 380, 234, BR, 1.0)
pts = [(110, 288), (190, 258), (270, 300), (380, 250), (470, 296), (550, 260), (650, 292)]
f.path("M" + " L".join("%d,%d" % p for p in pts), BR, None, 1.2)
for x, y in pts:
    f.dot(x, y, 3.5, BR)
f.t(380, 274, "行迹", 9, LG)
f.t(380, 348, "评价可以争，痕迹不能争", 9.5, BR)
f.rect(180, 362, 400, 30, LINE, P, 0.9, "4,3")
f.t(380, 382, "听其名，不如察其迹", 8.5, LG)
f.t(380, 410, "谥出公议，才可为迹；出于私，只是另一个名", 9, BR)
f.concl("闻其谥，知其行也")
f.save(FIG)
print("ok")
