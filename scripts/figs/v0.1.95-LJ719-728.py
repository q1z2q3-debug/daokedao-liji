import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
import math

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# ---- 719 一祭三名 ----
f = Fig("一祭三名", "lj719b-yi-ji-san-ming")
for i, (a, b) in enumerate([("祈", "天宗"), ("割", "公社门闾"), ("腊", "先祖五祀")]):
    x = 120 + i * 200
    f.rect(x, 120, 150, 64, stroke=BR, lw=1.1)
    f.t(x + 75, 152, a, size=16, color=INK)
    f.t(x + 75, 172, b, size=9, color=BR)
    f.line(x + 75, 184, 380, 240, LINE, 1.0, dash="4 4")
f.ring(380, 268, 34, OCH, 1.4)
f.t(380, 274, "蜡", size=18, color=OCH)
f.t(380, 320, "一祭而三名：郑谓「互文」", size=10, color=BR)
f.t(380, 344, "细别之：蜡（皮弁素服）／息民（黄衣黄冠）", size=9, color=LG)
f.concl("名字多了，不是三件事，是叫法不同")
f.save(OUT)

# ---- 720 一张一弛 ----
f = Fig("一张一弛", "lj720b-zhang-yi-chi")
d = "M 90 230"
for k in range(8):
    d += f" L {98 + k * 15} {200 if k % 2 == 0 else 260}"
f.path(d + " L 240 230", BR, lw=1.4)
f.t(160, 292, "张：正齿位", size=10, color=BR)
f.line(260, 230, 670, 230, LG, 1.4)
f.t(470, 292, "弛：无算爵", size=10, color=LG)
f.line(255, 200, 255, 262, OCH, 1.0, dash="4 3")
f.t(380, 176, "先立序，后尽欢", size=10, color=OCH)
f.t(380, 348, "礼不只管张，也安排弛", size=10, color=INK)
f.concl("约束在前，放开在后，才放得住")
f.save(OUT)

# ---- 721 习非正用 ----
f = Fig("习非正用", "lj721b-xi-fei-zheng-yong")
f.rect(130, 140, 220, 200, stroke=BR, lw=1.1, dash="5 4")
f.t(240, 172, "习：孟冬", size=11, color=INK)
f.t(240, 200, "讲武", size=10, color=BR)
f.t(240, 228, "射·御·力", size=10, color=BR)
f.t(240, 300, "未正用", size=11, color=OCH)
f.rect(430, 140, 220, 200, stroke=BR, lw=1.2, fill="#EFEAE0")
f.t(540, 172, "用：仲冬", size=11, color=INK)
f.t(540, 200, "大阅", size=10, color=BR)
f.t(540, 228, "教战", size=10, color=BR)
f.t(540, 300, "礼仪备", size=11, color=OCH)
f.t(380, 380, "营室主武，故此月讲武：星宿是人事的字典", size=9, color=LG)
f.concl("练在礼中，战在礼外")
f.save(OUT)

# ---- 722 取与界 ----
f = Fig("取与界", "lj722b-qu-yu-jie")
f.line(90, 250, 680, 250, BR, 1.3)
for k in range(7):
    f.line(110 + k * 95, 242, 110 + k * 95, 258, BR, 1.0)
f.line(90, 200, 680, 200, OCH, 1.2, dash="6 4")
f.t(380, 186, "界：毋敢侵削", size=10, color=OCH)
f.arr(300, 300, 300, 258, BR, 1.1)
f.t(300, 320, "取：收水泽之赋", size=10, color=BR)
f.t(380, 356, "同一条令，一半是取，一半是不许多取", size=10, color=INK)
f.concl("民怨的成本，算在最高处")
f.save(OUT)

# ---- 723 密破则泄 ----
f = Fig("密破则泄", "lj723b-mi-po-ze-xie")
f.path("M 180 300 L 180 160 L 560 160 L 560 300", BR, lw=1.3)
f.line(180, 300, 262, 300, BR, 1.3)
f.line(298, 300, 560, 300, BR, 1.3)
f.t(380, 320, "冻闭不密", size=10, color=OCH)
for k in range(4):
    f.dot(298 + (k % 2) * 6, 288 - k * 22, 2.6, OCH)
f.arr(330, 270, 330, 200, OCH, 0.9)
f.t(380, 148, "地气上泄", size=9, color=OCH)
f.t(380, 356, "冬的失败不是不冷，是漏气", size=10, color=INK)
f.concl("密破则泄，泄则生机外散")
f.save(OUT)

# ---- 724 复出之逆 ----
f = Fig("复出之逆", "lj724b-fu-chu-zhi-ni")
f.line(80, 260, 680, 260, BR, 1.2)
f.t(120, 284, "地", size=9, color=BR, anchor="start")
for k in range(4):
    x = 220 + k * 80
    f.dot(x, 296, 3.0, LG)
f.t(380, 322, "藏：蛰虫在下", size=9, color=LG)
f.dot(500, 224, 3.4, OCH)
f.dot(560, 236, 3.4, OCH)
f.arr(500, 288, 500, 240, OCH, 1.0)
f.t(540, 200, "复出", size=10, color=OCH)
f.t(380, 356, "顺则藏，逆则复出：顺逆之别全在一个「复」字", size=10, color=INK)
f.concl("复不是再来，是违其时再来")
f.save(OUT)

# ---- 725 不时之总 ----
f = Fig("不时之总", "lj725b-bu-shi-zhi-zong")
f.line(90, 250, 680, 250, BR, 1.3)
for k in range(5):
    x = 130 + k * 130
    f.line(x, 242, x, 258, BR, 1.0)
    f.t(x, 278, ["孟秋", "仲秋", "季秋", "孟冬", "仲冬"][k], size=9, color=LG)
f.dot(196, 220, 4.0, OCH)
f.t(196, 204, "霜", size=10, color=OCH)
f.line(130, 220, 262, 220, LG, 0.8, "3 3")
f.t(380, 340, "不在其格而有：此谓「不时」", size=10, color=INK)
f.concl("判断标准不是有无，是时否")
f.save(OUT)

# ---- 726 十二次之名 ----
f = Fig("十二次之名", "lj726b-shi-er-ci-zhi-ming")
cx, cy, r = 380, 240, 120
for k in range(12):
    a = math.radians(-90 + k * 30)
    x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    f.line(cx + (r - 10) * math.cos(a), cy + (r - 10) * math.sin(a),
           cx + (r + 8) * math.cos(a), cy + (r + 8) * math.sin(a), BR, 1.0)
f.ring(cx, cy, r, LG, 1.0)
names = ["星纪", "玄枵", "娵訾", "降娄", "大梁", "实沈", "鹑首", "鹑火", "鹑尾", "寿星", "大火", "析木"]
for k, nm in enumerate(names):
    a = math.radians(-90 + k * 30 + 15)
    x, y = cx + (r + 44) * math.cos(a), cy + (r + 44) * math.sin(a)
    f.t(x, y + 3, nm, size=8, color=OCH if nm in ("星纪", "析木") else LG)
f.t(cx, cy + 4, "十二次", size=11, color=INK)
f.t(380, 372, "十二次不是十二格，是十二个词", size=9, color=BR)
f.concl("析木是渡口，星纪是纲纪：汉人的天是一本词典")
f.save(OUT)

# ---- 727 九不变一变 ----
f = Fig("九不变一变", "lj727b-liang-tao-shi-zhong")
labs = ["日", "帝", "神", "虫", "音", "数", "味", "臭", "祀", "律"]
for i, s in enumerate(labs):
    x = 90 + i * 60
    if i < 9:
        f.rect(x, 170, 44, 44, stroke=BR, lw=1.0)
        f.t(x + 22, 198, s, size=10, color=INK)
    else:
        f.rect(x, 170, 44, 44, stroke=OCH, lw=1.6, fill="#EFEAE0")
        f.t(x + 22, 198, s, size=10, color=OCH)
f.t(90 + 9 * 60 + 22, 240, "只此一变", size=9, color=OCH)
f.t(266, 150, "九项不动：一季之体", size=9, color=BR)
f.line(90, 300, 540, 300, LINE, 0.9, dash="4 4")
f.t(380, 330, "走季：五行一套　／　走月：一季三律", size=10, color=INK)
f.concl("礼有两套时钟：位置走月，属性走季")
f.save(OUT)

# ---- 728 黄锺之义 ----
f = Fig("黄锺之义", "lj728b-huang-zhong-zhi-yi")
f.rect(300, 120, 26, 200, stroke=OCH, lw=1.6, fill="#EFEAE0")
f.t(313, 108, "黄锺 九寸", size=10, color=OCH)
f.rect(420, 210, 20, 110, stroke=BR, lw=1.0)
f.t(430, 200, "应锺 四寸", size=9, color=BR)
f.rect(480, 250, 18, 70, stroke=BR, lw=1.0)
f.t(489, 240, "羽 四寸八", size=9, color=BR)
f.t(200, 180, "长", size=11, color=INK)
f.t(200, 230, "浊", size=11, color=INK)
f.t(200, 280, "尊", size=11, color=INK)
f.arr(240, 160, 290, 160, BR, 0.9)
f.arr(240, 230, 290, 230, BR, 0.9)
f.arr(240, 290, 290, 290, BR, 0.9)
f.t(380, 348, "黄者中之色，锺者种也：名字就是义", size=10, color=BR)
f.concl("一律养六气九德：律不是乐，是政")
f.save(OUT)

print("figs done 10")
