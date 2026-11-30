# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 969b 两感
f = Fig("一叹两因", "lj969b-liang-gan")
f.rect(110, 130, 200, 90, stroke=OCH, lw=1.0)
f.t(210, 158, "眼前之失", size=10, color=OCH)
f.t(210, 186, "鲁君祭礼不备", size=9, color=LG)
f.t(210, 208, "看得见", size=8, color=BR)
f.rect(450, 130, 200, 90, stroke=INK, lw=1.0)
f.t(550, 158, "根本之废", size=10)
f.t(550, 186, "象魏旧章无读", size=9, color=LG)
f.t(550, 208, "看不见", size=8, color=BR)
f.arr(210, 226, 340, 272, color=LINE, lw=0.9)
f.arr(550, 226, 420, 272, color=LINE, lw=0.9)
f.ring(380, 296, 24, BR, 1.2)
f.t(380, 302, "叹", size=13, color=BR)
f.t(380, 340, "一叹之下，两条线索都已埋好", size=9, color=LG)
f.concl("看得见的是失礼，看不见的是失传。")
f.save(OUT)

# 970b 一盖字
f = Fig("盖者　谦而未定", "lj970b-gai-yi-zi")
f.rect(340, 130, 80, 80, stroke=BR, lw=1.2)
f.t(380, 186, "盖", size=18, color=BR)
f.line(300, 232, 460, 232, color=LINE, lw=0.8)
f.t(300, 276, "谦：不直斥君", size=9, color=BR, anchor='start')
f.t(300, 302, "疑：不把话说死", size=9, color=LG, anchor='start')
f.t(460, 276, "定：所指是鲁", size=9, color=INK, anchor='end')
f.t(460, 302, "实：所叹是礼", size=9, color=LG, anchor='end')
f.concl("批评自己的国，也要讲分寸——这本身就是礼。")
f.save(OUT)

# 971b 人不及见　书可披览
f = Fig("身不及　字可及", "lj971b-shen-bu-ji-shu-ke-ji")
f.line(380, 110, 380, 400, color=LINE, lw=0.9)
f.t(200, 130, "身", size=12, color=LG)
f.path("M120 220 Q180 180 240 220 Q280 250 240 276", stroke=LINE, lw=1.0)
f.t(200, 300, "五帝三代，不及见", size=9, color=LG)
f.t(200, 326, "这条路断了", size=9, color=BR)
f.t(560, 130, "书", size=12, color=INK)
f.rect(480, 170, 160, 110, stroke=INK, lw=1.0)
for i in range(3):
    f.line(496, 194 + i * 32, 624, 194 + i * 32, color=LINE, lw=0.8)
f.t(560, 300, "志：识古文", size=9, color=BR)
f.t(560, 326, "这条路还在", size=9, color=INK)
f.arr(264, 250, 472, 240, color=BR, lw=1.0)
f.concl("看不见人，还可以看见字。")
f.save(OUT)

# 972b 四层制度
f = Fig("位　官　言　行", "lj972b-wei-guan-yan-xing-si-ceng")
rows = (("位", "天下为公", "禅位授圣，不家之"),
        ("官", "选贤与能", "不世诸侯，黜四凶、举十六相"),
        ("言", "讲信", "世淳无欺，谈说辄有信"),
        ("行", "修睦", "所行所习，皆亲睦"))
for i, (a, b, c) in enumerate(rows):
    y = 120 + i * 62
    f.t(120, y + 10, a, size=11, color=(BR if i == 0 else INK), anchor='start')
    f.t(180, y + 10, b, size=9, color=BR, anchor='start')
    f.t(320, y + 10, c, size=8, color=LG, anchor='start')
    f.line(160, y + 26, 640, y + 26, color=LINE, lw=0.8)
f.line(160, 120, 160, 306, color=INK, lw=1.0)
f.t(380, 372, "四句一落，五帝之制已具轮廓", size=9, color=OCH)
f.concl("讲一个时代，先讲它的四条腿。")
f.save(OUT)

# 973b 五者得养
f = Fig("皆有所养", "lj973b-wu-zhe-jie-you-suo-yang")
f.path("M110 250 Q380 150 650 250", stroke=LINE, lw=1.0)
for i, nm in enumerate(("老", "壮", "幼", "矜寡孤", "废疾")):
    x = 130 + i * 125
    f.dot(x, 216, 4.5, (BR if i < 3 else OCH))
    f.t(x, 200, nm, size=10, color=(BR if i < 3 else OCH))
    f.t(x, 240, ("终", "用", "长", "养", "养")[i], size=8, color=LG)
f.rect(110, 270, 540, 60, stroke=BR, lw=1.0)
f.t(380, 296, "不厚　只不缺", size=10, color=BR)
f.t(380, 316, "注：无匮乏也", size=8, color=LG)
f.t(380, 350, "养老的钱，出自肯出力的壮者", size=9, color=LG)
f.concl("大同不是口号，是五种人各有去处。")
f.save(OUT)

# 974b 给位
f = Fig("各得其所", "lj974b-gei-wei-zhi")
f.rect(140, 130, 120, 70, stroke=INK, lw=1.0)
f.t(200, 160, "分", size=13)
f.t(200, 184, "职·名分", size=8, color=LG)
f.rect(470, 130, 120, 70, stroke=BR, lw=1.0)
f.t(530, 160, "归", size=13, color=BR)
f.t(530, 184, "嫁·良奥", size=8, color=LG)
f.arr(200, 206, 200, 258, color=LINE, lw=0.9)
f.arr(530, 206, 530, 258, color=LINE, lw=0.9)
f.t(200, 286, "有位", size=10, color=INK)
f.t(200, 310, "耕者、仕者", size=8, color=LG)
f.t(530, 286, "有家", size=10, color=BR)
f.t(530, 310, "不失时", size=8, color=LG)
f.line(120, 340, 640, 340, color=LINE, lw=0.8)
f.t(380, 368, "六字不立，前头的养全是空话", size=9, color=OCH)
f.concl("让人人有位置，才是真的平。")
f.save(OUT)

# 975b 恶与不必
f = Fig("恶者其何　不必者何", "lj975b-e-yu-bu-bi")
f.line(380, 112, 380, 350, color=LINE, lw=0.9)
f.line(120, 232, 640, 232, color=LINE, lw=0.9)
f.t(250, 140, "恶（怕）", size=10, color=OCH)
f.t(510, 140, "不必（许）", size=10, color=BR)
f.rect(140, 160, 220, 56, stroke=OCH, lw=1.0)
f.t(250, 192, "货弃于地", size=10, color=OCH)
f.rect(460, 160, 180, 56, stroke=BR, lw=0.9, )
f.t(550, 192, "藏于己", size=10, color=BR)
f.rect(140, 248, 220, 56, stroke=OCH, lw=1.0)
f.t(250, 282, "力不出于身", size=10, color=OCH)
f.rect(460, 248, 180, 56, stroke=BR, lw=0.9)
f.t(550, 282, "为己", size=10, color=BR)
f.t(380, 340, "注：劳事不惮，施无吝心", size=9, color=LG)
f.concl("浪费才是罪，私有不是罪。")
f.save(OUT)

# 976b 四闭
f = Fig("四闭而后大同", "lj976b-si-suo-si-bi")
f.rect(280, 120, 200, 150, stroke=INK, lw=1.1)
f.line(380, 120, 380, 270, color=INK, lw=1.1)
f.t(380, 108, "外户不闭", size=9, color=LG)
for i, (nm, sub) in enumerate((("谋", "不起"), ("盗", "不施"), ("贼", "不作"))):
    x = 150 + i * 0
    y = 170 + i * 40
    f.t(110, y, nm, size=11, color=OCH, anchor='start')
    f.t(140, y, "·" + sub, size=8, color=LG, anchor='start')
f.t(590, 190, "乏者与", size=9, color=BR, anchor='start')
f.t(590, 214, "能者位", size=9, color=BR, anchor='start')
f.t(590, 238, "则盗乱无由", size=8, color=LG, anchor='start')
f.t(380, 306, "同：和也、平也——非齐一", size=9, color=OCH)
f.concl("文明的标志，不是没有门，是门不必上锁。")
f.save(OUT)

# 977b 三柱
f = Fig("位　力　心", "lj977b-san-zhu")
for i, (nm, sub) in enumerate((("世及", "位之纪"), ("城郭", "力之固"), ("礼义", "心之纪"))):
    x = 170 + i * 150
    f.rect(x - 34, 150, 68, 170, stroke=(BR if i == 2 else INK), lw=1.0)
    f.t(x, 128, nm, size=10, color=(BR if i == 2 else INK))
    f.t(x, 366, sub, size=8, color=LG)
f.line(120, 340, 640, 340, color=INK, lw=1.1)
f.t(400, 390, "无大道，只好用这三样绑住天下", size=9, color=OCH)
f.concl("一个时代失去最高的东西，就得靠最多的规矩撑着。")
f.save(OUT)

# 978b 药与病
f = Fig("药能治病　药亦记病", "lj978b-yao-yu-bing")
f.rect(130, 140, 170, 180, stroke=BR, lw=1.1)
f.t(215, 168, "礼义", size=11, color=BR)
for i in range(3):
    f.line(150, 200 + i * 38, 280, 200 + i * 38, color=LINE, lw=0.8)
f.t(215, 300, "应病之药", size=8, color=LG)
f.rect(420, 140, 210, 180, stroke=INK, lw=1.0)
f.t(525, 168, "病之簿", size=11)
f.t(525, 198, "谋用是作", size=9, color=OCH)
f.t(525, 222, "兵由此起", size=9, color=OCH)
f.t(525, 252, "教令之稠", size=9, color=LG)
f.t(525, 300, "违大道敦朴之本", size=8, color=LG)
f.t(380, 366, "药下得太密，也伤人", size=9, color=BR)
f.concl("制度不是坏东西，把制度当成终极答案才是。")
f.save(OUT)

print("done")
