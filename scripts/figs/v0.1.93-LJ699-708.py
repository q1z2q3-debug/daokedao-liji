import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# ---------------- 699 当下与将来 ----------------
f = Fig("当下与将来", "lj699b-dang-xia-yu-jiang-lai")
f.line(90, 210, 670, 210, color=BR, lw=1.2)
f.dot(210, 210, 5, BR)
f.t(210, 240, "当下：季秋", size=10, color=BR)
f.t(210, 262, "暑雨、大水", size=9, color=LG)
f.dot(560, 210, 5, OCH)
f.t(560, 240, "将来：冬藏", size=10, color=OCH)
f.t(560, 262, "殃败", size=9, color=OCH)
f.line(220, 210, 548, 210, color=LINE, lw=0.9, dash="4 4")
f.t(380, 178, "一季的错令，坏的是下一季的粮仓", size=10, color=INK)
f.t(380, 300, "天：国大水　地：仓败　人：鼽嚏", size=10, color=BR)
f.t(380, 326, "由远而近：国、仓、身", size=10, color=BR)
f.concl("当季看着无事，坏在下一个月：灾有一个延迟")
f.save(OUT)

# ---------------- 700 极阴为外 ----------------
f = Fig("极阴为外", "lj700b-ji-yin-wei-wai")
f.ring(380, 250, 120, LG, 1.0)
f.ring(380, 250, 78, OCH, 1.2)
f.t(380, 252, "阳在内", size=11, color=OCH)
f.t(380, 272, "一阳、二阳伏于地下", size=9, color=BR)
f.t(380, 120, "阴在外：四阴在地上", size=10, color=INK)
f.t(650, 250, "在外者＝国之外", size=10, color=BR, anchor="end")
f.t(380, 396, "故边竟不宁；地冻而裂，故土地分裂", size=10, color=BR)
f.concl("报应不是天罚，是气的形状落在人事的形状上")
f.save(OUT)

# ---------------- 701 暑散动 ----------------
f = Fig("暑散动", "lj701b-shu-san-dong")
data = [("暑", "699 行夏令", "国·仓·身"), ("散", "700 行冬令", "内·外·土"), ("动", "701 行春令", "人·兵·风")]
for i, (z, n, pt) in enumerate(data):
    x = 110 + i * 190
    f.rect(x, 130, 160, 200, stroke=BR, lw=1)
    f.t(x + 80, 236, z, size=22, color=OCH if i == 2 else INK)
    f.t(x + 80, 172, n, size=10, color=BR)
    f.t(x + 80, 286, pt, size=9, color=BR)
f.t(380, 356, "三股气，九个落点，皆自一处来：令与月不相值", size=10, color=INK)
f.concl("先找那个字，再读那三条")
f.save(OUT)

# ---------------- 702 析木之津 ----------------
f = Fig("析木之津", "lj702b-xi-mu-zhi-jin")
f.line(70, 240, 690, 240, color=BR, lw=1.2)
for i in range(11):
    x = 70 + i * 56
    f.line(x, 232, x, 248, color=LINE, lw=1)
f.line(70 + 11 * 56, 232, 70 + 11 * 56, 248, color=LINE, lw=1)
f.t(70, 222, "十二次", size=9, color=LG, anchor="start")
f.line(70 + 11 * 56 - 8, 270, 70 + 11 * 56 + 8, 270, color=OCH, lw=2)
f.t(70 + 11 * 56, 292, "析木", size=10, color=OCH)
f.t(70 + 11 * 56, 312, "之津", size=10, color=OCH)
# 渡口波纹
for k in range(3):
    f.line(70 + 11 * 56 - 46 + k * 4, 206 - k * 8, 70 + 11 * 56 + 46 - k * 4, 206 - k * 8, color=LG, lw=0.9)
f.t(70 + 11 * 56, 182, "渡口", size=9, color=BR)
f.t(300, 240 + 50, "", size=9, color=LG)
f.t(380, 356, "秦以建亥为岁首：人力之岁终，恰在天之渡口", size=10, color=INK)
f.concl("十二次之中，只有这一个格子叫「津」")
f.save(OUT)

# ---------------- 703 任与揆 ----------------
f = Fig("任与揆", "lj703b-ren-yu-kui")
f.line(90, 214, 670, 214, color=BR, lw=1, dash="5 4")
f.t(380, 200, "上：揆（人度于上）", size=10, color=BR)
f.t(380, 230, "下：任（物怀于下）", size=10, color=OCH)
# 下：怀
f.ring(300, 300, 34, OCH, 1.2)
f.t(300, 306, "任", size=14, color=OCH)
f.t(300, 356, "万物怀任于地下", size=9, color=BR)
# 上：度
f.line(480, 150, 620, 150, color=BR, lw=1.2)
for k in range(5):
    f.line(480 + k * 35, 144, 480 + k * 35, 158, color=BR, lw=1.0)
f.t(550, 134, "揆", size=12, color=INK)
f.t(550, 176, "揆然萌牙：度其将萌", size=9, color=BR)
f.concl("十干之名不是符号，是话：一个说怀，一个说揣")
f.save(OUT)

# ---------------- 704 君臣之位 ----------------
f = Fig("君臣之位", "lj704b-jun-chen-zhi-wei")
f.rect(220, 110, 320, 76, stroke=OCH, lw=1.3)
f.t(380, 140, "帝：黑精之君", size=12, color=OCH)
f.t(380, 164, "颛顼 · 高阳氏", size=9, color=BR)
f.arr(380, 190, 380, 216, BR, 1.0)
f.rect(220, 220, 320, 76, stroke=BR, lw=1.1)
f.t(380, 250, "神：水官之臣", size=12, color=INK)
f.t(380, 274, "玄冥 · 脩、熙相代", size=9, color=BR)
f.t(380, 330, "官名比人长久：人换而名不改", size=10, color=INK)
f.concl("帝是气的所有者，神是职的执行者：一套编制")
f.save(OUT)

# ---------------- 705 数少则清 ----------------
f = Fig("数少则清", "lj705b-shu-shao-ze-qing")
data = [("宫", 81, "君"), ("商", 72, "臣"), ("角", 64, "民"), ("徵", 54, "事"), ("羽", 48, "物")]
for i, (n, v, who) in enumerate(data):
    y = 130 + i * 46
    w = int(v * 2.2)
    f.rect(140, y, w, 30, stroke=BR, lw=1, fill="#EFEAE0" if i == 4 else "none")
    f.t(122, y + 21, n, size=11, color=INK, anchor="end")
    f.t(140 + w + 10, y + 21, str(v), size=10, color=BR, anchor="start")
    f.t(660, y + 21, who, size=10, color=OCH if i == 4 else LG, anchor="end")
f.t(380, 372, "数少则音清，音清则位贱：价值写在数上", size=10, color=INK)
f.concl("今日高音为美，汉人高音为贱：差别不在耳朵，在价值表")
f.save(OUT)

# ---------------- 706 闭而复始 ----------------
f = Fig("闭而复始", "lj706b-bi-er-fu-shi")
f.ring(380, 250, 110, BR, 1.0)
f.dot(380, 140, 5, OCH)
f.t(380, 124, "闭：该藏万物", size=10, color=OCH)
f.t(380, 250, "杂阳阂种", size=12, color=INK)
f.t(380, 272, "外闭曰阂：不是灭，是闭", size=9, color=BR)
f.t(250, 250, "复", size=20, color=OCH, anchor="end")
f.t(510, 250, "始", size=20, color=OCH, anchor="start")
f.t(380, 386, "终不是尽头，是复的开始", size=10, color=BR)
f.concl("冬不是死，是把生机封成种")
f.save(OUT)

# ---------------- 707 闭时祀通 ----------------
f = Fig("闭时祀通", "lj707b-bi-shi-tong-shen")
f.path("M 300 320 L 300 160 L 340 160 L 340 320", BR, lw=1.3)
f.path("M 460 320 L 460 160 L 420 160 L 420 320", BR, lw=1.3)
f.rect(340, 160, 80, 160, stroke=LG, lw=1, dash="4 4")
f.t(380, 146, "户", size=9, color=LG)
f.t(380, 250, "闭", size=13, color=LG)
f.arr(150, 240, 610, 240, color=OCH, lw=1.4)
f.t(380, 214, "祀行：求其能通", size=10, color=OCH)
f.t(380, 356, "季主闭，所祀主通：礼常反着配", size=10, color=INK)
f.concl("在最不通的时候，拜一个通的神")
f.save(OUT)

# ---------------- 708 四候上下 ----------------
f = Fig("四候上下", "lj708b-si-hou-xia-shang")
bands = [("虹藏不见", "象之绝", 120), ("雉入大水为蜃", "物之变", 180), ("地始冻", "地之始", 240), ("水始冰", "水之始", 300)]
for i, (a, b, y) in enumerate(bands):
    f.rect(120, y, 520, 44, stroke=BR, lw=1, fill="#EFEAE0" if i == 0 else "none")
    f.t(300, y + 28, a, size=11, color=INK)
    f.t(560, y + 28, b, size=9, color=BR)
f.arr(80, 322, 80, 122, color=OCH, lw=1.1)
f.t(96, 112, "自下而上", size=9, color=OCH, anchor="start")
f.concl("先从最低处结，最后到天上收：冬之入，两头夹")
f.save(OUT)

print("figs done 10")
