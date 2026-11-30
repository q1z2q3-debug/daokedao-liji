# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 929b 不夺人亲
f = Fig("爵定次序　服定深浅", "lj929b-bu-duo-ren-qin")
f.t(120, 112, "爵：一律", size=10, color=BR, anchor='start')
for i in range(3):
    f.rect(120 + i * 90, 126, 60, 90, stroke=LINE, lw=1)
f.t(120, 248, "同一位次，不分亲疏", size=9, color=LG, anchor='start')
f.t(120, 282, "服：各别", size=10, color=OCH, anchor='start')
for i, h in enumerate((100, 74, 56, 40)):
    f.rect(120 + i * 90, 390 - h, 60, h, stroke=(OCH if i == 0 else LINE), lw=1)
f.t(120, 410, "本亲之旧恩，各各不同", size=9, color=LG, anchor='start')
f.line(520, 130, 520, 400, color=INK, lw=1.2)
f.t(560, 200, "爵不进来", size=10, color=OCH, anchor='start')
f.t(560, 232, "替人定", size=9, color=LG, anchor='start')
f.t(560, 264, "哭的深浅", size=9, color=LG, anchor='start')
f.concl("爵能定次序，不能定一个人该哭多深。")
f.save(OUT)

# 930b 不自异一格
f = Fig("君不把自己单列一格", "lj930b-bu-zi-yi-ge")
f.line(100, 300, 660, 300, color=LINE, lw=1.2)
for i in range(7):
    f.dot(140 + i * 78, 300, 6, BR if i == 3 else LG)
f.t(374, 330, "君（与众人同线）", size=10, color=BR)
f.t(374, 356, "尊未失，只是不另起一行", size=9, color=LG)
f.rect(320, 180, 110, 34, stroke=OCH, lw=1.2, dash="6 4")
f.t(374, 202, "不单列", size=10, color=OCH)
f.t(374, 240, "上面的怎么亲，下面的就怎么学", size=10, color=INK)
f.concl("把自己放回亲列，一国才学得会亲。")
f.save(OUT)

# 931b 渐不是绝
f = Fig("渐　不是绝", "lj931b-jian-bu-shi-jue")
for i in range(4):
    x = 130 + i * 130
    top = 150 + i * 30
    f.rect(x, top, 90, 380 - top, stroke=(BR if i == 0 else LINE), lw=1)
    f.t(x + 45, top - 12, ("一世", "二世", "三世", "四世")[i], size=9, color=(BR if i == 0 else LG))
f.line(100, 380, 660, 380, color=INK, lw=1.2)

f.t(380, 412, "十降一等：减，不是断", size=10, color=OCH)
f.concl("亲的尽头不是绝，是一条慢慢往下走的坡。")
f.save(OUT)

# 932b 走与留
f = Fig("一走一留", "lj932b-zou-yu-liu")
f.ring(380, 130, 16, BR, 1.4)
f.t(380, 106, "君出军", size=10, color=BR)
f.arr(360, 152, 260, 236, color=BR, lw=1.1)
f.arr(400, 152, 500, 236, color=BR, lw=1.1)
f.rect(160, 240, 200, 66, stroke=OCH, lw=1.2)
f.t(260, 268, "迁主随行", size=10, color=OCH)
f.t(260, 290, "孝：不敢自专", size=9, color=LG)
f.rect(400, 240, 200, 66, stroke=INK, lw=1.0)
f.t(500, 268, "守公祢", size=10)
f.t(500, 290, "爱：不敢庙空", size=9, color=LG)
f.t(260, 348, "带走，是不敢把祖留在后方", size=9, color=LG)
f.t(500, 348, "留下，是不敢让庙空着", size=9, color=LG)
f.concl("敬与爱各给一个动作：走的、守的。")
f.save(OUT)

# 933b 两正相对
f = Fig("人正　庙正", "lj933b-liang-zheng")
f.rect(160, 120, 160, 200, stroke=INK, lw=1.2)
f.t(240, 150, "適子", size=11)
f.t(240, 176, "宗室之正", size=9, color=LG)
f.rect(420, 120, 160, 200, stroke=INK, lw=1.2)
f.t(500, 150, "大庙", size=11)
f.t(500, 176, "祖之正", size=9, color=LG)
f.line(340, 220, 420, 220, color=OCH, lw=2.0)
f.t(380, 208, "对", size=11, color=OCH)
f.t(160, 350, "不敢以庶守君所重", size=10, color=BR, anchor='start')
f.concl("两个正相对，礼才立得住。")
f.save(OUT)

# 934b 让是双向
f = Fig("让是双向的", "lj934b-rang-shi-shuang")
f.rect(120, 120, 150, 100, stroke=BR, lw=1.1)
f.t(195, 150, "贵室", size=10, color=BR)
f.rect(120, 300, 150, 100, stroke=INK, lw=1.0)
f.t(195, 330, "下室", size=10)
f.arr(150, 292, 150, 226, color=BR, lw=1.3)
f.t(108, 262, "下让上", size=9, color=BR)
f.arr(220, 226, 220, 292, color=OCH, lw=1.3)
f.t(262, 262, "上不陵下", size=9, color=OCH)
f.t(430, 180, "只有一头", size=10, color=LG, anchor='start')
f.t(430, 206, "就是压", size=10, color=LG, anchor='start')
f.t(430, 260, "两头都守", size=10, color=OCH, anchor='start')
f.t(430, 286, "才是让", size=10, color=OCH, anchor='start')
f.t(430, 330, "让道之达", size=9, color=BR, anchor='start')
f.concl("让人各就其位，比劝人互相客气有效。")
f.save(OUT)

# 935b 告赴不断
f = Fig("位可掉　告赴不可断", "lj935b-gao-fu-bu-duan")
f.line(100, 200, 660, 200, color=BR, lw=2.4)
f.dot(150, 200, 6, BR)
f.dot(620, 200, 6, BR)
f.t(150, 176, "君", size=10, color=BR)
f.t(620, 176, "庶人", size=10, color=OCH)
slots = [("冠", 250), ("取妻", 340), ("死", 430)]
for nm, x in slots:
    f.line(x, 186, x, 214, color=INK, lw=1.6)
    f.t(x, 238, nm, size=10)
    f.t(x, 262, "必告" if nm != "死" else "必赴", size=9, color=OCH)
f.line(100, 200, 660, 200, color=BR, lw=2.4)
f.t(380, 320, "线不断：亲未绝", size=10, color=BR)
f.t(380, 348, "位虽低，仍统于亲", size=9, color=LG)
f.concl("亲情的底线，是有事必说一声。")
f.save(OUT)

# 936b 四事不阙
f = Fig("四事缺一即阙", "lj936b-si-shi-bu-que")
for i, (nm, sub) in enumerate((("吊", "到场"), ("临", "亲哭"), ("赙", "助财"), ("赗", "助送"))):
    x = 120 + i * 130
    if i == 3:
        f.rect(x, 160, 80, 110, stroke=LINE, lw=1.0, dash="6 4")
        f.t(x + 40, 200, nm, size=11, color=LG)
        f.xmark(x + 40, 240, 9, OCH)
    else:
        f.rect(x, 160, 80, 110, stroke=INK, lw=1.0)
        f.t(x + 40, 196, nm, size=11)
        f.t(x + 40, 222, sub, size=9, color=LG)
f.t(520, 330, "阙一不得成礼", size=9, color=OCH)
f.t(120, 340, "敬是四事的方式", size=10, color=BR, anchor='start')
f.concl("情要拆成动作；只放在心里，等于没送到。")
f.save(OUT)

# 937b 一官一国
f = Fig("一官治好　一国知向", "lj937b-yi-guan-yi-guo")
f.rect(110, 240, 160, 100, stroke=LINE, lw=1.0)
f.t(190, 270, "庶子官", size=10)
f.t(190, 296, "掌公族", size=9, color=LG)
f.rect(320, 150, 250, 250, stroke=INK, lw=1.2)
f.t(445, 178, "邦国有伦", size=11)
f.t(445, 204, "条理先立", size=9, color=LG)
f.arr(274, 290, 316, 290, color=BR, lw=1.2)
f.t(380, 130, "官治在前，国治在后", size=9, color=OCH)
f.t(445, 340, "众知所向，不待驱之", size=9, color=BR)
f.concl("一个官治好，一国的方向就清楚了。")
f.save(OUT)

# 938b 一体同法
f = Fig("同受一法　才成一体", "lj938b-yi-ti-tong-fa")
f.line(100, 250, 660, 250, color=INK, lw=1.4)
for i in range(9):
    f.dot(130 + i * 72, 250, 5, BR if i % 2 == 0 else LG)
f.rect(100, 130, 560, 40, stroke=OCH, lw=1.2)
f.t(380, 156, "有司正术：法无二制", size=10, color=OCH)
for i in range(9):
    f.line(130 + i * 72, 176, 130 + i * 72, 244, color=LINE, lw=0.8, dash="4 4")
f.t(130, 300, "同姓", size=9, color=BR, anchor='start')
f.t(560, 300, "异姓百姓", size=9, color=LG, anchor='end')
f.t(380, 330, "不分彼此，同在一法之下", size=9, color=BR)
f.concl("要成为一体，最实的办法是同受一套法。")
f.save(OUT)

print("done")
