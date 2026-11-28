# -*- coding: utf-8 -*-
import os, sys
SK = os.environ.get("YILI_FIG_SKILL", "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig")
sys.path.insert(0, os.path.join(SK, "scripts"))
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def man(f, x, base, h=34, w=0):
    f.line(x, base, x, base - h, BR, 1.0)
    f.line(x - 9, base - h + 8, x + 9, base - h + 8, BR, 1.0)
    f.dot(x, base - h - 4, 3, INK)


# ---------- 428 甸采流三环 ----------
f = Fig("甸、采、流三环", "lj428b-dian-cai-liu")
f.rect(120, 110, 520, 270, BR, P, 1.0)
f.rect(210, 150, 340, 190, BR, P, 1.0)
f.rect(300, 190, 160, 110, OCH, P, 1.4)
for k in range(12):
    x = 240 + k * 18
    f.line(x, 165, x, 182, LG, 0.8)
for k in range(13):
    f.dot(140 + k * 40, 132, 2, INK)
for k in range(4):
    f.path("M%d,100 Q%d,90 %d,100" % (140 + k * 140, 175 + k * 140, 210 + k * 140), LG, 'none', 0.9)
f.line(90, 410, 690, 410, BR, 1.2)
f.concl("近責其實，遠責其意")

f.save(OUT)

# ---------- 429 三倍为阶 ----------
f = Fig("三倍为阶，共百二十", "lj429b-guan-bai-er-shi")
for i in range(3):
    f.rect(268 + i * 80, 96, 64, 36, BR, P, 1.0)
for i in range(9):
    f.rect(142 + i * 54, 150, 44, 28, BR, P, 0.9)
for r in range(3):
    for c in range(9):
        f.rect(230 + c * 34, 200 + r * 22, 28, 18, BR, P, 0.8)
for r in range(3):
    for c in range(27):
        f.rect(179 + c * 15, 280 + r * 12, 12, 8, BR, P, 0.6)
f.line(380, 132, 380, 292, LINE, 1.0, "6,5")
f.line(80, 340, 700, 340, BR, 1.2)
f.concl("上寡而下眾，任事之實")

f.save(OUT)

# ---------- 430 数同而命不同 ----------
f = Fig("数同而命不同", "lj430b-san-qing-zhi-ming")
rows = (110, 220, 320)
for y in rows:
    for c in range(3):
        f.rect(160 + c * 80, y, 60, 26, BR, P, 1.0)
f.rect(520, 90, 80, 26, BR, P, 1.2)
f.rect(520, 300, 80, 26, BR, P, 1.2)
for c in range(3):
    f.line(220 + c * 80, 123, 520, 105, LG, 0.9, "4,3")
for c in range(2):
    f.line(220 + c * 80, 233, 520, 112, LG, 0.9, "4,3")
f.line(380, 233, 520, 313, LG, 0.9, "4,3")
for c in range(3):
    f.line(220 + c * 80, 333, 520, 313, LG, 0.9, "4,3")
f.line(90, 400, 690, 400, BR, 1.2)
f.concl("數可同，命不可同")

f.save(OUT)

# ---------- 431 三监 ----------
f = Fig("以大夫监方伯", "lj431b-san-jian")
f.rect(250, 200, 260, 150, BR, P, 1.2)
man(f, 380, 350, 60)
for c in range(3):
    f.rect(264 + c * 110, 118, 60, 34, BR, P, 1.0)
    f.line(294 + c * 110, 152, 294 + c * 110, 200, OCH, 1.2)
f.rect(120, 240, 70, 50, BR, P, 1.0)
f.rect(570, 240, 70, 50, BR, P, 1.0)
f.line(190, 265, 250, 265, LG, 0.9, "4,3")
f.line(510, 265, 570, 265, LG, 0.9, "4,3")
f.line(90, 420, 690, 420, BR, 1.2)
f.concl("佐而不代，監而不奪")

f.save(OUT)

# ---------- 432 禄可续，位不可继 ----------
f = Fig("禄可续，位不可继", "lj432b-lu-bu-shi")
f.rect(180, 90, 150, 300, BR, P, 1.1)
for i in range(5):
    f.rect(196, 108 + i * 56, 118, 40, BR, P, 0.9)
f.rect(420, 90, 150, 300, BR, P, 1.1)
f.rect(436, 296, 118, 40, BR, P, 0.9)
f.rect(436, 108, 118, 40, BR, P, 0.7, "4,3")
f.line(370, 90, 370, 230, LINE, 1.0)
f.line(370, 262, 370, 390, LINE, 1.0)
f.line(358, 246, 382, 246, OCH, 1.6)
f.line(80, 410, 690, 410, BR, 1.2)
f.concl("有罪乃奪，賢乃復位")

f.save(OUT)

# ---------- 433 外者世 ----------
f = Fig("外者世，內者待賢", "lj433b-wai-si-ye")
f.rect(120, 320, 120, 90, BR, P, 1.0)
f.rect(145, 270, 70, 50, BR, P, 1.1)
f.rect(300, 320, 120, 90, BR, P, 1.0)
f.rect(325, 270, 70, 50, BR, P, 1.1)
f.line(215, 288, 325, 288, OCH, 1.4)
f.rect(480, 320, 120, 90, BR, P, 1.0)
f.rect(505, 270, 70, 50, BR, P, 0.8, "4,3")
man(f, 630, 410, 44)
f.line(628, 366, 590, 322, LG, 0.9, "4,3")
f.line(90, 410, 660, 410, BR, 1.2)
f.concl("嗣其賢，非徒嗣其位")

f.save(OUT)

# ---------- 434 九命 ----------
f = Fig("加有据，极有限", "lj434b-jiu-ming")
tops = ((130, 300), (270, 260), (410, 220), (550, 180))
for x, top in tops:
    f.rect(x, top, 110, 410 - top, BR, P, 1.0)
    f.rect(x + 30, top - 34, 50, 34, BR, P, 1.1)
f.rect(580, 110, 50, 32, BR, P, 0.8, "4,3")
f.line(90, 410, 700, 410, BR, 1.2)
f.concl("制外之恩，名曰賜")

f.save(OUT)

# ---------- 435 三命 ----------
f = Fig("卿异而大夫同", "lj435b-san-ming")
f.line(140, 340, 660, 340, BR, 1.2)
f.line(120, 130, 120, 340, LINE, 1.0)
groups = ((210, (120, 80)), (370, (96, 60)), (520, (62, 46)))
for x, hs in groups:
    for i, h in enumerate(hs):
        f.line(x + i * 26, 340, x + i * 26, 340 - h, BR, 1.2)
    f.rect(x + 2, 340 - hs[0] - 34, 48, 26, BR, P, 1.0)
f.line(160, 340, 590, 340, OCH, 2.0)
f.concl("命同而位猶有當")

f.save(OUT)

# ---------- 436 四阶 ----------
f = Fig("论、使、爵、禄四阶", "lj436b-lun-bian-ren-jue")
xs = (110, 260, 410, 560)
for x in xs:
    f.rect(x, 300, 100, 100, BR, P, 1.0)
    f.rect(x + 15, 250, 70, 50, BR, P, 1.1)
f.dot(190, 275, 3, INK)
for k in range(2):
    f.line(270, 268 + k * 14, 310, 268 + k * 14, LG, 1.0)
for k in range(3):
    f.line(420, 264 + k * 12, 460, 264 + k * 12, LG, 1.0)
f.rect(583, 268, 24, 16, OCH, P, 1.2)
for x in xs[:3]:
    f.arr(x + 100, 330, x + 148, 330, BR, 1.0)
f.line(80, 420, 700, 420, BR, 1.2)
f.concl("先驗其能，後授其秩")

f.save(OUT)

# ---------- 437 朝市 ----------
f = Fig("賞公于朝，罰公于市", "lj437b-jue-chao-xing-shi")
f.rect(120, 300, 200, 100, BR, P, 1.1)
f.line(120, 300, 320, 300, OCH, 1.4)
man(f, 220, 300, 54)
for i, x in enumerate((150, 190, 250, 290)):
    man(f, x, 420, 34)
f.line(360, 96, 360, 420, LINE, 1.0, "6,5")
for r in range(3):
    for c in range(5):
        f.rect(410 + c * 46, 300 + r * 38, 46, 38, BR, P, 0.8)
man(f, 548, 420, 46)
for x in (430, 470, 600, 630):
    man(f, x, 420, 30)
f.line(80, 420, 690, 420, BR, 1.2)
f.concl("眾見者，慎在授者之心")

f.save(OUT)
print("done")
