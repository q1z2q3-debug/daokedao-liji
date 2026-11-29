# -*- coding: utf-8 -*-
"""v0.1.85 图二 · 义理图  LJ619-LJ628（月令 九·九 至 九·十八）"""
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


# ---------- 619 为其未坚刃 ----------
f = Fig("未坚则禁：时禁非永禁", "lj619b-wei-jian-ren")
f.line(130, 250, 650, 250, BR, 1.2)
f.rect(150, 242, 200, 18, stroke=BR, fill=P, lw=1.0, dash="5,4")
f.rect(350, 242, 300, 18, stroke=BR, fill=P, lw=1.0)
f.t(250, 226, "此月 · 木方盛", 9, OCH)
f.t(500, 226, "仲冬斩阳木 / 仲夏斩阴木", 9, LG)
f.t(250, 282, "未坚刃：不可取", 9, BR)
f.t(500, 282, "既坚刃：可取", 9, BR)
f.t(390, 330, "行木者先看，然后下禁——禁令要有眼", 9, LG)
f.concl("凡「毋」之文，先问其时，再问其义")
f.save(OUT)

# ---------- 620 土将用事气欲静 ----------
f = Fig("金火之间：土之位在建未", "lj620b-tu-jiang-yong-shi")
f.ring(190, 250, 54, BR, 1.3)
f.ring(380, 250, 54, OCH, 1.6)
f.ring(570, 250, 54, BR, 1.3)
f.t(190, 256, "火", 13, INK)
f.t(380, 256, "土", 13, INK)
f.t(570, 256, "金", 13, INK)
f.arr(248, 250, 318, 250, BR, 1.1)
f.arr(438, 250, 508, 250, BR, 1.1)
f.t(190, 182, "夏", 9, LG)
f.t(380, 182, "建未之月", 9, LG)
f.t(570, 182, "秋", 9, LG)
f.t(380, 330, "土寄王四季，而本位在火金之间：故气欲静", 9, BR)
f.t(380, 356, "欲者，将然而未定——所顺者在其将成未成之际", 9, LG)
f.concl("气欲静，故凡动者皆禁")
f.save(OUT)

# ---------- 621 何谓大事 ----------
f = Fig("大事不在规模，在「有为」", "lj621b-da-shi-wei-he")
f.rect(150, 150, 460, 180, stroke=BR, fill=P, lw=1.2)
f.t(380, 178, "大事：兴徭役以有为", 11, OCH)
for i, s in enumerate(("兴土功", "合诸侯", "起兵动众")):
    f.rect(172 + i * 148, 240, 128, 56, stroke=BR, fill=P, lw=1.0)
    f.t(236 + i * 148, 274, s, 10, INK)
f.t(380, 366, "三件是列事，此句是立义：义一而事万", 9, BR)
f.concl("愈到根本处，话说得愈简")
f.save(OUT)

# ---------- 622 神农是土神 ----------
f = Fig("神农：土神，非炎帝", "lj622b-shen-nong-shi-tu-shen")
f.rect(170, 176, 180, 140, stroke=BR, fill=P, lw=1.0)
f.rect(410, 176, 180, 140, stroke=LINE, fill=P, lw=1.0)
f.t(260, 268, "神农", 15, INK)
f.t(500, 268, "炎帝", 15, LG)
f.t(260, 300, "土神 · 主稼穑", 9, BR)
f.t(500, 300, "人帝（蔡义）", 9, LG)
f.gap(380, 200, 380, 296, 10)
f.t(380, 336, "疏断「蔡氏云神农则炎帝，非郑义也」", 9, OCH)
f.t(380, 362, "土神能吐生万物，成其农事，故曰神农", 9, BR)
f.concl("同名异指，须看上下文脉络才定得下")
f.save(OUT)

# ---------- 623 干地即干天 ----------
f = Fig("干地即干天", "lj623b-gan-di-gan-tian")
f.rect(140, 176, 480, 40, stroke=BR, fill=P, lw=1.0)
f.rect(140, 292, 480, 40, stroke=BR, fill=P, lw=1.0)
f.t(380, 202, "天 → 泽（雨潦）", 11, INK)
f.t(380, 318, "地 → 含养万物", 11, INK)
f.line(380, 216, 380, 292, LINE, 1.0)
f.line(380, 238, 380, 264, OCH, 1.3)
f.t(404, 258, "受", 9, OCH, 'start')
f.t(380, 356, "地之泽受之于天：动地者，实是动天之所授", 9, BR)
f.concl("动其一端，即犯其全体")
f.save(OUT)

# ---------- 624 润溽 ----------
f = Fig("溽：水之入与暑之蒸", "lj624b-run-ru-wei-tu-shi")
f.rect(200, 160, 360, 200, stroke=BR, fill=P, lw=1.2)
f.rect(224, 190, 312, 56, stroke=BR, fill=P, lw=0.9)
f.rect(224, 266, 312, 56, stroke=BR, fill=P, lw=0.9)
f.t(380, 224, "润：水之入", 11, INK)
f.t(380, 300, "溽：暑之蒸", 11, INK)
f.t(380, 382, "二者相合，才有「溽」这一种特殊的难受", 9, BR)
f.concl("湿与热相合，生出第三种品格")
f.save(OUT)

# ---------- 625 先火后水 ----------
f = Fig("芟、烧、渍：三步各一用", "lj625b-xian-huo-hou-shui")
for i, (s, d) in enumerate((("芟", "去其茎"), ("烧", "焚根株与种"), ("渍", "壅水闷其根"))):
    f.rect(150 + i * 160, 200, 140, 110, stroke=BR, fill=P, lw=1.0)
    f.t(220 + i * 160, 240, s, 14, INK)
    f.t(220 + i * 160, 272, d, 9, LG)
f.arr(292, 255, 308, 255, BR, 1.0)
f.arr(452, 255, 468, 255, BR, 1.0)
f.t(380, 350, "五月夏至芟而暴之，六月烧之，雨后渍之——四字之下有数月之工", 9, BR)
f.concl("术是一套配比，不是一招")
f.save(OUT)

# ---------- 626 粪美互文 ----------
f = Fig("粪美互文：一句话的两种读法", "lj626b-fen-mei-hu-wen")
f.line(215, 195, 545, 305, BR, 1.3)
f.line(545, 195, 215, 305, BR, 1.3)
f.t(215, 186, "粪", 12, INK)
f.t(545, 186, "田畴", 12, INK)
f.t(215, 328, "土彊", 12, INK)
f.t(545, 328, "美", 12, INK)
f.dot(380, 250, 4, OCH)
f.t(380, 372, "亦可美田畴、粪土彊——省文，读者自能以类相推", 9, BR)
f.concl("互文是省笔，不知其例则读死")
f.save(OUT)

# ---------- 627 未属巽 ----------
f = Fig("未属巽，辰在巽位", "lj627b-wei-shu-xun")
f.line(110, 260, 660, 260, BR, 1.2)
zhi = "子丑寅卯辰巳午未申酉戌亥"
for i, ch in enumerate(zhi):
    x = 130 + i * 45
    f.dot(x, 260, 2.6, LG)
    f.t(x, 288, ch, 10, BR)
f.ring(130 + 4 * 45, 260, 12, OCH, 1.3)
f.ring(130 + 7 * 45, 260, 12, OCH, 1.3)
f.t(130 + 4 * 45, 226, "辰", 10, OCH)
f.t(130 + 7 * 45, 226, "未", 10, OCH)
f.t(380, 336, "巽主辛丑未；辰又在巽位——二气同处而争其序", 9, BR)
f.concl("其害在混，不在克")
f.save(OUT)

# ---------- 628 奎为沟渎 ----------
f = Fig("两条水路凑在一处", "lj628b-kui-wei-gou-du")
f.rect(286, 150, 60, 110, stroke=BR, fill=P, lw=1.0)
f.rect(414, 150, 60, 110, stroke=BR, fill=P, lw=1.0)
f.t(316, 142, "奎（沟渎之气）", 9, LG)
f.t(444, 142, "此月大雨", 9, LG)
f.arr(316, 264, 316, 292, BR, 1.0)
f.arr(444, 264, 444, 292, BR, 1.0)
f.rect(180, 298, 400, 34, stroke=OCH, fill=P, lw=1.2)
f.t(380, 322, "高下皆水", 11, INK)
f.t(380, 366, "写灾不写大，写它及于不该及之处", 9, BR)
f.concl("灾常是叠加，不是单一")
f.save(OUT)
