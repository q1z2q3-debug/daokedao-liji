# -*- coding: utf-8 -*-
"""图一·故事图 补绘 第 02 批（课 58–69）。一案三进，器不过四，一注一赭。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import (t, vs, ln, rc, p, dot, ring, hatch, shade, table, mat, door, wall, steps, shelf,
                 dou, gui, zu, jue, yu, slips, board, ju, zhang, guan, ji, bo, kuai, sealclay, spool,
                 comb, base, save, PAPER, INK, OCH, BR, LG, LINE)

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"


LAST = {}


def base(no, title, sub, concl, note="", inset=""):
    LAST[no] = concl
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">',
         rc(0.5, 0.5, 759, 399, PAPER, BR, 0.9),
         rc(14, 14, 732, 372, "none", LINE, 0.6),
         t(380, 44, title, 13.8)]
    lines = [sub] if len(sub) <= 16 else [sub[:16], sub[16:32]]
    for i, L in enumerate(lines):
        o.append(t(380, 66 + i * 15, L, 8.4, LG))
    if inset:
        o.append(vs(714, 120, inset, 7.4, BR, 15))
    if note:
        o.append(t(380, 92, note, 7.0, LG))
    return o




def put(no, o):
    o = [x for x in o if x]
    o += [ln(250, 372, 510, 372, None, 0.5, LINE), t(380, 356, LAST.get(no, ""), 8.6, INK), "</svg>"]
    open(os.path.join(OUT, "lj%03da-tu1.html" % no), "w", encoding="utf-8").write("\n".join(o))


def wire(no, key=None):
    """把课稿里的图一占位换成 story 引用"""
    import re, glob
    f = glob.glob("book/LJ%03d-*.md" % no)[0]
    s = open(f, encoding="utf-8").read()
    key = key or ("lj%03da-tu1" % no)
    ttl = re.search(r"^# (.+)$", s, re.M).group(1).strip()
    s2 = re.sub(r'<div class="ph">图一[^<]*</div>', "{{story:%s|图一 · %s}}" % (key, ttl), s, count=1)
    if s2 == s:
        print("WARN no placeholder", no)
    open(f, "w", encoding="utf-8").write(s2)


def bowlw(x, y, w=60, s=1.0, notch=0, leaves=0):
    """宽口大器／羹器"""
    o = p("M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" % (x - w / 2, y - 16 * s, x, y + 4 * s, x + w / 2, y - 16 * s), PAPER, INK, 1.1)
    o += ln(x - w / 2, y - 16 * s, x + w / 2, y - 16 * s, None, 1.1, INK)
    # 双耳
    o += p("M%.1f,%.1f q%.1f,%.1f %.1f,%.1f" % (x - w / 2 + 4, y - 14 * s, -7 * s, 3 * s, 2 * s, 7 * s), stroke=INK, sw=0.9)
    o += p("M%.1f,%.1f q%.1f,%.1f %.1f,%.1f" % (x + w / 2 - 4, y - 14 * s, 7 * s, 3 * s, -2 * s, 7 * s), stroke=INK, sw=0.9)
    if notch:
        o += p("M%.1f,%.1f q%.1f,%.1f %.1f,%.1f" % (x - 6, y - 16 * s, 8 * s, 5 * s, 18 * s, 1 * s), stroke=LINE, sw=0.8)
    for i in range(leaves):
        xx = x - 10 + i * 9
        o += p("M%.1f,%.1f q%.1f,%.1f %.1f,0" % (xx, y - 14 * s, 4, -3, 7), stroke=BR, sw=0.8)
    o += hatch(x - w / 2 + 6, y + 6 * s, w - 12, 7, 3)
    return o


def dish(x, y, w=34, s=1.0):
    o = p("M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" % (x - w / 2, y - 8 * s, x, y + 2 * s, x + w / 2, y - 8 * s), PAPER, INK, 1.0)
    o += ln(x - w / 2, y - 8 * s, x + w / 2, y - 8 * s, None, 1.0, INK)
    return o


def kuai_small(x, y, s=1.0):
    return (rc(x - 15 * s, y - 12 * s, 30 * s, 12 * s, PAPER, BR, 0.9)
            + ln(x - 15 * s, y - 8 * s, x + 15 * s, y - 8 * s, None, 0.4, LINE)
            + hatch(x - 15 * s, y + 1, 30 * s, 6, 4))


def chopsticks(x, y, l=44, s=1.0):
    return (ln(x - l / 2, y, x + l / 2, y - 3, None, 1.4, BR)
            + ln(x - l / 2, y + 3 * s, x + l / 2, y, None, 1.4, BR)
            + dot(x + l / 2, y - 3, 1.6, OCH))


def bi_spoon(x, y, s=1.0):
    o = p("M%.1f,%.1f q%.1f,%.1f %.1f,0 q%.1f,%.1f %.1f,0 Z" % (
        x - 10 * s, y - 4 * s, 4 * s, -8 * s, 10 * s, 5 * s, 8 * s, 10 * s), PAPER, INK, 1.0)
    o += ln(x + 8 * s, y - 7 * s, x + 42 * s, y - 15 * s, None, 1.0, OCH)
    return o


def clot(x, y, s=1.0):
    """一撮（饭粒／肉末／弃饭）"""
    o = []
    for dx, dy, r in [(-5, 0, 1.6), (-1, -2, 1.4), (3, 0, 1.7), (7, -1, 1.2), (1, 2, 1.3)]:
        o.append(dot(x + dx * s, y + dy * s, r * s, INK, 0.55))
    return "".join(o)


def tuan(x, y, s=1.0):
    return (p("M%.1f,%.1f q%.1f,%.1f %.1f,0 q%.1f,%.1f 0,%.1f q%.1f,%.1f %.1f,-%.1f Z" % (
        x - 8 * s, y, 3 * s, -8 * s, 8 * s, 6 * s, 4 * s, 0, 8 * s, -6 * s, 4 * s, -4 * s), PAPER, OCH, 1.0)
        + dot(x - 3 * s, y - 5 * s, 0.9, "none").replace("/>", ' stroke="%s" stroke-width="0.5"/>' % OCH))


def meat_row(x, y, n=3, s=1.0):
    o = []
    for i in range(n):
        o.append(rc(x - 16 * s + i * 11 * s, y - 6 * s, 9 * s, 6 * s, PAPER, OCH, 0.8, 1))
    return "".join(o)


def shoulder(x, y, s=1.0):
    o = p("M%.1f,%.1f q%.1f,%.1f %.1f,0 q%.1f,%.1f 0,%.1f Z" % (
        x - 14 * s, y - 6 * s, 3 * s, -10 * s, 14 * s, 6 * s, 5 * s, 5 * s), PAPER, OCH, 1.0)
    o += ring(x + 10 * s, y - 12 * s, 3.4 * s, 0.8, INK)
    return o


# ---------- 58 脍炙处外，醯酱处内 ----------
o = base(58, "脍炙处外，醯酱处内", "三进：酱在内，脍炙居中，烝葱在外；壶盂在右。", "味有远近，礼有内外", "", "三进")
o += [wall(70, 660, 320, 74), table(160, 620, 284)]
o += [dou(250, 246, 0.9), p("M%.1f,%.1f l8,-6" % (247, 236), stroke=OCH, sw=1.0)]
o += [t(250, 232, "内：醯酱", 6.6, LG)]
o += [dou(200, 270, 0.95), dou(300, 270, 0.95)]
o += [t(250, 300, "脍 · 炙", 6.6, LG)]
o += [dou(390, 284, 1.0)]
o += [ln(380, 272, 396, 271, None, 0.9, BR), ln(384, 275, 400, 274, None, 0.9, BR)]
o += [t(390, 306, "外：烝葱", 6.6, LG)]
o += [rc(500, 244, 22, 40, PAPER, INK, 1.0, 5), ln(500, 242, 522, 242, None, 1.4, OCH)]
o += [t(510, 232, "壶", 6.6, LG)]
o += [yu(580, 284, 0.95, water=True)]
o += [t(580, 306, "盂浆", 6.6, LG)]
put(58, o)

# ---------- 59 以脯脩置者 ----------
o = base(59, "以脯脩置者", "束脩横陈：一端屈折，一端薄削；两道绳束其腰。", "束而后执，敬在其中", "", "束脩")
o += [wall(70, 660, 320, 70), table(160, 600, 280)]
o += [p("M160,272 C200,258 236,258 262,264 C300,272 330,258 360,262", stroke=BR, sw=2.2)]
o += [p("M360,262 C392,266 404,252 416,248", stroke=BR, sw=2.0)]
o += [ln(236, 258, 236, 276, None, 0.9, OCH), ln(300, 262, 300, 280, None, 0.9, OCH)]
o += [dot(236, 258, 1.6, OCH), dot(300, 262, 1.6, OCH)]
o += [t(300, 306, "束脩 · 两道绳", 6.8, LG)]
o += [rc(514, 250, 20, 32, PAPER, INK, 1.0, 4), ln(514, 248, 534, 248, None, 1.4, OCH)]
o += [t(524, 306, "小壶", 6.6, LG)]
put(59, o)

# ---------- 60 客若降等，执食兴辞 ----------
o = base(60, "客若降等，执食兴辞", "前席空而器留，后席平而屦并；中有一道起坐痕。", "执食而起，辞而后受", "", "降等")
o += [ln(60, 320, 700, 320, None, 0.9, BR)]
o += [mat(250, 320, 200, 22), mat(540, 320, 200, 22)]
o += [dou(268, 302, 0.95), ln(262, 292, 256, 282, None, 0.6, LG)]
o += [p("M300,304 q6,-2 10,0", stroke=OCH, sw=0.8), p("M306,308 q6,-2 10,0", stroke=OCH, sw=0.8)]
o += [t(250, 344, "前席：器微倾，手痕两道", 6.6, LG)]
o += [ju(540, 302)]
o += [t(540, 344, "后席：屦并", 6.6, LG)]
o += [ln(376, 318, 404, 318, "2 3", 0.6, LG)]
o += [t(390, 308, "起坐痕", 6.4, LG)]
put(60, o)

# ---------- 61 主人延客祭 ----------
o = base(61, "主人延客祭", "两豆之间，一粒肉末已拨出而未收；盂中酱不动。", "祭者，报本之始", "", "祭")
o += [wall(70, 660, 320, 70), table(160, 610, 282)]
o += [dou(280, 266, 1.05), dou(430, 266, 1.05)]
o += [clot(352, 258, 1.0), clot(360, 264, 0.8), dot(356, 254, 1.4, OCH)]
o += [t(356, 292, "拨出之粒与肉末", 6.6, LG)]
o += [yu(530, 278, 0.9), dot(530, 270, 2.2, "none").replace("/>", ' stroke="%s" stroke-width="0.5"/>' % OCH)]
o += [t(530, 300, "盂中酱未动", 6.6, LG)]
put(61, o)

# ---------- 62 三饭，主人延客食胾 ----------
o = base(62, "三饭，主人延客食胾", "三进由内而外：簋留三凹，豆减其半，俎上肩骨尚整。", "三饭而后胾：节也", "", "三饭")
o += [wall(70, 660, 320, 72), table(160, 620, 286)]
o += [gui(230, 244, 0.9)]
for i in range(3):
    o += [dot(224 + i * 6, 236, 2.0, "none").replace("/>", ' stroke="%s" stroke-width="0.6"/>' % OCH)]
o += [t(230, 228, "内：簋，三口", 6.4, LG)]
o += [dou(390, 268, 0.95)]
o += [meat_row(390, 260, 3, 0.9)]
o += [t(390, 292, "其次：豆，肉少半", 6.4, LG)]
o += [zu(540, 286, 0.95, meat=False, bone=True), shoulder(540, 280, 0.95)]
o += [t(540, 312, "外：俎，肩骨整", 6.4, LG)]
put(62, o)

# ---------- 63 主人未辩，客不虚口 ----------
o = base(63, "主人未辩，客不虚口", "左爵空而侧，右爵满而平；盂水未动，俎余一骨。", "主人未尽，客不敢尽", "", "未辩")
o += [wall(70, 660, 320, 70), table(160, 620, 282)]
o += [jue(240, 266, 1.05, tipped=True)]
o += [t(240, 296, "空 · 侧", 6.5, LG)]
o += [jue(370, 266, 1.05, full=True)]
o += [t(370, 296, "满 · 平", 6.5, LG)]
o += [yu(470, 278, 0.85, water=True)]
o += [t(470, 300, "盂水未动", 6.4, LG)]
o += [zu(560, 282, 0.8, meat=False, bone=True)]
o += [t(560, 310, "余一骨", 6.4, LG)]
put(63, o)

# ---------- 64 侍食于长者 ----------
o = base(64, "侍食于长者", "一案两段：左有手痕，右止一小豆。", "侍食者，不为主", "", "侍食")
o += [wall(70, 660, 320, 70), table(160, 620, 280)]
o += [ln(370, 268, 370, 292, "2 3", 0.6, LG)]
o += [gui(240, 272, 0.95)]
o += [p("M296,262 q8,-3 14,0", stroke=OCH, sw=0.9), p("M300,268 q8,-3 14,0", stroke=OCH, sw=0.9)]
o += [t(240, 302, "饭器", 6.5, LG), t(304, 302, "手痕两道", 6.4, LG)]
o += [dou(500, 274, 0.95)]
o += [t(500, 302, "小豆", 6.4, LG)]
o += [t(370, 316, "两段之间以细线分", 6.4, LG)]
put(64, o)

# ---------- 65 共食不饱，共饭不泽手 ----------
o = base(65, "共食不饱，共饭不泽手", "大器饭面去一角，指痕在取处；水盂一圈未散。", "共器者，不敢自饱", "", "共饭")
o += [wall(70, 660, 320, 70), table(160, 620, 284)]
o += [bowlw(300, 272, 78, 1.0, notch=1)]
o += [p("M286,262 q6,-3 10,0", stroke=OCH, sw=0.8), p("M292,266 q6,-3 10,0", stroke=OCH, sw=0.8)]
o += [ln(330, 258, 352, 256, None, 0.7, OCH)]
o += [t(300, 300, "饭去一角 · 指痕", 6.6, LG)]
o += [yu(500, 278, 1.0, water=True), ring(500, 268, 6, 0.5, LG)]
o += [t(500, 302, "水纹未散", 6.5, LG)]
put(65, o)

# ---------- 66 毋抟饭，毋放饭，毋流歠 ----------
o = base(66, "毋抟饭，毋放饭，毋流歠", "饭团在口，散饭在沿，弃饭在篚：三处各据。", "三毋：手不造形", "", "三毋")
o += [wall(70, 660, 320, 70), table(160, 620, 282)]
o += [gui(230, 272, 1.0), tuan(230, 258, 1.0)]
o += [clot(262, 268, 0.9)]
o += [t(230, 300, "饭团 · 散饭", 6.6, LG)]
o += [kuai_small(430, 278, 1.1), clot(430, 272, 1.0)]
o += [t(430, 300, "小篚：弃饭", 6.6, LG)]
put(66, o)

# ---------- 67 毋咤食，毋齧骨 ----------
o = base(67, "毋咤食，毋啮骨", "俎上骨体尚整，豆中鱼片无缺，犬器空而远。", "不啮骨者，让其余于人", "", "让余")
o += [wall(70, 640, 320, 70), table(160, 600, 280)]
o += [zu(240, 272, 1.0, meat=False, bone=True)]
o += [t(240, 300, "骨体尚整", 6.6, LG)]
o += [dou(400, 274, 1.0)]
o += [p("M388,262 q8,-3 12,0" % (), stroke=OCH, sw=0.8)]
o += [ln(392, 268, 404, 268, None, 0.6, BR), ln(396, 272, 408, 272, None, 0.6, BR)]
o += [t(400, 300, "鱼片无缺口", 6.6, LG)]
o += [rc(540, 300, 52, 16, PAPER, INK, 0.9), ln(540, 304, 592, 304, None, 0.5, LG)]
o += [t(566, 332, "犬器：干净无骨", 6.5, LG)]
put(67, o)

# ---------- 68 毋固获，毋扬饭 ----------
o = base(68, "毋固获，毋扬饭", "黍面平整，匕箸未动，盂中无纹。", "不扬不固：饭不以手争", "", "不争")
o += [wall(70, 660, 320, 70), table(160, 620, 282)]
o += [gui(240, 272, 1.05, grain=4)]
o += [t(240, 300, "黍面未翻", 6.5, LG)]
o += [bi_spoon(360, 266, 0.9)]
o += [t(378, 300, "匕", 6.4, LG)]
o += [chopsticks(470, 268, 46)]
o += [t(470, 300, "箸未用", 6.4, LG)]
o += [yu(580, 278, 0.9)]
o += [t(580, 300, "盂无纹", 6.4, LG)]
put(68, o)

# ---------- 69 毋嚃羹，毋絮羹 ----------
o = base(69, "毋嚃羹，毋絮羹", "羹面平静、菜叶浮而不沉；盐梅未动，漱盂覆巾。", "羹不调，味不乱", "", "不调")
o += [wall(70, 660, 320, 70), table(160, 620, 282)]
o += [bowlw(250, 272, 66, 1.0, leaves=3)]
o += [t(250, 300, "羹：菜叶浮", 6.6, LG)]
o += [dish(420, 278, 38), dot(414, 270, 1.8, OCH), dot(426, 272, 1.6, BR)]
o += [t(420, 300, "盐梅未动", 6.5, LG)]
o += [yu(540, 278, 0.95, cloth=True)]
o += [t(540, 302, "漱器覆巾", 6.5, LG)]
put(69, o)

print("ok 58-69")
