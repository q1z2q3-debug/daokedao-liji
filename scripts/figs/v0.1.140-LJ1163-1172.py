# -*- coding: utf-8 -*-
"""v0.1.140 批（LJ1163-LJ1172）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "assets", "fig")


def f1163b():
    f = Fig("天子大蜡八", "lj1163b-ba-la")
    f.t(380, 130, "八神：皆「有益於人」，皆在近处", 10, LG)
    for i in range(8):
        f.dot(160 + i * 60, 200, 5.0 if i < 2 else 4.0, OCH if i < 2 else INK)
    f.t(160, 224, "先啬", 9, OCH)
    f.t(220, 224, "司啬", 9, OCH)
    for i, n in zip(range(2, 8), ("农", "邮表畷", "猫虎", "坊", "水庸", "昆虫")):
        f.t(160 + i * 60, 224, n, 9, LG)
    f.line(120, 260, 660, 260, color=BR, lw=0.9)
    f.t(380, 292, "日月象物去人远，虽祭，不入八神之数", 10, BR)
    f.t(380, 330, "蜡者，索也：岁暮万物已藏，人主动去找", 10, LG)
    f.concl("把散在各处的恩，一次收拢来还")
    f.save(OUT)


def f1164b():
    f = Fig("飨农与禽兽：仁至义尽", "lj1164b-ren-yi")
    f.rect(150, 150, 200, 130, stroke=INK, lw=1.1)
    f.t(250, 180, "仁", 13, INK)
    f.t(250, 206, "不忘恩而报之", 10, LG)
    f.t(250, 232, "猫食田鼠、虎食田豕", 9, LG)
    f.rect(410, 150, 200, 130, stroke=BR, lw=1.1)
    f.t(510, 180, "义", 13, BR)
    f.t(510, 206, "有功而必报之", 10, LG)
    f.t(510, 232, "坊蓄水障水、庸受水泄水", 9, LG)
    f.line(120, 320, 660, 320, color=LG, lw=0.9)
    f.t(380, 306, "使之必报之：用谁，就谢谁", 10, BR)
    f.t(380, 360, "连猛兽与土功也在报的清单里", 10, LG)
    f.concl("报恩的清单可以往下排")
    f.save(OUT)


def f1165b():
    f = Fig("土反其宅，水归其壑", "lj1165b-si-gui")
    for i, lab in enumerate(("土反其宅", "水归其壑", "昆虫毋作", "草木归其泽")):
        y = 128 + i * 58
        f.rect(140, y, 220, 42, stroke=INK, lw=1.0)
        f.t(250, y + 27, lab, 10, INK)
    f.rect(430, 170, 160, 90, stroke=OCH, lw=1.2)
    f.t(510, 208, "同处", 11, OCH)
    f.t(510, 234, "一祭", 9, OCH)
    for i in range(4):
        f.arr(368, 149 + i * 58, 424, 214, BR, 0.8)
    f.t(380, 360, "有知者不假辞，无知者特有辞", 10, LG)
    f.concl("三句求归位，一句求止害")
    f.save(OUT)


def f1166b():
    f = Fig("皮弁素服：为岁暮送终", "lj1166b-song-zhong")
    for i, (y, w, lab, note) in enumerate(((150, 400, "素服", "送终"), (210, 320, "葛带榛杖", "丧杀"), (270, 220, "黄衣黄冠", "息田夫"))):
        f.rect(160, y, w, 24, stroke=INK if i < 2 else BR, lw=1.0)
        f.t(170, y + 17, lab, 9, INK if i < 2 else BR, 'start')
        f.t(160 + w + 14, y + 17, note, 9, LG, 'start')
    f.line(120, 330, 660, 330, color=LG, lw=0.9)
    f.t(380, 318, "祭是吉礼，却穿丧服：哀为将尽的一年", 10, BR)
    f.concl("丧也有刻度：素服、葛带、榛杖")
    f.save(OUT)


def f1167b():
    f = Fig("野夫黄冠，黄冠草服也", "lj1167b-cao-fu")
    cols = ["#F1E7D6", "#E7D7BC", "#D9C39F"]
    for i, (c, lab) in enumerate(zip(cols, ("白布之冠", "齐则缁之", "黄冠草服"))):
        f.rect(140, 150 + i * 64, 120, 44, stroke=BR, fill=c, lw=1.0)
        f.t(300, 178 + i * 64, lab, 10, INK, 'start')
    f.t(380, 360, "季秋草木黄落，故服象其时物之色", 10, LG)
    f.concl("礼让人把季节穿在身上")
    f.save(OUT)


def f1168b():
    f = Fig("大罗氏：致鹿与女", "lj1168b-jie-shu")
    f.rect(140, 150, 120, 60, stroke=INK, lw=1.1)
    f.t(200, 176, "鹿", 11, INK)
    f.t(200, 198, "田猎所得", 9, LG)
    f.rect(140, 250, 120, 60, stroke=BR, lw=1.1)
    f.t(200, 276, "女", 11, BR)
    f.t(200, 298, "亡国之女", 9, BR)
    f.arr(268, 240, 400, 240, BR, 1.0)
    f.rect(420, 190, 190, 100, stroke=OCH, lw=1.3)
    f.t(515, 224, "好田、好女", 10, OCH)
    f.t(515, 250, "亡其国", 10, OCH)
    f.t(380, 340, "蜡本欢庆，末尾却接一句亡国", 10, BR)
    f.concl("用实物说重话")
    f.save(OUT)


def f1169b():
    f = Fig("八蜡以记四方", "lj1169b-jin-cai")
    f.rect(120, 140, 240, 130, stroke=INK, lw=1.0)
    f.t(240, 176, "年不顺成", 10, INK)
    f.t(240, 206, "八蜡不通", 11, BR)
    f.t(240, 236, "以谨民财", 9, LG)
    f.rect(420, 140, 240, 130, stroke=BR, lw=1.0)
    f.t(540, 176, "顺成之方", 10, BR)
    f.t(540, 206, "其蜡乃通", 11, BR)
    f.t(540, 236, "以移民（羡）", 9, LG)
    f.line(120, 320, 660, 320, color=LG, lw=0.9)
    f.t(380, 306, "既蜡而收，民息已；君子不兴农功", 10, BR)
    f.t(380, 360, "一场祭的有无，就是一份年报", 10, LG)
    f.concl("礼知道自己不是第一位的")
    f.save(OUT)


def f1170b():
    f = Fig("可陈，而不可好", "lj1170b-bu-ke")
    pairs = [("酒醴", "玄酒明水"), ("黼黻", "疏布"), ("莞簟", "蒲越藁鞂"), ("丹漆雕几", "素车"), ("醯醢", "煎盐")]
    f.line(300, 120, 300, 390, color=LG, lw=1.0)
    f.t(230, 110, "美者（可陈）", 9, LG)
    f.t(430, 110, "所尚（不可好）", 9, LG)
    for i, (a, b) in enumerate(pairs):
        y = 154 + i * 46
        f.t(280, y, a, 10, LG, 'end')
        f.t(340, y, b, 10, INK, 'start')
    f.t(380, 400, "贵其质而已矣", 11, OCH)
    f.concl("允许看见，不允许占有")
    f.save(OUT)


def f1171b():
    f = Fig("冠义：数可陈，义难知", "lj1171b-shu-yi")
    f.t(250, 120, "数", 12, INK)
    for i in range(12):
        f.dot(160 + i * 16, 150, 2.8, LG)
    f.rect(140, 180, 220, 160, stroke=LG, lw=1.0)
    f.t(250, 216, "三加、三冠、三醮", 9, LG)
    f.t(250, 240, "笾豆之列", 9, LG)
    f.t(250, 264, "可布陈者", 9, LG)
    f.rect(430, 180, 220, 160, stroke=INK, lw=1.2)
    f.t(540, 216, "义", 12, INK)
    f.t(540, 244, "天下无生而贵者", 10, BR)
    f.t(540, 272, "知其义而敬守之", 9, LG)
    f.arr(370, 260, 424, 260, BR, 1.0)
    f.t(380, 380, "失其义而陈其数，是祝史之事", 10, LG)
    f.concl("数可陈列，义难以知晓")
    f.save(OUT)


def f1172b():
    f = Fig("天地合，而后万物兴", "lj1172b-er-xing")
    f.ring(320, 170, 58, INK, 1.1)
    f.ring(440, 170, 58, BR, 1.1)
    f.t(320, 174, "天", 11, INK)
    f.t(440, 174, "地", 11, BR)
    f.line(320, 228, 380, 264, color=LG, lw=0.8)
    f.line(440, 228, 380, 264, color=LG, lw=0.8)
    f.rect(310, 264, 140, 52, stroke=OCH, lw=1.2)
    f.t(380, 288, "昏礼", 11, OCH)
    f.t(380, 306, "万世之始", 8, OCH)
    f.t(380, 350, "不用乐（幽阴之义）　不贺（人之序）", 10, BR)
    f.t(380, 392, "共牢而食，器用陶匏：尚古之质", 10, LG)
    f.concl("最重的事，最不喧腾")
    f.save(OUT)


for fn in (f1163b, f1164b, f1165b, f1166b, f1167b,
           f1168b, f1169b, f1170b, f1171b, f1172b):
    fn()
print("done 10 fig 140")
