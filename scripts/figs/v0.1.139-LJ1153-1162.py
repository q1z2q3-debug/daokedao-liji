# -*- coding: utf-8 -*-
"""v0.1.139 批（LJ1153-LJ1162）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "assets", "fig")


def f1153b():
    f = Fig("迎长日之至", "lj1153b-chang-ri")
    f.t(70, 186, "日长", 9, LG, 'start')
    f.line(120, 330, 660, 330, color=INK, lw=1.2)
    for x, h in ((180, 70), (330, 130), (470, 180), (600, 210)):
        f.rect(x - 15, 330 - h, 30, h, stroke=LG, lw=1.0)
    f.line(180, 250, 180, 344, color=OCH, lw=1.0, dash="4 3")
    f.t(180, 366, "寅月·郊", 10, OCH)
    f.t(330, 366, "卯月·昼分", 10, INK)
    f.t(470, 366, "辰月", 9, LG)
    f.t(600, 366, "巳月", 9, LG)
    f.t(150, 148, "日未最长，而已在长", 10, LG, 'start')
    f.t(330, 184, "自此日长", 9, BR)
    f.concl("迎其将至，不祭其已盛")
    f.save(OUT)


def f1154b():
    f = Fig("大报天而主日", "lj1154b-bu-wei-zhu")
    f.rect(120, 140, 340, 220, stroke=INK, lw=1.1)
    f.rect(132, 152, 316, 196, stroke=LINE, lw=0.9)
    f.ring(290, 250, 26, INK, 1.2)
    f.t(290, 254, "日", 11, INK)
    for a in ((-100, 0), (100, 0), (0, -100), (0, 100), (-71, -71), (71, -71), (-71, 71), (71, 71)):
        f.dot(290 + a[0], 250 + a[1], 2.6, LG)
    f.t(290, 118, "席：天之诸神，徧报", 9, LG)
    f.rect(560, 196, 76, 108, stroke=BR, lw=1.1)
    f.t(598, 232, "所出", 10, BR)
    f.t(598, 254, "之帝", 10, BR)
    f.t(598, 284, "不入席", 9, BR)
    f.line(462, 250, 556, 250, color=BR, lw=1.0)
    f.gap(492, 250, 526, 250, 9)
    f.t(509, 240, "不入", 8, BR)
    f.t(380, 396, "所出尊，不与诸神为宾主——犹君燕群臣，使膳宰为主人", 10, LG)
    f.concl("至尊者退居席外——礼容纳不了它")
    f.save(OUT)


def f1155b():
    f = Fig("扫地而祭，於其质也", "lj1155b-zhi")
    f.rect(120, 196, 300, 24, stroke=INK, lw=1.0)
    f.t(150, 212, "天下之物", 9, INK, 'start')
    f.line(420, 208, 572, 208, color=BR, lw=1.0)
    f.gap(478, 208, 512, 208, 9)
    f.t(495, 198, "无称", 8, BR)
    f.ring(606, 208, 28, OCH, 1.3)
    f.t(606, 212, "天", 11, OCH)
    f.t(400, 176, "无一物可称其德", 10, LG)
    f.t(380, 300, "称，相配也；天下之物，无一物配得上天", 10, LG)
    f.t(200, 340, "故其祭扫地而不坛", 10, BR)
    f.t(200, 366, "器用陶匏，牲用骍犊", 10, BR)
    f.concl("简朴不是风格，是唯一诚实的选择")
    f.save(OUT)


def f1156b():
    f = Fig("卜郊：受命与作龟", "lj1156b-zu-qin")
    f.rect(240, 140, 120, 54, stroke=INK, lw=1.1)
    f.t(300, 164, "祖庙", 11, INK)
    f.t(300, 186, "受命", 9, LG)
    f.rect(240, 300, 120, 54, stroke=BR, lw=1.1)
    f.t(300, 324, "祢宫", 11, BR)
    f.t(300, 346, "作龟", 9, BR)
    f.arr(268, 200, 268, 292, BR, 1.0)
    f.t(258, 248, "命", 9, BR, 'end')
    f.arr(332, 292, 332, 200, OCH, 1.0)
    f.t(342, 248, "事", 9, OCH, 'start')
    f.t(140, 168, "命宜由尊者出", 9, LG, 'start')
    f.t(140, 328, "事宜就亲近者", 9, LG, 'start')
    f.t(380, 400, "郊事既尊，不敢专辄：先告而后卜", 10, LG)
    f.concl("名分先于日子")
    f.save(OUT)


def f1157b():
    f = Fig("王立于泽，亲听誓命", "lj1157b-jiao-jian")
    f.rect(300, 216, 160, 76, stroke=INK, lw=1.2)
    f.t(380, 246, "王", 13, INK)
    f.t(380, 274, "立而听", 9, LG)
    f.rect(110, 216, 120, 76, stroke=BR, lw=1.0)
    f.t(170, 244, "祖庙", 10, BR)
    f.t(170, 268, "告而后卜", 9, BR)
    f.rect(530, 216, 120, 76, stroke=BR, lw=1.0)
    f.t(590, 244, "泽宫", 10, BR)
    f.t(590, 268, "聚众而誓", 9, BR)
    f.arr(238, 254, 292, 254, BR, 1.0)
    f.arr(522, 254, 468, 254, OCH, 1.0)
    f.t(265, 240, "教", 9, BR)
    f.t(495, 240, "谏", 9, OCH)
    f.t(380, 350, "告祖作祢为受教，立泽听誓为受谏", 10, LG)
    f.t(380, 196, "一君而两受：向祖先学，向有司听", 10, BR)
    f.concl("礼把君主放在听者的位置上")
    f.save(OUT)


def f1158b():
    f = Fig("献命：戒两遍", "lj1158b-liang-jie")
    f.rect(120, 128, 520, 250, stroke=INK, lw=1.0)
    f.t(146, 116, "库门之内", 9, LG, 'start')
    f.rect(310, 184, 290, 150, stroke=OCH, lw=1.2)
    f.t(180, 178, "百官", 11, INK)
    f.t(180, 200, "公卿以下 · 疏", 9, LG)
    for i in range(5):
        f.dot(164 + i * 26, 232, 3.0, INK)
    f.t(430, 214, "百姓（王之亲）", 10, OCH)
    f.t(430, 236, "入庙戒亲亲", 9, BR)
    for i in range(3):
        f.dot(398 + i * 26, 266, 3.4, OCH)
    f.arr(276, 236, 306, 244, BR, 1.0)
    f.t(380, 402, "祭日皮弁听报：日常装束里的非常", 10, LG)
    f.concl("越亲，越要另戒一次")
    f.save(OUT)


def f1159b():
    f = Fig("弗命而民听上", "lj1159b-bu-ming")
    f.rect(296, 100, 168, 48, stroke=INK, lw=1.1)
    f.t(380, 122, "王", 12, INK)
    f.t(380, 140, "不特命", 9, LG)
    f.line(380, 152, 380, 200, color=BR, lw=1.0, dash="5 5")
    f.t(392, 182, "弗命", 9, BR, 'start')
    for i, (y, lab) in enumerate(((212, "丧者不哭"), (270, "汜埽反道"), (328, "乡为田烛"))):
        f.rect(140, y, 480 - i * 40, 22, stroke=LG, lw=1.0)
        f.t(152, y - 8, lab, 9, BR, 'start')
    f.t(380, 396, "有司常禁在先，王不特命；记礼者盛美之，亦自留疑", 10, LG)
    f.concl("民在你未下令时已做——赞美里也有保留")
    f.save(OUT)


def f1160b():
    f = Fig("王被衮以象天", "lj1160b-shu-tian")
    f.t(380, 128, "十二：天数之极", 10, LG)
    for i in range(12):
        f.dot(170 + i * 32, 168, 3.0, LG)
    f.rect(170, 240, 420, 22, stroke=INK, lw=1.0)
    f.t(182, 256, "衮与旂：日月星辰、龙章", 9, INK, 'start')
    f.rect(170, 300, 200, 22, stroke=BR, lw=1.0)
    f.t(182, 316, "素车：质", 9, BR, 'start')
    f.t(380, 380, "天垂象，圣人则之：郊所以明天道", 10, BR)
    f.concl("用数表尽，不用多表盛")
    f.save(OUT)


def f1161b():
    f = Fig("帝牛不吉，以为稷牛", "lj1161b-yang-er")
    f.rect(140, 140, 130, 56, stroke=INK, lw=1.1)
    f.t(205, 166, "帝牛", 11, INK)
    f.t(205, 186, "事天神", 9, LG)
    f.rect(470, 140, 140, 56, stroke=BR, lw=1.1)
    f.t(540, 166, "稷牛", 11, BR)
    f.t(540, 186, "事人鬼", 9, BR)
    f.arr(460, 168, 282, 168, BR, 1.0)
    f.t(348, 156, "不吉则顶", 9, BR)
    f.rect(140, 270, 310, 20, stroke=INK, lw=1.0)
    f.t(152, 284, "在涤三月", 9, INK, 'start')
    for i in range(3):
        f.line(380 + i * 14, 263, 380 + i * 14, 297, color=BR, lw=0.9)
    f.rect(500, 270, 140, 20, stroke=BR, lw=1.0)
    f.t(512, 284, "唯具", 9, BR, 'start')
    f.t(380, 356, "替上去的，也是养过三月的那一头", 10, LG)
    f.t(380, 388, "两牛皆不吉，则止不郊", 10, BR)
    f.concl("预案是同级的，不是凑合的")
    f.save(OUT)


def f1162b():
    f = Fig("万物本乎天，人本乎祖", "lj1162b-bao-ben")
    f.ring(210, 160, 32, INK, 1.2)
    f.t(210, 164, "天", 12, INK)
    f.ring(550, 160, 32, BR, 1.2)
    f.t(550, 164, "祖", 12, BR)
    f.t(210, 214, "万物之本", 9, LG)
    f.t(550, 214, "人之本", 9, BR)
    f.line(222, 190, 350, 292, color=LG, lw=1.0)
    f.line(538, 190, 410, 292, color=LG, lw=1.0)
    f.rect(320, 292, 120, 58, stroke=INK, lw=1.1)
    f.t(380, 318, "坛", 11, INK)
    f.t(380, 340, "配上帝", 9, LG)
    f.t(380, 386, "谢其所获曰报，归其所初曰反", 10, LG)
    f.concl("两个本，不并作一个")
    f.save(OUT)


for fn in (f1153b, f1154b, f1155b, f1156b, f1157b,
           f1158b, f1159b, f1160b, f1161b, f1162b):
    fn()
print("done 10 fig")
