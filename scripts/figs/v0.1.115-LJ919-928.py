# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 919b 追一步
f = Fig("礼给后悔留一步", "lj919b-zhui-yi-bu")
f.line(100, 300, 680, 300, color=INK, lw=1.3)
for i, nm in enumerate(("宥一", "宥二", "宥三")):
    x = 180 + i * 100
    f.line(x, 264, x, 300, color=BR, lw=1.6)
    f.t(x, 254, nm, size=10, color=BR)
f.line(490, 264, 490, 300, color=BR, lw=1.6)
f.t(490, 254, "走出", size=10, color=BR)
f.line(600, 250, 600, 300, color=OCH, lw=2.2)
f.t(600, 238, "追", size=10, color=OCH)
f.t(600, 330, "追赦", size=10, color=OCH)
f.t(120, 170, "君：宥者三", size=10, color=BR, anchor='start')
f.t(120, 200, "臣：对曰在辟者三", size=10, color=INK, anchor='start')
f.t(120, 230, "走出而不对：恩尽在此", size=10, color=LG, anchor='start')
f.t(340, 356, "三次可说，一次可悔；再往前，就没有了。", size=10, color=LG)
f.concl("给后悔留一步，不给翻案留第二步。")
f.save(OUT)

# 920b 事毕
f = Fig("事毕　文才收得住", "lj920b-shi-bi")
for i, (x, nm) in enumerate(((150, "磬于甸人"), (330, "谳于公"), (510, "三宥"))):
    f.rect(x, 130, 150, 46, stroke=BR, lw=1)
    f.t(x + 75, 158, nm, size=10, color=BR)
f.line(150, 210, 660, 210, color=LINE, lw=1.2)
for x in (225, 405, 585):
    f.line(x, 210, x, 190, color=LINE, lw=1.0)
f.rect(300, 258, 200, 52, stroke=OCH, lw=1.3)
f.t(400, 290, "反命于公", size=11, color=OCH)
f.arr(400, 214, 400, 254, color=OCH, lw=1.2)
f.t(400, 340, "一句话交代，事才落地", size=10, color=LG)
f.concl("礼的最后一环，只要一句实话。")
f.save(OUT)

# 921b 心与身
f = Fig("心服丧　身不服", "lj921b-xin-yu-shen")
f.rect(110, 110, 480, 26, stroke=BR, lw=1.4)
f.t(110, 100, "心：私丧之（哀在内）", size=10, color=BR, anchor='start')
f.rect(110, 190, 480, 26, stroke=LINE, lw=1.2, dash="6 5")
f.t(110, 180, "身：无服（不往吊）", size=10, color=LG, anchor='start')
f.rect(110, 270, 260, 26, stroke=INK, lw=1)
f.t(380, 288, "素服　二者之间", size=10, color=INK, anchor='start')
f.t(110, 340, "衣裳皆素，不举馔食", size=9, color=LG, anchor='start')
f.concl("礼把私与公分开穿：心有丧，身不服。")
f.save(OUT)

# 922b 为位而哭
f = Fig("不能去吊　就设一个位", "lj922b-wei-er-ku")
f.rect(120, 130, 110, 180, stroke=LINE, lw=1.2, dash="6 5")
f.t(175, 118, "位（空的）", size=10, color=LG)
f.dot(560, 200, 7, OCH)
f.t(560, 180, "君自哭", size=10, color=OCH)
f.t(560, 240, "不使有司代", size=9, color=LG)
f.path("M 250,200 C 340,120 470,120 546,196", stroke=BR, lw=1.3)
f.t(400, 110, "哭向位，不向死者之家", size=10, color=BR)
f.t(120, 350, "同姓之庙不入，异姓之庙设位", size=9, color=LG, anchor='start')
f.concl("礼不取消哀，只替你换一个能哀的地方。")
f.save(OUT)

# 923b 事与义
f = Fig("先立事　后立义", "lj923b-shi-er-yi")
f.t(200, 112, "事（909–922）", size=11, color=BR)
f.t(540, 112, "义（923–）", size=11, color=OCH)
for i in range(4):
    y = 140 + i * 66
    f.rect(120, y, 140, 36, stroke=BR, lw=1)
    f.rect(500, y, 140, 36, stroke=OCH, lw=1)
    f.line(266, y + 18, 494, y + 18, color=LINE, lw=1.0, dash="4 4")
f.t(330, 150, "朝内朝", size=9, color=LG, anchor='start')
f.t(330, 216, "贵者以齿", size=9, color=LG, anchor='start')
f.t(330, 282, "外朝以官", size=9, color=LG, anchor='start')
f.t(330, 348, "以爵为位", size=9, color=LG, anchor='start')
f.t(400, 392, "九事九义，一一相对", size=10, color=LG)
f.concl("理由写在做法之后：先把事立住，再讲为什么。")
f.save(OUT)

# 924b 位次即家谱
f = Fig("座次即是家谱", "lj924b-wei-ji-jia-pu")
for i in range(4):
    x = 150 + i * 120
    h = 130
    f.rect(x, 380 - h, 74, h, stroke=(BR if i % 2 == 0 else INK), lw=1)
    f.t(x + 37, 380 - h + 22, ("昭", "穆")[i % 2], size=10)
    f.t(x + 37, 404, "齿" + str(i + 1), size=9, color=LG)
f.line(120, 380, 660, 380, color=INK, lw=1.3)
f.t(120, 118, "长幼为序，爵不夺其位", size=10, color=BR, anchor='start')
f.concl("礼用位次记血缘：昭穆一乱，亲就断。")
f.save(OUT)

# 925b 合为一体
f = Fig("要合　先不给自己留格外的位", "lj925b-he-wei-yi-ti")
for i in range(4):
    f.dot(200, 130 + i * 56, 6, BR)
    f.dot(560, 130 + i * 56, 6, LG)
f.t(200, 108, "同姓", size=10, color=BR)
f.t(560, 108, "异姓", size=10, color=LG)
f.t(380, 130, "不另立格", size=10, color=OCH)
for i in range(4):
    f.arr(216, 130 + i * 56, 356, 200, color=LINE, lw=0.8)
    f.arr(544, 130 + i * 56, 404, 200, color=LINE, lw=0.8)
f.rect(330, 220, 100, 120, stroke=INK, lw=1.2)
f.t(380, 234, "一体", size=10)
f.concl("对自家人最严的场合，是公共的那个。")
f.save(OUT)

# 926b 三处三序
f = Fig("一处一序　不是一套用到底", "lj926b-san-chu-san-xu")
for i, (nm, sub) in enumerate((("内朝", "以齿"), ("外朝", "以官"), ("庙中", "以爵"))):
    x = 80 + i * 220
    f.rect(x, 110, 190, 250, stroke=INK, lw=1)
    f.t(x + 95, 138, nm, size=11)
    f.t(x + 95, 164, sub, size=10, color=OCH)
    for k in range(3):
        f.rect(x + 40 + k * 40, 200, 32, 100, stroke=LINE, lw=0.9)
        f.t(x + 56 + k * 40, 232, ("一", "二", "三")[k], size=11, color=INK)
    f.t(x + 95, 326, ("父兄、子弟", "上卿、士", "有德、无德")[i], size=9, color=BR)
f.t(380, 396, "同一批人，进三个门，站三套次序", size=10, color=BR)
f.concl("懂得换标准，才是懂得礼。")
f.save(OUT)

# 927b 给一件事
f = Fig("把事交给他　就是尊他", "lj927b-gei-shi-yi-jian")
f.rect(120, 150, 120, 140, stroke=INK, lw=1)
f.t(180, 176, "官", size=11)
f.t(180, 200, "各有能", size=9, color=LG)
f.arr(244, 226, 360, 226, color=OCH, lw=1.6)
f.t(300, 210, "授事", size=10, color=OCH)
f.rect(370, 180, 180, 90, stroke=OCH, lw=1.4)
f.t(460, 210, "一件事", size=11, color=OCH)
f.t(460, 238, "他做得了的", size=9, color=LG)
f.t(460, 320, "尊贤，不靠表彰", size=10, color=BR)
f.t(120, 350, "位是显，事是用", size=9, color=LG, anchor='start')
f.concl("尊重一个人最实的方式，是交给他一件事。")
f.save(OUT)

# 928b 正体
f = Fig("適子即祖之正体", "lj928b-zheng-ti")
f.ring(380, 120, 16, BR, 1.4)
f.t(380, 96, "祖", size=11, color=BR)
f.line(380, 140, 380, 300, color=OCH, lw=2.0)
f.t(430, 200, "正统所传", size=10, color=OCH, anchor='start')
f.rect(320, 300, 120, 56, stroke=INK, lw=1.3)
f.t(380, 330, "適子", size=11)
f.t(470, 372, "祖之正体：祖宗还在他身上", size=10, color=BR, anchor='start')
f.concl("敬，必须落到一个具体的人身上。")
f.save(OUT)

print("done")
