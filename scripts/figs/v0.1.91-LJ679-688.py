import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# ---------------- 679 收雷先行 ----------------
f = Fig("收雷先行", "lj679b-shou-lei-xian-xing")
# 两条时间带：常带、变带
f.line(70, 190, 690, 190, color=BR, lw=1.2)
f.t(70, 175, "常：雷至此收（八月）", size=10, color=BR, anchor="start")
f.t(690, 175, "至冬", size=9, color=LG, anchor="end")
f.dot(300, 190, 5, LINE)
f.t(300, 212, "八月 收雷", size=10, color=BR)

f.line(70, 300, 690, 300, color=OCH, lw=1.2, dash="4 4")
f.t(70, 285, "变：行冬令则早收", size=10, color=OCH, anchor="start")
f.dot(180, 300, 5, OCH)
f.t(180, 322, "先行（蚤也）", size=10, color=OCH)
# 早的差段
f.arr(180, 300, 296, 300, color=OCH, lw=1)
f.t(238, 340, "早一步即成灾", size=10, color=INK)
f.concl("不是做错，是做过了头：一个「早」字，两报之根")
f.save(OUT)

# ---------------- 680 三记同格 ----------------
f = Fig("三记同格", "lj680b-san-ci-tong-ge")
ys = 130
for i, (mon, star, tag) in enumerate([("孟秋", "日在翼", "640"), ("仲秋", "日在角", "660"), ("季秋", "日在房", "680")]):
    x = 90 + i * 200
    f.rect(x, ys, 160, 150, stroke=BR, lw=1)
    f.t(x + 80, ys + 40, "其月", size=10, color=LG)
    f.t(x + 80, ys + 80, "日月会于某次", size=11, color=INK)
    f.t(x + 80, ys + 106, "斗建某辰", size=10, color=BR)
    f.t(x + 80, ys + 136, star, size=12, color=INK)
    f.t(x + 80, ys + 190, mon + "（" + tag + "）", size=10, color=BR)
f.t(380, 360, "三月三句，只换三个宿名", size=11, color=INK)
f.concl("格式的重复本身就是礼：不靠说理，靠重复，把秩序刻进习惯")
f.save(OUT)

# ---------------- 681 三的阶梯 ----------------
f = Fig("三的阶梯", "lj681b-san-de-jie-ti")
base = 400
heights = [40, 74, 130, 210, 300]
labels = ["729", "2187", "6561", "…", "…"]
xs = [110, 220, 330, 440, 550]
for i, x in enumerate(xs):
    f.rect(x, base - heights[i], 64, heights[i], stroke=BR, lw=1)
    f.t(x + 32, base - heights[i] - 12, labels[i], size=10, color=BR)
f.line(80, base, 660, base, color=INK, lw=1)
f.t(80, base + 22, "三分损一，每做一次，单位自身也要三分", size=10, color=INK, anchor="start")
f.t(330, 92, "分母：3 的乘方", size=11, color=OCH)
f.concl("法简而数繁：繁不是好繁，是「三分」这个法则逼出来的")
f.save(OUT)

# ---------------- 682 祭与不祭 ----------------
f = Fig("祭与不祭", "lj682b-ji-bu-ji")
f.rect(80, 120, 280, 180, stroke=BR, lw=1)
f.t(220, 150, "初得", size=11, color=INK)
f.t(220, 190, "杀而祭之", size=12, color=INK)
f.t(220, 222, "不即食：示有先", size=10, color=BR)
f.t(220, 268, "礼在此成立", size=10, color=OCH)
f.rect(400, 120, 280, 180, stroke=LG, lw=1, dash="4 4")
f.t(540, 150, "后得", size=11, color=BR)
f.t(540, 190, "杀而不祭", size=12, color=BR)
f.t(540, 222, "多了，就不祭了", size=10, color=BR)
f.t(540, 268, "只是杀", size=10, color=LG)
f.arr(360, 210, 400, 210, color=BR, lw=1)
f.t(320, 350, "祭是「第一次」的事", size=11, color=INK)
f.concl("礼在初次上成立，重复则礼衰：这不是疏，是礼的本性")
f.save(OUT)

# ---------------- 683 南北一线 ----------------
f = Fig("南北一线", "lj683b-nan-bei-yi-xian")
f.line(380, 340, 380, 110, color=BR, lw=1, dash="5 4")
for y, name, mon, tag in [(300, "南偏 · 左个", "孟秋", "649"), (210, "当大室", "仲秋", "663"), (120, "北偏 · 右个", "季秋", "683")]:
    f.rect(300, y - 22, 160, 44, stroke=BR, lw=1)
    f.t(380, y + 4, name, size=11, color=INK)
    f.t(486, y + 4, mon, size=10, color=BR, anchor="start")
    f.t(486, y + 22, tag, size=9, color=LG, anchor="start")
f.t(380, 92, "西堂三室：一条自南向北的线", size=10, color=LG)
f.t(230, 210, "位可偏", size=10, color=OCH, anchor="end")
f.t(230, 232, "向不可偏", size=10, color=OCH, anchor="end")
f.concl("让身体去追气，而不是让气来就人：走三步，气走一季")
f.save(OUT)

# ---------------- 684 贵贱同内 ----------------
f = Fig("贵贱同内", "lj684b-gui-jian-tong-nei")
f.rect(80, 130, 200, 120, stroke=BR, lw=1)
f.t(180, 165, "贵者之廪", size=11, color=INK)
f.rect(480, 130, 200, 120, stroke=BR, lw=1)
f.t(580, 165, "贱者之瓮", size=11, color=INK)
f.arr(180, 290, 180, 250, color=OCH, lw=1.2)
f.arr(580, 290, 580, 250, color=OCH, lw=1.2)
f.t(180, 312, "务内", size=11, color=OCH)
f.t(580, 312, "务内", size=11, color=OCH)
f.t(380, 200, "一律", size=12, color=INK)
f.t(380, 168, "不问贵贱", size=10, color=BR)
f.t(380, 380, "藏的反面不是少，是露", size=11, color=INK)
f.concl("天地收万物，不问贵贱；故政令也不能分贵贱")
f.save(OUT)

# ---------------- 685 敬而复敬 ----------------
f = Fig("敬而复敬", "lj685b-jing-er-fu-jing")
f.rect(140, 120, 480, 220, stroke=BR, lw=1)
f.t(380, 152, "敬", size=13, color=INK)
f.rect(200, 176, 360, 140, stroke=OCH, lw=1)
f.t(380, 210, "祗亦敬", size=13, color=OCH)
f.t(380, 250, "敬者恒以敬", size=11, color=INK)
f.t(380, 280, "敬为心，不有怠慢", size=10, color=BR)
f.t(380, 360, "经本有敬，注又训祗为敬：两个都是敬", size=10, color=BR)
f.concl("重言不是重复，是极限修辞：把一个敬字说到不能再敬")
f.save(OUT)

# ---------------- 686 民力不堪 ----------------
f = Fig("民力不堪", "lj686b-min-li-bu-kan")
f.line(90, 400, 670, 400, color=INK, lw=1.2)
f.rect(154, 130, 52, 270, stroke=BR, lw=1, fill="#EFEAE0")
f.line(90, 130, 670, 130, color=OCH, lw=1, dash="5 4")
f.t(670, 118, "力之极限", size=10, color=OCH, anchor="end")
f.t(206, 200, "民力", size=11, color=INK, anchor="start")
f.t(206, 224, "不堪", size=11, color=OCH, anchor="start")
f.t(380, 330, "寒气总至：不是渐来，是一起压下来", size=10, color=BR)
f.t(380, 372, "其皆入室——是商量，不是命令", size=10, color=BR)
f.concl("政令不以「应该」立，以「不堪」立")
f.save(OUT)

# ---------------- 687 舞动吹静 ----------------
f = Fig("舞动吹静", "lj687b-wu-dong-chui-jing")
f.rect(80, 110, 280, 130, stroke=BR, lw=1)
f.t(220, 140, "春夏重舞", size=11, color=INK)
d = "M110 200 L150 180 L190 205 L230 182 L270 202 L310 184 L330 200"
f.path(d, stroke=OCH, lw=1.2)
f.t(220, 268, "动形 · 应阳之动", size=10, color=BR)
f.rect(400, 110, 280, 130, stroke=BR, lw=1)
f.t(540, 140, "秋冬重吹", size=11, color=INK)
f.line(430, 200, 650, 200, color=INK, lw=1)
f.t(540, 268, "吐气 · 应阴之静", size=10, color=BR)
f.t(380, 330, "习吹在季秋，为将飨帝：备不在临事", size=10, color=BR)
f.concl("音乐的分季，是气分的季：不是喜好，是气之所尚")
f.save(OUT)

# ---------------- 688 不问卜 ----------------
f = Fig("不问卜", "lj688b-bu-wen-bu")
xs = [110, 232, 354, 476, 580]
names = ["苍帝", "赤帝", "黄帝", "白帝", "黑帝"]
for i in range(5):
    f.rect(xs[i], 120, 96, 70, stroke=BR, lw=1)
    f.t(xs[i] + 48, 160, names[i], size=10, color=INK)
f.rect(300, 228, 160, 84, stroke=LG, lw=1, dash="4 4")
f.t(380, 250, "卜：择一而问", size=10, color=LG)
f.xmark(380, 282, 14, OCH)
f.t(380, 336, "五帝皆飨，卜哪一位？——莫適，故不问卜", size=10, color=INK)
f.concl("礼的变通往往不是放宽，是手段不够用了")
f.save(OUT)

print("done 10")
