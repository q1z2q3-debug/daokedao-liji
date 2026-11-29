import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# ---------------- 689 岁首与岁终 ----------------
f = Fig("岁首与岁终", "lj689b-sui-shou-yu-sui-zhong")
f.line(80, 210, 680, 210, color=BR, lw=1.2)
f.t(80, 194, "一年之轴", size=10, color=LG, anchor="start")
f.dot(170, 210, 5, OCH)
f.t(170, 240, "周：正月始和", size=10, color=OCH)
f.t(170, 258, "正岁县于象魏", size=9, color=BR)
f.dot(590, 210, 5, OCH)
f.t(590, 240, "秦：九月岁终", size=10, color=OCH)
f.t(590, 258, "为来岁受朔日", size=9, color=BR)
f.t(380, 300, "同一件事，两个时点", size=11, color=INK)
f.t(380, 322, "合制、受朔、定税、定贡——骨架一字未变", size=10, color=BR)
f.t(380, 350, "建亥为岁首：历已改，而礼未改", size=10, color=BR)
f.concl("制度的身子可以不变，时间可以换：先改历，后改礼")
f.save(OUT)

# ---------------- 690 礼壳战实 ----------------
f = Fig("礼壳战实", "lj690b-li-ke-zhan-shi")
f.rect(90, 120, 580, 210, stroke=BR, lw=1, dash="5 4")
f.t(380, 108, "田猎之礼：壳", size=10, color=BR)
f.rect(230, 168, 300, 120, stroke=OCH, lw=1.3)
f.t(380, 200, "教民以战法：实", size=12, color=OCH)
f.t(380, 232, "五戎 · 五兵", size=10, color=INK)
f.t(380, 258, "班马政 · 齐色度力", size=10, color=INK)
f.t(150, 200, "列阵", size=9, color=LG)
f.t(150, 224, "追逐", size=9, color=LG)
f.t(150, 248, "合围", size=9, color=LG)
f.t(150, 272, "听令", size=9, color=LG)
f.t(610, 200, "与战", size=9, color=LG)
f.t(610, 224, "同形", size=9, color=LG)
f.concl("拿一件正当的事，装一件别的事：礼在此不是目的，是容器")
f.save(OUT)

# ---------------- 691 九旗之辨 ----------------
f = Fig("九旗之辨", "lj691b-jiu-qi-zhi-bie")
f.line(90, 130, 90, 300, color=LG, lw=1)
names = ["常", "旂", "旃", "物", "旗", "旟", "旐", "旞", "旌"]
for i in range(9):
    x = 90 + i * 66
    f.line(x, 180, x, 240, color=BR, lw=1)
    f.rect(x - 14, 240, 28, 34, stroke=BR, lw=1)
    f.t(x, 300, names[i], size=10, color=INK)
f.t(150, 168, "日月交龙", size=8, color=LG)
f.t(350, 168, "熊虎鸟隼龟蛇", size=8, color=LG)
f.t(560, 168, "全羽析羽", size=8, color=LG)
f.t(380, 340, "一半是画什么，一半是用什么做", size=10, color=INK)
f.concl("旗不是装饰，是一张写在天上的名册：看旗，便知其人")
f.save(OUT)

# ---------------- 692 二誓轻重 ----------------
f = Fig("二誓轻重", "lj692b-er-shi-zhi-qing-zhong")
f.rect(80, 130, 250, 170, stroke=BR, lw=1)
f.t(205, 162, "田猎之誓", size=11, color=INK)
f.t(205, 196, "无于车", size=10, color=BR)
f.t(205, 218, "无自后射", size=10, color=BR)
f.t(205, 264, "轻", size=11, color=LG)
f.rect(420, 120, 260, 190, stroke=OCH, lw=2.2)
f.t(550, 156, "军法之誓", size=11, color=INK)
f.t(550, 190, "斩牲，徇陈", size=10, color=BR)
f.t(550, 212, "不用命者斩之", size=10, color=OCH)
f.t(550, 278, "重", size=11, color=OCH)
f.t(380, 340, "搢扑：插带不用，备而不发", size=10, color=BR)
f.concl("礼之轻重不系于形式，系于其所誓之法")
f.save(OUT)

# ---------------- 693 待发之容 ----------------
f = Fig("待发之容", "lj693b-dai-fa-zhi-rong")
f.path("M 150 300 Q 280 130 410 300", stroke=OCH, lw=1.6)
f.line(150, 300, 410, 300, color=BR, lw=1, dash="4 4")
f.t(280, 322, "弓：执", size=10, color=OCH)
f.rect(480, 160, 100, 120, stroke=BR, lw=1.2)
for k in range(3):
    f.line(505 + k * 16, 175, 505 + k * 16, 250, color=BR, lw=1.4)
    f.dot(505 + k * 16, 176, 2.0, BR)
f.t(530, 300, "矢：挟（在箙）", size=10, color=BR)
f.t(380, 350, "不是引满，不是发射：执与挟，一个待发的姿态", size=10, color=BR)
f.concl("先立其容，后见其事")
f.save(OUT)

# ---------------- 694 四时四主 ----------------
f = Fig("四时四主", "lj694b-si-shi-si-zhu")
data = [("春", "社", "四方施生"), ("夏", "宗庙", "神在內"), ("秋", "社与四方", "万物以成"), ("冬", "宗庙", "众物")]
for i, (s, z, why) in enumerate(data):
    x = 76 + i * 158
    f.rect(x, 120, 140, 190, stroke=BR, lw=1)
    f.t(x + 70, 150, s, size=12, color=INK)
    f.t(x + 70, 196, z, size=11, color=OCH if i == 2 else INK)
    f.t(x + 70, 224, why, size=9, color=BR)
f.t(380, 340, "四季四猎，四祭四主", size=10, color=INK)
f.concl("祭不是固定的一套，是随时而转的四张面孔")
f.save(OUT)

# ---------------- 695 因杀气 ----------------
f = Fig("因杀气", "lj695b-yin-sha-qi")
steps = [("草木黄落", "天先动"), ("乃伐薪", "人承之"), ("为炭", "化成")]
for i, (a, b) in enumerate(steps):
    x = 90 + i * 210
    f.rect(x, 170, 160, 100, stroke=BR, lw=1)
    f.t(x + 80, 208, a, size=11, color=INK)
    f.t(x + 80, 240, b, size=9, color=BR)
    if i < 2:
        f.arr(x + 162, 220, x + 206, 220, color=BR, lw=1)
f.t(380, 310, "「因」不是因为，是乘、是贴着", size=11, color=INK)
f.t(380, 336, "「乃」者，其事已至，然后为之", size=10, color=BR)
f.concl("礼不逆时，是乘时：找对的时候，而不是找理由")
f.save(OUT)

# ---------------- 696 坏户墐户 ----------------
f = Fig("坏户墐户", "lj696b-huai-hu-jin-hu")
f.rect(100, 160, 200, 150, stroke=BR, lw=1.2)
f.rect(160, 250, 60, 60, stroke=OCH, lw=1.4)
f.t(200, 148, "八月：坏户", size=10, color=BR)
f.t(200, 340, "坏，益也——把门收窄", size=9, color=BR)
f.rect(460, 160, 200, 150, stroke=BR, lw=1.2)
f.rect(540, 250, 60, 60, stroke=OCH, lw=1.4, fill="#EFEAE0")
f.line(540, 268, 600, 268, color=BR, lw=1)
f.line(540, 286, 600, 286, color=BR, lw=1)
f.t(560, 148, "九月：墐户", size=10, color=BR)
f.t(560, 340, "墐，涂闭之——封其口", size=9, color=BR)
f.arr(310, 280, 456, 280, color=OCH, lw=1.2)
f.concl("先限其口，后封其口：礼的执行有节奏，不是一次做完")
f.save(OUT)

# ---------------- 697 借与还 ----------------
f = Fig("借与还", "lj697b-jie-yu-huan")
f.t(190, 130, "春夏：阳气宽施", size=11, color=INK)
f.arr(110, 170, 330, 170, color=BR, lw=1.2)
f.t(220, 194, "权许：法外之赏", size=9, color=BR)
f.t(220, 212, "非常之膳", size=9, color=BR)
f.t(190, 268, "秋冬：阴气急敛", size=11, color=INK)
f.arr(330, 308, 110, 308, color=OCH, lw=1.2)
f.t(220, 332, "收停：收其不当，收其不宜", size=9, color=OCH)
f.t(560, 220, "借 → 还", size=12, color=OCH)
f.t(560, 250, "同一个人", size=10, color=BR)
f.t(560, 272, "没变", size=10, color=BR)
f.t(560, 310, "变的只是气", size=10, color=INK)
f.concl("不是人变了，是时变了：一切宽严系于气，不系于人")
f.save(OUT)

# ---------------- 698 先麻后稻 ----------------
f = Fig("先麻后稻", "lj698b-xian-ma-hou-dao")
f.line(70, 200, 690, 200, color=BR, lw=1.2)
f.t(70, 182, "秋：物之熟，自早而晚", size=10, color=LG, anchor="start")
f.dot(230, 200, 5, BR)
f.t(230, 228, "仲秋：麻", size=10, color=BR)
f.t(230, 246, "布之材", size=9, color=LG)
f.dot(520, 200, 5, OCH)
f.t(520, 228, "季秋：稻", size=10, color=OCH)
f.t(520, 246, "食之本", size=9, color=LG)
f.arr(240, 200, 508, 200, color=LINE, lw=0.9)
f.t(380, 300, "先麻而后稻：依熟之先后，不依物之轻重", size=10, color=INK)
f.t(380, 326, "人以为食重，天以为熟早", size=10, color=BR)
f.concl("礼的次序，常是天时的次序，不是人心的次序")
f.save(OUT)

print("figs done 10")
