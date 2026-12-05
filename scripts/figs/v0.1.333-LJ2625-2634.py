# -*- coding: utf-8 -*-
"""v0.1.333 聘义 图二·义理图 10 幅（760×540）。"""
import sys
S = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, S)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def row(f, items, y=190, h=90, w=170):
    n = len(items)
    for i, (a, c) in enumerate(items):
        x = 380 if n == 1 else (130 + i * (500 // (n - 1)))
        f.rect(x - w // 2, y, w, h, stroke=(OCH if i == n - 1 else BR), fill=P, lw=1.0)
        f.t(x, y + 30, a, 10, INK)
        f.t(x, y + 54, c, 8, LG)

f = Fig("介绍而传命", "lj2625b-jie-shu")
f.rect(90, 185, 110, 60, stroke=BR, fill=P, lw=0.9)
f.t(145, 221, "宾", 10, INK)
for i in range(3):
    x = 230 + i * 66
    f.rect(x, 195, 54, 42, stroke=BR, fill=P, lw=0.9)
    f.t(x + 27, 221, "介", 8.6, LG)
f.rect(470, 185, 110, 60, stroke=OCH, fill=P, lw=0.9)
f.t(525, 221, "主", 10, INK)
f.t(380, 290, "上公七介 · 侯伯五介 · 子男三介", 9.5, OCH)
f.t(380, 320, "人是尺子：几介，就把地位量出来了", 9, LG)
f.concl("话要传，不要撞")
f.save(FIG)

f = Fig("五让三揖", "lj2626b-wu-rang-san-yi")
row(f, [("传命前", "三让"), ("入庙门", "三让"), ("升阶前", "三让 · 三揖")], h=86)
f.t(380, 312, "入门一揖 · 当门再揖 · 当碑三揖", 9, INK)
f.t(380, 340, "此揖让，主谓宾也", 9, LG)
f.concl("不让你说谦虚的话，让你做谦虚的事")
f.save(FIG)

f = Fig("从边境迎到庙堂", "lj2627b-si-ying")
for i, (a, c) in enumerate([("竟", "士迎"), ("近郊", "大夫劳"), ("大门", "君拜迎"), ("庙", "亲受 · 拜贶")]):
    x = 110 + i * 180
    f.rect(x - 70, 180, 140, 72, stroke=(OCH if i == 3 else BR), fill=P, lw=0.9)
    f.t(x, 212, a, 10, INK)
    f.t(x, 236, c, 8, LG)
    if i < 3:
        f.line(x + 70, 216, x + 110, 216, LG, 0.9)
f.t(380, 300, "越走越近，越近越尊", 9, INK)
f.t(380, 330, "拜的不是这个人，是「君命来屈辱也」", 8.6, LG)
f.concl("礼不是单方面的低姿态")
f.save(FIG)

f = Fig("谁出面，即何义", "lj2628b-san-bin-qi-shi")
row(f, [("卿·大夫·士", "三摈迎宾"), ("君亲礼宾", "待客之义"), ("臣致饔饩", "君臣之义")])
f.t(380, 314, "设大礼则宾客之，使臣则君臣也", 9, BR)
f.t(380, 342, "亲做的是待客，派做的是君臣", 9, LG)
f.concl("一张分工表")
f.save(FIG)

f = Fig("比年小聘，三年大聘", "lj2629b-xiao-pin-da-pin")
f.rect(100, 180, 220, 82, stroke=BR, fill=P, lw=0.9)
f.t(210, 212, "每年的小聘", 9.4, INK)
f.t(210, 238, "使大夫往", 8, LG)
f.rect(440, 180, 220, 82, stroke=BR, fill=P, lw=0.9)
f.t(550, 212, "三年的大聘", 9.4, INK)
f.t(550, 238, "使卿往", 8, LG)
f.t(380, 300, "聘而误：主君弗亲飨食", 9.5, OCH)
f.t(380, 330, "取消「亲」，就是最重的罚", 9.5, INK)
f.concl("养诸侯而兵不用，自为正之具")
f.save(FIG)

f = Fig("最重的玉，要还回去", "lj2630b-huan-yu")
f.rect(100, 175, 230, 90, stroke=BR, fill=P, lw=0.9)
f.t(215, 208, "圭璋", 10, INK)
f.t(215, 234, "聘礼所用 · 必还", 8, LG)
f.rect(430, 175, 230, 90, stroke=OCH, fill=P, lw=0.9)
f.t(545, 208, "璧琮", 10, INK)
f.t(545, 234, "享礼所用 · 可留", 8, LG)
f.t(380, 300, "重者难报，用本物还之", 9, LG)
f.t(380, 326, "轻者易偿，以他物赠之", 9, LG)
f.concl("把礼与财分开：礼要还，财可留")
f.save(FIG)

f = Fig("供养不是请客", "lj2631b-dai-ke-zhi-hou")
row(f, [("五牢", "饪一腥二饩二"), ("米禾", "各三十车"), ("刍薪", "倍禾"), ("乘禽", "日五双")], h=84)
f.t(380, 312, "一食、两飨，燕与时赐无数", 9, INK)
f.t(380, 340, "厚的是那件事，不是这个人", 9.5, OCH)
f.concl("花在「事」上叫礼，花在「人」上叫贿")
f.save(FIG)

f = Fig("一把两头的尺子", "lj2632b-jin-yu-li")
f.rect(90, 180, 200, 84, stroke=BR, fill=P, lw=0.9)
f.t(190, 210, "穷国", 9.6, INK)
f.t(190, 236, "无则从其实", 8, LG)
f.t(190, 254, "不废礼", 8, LG)
f.rect(470, 180, 200, 84, stroke=BR, fill=P, lw=0.9)
f.t(570, 210, "富国", 9.6, INK)
f.t(570, 236, "尽于礼则止", 8, LG)
f.t(570, 254, "不得过", 8, LG)
f.t(380, 216, "礼", 12, OCH)
f.t(380, 304, "奢侈与吝啬，是同一种失度", 9.6, INK)
f.concl("钱花在礼上，天下就安")
f.save(FIG)

f = Fig("渴不敢饮，饥不敢食", "lj2633b-yi-zheng-tian")
row(f, [("酒清", "人渴不敢饮"), ("肉乾", "人饥不敢食"), ("日暮", "齐庄不敢懈")])
f.t(380, 312, "众人所难 → 有行 → 有义 → 勇敢", 9.5, OCH)
f.t(380, 340, "勇力用于礼义战胜则无敌，用于争斗则乱人", 8.2, LG)
f.concl("勇敢不是能打，是能守礼的耐力")
f.save(FIG)

f = Fig("一块玉，十一种德", "lj2634b-shi-yi-de")
de = ["仁", "知", "义", "礼", "乐", "忠", "信", "天", "地", "德", "道"]
for i, d in enumerate(de):
    x = 110 + (i % 6) * 108
    y = 175 + (i // 6) * 64
    f.rect(x - 48, y, 96, 48, stroke=(OCH if i == 10 else BR), fill=P, lw=0.9)
    f.t(x, y + 30, d, 10, INK)
f.t(380, 330, "从手感走到天道：温润 → 纹理 → 声音 → 天地", 8.6, LG)
f.concl("聘礼用玉，是因为人想成为玉")
f.save(FIG)

print("figs ok")
