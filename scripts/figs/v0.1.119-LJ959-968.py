# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 959b 德之三备
f = Fig("德之三备", "lj959b-de-zhi-bei")
for i, (nm, sub) in enumerate((("虑", "以大"), ("爱", "以敬"), ("行", "以礼"))):
    x = 120 + i * 175
    f.rect(x, 140, 140, 110, stroke=(OCH if i == 1 else INK), lw=1.1)
    f.t(x + 70, 172, nm, size=12, color=(OCH if i == 1 else INK))
    f.t(x + 70, 200, sub, size=9, color=LG)
    f.t(x + 70, 228, ("格局", "心气", "规矩")[i], size=9, color=BR)
f.line(120, 276, 640, 276, color=LINE, lw=0.9)
f.t(380, 302, "缺一样，一件体面事就办不成", size=9, color=OCH)
f.concl("德藏在流程里，不在宣言里。")
f.save(OUT)

# 960b 慎终如慎始
f = Fig("两端加重", "lj960b-shen-zhong-shen-shi")
f.line(120, 200, 640, 200, color=INK, lw=1.0)
f.line(120, 200, 200, 200, color=BR, lw=3.2)
f.line(560, 200, 640, 200, color=BR, lw=3.2)
f.t(140, 180, "始·虑以大", size=9, color=BR)
f.t(600, 180, "终·终以仁", size=9, color=BR)
f.t(380, 180, "中段", size=9, color=LG)
f.t(380, 240, "中段最易松，故始末加意", size=9, color=OCH)
f.t(380, 280, "过程一一露见，人才服", size=9, color=LG)
f.concl("起手低了，补不上来；收尾收好，才长出去。")
f.save(OUT)

# 961b 学为礼义之府
f = Fig("府者　存而常取", "lj961b-xue-wei-li-yi-zhi-fu")
f.rect(120, 120, 220, 200, stroke=INK, lw=1.2)
f.t(230, 146, "学", size=12)
for i in range(3):
    f.line(140, 174 + i * 44, 320, 174 + i * 44, color=LINE, lw=0.9)
    f.rect(150, 182 + i * 44, 40, 20, stroke=BR, lw=0.8)
    f.rect(210, 182 + i * 44, 40, 20, stroke=LINE, lw=0.8)
f.t(230, 306, "礼义之府：要用时来取", size=8, color=LG)
f.arr(348, 200, 430, 200, color=BR, lw=1.2)
f.rect(440, 170, 150, 60, stroke=BR, lw=1.1)
f.t(515, 206, "一场礼", size=10, color=BR)
f.t(515, 250, "典＝常：取而不绝", size=9, color=OCH)
f.concl("人不是天生会行礼，行礼的东西得有个地方存着。")
f.save(OUT)

# 962b 日日一句
f = Fig("以日计孝", "lj962b-ri-ri-wen-yi-ju")
for i in range(5):
    f.line(130 + i * 130, 200, 130 + i * 130, 240, color=LINE, lw=0.9)
    f.dot(130 + i * 130, 250, 4, BR)
    f.t(130 + i * 130, 278, ("朝", "夕", "朝", "夕", "朝")[i], size=8, color=LG)
f.line(110, 160, 650, 160, color=INK, lw=1.2)
f.t(380, 140, "日复一日，只问一句", size=10)
f.t(380, 314, "规模：二次／日　计量：今日", size=9, color=OCH)
f.concl("孝是可以计次的。")
f.save(OUT)

# 963b 喜在色
f = Fig("喜在色　不在笑", "lj963b-xi-zai-se")
f.ring(240, 190, 56, INK, 1.2)
f.line(210, 200, 270, 200, color=LINE, lw=1.0)
f.t(240, 240, "松", size=11, color=BR)
f.rect(400, 110, 200, 50, stroke=OCH, lw=1.0, dash="6 4")
f.t(500, 140, "色：神气", size=10, color=OCH)
f.rect(400, 210, 200, 50, stroke=LINE, lw=1.0)
f.t(500, 240, "笑：动作", size=10, color=LG)
f.t(380, 300, "真在来不及掩饰的那一下", size=9, color=BR)
f.concl("最深的喜，常常不动声色，只是松了。")
f.save(OUT)

# 964b 忧分两层
f = Fig("忧分两层", "lj964b-you-fen-liang-ceng")
f.rect(130, 130, 200, 66, stroke=LINE, lw=1.0)
f.t(230, 156, "色：神气暗", size=10, color=LG)
f.rect(130, 216, 200, 66, stroke=OCH, lw=1.1)
f.t(230, 242, "容：面不复充实", size=10, color=OCH)
f.arr(230, 200, 230, 212, color=BR, lw=1.0)
f.t(420, 160, "浅忧（此记）", size=10, color=BR, anchor='start')
f.t(420, 186, "止于色与容", size=9, color=LG, anchor='start')
f.t(420, 240, "深忧（文王）", size=10, color=OCH, anchor='start')
f.t(420, 266, "行不能正履", size=9, color=LG, anchor='start')
f.t(380, 320, "礼给常人留了分寸，也给圣人留了位置", size=9, color=BR)
f.concl("忧先从神气走，再走到脸上。")
f.save(OUT)

# 965b 上下同复
f = Fig("上复　下亦复", "lj965b-shang-xia-tong-fu")
f.line(120, 170, 640, 170, color=BR, lw=2.0)
f.t(130, 154, "君", size=10, color=BR, anchor='start')
f.dot(600, 170, 5, BR)
f.t(600, 194, "复初", size=8, color=BR)
f.line(120, 240, 640, 240, color=INK, lw=2.0)
f.t(130, 224, "世子", size=10, color=INK, anchor='start')
f.dot(640 - 10, 240, 5, OCH)
f.t(600, 264, "然后亦复", size=8, color=OCH)
f.arr(600, 180, 620, 230, color=LINE, lw=0.9)
f.t(380, 200, "「然后」：等到那时", size=9, color=OCH)
f.t(380, 292, "复常落到衣食起居，不只心情", size=9, color=LG)
f.concl("「亦」这个字，是孝的语法。")
f.save(OUT)

# 966b 视问命三步
f = Fig("视—问—命—退", "lj966b-shi-zhi-san-bu")
for i, (nm, sub) in enumerate((("视", "寒暖"), ("问", "所膳"), ("命", "膳宰"))):
    x = 140 + i * 160
    f.rect(x, 150, 110, 100, stroke=(BR if i == 0 else INK), lw=1.0)
    f.t(x + 55, 180, nm, size=12, color=(BR if i == 0 else INK))
    f.t(x + 55, 210, sub, size=9, color=LG)
    if i < 2:
        f.arr(x + 114, 200, x + 152, 200, color=LINE, lw=0.9)
f.rect(600, 150, 80, 100, stroke=LINE, lw=1.0, dash="6 4")
f.t(640, 200, "退", size=11, color=LG)
f.t(380, 296, "三步闭环，日日晚间重演", size=9, color=OCH)
f.t(120, 330, "看・问・吩咐：眼、口、手", size=9, color=BR, anchor='start')
f.concl("能重复的才是真的。")
f.save(OUT)

# 967b 三必不假手
f = Fig("三必不假手", "lj967b-san-bi")
for i, (nm, sub) in enumerate((("自齐", "亲犹自也"), ("敬视", "膳宰之馔"), ("亲尝", "试毒味"))):
    x = 120 + i * 175
    f.rect(x, 150, 140, 100, stroke=(BR if i == 2 else INK), lw=1.0)
    f.t(x + 70, 180, nm, size=11, color=(BR if i == 2 else INK))
    f.t(x + 70, 210, sub, size=8, color=LG)
    f.t(x + 70, 236, "必", size=8, color=OCH)
f.t(380, 290, "「必」＝不可交给别人", size=9, color=OCH)
f.t(120, 330, "一个「亲」字，差在「自己做」与「替人做」", size=9, color=BR, anchor='start')
f.concl("有些爱，是用身体作担保的。")
f.save(OUT)

# 968b 一碗饭收全篇
f = Fig("起于问安　收于同食", "lj968b-yi-wan-fan-shou-pian")
f.path("M150 300 Q380 120 620 300", stroke=LINE, lw=1.2)
f.dot(150, 300, 5, BR)
f.t(150, 322, "篇首：朝于王季日三", size=8, color=BR)
f.dot(620, 300, 5, OCH)
f.t(600, 322, "篇末：世子亦不能饱", size=8, color=OCH)
f.t(380, 240, "一篇礼制、刑罚、养老、视学", size=9, color=LG)
f.t(380, 264, "最后落回一碗饭", size=9, color=BR)
f.concl("最高明的礼书，收在一件最平常的事上。")
f.save(OUT)

print("done")
