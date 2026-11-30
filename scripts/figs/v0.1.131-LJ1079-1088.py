# -*- coding: utf-8 -*-
# v0.1.131 LJ1079–LJ1088 图二·义理图
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1079b():
    f = Fig("一麹两酒", "lj1079b-yi-qu-liang-jiu")
    f.t(380, 104, "曲一也，器与米异", size=10, color=BR)
    f.rect(96, 172, 76, 52, stroke=OCH, lw=1.2)
    f.t(134, 204, "糵", size=12, color=OCH)
    f.arr(180, 192, 460, 152, color=LG, lw=0.9)
    f.arr(180, 208, 610, 236, color=LG, lw=0.9)
    f.path("M452 126 L562 126 L548 214 L466 214 Z", stroke=BR, fill=P, lw=1.1)
    f.t(507, 164, "精米嘉器", size=9, color=LG)
    f.t(507, 240, "醇：君子以厚", size=10)
    f.path("M604 214 L674 214 L664 282 L614 282 Z", stroke=LG, fill=P, lw=1.0)
    f.t(639, 246, "粗米", size=8, color=LG)
    f.t(639, 308, "醨：小人以薄", size=10, color=LG)
    f.t(380, 330, "礼自是一，行之自有厚薄", size=10, color=BR)
    f.concl("同一份礼，酿出的酒不一样厚")
    return f

def f1080b():
    f = Fig("去瑕养菁", "lj1080b-qu-xia-yang-jing")
    f.line(380, 100, 380, 400, color=BR, lw=1.0, dash=[5, 5])
    f.t(230, 112, "去瑕秽", size=11, anchor="middle")
    f.t(530, 112, "养菁华", size=11, anchor="middle")
    for i in range(3):
        f.xmark(180 + i * 50, 190 + (i % 2) * 44, s=6)
    f.t(230, 290, "剪掉病叶", size=9, color=LG)
    for i, h in enumerate((60, 92, 124)):
        f.line(500 + i * 42, 264, 500 + i * 42, 264 - h, color=INK, lw=1.2)
        f.dot(500 + i * 42, 264 - h, r=3.0)
    f.line(490, 264, 600, 264, color=BR, lw=1.0)
    f.t(530, 290, "留苗养实", size=9, color=LG)
    f.t(380, 340, "治是修剪，不是砍伐", size=10, color=BR)
    f.concl("治人情的前提，是承认人性里有可养的东西")
    return f

def f1081b():
    f = Fig("圣王之田五事", "lj1081b-sheng-wang-zhi-tian")
    xs = [80, 202, 324, 446, 568]
    steps = [("耕", "礼", "和刚柔"), ("种", "义", "树善道"), ("耨", "学", "存是去非"),
             ("聚", "仁", "合所盛"), ("安", "乐", "使坚固")]
    for i, x in enumerate(xs):
        f.rect(x, 150, 100, 106)
        f.t(x + 50, 178, steps[i][0], size=15)
        f.t(x + 50, 208, steps[i][1], size=10, color=OCH)
        f.t(x + 50, 236, steps[i][2], size=8, color=LG)
        if i < 4:
            f.arr(x + 100, 202, xs[i + 1], 202, color=LG, lw=0.8)
    f.line(80, 290, 668, 290, color=LINE, lw=1.0, dash=[6, 5])
    f.t(374, 314, "田地一岁：少一道工序，收成就没有", size=9, color=BR)
    f.concl("治人情如种田：一步省不得，次序不能倒")
    return f

def f1082b():
    f = Fig("表里", "lj1082b-biao-li")
    f.t(240, 124, "礼据其心", size=11)
    f.rect(180, 150, 120, 120)
    f.t(240, 198, "礼", size=17)
    f.t(240, 228, "统之于心", size=9, color=LG)
    f.t(520, 124, "义据其事", size=11)
    f.rect(460, 150, 120, 120)
    f.t(520, 198, "义", size=17)
    f.t(520, 228, "各得其宜", size=9, color=LG)
    f.ring(380, 210, 22, OCH, 1.3)
    f.t(380, 214, "协", size=14, color=OCH)
    f.arr(300, 210, 356, 210, color=OCH, lw=0.9)
    f.arr(404, 210, 460, 210, color=OCH, lw=0.9)
    f.t(380, 330, "表里之异，意不相违", size=10, color=BR)
    f.concl("义是花，礼是果：花不结果，等于没开")
    return f

def f1083b():
    f = Fig("以义起礼", "lj1083b-yi-qi")
    f.t(380, 104, "先王旧礼之目", size=10, color=BR)
    for i in range(4):
        f.rect(96 + i * 116, 124, 100, 34)
        f.t(146 + i * 116, 146, "有", size=9, color=LG)
    f.rect(578, 124, 84, 34, stroke=OCH, lw=1.0, dash=[4, 3])
    f.t(620, 146, "无", size=9, color=OCH)
    f.arr(620, 164, 620, 210, color=OCH, lw=1.0)
    f.rect(520, 210, 200, 46, stroke=OCH, lw=1.2)
    f.t(620, 239, "以义起之", size=11, color=OCH)
    f.line(120, 290, 740, 290, color=LINE, lw=1.0, dash=[6, 5])
    f.t(380, 314, "无其制处，临时以义断之：量事制宜", size=9, color=BR)
    f.t(380, 340, "例：除丧后越人来吊，练冠垂涕洟待于庙", size=9, color=LG)
    f.concl("新礼看起来是新的，其实是量出来的")
    return f

def f1084b():
    f = Fig("义裁两端", "lj1084b-yi-zhi-liang-duan")
    f.rect(94, 150, 572, 36, stroke=BR, lw=1.0)
    f.line(300, 144, 300, 192, color=P, lw=6)
    f.line(460, 144, 460, 192, color=P, lw=6)
    f.t(200, 174, "才", size=12)
    f.t(380, 174, "义", size=12, color=OCH)
    f.t(550, 174, "仁", size=12)
    f.t(200, 210, "艺之分", size=9, color=LG)
    f.t(380, 210, "裁断合宜", size=9, color=LG)
    f.t(550, 210, "节", size=9, color=LG)
    f.line(120, 240, 640, 240, color=LINE, lw=0.9, dash=[6, 5])
    f.t(380, 266, "才过量则滥，爱过量则溺", size=10)
    f.t(380, 300, "若无义裁断，则过失", size=9, color=BR)
    f.t(380, 326, "得之者强：为众所畏服", size=9, color=LG)
    f.concl("义不只裁恶，它还裁善：给好东西加刻度")
    return f

def f1085b():
    f = Fig("强与尊", "lj1085b-qiang-yu-zun")
    f.t(230, 116, "得义者", size=10, color=LG)
    f.t(530, 116, "得仁者", size=10, color=LG)
    f.rect(160, 136, 140, 150, stroke=INK, lw=1.2)
    f.t(230, 186, "强", size=22)
    f.t(230, 224, "断割", size=9, color=LG)
    f.t(230, 252, "众所畏服", size=9)
    f.rect(460, 136, 140, 150, stroke=OCH, lw=1.4)
    f.t(530, 186, "尊", size=22, color=OCH)
    f.t(530, 224, "恩施", size=9, color=LG)
    f.t(530, 252, "众所敬仰", size=9)
    f.t(380, 320, "义主断割，仁主施生", size=9, color=BR)
    f.concl("义让人不敢犯，仁让人不忍犯")
    return f

def f1086b():
    f = Fig("六喻断链", "lj1086b-lian-duan")
    xs = [62, 164, 266, 368, 470, 572]
    ws = ["无耜", "弗种", "弗耨", "弗获", "弗食", "弗肥"]
    for i, x in enumerate(xs):
        f.rect(x, 140, 88, 40, stroke=OCH if i == 5 else INK, lw=1.0, dash=[5, 4] if i == 5 else None)
        f.t(x + 44, 166, ws[i], size=10, color=OCH if i == 5 else INK)
    f.gap(660, 160, 700, 160, half=8)
    f.line(660, 160, 700, 160, color=BR, lw=1.0)
    f.t(380, 210, "耕→种→耨→获→食→肥", size=10, color=BR)
    f.t(380, 244, "弗者，不之深也（郑引何休）", size=9, color=LG)
    f.t(380, 286, "做尽前五，人不见厚", size=10)
    f.t(380, 320, "功不见也", size=9, color=OCH)
    f.concl("程序全对，人没长：这是最典型的空转")
    return f

def f1087b():
    f = Fig("德车乐御", "lj1087b-de-che-yue-yu")
    f.ring(250, 250, 30, BR, 1.2)
    f.ring(430, 250, 30, BR, 1.2)
    f.rect(258, 190, 164, 30, stroke=INK, lw=1.1)
    f.line(250, 250, 258, 220, color=BR, lw=1.0)
    f.line(430, 250, 422, 220, color=BR, lw=1.0)
    f.t(340, 210, "德", size=12, color=OCH)
    f.line(340, 190, 340, 152, color=BR, lw=1.0)
    f.t(340, 140, "乐", size=10, color=OCH)
    f.t(340, 300, "车：所载　御：所行", size=9, color=LG)
    f.t(340, 330, "孝悌以自载，要道以行之", size=9, color=BR)
    f.concl("天子不自己走路，靠这两样带着天下走")
    return f

def f1088b():
    f = Fig("常之两义", "lj1088b-chang-zhi-liang-yi")
    f.rect(90, 116, 250, 240, stroke=INK, lw=1.2)
    f.t(215, 148, "皆有礼", size=12)
    for i in range(3):
        f.line(126, 186 + i * 34, 304, 186 + i * 34, color=LINE, lw=0.9)
    f.t(215, 330, "可依", size=9, color=LG)
    f.rect(420, 116, 250, 240, stroke=OCH, lw=1.3)
    f.t(545, 148, "用无匮乏", size=12, color=OCH)
    for i in range(4):
        f.rect(444, 176 + i * 34, 202, 22, stroke=LG, lw=0.8)
    f.t(545, 330, "不缺", size=9, color=LG)
    f.t(380, 380, "缺一样，就不叫常", size=9, color=BR)
    f.concl("大顺的落点不是祥瑞，是日常不缺礼、不缺用")
    return f

for fn in (f1079b, f1080b, f1081b, f1082b, f1083b, f1084b, f1085b, f1086b, f1087b, f1088b):
    fn().save(OUT)
print("ok")
