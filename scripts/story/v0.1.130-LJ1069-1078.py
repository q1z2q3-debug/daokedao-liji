# -*- coding: utf-8 -*-
"""v0.1.130 批（LJ1069-LJ1078）图一·故事图"""
import os, sys, math
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import P, INK, OCH, BR, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "book", "story")
LINE = "#DCD5C8"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"


class S:
    def __init__(self):
        self.b = [f'<rect x="0.5" y="0.5" width="759" height="399" fill="{P}" stroke="{BR}" stroke-width="0.8"/>',
                  f'<line x1="40" y1="330" x2="720" y2="330" stroke="{BR}" stroke-width="1.1"/>']

    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{d}/>')

    def rc(self, x, y, w, h, c=INK, fill="none", sw=1.1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{d}/>')

    def pg(self, d, c=INK, fill="none", sw=1.1, dash=None):
        dd = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{dd}/>')

    def dot(self, x, y, r=3.0, c=INK):
        self.b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

    def ring(self, x, y, r=8, c=INK, sw=1.1):
        self.b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{sw}"/>')

    def xmark(self, x, y, r=7, c=OCH):
        self.ln(x - r, y - r, x + r, y + r, c, 1.2)
        self.ln(x - r, y + r, x + r, y - r, c, 1.2)

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-family="{FONT}">{s}</text>')

    def arr(self, x1, y1, x2, y2, c=BR, w=1.1):
        self.ln(x1, y1, x2, y2, c, w)
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L
        s = 8
        self.ln(x2, y2, x2 - ux * s + uy * s * 0.5, y2 - uy * s - ux * s * 0.5, c, w - 0.1)
        self.ln(x2, y2, x2 - ux * s - uy * s * 0.5, y2 - uy * s + ux * s * 0.5, c, w - 0.1)

    def save(self, key):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' +
               "\n".join(self.b) + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


def f1069a():
    s = S()
    s.t(380, 56, "秉　蓍　龟", 15, INK)
    s.t(380, 84, "先王五事：问·列·瘗·宣·设", 10, LG)
    s.rc(96, 118, 240, 96, INK, "none", 1.1)          # 案
    for i in range(7):
        x = 132 + i * 13
        s.ln(x, 200, x + 4, 136, INK, 0.9)           # 蓍茎
    s.t(168, 224, "蓍", 9, BR)
    s.pg("M246 136 L292 136 L312 168 L292 200 L246 200 L226 168 Z", INK, "none", 1.1)
    s.ln(268, 150, 268, 186, LINE, 1.0)              # 龟甲中纹
    s.ln(246, 168, 292, 168, LINE, 1.0)
    s.t(268, 224, "龟", 9, BR)
    s.t(380, 240, "凡卜皆先筮，故蓍龟并举", 9, LG)
    s.t(380, 266, "瘗缯：缯读为赠", 9, LG)
    s.t(380, 292, "五事毕，制度最后才立", 9, BR)
    s.t(380, 348, "把最高的判断，交给一根草和一片壳", 9, BR)
    s.save("lj1069a-bing-shi-gui")


def f1070a():
    s = S()
    s.t(380, 56, "礼　不　达　于　下", 15, INK)
    s.t(380, 84, "患的不是民不从，是礼下不去", 10, LG)
    s.rc(110, 100, 220, 34, BR, "none", 1.1)
    s.t(220, 123, "礼", 11, INK)
    s.rc(90, 134, 260, 14, LINE, "none", 0.9)
    s.arr(220, 148, 220, 226, LG, 0.9)
    s.ln(206, 186, 234, 186, P, 4.0)
    s.t(250, 190, "不达", 9, OCH, "start")
    for r in range(3):
        for c in range(4):
            s.dot(420 + c * 46, 232 + r * 26, 2.6, BR)
    s.t(489, 310, "民　下", 9, LG)
    s.t(220, 254, "虽并用卜筮", 9, LG)
    s.t(220, 274, "而民下犹未见信", 9, LG)
    s.t(380, 348, "仪式再隆重，也不知道底下的心", 9, BR)
    s.save("lj1070a-huan-bu-da")


def f1071a():
    s = S()
    s.t(380, 56, "五　祭　所　在", 15, INK)
    s.t(380, 84, "自郊而国，自庙而门", 10, LG)
    s.ring(380, 116, 16, BR, 1.1)
    s.t(380, 120, "郊", 9, INK)
    s.ln(380, 132, 380, 164, BR, 0.9, "6 4")
    s.rc(180, 164, 400, 126, INK, "none", 1.2)
    s.t(196, 182, "国", 9, LG, "start")
    s.rc(212, 194, 140, 62, BR, "none", 1.0)
    s.t(282, 218, "社", 11, INK)
    s.t(282, 238, "列地利", 8, LG)
    s.rc(408, 194, 140, 62, BR, "none", 1.0)
    s.t(478, 218, "祖庙", 11, INK)
    s.t(478, 238, "本仁", 8, LG)
    s.rc(302, 266, 120, 18, BR, "none", 0.9)
    s.t(362, 279, "五祀·本事", 8, INK)
    s.pg("M620 236 L642 196 L664 236 Z", INK, "none", 1.0)
    s.pg("M620 252 Q642 244 664 252 Q682 258 692 252", INK, "none", 1.0)
    s.t(650, 274, "山川·傧敬", 9, BR)
    s.t(380, 316, "天子至尊，而犹行臣礼以事天", 9, BR)
    s.t(380, 348, "祭不是求福，是把位置摆正", 9, BR)
    s.save("lj1071a-wu-ji")


def f1072a():
    s = S()
    s.t(380, 56, "委　于　人", 15, INK)
    s.t(380, 84, "四组人围住王，王才敢无为", 10, LG)
    s.pg("M330 190 Q380 138 430 190", LINE, "none", 1.0)   # 前巫（上弧）
    s.t(380, 152, "巫", 9, BR)
    s.pg("M330 262 Q380 314 430 262", LINE, "none", 1.0)   # 后史（下弧）
    s.t(380, 300, "史", 9, BR)
    s.rc(340, 190, 80, 72, OCH, "none", 1.3)
    s.t(380, 222, "王", 13, INK)
    s.t(380, 244, "无为·至正", 8, LG)
    s.rc(120, 180, 130, 52, INK, "none", 1.0)
    s.t(185, 202, "宗祝", 11, INK)
    s.t(185, 220, "在庙", 8, LG)
    s.rc(510, 180, 130, 52, INK, "none", 1.0)
    s.t(575, 202, "三公", 11, INK)
    s.t(575, 220, "在朝", 8, LG)
    s.rc(150, 272, 150, 40, INK, "none", 1.0)
    s.t(225, 296, "三老·在学", 10, INK)
    s.rc(470, 272, 190, 40, INK, "none", 1.0)
    s.t(565, 296, "卜筮·瞽·侑", 10, INK)
    s.t(380, 348, "前面有人管你怎么走，后面有人记你怎么说", 9, BR)
    s.save("lj1072a-wei-yu-ren")


def f1073a():
    s = S()
    s.t(380, 56, "礼　行　有　应", 15, INK)
    s.t(380, 84, "走一处，应一处", 10, LG)
    s.ln(80, 236, 680, 236, BR, 1.2)
    stops = [(150, "郊", "神受职"), (320, "社", "货可极"),
             (480, "祖庙", "孝慈服"), (640, "五祀", "法则正")]
    for i, (x, a, b) in enumerate(stops):
        s.dot(x, 236, 3.4, OCH if i == 3 else INK)
        s.t(x, 262, a, 10, INK)
        s.t(x, 284, b, 9, OCH if i == 3 else LG)
        for k in range(3):
            r = 16 + k * 9
            s.pg(f"M{x - r} 200 Q{x} {200 - r * 0.75} {x + r} 200", LG, "none", 0.8)
    s.t(80, 216, "行", 9, LG, "start")
    s.t(400, 138, "百神受职者，星辰不忒", 9, LG)
    s.t(400, 162, "百货可极者，五谷丰稔、金玉露形", 9, LG)
    s.t(380, 348, "礼不走空路，每一步都有回音", 9, BR)
    s.save("lj1073a-si-xing")


def f1074a():
    s = S()
    s.t(380, 56, "义　脩　礼　藏", 15, INK)
    s.t(380, 84, "义在外面裁节，礼在箱里存底", 10, LG)
    s.rc(110, 190, 240, 22, INK, "none", 1.1)        # 尺
    for i in range(7):
        x = 110 + i * 34
        s.ln(x, 190, x, 178, INK, 0.9)
        if i:
            s.t(x, 168, "", 7, LG)
    s.t(110, 234, "义：裁过与不及", 9, BR, "start")
    s.rc(470, 196, 190, 104, INK, "none", 1.2)       # 箱
    s.ln(470, 196, 660, 196, INK, 1.2)
    s.ln(455, 190, 675, 190, BR, 1.2)                # 盖
    s.ln(508, 214, 508, 296, LINE, 1.0)
    s.ln(622, 214, 622, 296, LINE, 1.0)
    s.t(565, 250, "礼", 13, INK)
    s.t(565, 274, "府藏", 8, LG)
    s.t(565, 322, "藏若城郭，人在其中", 9, BR)
    s.arr(360, 200, 448, 200, LG, 0.9)
    s.t(380, 300, "裁一次，存起来；不必再裁", 9, LG)
    s.t(380, 348, "好的规矩让人省力，不让人用力", 9, BR)
    s.save("lj1074a-yi-xiu-li-cang")


def f1075a():
    s = S()
    s.t(380, 56, "未　分　之　一", 15, INK)
    s.t(380, 84, "极大曰大，未分曰一", 10, LG)
    s.ring(380, 172, 46, BR, 1.2)
    s.ring(380, 172, 33, LG, 0.9, None) if False else s.ring(380, 172, 33, LG, 0.9)
    s.ring(380, 172, 20, LG, 0.9)
    s.t(380, 176, "大一", 10, BR)
    xs = [90, 265, 440, 615]
    ns = ["天地", "阴阳", "四时", "鬼神"]
    for i, x in enumerate(xs):
        s.arr(380, 214, x + 46, 250, LG, 0.9)
        s.rc(x, 250, 92, 46, INK, "none", 1.0)
        s.t(x + 46, 278, ns[i], 10, INK)
    s.ln(136, 306, 661, 306, LINE, 0.8, "5 4")
    s.t(380, 326, "四步既列，其降曰命", 9, BR)
    s.t(380, 348, "礼是从这一团里分出来的次序", 9, BR)
    s.save("lj1075a-ben-yu-da-yi")


def f1076a():
    s = S()
    s.t(380, 56, "五　次　落　地", 15, INK)
    s.t(380, 84, "本于天·之地·之事·从时·协才", 10, LG)
    steps = [(96, 112, "天"), (196, 140, "地"), (296, 168, "事"),
             (396, 196, "时"), (496, 224, "才")]
    for x, y, a in steps:
        s.rc(x, y, 96, 34, INK, "none", 1.0)
        s.t(x + 48, y + 22, a, 11, INK)
    for i in range(4):
        x = steps[i][0] + 96
        y = steps[i][1] + 17
        s.ln(x, y, x + 4, y, LINE, 0.8)
    s.rc(600, 246, 96, 40, OCH, "none", 1.3)
    s.t(648, 272, "义", 14, OCH)
    s.t(648, 302, "居人身为义", 8, LG)
    s.ln(592, 240, 600, 250, LG, 0.8, "5 4")
    s.t(300, 268, "下之则为教令　居人身为义", 9, BR)
    s.t(380, 300, "养，当为义：一字之改，人从受者变为作者", 9, LG)
    s.t(380, 348, "道理落不到「才」这一层，还是悬着", 9, BR)
    s.save("lj1076a-wu-luo")


def f1077a():
    s = S()
    s.t(380, 56, "人　之　大　端", 15, INK)
    s.t(380, 84, "肌肤之会，筋骸之束", 10, LG)
    s.ring(380, 122, 20, INK, 1.1)                   # 头
    s.rc(340, 146, 80, 148, INK, "none", 1.1)        # 身
    for k in range(4):
        y = 176 + k * 30
        s.ln(348, y, 412, y, LINE, 0.9)
    s.rc(360, 202, 40, 40, OCH, "none", 1.2)
    s.t(380, 226, "义", 12, OCH)
    s.t(380, 310, "身", 9, LG)
    s.arr(470, 220, 560, 220, BR, 0.9)
    s.t(600, 200, "达天道", 9, BR)
    s.t(600, 224, "顺人情", 9, LG)
    s.t(600, 248, "大窦·孔穴", 9, LG)
    s.t(380, 348, "礼不是外加的束缚，是身心的固着与通道", 9, BR)
    s.save("lj1077a-ren-zhi-da-duan")


def f1078a():
    s = S()
    s.t(380, 56, "先　去　其　礼", 15, INK)
    s.t(380, 84, "倾败之前，礼已先行被剔", 10, LG)
    s.rc(352, 100, 56, 156, INK, "none", 1.2)
    s.t(380, 184, "国", 12, INK)
    s.rc(348, 256, 26, 18, BR, "none", 0.9)
    s.rc(380, 256, 26, 18, OCH, "none", 1.0, "4 3")
    s.rc(412, 256, 26, 18, BR, "none", 0.9)
    s.xmark(393, 265, 6)
    s.t(393, 294, "抽去一块", 8, LG)
    s.t(462, 254, "去其礼", 10, OCH, "start")
    s.t(462, 274, "最早的一步", 9, LG, "start")
    s.t(380, 318, "国坏·家丧·人亡，皆在其后", 9, BR)
    s.t(380, 348, "最危险的时刻，是还没出事的那一段", 9, BR)
    s.save("lj1078a-qu-li")


for fn in (f1069a, f1070a, f1071a, f1072a, f1073a, f1074a, f1075a, f1076a, f1077a, f1078a):
    fn()
print("ok")
