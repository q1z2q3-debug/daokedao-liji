# -*- coding: utf-8 -*-
"""v0.1.326 大学 图二·义理图 9 幅（760×540）。"""
import sys, math
S = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, S)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 1 三纲领
f = Fig("三处落点：己、人、所归", "lj2553b-san-gang-ling")
for x, a, b, c in [(160, "明", "明德", "体 · 己"), (380, "亲", "民", "用 · 人"), (600, "止", "至善", "归 · 所止")]:
    f.ring(x, 200, 36, OCH, 1.1)
    f.t(x, 209, a, 20, OCH)
    f.t(x, 262, b, 10, INK)
    f.t(x, 284, c, 8, LG)
f.line(196, 200, 344, 200, BR, 0.9, "4,4")
f.line(416, 200, 564, 200, BR, 0.9, "4,4")
f.t(380, 150, "大学之道", 11, BR)
f.t(380, 330, "德本自有，「明」是后起的功夫", 10, LG)
f.t(380, 356, "止者自处：择定一处，可以久居", 9, BR)
f.concl("三个「在」，是三处落点，不是三句口号")
f.save(FIG)

# 2 六步
f = Fig("五级相因：一级虚，上一级便假", "lj2554b-zhi-zhi-liu-bu")
labs = ["知止", "定", "静", "安", "虑", "得"]
for i, lab in enumerate(labs):
    x = 120 + i * 100
    y = 320 - i * 34
    f.rect(x - 38, y, 76, 28, stroke=(OCH if i == 5 else BR), fill=P, lw=1.0)
    f.t(x, y + 19, lab, 10, (OCH if i == 5 else INK))
    if i:
        f.line(x - 62, y + 14, x - 38, y + 14, LG, 0.9)
f.line(60, 360, 700, 360, LINE, 0.9)
f.t(380, 386, "定不差贰　静不躁求　安情性和　虑及于事　得事之宜", 9, BR)
f.t(380, 412, "未定而求静是压着，未安而求虑是空想", 9, LG)
f.concl("不知道停在哪里，一身力气都散在选路上")
f.save(FIG)

# 3 本末终始
f = Fig("一枝有本末，一线有终始，一判有先后", "lj2555b-ben-mo-zhong-shi")
f.line(70, 260, 300, 260, BR, 1.0)
f.line(160, 260, 160, 150, BR, 1.6)
f.path("M160,208 Q130,190 112,166", stroke=BR, fill="none", lw=0.9)
f.path("M160,208 Q190,190 208,166", stroke=BR, fill="none", lw=0.9)
f.line(122, 260, 122, 296, BR, 1.4)
f.line(198, 260, 198, 292, BR, 1.4)
f.t(160, 142, "本", 10, OCH)
f.t(160, 316, "本（身）", 9, OCH)
f.t(92, 156, "末", 9, LG)
f.line(340, 240, 690, 240, BR, 1.0)
f.ring(340, 240, 4, BR)
f.ring(690, 240, 4, BR)
f.t(340, 264, "始", 9, INK)
f.t(690, 264, "终", 9, INK)
f.t(515, 222, "先后", 9, OCH)
f.t(515, 300, "知先后 → 近道", 10, BR)
f.t(515, 326, "近，不是至", 9, LG)
f.t(300, 360, "后文一切轻重：修身为本、德本财末", 9, LG)
f.concl("知先后只是靠近，不是到达")
f.save(FIG)

# 4 八目逆推
f = Fig("往回走的链：从天下退到格物", "lj2556b-ba-mu-ni-tui")
rows = ["天下", "国", "家", "身", "心", "意", "知"]
for i, lab in enumerate(rows):
    y = 380 - i * 32
    f.rect(90, y - 14, 96, 28, stroke=BR, fill=P, lw=1.0)
    f.t(138, y + 5, lab, 9, INK)
    f.t(206, y + 4, "先", 9, LG, 'start')
f.rect(74, 96, 128, 30, stroke=OCH, fill=P, lw=1.2, dash="5,4")
f.t(138, 117, "格物（在）", 9.5, OCH)
f.arr(138, 130, 138, 146, BR, 0.9)
f.t(300, 250, "六「先」", 10, BR, 'start')
f.t(300, 274, "一句「在」", 10, OCH, 'start')
f.t(300, 296, "「在」把两事并作一事", 8, LG, 'start')
f.t(560, 180, "郑注：格，来也；物，犹事也", 9, LG, 'start')
f.t(560, 202, "知善深则来善物，知恶深则来恶物", 8, LG, 'start')
f.concl("一切从认知起——链子末端在「知」上")
f.save(FIG)

# 5 八目顺推
f = Fig("同一条链，往回走一遍", "lj2557b-ba-mu-shun-tui")
cx, cy, R = 380, 250, 130
pts = []
for i in range(8):
    ang = -math.pi / 2 + i * 2 * math.pi / 8
    pts.append((cx + R * math.cos(ang), cy + R * math.sin(ang) * 0.82))
for i, (x, y) in enumerate(pts):
    f.ring(x, y, 5, BR, 0.9)
    f.t(x, y - 12, rows[i] if i < 7 else "物", 8, INK)
for i in range(8):
    x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % 8]
    f.path("M%.0f,%.0f Q%.0f,%.0f %.0f,%.0f" % (x1, y1, cx + (x1 + x2 - 2 * cx) * 1.12, cy + (y1 + y2 - 2 * cy) * 1.12, x2, y2), stroke=LG, fill="none", lw=0.8)
f.t(cx, cy - 4, "而后", 10, OCH)
f.t(cx, cy + 18, "七环皆可断", 8, LG)
f.t(cx, 400, "逆读教人谦，顺读教人信——不是自动扶梯", 9, BR)
f.concl("任何一环虚了，后面都落空")
f.save(FIG)

# 6 修身为本
f = Fig("天子的本，与庶人的本，是同一个本", "lj2558b-xiu-shen-wei-ben")
f.t(190, 140, "天子", 10, OCH)
f.t(570, 140, "庶人", 10, INK)
f.line(190, 156, 190, 300, LG, 0.9, "4,4")
f.line(570, 156, 570, 300, LG, 0.9, "4,4")
f.line(190, 300, 570, 300, BR, 1.0)
f.line(380, 300, 380, 232, BR, 1.2)
f.rect(330, 200, 100, 32, stroke=BR, fill=P, lw=1.0)
f.t(380, 222, "身 · 本", 10, INK)
f.t(380, 176, "壹是：一律，无例外", 9.5, OCH)
f.t(380, 330, "本乱而末治者否矣", 9, LG)
f.t(380, 352, "所厚者薄，而所薄者厚，未之有也", 9, LG)
f.concl("没有谁的修身可以外包给别人")
f.save(FIG)

# 7 慎独
f = Fig("门一关，还有十只在看", "lj2559b-cheng-yi-shen-du")
f.rect(110, 110, 220, 250, stroke=BR, fill=P, lw=1.0)
f.t(220, 100, "独 · 人所不知", 9, BR)
f.t(220, 200, "意", 14, INK)
f.t(220, 226, "毋自欺", 9, OCH)
f.t(220, 250, "如恶恶臭", 8, LG)
f.t(220, 268, "如好好色", 8, LG)
f.rect(420, 130, 200, 100, stroke=LINE, fill=P, lw=1.0, dash="4,4")
f.t(520, 162, "厌然 · 揜其不善", 9, LG)
f.t(520, 186, "而著其善", 9, LG)
f.t(520, 214, "自以为藏住了", 8, LG)
f.arr(336, 200, 414, 180, BR, 1.0)
f.t(520, 280, "人之视己，如见其肺肝", 10, INK)
f.t(520, 304, "则何益矣", 9, LG)
f.t(380, 392, "诚于中，形于外——「慊」者，慊然安静", 9, BR)
f.concl("藏不住的不是言行，是肝肺")
f.save(FIG)

# 8 十目十手
f = Fig("十目所视，十手所指", "lj2560b-shi-mu-shi-shou")
f.ring(380, 240, 34, BR, 1.0)
f.t(380, 248, "身", 14, INK)
for i in range(10):
    ang = -math.pi / 2 + i * 2 * math.pi / 10
    x = 380 + 170 * math.cos(ang); y = 240 + 120 * math.sin(ang)
    f.ring(x, y, 5, LG, 0.8)
    f.t(x, y + 3, "目" if i % 2 == 0 else "手", 6.6, LG)
f.t(380, 378, "富润屋，德润身——内里有实，外面自见", 9, BR)
f.t(380, 402, "切磋是学，琢磨是修：两截不可缺一", 9, LG)
f.concl("德不是藏在心里的账，是会渗出来的东西")
f.save(FIG)

# 9 皆自明
f = Fig("三处古书，只落在一个「自」字", "lj2561b-jie-zi-ming")
for x, a, b in [(160, "康诰", "克明德"), (380, "大甲", "顾諟天之明命"), (600, "帝典", "克明峻德")]:
    f.rect(x - 92, 110, 184, 72, stroke=LINE, fill=P, lw=1.0, dash="3,3")
    f.t(x, 138, a, 9, BR)
    f.t(x, 164, b, 8.5, INK)
f.path("M160,184 Q260,250 348,282", stroke=BR, fill="none", lw=0.8, dash="3,4")
f.path("M380,184 L380,266", stroke=BR, fill="none", lw=0.8, dash="3,4")
f.path("M600,184 Q500,250 412,282", stroke=BR, fill="none", lw=0.8, dash="3,4")
f.ring(380, 310, 34, OCH, 1.2)
f.t(380, 322, "自", 28, OCH)
f.t(380, 366, "《尚书》言明用有德之人，《记》引作自明其德", 9, LG)
f.t(380, 392, "一个「自」字，是全篇的立脚处", 9, BR)
f.concl("德不从外来，明不由人代")
f.save(FIG)

print("figs ok")
