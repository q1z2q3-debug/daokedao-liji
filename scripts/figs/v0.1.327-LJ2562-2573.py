# -*- coding: utf-8 -*-
"""v0.1.327 大学 图二·义理图 12 幅（760×540）。"""
import sys
S = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, S)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 1 盘铭
f = Fig("刻在洗澡盆上的三句话", "lj2562b-pan-ming-ri-xin")
f.path("M280,130 L480,130 L450,270 L310,270 Z", stroke=BR, fill=P, lw=1.1)
f.path("M292,168 Q380,182 468,168", stroke=LG, fill="none", lw=1.0)
f.path("M302,212 Q380,226 458,212", stroke=LG, fill="none", lw=1.0)
f.t(380, 292, "汤之盘铭：沐浴之器，刻戒其上", 9, LG)
for i, lab in enumerate(["苟日新", "日日新", "又日新"]):
    f.t(250, 160 + i * 36, lab, 11, (OCH if i == 2 else INK), 'end')
f.t(560, 170, "苟，诚也", 9, BR, 'start')
f.t(560, 192, "非「如果」", 9, LG, 'start')
f.t(380, 340, "一日之新 → 日日之新 → 又日之新", 10, BR)
f.t(380, 366, "无所不用其极：极者，尽也，心力用尽不留余", 9, LG)
f.concl("不靠顿悟，靠频率")
f.save(FIG)

# 2 五止
f = Fig("五个位置，五种止法", "lj2563b-bang-ji-wu-zhi")
for i, (a, c) in enumerate([("君", "仁"), ("臣", "敬"), ("子", "孝"), ("父", "慈"), ("交", "信")]):
    x = 110 + i * 135
    f.rect(x - 44, 180, 88, 80, stroke=(OCH if i == 4 else BR), fill=P, lw=1.0)
    f.t(x, 214, a, 13, INK)
    f.t(x, 246, c, 14, OCH)
f.line(60, 300, 700, 300, LINE, 0.9)
f.t(380, 150, "鸟择木而落，人择事而止", 10, BR)
f.t(380, 330, "各止其分，不是各止其位", 10, INK)
f.t(380, 356, "君止仁，臣止敬，子止孝，父止慈，交止信", 9, LG)
f.concl("止错了位置，再用力也是偏的")
f.save(FIG)

# 3 听讼
f = Fig("他要的不是断得准，是没人来告", "lj2564b-ting-song-zhi-ben")
f.rect(250, 150, 260, 90, stroke=BR, fill=P, lw=1.0)
f.t(380, 186, "两造 · 虚辞", 10, LG)
f.t(380, 214, "无情者不得尽其辞", 9, BR)
f.t(160, 160, "吾犹人也", 9, LG)
f.t(160, 182, "听讼，我与常人同", 8, LG)
f.t(600, 160, "使无讼", 10, OCH)
f.t(600, 182, "用意精诚", 8, LG)
f.t(380, 290, "大畏民志：使诚其意，不敢讼", 9, BR)
f.t(380, 340, "此谓知本——本，谓「诚其意」也", 10, INK)
f.concl("争讼的根，在人心不诚")
f.save(FIG)

# 4 四不正
f = Fig("心一不在，五官全废", "lj2565b-zheng-xin-si-bu")
f.ring(380, 200, 40, OCH, 1.2)
f.t(380, 208, "心", 16, OCH)
for i, lab in enumerate(["忿懥", "恐惧", "好乐", "忧患"]):
    x = 140 + i * 160
    f.line(x, 290, 344 + i * 24, 246, LG, 0.9)
    f.ring(x, 290, 3, LG)
    f.t(x, 312, lab, 10, INK)
f.t(380, 140, "有所：不是有情绪，是被占住", 10, BR)
f.t(380, 350, "视而不见　听而不闻　食而不知其味", 9, LG)
f.t(380, 376, "不是器官坏了，是心不在了", 9, BR)
f.concl("不是有情绪，是被情绪占住")
f.save(FIG)

# 5 五辟
f = Fig("五种态度，五副眼镜", "lj2566b-wu-pi")
f.line(380, 110, 380, 400, LINE, 0.9)
for i, (a, c) in enumerate([("亲爱", "爱遮眼"), ("贱恶", "厌遮眼"), ("畏敬", "敬遮眼"), ("哀矜", "怜遮眼"), ("敖惰", "轻遮眼")]):
    y = 140 + i * 44
    f.t(360, y, a, 11, INK, 'end')
    f.t(404, y, c, 9, OCH, 'start')
f.t(380, 100, "五辟", 10, BR)
f.t(380, 390, "反以喻己：我为何这样看人，人也这样看我", 9, LG)
f.concl("一个是爱遮眼，一个是贪遮眼")
f.save(FIG)

# 6 机
f = Fig("动在门内，应在一国", "lj2567b-bu-chu-jia")
f.rect(90, 160, 170, 110, stroke=BR, fill=P, lw=1.0)
f.t(175, 152, "家", 9, BR)
f.t(175, 200, "一家仁让", 10, OCH)
f.t(175, 226, "一人贪戾", 10, LG)
f.rect(500, 160, 170, 110, stroke=BR, fill=P, lw=1.0)
f.t(585, 152, "国", 9, BR)
f.t(585, 200, "一国兴仁", 10, OCH)
f.t(585, 226, "一国作乱", 10, LG)
f.arr(266, 215, 494, 215, BR, 1.2)
f.t(380, 196, "机", 13, OCH)
f.t(380, 300, "所令反其所好，而民不从", 10, BR)
f.t(380, 326, "有诸己而后求诸人，无诸己而后非诸人", 9, LG)
f.t(380, 356, "恕不是方法，是资本", 10, INK)
f.concl("禁与好相悖，令就是废纸")
f.save(FIG)

# 7 絜矩
f = Fig("一把尺子，六个方向", "lj2568b-xie-ju")
f.rect(300, 190, 160, 120, stroke=BR, fill=P, lw=1.0)
f.t(380, 256, "絜矩", 15, OCH)
pts = [(240, 250, "上"), (520, 250, "下"), (380, 150, "前"), (380, 350, "后"), (250, 320, "左"), (510, 320, "右")]
for x, y, lab in pts:
    f.ring(x, y, 4, LG)
    f.t(x, y - 10, lab, 8, LG)
f.line(344, 250, 246, 250, LG, 0.8)
f.line(416, 250, 514, 250, LG, 0.8)
f.line(380, 210, 380, 158, LG, 0.8)
f.line(380, 290, 380, 342, LG, 0.8)
f.t(380, 400, "所恶于上，毋以使下——六向同一句式", 9, BR)
f.t(380, 424, "治国之要尽于此", 9, LG)
f.concl("你受过的、恨过的，不要转手给别人")
f.save(FIG)

# 8 德本财末
f = Fig("德是本，财是末；财聚则民散", "lj2569b-de-ben-cai-mo")
f.line(380, 160, 380, 124, BR, 1.0)
f.line(230, 160, 530, 160, BR, 1.0)
f.dot(380, 160, 4, BR)
f.t(380, 114, "德 · 本", 11, OCH)
f.rect(170, 180, 120, 44, stroke=OCH, fill=P, lw=1.0)
f.t(230, 208, "有人 · 有土", 9, OCH)
f.rect(470, 180, 120, 44, stroke=LG, fill=P, lw=1.0)
f.t(530, 208, "有财 · 有用", 9, LG)
f.t(230, 248, "先慎乎德", 9, LG)
f.t(530, 248, "外本内末则争", 9, LG)
f.t(380, 290, "财聚则民散，财散则民聚", 11, INK)
f.t(380, 320, "言悖而出者，亦悖而入", 9, BR)
f.t(380, 344, "货悖而入者，亦悖而出", 9, BR)
f.concl("不问你来得多快，只问你来路正不正")
f.save(FIG)

# 9 三宝
f = Fig("三块宝：命、善、仁亲", "lj2570b-san-bao")
for i, (a, c, d) in enumerate([("命", "不于常", "天"), ("善", "惟善为宝", "国"), ("仁亲", "不以丧规利", "身")]):
    x = 160 + i * 220
    f.rect(x - 76, 150, 152, 100, stroke=(OCH if i == 2 else BR), fill=P, lw=1.0)
    f.t(x, 186, a, 13, (OCH if i == 2 else INK))
    f.t(x, 212, c, 9, LG)
    f.t(x, 236, d, 8, LG)
f.t(380, 290, "越说越近：天 → 国 → 身", 10, BR)
f.t(380, 320, "没有一个位置是保底的", 9, LG)
f.t(380, 350, "舅犯对秦使：不因丧规利", 9, INK)
f.concl("不在丧事上谋利，这就是仁亲")
f.save(FIG)

# 10 容贤
f = Fig("能容者与不能容者", "lj2571b-qin-shi-rong-xian")
f.rect(90, 140, 220, 190, stroke=OCH, fill=P, lw=1.0)
f.t(200, 130, "能容", 10, OCH)
for i, lab in enumerate(["断断：诚一", "休休：宽大", "如己有之", "如自口出"]):
    f.t(200, 176 + i * 40, lab, 9.5, INK)
f.rect(450, 140, 220, 190, stroke=LG, fill=P, lw=1.0)
f.t(560, 130, "不能容", 10, LG)
for i, lab in enumerate(["媢嫉以恶之", "违之俾不通", "寔不能容", "亦曰殆哉"]):
    f.t(560, 176 + i * 40, lab, 9.5, LG)
f.t(380, 360, "唯仁人为能爱人，能恶人", 10, INK)
f.concl("不是自己不出色，是不许别人出色")
f.save(FIG)

# 11 四失
f = Fig("做了一半，就是没做", "lj2572b-si-shi")
for i, lab in enumerate(["见贤", "举之", "先之"]):
    x = 150 + i * 90
    y = 300 - i * 44
    f.rect(x - 40, y, 80, 32, stroke=(OCH if i == 2 else BR), fill=P, lw=1.0)
    f.t(x, y + 21, lab, 9, (OCH if i == 2 else INK))
f.t(150, 356, "命（慢）：举了不让位", 9, OCH)
for i, lab in enumerate(["见不善", "退之", "远之"]):
    x = 460 + i * 90
    y = 300 - i * 44
    f.rect(x - 44, y, 88, 32, stroke=(OCH if i == 2 else BR), fill=P, lw=1.0)
    f.t(x, y + 21, lab, 9, (OCH if i == 2 else INK))
f.t(470, 356, "过：退了不走远", 9, OCH)
f.t(380, 392, "忠信以得之，骄泰以失之", 9, BR)
f.concl("荐而不让位，等于没荐")
f.save(FIG)

# 12 生财四事
f = Fig("生之众，食之寡，为之疾，用之舒", "lj2573b-sheng-cai-si-shi")
for i, (a, c) in enumerate([("生", "众"), ("食", "寡"), ("为", "疾"), ("用", "舒")]):
    x = 130 + i * 165
    f.rect(x - 50, 150, 100, 86, stroke=BR, fill=P, lw=1.0)
    f.t(x, 190, a, 15, INK)
    f.t(x, 220, c, 13, OCH)
f.t(380, 276, "则财恒足矣", 10, BR)
f.t(380, 310, "仁者以财发身，不仁者以身发财", 10, INK)
f.t(380, 336, "与其有聚敛之臣，宁有盗臣", 9, LG)
f.t(380, 362, "盗臣损财，聚敛之臣损义", 9, BR)
f.concl("财是器，不是的")
f.save(FIG)

print("figs ok")
