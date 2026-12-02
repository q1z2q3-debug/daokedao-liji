# -*- coding: utf-8 -*-
import sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

f = Fig("常是每一刻都合其分", "lj1820b-bai-du")
f.rect(170, 250, 440, 14, LINE, P, 1.0)
for i in range(11):
    x = 170 + i * 44
    f.line(x, 250, x, 240 if i % 5 == 0 else 244, BR, 1.0)
f.t(170, 286, "0", 7.5, LG)
f.t(610, 286, "百刻", 7.5, LG)
for i in range(3):
    f.rect(250 + i * 90, 180, 40, 26, BR, P, 0.9)
    f.t(270 + i * 90, 200, "刻", 8.5, LG)
f.t(380, 164, "昼夜各得其数", 8.5, LG)
f.t(380, 330, "常不在不动，而在不逾其分", 9.5, BR)
f.t(380, 356, "有度则事可久，无度则勤而乱", 9, LG)
f.concl("百度得数而有常")
f.save(FIG)

f = Fig("谁都不肯为羽，宫亦不立", "lj1821b-xiao-da")
f.rect(300, 170, 26, 160, BR, P, 1.0)
f.rect(430, 226, 16, 104, LINE, P, 1.0)
f.t(313, 348, "长", 8, LG)
f.t(438, 348, "短", 8, LG)
f.arr(334, 200, 422, 236, BR, 0.9)
f.t(390, 190, "为宫", 8, OCH)
f.arr(422, 300, 334, 320, BR, 0.9)
f.t(390, 336, "为羽", 8, OCH)
f.t(380, 250, "互", 9, LG)
f.t(380, 372, "相成即相生：终者复为始", 9, LG)
f.rect(160, 392, 440, 26, LINE, P, 0.9, "4,3")
f.t(380, 410, "一音不成乐，一才不成事", 8.5, LG)
f.concl("小大相成，终始相生")
f.save(FIG)

f = Fig("定一宫则乐穷", "lj1822b-chang-he")
cx, cy, r = 380, 250, 96
f.ring(cx, cy, r, BR, 1.0)
for i in range(5):
    ang = i * 2 * math.pi / 5 - math.pi / 2
    x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
    f.dot(x, y, 3, OCH)
    f.t(x + 18 * math.cos(ang), y + 18 * math.sin(ang) + 4, ["宫", "商", "角", "徵", "羽"][i], 8, LG)
f.t(cx, cy + 4, "还相", 9, INK)
f.t(380, 372, "十二律更相为常，非常在一宫", 9.5, BR)
f.t(380, 396, "制度之常，在能轮转", 9, LG)
f.concl("倡和清浊，迭相为经")
f.save(FIG)

f = Fig("作在厅堂，行在人间", "lj1823b-yue-xing")
for i, nm in enumerate(["作", "行", "伦"]):
    x = 220 + i * 120
    f.ring(x, 200, 26, BR if i < 2 else OCH, 1.0)
    f.t(x, 206, nm, 10, INK if i < 2 else OCH)
    if i < 2:
        f.arr(x + 30, 200, x + 86, 200, BR, 0.9)
f.t(220, 244, "钟鼓之间", 8, LG)
f.t(340, 244, "世之间", 8, LG)
f.t(460, 244, "人道清美", 8, LG)
f.t(380, 330, "乐不到世，德止于身", 9.5, BR)
f.t(380, 356, "伦者，人道也；清者，不浊不杂", 9, LG)
f.concl("故乐行而伦清")
f.save(FIG)

f = Fig("先调受器，再调血气", "lj1824b-er-mu")
f.ring(240, 210, 30, BR, 1.0); f.t(240, 216, "耳目", 8.5, INK)
f.arr(276, 210, 330, 210, BR, 0.9)
f.rect(336, 186, 90, 48, OCH, P, 1.0)
f.t(381, 214, "血气", 9, OCH)
f.arr(432, 210, 486, 210, BR, 0.9)
f.ring(520, 210, 28, LINE, 0.9); f.t(520, 216, "心", 9, LG)
f.t(240, 262, "清而不浊", 8, LG)
f.t(381, 258, "不激不滞", 8, LG)
f.t(520, 262, "乃安", 8, LG)
f.t(380, 340, "身不和，则心难静；讲道理先于血气无功", 9.5, BR)
f.t(380, 366, "娱者耗人，养者益人", 9, LG)
f.concl("耳目聪明，血气和平")
f.save(FIG)

f = Fig("换其位，不禁其形", "lj1825b-yi-feng")
f.rect(200, 180, 160, 70, LINE, P, 1.0, "4,3")
f.t(280, 210, "旧风之位", 9, LG)
f.t(280, 236, "禁：暂止而复", 8, LG)
f.rect(420, 180, 160, 70, BR, P, 1.0)
f.t(500, 210, "以善乐占之", 9, INK)
f.t(500, 236, "换：源清而根除", 8, LG)
f.arr(370, 215, 412, 215, BR, 0.9)
f.t(380, 320, "禁者遏其流，换者清其源", 9.5, BR)
f.t(380, 346, "风气可换，须以好东西占其位", 9, LG)
f.rect(180, 364, 400, 28, LINE, P, 0.9, "4,3")
f.t(380, 383, "乐法先善，而后能移风易俗", 8.5, LG)
f.concl("移风易俗，天下皆宁")
f.save(FIG)
print("ok")
