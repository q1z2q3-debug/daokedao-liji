# -*- coding: utf-8 -*-
"""v0.1.330 乡饮酒义 图二·义理图 14 幅（760×540）。"""
import sys
S = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, S)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def row3(f, items, y=190, h=96, w=170, gap=40):
    xs = [380] if len(items) == 1 else [140 + i * (480 // (len(items) - 1)) for i in range(len(items))]
    for i, (a, c) in enumerate(items):
        x = xs[i]
        f.rect(x - w // 2, y, w, h, stroke=(OCH if i == len(items) - 1 else BR), fill=P, lw=1.0)
        f.t(x, y + 32, a, 11, INK)
        f.t(x, y + 58, c, 8, LG)
    return xs

# 1 三致
f = Fig("一场酒，三样姿态", "lj2592b-san-zhi")
row3(f, [("尊让", "拜迎 · 三揖 · 三让"), ("絜", "盥洗 · 扬觯"), ("敬", "五拜")])
f.t(380, 320, "尊让则不争，絜敬则不慢", 10, BR)
f.t(380, 348, "不慢不争 → 远斗辨 → 无暴乱", 9, LG)
f.concl("一次是客气，三次才成气候")
f.save(FIG)

# 2 三处陈设
f = Fig("尊共 · 羞专 · 洗洁", "lj2593b-san-chu-chen-she")
row3(f, [("尊", "房户之间，宾主共之"), ("羞", "东房自出，主人自专"), ("洗", "当东荣，自洁事宾")])
f.t(380, 320, "共尊者：人臣卑，不敢专大惠", 9.5, BR)
f.t(380, 348, "一尊酒不是我的恩惠，是一桌人的", 9, LG)
f.concl("该共的共，该专的专，该洗的洗")
f.save(FIG)

# 3 一堂象天
f = Fig("四个方位，四种气", "lj2594b-yi-tang-xiang-tian")
for i, (a, c) in enumerate([("宾", "西北 · 义气"), ("介", "西南 · 阴"), ("僎", "东北 · 阳"), ("主", "东南 · 仁气")]):
    x = 220 + (i % 2) * 320
    y = 150 + (i // 2) * 110
    f.rect(x - 80, y, 160, 78, stroke=(OCH if i == 3 else BR), fill=P, lw=1.0)
    f.t(x, y + 28, a, 11, INK)
    f.t(x, y + 52, c, 8, LG)
f.t(380, 380, "仁义接曰圣（通）→ 将之以敬曰礼 → 体长幼曰德", 9.5, BR)
f.concl("礼的终点不在场上，在身上")
f.save(FIG)

# 4 一口酒四步
f = Fig("一口酒分四步", "lj2595b-yi-kou-si-bu")
row3(f, [("祭", "敬礼"), ("哜", "尝礼"), ("啐于席末", "成礼")])
f.t(380, 320, "卒觯，致实于西阶上", 9, LG)
f.t(380, 348, "是席之正，非专为饮食也，为行礼也", 10, BR)
f.concl("礼要的是那个意思，不是那个量")
f.save(FIG)

# 5 齿与豆
f = Fig("谁坐谁站，几碗菜", "lj2596b-chi-yu-dou")
f.line(80, 320, 680, 320, BR, 1.0)
for i, (a, c) in enumerate([("六十", "坐 · 三豆"), ("七十", "四豆"), ("八十", "五豆"), ("九十", "六豆")]):
    x = 140 + i * 160
    h = 46 + i * 28
    f.rect(x - 58, 320 - h, 116, h, stroke=(OCH if i == 3 else BR), fill=P, lw=1.0)
    f.t(x, 340, a, 9.5, INK)
    f.t(x, 320 - h + 22, c, 8, LG)
f.t(380, 366, "年龄秩序写成了坐次和菜数", 10, INK)
f.t(380, 392, "非家至而日见之：造场合，不训话", 9, LG)
f.concl("不训话，造场合")
f.save(FIG)

# 6 易易
f = Fig("孔子曰：王道之易易也", "lj2597b-yi-yi")
f.rect(100, 170, 220, 90, stroke=BR, fill=P, lw=1.0)
f.t(210, 202, "宾与介", 11, INK)
f.t(210, 228, "主人亲速", 8.5, LG)
f.rect(440, 170, 220, 90, stroke=LG, fill=P, lw=1.0)
f.t(550, 202, "众宾", 11, INK)
f.t(550, 228, "自从自入", 8.5, LG)
f.t(380, 300, "亲召与自随 · 受拜与自入", 9.5, BR)
f.t(380, 330, "等级分明，而无人受辱", 10, INK)
f.concl("不靠刑罚，只靠一个「请」字的分寸")
f.save(FIG)

# 7 隆杀
f = Fig("繁 · 省 · 不酢而降", "lj2598b-long-sha")
row3(f, [("宾", "献酬三往返"), ("介", "酢则止"), ("众宾", "升受 · 立饮 · 不酢")])
f.t(380, 320, "尊者礼隆，卑者礼杀", 10, BR)
f.t(380, 348, "简不等于无：众宾仍有一份酒、一次祭", 9, LG)
f.concl("简不等于无")
f.save(FIG)

# 8 四节乐
f = Fig("乐到最盛处，立刻立规矩", "lj2599b-si-jie-yue")
for i, lab in enumerate(["升歌三终", "笙入三终", "间歌三终", "合乐三终"]):
    y = 150 + i * 46
    f.rect(120, y, 320, 36, stroke=BR, fill=P, lw=0.9)
    f.t(280, y + 23, lab, 9, INK)
    f.line(450, y + 18, 450 + 18 * (i + 1), y + 18, OCH, 0.9)
f.t(600, 180, "一人扬觯", 9, OCH)
f.t(600, 204, "乃立司正", 9, OCH)
f.t(380, 360, "流，犹失礼也：高兴时有人看着", 9.5, LG)
f.concl("乐到最盛处，立刻立规矩")
f.save(FIG)

# 9 旅酬
f = Fig("少长以齿，终於沃洗者", "lj2600b-lv-chou")
row3(f, [("宾酬主人", "起"), ("主人酬介", "次"), ("介酬众宾", "推")])
f.t(380, 320, "少长以齿 → 终於沃洗者", 10, BR)
f.t(380, 348, "礼最怕的不是失仪，是漏人", 10, INK)
f.concl("礼数的尽头，是最低的那个人")
f.save(FIG)

# 10 安燕不乱
f = Fig("说屦升坐，脩爵无数", "lj2601b-an-yan-bu-luan")
row3(f, [("朝不废朝", "先办事"), ("暮不废夕", "后收尾"), ("宾出拜送", "有终")])
f.t(380, 320, "最松的一刻，仍有一条线", 10, INK)
f.t(380, 348, "这条线不在酒桌上，在明天早上", 10, BR)
f.concl("线不在酒桌上，在明天早上")
f.save(FIG)

# 11 五行
f = Fig("五件事：两分三合", "lj2602b-wu-xing")
for i, (a, c) in enumerate([("贵贱明", "分"), ("隆杀辨", "分"), ("和乐不流", "合"), ("弟长无遗", "合"), ("安燕不乱", "合")]):
    x = 100 + i * 145
    f.rect(x - 58, 180, 116, 76, stroke=(BR if i < 2 else OCH), fill=P, lw=1.0)
    f.t(x, 210, a, 8.5, INK)
    f.t(x, 236, c, 9, (BR if i < 2 else OCH))
f.t(380, 300, "足以正身安国，国安而天下安", 10, BR)
f.t(380, 330, "不是酒能安天下，是这五件事能", 9, LG)
f.concl("王道不难，难在把五件事做全")
f.save(FIG)

# 12 三象
f = Fig("经之以天地，纪之以日月，参之以三光", "lj2603b-san-xiang")
row3(f, [("宾 · 主", "象天 · 象地"), ("介 · 僎", "象日月"), ("三宾", "象三光")])
f.t(380, 320, "僎在东北象日出，介在西南象月出", 9, LG)
f.t(380, 348, "连坐在哪个角落，都对着星", 10, BR)
f.concl("礼的坐标不是人定的，是天的")
f.save(FIG)

# 13 三处法象
f = Fig("祖，犹法也", "lj2604b-san-chu-fa-xiang")
row3(f, [("亨狗东方", "法阳气之发"), ("水在洗东", "法天地左海"), ("尊有玄酒", "教民不忘本")])
f.t(380, 320, "明明有酒，偏要摆一尊水", 10, BR)
f.t(380, 348, "在最丰盛的时候，留一个最素的位置", 9.5, LG)
f.concl("在最丰盛时，留一个最素的位置")
f.save(FIG)

# 14 四时四德
f = Fig("春蠢 · 夏假 · 秋揫 · 冬中", "lj2605b-si-shi-si-de")
for i, (a, c) in enumerate([("春", "蠢 · 圣 · 生"), ("夏", "假 · 仁 · 长"), ("秋", "揫 · 义 · 敛"), ("冬", "中 · 藏")]):
    x = 150 + i * 150
    f.rect(x - 58, 150, 116, 80, stroke=BR, fill=P, lw=1.0)
    f.t(x, 182, a, 13, OCH)
    f.t(x, 210, c, 8, LG)
f.t(380, 260, "天子之立：左圣 · 乡仁 · 右义 · 偝藏", 9.5, INK)
f.t(380, 292, "月三日成魄 → 礼有三让", 9.5, BR)
f.t(380, 316, "三月成时 → 建国立三卿", 9.5, BR)
f.t(380, 340, "三宾象三光 → 礼之大参", 9.5, OCH)
f.concl("把最小的动作，接回天上的秩序")
f.save(FIG)

print("figs ok")
