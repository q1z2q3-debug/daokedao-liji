import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# ---- 709 黑深玄浅 ----
f = Fig("黑深玄浅", "lj709b-hei-shen-xuan-qian")
rows = [("衣", "黑（深）", "#2A2723"), ("旂", "玄（浅）", "#5B544B"), ("玉", "玄（就自然）", "#8C8378")]
for i, (n, lab, col) in enumerate(rows):
    y = 130 + i * 62
    f.rect(160, y, 250, 40, stroke=BR, lw=1, fill=col)
    f.t(140, y + 26, n, size=12, color=INK, anchor="end")
    f.t(430, y + 26, lab, size=10, color=BR, anchor="start")
f.line(560, 120, 560, 330, color=BR, lw=1, dash="5 4")
f.t(640, 140, "人为：可染", size=10, color=BR)
f.t(640, 320, "自然：不可染", size=10, color=OCH)
f.t(380, 372, "能同则同，不能同则分：玉只能就其为浅", size=10, color=INK)
f.concl("礼不改造天然之物，只选它")
f.save(OUT)

# ---- 710 赏死恤孤 ----
f = Fig("赏死恤孤", "lj710b-shang-si-xu-gua")
f.rect(110, 130, 180, 80, stroke=OCH, lw=1.2)
f.t(200, 162, "赏：对名", size=11, color=OCH)
f.t(200, 188, "大功加赏", size=9, color=BR)
f.rect(470, 130, 180, 80, stroke=BR, lw=1.1)
f.t(560, 162, "恤：对实", size=11, color=INK)
f.t(560, 188, "财禄给妻子", size=9, color=BR)
f.arr(200, 216, 200, 258, BR, 1.0)
f.arr(560, 216, 560, 258, BR, 1.0)
f.rect(110, 264, 540, 56, stroke=LINE, lw=1, dash="5 4")
f.t(380, 298, "死事者之家：恩不能及死人，只能及生人", size=10, color=INK)
f.t(380, 372, "还反即行，因杀气之盛而赏其家后", size=10, color=BR)
f.concl("礼不假装报答死者，它只照顾死者留下的人")
f.save(OUT)

# ---- 711 象贵数贱 ----
f = Fig("象贵数贱", "lj711b-xiang-gui-shu-jian")
f.rect(150, 120, 180, 210, stroke=BR, lw=1.2)
f.t(240, 152, "龟：以象示", size=11, color=INK)
f.t(240, 300, "长 · 可衅", size=10, color=OCH)
f.rect(430, 210, 180, 120, stroke=BR, lw=1.1)
f.t(520, 240, "筮：以数告", size=11, color=INK)
f.t(520, 300, "短 · 只审", size=10, color=BR)
f.t(240, 356, "血涂三处：龟、筴、兆文", size=9, color=BR)
f.t(520, 356, "卦不涂：省录而已", size=9, color=BR)
f.line(70, 120, 690, 120, color=LINE, lw=0.8)
f.concl("象比数贵，故龟可衅而筮只可审")
f.save(OUT)

# ---- 712 罪藏于吏 ----
f = Fig("罪藏于吏", "lj712b-zui-cang-yu-li")
f.rect(200, 120, 360, 56, stroke=BR, lw=1)
f.t(380, 154, "罪在下", size=11, color=INK)
f.arr(380, 176, 380, 208, BR, 1.0)
f.rect(180, 214, 400, 62, stroke=OCH, lw=2.0)
f.t(380, 252, "吏：阿党曲桡", size=12, color=OCH)
f.arr(380, 276, 380, 306, BR, 1.0)
f.rect(200, 312, 360, 54, stroke=BR, lw=1)
f.t(380, 344, "上听：罪无掩蔽", size=11, color=INK)
f.t(620, 250, "掩者在此", size=9, color=OCH)
f.concl("罪的隐现不决于罪，决于吏")
f.save(OUT)

# ---- 713 十六字义 ----
f = Fig("十六字义", "lj713b-shi-liu-zi-zhi-yi")
f.arr(300, 300, 300, 130, color=OCH, lw=1.4)
f.t(300, 112, "天气上腾", size=11, color=OCH)
f.arr(460, 130, 460, 300, color=BR, lw=1.4)
f.t(460, 320, "地气下降", size=11, color=BR)
f.line(360, 130, 360, 300, color=LG, lw=0.9, dash="6 5")
f.t(380, 250, "不通", size=13, color=INK)
f.t(380, 366, "此十六字，是《月令》给冬下的定义", size=10, color=INK)
f.concl("冬不是冷，是不通：故所令者，门窗")
f.save(OUT)

# ---- 714 守与巡 ----
f = Fig("守与巡", "lj714b-shou-yu-xun")
f.path("M 170 320 L 170 210 L 250 176 L 330 210 L 330 320", BR, lw=1.2)
f.t(250, 344, "府库囷仓：守", size=10, color=BR)
f.t(250, 156, "闭", size=9, color=OCH)
pts = [(430, 230), (500, 190), (570, 240), (640, 200), (660, 280)]
for i in range(len(pts) - 1):
    f.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], LINE, 1.0, dash="5 4")
for (x, y) in pts:
    f.dot(x, y, 3.0, OCH)
f.t(540, 344, "刍禾薪蒸：巡", size=10, color=OCH)
f.t(540, 156, "不敛者，寻之", size=9, color=BR)
f.concl("守其已成，巡其未收：一静一动")
f.save(OUT)

# ---- 715 九动九事 ----
f = Fig("九动九事", "lj715b-jiu-dong-jiu-shi")
words = ["坏·益厚", "戒·门闾", "修·键闭", "慎·管籥", "固·封疆", "备·边竟", "完·要塞", "谨·关梁", "塞·徯径"]
for i, w in enumerate(words):
    r, c = i // 3, i % 3
    x = 130 + c * 180
    y = 120 + r * 92
    f.rect(x, y, 160, 72, stroke=BR, lw=1)
    f.t(x + 80, y + 44, w, size=11, color=INK)
f.t(380, 396, "一字一义，皆随事戒约：礼的动词有分工", size=10, color=BR)
f.concl("字面与字义相反的，第一个就是「坏」")
f.save(OUT)

# ---- 716 三层之裹 ----
f = Fig("三层之裹", "lj716b-san-ceng-zhi-guo")
f.rect(120, 120, 520, 240, stroke=LG, lw=1.0)
f.t(140, 142, "土：丘垄大小", size=9, color=LG, anchor="start")
f.rect(180, 150, 400, 180, stroke=BR, lw=1.1)
f.t(200, 172, "棺：厚薄", size=9, color=BR, anchor="start")
f.rect(250, 182, 260, 116, stroke=OCH, lw=1.2)
f.t(270, 204, "衣：袭敛", size=9, color=OCH, anchor="start")
f.rect(330, 216, 100, 48, stroke=INK, lw=1.0, dash="4 3")
f.t(380, 245, "身", size=10, color=INK)
f.t(380, 390, "由内而外三层：贴身、容身、覆身", size=10, color=INK)
f.concl("尺寸即等级：厚薄是等级的度量单位")
f.save(OUT)

# ---- 717 物勒工名 ----
f = Fig("物勒工名", "lj717b-wu-le-gong-ming")
f.rect(230, 130, 300, 180, stroke=BR, lw=1.2)
f.rect(250, 150, 260, 140, stroke=LINE, lw=1.0)
for k in range(3):
    f.line(280, 186 + k * 34, 380, 186 + k * 34, LG, 1.0)
f.t(410, 200, "工名", size=9, color=OCH, anchor="start")
f.t(410, 234, "度", size=9, color=BR, anchor="start")
f.t(410, 268, "程", size=9, color=BR, anchor="start")
f.t(380, 348, "器坏则名在，无可推", size=10, color=INK)
f.concl("质量追溯的祖宗，是刻在器物上的一个名字")
f.save(OUT)

# ---- 718 酒以序位 ----
f = Fig("酒以序位", "lj718b-jiu-yi-xu-wei")
hs = [96, 84, 72, 62, 54, 48]
for i, h in enumerate(hs):
    x = 190 + i * 70
    f.line(x, 300, x, 300 - h, BR, 1.3)
    f.t(x, 318, str(i + 1), size=9, color=LG)
f.arr(120, 300, 660, 300, color=OCH, lw=1.0)
f.t(380, 344, "以年为序，不以爵", size=10, color=OCH)
f.t(380, 168, "齿位", size=11, color=INK)
f.concl("酒是手段，次序是目的")
f.save(OUT)

print("figs done 10")
