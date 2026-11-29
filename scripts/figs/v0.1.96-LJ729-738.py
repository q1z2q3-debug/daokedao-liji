# -*- coding: utf-8 -*-
"""v0.1.96 批（LJ729-LJ738）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


def f729b():
    f = Fig("候非有无，是深一层", "lj729b-hou-shen-yi-ceng")
    f.line(100, 158, 660, 158, color=BR, lw=1.0)
    f.t(88, 162, "时", 10, LG, "end")
    ticks = [(180, 30, "冰益壮"), (300, 52, "地始坼"), (420, 74, "鹖旦不鸣"), (540, 96, "虎始交")]
    for x, d, lab in ticks:
        f.line(x, 158, x, 158 + d, color=INK, lw=1.0)
        f.dot(x, 158 + d + 4, 3.0, INK)
        f.t(x, 146, lab, 10, LG)
    f.t(660, 158 + 96, "深", 10, OCH, "start")
    f.t(36, 378, "候记的不是有无，是有多深：一个「益」字，把四候串成一串渐。", 10, LG, "start")
    f.concl("候不是有或没有，是深了一层")
    f.save(OUT)


def f730b():
    f = Fig("不动九项，只搬一间屋", "lj730b-jiu-dong-yi-ge")
    for i in range(9):
        f.dot(110, 120 + i * 28, 3.4, INK)
    f.t(110, 104, "九项", 9, LG)
    x0, y0, c, g = 420, 150, 56, 6
    for r in range(3):
        for k in range(3):
            f.rect(x0 + k * (c + g), y0 + r * (c + g), c, c, stroke=LINE, lw=0.9)
    # 大庙（中室）赭
    f.rect(x0 + c + g, y0 + c + g, c, c, stroke=OCH, lw=1.4)
    f.t(x0 + c + g + c / 2, y0 + c + g + 34, "大庙", 9, OCH)
    # 左个：虚线
    f.rect(x0, y0 + c + g, c, c, stroke=BR, lw=1.0, dash="4 3")
    f.t(x0 + c / 2, y0 + c + g + 34, "左个", 9, BR)
    f.arr(390, 128, 470, 128, BR, 1.0)
    f.t(380, 132, "搬一格", 9, LG, "end")
    f.t(36, 400, "孟冬居左个，仲冬居大庙：一季之中，只搬一间屋。", 10, LG, "start")
    f.concl("九项一字不易，只把住处往中间挪一格")
    f.save(OUT)


def f731b():
    f = Fig("杀气不是凶，是可借的势", "lj731b-sha-qi-ke-jie")
    f.rect(190, 112, 380, 22, stroke=INK, lw=1.0)
    f.t(380, 127, "杀气之盛（冬）", 10, INK)
    for x, lab in ((240, "吏"), (380, "丧"), (520, "兵")):
        f.rect(x - 30, 210, 60, 86, stroke=BR, lw=1.0)
        f.t(x, 258, "饬" + lab, 10, BR)
        f.arr(x, 206, x, 140, BR, 0.9)
    f.t(36, 336, "一时之气，三事借之：礼不是逆时，是用时。", 10, LG, "start")
    f.concl("杀气不是凶气，是可以借来的势")
    f.save(OUT)


def f732b():
    f = Fig("冬政只有一条：不许开门", "lj732b-bu-xu-kai-men")
    f.rect(300, 168, 180, 150, stroke=INK, lw=1.1)
    f.rect(372, 262, 46, 56, stroke=OCH, lw=1.2)
    f.line(366, 296, 424, 302, color=OCH, lw=1.3)
    f.t(390, 156, "毋发盖", 9, LG)
    f.t(286, 206, "土事毋作", 9, LG, "end")
    f.t(496, 206, "毋发室屋", 9, LG, "start")
    f.t(390, 350, "起大众", 9, LG)
    f.t(60, 246, "天地亦一房", 10, LG, "start")
    f.t(60, 272, "开盖、发屋、起众", 10, LG, "start")
    f.t(60, 298, "皆拆其房", 10, LG, "start")
    f.concl("闭的反面不是开，是泄")
    f.save(OUT)


def f733b():
    f = Fig("闭有两层：闭天下，先闭宫", "lj733b-liang-ceng-zhi-bi")
    f.rect(70, 112, 620, 250, stroke=LINE, lw=1.0)
    f.rect(150, 150, 460, 172, stroke=BR, lw=1.0)
    f.rect(240, 190, 280, 92, stroke=OCH, lw=1.1)
    # 三道门（右侧各一闩）
    for x, y1, y2, c in ((686, 210, 262, LINE), (606, 200, 262, BR), (516, 212, 262, OCH)):
        f.line(x, y1, x, y2, color=c, lw=1.2)
        f.line(x - 8, (y1 + y2) / 2, x + 8, (y1 + y2) / 2, color=c, lw=1.2)
    f.t(96, 130, "天下", 9, LG, "start")
    f.t(170, 168, "宫", 9, LG, "start")
    f.t(258, 208, "房室", 9, LG, "start")
    f.t(36, 400, "远门、近门，各一重：越往里越紧，禁则先自近始。", 10, LG, "start")
    f.concl("两层闭：外闭天下，内闭宫室")
    f.save(OUT)


def f734b():
    f = Fig("六物皆备，然后有人负责", "lj734b-liu-wu-jian")
    items = [("秫稻必齐", 120), ("麹糵必时", 150), ("湛炽必絜", 180),
             ("水泉必香", 210), ("陶器必良", 240), ("火齐必得", 270)]
    for lab, y in items:
        f.rect(150, y, 420, 20, stroke=LINE, lw=0.9)
        f.t(360, y + 14, lab, 10, INK)
    f.rect(150, 322, 420, 22, stroke=OCH, lw=1.1)
    f.t(360, 338, "大酋监之", 11, OCH)
    f.t(36, 400, "六物者事也，非器也：由料到工，由工到火，一张工序单。", 10, LG, "start")
    f.concl("六物皆备，然后有人负责：标准之外要有监")
    f.save(OUT)


def f735b():
    f = Fig("取其利者，报其德", "lj735b-qu-yu-bao")
    f.line(120, 250, 640, 250, color=BR, lw=1.1)
    for x in (170, 250, 330, 410, 490):
        f.dot(x, 250, 2.6, BR)
    f.arr(210, 176, 210, 244, INK, 1.0)
    f.t(210, 164, "取其利（722 赋）", 9, LG)
    f.arr(540, 340, 540, 258, OCH, 1.1)
    f.t(540, 358, "报其德（735 祀）", 9, OCH)
    f.t(650, 254, "水", 10, LG, "start")
    f.t(36, 300, "海、川、源、泽、井泉：由大而小，一路排到最小。", 10, LG, "start")
    f.concl("取其利者，必报其德：一栏取，一栏报")
    f.save(OUT)


def f736b():
    f = Fig("不罚取者，是逼藏者", "lj736b-bu-fa-qu-zhe")
    f.rect(150, 148, 400, 22, stroke=INK, lw=1.0)
    f.t(350, 163, "命：谨盖藏（714）", 10, INK)
    f.rect(150, 232, 400, 22, stroke=BR, lw=1.0, dash="5 4")
    f.t(350, 247, "果：取之不诘", 10, BR)
    f.arr(560, 228, 560, 176, OCH, 1.1)
    f.t(578, 206, "逼", 10, OCH, "start")
    f.t(36, 300, "令若不行，就让损失来行令：不罚取者，正是罚失者。", 10, LG, "start")
    f.concl("不问谁拿了，只问谁没藏")
    f.save(OUT)


def f737b():
    f = Fig("取于天者许，夺于人者罪", "lj737b-qu-yu-tian")
    f.line(380, 110, 380, 400, color=LINE, lw=1.0)
    f.dot(190, 216, 3.4, INK)
    f.dot(250, 216, 3.4, INK)
    f.t(220, 190, "取", 11, INK)
    f.t(220, 262, "山林薮泽（无主）", 9, LG)
    f.dot(480, 216, 3.4, INK)
    f.dot(540, 216, 3.4, INK)
    f.xmark(510, 216, 8, OCH)
    f.t(510, 190, "夺", 11, INK)
    f.t(510, 262, "侵夺（有主）", 9, LG)
    f.t(36, 340, "分界不在「取」，在「夺」：许人向天讨食，不许人向人夺食。", 10, LG, "start")
    f.concl("取于天者许，夺于人者罪")
    f.save(OUT)


def f738b():
    f = Fig("一年最短的一天，是阳回来的那一天", "lj738b-yi-nian-zui-duan")
    f.line(120, 232, 640, 232, color=BR, lw=1.0)
    f.t(660, 236, "一年", 9, LG, "start")
    f.rect(300, 250, 26, 60, stroke=INK, lw=1.0)
    f.rect(340, 250, 26, 148, stroke=INK, lw=1.0)
    f.t(313, 328, "昼", 10, INK)
    f.t(353, 414, "夜", 10, INK)
    f.arr(313, 226, 313, 132, OCH, 1.2)
    f.t(313, 120, "阳起", 10, OCH)
    f.t(36, 300, "昼短到极处，阳在最深处起：至者极也，极处即反处。", 10, LG, "start")
    f.concl("最暗的一天，是转折的一天")
    f.save(OUT)


for fn in (f729b, f730b, f731b, f732b, f733b, f734b, f735b, f736b, f737b, f738b):
    fn()
print("fig done 10")
