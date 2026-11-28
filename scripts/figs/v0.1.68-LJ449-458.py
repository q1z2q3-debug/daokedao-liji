# -*- coding: utf-8 -*-
import os, sys
SK = os.environ.get("YILI_FIG_SKILL", "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig")
sys.path.insert(0, os.path.join(SK, "scripts"))
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def man(f, x, base, h=34, color=BR):
    f.line(x, base, x, base - h, color, 1.0)
    f.line(x - 9, base - h + 8, x + 9, base - h + 8, color, 1.0)
    f.dot(x, base - h - 4, 3, INK)


# ---------- 449 四分入物 ----------
f = Fig("四分入物，一为储积", "lj449b-guo-yong-liang-ru")
f.ring(190, 208, 66, BR, 1.3)
f.line(190, 142, 190, 274, BR, 1.0)
f.line(124, 208, 256, 208, BR, 1.0)
for cx, cy in ((156, 174), (224, 174), (156, 242)):
    for k in range(2):
        f.dot(cx - 6 + k * 12, cy, 2.4, INK)
f.path("M224,242 A66,66 0 0 1 256,208", BR, 'none', 1.4, "4,3")
f.line(392, 300, 392, 148, BR, 1.2)
f.line(312, 168, 472, 168, BR, 1.2)
f.line(312, 168, 312, 184, BR, 0.9)
f.line(472, 168, 472, 184, BR, 0.9)
f.path("M290,184 L334,184 L328,196 L296,196 Z", BR, 'none', 1.0)
f.path("M450,184 L494,184 L488,196 L456,196 Z", BR, 'none', 1.0)
f.dot(312, 190, 2.2, INK)
for k in range(3):
    f.dot(462 + k * 9, 190, 2.2, INK)
for k in range(9):
    x = 100 + k * 64
    if k < 6:
        f.rect(x, 378, 46, 26, BR, P, 1.0)
        f.dot(x + 23, 391, 2.2, INK)
    else:
        f.rect(x, 378, 46, 26, LG, P, 0.9, "4,3")
f.line(88, 404, 730, 404, BR, 1.2)
man(f, 700, 404, 44)
f.line(692, 364, 672, 358, BR, 1.0)
f.path("M666,346 L678,358 L662,360 Z", BR, P, 1.0)
f.concl("留一分而后出三分")

f.save(OUT)

# ---------- 450 殡葬之期 ----------
f = Fig("尊者舒，卑者速", "lj450b-bin-zang-zhi-qi")
for x, w, n in ((150, 214, 7), (396, 152, 5), (596, 100, 3)):
    f.rect(x, 196, w, 40, BR, P, 1.1)
    f.rect(x + 8, 202, w - 16, 22, BR, P, 1.0)
    f.line(x + 8, 228, x + w - 8, 228, LG, 0.8)
    for k in range(n):
        f.dot(x + 10 + k * 11, 252, 2.2, INK)
    f.line(x, 264, x + w, 264, BR, 1.3)
    f.line(x + w / 2, 272, x + w / 2, 332, LG, 0.9, "4,3")
f.line(96, 344, 704, 344, BR, 1.3)
f.concl("日随位减，月随日减")

f.save(OUT)

# ---------- 451 三年之丧 ----------
f = Fig("上通下达，葬仪从杀", "lj451b-san-nian-zhi-sang")
f.line(150, 118, 150, 386, BR, 1.4)
f.rect(136, 144, 28, 20, BR, P, 1.0)
f.rect(139, 230, 22, 17, BR, P, 1.0)
f.dot(150, 340, 3, INK)
f.line(122, 154, 136, 154, LG, 0.8)
f.line(122, 238, 139, 238, LG, 0.8)
f.line(122, 340, 136, 340, LG, 0.8)
f.line(524, 262, 524, 380, BR, 1.2)
f.line(608, 262, 608, 380, BR, 1.2)
f.line(512, 262, 620, 262, BR, 1.3)
f.line(548, 268, 548, 306, BR, 0.9)
f.line(584, 268, 584, 306, BR, 0.9)
f.rect(540, 306, 52, 54, BR, P, 1.1)
f.line(548, 330, 584, 330, LG, 0.8)
for k in range(4):
    f.line(524 + k * 10, 244 - k * 3, 532 + k * 10, 252 - k * 3, LG, 1.0)
f.line(474, 380, 704, 380, BR, 1.3)
f.concl("丧期通，葬仪杀")

f.save(OUT)

# ---------- 452 丧祭两从 ----------
f = Fig("一从死，一从生", "lj452b-zang-ji-liang-cong")
f.line(266, 312, 266, 168, BR, 1.2)
f.line(188, 186, 344, 186, BR, 1.2)
f.line(188, 186, 188, 204, BR, 0.9)
f.line(344, 186, 344, 204, BR, 0.9)
f.path("M166,204 L210,204 L202,220 L174,220 Z", BR, 'none', 1.0)
f.rect(174, 208, 30, 12, BR, P, 1.0)
f.path("M322,204 L366,204 L358,220 L330,220 Z", BR, 'none', 1.0)
f.rect(336, 206, 18, 10, BR, P, 1.0)
f.line(340, 216, 340, 224, BR, 0.9)
f.line(352, 216, 352, 224, BR, 0.9)
f.line(90, 336, 700, 336, BR, 1.2)
f.rect(96, 352, 78, 44, BR, P, 1.2)
f.rect(212, 360, 52, 30, BR, P, 1.0)
f.line(174, 375, 212, 375, LG, 1.0, "4,3")
f.xmark(193, 375, 5, OCH, 1.2)
for x in (500, 566, 632):
    f.rect(x, 356, 46, 36, BR, P, 1.0)
    f.dot(x + 23, 374, 2.4, INK)
f.concl("身从其爵，祭从其禄")

f.save(OUT)

# ---------- 453 庙数 ----------
f = Fig("七五三一零", "lj453b-qi-miao-wu-miao")
for i in range(7):
    x = 118 + i * 96
    h = 68 if i == 3 else 56
    f.path("M%.0f,214 L%.0f,214 L%.0f,%i L%.0f,214" % (x - 32, x + 32, x, 214 - h, x), BR, P, 1.1)
    f.line(x - 22, 214, x - 22, 246, BR, 1.0)
    f.line(x + 22, 214, x + 22, 246, BR, 1.0)
f.line(96, 246, 700, 246, BR, 1.3)
for i in range(5):
    f.rect(120 + i * 42, 264, 28, 20, BR, P, 1.0)
for i in range(3):
    f.rect(120 + i * 42, 302, 28, 20, BR, P, 1.0)
f.rect(120, 340, 28, 20, BR, P, 1.0)
f.rect(120, 378, 92, 22, BR, P, 1.0)
f.line(130, 386, 202, 386, LG, 0.8)
f.concl("数随位降，根在太祖")

f.save(OUT)

# ---------- 454 四时祭名 ----------
f = Fig("薄、次第、尝、众", "lj454b-si-shi-ji-ming")
f.rect(200, 130, 360, 280, LG, 'none', 0.9, "5,4")
f.line(380, 130, 380, 410, LINE, 1.0)
f.line(200, 270, 560, 270, LINE, 1.0)
f.ring(380, 270, 24, OCH, 1.3)
f.dot(380, 270, 3, OCH)
for dx in (-10, 0, 10):
    f.path("M%.0f,240 Q%.0f,222 %.0f,212" % (240 + dx * 0.4, 240 + dx, 240 + dx * 1.3), BR, 'none', 1.0)
f.line(230, 240, 254, 240, BR, 0.9)
f.path("M458,216 L486,216 L480,242 L464,242 Z", BR, P, 1.0)
f.line(464, 242, 462, 252, BR, 0.9)
f.line(472, 242, 472, 254, BR, 0.9)
f.line(480, 242, 482, 252, BR, 0.9)
f.line(462, 216, 462, 208, BR, 0.9)
f.line(482, 216, 482, 208, BR, 0.9)
for dx in (-12, 0, 12):
    f.line(250 + dx, 336, 250 + dx * 1.3, 300, BR, 0.9)
    f.dot(250 + dx * 1.5, 296, 2.0, INK)
f.line(232, 338, 268, 338, BR, 0.9)
for k in range(3):
    f.dot(470 + k * 14, 318, 2.2, INK)
f.line(462, 330, 506, 330, LG, 0.9)
f.concl("名从物出，不由历书")

f.save(OUT)

# ---------- 455 祭之界 ----------
f = Fig("一句一界", "lj455b-tian-di-shan-chuan")
f.ring(146, 156, 28, BR, 1.2)
f.rect(196, 128, 52, 52, BR, P, 1.2)
f.line(112, 196, 256, 196, OCH, 1.1)
f.line(112, 200, 256, 200, OCH, 1.1)
f.rect(118, 214, 46, 20, BR, P, 1.0)
f.path("M126,214 L135,204 L146,214", BR, P, 1.0)
f.rect(180, 214, 46, 20, BR, P, 1.0)
for k in range(3):
    f.line(188 + k * 8, 214, 186 + k * 8, 198, BR, 0.9)
f.line(112, 246, 256, 246, OCH, 1.1)
f.line(112, 250, 256, 250, OCH, 1.1)
for k in range(5):
    f.dot(122 + k * 22, 266, 2.4, INK)
f.line(288, 120, 288, 290, LINE, 1.0)
for k in range(5):
    x = 344 + k * 56
    f.path("M%i,196 L%i,158 L%i,196" % (x - 22, x, x + 22), BR, P, 1.0)
f.line(328, 206, 592, 206, BR, 1.1)
for k in range(3):
    f.dot(404 + k * 12, 194, 2.2, INK)
f.line(328, 232, 592, 232, LG, 0.8, "4,3")
for k in range(4):
    x = 344 + k * 56
    f.path("M%i,268 Q%i,254 %i,268" % (x - 20, x, x + 20), BR, 'none', 1.0)
f.line(328, 278, 592, 278, BR, 1.1)
for k in range(2):
    f.dot(436 + k * 12, 290, 2.2, INK)
f.line(300, 306, 640, 306, BR, 1.2)
f.concl("界先于盛")

f.save(OUT)

# ---------- 456 先后之序 ----------
f = Fig("先大先小，序即尊卑", "lj456b-xian-da-xian-xiao")
f.rect(180, 176, 56, 34, BR, P, 1.1)
f.rect(272, 186, 34, 24, BR, P, 1.0)
f.line(150, 240, 350, 240, BR, 0.9)
f.line(160, 240, 296, 240, BR, 0.9)
f.path("M296,240 L288,236 L288,244", BR, 'none', 0.9)
f.rect(180, 300, 34, 24, BR, P, 1.0)
f.rect(250, 290, 56, 34, BR, P, 1.1)
f.line(150, 354, 350, 354, BR, 0.9)
f.line(340, 354, 204, 354, BR, 0.9)
f.path("M204,354 L212,350 L212,358", BR, 'none', 0.9)
f.line(150, 268, 350, 268, LINE, 1.0, "6,4")
f.line(96, 400, 664, 400, BR, 1.3)
f.concl("天子先大，诸侯先小")

f.save(OUT)

# ---------- 457 牢与荐 ----------
f = Fig("牢有等，荐有时，杀有故", "lj457b-tai-lao-jian-xin")
for i, (x, ln) in enumerate(((150, 8), (330, 26), (520, 50))):
    f.path("M%i,208 L%i,208 L%i,168 L%i,168 L%i,208" % (x - 30, x + 34, x + 24, x - 20, x - 30), BR, P, 1.0)
    f.line(x - 20, 168, x - 30, 150, BR, 1.0)
    f.line(x + 24, 168, x + 34, 150, BR, 1.0)
    f.line(x - 30, 150, x - 30 + ln, 140, BR, 1.0)
    f.line(x + 34, 150, x + 34 + ln, 140, BR, 1.0)
    f.dot(x - 8, 186, 2.2, INK)
    f.dot(x + 14, 186, 2.2, INK)
    f.line(x - 30, 216, x + 40, 216, LG, 1.0)
f.line(126, 246, 606, 246, BR, 1.1)
f.rect(126, 262, 96, 62, BR, P, 1.0)
f.rect(242, 262, 96, 62, BR, P, 1.0)
f.rect(358, 262, 96, 62, BR, P, 1.0)
f.rect(474, 262, 96, 62, BR, P, 1.0)
for k in range(3):
    f.line(140 + k * 5, 274, 142 + k * 5, 302, LG, 1.0)
f.ring(178, 296, 8, BR, 0.9)
f.line(256, 274, 258, 302, BR, 0.9)
f.path("M282,296 Q300,282 318,296", BR, 'none', 1.0)
f.path("M318,296 L326,290 L322,300", BR, 'none', 1.0)
for k in range(3):
    f.line(372 + k * 6, 274, 374 + k * 6, 300, LG, 1.0)
f.rect(406, 286, 34, 18, BR, P, 1.0)
f.line(412, 304, 412, 312, BR, 0.9)
f.line(432, 304, 432, 312, BR, 0.9)
for k in range(3):
    f.line(488 + k * 6, 274, 490 + k * 6, 302, LG, 1.0)
f.path("M524,292 Q540,278 556,292", BR, 'none', 1.0)
f.path("M556,292 L566,286", BR, 'none', 1.0)
f.line(126, 246, 126, 258, BR, 0.9)
f.line(606, 246, 606, 258, BR, 0.9)
f.line(96, 356, 700, 356, BR, 1.2)
f.concl("有田则祭，无田则荐")

f.save(OUT)

# ---------- 458 取民之度 ----------
f = Fig("五不，一不过", "lj458b-gong-tian-jie")
f.rect(110, 140, 150, 150, BR, P, 1.1)
for k in (1, 2):
    f.line(110 + k * 50, 140, 110 + k * 50, 290, BR, 0.9)
    f.line(110, 140 + k * 50, 260, 140 + k * 50, BR, 0.9)
f.rect(160, 190, 50, 50, OCH, 'none', 1.4)
f.dot(184, 236, 2.6, BR)
f.line(178, 232, 176, 206, BR, 0.9)
f.line(190, 232, 192, 206, BR, 0.9)
f.rect(98, 128, 174, 174, LG, 'none', 0.9, "5,4")
f.line(320, 290, 320, 180, BR, 1.3)
f.line(384, 290, 384, 180, BR, 1.3)
f.line(312, 180, 392, 180, BR, 1.3)
man(f, 352, 290, 28)
f.rect(396, 268, 34, 22, BR, P, 1.0)
f.ring(413, 279, 13, LG, 0.9)
f.xmark(413, 279, 6, OCH, 1.2)
f.rect(500, 176, 112, 112, BR, P, 1.1)
f.line(548, 214, 548, 252, BR, 1.2)
f.line(534, 228, 562, 228, BR, 1.1)
f.line(538, 242, 558, 242, BR, 1.0)
f.dot(548, 234, 2.2, OCH)
man(f, 168, 372, 30)
for k in range(3):
    f.line(210 + k * 16, 372, 210 + k * 16, 350, BR, 1.1)
f.line(96, 372, 690, 372, BR, 1.3)
f.concl("取有上限，力有定数")

f.save(OUT)
print("done")
