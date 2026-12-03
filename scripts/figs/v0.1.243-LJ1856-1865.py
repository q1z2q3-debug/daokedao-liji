# -*- coding: utf-8 -*-
import sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

f = Fig("施者不问收", "lj1856b-shi-ye")
f.ring(230, 220, 34, BR, 1.1)
f.t(230, 226, "乐", 9.5, INK)
for i in range(4):
    f.arr(266, 220, 330 + i * 50, 150 + i * 46, LINE, 0.8)
f.t(380, 320, "声一发而众听，不问谁报", 9.5, BR)
f.t(380, 346, "以乐求报者，非乐，是市", 9, LG)
f.t(380, 372, "望报则施穷", 9, LG)
f.concl("乐也者，施也")
f.save(FIG)

f = Fig("报以续往来", "lj1857b-bao-ye")
f.ring(380, 220, 60, BR, 1.0)
f.t(380, 142, "往", 8.5, LG)
f.t(380, 306, "来", 8.5, OCH)
f.arr(430, 190, 430, 250, OCH, 0.9)
f.arr(330, 250, 330, 190, BR, 0.9)
f.t(380, 340, "环断则礼亡：非人记恨，是礼断了", 9.5, BR)
f.t(380, 366, "报不是计较，是使往来不断", 9, LG)
f.concl("礼也者，报也")
f.save(FIG)

f = Fig("名生于所自", "lj1858b-le-suo-zi")
f.rect(220, 250, 130, 60, LINE, P, 1.0, "4,3")
f.t(285, 274, "所由生", 8.5, LG)
f.t(285, 296, "武功", 8, LG)
f.arr(356, 280, 420, 280, BR, 0.9)
f.ring(460, 280, 40, BR, 1.0)
f.t(460, 286, "武", 11, INK)
f.t(460, 330, "乐名", 8, LG)
f.t(380, 380, "名从实处来；问名即问所自", 9.5, BR)
f.t(380, 406, "虚名不成乐", 9, LG)
f.concl("乐，乐其所自生")
f.save(FIG)

f = Fig("报当及始", "lj1859b-fan-shi")
f.line(250, 230, 520, 230, LINE, 0.8, "3,3")
for i in range(4):
    f.ring(250 + i * 90, 230, 4.4 if i == 0 else 3.0, OCH if i == 0 else LINE, 1.0)

f.t(250, 258, "始", 8.5, OCH)
f.t(520, 258, "今", 8.5, LG)
f.arr(470, 206, 262, 206, OCH, 1.0)
f.t(380, 190, "反·追其所自始", 8.5, OCH)
f.t(380, 320, "报之浅者报近人，深者报其始", 9.5, BR)
f.t(380, 346, "祭不及始，礼无根", 9, LG)
f.concl("而礼，反其所自始")
f.save(FIG)

f = Fig("横答人，竖答来处", "lj1860b-zhang-de")
f.ring(380, 210, 26, BR, 1.0)
f.t(380, 216, "受", 9, INK)
f.arr(406, 210, 500, 210, OCH, 0.9)
f.arr(354, 210, 260, 210, BR, 0.9)
f.t(520, 214, "报情", 8.5, OCH)
f.t(240, 214, "反始", 8.5, BR)
f.arr(380, 240, 380, 300, LINE, 0.9)
f.t(380, 320, "来处", 8, LG)
f.t(380, 370, "名二而实一：皆报其所受", 9.5, BR)
f.concl("乐章德，礼报情，反始也")
f.save(FIG)

f = Fig("赐有等，受有分", "lj1861b-da-lu")
for i in range(4):
    w = 200 - i * 30
    f.rect(200, 150 + i * 46, w, 30, BR if i == 0 else LINE, P, 1.0 if i else 1.2)
    f.t(200 + w / 2, 170 + i * 46, ["金辂·上公", "象辂·异姓", "革辂·四卫", "木辂·蕃国"][i], 8.5, INK if i == 0 else LG)
f.t(380, 350, "给什么车，就是认什么位", 9.5, BR)
f.t(380, 376, "物的形式之下是名分", 9, LG)
f.concl("所谓大辂者，天子之车也")
f.save(FIG)

f = Fig("数是位，不是饰", "lj1862b-long-qi")
for i, (n, nm) in enumerate([(9, "上公"), (7, "侯伯"), (5, "子男")]):
    x = 220 + i * 130
    for k in range(n):
        f.line(x, 150 + k * 14, x + 30, 150 + k * 14, BR if i == 0 else LINE, 0.7)
    f.t(x + 15, 300, nm, 8.5, LG)
f.t(380, 350, "数之差，即分之差；僭则秩序乱", 9.5, BR)
f.t(380, 376, "守规格不是拘泥，是守秩序", 9, LG)
f.concl("龙旂九旒，天子之旌也")
f.save(FIG)

f = Fig("龟者，决疑之信", "lj1863b-bao-gui")
f.rect(240, 170, 120, 90, BR, P, 1.2)
f.rect(254, 184, 92, 62, LINE, P, 0.8)
f.t(300, 210, "龟", 10, INK)
f.t(300, 232, "青黑为缘", 8, LG)
f.arr(366, 214, 440, 214, BR, 0.9)
f.t(500, 208, "决疑", 9, LG)
f.t(500, 230, "非玩好", 8.5, LG)
f.t(380, 300, "所赐皆非玩好，皆有司", 9.5, BR)
f.t(380, 326, "受者只见物，则轻其所司", 9, LG)
f.concl("青黑缘者，天子之宝龟也")
f.save(FIG)

f = Fig("主名分，附生养", "lj1864b-niu-yang")
f.rect(230, 180, 130, 70, BR, P, 1.1)
f.t(295, 206, "主", 9, INK)
f.t(295, 226, "辂·旂·龟", 8, LG)
f.rect(430, 186, 120, 58, OCH, P, 1.1)
f.t(490, 210, "附", 9, OCH)
f.t(490, 228, "牛羊", 8, LG)
f.arr(364, 215, 426, 215, BR, 0.9)
f.t(380, 290, "只给名分不给养，礼虚", 9, LG)
f.t(380, 316, "只给养不给名，恩而无位", 9, LG)
f.t(380, 356, "先定其分，再及其养", 9.5, BR)
f.concl("从之以牛羊之群")
f.save(FIG)

f = Fig("赠在去时", "lj1865b-zeng-zhuhou")
for i, nm in enumerate(["来", "朝", "去"]):
    x = 240 + i * 130
    f.ring(x, 210, 24, BR if i < 2 else OCH, 1.0)
    f.t(x, 216, nm, 9, INK if i < 2 else OCH)
    if i < 2:
        f.arr(x + 24, 210, x + 104, 210, BR, 0.8)
f.t(500, 258, "赠", 8.5, OCH)
f.t(380, 320, "赠不在来时，在将去之时", 9.5, BR)
f.t(380, 346, "来时热、去时冷，则前功尽", 9, LG)
f.concl("则所以赠诸侯也")
f.save(FIG)
print("ok")
