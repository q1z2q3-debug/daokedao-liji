# -*- coding: utf-8 -*-
"""v0.1.88 图二 · 义理图  LJ649-LJ658（月令 十一·十 至 十一·十九）"""
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


# ---------- 649 廉以深 ----------
f = Fig("器廉以深：棱角外露，杀气内藏", "lj649b-lian-yi-shen")
f.path("M 250 300 L 290 190 L 470 190 L 510 300 Z", stroke=OCH, fill=P, lw=1.3)
f.path("M 300 300 L 320 232 L 440 232 L 460 300", stroke=LINE, fill=P, lw=0.9, dash="3,3")
f.t(380, 270, "深", 13, OCH)
f.t(290, 176, "廉", 10, OCH, 'end')
f.t(380, 356, "锋刃外露而杀气内藏，这正是秋的面孔", 9, BR)
f.concl("一季一德，一德贯穿八物")
f.save(OUT)

# ---------- 650 先三日 ----------
f = Fig("先立秋三日：谒、齐、迎、赏", "lj650b-xian-san-ri")
for i, s in enumerate(("谒", "齐", "迎", "赏")):
    x = 190 + i * 128
    f.ring(x, 220, 26, OCH if i == 2 else BR, 1.2)
    f.t(x, 226, s, 12, INK)
    if i < 3:
        f.line(x + 30, 220, x + 92, 220, LINE, 1.0, "5,4")
f.t(190, 268, "三日", 8, LG)
f.t(318, 268, "斋戒", 8, LG)
f.t(446, 268, "西郊", 8, LG)
f.t(574, 268, "于朝", 8, LG)
f.t(380, 330, "先有知，后有备，后有接，后有酬", 9, BR)
f.concl("礼一半敬天，一半算天")
f.save(OUT)

# ---------- 651 征之为正 ----------
f = Fig("征之言正：所征者不正，非一国", "lj651b-zheng-zhi-yan-zheng")
f.rect(180, 190, 120, 120, stroke=BR, fill=P, lw=1.2)
f.t(240, 258, "不正", 12, OCH)
f.arr(320, 250, 392, 250, BR, 1.2)
f.rect(410, 190, 120, 120, stroke=BR, fill=P, lw=1.2)
f.t(470, 258, "正", 12, INK)
f.t(380, 344, "诘先问其罪，诛后讨其人", 9, BR)
f.t(380, 372, "不凭亲，不凭贵，凭功", 9, BR)
f.concl("所征的是不正，不是一个国家")
f.save(OUT)

# ---------- 652 六事一环 ----------
f = Fig("六事：从律令到人手", "lj652b-liu-shi-yi-huan")
items = ("法制", "囹圄", "桎梏", "禁奸", "慎罪", "搏执")
for i, s in enumerate(items):
    x = 120 + i * 100
    f.rect(x, 210, 76, 76, stroke=OCH if i == 5 else BR, fill=P, lw=1.3 if i == 5 else 1.0)
    f.t(x + 38, 254, s, 10, INK)
f.line(120, 314, 676, 314, LINE, 0.9, "5,4")
f.t(380, 340, "最抽象的法　→　最具体的手", 9, BR)
f.concl("制度的最后一环，是人手")
f.save(OUT)

# ---------- 653 不可以赢 ----------
f = Fig("天地始肃，不可以赢", "lj653b-bu-ke-yi-ying")
f.line(160, 300, 600, 300, BR, 1.2)
for x, y in ((200, 246), (300, 266), (400, 286), (500, 306)):
    f.dot(x, y, 3.4, OCH if x == 500 else INK)
f.t(200, 232, "伤：皮", 8, LG)
f.t(300, 252, "创：肉", 8, LG)
f.t(400, 272, "折：骨", 8, LG)
f.t(520, 322, "不解", 8, OCH)
f.t(380, 364, "严是程度，不解是持续", 9, BR)
f.concl("秋政不是严，是不解")
f.save(OUT)

# ---------- 654 先荐后尝 ----------
f = Fig("尝新先荐寝庙", "lj654b-xian-jian-hou-chang")
for i in range(3):
    f.dot(200 + i * 26, 260, 4.0, INK)
    f.line(200 + i * 26, 246, 200 + i * 26, 232, BR, 0.9)
f.t(226, 300, "新穀", 9, BR)
f.arr(300, 260, 400, 260, BR, 1.2)
f.rect(420, 200, 140, 120, stroke=OCH, fill=P, lw=1.3)
f.t(490, 250, "寝庙", 11, INK)
f.t(490, 280, "先荐", 9, OCH)
f.t(380, 352, "新得之物，先给祖先；食之美，先给所从来", 9, BR)
f.concl("新谷的第一口，不是自己的")
f.save(OUT)

# ---------- 655 备八月 ----------
f = Fig("备者，备八月也", "lj655b-bei-ba-yue")
f.line(160, 300, 600, 300, BR, 1.2)
for x, h in ((210, 90), (400, 90)):
    f.path(f"M {x} 300 L {x} {300-h} L {x+60} {300-h} L {x+60} 300", stroke=BR, fill=P, lw=1.3)
f.line(270, 300, 400, 300, BR, 0.9)
f.t(330, 330, "隄坊在此月修", 9, BR)
f.t(380, 360, "八日宿直毕，毕好雨：理由在三十天之后的天上", 9, BR)
f.concl("备的价值全在早")
f.save(OUT)

# ---------- 656 二失三得 ----------
f = Fig("五禁：二失其义，三得礼", "lj656b-er-shi-san-de")
items = (("封侯", "失其义", True), ("割地", "失其义", True), ("立官", "得礼", False), ("遣使", "得礼", False), ("出币", "得礼", False))
for i, (a, b, bad) in enumerate(items):
    x = 130 + i * 112
    f.rect(x, 200, 92, 92, stroke=LG if bad else BR, fill=P, lw=1.0, dash="5,4" if bad else None)
    f.t(x + 46, 234, a, 10, LG if bad else INK)
    f.t(x + 46, 262, b, 8, LG if bad else OCH)
f.t(380, 178, "同一禁令，逐条评判", 9, BR)
f.concl("失其义是与时不合，非也才是与理不合")
f.save(OUT)

# ---------- 657 亥气乘申 ----------
f = Fig("亥气乘申：害在混不在克", "lj657b-hai-qi-cheng-shen")
f.rect(210, 176, 170, 90, stroke=BR, fill=P, lw=1.2)
f.t(295, 226, "申：七月", 11, INK)
f.rect(320, 232, 170, 90, stroke=OCH, fill=P, lw=1.3, dash="4,4")
f.t(405, 282, "亥：十月", 11, OCH)
f.t(300, 200, "位", 8, LG)
f.t(380, 360, "位还在，气已不是这个月的了", 9, BR)
f.concl("天先乱，地随之，人最后")
f.save(OUT)

# ---------- 658 能生不能成 ----------
f = Fig("阳气能生，而不能成", "lj658b-neng-sheng-bu-neng-cheng")
f.line(150, 300, 610, 300, BR, 1.2)
for i in range(4):
    x = 190 + i * 100
    f.line(x, 300, x, 240, BR, 1.2)
    f.line(x, 240, x - 10, 226, BR, 0.9)
    f.line(x, 240, x + 10, 226, BR, 0.9)
f.t(390, 330, "长得出来，却定不下来", 9, BR)
f.t(390, 208, "生而不实", 10, OCH)
f.t(380, 364, "生是长出来，成是定下来", 9, BR)
f.concl("长而不实，比不长更可悲")
f.save(OUT)
