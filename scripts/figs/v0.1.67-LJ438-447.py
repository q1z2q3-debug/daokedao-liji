# -*- coding: utf-8 -*-
import os, sys, math
SK = os.environ.get("YILI_FIG_SKILL", "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig")
sys.path.insert(0, os.path.join(SK, "scripts"))
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def man(f, x, base, h=34, color=BR):
    f.line(x, base, x, base - h, color, 1.0)
    f.line(x - 9, base - h + 8, x + 9, base - h + 8, color, 1.0)
    f.dot(x, base - h - 4, 3, INK)


def sit(f, x, base, color=BR):
    f.line(x, base, x, base - 22, color, 1.0)
    f.line(x - 12, base - 22, x + 8, base - 22, color, 1.0)
    f.dot(x, base - 30, 3, INK)


def cloud(f, cx, cy, w=44):
    f.path("M%.0f,%.0f Q%.0f,%.0f %.0f,%.0f" % (cx - w / 2, cy, cx - w / 4, cy - 12, cx, cy), LG, 'none', 1.0)
    f.path("M%.0f,%.0f Q%.0f,%.0f %.0f,%.0f" % (cx, cy, cx + w / 4, cy - 12, cx + w / 2, cy), LG, 'none', 1.0)


def temple(f, cx, base, w=72, h=56):
    f.line(cx - w / 2, base, cx - w / 2, base - h + 16, BR, 1.1)
    f.line(cx + w / 2, base, cx + w / 2, base - h + 16, BR, 1.1)
    f.path("M%.0f,%.0f L%.0f,%.0f L%.0f,%.0f" % (cx - w / 2 - 8, base - h + 16, cx, base - h, cx + w / 2 + 8, base - h + 16), BR, P, 1.2)


# ---------- 438 聘朝之期 ----------
f = Fig("聘遣使，朝亲行", "lj438b-pin-chao-zhi-qi")
f.line(100, 380, 690, 380, BR, 1.2)
for k in range(15):
    f.line(120 + k * 40, 380, 120 + k * 40, 386, LG, 0.8)
for k in range(14):
    f.dot(120 + k * 40, 358, 2, INK)
    f.line(120 + k * 40, 364, 120 + k * 40, 378, LG, 0.7)
for k in range(4):
    x = 200 + k * 120
    f.rect(x - 12, 314, 24, 24, BR, P, 1.0)
    f.line(x, 338, x, 378, BR, 0.9)
f.rect(566, 288, 80, 92, BR, P, 1.2)
man(f, 606, 380, 52)
f.concl("輕事可頻，重事須親")

f.save(OUT)

# ---------- 439 五年之数 ----------
f = Fig("五年之数，取于天时", "lj439b-wu-nian-xun-shou")
cx, cy, r = 380, 236, 112
f.ring(cx, cy, r, BR, 1.2)
for k in range(5):
    a = 90 + k * 72
    x0 = cx + (r - 6) * math.cos(math.radians(a)); y0 = cy - (r - 6) * math.sin(math.radians(a))
    x1 = cx + (r + 12) * math.cos(math.radians(a)); y1 = cy - (r + 12) * math.sin(math.radians(a))
    f.line(x0, y0, x1, y1, OCH, 1.4)
f.rect(354, 216, 52, 40, BR, P, 1.0)
f.line(96, 150, 172, 150, LG, 1.0)
f.line(120, 166, 148, 166, LG, 0.8)
f.line(590, 150, 730, 150, LG, 1.0)
f.line(614, 166, 706, 166, LG, 0.8)
f.line(120, 400, 660, 400, BR, 1.2)
f.concl("不煩不疏，期合於天")

f.save(OUT)

# ---------- 440 岱宗柴望 ----------
f = Fig("告天、望山川、见诸侯、问百年", "lj440b-dai-zong-chai-wang")
f.path("M110,368 L196,214 L232,272 L268,196 L320,368", BR, P, 1.2)
for k in range(4):
    f.line(268 + k * 6, 190 - k * 12, 274 + k * 6, 182 - k * 12, OCH, 1.2)
f.rect(404, 336, 176, 32, BR, P, 1.0)
f.rect(432, 300, 120, 36, BR, P, 1.0)
f.rect(456, 268, 72, 32, BR, P, 1.0)
man(f, 492, 300, 34)
for x in (440, 480, 520):
    man(f, x, 368, 28)
sit(f, 640, 380)
man(f, 606, 380, 30)
f.line(600, 354, 622, 352, BR, 0.9)
f.concl("先尊後親，先神後人")

f.save(OUT)

# ---------- 441 诗价两观 ----------
f = Fig("诗观其心，价观其欲", "lj441b-shi-jia-liang-guan")
f.rect(120, 186, 128, 132, BR, P, 1.1)
for k in range(9):
    f.line(133 + k * 14, 198, 133 + k * 14, 306, LG, 0.8)
f.line(112, 182, 256, 182, BR, 1.4)
f.line(112, 322, 256, 322, BR, 1.4)
man(f, 180, 380, 48)
f.rect(424, 268, 76, 62, BR, P, 1.3)
f.rect(520, 292, 38, 38, BR, P, 1.0)
for k in range(3):
    for j in range(2):
        f.dot(528 + k * 11, 302 + j * 12, 2, INK)
f.rect(572, 278, 44, 52, BR, P, 1.0)
man(f, 396, 380, 44)
f.line(96, 380, 680, 380, BR, 1.2)
f.concl("聽其自道，觀其自買")

f.save(OUT)

# ---------- 442 考时月同律 ----------
f = Fig("考、定、同、正", "lj442b-kao-shi-yue")
f.rect(356, 168, 28, 152, BR, P, 1.2)
f.line(340, 168, 400, 168, BR, 1.0)
f.line(340, 320, 400, 320, BR, 1.0)
f.line(370, 198, 370, 290, OCH, 1.4)
f.ring(226, 244, 44, BR, 1.0)
for k in range(12):
    a = k * 30
    x0 = 226 + 38 * math.cos(math.radians(a)); y0 = 244 - 38 * math.sin(math.radians(a))
    x1 = 226 + 48 * math.cos(math.radians(a)); y1 = 244 - 48 * math.sin(math.radians(a))
    f.line(x0, y0, x1, y1, LG, 0.8)
f.rect(466, 232, 32, 18, BR, P, 1.0)
f.path("M508,250 L534,250 L530,228 L512,228 Z", BR, P, 1.0)
f.rect(552, 230, 28, 22, BR, P, 1.0)
f.path("M592,236 L600,230 L618,230 L626,236 L632,248 L620,252 L618,264 L600,264 L598,252 L586,248 Z", BR, P, 1.0)
f.line(448, 300, 660, 300, BR, 1.2)
f.concl("正者校而歸正，非改作")

f.save(OUT)

# ---------- 443 四罚一赏 ----------
f = Fig("削、绌、流、讨，赏以地律", "lj443b-si-fa-yi-shang")
f.path("M120,290 L160,224 L200,290", BR, P, 1.1)
f.line(110, 254, 210, 254, BR, 1.3)
temple(f, 300, 290, 62, 58)
f.line(300, 268, 340, 240, BR, 1.3)
man(f, 440, 290, 44)
f.line(464, 290, 540, 290, LG, 1.0, "4,3")
f.rect(560, 258, 118, 32, BR, P, 1.0)
for k in range(4):
    f.rect(566 + k * 28, 246, 20, 12, BR, P, 1.0)
f.line(596, 206, 596, 246, BR, 1.4)
f.path("M596,206 L610,214 L596,222", BR, P, 1.4)
f.line(90, 316, 680, 316, BR, 1.2)
f.rect(288, 344, 128, 66, BR, P, 1.0, "4,3")
f.rect(300, 352, 104, 50, BR, P, 1.0)
f.line(300, 372, 404, 372, BR, 0.8)
f.line(300, 392, 404, 392, BR, 0.8)
f.rect(436, 358, 40, 44, BR, P, 1.0)
f.line(90, 418, 680, 418, BR, 1.2)
f.concl("罰分四等，賞予以地與律")

f.save(OUT)

# ---------- 444 四岳归告 ----------
f = Fig("四岳一周，归告一牛", "lj444b-si-yue-gui-gao")
f.rect(346, 186, 68, 56, BR, P, 1.2)
for x, y in ((200, 266), (560, 266), (380, 136), (380, 330)):
    f.path("M%i,%i L%i,%i L%i,%i" % (x - 30, y, x, y - 34, x + 30, y), BR, P, 1.1)
f.line(352, 200, 232, 254, LG, 0.9, "4,3")
f.line(408, 200, 528, 254, LG, 0.9, "4,3")
f.line(380, 186, 380, 152, LG, 0.9, "4,3")
temple(f, 168, 412, 80, 62)
man(f, 240, 412, 40)
f.rect(504, 388, 64, 24, BR, P, 1.0)
f.rect(484, 392, 20, 18, BR, P, 1.0)
f.line(488, 392, 482, 382, BR, 0.9)
f.line(498, 392, 502, 382, BR, 0.9)
for lx in (512, 532, 556):
    f.line(lx, 412, lx, 422, BR, 0.9)
f.line(80, 412, 660, 412, BR, 1.2)
f.concl("出告歸告，一禮兩端")

f.save(OUT)

# ---------- 445 三告二告 ----------
f = Fig("天子三告，诸侯二告", "lj445b-chu-gao-san-ji")
cloud(f, 300, 130)
f.rect(276, 196, 48, 24, BR, P, 1.0)
f.dot(300, 208, 2, INK)
f.path("M290,196 L296,184 L302,196", BR, P, 1.0)
temple(f, 300, 330, 64, 56)
f.line(300, 142, 300, 192, LG, 0.9, "4,3")
f.line(300, 224, 300, 272, LG, 0.9, "4,3")
cloud(f, 510, 130, 40)
f.line(492, 132, 528, 132, OCH, 1.0, "4,3")
f.rect(486, 196, 48, 24, BR, P, 1.0)
f.dot(510, 208, 2, INK)
temple(f, 510, 330, 64, 56)
f.line(510, 224, 510, 272, LG, 0.9, "4,3")
f.line(410, 96, 410, 360, LINE, 1.0, "6,5")
f.concl("告有次，差有等")

f.save(OUT)

# ---------- 446 无事曰朝 ----------
f = Fig("无事曰朝，考礼正刑一德", "lj447b-wu-shi-yue-chao")
f.line(336, 300, 336, 192, BR, 1.2)
f.line(474, 300, 474, 192, BR, 1.2)
f.path("M314,192 L405,146 L496,192", BR, P, 1.2)
man(f, 405, 300, 54)
for x in (352, 386, 430, 464):
    man(f, x, 388, 28)
f.rect(150, 370, 46, 18, BR, P, 1.0)
f.line(158, 370, 158, 384, LG, 0.8)
f.line(166, 370, 166, 384, LG, 0.8)
f.line(230, 388, 230, 356, BR, 1.2)
f.path("M230,362 L240,368 L230,374", BR, P, 1.2)
f.rect(300, 366, 26, 22, BR, P, 1.0)
cloud(f, 600, 150, 36)
f.line(582, 136, 618, 162, OCH, 1.4)
f.line(90, 388, 680, 388, BR, 1.2)
f.concl("無事之見與有事之會，宜別其名")

f.save(OUT)

# ---------- 447 得其器 ----------
f = Fig("得其器，乃敢为其事", "lj448b-shou-qi-nai-gan")
man(f, 150, 386, 58)
f.line(150, 340, 196, 334, BR, 1.0)
man(f, 640, 386, 58)
f.line(640, 340, 596, 334, BR, 1.0)
f.rect(300, 116, 42, 52, BR, P, 1.1)
f.line(312, 128, 312, 156, LG, 0.9)
f.line(330, 128, 330, 156, LG, 0.9)
f.path("M394,132 L424,132 L428,162 L390,162 Z", BR, P, 1.1)
f.line(428, 146, 448, 146, BR, 1.0)
f.path("M462,116 L492,116 L488,152 L466,152 Z", BR, P, 1.2)
f.line(492, 128, 504, 122, BR, 1.0)
f.line(504, 122, 504, 116, BR, 1.0)
for x in (320, 410, 490):
    f.line(x, 170, x, 300, LG, 0.9, "4,3")
f.path("M286,314 Q320,278 354,314", BR, 'none', 1.2)
f.line(286, 314, 354, 314, LG, 0.9)
f.line(292, 306, 348, 306, BR, 0.9)
f.path("M348,306 L358,306 L350,301", BR, P, 0.9)
f.line(402, 316, 402, 348, BR, 1.2)
f.path("M402,316 L432,316 L428,340 L402,340 Z", BR, P, 1.1)
f.line(402, 328, 396, 328, BR, 1.0)
f.path("M468,304 L480,296 L496,296 L508,304 L504,332 L472,332 Z", BR, P, 1.1)
f.line(480, 296, 480, 288, BR, 1.0)
f.line(496, 296, 496, 288, BR, 1.0)
f.concl("無其器，則其權未生")

f.save(OUT)

# ---------- 446 将出征 ----------
f = Fig("四祭二受一告", "lj446b-jiang-chu-zheng")
cloud(f, 236, 132, 40)
f.rect(352, 138, 46, 22, BR, P, 1.0)
f.path("M358,138 L364,128 L372,138", BR, P, 1.0)
temple(f, 500, 164, 64, 44)
for x in (236, 372, 500):
    f.line(x, 190, x, 218, LG, 0.9, "4,3")
f.line(380, 270, 380, 198, BR, 1.3)
f.path("M380,204 L424,218 L380,232", BR, P, 1.3)
f.path("M348,270 L412,270 L400,256 L360,256 Z", BR, P, 1.0)
f.path("M356,256 L372,248 L392,248 L404,256", BR, 'none', 1.1)
f.line(436, 254, 436, 228, BR, 1.1)
f.path("M424,254 L448,254 L444,232 L428,232 Z", BR, P, 1.0)
f.line(320, 270, 470, 270, BR, 1.1)
f.line(310, 278, 310, 336, LG, 1.0, "4,3")
f.path("M310,340 L305,330 L315,330", BR, 'none', 1.0)
f.line(300, 400, 620, 400, BR, 1.3)
f.line(340, 400, 340, 352, BR, 1.2)
f.line(470, 400, 470, 352, BR, 1.2)
f.path("M322,352 L405,318 L488,352", BR, P, 1.2)
f.rect(348, 366, 74, 14, BR, P, 1.0)
f.line(362, 366, 362, 380, LG, 0.8)
f.line(375, 366, 375, 380, LG, 0.8)
f.rect(516, 374, 84, 14, BR, P, 1.0)
for ex in (532, 560):
    f.line(ex, 374, ex, 360, BR, 1.0)
    f.path("M%.0f,358 Q%.0f,350 %.0f,358" % (ex - 6, ex, ex + 6), BR, 'none', 1.0)
f.concl("出有四告，反有一告")

f.save(OUT)
print("done")
