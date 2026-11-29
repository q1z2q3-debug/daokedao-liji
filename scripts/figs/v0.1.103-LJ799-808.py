# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 799b 实长示短
f = Fig("示未成妇　礼把话说小", "lj799b-shi-wei-cheng-fu")
f.rect(90, 150, 520, 26, stroke=BR, lw=1)
f.t(90, 138, "实：已成妇（六样俱全）", size=10, color=BR, anchor='start')
f.rect(90, 236, 300, 26, stroke=OCH, lw=1.3, dash="8 5")
f.t(90, 224, "示：未成妇（撤六样）", size=10, color=OCH, anchor='start')
f.line(90, 292, 610, 292, color=LINE, lw=1.0, dash="5 4")
f.t(90, 314, "不迁祖　不祔皇姑　不杖　不菲　不次　归葬女氏之党", size=10, color=LG, anchor='start')
f.t(610, 236, "服仍齐衰", size=10, color=BR, anchor='end')
f.concl("礼可以把事实说小，是为了让人不敢自专。")
f.save(OUT)

# 800b 轴：恩与服
f = Fig("恩有多长　服有多长", "lj800b-en-you-duo-shao")
f.line(100, 118, 100, 400, color=INK, lw=1.3)
for y, w, name, note, c in [(150, 300, "婿", "齐衰 · 既葬而除", BR),
                           (240, 520, "女", "斩衰 · 三年之恩", OCH)]:
    f.line(100, y, 100 + w, y, color=c, lw=2.0)
    f.t(112, y - 8, name, size=11, color=c, anchor='start')
    f.t(100 + w + 14, y + 4, note, size=10, color=LG, anchor='start')
f.t(100, 320, "许出去多少，就服多少。", size=10, color=BR, anchor='start')
f.t(100, 352, "服期不是日历，是账目。", size=10, color=BR, anchor='start')
f.concl("哀的期限，按恩的多少定。")
f.save(OUT)

# 801b 一为序
f = Fig("尊无二上　一者是序不是数", "lj801b-yi-shi-xu-bu-shi-shu")
for i, nm in enumerate(["尝", "禘", "郊", "社"]):
    x = 150 + i * 120
    f.dot(x, 156, 6)
    f.t(x, 178, nm, size=10, color=LG)
f.arr(120, 156, 512, 156, color=OCH, lw=1.4)
f.t(316, 132, "神虽多，犹一一祭之", size=10, color=OCH)
f.rect(230, 268, 60, 76, stroke=INK, lw=1)
f.t(260, 356, "主", size=9, color=BR)
f.rect(410, 268, 60, 76, stroke=OCH, lw=1.3)
f.t(440, 356, "主", size=9, color=OCH)
f.xmark(350, 306, 8)
f.t(560, 290, "二主则乱序", size=10, color=BR, anchor='start')
f.concl("「一」不是数量，是「一次只对一个」。")
f.save(OUT)

# 802b 多一拜
f = Fig("多一拜　就多一主", "lj802b-duo-yi-bai-duo-yi-zhu")
f.line(80, 320, 660, 320, color=BR, lw=1.2)
for x, nm, hai in [(180, "哀公", 0), (380, "客", 1), (560, "康子", 2)]:
    f.rect(x - 32, 210, 64, 96, stroke=(OCH if hai == 2 else INK), lw=(1.3 if hai == 2 else 1))
    f.t(x, 264, nm, size=11, color=(OCH if hai == 2 else INK))
f.t(180, 348, "为主·拜", size=9, color=BR)
f.t(560, 348, "亦拜稽颡", size=9, color=OCH)
f.line(180, 306, 180, 320, color=BR, lw=1.2)
f.line(560, 306, 560, 320, color=OCH, lw=1.4)
f.line(560, 320, 560, 336, color=OCH, lw=1.0)
f.t(480, 190, "两人一拜，就是两家", size=10, color=BR)
f.t(90, 388, "有司弗辩：失礼成例，多因执事者噤声。", size=10, color=LG, anchor='start')
f.concl("一家里，只能有一个人代表这家人哭。")
f.save(OUT)

# 803b 七庙一枚
f = Fig("一枚随行　七庙无虚", "lj803b-yi-mei-yu-qi-mei")
for i in range(7):
    x = 90 + i * 82
    if i == 0:
        f.rect(x, 176, 60, 84, stroke=OCH, lw=1.4)
        f.t(x + 30, 226, "迁主", size=10, color=OCH)
        f.t(x + 30, 286, "随行", size=9, color=LG)
    else:
        f.rect(x, 176, 60, 84, stroke=LG, lw=0.9, dash="5 4")
        f.t(x + 30, 226, "主", size=10, color=LG)
        f.t(x + 30, 286, "不虚", size=9, color=LG)
f.t(90, 158, "七庙：一枚随行，六枚守庙", size=10, color=BR, anchor='start')
f.rect(90, 328, 200, 24, stroke=BR, lw=1)
f.t(100, 344, "齐车（金路，降玉路一等）", size=9, color=BR, anchor='start')
f.concl("带一枚是「有所尊」，带七枚是「无所守」。")
f.save(OUT)

# 804b 凶聚吉散
f = Fig("凶则聚　吉则散", "lj804b-xiong-ju-ji-san")
f.rect(310, 170, 140, 96, stroke=INK, lw=1.2)
f.t(380, 224, "祖庙", size=12)
for i, y in enumerate([130, 186, 242, 298]):
    f.rect(120, y, 64, 26, stroke=BR, lw=0.9)
    f.t(152, y + 18, "主", size=9, color=BR)
    f.rect(576, y, 64, 26, stroke=BR, lw=0.9)
    f.t(608, y + 18, "主", size=9, color=BR)
f.arr(196, 200, 302, 200, color=INK, lw=1.2)
f.arr(566, 256, 460, 256, color=OCH, lw=1.3)
f.t(380, 140, "崩薨：聚", size=10, color=BR)
f.t(380, 300, "卒哭：各反其庙", size=10, color=OCH)
f.t(380, 380, "聚是「这国还在」，散是「秩序还位」。", size=10, color=BR)
f.concl("先合，后分：礼的顺序都是先紧后松。")
f.save(OUT)

# 805b 四物成命
f = Fig("无迁主　则带「命」", "lj805b-wu-zhu-dai-ming")
for i, nm in enumerate(["币", "帛", "皮", "圭"]):
    x = 120 + i * 72
    f.rect(x, 210, 52, 52, stroke=BR, lw=1)
    f.t(x + 26, 244, nm, size=11)
f.arr(408, 236, 520, 236, color=OCH, lw=1.4)
f.t(464, 222, "奉以出", size=9, color=OCH)
f.rect(528, 196, 96, 60, stroke=OCH, lw=1.4)
f.t(576, 234, "主命", size=12, color=OCH)
f.t(370, 160, "告于祖祢，然后奉之而出", size=10, color=BR)
f.t(370, 320, "载于齐车，每舍奠焉，而后就舍。", size=10, color=BR)
f.concl("没有神主，就带祖上答应你出门的凭据。")
f.save(OUT)

# 806b 告奠藏三级
f = Fig("告　奠　藏：三步才算收好", "lj806b-san-bu-shou-shu")
steps = [(90, "告", "陈于祖祢主前"), (250, "奠", "脯醢礼神"), (410, "藏", "两阶之间")]
for i, (x, nm, note) in enumerate(steps):
    h = 40 + i * 34
    f.rect(x, 330 - h, 130, h, stroke=BR, lw=1)
    f.t(x + 65, 330 - h / 2 + 4, nm, size=13)
    f.t(x + 65, 330 - h + 24, note, size=9, color=LG)
f.arr(226, 300, 244, 300, color=BR, lw=1.0)
f.arr(386, 300, 404, 300, color=BR, lw=1.0)
f.t(600, 300, "反必告", size=10, color=BR, anchor='start')
f.t(600, 326, "乃出", size=10, color=BR, anchor='start')
f.concl("一件事没有「做完」，只有「收好」。")
f.save(OUT)

# 807b 有恩无服
f = Fig("有恩而无服　职务不是亲", "lj807b-you-en-wu-fu")
f.rect(150, 120, 70, 80, stroke=BR, lw=1)
f.t(185, 158, "慈母", size=11)
f.t(185, 180, "君命所使", size=9, color=LG)
f.rect(150, 250, 70, 80, stroke=BR, lw=1)
f.t(185, 288, "生母", size=11)
f.t(185, 310, "生", size=9, color=LG)
f.line(240, 160, 600, 160, color=LINE, lw=1.0, dash="5 5")
f.gap(400, 160, 440, 160, half=10)
f.t(500, 148, "无服", size=10, color=OCH)
f.line(240, 290, 600, 290, color=BR, lw=2.0)
f.t(500, 278, "如母三年", size=10, color=BR)
f.t(370, 372, "恩情一本账，名分一本账。", size=10, color=BR)
f.concl("养你长大的人死了，你不为她穿孝——这不是无情。")
f.save(OUT)

# 808b 情成例
f = Fig("一时之情　成后世之例", "lj808b-yi-shi-zhi-qing-cheng-li")
f.rect(90, 216, 560, 24, stroke=BR, lw=1)
f.t(96, 204, "古礼：慈母无服", size=10, color=BR, anchor='start')
f.rect(120, 190, 22, 76, stroke=OCH, lw=1.4)
f.t(131, 178, "弗忍", size=9, color=OCH)
f.arr(160, 228, 620, 228, color=BR, lw=1.0)
f.t(390, 252, "书之，以遗后世", size=10, color=BR)
f.t(90, 320, "破口一旦被记下，就成了惯例。", size=10, color=BR, anchor='start')
f.t(650, 372, "丧慈母自鲁昭公始", size=10, color=OCH, anchor='end')
f.concl("记录比权力，更能守住规矩。")
f.save(OUT)
