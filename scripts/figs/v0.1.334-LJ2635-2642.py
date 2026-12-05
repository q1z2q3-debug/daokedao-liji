# -*- coding: utf-8 -*-
"""v0.1.334 丧服四制 图二·义理图 8 幅（760×540）。礼记全帙收官。"""
import sys
S = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, S)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def row(f, items, y=185, h=86, w=168):
    n = len(items)
    for i, (a, c) in enumerate(items):
        x = 380 if n == 1 else (130 + i * (500 // (n - 1)))
        f.rect(x - w // 2, y, w, h, stroke=(OCH if i == n - 1 else BR), fill=P, lw=1.0)
        f.t(x, y + 30, a, 10, INK)
        f.t(x, y + 54, c, 8, LG)

f = Fig("礼者，体也", "lj2635b-li-zhi-da-ti")
row(f, [("体天地", "大纲所体"), ("法四时", "变而从宜"), ("则阴阳", "吉凶异道"), ("顺人情", "恩理节权")])
f.t(380, 306, "訾之者，是不知礼之所由生也", 10, INK)
f.t(380, 336, "天地 → 四时 → 阴阳 → 人情，一路收小", 8.6, LG)
f.concl("礼是照着描下来的，不是发明出来的")
f.save(FIG)

f = Fig("四制配四德", "lj2636b-si-zhi-suo-chu")
for i, (a, c) in enumerate([("恩", "仁"), ("理", "义"), ("节", "礼"), ("权", "知")]):
    x = 145 + i * 158
    f.rect(x - 56, 180, 112, 58, stroke=(OCH if i == 3 else BR), fill=P, lw=0.9)
    f.t(x, 218, a, 11, INK)
    f.line(x, 240, x, 276, LG, 0.9)
    f.t(x, 300, c, 11, LG)
f.t(380, 344, "仁义礼知，人道具矣", 10, OCH)
f.concl("不是「礼具矣」，是「人具矣」")
f.save(FIG)

f = Fig("门内门外，各有其治", "lj2637b-en-zhi-yu-yi-zhi")
f.rect(85, 175, 230, 100, stroke=BR, fill=P, lw=0.9)
f.t(200, 206, "门内", 10, INK)
f.t(200, 232, "恩揜义", 9.4, LG)
f.t(200, 256, "家有三年之丧，君不呼其门", 7.2, LG)
f.rect(445, 175, 230, 100, stroke=OCH, fill=P, lw=0.9)
f.t(560, 206, "门外", 10, INK)
f.t(560, 232, "义断恩", 9.4, LG)
f.t(560, 256, "卒哭之后，金革之事无辟", 7.2, LG)
f.t(380, 306, "资于事父以事君，而敬同", 9.6, OCH)
f.t(380, 336, "为父斩衰三年，为君亦斩衰三年", 8.6, LG)
f.concl("恩制与义制，两不相掩")
f.save(FIG)

f = Fig("毁不灭性", "lj2638b-hui-bu-mie-xing")
row(f, [("三日", "食粥"), ("三月", "而沐"), ("十三月", "练冠"), ("三年", "而祥")], h=78)
f.t(380, 296, "苴衰不补　坟墓不培　祥之日鼓素琴", 9.4, LG)
f.t(380, 326, "告民有终也——礼的功能是让人看见尽头", 8.6, OCH)
f.concl("礼不鼓励你殉，它命令你活")
f.save(FIG)

f = Fig("天无二日，家无二尊", "lj2639b-wu-er-zun")
for i, (a, c) in enumerate([("天", "无二日"), ("土", "无二王"), ("国", "无二君"), ("家", "无二尊")]):
    y = 168 + i * 52
    f.rect(105, y, 150, 42, stroke=(OCH if i == 3 else BR), fill=P, lw=0.9)
    f.t(146, y + 27, a, 9.6, INK)
    f.t(210, y + 27, c, 8.6, LG)
f.rect(420, 182, 240, 116, stroke=BR, fill=P, lw=0.9)
f.t(540, 210, "爱同", 10, INK)
f.t(540, 236, "服异", 9, LG)
f.t(540, 262, "见无二尊", 9, OCH)
f.t(540, 286, "父在为母齐衰期", 7.6, LG)
f.t(380, 336, "不在爱上做减法，只在尊上定唯一", 8.8, LG)
f.concl("爱可以两人同给，尊只能一人担")
f.save(FIG)

f = Fig("权制八条", "lj2640b-quan-zhi-ba-zhe")
row(f, [("扶而起", "王侯"), ("杖而起", "大夫士"), ("面垢而已", "庶人")], y=172, h=76)
f.t(380, 288, "秃者不髽　伛者不袒　跛者不踊　老病不止酒肉", 8.6, OCH)
f.t(380, 316, "妇人与童子不杖，不能病也", 9, LG)
f.t(380, 344, "八者，皆以权制", 9.4, INK)
f.concl("不能行的地方，礼替你免了")
f.save(FIG)

f = Fig("恩之杀，言之节", "lj2641b-en-zhi-sha")
f.t(78, 210, "哀", 9.4, LG)
for i, (a, c) in enumerate([("三日", "不怠"), ("三月", "不解"), ("期", "悲哀"), ("三年", "忧")]):
    x = 165 + i * 140
    f.rect(x - 58, 178, 116, 56, stroke=BR, fill=P, lw=0.9)
    f.t(x, 204, a, 9.2, INK)
    f.t(x, 224, c, 8, LG)
f.t(78, 316, "言", 9.4, LG)
for i, (a, c) in enumerate([("斩衰", "唯而不对"), ("齐衰", "对而不言"), ("大功", "言而不议"), ("缌小功", "议不及乐")]):
    x = 165 + i * 140
    f.rect(x - 58, 288, 116, 56, stroke=(OCH if i == 0 else BR), fill=P, lw=0.9)
    f.t(x, 312, a, 9, INK)
    f.t(x, 332, c, 7.4, LG)
f.t(380, 372, "贤者不得过，不肖者不得不及", 9, LG)
f.concl("礼把「说不说话」也排成了梯子")
f.save(FIG)

f = Fig("三节三观", "lj2642b-san-jie-san-guan")
row(f, [("初丧至沐", "第一关"), ("十三月练", "第二关"), ("三年而祥", "第三关")], y=175, h=78)
f.t(380, 292, "仁者观其爱　知者观其理　强者观其志", 9.4, OCH)
f.t(380, 320, "礼以治之，义以正之", 9.6, INK)
f.t(380, 346, "孝子 · 弟弟 · 贞妇，皆可得而察焉", 8.6, LG)
f.concl("把看不见的德，变成看得见的行")
f.save(FIG)

print("figs ok")
