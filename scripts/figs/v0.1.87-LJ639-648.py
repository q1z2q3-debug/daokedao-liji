# -*- coding: utf-8 -*-
"""v0.1.87 图二 · 义理图  LJ639-LJ648（月令 十·九 至 十一·九）"""
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


# ---------- 639 器圜以闳 ----------
f = Fig("器圜以闳：覆与不足", "lj639b-qi-yuan-yi-hong")
f.ring(250, 262, 84, BR, 1.3)
f.rect(430, 178, 168, 168, stroke=BR, fill=P, lw=1.3)
f.t(250, 266, "圜", 15, INK)
f.t(514, 266, "方", 15, INK)
for x, y in ((430, 178), (598, 178), (430, 346), (598, 346)):
    f.xmark(x, y, 6, LG)
f.t(250, 372, "无所不覆", 9, BR)
f.t(514, 372, "四角不到", 9, BR)
f.t(380, 400, "方则有所不足，圜则无所不覆", 9, LG)
f.concl("礼器不是用具，是德之形状")
f.save(OUT)

# ---------- 640 三句定天 ----------
f = Fig("日在翼，昏建星中，旦毕中", "lj640b-san-ju-ding-tian")
rows = (("日", "翼", "日躔"), ("昏", "建星", "初昏中星"), ("旦", "毕", "平旦中星"))
for i, (a, b, c) in enumerate(rows):
    y = 152 + i * 62
    f.rect(220, y, 320, 26, stroke=BR, fill=P, lw=1.0)
    f.t(200, y + 18, a, 11, INK, 'end')
    f.t(380, y + 18, b, 11, INK)
    f.t(560, y + 18, c, 9, LG, 'start')
f.t(380, 356, "三者合起来，才定得住一个月的天象", 9, BR)
f.concl("单举其一，皆不足")
f.save(OUT)

# ---------- 641 改而新 ----------
f = Fig("万物肃然改更，秀实新成", "lj641b-gai-er-xin")
f.line(140, 300, 620, 300, BR, 1.2)
f.dot(180, 300, 4.0, LG)
f.dot(580, 300, 4.0, INK)
f.t(180, 332, "旧：待改", 9, LG)
f.t(580, 332, "新：已成", 9, INK)
f.line(330, 268, 330, 300, LINE, 0.9, "4,4")
f.line(430, 268, 430, 300, LINE, 0.9, "4,4")
f.t(380, 250, "肃然", 12, OCH)
f.t(380, 360, "先改，后新，中间一个肃然", 9, BR)
f.concl("成熟不是长大，是定形")
f.save(OUT)

# ---------- 642 摧收二字 ----------
f = Fig("蓐收：摧辱而收敛", "lj642b-cui-shou-er-zi")
f.t(380, 150, "摧", 14, OCH)
f.arr(380, 168, 380, 226, BR, 1.0)
f.t(430, 204, "压而屈之", 9, LG)
f.t(380, 262, "收", 14, OCH)
f.arr(380, 284, 380, 340, BR, 1.0)
f.t(430, 318, "收而藏之", 9, LG)
f.t(380, 376, "神名是一句压缩的时令", 9, BR)
f.concl("名字里藏着季节对万物做的事")
f.save(OUT)

# ---------- 643 浅毛与深毛 ----------
f = Fig("虎豹恒浅毛，狐貉生旃毛", "lj643b-qian-mao-yu-shen-mao")
f.line(260, 326, 260, 190, BR, 1.3)
f.line(460, 326, 460, 190, BR, 1.3)
for k in range(3):
    f.line(252 + k * 8, 190, 249 + k * 8, 206, LG, 0.9)
for k in range(4):
    f.line(450 + k * 7, 190, 446 + k * 7, 232, BR, 0.9)
    f.line(450 + k * 7, 200, 447 + k * 7, 222, BR, 0.8)
f.t(260, 326, "浅：不足蔽", 9, LG)
f.t(460, 326, "深：足备寒", 9, BR)
f.t(380, 360, "同在秋前，取象各有所当", 9, BR)
f.concl("毛不是毛，是一件提前备好的寒衣")
f.save(OUT)

# ---------- 644 商乱则陂 ----------
f = Fig("商数七十二，浊次宫", "lj644b-shang-luan-ze-po")
f.rect(150, 180, 320, 38, stroke=BR, fill=P, lw=1.2)
f.t(310, 205, "宫 81（君）", 10, INK)
f.path("M 150 292 L 470 250 L 470 290 L 150 332", stroke=OCH, fill=P, lw=1.2)
f.t(310, 306, "商 72（臣）· 浊次宫", 9, INK)
f.t(380, 366, "商乱则陂，其宫坏：乱从次尊处起", 9, BR)
f.concl("乱从次尊处起，而伤及最尊者")
f.save(OUT)

# ---------- 645 分母亦三分 ----------
f = Fig("一寸为七百二十九分", "lj645b-fen-mu-yi-san")
for i in range(3):
    f.rect(180 + i * 56, 220, 50, 70, stroke=BR, fill=P, lw=1.0)
f.t(303, 212, "243", 9, LG)
f.arr(360, 255, 404, 255, BR, 1.0)
f.rect(420, 200, 110, 110, stroke=OCH, fill=P, lw=1.3)
f.t(475, 264, "729", 14, OCH)
f.t(380, 350, "因为要三分，所以一寸的份数也必须三分", 9, BR)
f.concl("古人算律，也在算单位本身")
f.save(OUT)

# ---------- 646 生成为两身份 ----------
f = Fig("生数四，成数九", "lj646b-sheng-cheng-liang-shen")
f.line(150, 268, 610, 268, BR, 1.2)
for i in range(10):
    x = 170 + i * 46
    f.dot(x, 268, 3.2, OCH if i == 8 else INK)
f.t(300, 302, "生：一至五", 9, LG)
f.t(480, 302, "成：六至十", 9, BR)
f.t(170, 330, "1", 8, LG)
f.t(538, 330, "10", 8, LG)
f.t(538, 240, "九", 10, OCH)
f.t(380, 372, "四时取成，土取生——用须已成，本在于生", 9, BR)
f.concl("九不是最大的数，是成了的数")
f.save(OUT)

# ---------- 647 肝为尊 ----------
f = Fig("五藏之中，肝为尊", "lj647b-gan-wei-zun")
for i, s in enumerate(("肺", "心", "肝", "脾", "肾")):
    y = 148 + i * 46
    f.rect(230, y, 200, 28, stroke=OCH if i == 2 else BR, fill=P, lw=1.4 if i == 2 else 1.0)
    f.t(330, y + 19, s, 11, INK)
f.t(444, 167, "最前", 8, LG, 'start')
f.t(444, 355, "最后", 8, LG, 'start')
f.t(330, 400, "上下皆有藏，故为之中", 9, BR)
f.concl("以结构定位置，不以名义定位置")
f.save(OUT)

# ---------- 648 鹰祭鸟 ----------
f = Fig("鹰乃祭鸟，用始行戮", "lj648b-ying-ji-niao")
f.path("M 380 156 L 316 236 L 444 236 Z", stroke=BR, fill=P, lw=1.3)
f.t(380, 218, "鹰", 10, INK)
for x in (200, 268, 336):
    f.dot(x, 292, 3.4, INK)
f.line(180, 316, 356, 316, LINE, 0.9)
f.t(268, 338, "陈而不食：示有先", 9, BR)
f.t(380, 372, "祭的意义是不即食；戮的意义是不必尽", 9, BR)
f.concl("有先，即为祭")
f.save(OUT)
