# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 1049b
f = Fig("四　者　与　君", "lj1049b-wu-guo-zhi-di")
for i, nm in enumerate(("天时", "地财", "父生", "师教")):
    x = 165 + i * 132
    f.rect(x - 48, 116, 96, 38, stroke=LINE, lw=0.9)
    f.t(x, 140, nm, size=9)
f.arr(380, 160, 380, 190, color=BR, lw=1.0)
f.rect(300, 194, 160, 42, stroke=BR, lw=1.2)
f.t(380, 220, "君　以正用之", size=10, color=BR)
f.t(380, 262, "四者皆在君之外：时、财、生、教", size=9, color=LG)
f.line(130, 286, 630, 286, color=LINE, lw=0.9)
f.t(380, 310, "不与天争时，不夺地之利，不代父师", size=9, color=BR)
f.t(380, 342, "无过之地，是功易成之处", size=9, color=OCH)
f.t(380, 374, "只摆对，不代做", size=9, color=BR)
f.concl("把该交出去的都交出去，就不容易出错。")
f.save(OUT)

# 1050b
f = Fig("三　所　一　线", "lj1050b-san-suo")
f.ring(380, 122, 22, BR, 1.3)
f.t(380, 128, "君", size=11, color=BR)
f.line(380, 148, 380, 300, color=LINE, lw=1.0)
for i, nm in enumerate(("所明", "所养", "所事")):
    y = 172 + i * 44
    f.dot(380, y, 4, INK)
    f.t(404, y + 4, nm, size=10, anchor='start')
f.t(380, 246, "", size=8, color=LG)
f.t(560, 176, "下之事上", size=9, color=LG, anchor='start')
f.t(560, 220, "皆单向", size=9, color=LG, anchor='start')
f.t(380, 330, "明人则有过 · 养人则不足 · 事人则失位", size=9, color=BR)
f.t(380, 362, "位置一倒转，三失同时到场", size=9, color=OCH)
f.concl("一身当不了万人的镜子。")
f.save(OUT)

# 1051b
f = Fig("爱　死　患　生", "lj1051b-ai-si-huan-sheng")
f.rect(140, 112, 200, 60, stroke=INK, lw=1.0)
f.t(240, 140, "爱其死", size=11)
f.t(240, 162, "以义", size=8, color=BR)
f.rect(420, 112, 200, 60, stroke=BR, lw=1.1)
f.t(520, 140, "患其生", size=11, color=BR)
f.t(520, 162, "不义", size=8, color=BR)
f.t(380, 206, "所贪爱者，是以义而死", size=9, color=BR)
f.t(380, 238, "所耻患者，是不义而生", size=9, color=BR)
f.line(130, 266, 630, 266, color=LINE, lw=0.9)
f.t(380, 292, "轴心全在一个「义」字", size=9, color=OCH)
f.t(380, 324, "礼达而分定：民知所守", size=9, color=LG)
f.t(380, 356, "自治、自安、自显，皆以君为范", size=9, color=BR)
f.concl("只教人不怕死，不教人何者为义，是危险的。")
f.save(OUT)

# 1052b
f = Fig("三　害", "lj1052b-san-hai")
for i, (nm, harm) in enumerate((("诈", "害民信"), ("怒", "害民命"), ("贪", "害民财"))):
    y = 118 + i * 66
    f.rect(250, y, 96, 44, stroke=INK, lw=0.9, dash="5 4")
    f.t(298, y + 28, nm, size=12)
    f.xmark(372, y + 22, 8, OCH)
    f.t(410, y + 27, harm, size=10, color=OCH, anchor='start')
f.t(380, 316, "三者乱之原：信、命、财", size=9, color=BR)
f.t(380, 348, "短处常是长处的过界", size=9, color=LG)
f.concl("大乱都是小漏积的。")
f.save(OUT)

# 1053b
f = Fig("义　与　正", "lj1053b-yi-bian")
f.rect(150, 112, 200, 56, stroke=BR, lw=1.2)
f.t(250, 136, "君 · 死社稷", size=10, color=BR)
f.t(250, 158, "义", size=9, color=BR)
f.rect(410, 112, 200, 56, stroke=INK, lw=1.0)
f.t(510, 136, "大夫 · 死宗庙", size=10)
f.t(510, 158, "正（变读为辩）", size=8, color=LG)
f.t(380, 196, "同是死难，评语随位置而变", size=9, color=BR)
f.line(130, 226, 630, 226, color=LINE, lw=0.9)
f.t(380, 254, "「变」若照本字读，褒贬整个翻转", size=9, color=OCH)
f.t(380, 288, "死得其所，先要有所守", size=9, color=BR)
f.t(380, 322, "《孝经》守宗庙指家庙，此指君庙", size=9, color=LG)
f.t(380, 356, "不合就不硬合：注疏最可贵处", size=9, color=BR)
f.concl("危难时比的，是谁死在其位。")
f.save(OUT)

# 1054b
f = Fig("四　知", "lj1054b-si-zhi")
f.t(380, 118, "非意之也", size=11, color=LG)
f.arr(380, 126, 380, 152, color=BR, lw=1.0)
for i, (nm, sub) in enumerate((("知其情", "七情"), ("辟其义", "十义"), ("明其利", "信睦"), ("达其患", "争夺"))):
    x = 140 + i * 160
    f.rect(x - 66, 158, 132, 62, stroke=BR if i < 2 else INK, lw=1.0)
    f.t(x, 186, nm, size=10)
    f.t(x, 208, sub, size=8, color=LG)
f.t(380, 250, "情 → 义 → 利 → 患：由实而应，由趋而避", size=9, color=BR)
f.t(380, 284, "耐，古能字：堪能之义", size=9, color=LG)
f.line(130, 308, 630, 308, color=LINE, lw=0.9)
f.t(380, 332, "善意不是知识", size=9, color=OCH)
f.t(380, 364, "知在前，能在后", size=9, color=BR)
f.concl("合天下为一家，是四项功课。")
f.save(OUT)

# 1055b
f = Fig("七情　十义", "lj1055b-shi-yi")
for i, nm in enumerate(("喜", "怒", "哀", "惧", "爱", "恶", "欲")):
    x = 200 + i * 60
    f.dot(x, 126, 6, INK)
    f.t(x, 152, nm, size=9)
f.t(380, 180, "七者弗学而能：不先分善恶", size=9, color=LG)
f.t(380, 212, "父慈 · 子孝 · 兄良 · 弟悌 · 夫义", size=9, color=BR)
f.t(380, 240, "妇听 · 长惠 · 幼顺 · 君仁 · 臣忠", size=9, color=BR)
f.line(130, 266, 630, 266, color=LINE, lw=0.9)
f.t(380, 292, "十义两两成对，非单方义务", size=9, color=OCH)
f.t(380, 324, "由亲及疏：伦理强度随距离递减", size=9, color=BR)
f.t(380, 356, "讲信脩睦为人利，争夺相杀为人患", size=9, color=LG)
f.concl("把天然的东西先判为恶，就永远治不好它。")
f.save(OUT)

# 1056b
f = Fig("心　与　刻度", "lj1056b-xin-zhi-duan")
f.ring(300, 146, 30, INK, 1.1)
f.t(300, 152, "心", size=12)
f.t(300, 196, "藏 · 不可测度", size=8, color=LG)
f.t(300, 226, "美恶在其心，不见其色", size=8, color=LG)
for i in range(9):
    x = 450 + i * 22
    f.line(x, 168, x, 152, color=INK, lw=0.9)
f.line(442, 168, 646, 168, color=INK, lw=1.1)
f.t(544, 194, "礼 · 刻度", size=9, color=BR)
f.t(380, 268, "饮食男女为大欲 · 死亡贫苦为大恶", size=9, color=BR)
f.t(380, 300, "端谓头绪：一切欲恶皆自此出", size=9, color=LG)
f.t(380, 332, "中心有动，貌必见于外", size=9, color=OCH)
f.t(380, 364, "给心做刻度的，只有可重复的行为", size=9, color=BR)
f.concl("看不见的东西，不能作为治理的依据。")
f.save(OUT)

# 1057b
f = Fig("气　与　性", "lj1057b-qi-xing")
for i, nm in enumerate(("天地之德", "阴阳之交")):
    y = 116 + i * 52
    f.rect(200, y, 160, 40, stroke=LINE, lw=0.9)
    f.t(280, y + 25, nm, size=9)
f.t(400, 142, "气", size=9, color=LG, anchor='start')
for i, nm in enumerate(("鬼神之会", "五行之秀")):
    y = 220 + i * 52
    f.rect(200, y, 160, 40, stroke=BR, lw=1.0)
    f.t(280, y + 25, nm, size=9, color=BR)
f.t(400, 246, "性", size=9, color=BR, anchor='start')
f.t(380, 348, "天覆地载为德，独阳不生独阴不成", size=9, color=LG)
f.t(380, 378, "鬼是魄，神是气：形灵相会而后物生", size=9, color=BR)
f.concl("只讲气则成物，只讲性则成空。")
f.save(OUT)

# 1058b
f = Fig("秉　与　窍", "lj1058b-san-wu-ying-kui")
f.line(160, 140, 160, 216, color=INK, lw=1.2)
f.t(160, 128, "天秉阳", size=9)
f.t(160, 234, "垂日星", size=9, color=BR)
f.line(430, 140, 430, 216, color=INK, lw=1.2)
f.t(430, 128, "地秉阴", size=9)
f.t(430, 234, "窍于山川", size=9, color=BR)
f.t(380, 262, "播五行于四时：土无正位，分寄四时", size=9, color=BR)
f.line(130, 286, 630, 286, color=LINE, lw=0.9)
f.t(380, 310, "和而后月生：先和，后生", size=9, color=OCH)
f.t(380, 342, "三五而盈，三五而阙：屈伸之义", size=9, color=BR)
f.t(380, 374, "略于天德，详于地德：详略有故", size=9, color=LG)
f.concl("凡事先有其和，后有其成。")
f.save(OUT)

print("done")
