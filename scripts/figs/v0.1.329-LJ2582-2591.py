# -*- coding: utf-8 -*-
"""v0.1.329 昏义 图二·义理图 10 幅（760×540）。"""
import sys
S = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, S)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 1 昏礼三重
f = Fig("昏礼不是喜事，是大事", "lj2582b-hun-li-zhi-zhong")
f.rect(320, 200, 180, 80, stroke=BR, fill=P, lw=1.0)
f.t(410, 236, "昏礼", 13, INK)
f.t(410, 262, "合二姓之好", 8, LG)
f.t(410, 150, "上以事宗庙", 10, BR)
f.t(410, 320, "下以继后世", 10, BR)
f.line(410, 168, 410, 194, LG, 0.9)
f.line(410, 286, 410, 308, LG, 0.9)
f.t(180, 240, "五礼", 9.5, OCH)
f.t(180, 264, "皆筵几于庙", 8, LG)
f.t(180, 284, "听命于庙", 8, LG)
f.t(620, 240, "用雁", 9.5, OCH)
f.t(620, 264, "不失节 · 随阳", 8, LG)
f.t(380, 360, "没有一句提到两人相爱——它管的是位置", 9, LG)
f.concl("昏礼不是喜事，是大事")
f.save(FIG)

# 2 亲迎
f = Fig("父亲醮子而命之迎：男先于女", "lj2583b-qin-ying")
for i, (a, c) in enumerate([("父醮子", "替家去迎"), ("奠雁", "手里不是自己的"), ("御轮三周", "做一段便放手")]):
    x = 150 + i * 230
    f.rect(x - 88, 180, 176, 92, stroke=(OCH if i == 2 else BR), fill=P, lw=1.0)
    f.t(x, 216, a, 11, (OCH if i == 2 else INK))
    f.t(x, 246, c, 8.5, LG)
f.t(380, 320, "先俟于门外：先到一步，然后等她", 10, BR)
f.t(380, 350, "一「先」字，此后一生之次序定于此", 9, LG)
f.concl("做一段、放一手、先一步")
f.save(FIG)

# 3 合卺
f = Fig("共牢而食，合卺而酳", "lj2584b-gong-lao-he-jin")
f.path("M300,220 Q400,170 400,240 Q400,300 300,260 Z", stroke=BR, fill=P, lw=1.0)
f.path("M460,220 Q360,170 360,240 Q360,300 460,260 Z", stroke=BR, fill=P, lw=1.0)
f.line(380, 190, 380, 290, LG, 0.6, dash="3 4")
f.t(380, 150, "一瓠剖为两瓢", 10, OCH)
f.t(300, 330, "各执一瓢而酳", 9, LG)
f.t(380, 370, "一片不成器，两片相合才成卺", 10, INK)
f.t(380, 396, "合体，同尊卑——此席无高下", 9, BR)
f.concl("你的那一半，是我的一半")
f.save(FIG)

# 4 四层递推
f = Fig("别 → 义 → 亲 → 正", "lj2585b-jing-shen-er-hou-qin")
for i, (a, c) in enumerate([("男女有别", "各是独立的人"), ("夫妇有义", "有恩有义"), ("父子有亲", "孝慈生"), ("君臣有正", "忠由此推")]):
    x = 110 + i * 170
    f.rect(x - 64, 200, 128, 66, stroke=(OCH if i == 3 else BR), fill=P, lw=1.0)
    f.t(x, 228, a, 10, (OCH if i == 3 else INK))
    f.t(x, 252, c, 7.5, LG)
    if i < 3:
        f.arr(x + 70, 233, x + 98, 233, BR, 0.9)
f.t(380, 150, "敬慎重正，而后亲之：先敬，后亲", 10, BR)
f.t(380, 310, "无敬之亲，久必离异", 9, LG)
f.t(380, 340, "昏礼者，礼之本也", 10, INK)
f.concl("先敬后亲，次序不可倒")
f.save(FIG)

# 5 五字
f = Fig("始 · 本 · 重 · 尊 · 和", "lj2586b-li-zhi-wu-ti")
for i, (a, c) in enumerate([("始", "冠：犹根"), ("本", "昏：犹幹"), ("重", "丧祭：报亲"), ("尊", "朝聘：上下"), ("和", "射乡：乡邻")]):
    x = 90 + i * 145
    f.rect(x - 58, 170, 116, 104, stroke=(OCH if i == 4 else BR), fill=P, lw=1.0)
    f.t(x, 210, a, 15, (OCH if i == 4 else INK))
    f.t(x, 240, c, 8, LG)
f.line(60, 310, 700, 310, BR, 1.0)
f.t(380, 340, "此礼之大体也", 10, INK)
f.t(380, 368, "五个字，五种分量", 9, LG)
f.concl("冠是根，昏是幹")
f.save(FIG)

# 6 三日三步
f = Fig("三日三步：认人 · 做事 · 接位", "lj2587b-san-ri-san-li")
for i, (a, c, d) in enumerate([("第一日", "执笲见舅姑", "认人"), ("第二日", "特豚馈食", "做事"), ("第三日", "飨妇降自阼阶", "接位")]):
    x = 150 + i * 230
    f.rect(x - 92, 180, 184, 110, stroke=(OCH if i == 2 else BR), fill=P, lw=1.0)
    f.t(x, 210, a, 9, LG)
    f.t(x, 240, c, 9.5, INK)
    f.t(x, 268, d, 10, (OCH if i == 2 else BR))
f.t(380, 330, "枣栗取早自谨敬，段脩取断断自修饰", 9, LG)
f.t(380, 358, "姑把阼阶让出来，就是把这个家让出来", 9, BR)
f.concl("顺不是嘴上说的，是端上来的那碗肉")
f.save(FIG)

# 7 妇顺三层
f = Fig("顺舅姑 → 和室人 → 当于夫", "lj2588b-fu-shun-san-shi")
for i, (a, c) in enumerate([("舅姑", "对长辈"), ("室人", "对同辈"), ("夫", "然后才称")]):
    x = 150 + i * 230
    f.ring(x, 200, 52, (OCH if i == 2 else BR), 1.1)
    f.t(x, 196, a, 11, INK)
    f.t(x, 220, c, 7.5, LG)
f.t(380, 300, "成丝麻、布帛之事；审守委积盖藏", 10, BR)
f.t(380, 330, "有产出、守得住，才叫顺", 10, INK)
f.t(380, 360, "妇顺备 → 内和理 → 家可长久", 9, LG)
f.concl("顺是能力，不是姿态")
f.save(FIG)

# 8 四德
f = Fig("先嫁三月：教以妇德、妇言、妇容、妇功", "lj2589b-si-de-zhi-jiao")
for i, (a, c) in enumerate([("妇德", "贞顺"), ("妇言", "辞令"), ("妇容", "婉娩"), ("妇功", "丝麻")]):
    x = 130 + i * 165
    f.rect(x - 62, 180, 124, 86, stroke=BR, fill=P, lw=1.0)
    f.t(x, 214, a, 10.5, INK)
    f.t(x, 242, c, 9, OCH)
f.t(380, 300, "教成，祭之：牲用鱼，芼之以蘋藻", 9.5, BR)
f.t(380, 328, "皆水物、阴类——告事而已，非正祭", 9, LG)
f.t(380, 356, "不是庆典，是向祖先报个到", 9, INK)
f.concl("这门手艺学成了，可以出门了")
f.save(FIG)

# 9 内外两套
f = Fig("内与外：一百二十对一百二十", "lj2590b-nei-wai-liang-tao-guan")
f.rect(70, 150, 260, 180, stroke=BR, fill=P, lw=1.0)
f.t(200, 138, "外治", 10, BR)
for i, lab in enumerate(["六官", "三公", "九卿", "二十七大夫", "八十一元士"]):
    f.t(200, 180 + i * 30, lab, 9, INK)
f.rect(430, 150, 260, 180, stroke=OCH, fill=P, lw=1.0)
f.t(560, 138, "内治", 10, OCH)
for i, lab in enumerate(["六宫", "三夫人", "九嫔", "二十七世妇", "八十一御妻"]):
    f.t(560, 180 + i * 30, lab, 9, INK)
f.t(380, 360, "取其相应，有象大数", 9.5, BR)
f.t(380, 386, "内治，妇学之法也：内政落在教", 9.5, LG)
f.concl("内外是同一件事的两面")
f.save(FIG)

# 10 日月之责
f = Fig("男教不修日食，妇顺不修月食", "lj2591b-ri-yue-zhi-ze")
f.ring(240, 210, 50, BR, 1.2)
f.t(240, 218, "日", 15, BR)
f.ring(430, 210, 46, LG, 1.0)
f.t(430, 218, "月", 13, LG)
f.t(240, 290, "男教不修 → 日为之食", 9, LG)
f.t(430, 290, "妇顺不修 → 月为之食", 9, LG)
f.t(380, 330, "適之言责也：不是天怒，是天讨账", 10, BR)
f.t(380, 358, "素服而修六官六宫之职：把活重干一遍", 9, LG)
f.concl("出了事，先查自己那一摊")
f.save(FIG)

print("figs ok")
