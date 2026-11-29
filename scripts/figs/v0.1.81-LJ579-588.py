# -*- coding: utf-8 -*-
"""v0.1.81 图二 · 义理图  LJ579-LJ588（月令 七·八 至 七·十七）"""
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"


def tick(f, x, y):
    f.path(f"M {x} {y} L {x + 8} {y + 9} L {x + 22} {y - 10}", stroke=INK, lw=1.3)


# ---------- 579 易服有节 ----------
f = Fig("易服有节：门由气定", "lj579b-yi-chi-zhi-shi")
f.rect(150, 170, 210, 58, stroke=BR, fill=P, lw=1.0)
f.rect(400, 170, 210, 58, stroke=BR, fill=P, lw=1.0)
f.t(255, 204, "裘 · 冬春", 12, INK)
f.t(505, 204, "絺 · 孟夏", 12, INK)
f.line(380, 152, 380, 300, BR, 1.3, "4,3")
f.t(380, 138, "始", 14, OCH)
f.t(255, 250, "质厚", 9, LG)
f.t(505, 250, "质薄", 9, LG)
f.t(380, 320, "门槛由气定，不由历定", 9, BR)
f.t(380, 350, "色示时（孟春衣青衣）　质示身（孟夏始絺）", 9, LG)
f.concl("一絺之始，而知暑自有节")
f.save(OUT)

# ---------- 580 一劳一劝 ----------
f = Fig("一劳一劝：一后一前", "lj580b-quan-nong-fei-cui")
f.rect(150, 172, 180, 50, stroke=BR, fill=P, lw=1.0)
f.rect(440, 172, 180, 50, stroke=BR, fill=P, lw=1.0)
f.t(240, 202, "劳：慰其已劳", 11, INK)
f.t(530, 202, "劝：勉其未至", 11, INK)
f.line(120, 256, 640, 256, BR, 1.2)
f.dot(380, 256, 3.4)
f.t(380, 276, "是月", 9, LG)
f.arr(340, 240, 250, 240, BR, 1.0)
f.arr(420, 272, 510, 272, BR, 1.0)
f.t(200, 232, "向后", 9, LG)
f.t(560, 300, "向前", 9, LG)
f.t(380, 322, "注「重敕之」：凡须重申者，皆因其易失", 9, BR)
f.t(380, 352, "野虞为天子行——代者至，即天子至", 9, LG)
f.concl("劝农不是催农：先慰其苦，后勉其进")
f.save(OUT)

# ---------- 581 毋休于都 ----------
f = Fig("毋休于都：禁令责在两端", "lj581b-wu-su-yu-guo")
f.rect(120, 168, 250, 148, stroke=BR, fill=P, lw=1.0)
f.rect(430, 168, 240, 148, stroke=BR, fill=P, lw=1.0)
f.t(245, 158, "县鄙 · 田原", 10, INK)
f.t(550, 158, "都邑", 10, INK)
f.xmark(550, 240, 30, OCH)
f.t(550, 300, "毋休于此", 9, OCH)
f.t(245, 300, "勉作", 9, INK)
f.arr(420, 236, 330, 236, BR, 1.0)
f.t(380, 330, "农休于都，必都中有可休之事", 9, BR)
f.t(380, 356, "休／伏／宿：一字三文，郑并存不独断", 9, LG)
f.concl("政令要离案牍而下田")
f.save(OUT)

# ---------- 582 驱而不取 ----------
f = Fig("驱而不取：一正一反", "lj582b-qu-shou-hu-gu")
f.rect(140, 176, 110, 52, stroke=BR, fill=P, lw=1.0)
f.t(195, 207, "兽", 12, INK)
for x in (300, 330, 360):
    f.line(x, 228, x, 176, BR, 1.0)
    f.ring(x, 172, 5, BR, 0.9)
f.t(330, 248, "五穀", 9, LG)
f.arr(300, 202, 262, 202, OCH, 1.1)
f.t(322, 162, "驱", 11, OCH)
f.rect(430, 176, 110, 52, stroke=BR, fill=P, lw=1.0)
f.t(485, 207, "杀", 12, INK)
f.xmark(485, 202, 22, OCH)
f.rect(560, 176, 110, 52, stroke=BR, fill=P, lw=1.0)
f.t(615, 207, "大田猎", 10, INK)
f.xmark(615, 202, 22, OCH)
f.t(380, 268, "有「大」字，则小猎不禁", 9, LG)
f.t(380, 320, "注：为伤蕃庑之气——护谷为实，止猎为根", 9, BR)
f.concl("此时不许有「取」的心")
f.save(OUT)

# ---------- 583 水畜散其热 ----------
f = Fig("水畜散其热：一寒制一热", "lj583b-xin-qi-san-re")
f.rect(170, 166, 160, 56, stroke=OCH, fill=P, lw=1.0)
f.t(250, 200, "麦　新气盛·热", 11, INK)
f.rect(430, 166, 160, 56, stroke=BR, fill=P, lw=1.0)
f.t(510, 200, "彘　水畜·寒", 11, INK)
f.arr(250, 226, 340, 286, BR, 1.0)
f.arr(510, 226, 420, 286, BR, 1.0)
f.rect(300, 288, 160, 52, stroke=BR, fill=P, lw=1.0)
f.t(380, 320, "其气乃平", 12, INK)
f.t(380, 138, "先荐寝庙", 11, BR)
f.t(380, 360, "不是调味，是调气", 9, LG)
f.concl("新气尤盛，以水畜散其热")
f.save(OUT)

# ---------- 584 一死一成 ----------
f = Fig("一死一成：同在是月", "lj584b-yi-sheng-yi-shuai")
f.line(120, 268, 640, 268, BR, 1.2)
f.t(380, 288, "是月", 9, LG)
for x in (200, 232, 264):
    f.path(f"M {x} 264 L {x} 244 Q {x - 9} 232 {x - 19} 250", stroke=LINE, lw=1.0)
    f.path(f"M {x} 258 Q {x + 9} 240 {x + 18} 254", stroke=LINE, lw=0.9)
f.t(230, 310, "靡草死（枝叶靡细）", 9, LG)
for x in (470, 505, 540, 575):
    f.line(x, 268, x, 216, BR, 1.1)
    for k in range(3):
        f.line(x, 216 + k * 10, x - 9, 208 + k * 10, BR, 0.9)
        f.line(x, 216 + k * 10, x + 9, 208 + k * 10, BR, 0.9)
    f.dot(x, 212, 2.2, BR)
f.t(510, 310, "麦秋至（麦之秋）", 9, LG)
f.rect(150, 130, 200, 46, stroke=BR, fill=P, lw=1.0, dash="4,3")
f.t(250, 158, "聚畜百药", 11, INK)
f.t(380, 344, "毒气盛，故药须早备——为不可知的将来存一份可用的现在", 9, BR)
f.concl("一盛一衰，同在是月")
f.save(OUT)

# ---------- 585 许放不许判 ----------
f = Fig("许放不许判：郑之二议", "lj585b-duan-xing-chong-kuan")
for i, (y, s) in enumerate([(160, "断薄刑"), (212, "决小罪"), (264, "出轻系")]):
    f.rect(150, y - 12, 250, 26, stroke=BR, fill=P, lw=1.0)
    f.t(275, y + 4, s, 11, INK)
f.xmark(430, 160, 22, OCH)
f.xmark(430, 212, 22, OCH)
tick(f, 415, 262)
f.t(470, 164, "墨尚待秋后草艾", 9, LG, 'start')
f.t(470, 216, "同上", 9, LG, 'start')
f.t(470, 268, "崇宽", 9, BR, 'start')
f.t(380, 300, "纯阳之月，断刑决罪，与「毋有坏堕」自相违", 9, BR)
f.t(380, 326, "「似非」者，疑其非孟夏之事，不断其伪", 9, LG)
f.concl("放人可以，判人不可")
f.save(OUT)

# ---------- 586 献于后妃 ----------
f = Fig("献于后妃：一字定内外", "lj586b-xian-jian-yu-hou")
f.rect(140, 166, 220, 96, stroke=BR, fill=P, lw=1.0)
f.t(250, 194, "内命妇", 11, INK)
f.t(250, 222, "献茧", 10, BR)
f.rect(420, 166, 220, 96, stroke=BR, fill=P, lw=1.0)
f.t(530, 194, "外命妇", 11, INK)
f.t(530, 222, "纳税（十一）", 10, BR)
f.arr(360, 214, 420, 214, OCH, 1.1)
f.t(390, 200, "献", 9, OCH)
f.t(250, 156, "示于君", 9, LG)
f.t(530, 156, "税于后妃", 9, LG)
f.line(380, 250, 380, 250, BR, 1.0)
f.t(380, 290, "以桑为均：受桑多则税多", 9, BR)
f.t(380, 316, "贵贱长幼如一：出税同，受桑异", 9, BR)
f.t(380, 346, "税之所归，不是入库，是成郊庙之服", 9, LG)
f.concl("献茧于后妃，非献于王")
f.save(OUT)

# ---------- 587 重酿正序 ----------
f = Fig("重酿正序：春酿夏成", "lj587b-chun-jiu-zheng-zun")
f.rect(160, 306, 140, 46, stroke=BR, fill=P, lw=1.0)
f.t(230, 334, "春酿", 11, INK)
f.rect(200, 236, 200, 46, stroke=BR, fill=P, lw=1.0)
f.t(300, 264, "重酿（酿而复酿）", 10, INK)
f.rect(240, 166, 240, 46, stroke=OCH, fill=P, lw=1.1)
f.t(360, 194, "酎 · 醇（春酒至此始成）", 10, INK)
f.arr(240, 306, 240, 282, BR, 1.0)
f.arr(310, 236, 330, 212, BR, 1.0)
f.rect(500, 166, 160, 46, stroke=BR, fill=P, lw=1.0)
f.t(580, 194, "朝 · 正尊卑", 11, INK)
f.arr(480, 189, 500, 189, BR, 1.0)
f.t(580, 240, "不饮于寝，饮于朝", 9, LG)
f.t(580, 266, "不在乐，在以礼乐行之", 9, LG)
f.t(380, 370, "孟冬大饮蒸　孟夏饮酎——互其文，合看乃全", 9, LG)
f.concl("一杯厚酒，酿了整整一季")
f.save(OUT)

# ---------- 588 三才各报 ----------
f = Fig("三才各报：自上而下", "lj588b-ku-yu-shang-wu")
f.t(380, 112, "申 · 秋之孟气", 10, OCH)
for y, lay, s, c in [(160, "天", "苦雨数来", OCH), (228, "地", "五穀不滋", BR), (296, "人", "四鄙入保", INK)]:
    f.rect(170, y - 12, 330, 24, stroke=c, fill=P, lw=1.0)
    f.t(345, y + 4, s, 11, INK)
    f.t(150, y + 4, lay, 11, BR, 'end')
f.arr(548, 160, 548, 296, BR, 0.9)
f.t(590, 230, "次第", 9, LG)
f.t(380, 336, "苦雨，非久雨成涝，是冷雨（白露之类）", 9, BR)
f.t(380, 362, "与季春三令对：彼一气三层，此三才各一", 9, LG)
f.concl("一令之失，天地人各报一灾")
f.save(OUT)
