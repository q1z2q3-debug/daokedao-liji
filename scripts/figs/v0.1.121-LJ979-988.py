# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 979b 时乱人英
f = Fig("时愈乱　人愈显", "lj979b-yi-li-cheng-zhi")
f.line(120, 160, 640, 160, color=OCH, lw=3.0)
f.t(380, 144, "时：谋作兵起", size=9, color=OCH)
f.line(120, 250, 640, 250, color=BR, lw=1.2)
f.t(380, 234, "人：以礼义成治", size=9, color=BR)
for i in range(5):
    f.dot(200 + i * 90, 250, 3.2, BR)
f.t(380, 290, "六君子位于是世，而不随世以坏", size=9, color=LG)
f.t(380, 320, "选者，够得上，非被挑中", size=9, color=LG)
f.concl("世道越坏，越能看出谁在撑。")
f.save(OUT)

# 980b 五事五德
f = Fig("五事　五德", "lj980b-wu-de")
rows = (("著其义", "明", "义"), ("考其信", "成", "信"), ("著有过", "明", "知"),
        ("刑仁", "则", "仁"), ("讲让", "说", "礼"))
for i, (a, b, c) in enumerate(rows):
    y = 120 + i * 52
    f.t(150, y + 16, a, size=9, anchor='start')
    f.t(300, y + 16, b, size=9, color=(BR if i in (0, 1) else LG), anchor='start')
    f.t(420, y + 16, c, size=10, color=INK, anchor='start')
    f.line(140, y + 30, 620, y + 30, color=LINE, lw=0.8)
f.t(380, 396, "上做得成常法，下才有所依", size=9, color=OCH)
f.concl("德行若不能落成事，就只是好听的词。")
f.save(OUT)

# 981b 小安
f = Fig("康者　安而已", "lj981b-xiao-kang")
f.rect(160, 140, 180, 200, stroke=BR, lw=1.2)
f.t(250, 172, "小康", size=12, color=BR)
f.line(160, 210, 340, 210, color=LINE, lw=0.9)
f.t(250, 244, "安：不去位", size=10)
f.t(250, 274, "不殃于众", size=10)
f.t(250, 318, "但比大道为劣", size=8, color=LG)
f.rect(400, 140, 220, 200, stroke=INK, lw=1.0, dash="6 4")
f.t(510, 172, "大道", size=12)
f.t(510, 244, "不用防", size=10, color=LG)
f.t(510, 274, "不见城郭", size=10, color=LG)
f.t(510, 318, "礼亦不必多", size=8, color=LG)
f.t(380, 396, "衡量一个时代，看它需要多少防线", size=9, color=BR)
f.concl("安不是盛。")
f.save(OUT)

# 982b 上下夹
f = Fig("上承天　下治情", "lj982b-cheng-tian-zhi-qing")
f.line(120, 140, 640, 140, color=LINE, lw=1.0)
f.t(380, 128, "天之道", size=9, color=LG)
f.rect(300, 210, 160, 56, stroke=BR, lw=1.2)
f.t(380, 246, "礼", size=14, color=BR)
f.line(120, 330, 640, 330, color=INK, lw=1.2)
f.t(380, 354, "人之情", size=9, color=LG)
f.arr(380, 148, 380, 202, color=BR, lw=1.0)
f.arr(380, 274, 380, 322, color=BR, lw=1.0)
f.t(430, 180, "承", size=9, color=BR, anchor='start')
f.t(430, 306, "治（节之）", size=9, color=BR, anchor='start')
f.concl("不讲人情的礼是空的，不讲节度的情是乱的。")
f.save(OUT)

# 983b 人鼠一线
f = Fig("体同　礼异", "lj983b-ru-shu")
f.line(380, 110, 380, 340, color=LINE, lw=0.9, dash="6 4")
f.rect(150, 160, 170, 60, stroke=OCH, lw=1.0)
f.t(235, 196, "鼠：有体", size=10, color=OCH)
f.rect(460, 160, 170, 60, stroke=INK, lw=1.0)
f.t(545, 196, "人：有体", size=10)
f.t(235, 246, "无礼而贱", size=9, color=LG)
f.t(545, 246, "有礼则贵", size=9, color=BR)
f.t(235, 280, "害止于己", size=8, color=LG)
f.t(545, 280, "害及于人", size=8, color=OCH)
f.t(380, 330, "贵贱不由财势，由礼", size=9, color=OCH)
f.concl("人的贵，是自己行礼行出来的。")
f.save(OUT)

# 984b 三本
f = Fig("本　效　列", "lj984b-san-ben")
f.rect(310, 250, 140, 50, stroke=BR, lw=1.2)
f.t(380, 282, "礼", size=12, color=BR)
for i, (nm, sub) in enumerate((("天", "本·则其明"), ("地", "效·因其利"), ("鬼神", "列·法其序"))):
    x = 170 + i * 210
    f.t(x, 130, nm, size=10, color=(INK if i == 0 else LG))
    f.t(x, 152, sub, size=8, color=LG)
    f.arr(x, 164, 380 + (i - 1) * 30, 244, color=LINE, lw=0.9)
f.t(380, 330, "既法之，又祀之：取于彼，报于彼", size=9, color=OCH)
f.concl("用字的分寸，就是思想的精度。")
f.save(OUT)

# 985b 示与令
f = Fig("示　与　令", "lj985b-shi-er-zheng")
f.t(250, 130, "示", size=13, color=BR)
f.t(530, 130, "令", size=13, color=LG)
for i in range(3):
    x = 200 + i * 50
    f.ring(x, 182, 8, INK, 1.1)
    f.line(x, 190, x, 232, color=INK, lw=1.0)
    f.line(x, 232, x - 9, 262, color=INK, lw=1.0)
    f.line(x, 232, x + 9, 262, color=INK, lw=1.0)
    f.line(x, 198, x - 14, 216, color=INK, lw=0.9)
    f.line(x, 198, x + 14, 214, color=INK, lw=0.9)
f.t(250, 330, "看得见，学得会", size=9, color=BR)
for i in range(3):
    f.rect(470 + i * 50 - 12, 190, 24, 90, LINE, lw=1.0)
f.t(530, 330, "畏而已，不必从", size=9, color=LG)
f.line(400, 130, 400, 320, color=LINE, lw=0.9, dash="6 4")
f.t(380, 122, "圣人以礼示之，非以令驱之", size=9, color=LG)
f.concl("示范胜过命令。")
f.save(OUT)

# 986b 夏时
f = Fig("四时之书", "lj986b-xia-shi")
f.ring(380, 250, 86, INK, 1.2)
for i, nm in enumerate(("春", "夏", "秋", "冬")):
    import math
    a = -90 + i * 90
    x = 380 + 86 * math.cos(a * 3.14159 / 180)
    y = 250 + 86 * math.sin(a * 3.14159 / 180)
    f.t(x, y + 4, nm, size=10, color=(BR if i == 0 else INK))
f.dot(380, 250, 4, BR)
f.t(380, 366, "其书存者有《夏小正》", size=9, color=LG)
f.t(380, 396, "行不成，书得着", size=9, color=BR)
f.concl("保存文献，是礼最后的防线。")
f.save(OUT)

# 987b 坤乾
f = Fig("先坤　后乾", "lj987b-kun-qian")
f.rect(190, 150, 120, 120, stroke=OCH, lw=1.2)
f.t(250, 220, "坤", size=18, color=OCH)
f.t(250, 296, "首", size=9, color=OCH)
f.rect(450, 150, 120, 120, stroke=INK, lw=1.2)
f.t(510, 220, "乾", size=18, color=INK)
f.t(510, 296, "次", size=9, color=LG)
f.t(380, 220, "≠", size=14, color=LINE)
f.t(380, 330, "殷易首坤，周易首乾", size=9, color=LG)
f.concl("一个词的次序，藏着一种世界观的次序。")
f.save(OUT)

# 988b 观运
f = Fig("损益之运", "lj988b-guan-yun")
f.path("M130 300 Q250 200 340 260 Q430 320 520 200 Q580 150 640 180", stroke=BR, lw=1.4)
for x, y, nm in ((250, 232, "损"), (430, 296, "益"), (560, 168, "损")):
    f.dot(x, y, 4, OCH)
    f.t(x, y - 14, nm, size=9, color=OCH)
f.t(380, 334, "一损一益，礼所以运", size=9, color=BR)
f.t(380, 360, "《坤乾》言义，《夏时》言等", size=9, color=LG)
f.concl("制度的变动，很少是全盘换，多是此消彼长。")
f.save(OUT)

print("done")
