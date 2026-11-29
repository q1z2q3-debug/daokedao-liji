# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 909b 齿在家内，官在门外
f = Fig("齿在门内　官在门外", "lj909b-chi-ya-jue")
f.line(380, 100, 380, 410, color=LINE, lw=1.0)
f.t(240, 112, "门内·以齿", size=11, color=BR)
f.rect(160, 150, 120, 54, stroke=BR, lw=1)
f.t(220, 174, "父兄", size=10, color=BR)
f.t(220, 194, "虽贱而在上", size=9, color=LG)
f.rect(160, 260, 120, 54, stroke=OCH, lw=1.2)
f.t(220, 284, "子弟", size=10, color=OCH)
f.t(220, 304, "虽贵而处下", size=9, color=LG)
f.arr(220, 256, 220, 210, color=BR, lw=1.0)
f.t(240, 360, "序以昭穆长幼", size=10, color=LG)
f.t(560, 112, "门外·以官", size=11, color=BR)
for i, nm in enumerate(("上卿", "中", "下")):
    f.rect(450 + i * 90, 250, 60, 100, stroke=INK, lw=1)
    f.t(480 + i * 90, 306, nm, size=10)
f.t(590, 380, "不论年齿", size=10, color=LG)
f.concl("齿是家内之序，出了门就要让位于官。")
f.save(OUT)

# 910b 外朝以官
f = Fig("外朝论官　不论年", "lj910b-si-shi-wei-zhi")
f.line(90, 350, 690, 350, color=INK, lw=1.3)
for i, (nm, h) in enumerate((("上卿", 150), ("中", 110), ("下", 80), ("士", 55))):
    x = 150 + i * 145
    f.rect(x, 350 - h, 70, h, stroke=INK, lw=1)
    f.t(x + 35, 350 - h + 22, nm, size=10)
f.rect(300, 100, 100, 34, stroke=BR, lw=1, dash="6 4")
f.t(350, 122, "司士主之", size=10, color=BR)
f.t(560, 130, "依官之高下定位", size=10, color=LG)
f.t(90, 392, "与异姓同处，故不复以年", size=10, color=BR)
f.concl("位次谁定，比位次本身更要紧。")
f.save(OUT)

# 911b 位同而仪异
f = Fig("位可以同　仪各有本", "lj911b-wei-yu-shi")
f.t(80, 150, "外朝·论官", size=10, color=LG, anchor='start')
f.t(80, 300, "庙中·论德", size=10, color=LG, anchor='start')
for i in range(4):
    x = 170 + i * 130
    f.rect(x, 140, 70, 60, stroke=INK, lw=1)
    f.rect(x, 282, 70, 60, stroke=INK, lw=1)
    f.t(x + 35, 176, "一二三四"[i], size=11)
    f.t(x + 35, 318, "一二三四"[i], size=11, color=BR)
    f.line(x + 35, 202, x + 35, 280, color=LINE, lw=1.0, dash="5 4")
f.t(380, 230, "位如", size=11, color=OCH)

f.t(380, 372, "同者是位，不同者是仪", size=10, color=BR)
f.concl("位相同，不代表礼相同。")
f.save(OUT)

# 912b 爵与官
f = Fig("爵管排队　官管做事", "lj912b-jue-yu-guan")
f.line(120, 110, 120, 400, color=INK, lw=1.2)
for y, w in ((150, 240), (200, 180), (250, 120)):
    f.rect(120, y, w, 22, stroke=BR, lw=1)
f.t(130, 144, "爵：先　中　后", size=10, color=BR, anchor='start')
f.line(420, 110, 420, 400, color=INK, lw=1.2)
for i, nm in enumerate(("司徒奉牛", "司马奉羊", "司空奉豕")):
    f.rect(420, 150 + i * 60, 230, 22, stroke=INK, lw=1)
    f.t(432, 166 + i * 60, nm, size=10, anchor='start')
f.t(434, 128, "官：各有所掌", size=10, color=LG, anchor='start')
f.t(380, 392, "两把尺，一句话里并用", size=10, color=BR)
f.concl("排队看爵，做事看官。")
f.save(OUT)

# 913b 传重累之
f = Fig("重是一层层累上去", "lj913b-chuan-zhong-lei-zhi")
for i, (w, y) in enumerate(((180, 330), (240, 290), (300, 250))):
    f.rect(240 - w // 2, y, w, 34, stroke=BR, lw=1)
    f.t(240, y + 23, ("受爵", "献", "馂")[i], size=10, color=BR)
f.arr(240, 244, 240, 214, color=OCH, lw=1.2)
f.t(240, 204, "一次一次加上去", size=10, color=OCH)
f.t(240, 386, "一登包三事　以馂为重", size=10, color=LG)
f.t(600, 300, "大夫之嗣", size=10, color=LG)
f.t(600, 322, "无此礼", size=10, color=LG)
f.concl("重担不是一次交过去，是一层层压上去。")
f.save(OUT)

# 914b 隐之
f = Fig("同姓之死　出城而行", "lj914b-yin-zhi")
f.line(140, 300, 140, 130, color=INK, lw=1.2)
f.line(140, 300, 340, 300, color=INK, lw=1.2)
f.line(340, 300, 340, 130, color=INK, lw=1.2)
f.line(140, 130, 340, 130, color=INK, lw=1.2)
f.rect(230, 300, 50, 6, stroke=OCH, lw=1.4)
f.t(240, 118, "市朝", size=10, color=LG)
f.xmark(240, 200, 10, LG)
f.rect(470, 170, 90, 54, stroke=BR, lw=1)
f.t(515, 194, "同姓", size=10, color=BR)
f.t(515, 214, "当死", size=9, color=LG)
f.arr(290, 316, 460, 240, color=OCH, lw=1.2)
f.t(380, 348, "出城门，往甸人", size=10, color=OCH)
f.t(515, 300, "甸人·郊野", size=10, color=BR)
f.concl("刑不免，但要出城去行；隐的是那层亲。")
f.save(OUT)

# 915b 读书用法
f = Fig("先读完　再断尽", "lj915b-du-shu-yong-fa")
for i, (nm, w) in enumerate((("读：罪状之书", 250), ("用：法律平断", 360), ("尽：推审到尽", 470))):
    y = 150 + i * 78
    f.rect(120, y, w, 26, stroke=(INK if i < 2 else OCH), lw=(1 if i < 2 else 1.4))
    f.t(132, y + 18, nm, size=10, anchor='start', color=(INK if i < 2 else OCH))
    if i < 2:
        f.arr(120, y + 40, 120, y + 68, color=BR, lw=1.0)
f.t(120, 384, "纤读歼，告读鞠", size=10, color=LG, anchor='start')
f.concl("刑的正当，在于先把该说的说完。")
f.save(OUT)

# 916b 不翦其类
f = Fig("不翦其类", "lj916b-bu-jian-qi-lei")
f.line(100, 220, 660, 220, color=BR, lw=2.4)
f.gap(360, 220, 400, 220, half=12)
f.xmark(380, 220, 11, OCH)
f.t(380, 186, "不可断", size=10, color=OCH)
for i in range(7):
    f.dot(120 + i * 88, 220, 5, BR)
f.t(100, 260, "一支血脉", size=10, color=BR, anchor='start')
f.t(100, 320, "墨　劓　刖：损其形", size=10, color=LG, anchor='start')
f.t(100, 350, "宫：断其后", size=10, color=LG, anchor='start')
f.concl("刑可以罚一个人，不可以罚一支血脉。")
f.save(OUT)

# 917b 罪与人
f = Fig("先报罪　后论人", "lj917b-zui-yu-ren")
f.rect(140, 120, 380, 280, stroke=INK, lw=1.2)
f.t(330, 108, "狱成　有司谳于公", size=10, color=LG)
f.rect(190, 170, 280, 46, stroke=INK, lw=1)
f.t(330, 198, "某之罪在大辟", size=10)
f.rect(190, 262, 280, 46, stroke=OCH, lw=1.2)
f.t(330, 290, "某之罪在小辟", size=10, color=OCH)
f.t(330, 360, "罪在辟中，无可出", size=9, color=LG)
f.rect(580, 208, 80, 54, stroke=BR, lw=1, dash="6 4")
f.t(620, 232, "其人", size=10, color=BR)
f.line(520, 248, 570, 235, color=LINE, lw=1.0, dash="4 4")
f.concl("说罪，不先说人；称某，留一个余地。")
f.save(OUT)

# 918b 恩与法
f = Fig("恩有三次　法有一次不答", "lj918b-en-yu-fa")
for i in range(3):
    y = 130 + i * 74
    f.rect(120, y, 130, 44, stroke=OCH, lw=1)
    f.t(185, y + 28, "宥之", size=10, color=OCH)
    f.arr(258, y + 22, 300, y + 22, color=LINE, lw=0.9)
    f.rect(310, y, 160, 44, stroke=INK, lw=1)
    f.t(390, y + 28, "在辟", size=10)
f.rect(310, 348, 160, 44, stroke=BR, lw=1.2, dash="6 4")
f.t(390, 376, "不对·走出", size=10, color=BR)
f.t(540, 190, "复述，不改口", size=9, color=LG)
f.t(540, 350, "沉默护恩", size=9, color=LG)
f.concl("君有三次可说，法有一次可以不答。")
f.save(OUT)

print("done")
