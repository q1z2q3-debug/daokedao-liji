# -*- coding: utf-8 -*-
"""v0.1.121 批（LJ979-LJ988）图一·故事图"""
import os, sys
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

    def body(self, x, top=170, foot=320, arm_l=(-18, 20), arm_r=(20, 16)):
        self.b.append(f'<circle cx="{x}" cy="{top - 10}" r="8" fill="none" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top - 2}" x2="{x}" y2="{top + 46}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x - 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x + 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_l[0]}" y2="{top + arm_l[1]}" stroke="{INK}" stroke-width="1.0"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_r[0]}" y2="{top + arm_r[1]}" stroke="{INK}" stroke-width="1.0"/>')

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


def f979a():
    s = S()
    s.t(380, 56, "六君子，未有不谨于礼", 12, INK)
    s.t(380, 84, "乱世里，靠一套礼把自己立住", 9, BR)
    names = ("禹", "汤", "文", "武", "成王", "周公")
    for i, nm in enumerate(names):
        x = 140 + i * 104
        s.rc(x - 34, 170, 68, 60, (BR if i == 5 else INK), sw=1.0)
        s.t(x, 206, nm, 10, (BR if i == 5 else INK))
    s.ln(140, 250, 660, 250, LINE, 1.0)
    s.t(380, 278, "六人各在一处，同此一「谨」", 9, OCH)
    s.t(380, 300, "谨者，非畏也，是敬其事", 9, LG)
    s.t(380, 348, "世道越坏，越能看出谁在撑", 9, BR)
    s.t(380, 374, "评价一个人，看他和谁并列", 9, LG)
    s.save("lj979a-liu-jun-zi-jin-li")


def f980a():
    s = S()
    s.t(380, 56, "以著其义，以考其信……示民有常", 12, INK)
    s.t(380, 84, "五事不是随手五条，是对五德", 9, BR)
    rows = (("著其义", "义", "明"), ("考其信", "信", "成"), ("著有过", "知", "明罪"),
            ("刑仁", "仁", "立则"), ("讲让", "礼", "说让"))
    for i, (a, b, c) in enumerate(rows):
        y = 130 + i * 44
        s.t(150, y + 14, a, 9, INK, 'start')
        s.arr(250, y + 8, 316, y + 8, LINE, 0.9)
        s.rc(320, y - 4, 40, 28, BR, sw=0.9)
        s.t(340, y + 14, b, 9, BR)
        s.t(380, y + 14, c, 8, LG, 'start')
    s.t(380, 348, "已有的要让它显，未有的要让它成", 9, BR)
    s.t(380, 374, "树立一个榜样，是最省的治理", 9, LG)
    s.save("lj980a-zhu-wu-shi")


def f981a():
    s = S()
    s.t(380, 56, "在埶者去，众以为殃", 12, INK)
    s.t(380, 84, "一条规矩若管不到最上面，就不是规矩", 9, BR)
    s.rc(300, 112, 160, 84, INK, sw=1.2)
    s.t(380, 146, "位", 13)
    s.t(380, 172, "势位也", 8, LG)
    s.arr(380, 200, 380, 216, OCH, 1.0)
    s.xmark(380, 232, 12, OCH)
    s.t(380, 262, "不由五事，则去", 9, OCH)
    for i in range(3):
        s.body(160 + i * 40, 240, 300)
    s.t(200, 322, "众", 9, BR)
    s.t(380, 300, "口碑是最后一道法", 9, LG)
    s.t(380, 348, "小康不是理想，是「还能安」", 9, BR)
    s.t(380, 374, "安不是盛；看一个时代，看它需要多少防线", 9, LG)
    s.save("lj981a-qu-wei-yang")


def f982a():
    s = S()
    s.t(380, 56, "承天之道，治人之情", 12, INK)
    s.t(380, 84, "礼在中间，一头接天，一头接人", 9, BR)
    s.t(380, 118, "天之道", 9, LG)
    s.ln(180, 132, 580, 132, LINE, 1.0)
    s.rc(300, 190, 160, 54, BR, sw=1.3)
    s.t(380, 224, "礼", 14, BR)
    s.arr(380, 136, 380, 186, LINE, 0.9)
    s.arr(380, 248, 380, 292, LINE, 0.9)
    s.ln(180, 310, 580, 310, INK, 1.0)
    s.t(380, 330, "人之情", 9, LG)
    s.t(380, 348, "不讲人情的礼是空的，不讲节度的情是乱的", 9, BR)
    s.save("lj982a-li-zhi-ji")


def f983a():
    s = S()
    s.t(380, 56, "相鼠有体，人而无礼", 12, INK)
    s.t(380, 84, "形体一样，命不一样", 9, BR)
    s.t(220, 130, "鼠", 10, LG)
    s.pg("M176 208 Q206 182 246 200 Q260 210 246 218 Q206 228 176 208", INK, sw=1.1)
    s.pg("M252 204 Q276 196 282 176", INK, sw=1.0)
    s.dot(236, 198, 2.0, INK)
    s.pg("M182 206 L172 200", INK, sw=0.9)
    s.t(220, 240, "有体　无礼", 8, LG)
    s.body(520, 170, 300)
    s.t(520, 130, "人", 10, INK)
    s.t(520, 240, "有体　有礼则贵", 8, BR)
    s.ln(380, 140, 380, 300, LINE, 0.9, "6 4")
    s.t(380, 348, "人比动物多的那一点，就是礼", 9, BR)
    s.t(380, 374, "能力越大，失礼的代价越大", 9, LG)
    s.save("lj983a-xiang-shu")


def f984a():
    s = S()
    s.t(380, 56, "本于天，殽于地，列于鬼神", 12, INK)
    s.t(380, 84, "远者言本，近者言效", 9, BR)
    s.t(380, 120, "天", 10)
    s.ln(200, 134, 560, 134, LINE, 1.0)
    s.t(380, 176, "地", 10, LG)
    s.ln(240, 190, 520, 190, LINE, 1.0)
    s.rc(330, 198, 100, 40, LINE, sw=0.9)
    s.t(380, 224, "鬼神", 10, LG)
    s.rc(310, 268, 160, 46, BR, sw=1.2)
    s.t(380, 298, "礼", 12, BR)
    s.arr(380, 140, 380, 192, LINE, 0.9)
    s.t(380, 348, "理想给方向，条件给办法", 9, BR)
    s.t(380, 374, "一个文明的规矩，常藏在它祭什么、怎么祭里", 9, LG)
    s.save("lj984a-ben-tian-xiao-di")


def f985a():
    s = S()
    s.t(380, 56, "达于丧祭射御冠昏朝聘", 12, INK)
    s.t(380, 84, "礼不是一门学问，是八件事的分寸", 9, BR)
    names = ("丧", "祭", "射", "御", "冠", "昏", "朝", "聘")
    for i, nm in enumerate(names):
        x = 130 + i * 74
        s.rc(x - 26, 170, 52, 52, (BR if i < 2 else INK), sw=1.0)
        s.t(x, 202, nm, 11, (BR if i < 2 else INK))
    s.ln(130, 236, 648, 236, LINE, 0.9)
    s.t(380, 266, "先安顿死，再安顿生；先家内，后朝堂", 9, OCH)
    s.t(380, 296, "八事同根：知严上", 9, LG)
    s.t(380, 348, "圣人不驱不迫，只把礼摆出来给人看", 9, BR)
    s.t(380, 374, "示范胜过命令", 9, LG)
    s.save("lj985a-ba-zhe")


def f986a():
    s = S()
    s.t(380, 56, "之杞，不足征，得《夏时》", 12, INK)
    s.t(380, 84, "行不成，书得着", 9, BR)
    s.rc(140, 150, 130, 170, INK, sw=1.1)
    s.ln(140, 150, 270, 150, INK, 1.1)
    s.ln(205, 150, 205, 320, INK, 1.1)
    s.t(170, 138, "杞", 9)
    s.t(205, 340, "其君暗弱", 8, LG)
    s.t(205, 296, "夏后之后", 8, LG)
    s.arr(290, 230, 400, 230, BR, 1.0)
    s.rc(420, 160, 160, 120, BR, sw=1.1)
    s.t(500, 190, "《夏时》", 11, BR)
    for i in range(3):
        s.ln(438, 212 + i * 30, 562, 212 + i * 30, LINE, 0.8)
    s.t(500, 302, "四时之书", 8, LG)
    s.t(380, 348, "血脉能传姓，传不了规矩", 9, BR)
    s.t(380, 374, "有材料而无其人，事仍旧不成", 9, LG)
    s.save("lj986a-zhi-qi")


def f987a():
    s = S()
    s.t(380, 56, "之宋，不足征，得《坤乾》", 12, INK)
    s.t(380, 84, "书名里的次序，就是证据", 9, BR)
    s.rc(140, 150, 130, 170, INK, sw=1.1)
    s.ln(140, 150, 270, 150, INK, 1.1)
    s.ln(205, 150, 205, 320, INK, 1.1)
    s.t(170, 138, "宋", 9)
    s.t(205, 340, "殷人之后", 8, LG)
    s.rc(430, 150, 150, 170, BR, sw=1.1)
    s.t(505, 186, "《坤乾》", 11, BR)
    s.rc(462, 206, 46, 46, OCH, sw=1.0)
    s.t(485, 236, "坤", 11, OCH)
    s.rc(520, 206, 46, 46, INK, sw=1.0)
    s.t(543, 236, "乾", 11)
    s.t(505, 296, "殷易首坤", 8, LG)
    s.t(505, 316, "存者有《归藏》", 8, LG)
    s.t(380, 348, "词序藏着世界观的秩序", 9, BR)
    s.t(380, 374, "「存者」二字，是注家的诚实", 9, LG)
    s.save("lj987a-zhi-song")


def f988a():
    s = S()
    s.t(380, 56, "《坤乾》之义，《夏时》之等，吾以是观之", 12, INK)
    s.t(380, 84, "理与序，缺一则观不成", 9, BR)
    s.rc(110, 130, 130, 60, INK, sw=1.0)
    s.t(175, 158, "《坤乾》", 9, INK)
    s.t(175, 178, "义·理", 8, LG)
    s.rc(110, 210, 130, 60, BR, sw=1.0)
    s.t(175, 238, "《夏时》", 9, BR)
    s.t(175, 258, "等·序", 8, LG)
    s.arr(246, 170, 330, 196, LINE, 0.9)
    s.arr(246, 236, 330, 210, LINE, 0.9)
    s.pg("M360 140 Q430 200 360 260 Q290 320 420 320", OCH, sw=1.3)
    s.t(430, 130, "礼之运：损益", 9, BR)
    s.t(470, 300, "此消彼长", 9, LG)
    s.t(380, 348, "先交代方法，结论才有据", 9, BR)
    s.t(380, 374, "文章换气的地方，往往最要紧", 9, LG)
    s.save("lj988a-er-shu")


for fn in (f979a, f980a, f981a, f982a, f983a, f984a, f985a, f986a, f987a, f988a):
    fn()
print("story done")
