# -*- coding: utf-8 -*-
"""v0.1.100 批（LJ769-LJ778）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


def f769b():
    f = Fig("早至不是恩，是亏", "lj769b-cui-sheng-cheng-shang")
    f.rect(120, 150, 500, 24, stroke=INK, lw=1.1)
    f.t(36, 166, "足月", 10, INK, "start")
    f.t(636, 166, "足其性", 10, BR, "start")
    f.rect(120, 240, 200, 24, stroke=INK, lw=1.1)
    f.rect(350, 240, 270, 24, stroke=LINE, lw=1.0, dash="5 4")
    f.line(336, 232, 336, 272, color=OCH, lw=1.8)
    f.t(36, 256, "早至", 10, INK, "start")
    f.t(636, 256, "不充其性", 10, OCH, "start")
    f.t(120, 300, "生气早至，生未足月就成了伤", 10, LG, "start")
    f.t(120, 322, "故胎夭多伤，国多固疾", 10, LG, "start")
    f.t(120, 396, "春令用在冬，催的不是生，是未熟的命", 10, LG, "start")
    f.concl("催生用在冬天，生就成了伤")
    f.save(OUT)


def f770b():
    f = Fig("少了冬天，来的就是灾", "lj770b-shao-le-dong-tian")
    f.t(36, 132, "时雪", 10, INK, "start")
    f.rect(140, 120, 420, 20, stroke=LINE, lw=1.0, dash="5 4")
    f.t(590, 132, "应至而不至", 10, BR, "start")
    f.t(36, 202, "冰冻", 10, INK, "start")
    f.rect(140, 190, 420, 20, stroke=INK, lw=1.1)
    f.rect(518, 186, 58, 28, stroke="#F7F4EE", fill="#F7F4EE", lw=1.0)
    f.line(540, 182, 540, 218, color=OCH, lw=1.6)
    f.t(590, 202, "当坚而已释", 10, OCH, "start")
    f.t(36, 272, "水潦", 10, INK, "start")
    f.rect(140, 260, 420, 20, stroke=INK, lw=1.1)
    f.arr(560, 270, 650, 270, INK, 1.2)
    f.t(660, 262, "败国", 10, BR, "start")
    f.t(140, 330, "该来的没来，该坚的化了，不该来的来了", 10, LG, "start")
    f.t(140, 396, "三报只在天与地：这一令泄的是一冬之藏", 10, LG, "start")
    f.concl("少了冬天，来的是灾")
    f.save(OUT)


def f771b():
    f = Fig("权可代，位不可代", "lj771b-quan-ke-dai-wei-bu-ke")
    f.rect(120, 110, 400, 250, stroke=LINE, lw=1.0, dash="6 4")
    f.t(120, 100, "君之位", 10, BR, "start")
    f.rect(180, 170, 280, 130, stroke=INK, lw=1.1)
    f.t(196, 162, "所代之政", 9, LG, "start")
    f.rect(200, 205, 64, 76, stroke=INK, lw=1.1)
    f.t(232, 248, "摄", 12, INK)
    f.t(232, 266, "上卿", 9, LG)
    f.arr(280, 243, 448, 243, INK, 1.2)
    f.t(360, 232, "听国政", 9, BR)
    f.gap(456, 243, 464, 243, half=6)
    f.line(470, 243, 508, 243, color=LINE, lw=1.0, dash="4 4")
    f.xmark(500, 243, 8)
    f.t(120, 390, "代的是事，不是位：过了「政」这一层，一步也不许进", 10, LG, "start")
    f.concl("权可代政，位不可代")
    f.save(OUT)


def f772b():
    f = Fig("位不是最近，是刚好那一级", "lj772b-wei-zhi-bu-shi-zui-jin")
    f.path("M 120 190 L 380 190 L 380 225 L 440 225 L 440 260 L 500 260 L 500 295 L 560 295 L 560 330 L 700 330",
           stroke=INK, lw=1.1)
    f.t(250, 176, "堂（太近）", 10, BR)
    f.t(640, 352, "阶下（太远）", 10, BR, "middle")
    f.t(470, 250, "阶", 10, BR, "start")
    f.line(380, 186, 380, 176, color=LINE, lw=1.0, dash="4 4")
    f.xmark(380, 182, 7)
    f.dot(380, 205, OCH, 4.5)
    f.t(392, 208, "尽等而不升堂", 9, OCH, "start")
    f.t(120, 396, "堂下则太远，堂上则太近：礼取其中那一级", 10, LG, "start")
    f.concl("礼求恰当的距离，不求最近")
    f.save(OUT)


def f773b():
    f = Fig("先惊动，后陈述，末了收干净", "lj773b-xian-jing-hou-chen")
    f.rect(60, 120, 200, 210, stroke=LINE, lw=1.0)
    f.rect(280, 120, 200, 210, stroke=LINE, lw=1.0)
    f.rect(500, 120, 200, 210, stroke=LINE, lw=1.0)
    f.t(160, 144, "声", 11, INK)
    for x in (110, 160, 210):
        f.ring(x, 190, 9, INK, 1.1)
    f.t(160, 224, "祝声三", 9, LG)
    f.t(380, 144, "辞", 11, INK)
    f.rect(310, 196, 140, 18, stroke=INK, lw=1.0)
    f.t(380, 240, "某之子生", 9, BR)
    f.t(380, 258, "敢告", 9, BR)
    f.t(600, 144, "收", 11, INK)
    f.rect(576, 186, 48, 14, stroke=INK, lw=1.0)
    f.t(600, 180, "币", 9, LG)
    f.arr(600, 206, 600, 272, INK, 1.2)
    f.line(540, 280, 660, 280, color=BR, lw=1.2)
    f.t(600, 300, "埋于阶间", 9, LG)
    f.t(60, 380, "告神要三步：惊动、陈述、收走凭据", 10, LG, "start")
    f.concl("说完的凭据，不留在明处")
    f.save(OUT)


def f774b():
    f = Fig("哀之深浅，决定止哭的早晚", "lj774b-ai-zhi-yu-liang")
    f.t(36, 166, "初生", 10, INK, "start")
    f.rect(140, 152, 500, 22, stroke=INK, lw=1.1)
    f.line(640, 144, 640, 182, color=OCH, lw=1.8)
    f.t(652, 160, "阶上止哭", 9, OCH, "start")
    f.t(36, 246, "三日", 10, INK, "start")
    f.rect(140, 232, 220, 22, stroke=INK, lw=1.1)
    f.line(360, 224, 360, 262, color=OCH, lw=1.8)
    f.t(372, 240, "入门止哭", 9, OCH, "start")
    f.t(140, 320, "哀甚则容其久哭，哀杀则早止", 10, LG, "start")
    f.t(140, 396, "同一止哭，位置不同：礼量的是哀的余量", 10, LG, "start")
    f.concl("礼度的是哀的余量")
    f.save(OUT)


def f775b():
    f = Fig("不会行礼的人，礼替他行", "lj775b-dai-bu-shi-jian")
    f.rect(200, 250, 52, 60, stroke=INK, lw=1.1)
    f.t(226, 286, "子", 12, INK)
    f.t(226, 328, "不能拜", 9, LG)
    f.rect(470, 200, 56, 110, stroke=INK, lw=1.1)
    f.t(498, 244, "奉", 12, INK)
    f.t(498, 262, "少师", 9, LG)
    f.t(498, 330, "能拜", 9, LG)
    f.path("M 498 316 Q 400 372 260 316", stroke=OCH, lw=1.3)
    f.t(378, 384, "拜哭", 9, OCH)
    f.t(120, 400, "礼认的是位，不是能：不能行的，有人代行", 10, LG, "start")
    f.concl("代不是僭，是补")
    f.save(OUT)


def f776b():
    f = Fig("三件上身，礼才成", "lj776b-san-jian-shang-shen")
    f.rect(120, 130, 500, 230, stroke=LINE, lw=1.0, dash="6 4")
    f.t(632, 124, "成", 10, BR, "start")
    f.rect(160, 170, 330, 20, stroke=INK, lw=1.1)
    f.t(36, 184, "袭", 11, INK, "start")
    f.t(510, 184, "掩衣", 9, LG, "start")
    f.rect(160, 220, 330, 20, stroke=INK, lw=1.1)
    f.t(36, 234, "衰", 11, INK, "start")
    f.t(510, 234, "服丧", 9, LG, "start")
    f.rect(160, 270, 330, 20, stroke=INK, lw=1.1)
    f.line(490, 266, 490, 294, color=INK, lw=1.2)
    f.t(36, 284, "杖", 11, INK, "start")
    f.t(510, 284, "凭位", 9, LG, "start")
    f.t(160, 340, "袭、衰、杖：缺一不成其为丧主", 10, LG, "start")
    f.concl("三件上身，婴儿即丧主")
    f.save(OUT)


def f777b():
    f = Fig("减其繁，不废其要", "lj777b-jian-fan-bu-fei-yao")
    f.t(36, 150, "五祀", 10, INK, "start")
    for i in range(5):
        f.dot(220 + i * 90, 144, INK, 4)
    f.t(36, 214, "山川", 10, INK, "start")
    for i in range(5):
        f.ring(220 + i * 90, 208, 7, INK, 1.0)
    f.t(140, 300, "三月", 9, LG, "start")
    f.rect(200, 288, 300, 18, stroke=INK, lw=1.0)
    f.t(140, 350, "三日", 9, OCH, "start")
    f.rect(200, 338, 110, 18, stroke=OCH, lw=1.3)
    f.t(330, 352, "丧中促遽：礼减其等，所告一个不省", 9, LG, "start")
    f.t(120, 400, "减的程序，不是减的对象：告五祀山川一处不缺", 10, LG, "start")
    f.concl("减其繁，不废其要")
    f.save(OUT)


def f778b():
    f = Fig("礼的地址，跟着对象走", "lj778b-li-de-di-zhi")
    f.rect(80, 150, 240, 180, stroke=INK, lw=1.1)
    f.t(200, 140, "殡", 11, INK)
    f.rect(130, 216, 140, 22, stroke=LINE, lw=1.0)
    f.t(200, 262, "有尸柩", 9, LG)
    f.rect(440, 150, 240, 180, stroke=INK, lw=1.1)
    f.t(560, 140, "祢", 11, INK)
    f.rect(542, 200, 36, 70, stroke=INK, lw=1.1)
    f.t(560, 300, "唯主在", 9, LG)
    f.arr(336, 240, 428, 240, OCH, 1.3)
    f.line(386, 232, 386, 248, color=OCH, lw=1.2)
    f.t(386, 224, "葬", 9, OCH)
    f.t(120, 380, "同一告礼，棺在则告殡，棺去则告主", 10, LG, "start")
    f.concl("对象变了，地址就得变")
    f.save(OUT)


if __name__ == "__main__":
    for fn in (f769b, f770b, f771b, f772b, f773b, f774b, f775b, f776b, f777b, f778b):
        fn()
    print("done")
