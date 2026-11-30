# -*- coding: utf-8 -*-
"""v0.1.123 批（LJ999-LJ1008）图一·故事图"""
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




def f999a():
    s = S()
    s.t(380, 56, "陈其牺牲，备其鼎俎", 12, INK)
    s.t(380, 84, "礼的庄重，从摆整齐开始", 9, BR)
    for i, nm in enumerate(("镬", "鼎", "俎")):
        x = 210 + i * 170
        s.rc(x - 60, 160, 120, 50, INK, sw=1.0)
        s.t(x, 190, nm, 11)
    s.arr(276, 185, 344, 185, LINE, 0.9)
    s.arr(446, 185, 514, 185, LINE, 0.9)
    s.t(310, 232, "煮", 8, LG)
    s.t(480, 232, "盛→载", 8, LG)
    s.t(380, 244, "煮了盛，盛了载，载了进", 9, BR)
    s.t(380, 276, "牲在庙门外，头皆北首", 9, LG)
    s.t(380, 348, "把关在前，成礼在后", 9, BR)
    s.t(380, 374, "能规定到细处，才叫制度", 9, LG)
    s.save("lj999a-chen-xi-sheng-bei-ding-zu")


def f1000a():
    s = S()
    s.t(380, 56, "列其琴瑟管磬钟鼓", 12, INK)
    s.t(380, 84, "声音按上下分，层次就听出来", 9, BR)
    s.ln(110, 214, 650, 214, BR, 1.2)
    s.t(380, 200, "堂上", 9, BR)
    s.t(380, 236, "堂下", 9, LG)
    for i, nm in enumerate(("琴", "瑟")):
        x = 260 + i * 120
        s.rc(x - 34, 128, 68, 56, BR, sw=1.0)
        s.t(x, 162, nm, 12, BR)
    for i, nm in enumerate(("管", "磬", "钟", "鼓")):
        x = 210 + i * 110
        s.rc(x - 34, 244, 68, 50, INK, sw=0.9)
        s.t(x, 276, nm, 11)
    s.t(380, 316, "人声在上，器声在下", 9, OCH)
    s.t(380, 348, "分组看位置，不看门类", 9, BR)
    s.t(380, 374, "声音在礼里是通道，不是点缀", 9, LG)
    s.save("lj1000a-lie-qi-qin-se")


def f1001a():
    s = S()
    s.t(380, 56, "修其祝嘏，以降上神与其先祖", 12, INK)
    s.t(380, 84, "祭祀是一场对话", 9, BR)
    s.rc(300, 110, 160, 44, BR, sw=1.0)
    s.t(380, 138, "上神·先祖", 10, BR)
    s.arr(330, 210, 330, 160, BR, 1.0)
    s.arr(430, 160, 430, 210, OCH, 1.0)
    s.t(300, 190, "祝", 10, BR, 'end')
    s.t(460, 190, "嘏", 10, OCH, 'start')
    s.rc(240, 216, 280, 56, INK, sw=0.9)
    s.t(380, 240, "主人 · 尸", 10)
    s.t(380, 258, "一来一往，缺一不成", 8, LG)
    s.t(380, 348, "有来有往，才成活礼", 9, BR)
    s.t(380, 374, "一字兼二义处，最易读错", 9, LG)
    s.save("lj1001a-xiu-qi-zhu-gu")


def f1002a():
    s = S()
    s.t(380, 56, "以正君臣，以笃父子……", 12, INK)
    s.t(380, 84, "一场祭，把人伦重摆一遍", 9, BR)
    rows = (("正", "君臣·位"), ("笃", "父子·情"), ("睦", "兄弟·亲"), ("齐", "上下·等"))
    for i, (a, b) in enumerate(rows):
        y = 120 + i * 46
        s.rc(150, y, 44, 34, BR, sw=0.9)
        s.t(172, y + 24, a, 11, BR)
        s.t(230, y + 24, b, 9, INK, 'start')
    s.ln(420, 116, 420, 300, LINE, 0.9)
    s.t(560, 150, "门外：君", 9, LG)
    s.t(560, 190, "门内：臣", 9, OCH)
    s.t(560, 240, "父北面事尸", 8, LG)
    s.t(560, 280, "昭昭穆穆", 8, LG)
    s.t(380, 348, "用词越精确，理路越清楚", 9, BR)
    s.t(380, 374, "和睦常是秩序的结果", 9, LG)
    s.save("lj1002a-zheng-jun-chen")


def f1003a():
    s = S()
    s.t(380, 56, "夫妇有所，是谓承天之祜", 12, INK)
    s.t(380, 84, "福不是求来的，是做齐后落的", 9, BR)
    s.rc(220, 140, 140, 80, BR, sw=1.0)
    s.t(290, 172, "君", 12, BR)
    s.t(290, 196, "阼", 9, LG)
    s.rc(400, 140, 140, 80, INK, sw=1.0)
    s.t(470, 172, "夫人", 12)
    s.t(470, 196, "房", 9, LG)
    s.arr(368, 180, 396, 180, LINE, 0.9)
    s.arr(396, 200, 368, 200, LINE, 0.9)
    s.t(380, 244, "交相致爵：有来有往", 9, OCH)
    s.t(380, 276, "福之言备：嘉庆备具", 9, BR)
    s.t(380, 348, "位分得清，事才不乱", 9, BR)
    s.t(380, 374, "福是齐备，不是运气", 9, LG)
    s.save("lj1003a-fu-fu-you-suo")


def f1004a():
    s = S()
    s.t(380, 56, "作其祝号，玄酒以祭", 12, INK)
    s.t(380, 84, "祭的第一步，先献最古的", 9, BR)
    s.rc(140, 130, 150, 56, BR, sw=1.0)
    s.t(215, 164, "玄酒（水）", 10, BR)
    s.t(215, 180, "设而不用", 8, LG)
    s.rc(330, 130, 150, 56, INK, sw=1.0)
    s.t(405, 164, "血毛", 10)
    s.rc(520, 130, 150, 56, OCH, sw=1.0)
    s.t(595, 164, "腥俎", 10, OCH)
    s.t(380, 220, "皆法大古：未加工者最尊", 9, BR)
    s.ln(140, 252, 670, 252, LINE, 0.9)
    s.t(405, 282, "豚解七体，不煮", 9, LG)
    s.t(380, 316, "六号：尊神显物", 9, OCH)
    s.t(380, 348, "称呼一改，物的身份就改", 9, BR)
    s.t(380, 374, "有些东西在场即意义", 9, LG)
    s.save("lj1004a-zuo-qi-zhu-hao")


def f1005a():
    s = S()
    s.t(380, 56, "孰其殽，与其越席，疏布以幂", 12, INK)
    s.t(380, 84, "半熟、粗布、旧帛：都不高级", 9, BR)
    for i, (nm, sub) in enumerate((("爓", "汤煮半熟"), ("越席", "蒲草"), ("疏布", "粗布"), ("澣帛", "练染"))):
        x = 170 + i * 140
        s.rc(x - 50, 150, 100, 60, INK, sw=0.9)
        s.t(x, 178, nm, 10)
        s.t(x, 196, sub, 8, LG)
    s.ln(120, 236, 640, 236, OCH, 1.0)
    s.t(380, 220, "腥 — 爓 — 孰", 9, OCH)
    s.t(380, 272, "中间状态，是礼最爱的状态", 9, BR)
    s.t(380, 306, "此非周礼：杂陈夏殷诸侯之制", 9, LG)
    s.t(380, 348, "用粗物，是向更古的时代致意", 9, BR)
    s.t(380, 374, "读杂陈之文，不可一律绳之", 9, LG)
    s.save("lj1005a-shu-qi-yao")


def f1006a():
    s = S()
    s.t(380, 56, "君与夫人交献，是谓合莫", 12, INK)
    s.t(380, 84, "一、君献　二、夫人献　三、君　四、夫人", 9, BR)
    for i in range(4):
        x = 200 + i * 110
        c = BR if i % 2 == 0 else OCH
        s.ring(x, 180, 18, c, 1.2)
        s.t(x, 185, ("君" if i % 2 == 0 else "妇"), 10, c)
        if i < 3:
            s.arr(x + 22, 180, x + 84, 180, LINE, 0.8)
    s.t(380, 232, "交替成韵律", 9, LG)
    s.rc(250, 252, 260, 56, LINE, sw=0.9, dash="6 4")
    s.t(380, 278, "莫：虚无寂寞", 10, LG)
    s.t(380, 296, "生者去合那片空", 8, LG)
    s.t(380, 348, "礼所对的，常常是缺席", 9, BR)
    s.t(380, 374, "对缺席的礼，全由在场者承担", 9, LG)
    s.save("lj1006a-jiao-xian")


def f1007a():
    s = S()
    s.t(380, 56, "退而合亨，体其犬豕牛羊", 12, INK)
    s.t(380, 84, "生的献过了，熟的再献一次", 9, BR)
    s.rc(140, 130, 220, 56, INK, sw=1.0)
    s.t(250, 158, "上节：腥、爓", 10)
    s.t(250, 176, "撤回来", 8, LG)
    s.arr(250, 192, 250, 224, BR, 0.9)
    s.rc(140, 228, 220, 56, OCH, sw=1.0)
    s.t(250, 256, "下节：合亨令孰", 10, OCH)
    s.t(250, 274, "再献一次", 8, LG)
    s.t(430, 160, "簠 簋 笾 豆 鉶 羹", 9, LG, 'start')
    s.t(430, 200, "主食 · 果脯 · 醢酱 · 和羹", 8, LG, 'start')
    s.t(430, 240, "一桌完整的饭菜", 9, OCH, 'start')
    s.t(380, 312, "分是为了献，合是为了分给更多人", 9, BR)
    s.t(380, 348, "不浪费，也不将就", 9, BR)
    s.t(380, 374, "分肉即分礼", 9, LG)
    s.save("lj1007a-tui-er-he-heng")


def f1008a():
    s = S()
    s.t(380, 56, "祝以孝告，嘏以慈告", 12, INK)
    s.t(380, 84, "人给神孝，神给人慈", 9, BR)
    s.rc(180, 140, 160, 84, BR, sw=1.0)
    s.t(260, 172, "祝", 12, BR)
    s.t(260, 200, "孝→神", 9, LG)
    s.rc(420, 140, 160, 84, OCH, sw=1.0)
    s.t(500, 172, "嘏", 12, OCH)
    s.t(500, 200, "慈→人", 9, LG)
    s.arr(346, 182, 414, 182, LINE, 0.9)
    s.t(380, 250, "各首其义：首者，本也", 9, LG)
    s.t(380, 284, "祥，善也：于人道为大善", 9, BR)
    s.t(380, 348, "单向的伦理，走不远", 9, BR)
    s.t(380, 374, "礼的完整，是让两边都安顿", 9, LG)
    s.save("lj1008a-zhu-yi-xiao-gao")


for fn in (f999a, f1000a, f1001a, f1002a, f1003a, f1004a, f1005a, f1006a, f1007a, f1008a):
    fn()
print("story done")
