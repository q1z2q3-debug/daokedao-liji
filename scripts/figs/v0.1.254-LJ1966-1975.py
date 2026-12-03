# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

f = Fig("给据还权", "lj1966b-zi-zhi")
f.rect(160, 168, 160, 96, BR, P, 0.9)
for i in range(5):
    f.line(180, 180 + i * 16, 300, 180 + i * 16, LINE, 0.8)
f.t(240, 288, "所闻", 9, BR)
f.arr(330, 214, 420, 214, INK, 1.0)
f.rect(430, 168, 170, 96, OCH, P, 1.0)
f.line(450, 214, 580, 214, LINE, 1.0, "3,4")
f.t(515, 288, "自执", 9, OCH)
f.t(380, 340, "材料给到底，判断不替你下", 9, BR)
f.concl("请诵其所闻，而吾子自执焉")
f.save(FIG)

f = Fig("一线四应", "lj1967b-zhi-ji")
f.line(200, 150, 200, 320, BR, 1.6)
f.t(200, 342, "直己", 9, BR)
for i, lab in enumerate(("天地应", "四时和", "星辰理", "万物育")):
    y = 170 + i * 44
    f.line(200, y, 480, y, LINE if i % 2 else OCH, 0.9)
    f.t(496, y + 5, lab, 8.5, INK, anchor="start")
f.t(380, 400, "己直，四应自来", 9, BR)
f.concl("动己而天地应焉，四时和焉")
f.save(FIG)

f = Fig("识者得名", "lj1968b-yi-sheng")
f.path("M180,230 C220,206 250,254 290,230 C330,206 360,254 400,230", BR, P, 1.3)
f.t(180, 260, "遗声", 8, LG, anchor="start")
f.rect(410, 200, 90, 60, LINE, P, 0.9)
f.t(455, 236, "宋人", 8, LG)
f.rect(410, 290, 90, 60, OCH, P, 0.9)
f.t(455, 326, "齐人", 8, OCH)
f.t(540, 226, "谓之《商》", 9, INK, anchor="start")
f.t(540, 316, "谓之《齐》", 9, OCH, anchor="start")
f.concl("商人识之，故谓之《商》")
f.save(FIG)

f = Fig("两关口", "lj1969b-lin-shi")
f.rect(250, 160, 120, 70, BR, P, 1.0)
f.t(310, 202, "事至", 8.5, INK)
f.arr(310, 232, 310, 286, BR, 1.0)
f.rect(250, 290, 120, 60, BR, P, 0.9)
f.t(310, 326, "屡断", 9, BR)
f.rect(430, 160, 120, 70, OCH, P, 1.0)
f.t(490, 202, "利至", 8.5, INK)
f.arr(490, 232, 490, 286, OCH, 1.0)
f.rect(430, 290, 120, 60, OCH, P, 0.9)
f.t(490, 326, "见利而让", 8, OCH)
f.t(380, 386, "当场那一下，露本相", 9, BR)
f.concl("临事而屡断，勇也")
f.save(FIG)

f = Fig("灯与镜", "lj1970b-yong-yi")
f.rect(292, 200, 16, 70, BR, P, 1.2)
f.path("M300,196 C286,182 296,168 300,154 C304,168 314,182 300,196", OCH, OCH, 1.2)
f.line(276, 272, 324, 272, BR, 1.0)
f.t(300, 296, "安·养住", 8, BR)
f.line(380, 200, 380, 274, LG, 1.2)
f.path("M380,200 C400,212 400,260 380,274", BR, P, 1.2)
f.t(400, 296, "知·照出", 8, OCH)
f.line(430, 216, 490, 216, LINE, 0.8, "3,3")
f.t(380, 350, "勇义在内里：养住，也照出", 9, BR)
f.concl("非歌孰能保此")
f.save(FIG)

f = Fig("一线四折", "lj1971b-si-ru")
f.arr(150, 270, 150, 180, BR, 1.4)
f.arr(270, 180, 270, 270, OCH, 1.4)
f.path("M360,270 L400,210 L440,270", BR, "none", 1.4)
f.line(500, 240, 580, 240, BR, 1.6)
f.dot(590, 240, 4, BR)
f.t(150, 296, "抗", 9, INK)
f.t(270, 296, "队", 9, INK)
f.t(400, 296, "折", 9, INK)
f.t(545, 296, "止", 9, INK)
f.t(380, 340, "声音在心里，成四种形状", 9, BR)
f.concl("上如抗，下如队，曲如折，止如槁木")
f.save(FIG)

f = Fig("珠贯", "lj1972b-guan-zhu")
f.line(190, 230, 590, 230, LINE, 0.8)
for i in range(7):
    f.dot(210 + i * 60, 230, 5, BR if i % 2 == 0 else OCH)
f.t(200, 260, "累累", 8, LG, anchor="start")
f.t(380, 300, "合矩、中钩，还要串得起", 9, BR)
f.concl("端如贯珠")
f.save(FIG)

f = Fig("一线渐长", "lj1973b-chang-yan")
for i, (w, lab) in enumerate(((90, "言"), (160, "长言"), (230, "歌"))):
    y = 180 + i * 60
    f.line(180, y, 180 + w, y, BR if i < 2 else OCH, 1.4)
    f.t(180 + w + 12, y + 4, lab, 9, BR if i < 2 else OCH, anchor="start")
f.t(380, 340, "每一级，都是上一级不够用", 9, BR)
f.concl("言之不足，故长言之")
f.save(FIG)

f = Fig("振幅渐大", "lj1974b-bu-zhi")
f.line(160, 280, 560, 280, LINE, 0.9)
for i, (x, amp, c) in enumerate(((180, 8, LINE), (260, 18, BR), (360, 30, OCH))):
    f.path("M%d,280 C%d,%d %d,%d %d,280" % (x, x + 18, 280 - amp * 2, x + 52, 280 + amp * 2, x + 70), c, P, 1.1)
f.path("M460,280 C480,250 500,310 520,270 C536,240 548,300 556,290", BR, "none", 1.3)
f.t(380, 340, "到不由人做主，才最诚", 9, BR)
f.concl("不知手之舞之，足之蹈之")
f.save(FIG)

f = Fig("十一篇", "lj1975b-shi-yi-shou")
names = ["本", "论", "礼", "施", "言", "象", "情", "魏", "宾", "化", "乙"]
for i, n in enumerate(names):
    x = 170 + i * 52
    f.t(x, 210, n, 9, INK if i < 10 else OCH)
    f.line(x - 16, 220, x + 16, 220, LINE, 0.7)
f.line(140, 250, 700, 250, LINE, 0.9)
f.t(380, 290, "乐记十一篇：本论礼施言象情魏宾化乙", 8.5, LG)
f.t(380, 330, "一部论乐的大书，收在贱工与弟子的问答上", 8.5, BR)
f.concl("《子贡问乐》，上下同美之也")
f.save(FIG)
print("ok")
