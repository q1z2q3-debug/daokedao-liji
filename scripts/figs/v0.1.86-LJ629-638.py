# -*- coding: utf-8 -*-
"""v0.1.86 图二 · 义理图  LJ629-LJ638（月令 九·十九 至 十·八）"""
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


# ---------- 629 四鄙入保 ----------
f = Fig("四鄙入保：民无依则入城", "lj629b-si-bi-ru-bao")
f.rect(250, 180, 260, 150, stroke=BR, fill=P, lw=1.3)
for x, y in ((320, 240), (400, 240), (320, 300), (400, 300)):
    f.dot(x, y, 3.2, INK)
f.arr(150, 240, 244, 240, BR, 1.0)
f.arr(150, 300, 244, 300, BR, 1.0)
f.t(120, 240, "四鄙", 9, BR, 'end')
f.t(380, 356, "都邑之城曰保；象鸟雀之走窜", 9, BR)
f.concl("不问其有无，问其当不当其时")
f.save(OUT)

# ---------- 630 十八日之寄 ----------
f = Fig("土王四季，各十八日", "lj630b-shi-ba-ri")
for i, s in enumerate(("春 90", "夏 90", "秋 90", "冬 90")):
    y = 168 + i * 52
    f.rect(150, y, 330, 24, stroke=BR, fill=P, lw=1.0)
    f.rect(150 + 72 * 3.3, y, 150, 24, stroke=LINE, fill=P, lw=0.7, dash="3,3")
    f.t(150 + 72 * 3.3 + 75, y + 16, "18", 8, LG)
    f.t(140, y + 18, s, 9, LG, 'end')
f.rect(540, 168, 56, 180, stroke=OCH, fill=P, lw=1.3)
f.t(568, 270, "土", 13, INK)
f.t(380, 384, "四时各让十八日与土：四时是气，五行是物", 9, BR)
f.concl("理论上无处的东西，也要给它一个位置")
f.save(OUT)

# ---------- 631 日从黄道 ----------
f = Fig("日从黄道：四季之交", "lj631b-huang-dao")
f.path("M 150 300 Q 380 130 610 300", stroke=BR, lw=1.4)
for x, s in ((210, "春"), (550, "秋")):
    f.ring(x, 262, 5, LG, 1.0)
    f.t(x, 250, s, 9, LG)
f.dot(380, 218, 4.0, OCH)
f.t(380, 196, "此月", 9, OCH)
f.t(380, 340, "星辰游移，日复其常：故四时之交，日从黄道", 9, BR)
f.concl("茂到极处，含秀者不能再藏")
f.save(OUT)

# ---------- 632 犁兼土官 ----------
f = Fig("后土为犁：祝融兼土官", "lj632b-li-jian")
f.rect(150, 200, 110, 120, stroke=BR, fill=P, lw=1.0)
f.rect(310, 180, 140, 150, stroke=OCH, fill=P, lw=1.3)
f.rect(490, 200, 110, 120, stroke=BR, fill=P, lw=1.0)
f.t(205, 250, "祝融", 10, INK)
f.t(380, 250, "犁", 13, INK)
f.t(545, 250, "土官", 10, INK)
f.t(380, 276, "兼", 9, OCH)
f.t(380, 356, "句龙既为社神，则不得又为五祀之神", 9, BR)
f.concl("神不能两属")
f.save(OUT)

# ---------- 633 不取五灵 ----------
f = Fig("五虫之首不取，取常类", "lj633b-bu-qu-wu-ling")
for i in range(5):
    f.dot(200 + i * 60, 200, 3.0, LG)
    f.t(200 + i * 60, 182, ("龙", "凤", "麟", "龟", "圣")[i], 9, LG)
for i in range(6):
    f.dot(180 + i * 58, 290, 3.4, INK)
f.t(380, 262, "五灵之长：不取", 9, LG)
f.t(380, 322, "与鳞羽毛介相似者：所取", 9, BR)
f.line(150, 240, 610, 240, LINE, 1.0)
f.t(380, 364, "瑞者稀，象者常——制度须用常见之物", 9, BR)
f.concl("取常以配时，不取异以骇人")
f.save(OUT)

# ---------- 634 宫数八十一 ----------
f = Fig("五声之数：宫最长", "lj634b-jun-zhi-xiang")
for i, (s, v) in enumerate((("宫", 81), ("商", 72), ("角", 64), ("徵", 54), ("羽", 48))):
    y = 166 + i * 46
    f.rect(150, y, v * 3.3, 22, stroke=OCH if i == 0 else BR, fill=P, lw=1.2 if i == 0 else 1.0)
    f.t(140, y + 16, s, 10, INK, 'end')
    f.t(150 + v * 3.3 + 10, y + 16, str(v), 9, LG, 'start')
f.concl("最浊者为宫，最浊者为君")
f.save(OUT)

# ---------- 635 声应非气应 ----------
f = Fig("四时候气，土独取声", "lj635b-sheng-ying-fei-qi-ying")
f.rect(130, 176, 250, 190, stroke=BR, fill=P, lw=1.0)
f.rect(400, 176, 250, 190, stroke=OCH, fill=P, lw=1.2)
f.t(255, 204, "四时之律：气应", 11, INK)
f.t(525, 204, "土之律：声应", 11, INK)
for i in range(4):
    f.line(160, 240 + i * 28, 350, 240 + i * 28, LINE, 0.9)
f.t(255, 344, "十二月各有候管", 9, LG)
f.t(525, 260, "无专管 → 不能候", 10, BR)
f.t(525, 292, "取黄锺之宫声", 10, BR)
f.t(525, 324, "非候气", 10, OCH)
f.t(380, 396, "多「之宫」二字，问题就从气变成了声", 9, BR)
f.concl("制度的空缺，必须有个交代")
f.save(OUT)

# ---------- 636 生数成数 ----------
f = Fig("土取生数五，不取成数十", "lj636b-sheng-cheng")
for i in range(5):
    f.dot(170 + i * 55, 210, 3.4, INK)
    f.t(170 + i * 55, 240, str(i + 1), 9, LG)
for i in range(5):
    f.dot(320 + i * 55, 300, 3.4, LG)
    f.t(320 + i * 55, 330, str(i + 6), 9, LG)
f.ring(170 + 4 * 55, 210, 11, OCH, 1.2)
f.t(170 + 4 * 55, 186, "五", 10, OCH)
f.t(380, 370, "四时取成数（八七九六），中央取生数（五）", 9, BR)
f.concl("取生数，正取其为本")
f.save(OUT)

# ---------- 637 复穴与霤 ----------
f = Fig("复穴开上取明，雨霤之", "lj637b-fu-xue")
f.path("M 160 300 Q 250 208 340 300", stroke=BR, lw=1.4)
f.path("M 420 300 Q 510 208 600 300", stroke=BR, lw=1.4)
f.line(160, 300, 340, 300, BR, 1.2)
f.line(420, 300, 600, 300, BR, 1.2)
f.dot(250, 232, 3.2, OCH)
f.dot(510, 232, 3.2, OCH)
for x in (250, 510):
    for k in range(3):
        f.line(x - 4 + k * 4, 208 + k * 6, x - 8 + k * 4, 224 + k * 6, OCH, 0.8)
f.t(250, 322, "复：地上累土", 9, LG)
f.t(510, 322, "穴：凿地为坎", 9, LG)
f.t(380, 364, "后人已住屋室，仍称室中为中霤——名比物活得久", 9, BR)
f.concl("一个屋漏之名，成了室中之神")
f.save(OUT)

# ---------- 638 五藏之次 ----------
f = Fig("五祀五藏：尊随时代", "lj638b-wu-cang-zhi-ci")
for i, s in enumerate(("肺", "心", "肝", "脾", "肾")):
    f.rect(300 + i * 34, 190, 28, 120, stroke=BR, fill=P, lw=1.0)
    f.t(314 + i * 34, 322, s, 10, INK)
f.rect(334, 190, 28, 120, stroke=OCH, fill=P, lw=1.4)
f.t(380, 168, "此节心为尊", 9, OCH)
f.t(380, 356, "四时各有其尊，非一尊到底", 9, BR)
f.concl("尊随时代，不尊一物")
f.save(OUT)
