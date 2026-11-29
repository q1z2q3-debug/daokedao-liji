# -*- coding: utf-8 -*-
import sys, os
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def f659():
    f = Fig("三令七报", "lj659b-san-ling-qi-bao")
    rows = [("冬令", 190, 3), ("春令", 260, 2), ("夏令", 330, 2)]
    for lab, y, n in rows:
        f.t(120, y + 15, lab, 11, BR, 'end')
        f.rect(140, y, n * 62, 22, stroke=BR, lw=1.0)
        for k in range(n):
            f.dot(140 + 31 + k * 62, y + 11, 3.4, OCH if lab == "夏令" else INK)
    f.t(140, 380, "每一点一报；气之所至，灾即随之", 9, LG, 'start')
    f.t(352, 190, "三报", 9, BR, 'start')
    f.t(290, 260, "二报", 9, BR, 'start')
    f.t(290, 330, "二报", 9, BR, 'start')
    f.concl("气之所至，灾即随之；气不及处，灾亦不至")
    f.save(OUT)


def f660():
    f = Fig("昏旦二钟", "lj660b-hun-dan-er-zhong")
    f.line(90, 300, 670, 300, color=BR, lw=1.2)
    f.line(380, 240, 380, 360, color=LINE, lw=1.0, dash="4,4")
    f.ring(240, 200, 26, OCH, 1.3)
    f.ring(520, 200, 22, INK, 1.3)
    f.line(240, 226, 240, 300, color=BR, lw=1.0, dash="3,3")
    f.line(520, 222, 520, 300, color=BR, lw=1.0, dash="3,3")
    f.t(240, 160, "牵牛中", 11, OCH)
    f.t(520, 160, "觜觿中", 11, INK)
    f.t(240, 328, "昏", 12, BR)
    f.t(520, 328, "旦", 12, BR)
    f.t(380, 396, "相距十二小时，各记一方", 9, LG)
    f.concl("星就是钟：古人不测钟表，测星")
    f.save(OUT)


def f661():
    f = Fig("七同律异", "lj661b-qi-shi-tong-yi-lv-yi")
    for k in range(7):
        f.dot(180 + k * 58, 180, 4.2, INK)
    f.t(180, 214, "", 9)
    f.t(560, 150, "七事一季不改", 10, LG, 'end')
    f.rect(180, 290, 340, 22, stroke=OCH, lw=1.3)
    f.t(350, 306, "律：南吕", 11, OCH)
    f.line(168, 180, 168, 290, color=LINE, lw=1.0, dash="4,4")
    f.t(536, 250, "一月一换", 9, BR, 'start')
    f.t(180, 386, "庚辛·少皞·毛·商·九·辛腥·门肝", 9, LG, 'start')
    f.concl("不变处见其稳，变处见其序")
    f.save(OUT)


def f662():
    f = Fig("未闻孰是", "lj662b-wei-wen-shu-shi")
    f.rect(110, 140, 230, 170, stroke=BR, lw=1.1)
    f.rect(420, 140, 230, 170, stroke=BR, lw=1.1)
    f.t(225, 210, "群鸟养羞", 12, INK)
    f.t(225, 244, "《月令》", 9, LG)
    f.t(535, 210, "丹良羞白鸟", 12, INK)
    f.t(535, 244, "《夏小正》", 9, LG)
    f.line(380, 150, 380, 300, color=BR, lw=1.2)
    f.gap(380, 215, 380, 235, half=9)
    f.t(380, 132, "文异", 9, OCH)
    f.t(380, 348, "郑所见本异：八月／九月", 9, BR)
    f.t(380, 376, "「未闻孰是」", 11, OCH)
    f.concl("不知道就说不知道：未闻比圆说更有分量")
    f.save(OUT)


def f663():
    f = Fig("中月居中", "lj663b-san-ju-san-pai")
    f.rect(185, 160, 76, 170, stroke=BR, lw=1.1)
    f.rect(342, 120, 76, 210, stroke=OCH, lw=1.3)
    f.rect(499, 160, 76, 170, stroke=BR, lw=1.1)
    f.t(223, 250, "左个", 11, BR)
    f.t(380, 226, "大庙", 12, OCH)
    f.t(380, 258, "当大室", 9, LG)
    f.t(537, 250, "右个", 11, BR)
    f.line(185, 348, 575, 348, color=LINE, lw=1.0)
    f.t(223, 372, "孟", 10, LG)
    f.t(380, 372, "仲", 10, LG)
    f.t(537, 372, "季", 10, LG)
    f.concl("中月居中：中这件事，也要有位子")
    f.save(OUT)


def f664():
    f = Fig("可久与日给", "lj664b-zhu-lao-qi")
    f.rect(170, 168, 400, 22, stroke=BR, lw=1.1)
    f.t(186, 184, "几杖", 10, INK, 'start')
    f.t(580, 184, "授：可久", 9, BR, 'start')
    f.rect(170, 272, 180, 22, stroke=OCH, lw=1.2)
    f.t(186, 288, "縻粥饮食", 10, OCH, 'start')
    f.t(370, 288, "行：日给", 10, OCH, 'start')
    for k in range(5):
        f.line(250 + k * 20, 274, 250 + k * 20, 292, color=LG, lw=1.0)
    f.line(170, 310, 350, 310, color=LINE, lw=0.9)
    f.t(170, 386, "助老气也：不是尊，不是敬，是补", 9, LG, 'start')
    f.concl("仁不在给多少，在给得对不对")
    f.save(OUT)


def f665():
    f = Fig("循其故", "lj665b-xun-qi-gu")
    f.rect(120, 130, 250, 210, stroke=BR, lw=1.3)
    f.t(245, 200, "故", 20, INK)
    f.t(245, 232, "衣冠之旧法", 9, LG)
    for k in range(3):
        x = 450 + k * 70
        f.rect(x, 150, 50, 64, stroke=BR, lw=1.0)
        f.xmark(x + 25, 182, 16, OCH)
    f.t(520, 240, "新制不许", 10, BR)
    f.t(120, 386, "必循其故：恒者制，量者数，常者式", 9, LG, 'start')
    f.concl("衣冠之事，最不许新")
    f.save(OUT)


def f666():
    f = Fig("枉桡反殃", "lj666b-wang-rao-fan-yang")
    f.rect(105, 140, 250, 130, stroke=BR, lw=1.1)
    f.rect(405, 140, 250, 130, stroke=BR, lw=1.1)
    f.t(230, 186, "枉", 13, INK)
    f.t(230, 216, "违法曲断：奸者得脱", 9, LG)
    f.t(530, 186, "桡", 13, INK)
    f.t(530, 216, "有理不申：冤者不申", 9, LG)
    f.rect(250, 340, 260, 26, stroke=OCH, lw=1.2)
    f.t(380, 358, "断者受其殃", 11, OCH)
    f.line(230, 290, 300, 340, color=OCH, lw=1.0)
    f.path("M 292 334 L 300 340 L 292 348", stroke=OCH, lw=1.0)
    f.line(530, 290, 460, 340, color=OCH, lw=1.0)
    f.path("M 468 334 L 460 340 L 468 348", stroke=OCH, lw=1.0)
    f.t(380, 396, "应重乃轻、应轻更重，皆不当", 9, LG)
    f.concl("断刑不当，殃回到断者身上")
    f.save(OUT)


def f667():
    f = Fig("备当则飨", "lj667b-bei-dang-shang-di-xiang")
    f.line(130, 288, 650, 288, color=BR, lw=1.4)
    for k in range(7):
        f.dot(170 + k * 72, 288, 4.0, OCH if k == 4 else INK)
    f.t(170, 258, "视", 9, LG)
    f.t(242, 258, "案", 9, LG)
    f.t(314, 258, "瞻", 9, LG)
    f.t(386, 258, "察", 9, LG)
    f.t(458, 258, "比", 9, OCH)
    f.t(530, 258, "量", 9, LG)
    f.t(602, 258, "视", 9, LG)
    f.t(380, 320, "皆中度", 11, BR)
    f.t(380, 356, "五者备当，上帝其飨", 11, INK)
    f.concl("一处不对，则非全飨：礼没有局部合格")
    f.save(OUT)


def f668():
    f = Fig("发陈气", "lj668b-fa-chen-qi")
    f.ring(230, 250, 48, OCH, 1.4)
    f.t(230, 255, "陈气", 11, OCH)
    f.path("M 278 232 Q 380 200 470 226", stroke=BR, lw=1.2)
    f.path("M 462 218 L 472 226 L 462 234", stroke=BR, lw=1.1)
    for k in range(3):
        x = 540 + k * 34
        f.line(x, 190, x, 310, color=BR, lw=1.1)
    f.t(574, 336, "九门磔禳", 9, BR)
    f.t(380, 400, "秋气新至，旧气未去；新故相薄，故发之", 9, LG)
    f.concl("难的本意不是驱鬼，是达")
    f.save(OUT)


for fn in (f659, f660, f661, f662, f663, f664, f665, f666, f667, f668):
    fn()
print("fig ok")
