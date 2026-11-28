# -*- coding: utf-8 -*-
import os, sys
SK = os.environ.get("YILI_FIG_SKILL", "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig")
sys.path.insert(0, os.path.join(SK, "scripts"))
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


# ---------- 418 君五等，臣五等 ----------
f = Fig("君五等，臣五等", "lj418b-lu-jue-wu-deng")
f.line(300, 96, 300, 420, LINE, 1.0, "6,5")
for i in range(5):
    y = 104 + i * 60
    f.rect(150, y, 110, 46, BR, P, 1.0)
    f.dot(205, y + 23, 3, INK)
    f.line(120, y + 23, 146, y + 23, LG, 0.9)
for i in range(5):
    y = 104 + i * 60
    f.rect(352, y + 6, 86, 34, BR, P, 1.0)
    f.dot(395, y + 23, 2, INK)
f.line(150, 96, 260, 96, BR, 1.2)
f.line(352, 102, 438, 102, BR, 1.2)
f.line(80, 420, 680, 420, BR, 1.2)
f.concl("禄者錄也，爵者盡也")

f.save(OUT)

# ---------- 419 一等一里数 ----------
f = Fig("一等一里数", "lj419b-tian-fang-qian-li")
f.line(100, 404, 690, 404, BR, 1.2)
f.rect(110, 164, 240, 240, BR, P, 1.1)
f.dot(230, 284, 4, INK)
f.rect(380, 294, 130, 110, BR, P, 1.1)
f.dot(430, 349, 3, INK)
f.dot(458, 349, 3, INK)
f.rect(526, 324, 90, 80, BR, P, 1.1)
f.dot(554, 364, 2, INK)
f.dot(572, 364, 2, INK)
f.dot(590, 364, 2, INK)
f.rect(624, 356, 56, 48, BR, P, 1.1)
f.dot(652, 380, 2, INK)
f.path("M636,352 Q652,326 668,352", BR, 'none', 1.0, "4,3")
f.concl("德不倍者，不异其爵")

f.save(OUT)

# ---------- 420 五等之食 ----------
f = Fig("五等之食，以倍为差", "lj420b-shi-ren-shi-wu-ren")
f.rect(110, 150, 176, 176, BR, P, 1.1)
f.line(198, 150, 198, 326, BR, 0.9)
f.line(110, 238, 286, 238, BR, 0.9)
for cx in (154, 242):
    for cy in (194, 282):
        for k in range(3):
            f.line(cx - 12 + k * 12, cy + 18, cx - 12 + k * 12, cy - 14, LG, 0.8)
ns = (9, 8, 7, 6, 5)
for i, n in enumerate(ns):
    y = 158 + i * 54
    w = 200 - i * 20
    f.line(352, y, 352 + w, y, BR, 1.1)
    for k in range(n):
        f.dot(356 + k * 13, y + 14, 2, INK)
f.line(100, 404, 690, 404, BR, 1.2)
f.concl("下士視上農夫，祿足以代其耕")

f.save(OUT)

# ---------- 421 爵同國卑，爵異爵尊 ----------
f = Fig("爵同国卑，爵异爵尊", "lj421b-wei-dang-zhi-xu")
# 大国:上卿/中卿/下卿/上大夫/下大夫/士 六位
for i in range(6):
    f.rect(120, 100 + i * 42, 96, 32, BR, P, 1.0)
# 次国三卿:当大国中卿、下卿、上大夫
for i, off in enumerate((42, 84, 126)):
    f.rect(320, 100 + off, 96, 32, BR, P, 1.0)
# 小国三卿:当大国下卿、上大夫、下大夫
for i, off in enumerate((84, 126, 168)):
    f.rect(520, 100 + off, 96, 32, BR, P, 1.0)
for off in (42, 84, 126):
    f.line(216, 116 + off, 320, 116 + off, LG, 0.9, "4,3")
for off in (84, 126, 168):
    f.line(416, 116 + off, 520, 116 + off, LG, 0.9, "4,3")
f.line(80, 424, 680, 424, BR, 1.2)
f.concl("爵同則小國在下，爵異則固在上")

f.save(OUT)

# ---------- 422 士分三级 ----------
f = Fig("士分三级，级各占分", "lj422b-san-fen-zhi-ju")
steps = ((120, 200, 150), (250, 262, 150), (380, 324, 150))
for x, top, w in steps:
    f.rect(x, top, w, 424 - top, BR, P, 1.0)
for i, (x, top, w) in enumerate(steps):
    for r in range(3):
        for c in range(3):
            f.dot(x + 40 + c * 34 + i * 12, top + 22 + r * 26, 3, BR)
f.line(100, 424, 680, 424, BR, 1.2)
f.concl("各居其上之三分")

f.save(OUT)

# ---------- 423 九州二百一十国 ----------
f = Fig("九州二百一十国", "lj423b-jiu-zhou-er-bai-yi-shi")
f.rect(228, 82, 344, 344, LINE, 'none', 1.0, "4,4")
cell = 104
x0, y0 = 240, 94
for r in range(3):
    for c in range(3):
        f.rect(x0 + c * cell, y0 + r * cell, cell, cell, BR, P, 1.0)
for r in range(3):
    for c in range(3):
        if (r, c) == (2, 0):
            f.line(x0 + 20, y0 + 2 * cell + 60, x0 + 80, y0 + 2 * cell + 60, LG, 1.0, "5,4")
            continue
        f.dot(x0 + c * cell + cell / 2, y0 + r * cell + cell / 2, 4, INK)
        for k in range(3):
            f.rect(x0 + c * cell + 66 + k * 10, y0 + r * cell + 12, 8, 8, BR, P, 0.8)
f.line(60, 440, 700, 440, LINE, 1.0, "5,4")
f.concl("名山大澤不以封")

f.save(OUT)

# ---------- 424 九十三国 ----------
f = Fig("九十三国，三份一组", "lj424b-xi-nei-jiu-shi-san")
f.rect(140, 100, 420, 300, BR, P, 1.2)
for row, n in ((118, 9), (200, 7), (282, 9)):
    for i in range(n):
        f.rect(160 + i * 44 + (9 - n) * 22, row, 34, 44, BR, P, 1.0)

for i in range(3):
    f.rect(600, 150 + i * 70, 80, 52, BR, P, 1.0)
f.line(80, 430, 700, 430, LINE, 1.0, "5,4")
f.concl("致仕者副之，退者亦有其田")

f.save(OUT)

# ---------- 425 千七百七十三 ----------
f = Fig("总数一千七百七十三", "lj425b-qian-qi-bai-qi-shi-san")
f.rect(120, 110, 320, 290, BR, P, 1.1)
for r in range(6):
    for c in range(6):
        f.dot(150 + c * 52, 140 + r * 48, 3, INK)
f.line(460, 150, 460, 350, BR, 1.2)
for i in range(2):
    f.rect(492, 160 + i * 96, 110, 72, BR, P, 1.0)
    for k in range(3):
        f.dot(516 + k * 30, 196 + i * 96, 3, BR)
f.line(492, 316, 470, 350, LG, 0.9, "4,3")
f.xmark(452, 356, 8, OCH, 1.4)
f.line(80, 420, 700, 420, BR, 1.2)
f.concl("元士、附庸不與")

f.save(OUT)

# ---------- 426 百里供官，千里供御 ----------
f = Fig("近供官，远供御", "lj426b-bai-li-gong-guan")
f.rect(100, 106, 560, 300, BR, P, 1.1)
f.rect(180, 152, 380, 208, BR, P, 1.0)
f.rect(300, 208, 140, 96, BR, P, 1.1)
for k in range(11):
    x = 196 + k * 30
    f.line(x, 316, x, 348, LG, 0.8)
for k in range(14):
    x = 120 + k * 38
    f.line(x, 132, x, 148, LG, 0.8)
f.path("M330,230 L338,230 L338,252 L334,260 L330,252 Z", BR, P, 1.0)
f.path("M424,224 L436,224 L441,258 L419,258 Z", BR, P, 1.0)
f.line(424, 230, 410, 242, BR, 1.0)
f.line(436, 230, 450, 242, BR, 1.0)
f.concl("官卑褻故用近物，御尊重故用遠物")

f.save(OUT)

# ---------- 427 四级层累 ----------
f = Fig("四级层累，终归于二", "lj427b-fang-bo-er-bo")
f.rect(280, 108, 200, 58, BR, P, 1.2)
f.line(380, 108, 380, 166, OCH, 1.6)
f.dot(330, 137, 3, INK)
f.dot(430, 137, 3, INK)
f.rect(180, 226, 130, 44, BR, P, 1.0)
f.rect(400, 226, 130, 44, BR, P, 1.0)
for k in range(5):
    f.dot(206 + k * 22, 248, 2, LG)
for k in range(5):
    f.dot(426 + k * 22, 248, 2, LG)
f.line(245, 226, 330, 166, LG, 0.9)
f.line(465, 226, 430, 166, LG, 0.9)
for gx in (100, 320):
    for i in range(10):
        f.rect(gx + i * 18, 306, 14, 22, BR, P, 0.8)
f.line(190, 306, 245, 270, LG, 0.9)
f.line(410, 306, 465, 270, LG, 0.9)
for gx in (80, 300):
    for i in range(5):
        f.rect(gx + i * 30, 372, 24, 26, BR, P, 0.8)
f.line(155, 372, 190, 328, LG, 0.9)
f.line(375, 372, 410, 328, LG, 0.9)
f.line(60, 430, 700, 430, BR, 1.2)
f.concl("層累而上，終歸於二")

f.save(OUT)
print("done")
