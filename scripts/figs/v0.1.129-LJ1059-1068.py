# -*- coding: utf-8 -*-
import sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 1059b
f = Fig("负　戴", "lj1059b-fu-zai")
for i, nm in enumerate(("春木", "夏火", "秋金", "冬水")):
    x = 170 + i * 140
    f.rect(x - 46, 118, 92, 40, stroke=BR if i == 0 else INK, lw=1.0)
    f.t(x, 143, nm, size=9, color=BR if i == 0 else INK)
f.arr(228, 138, 300, 138, color=LG, lw=0.9)
f.arr(408, 138, 444, 138, color=LG, lw=0.9)
f.t(380, 196, "王在前负，谢在后戴", size=9, color=LG)
f.t(380, 228, "四时只举四王：土无正位，分寄四时", size=9, color=BR)
f.line(130, 254, 630, 254, color=LINE, lw=0.9)
f.t(380, 282, "更相为始：在一个循环里找第一因，是站错了地方", size=9, color=BR)
f.t(380, 314, "继承不是清算，是把前人的重量接过来", size=9, color=OCH)
f.t(380, 346, "注用负戴而不用克，语气全不同", size=9, color=LG)
f.concl("没有一气能独自当令。")
f.save(OUT)

# 1060b
f = Fig("本　非　首　位", "lj1060b-shi-er-ben")
f.ring(380, 186, 62, LINE, 1.0)
for i in range(12):
    ang = math.pi * 2 * i / 12
    x = 380 + 62 * math.cos(ang)
    y = 186 + 62 * math.sin(ang)
    f.dot(x, y, 3, BR if i == 0 else INK)
f.t(380, 186, "本", size=11, color=BR)
f.t(380, 268, "同一位置，轮流承担根本的名分", size=9, color=BR)
f.t(380, 300, "孟春建寅、仲春建卯：斗柄所指即月", size=9, color=LG)
f.t(380, 332, "本、宫、质：同一循环，三样名", size=9, color=OCH)
f.t(380, 364, "自组织不等于无序", size=9, color=BR)
f.concl("岁首不是固定的点，是轮到的位置。")
f.save(OUT)

# 1061b
f = Fig("十二宫　六十声", "lj1061b-liu-shi-sheng")
f.rect(140, 116, 200, 40, stroke=INK, lw=1.0)
f.t(240, 141, "十二管 · 各为宫", size=9)
f.t(240, 176, "× 5 声", size=9, color=LG)
f.t(240, 196, "＝ 六十声", size=10, color=BR)
f.t(470, 140, "三分损益", size=9, color=BR, anchor='start')
f.t(470, 166, "下生去一 · 上生益一", size=8, color=LG, anchor='start')
f.t(470, 192, "举六律则阴吕从之", size=8, color=LG, anchor='start')
f.line(130, 226, 630, 226, color=LINE, lw=0.9)
f.t(380, 254, "宫为五声之首，一调之主", size=9, color=BR)
f.t(380, 286, "主音一移，全曲意味即变", size=9, color=BR)
f.t(380, 318, "结构相同，才可以互相比拟", size=9, color=OCH)
f.t(380, 350, "能算出来的东西，才谈得上传承", size=9, color=LG)
f.concl("十二律不是命名出来的，是算出来的。")
f.save(OUT)

# 1062b
f = Fig("六　和", "lj1062b-shi-er-zhi")
for i, (nm, w) in enumerate((("春", "多酸"), ("夏", "多苦"), ("秋", "多辛"), ("冬", "多咸"))):
    x = 150 + i * 140
    f.rect(x - 44, 116, 88, 56, stroke=BR, lw=1.0)
    f.t(x, 142, nm, size=10, color=BR)
    f.t(x, 162, w, size=8, color=BR)
f.t(380, 200, "四味 ＋ 滑 ＋ 甘 ＝ 六和", size=10, color=INK)
f.line(130, 224, 630, 224, color=LINE, lw=0.9)
f.t(380, 252, "和是配，不是混：主味定调，滑甘缓之", size=9, color=BR)
f.t(380, 284, "「多」是偏重，不是只用", size=9, color=OCH)
f.t(380, 316, "质者主也：十二月各有一主味", size=9, color=LG)
f.t(380, 348, "顺时不是风雅，是把身体放回四季里", size=9, color=BR)
f.concl("所有讲搭配的学问，都是定一味、缓一味。")
f.save(OUT)

# 1063b
f = Fig("五色　六章", "lj1063b-shi-er-yi")
for i, nm in enumerate(("青东", "赤南", "黄中", "白西", "黑北")):
    x = 156 + i * 88
    f.rect(x - 34, 116, 68, 48, stroke=INK, lw=0.9)
    f.t(x, 146, nm, size=9)
f.rect(614, 116, 68, 48, stroke=BR, lw=1.1)
f.t(648, 146, "玄", size=10, color=BR)
f.t(380, 194, "玄黑同色，通之则六；色者方位之记", size=9, color=BR)
f.line(130, 220, 630, 220, color=LINE, lw=0.9)
f.t(380, 248, "初画曰画，成文曰缋", size=9, color=LG)
f.t(380, 280, "画土必黄而方，画火必圜：先定象，再定色", size=9, color=BR)
f.t(380, 312, "十二衣各以色为质：穿的是季节本身", size=9, color=BR)
f.t(380, 344, "古人的颜色观是空间性的，不是审美性的", size=9, color=OCH)
f.concl("没有显出纹理的，只能叫草稿。")
f.save(OUT)

# 1064b
f = Fig("心　在　中", "lj1064b-xin-zai-zhong")
f.ring(380, 160, 34, BR, 1.2)
f.t(380, 166, "人", size=12, color=BR)
f.t(380, 122, "天", size=9, color=LG)
f.t(380, 210, "地", size=9, color=LG)
f.t(200, 164, "东", size=8, color=LG)
f.t(560, 164, "西", size=8, color=LG)
f.t(380, 246, "位在中，故能感知四周；职在动，故四周成一体", size=9, color=BR)
f.t(380, 278, "没有人，天地只是运转；有了人，才成岁时", size=9, color=BR)
f.t(380, 310, "天地无言，因人而有节律可言", size=9, color=OCH)
f.t(380, 342, "注：「此言兼气生之效也」——注家知道哪里该轻", size=9, color=LG)
f.concl("不是人住在天地里，是天地在人身里有了跳动处。")
f.save(OUT)

# 1065b
f = Fig("三　受", "lj1065b-san-xian")
f.ring(380, 178, 38, INK, 1.2)
f.t(380, 184, "人", size=12)
f.t(380, 204, "五行之端", size=8, color=LG)
f.t(210, 130, "味 · 食（并）", size=9, color=BR)
f.t(380, 108, "声 · 别（分）", size=9, color=BR)
f.t(550, 130, "色 · 被（带）", size=9, color=BR)
f.arr(250, 138, 342, 158, color=BR, lw=0.9)
f.arr(380, 118, 380, 138, color=BR, lw=0.9)
f.arr(510, 138, 418, 158, color=BR, lw=0.9)
f.t(380, 250, "端者首也：人是五行可见的开头", size=9, color=BR)
f.t(380, 282, "最得其妙气，故能为端：名分由气定，非自封", size=9, color=LG)
f.line(130, 308, 630, 308, color=LINE, lw=0.9)
f.t(380, 332, "听的能力，本质上是分辨力", size=9, color=OCH)
f.t(380, 364, "同一个「受」，因对象不同分成三种姿态", size=9, color=BR)
f.concl("能同时吃许多味的人多，能分辨细微之声的人少。")
f.save(OUT)

# 1066b
f = Fig("三　重", "lj1066b-san-chong")
f.rect(160, 110, 440, 50, stroke=LINE, lw=0.9)
f.t(380, 132, "取象：天地阴阳四时日星月鬼神五行", size=8)
f.t(380, 150, "七句", size=8, color=LG)
f.rect(220, 172, 320, 46, stroke=LINE, lw=0.9)
f.t(380, 194, "政治：礼义为器 · 人情为田", size=9, color=BR)
f.rect(300, 230, 160, 40, stroke=LINE, lw=0.9)
f.t(380, 254, "征报：四灵为畜", size=9, color=BR)
f.t(380, 292, "有依据，有手段，有回响", size=9, color=BR)
f.t(380, 324, "「以」字上下，文法次序即意义次序", size=9, color=OCH)
f.t(380, 356, "礼义是农具，人情是田", size=9, color=BR)
f.concl("规矩立不住，缺的不是道理，是回响。")
f.save(OUT)

# 1067b
f = Fig("立　法　验　效", "lj1067b-qi-cheng")
rows = (("天地为本", "物可举"), ("阴阳为端", "情可睹"), ("四时为柄", "事可劝"), ("日星为纪", "事可列"))
for i, (a, b) in enumerate(rows):
    y = 116 + i * 38
    f.t(330, y + 12, a, size=9, anchor='end')
    f.arr(342, y + 8, 412, y + 8, color=LINE, lw=0.8)
    f.t(426, y + 12, b, size=9, color=BR, anchor='start')
f.t(380, 288, "一立一验：立法就要报得出成效", size=9, color=BR)
f.t(380, 320, "劝是自动，不是劝告", size=9, color=OCH)
f.t(380, 352, "人民是田，圣人是田主：同字异指", size=9, color=LG)
f.concl("要催的事，多半本来就不该那样做。")
f.save(OUT)

# 1068b
f = Fig("四　方　之　灵", "lj1068b-si-fang-zhi-ling")
f.ring(380, 186, 40, LINE, 1.0)
f.t(380, 192, "四灵", size=9, color=LG)
f.t(200, 138, "龙 · 东", size=9, color=BR)
f.t(560, 138, "凤 · 南", size=9, color=BR)
f.t(200, 240, "龟 · 北", size=9, color=BR)
f.t(560, 240, "麟 · 中", size=9, color=BR)
f.t(380, 278, "长既安，其属不畏：不是命令，是气场", size=9, color=BR)
f.line(130, 302, 630, 302, color=LINE, lw=0.9)
f.t(380, 326, "淰 · 獝 · 狘：三个字，三种惊逃", size=9, color=OCH)
f.t(380, 358, "龟独知人情，故一灵落在人身上", size=9, color=LG)
f.concl("灵在，其族亦安；上位安，则下不畏。")
f.save(OUT)

print("done")
