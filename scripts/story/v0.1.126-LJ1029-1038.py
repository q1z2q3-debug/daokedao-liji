# -*- coding: utf-8 -*-
"""v0.1.126 批（LJ1029-LJ1038）图一·故事图"""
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










def f1029a():
    s = S()
    s.t(380, 56, "礼者，君之大柄", 12, INK)
    s.t(380, 84, "柄不是器物，是握处", 9, BR)
    s.rc(250, 126, 120, 40, LINE, sw=0.9)
    s.t(310, 151, "刃", 9, LG)
    s.rc(370, 126, 150, 40, BR, sw=1.2)
    s.t(445, 151, "柄", 11, BR)
    s.t(310, 186, "发力处", 8, LG)
    s.t(445, 186, "握处", 8, BR)
    s.t(380, 216, "礼在政的握处，不在政的前后", 9, BR)
    s.ln(140, 240, 620, 240, LINE, 0.9)
    s.t(380, 268, "没有柄，刃无处可施", 9, LG)
    s.t(380, 300, "握不稳，力气越大越伤自己", 9, BR)
    s.t(380, 348, "工具之喻，正言其不可缺", 9, LG)
    s.t(380, 374, "最好的定义，写在一串反例之后", 9, BR)
    s.save("lj1029a-jun-zhi-da-bing")


def f1030a():
    s = S()
    s.t(380, 56, "别嫌　明微", 12, INK)
    s.t(380, 84, "同是礼，一在藏一在显", 9, BR)
    s.rc(150, 128, 170, 62, INK, sw=1.0)
    s.t(235, 152, "别嫌", 11)
    s.t(235, 174, "寡妇不夜哭", 8, LG)
    s.rc(440, 128, 170, 62, BR, sw=1.1)
    s.t(525, 152, "明微", 11, BR)
    s.t(525, 174, "君子表微", 8, LG)
    s.t(380, 216, "为别人眼睛而藏 / 为公论而显", 9, LG)
    s.t(380, 250, "傧鬼神：以接宾之礼接神", 9, LG)
    s.t(380, 284, "考制度：考者，成也", 9, LG)
    s.t(380, 318, "别仁义：仁生义杀，各使中礼", 9, LG)
    s.ln(140, 336, 620, 336, LINE, 0.9)
    s.t(380, 358, "该藏的藏，该显的显", 9, BR)
    s.save("lj1030a-bie-xian-ming-wei")


def f1031a():
    s = S()
    s.t(380, 56, "治政　安君", 12, INK)
    s.t(380, 84, "礼最后保的，是最上面那个人", 9, BR)
    s.rc(230, 126, 300, 44, LINE, sw=0.9)
    s.t(380, 154, "礼　为　柄", 10, LG)
    s.arr(380, 176, 380, 200, BR, 1.0)
    s.rc(160, 206, 190, 56, BR, sw=1.1)
    s.t(255, 238, "治政", 11, BR)
    s.rc(410, 206, 190, 56, INK, sw=1.0)
    s.t(505, 238, "安君", 11)
    s.t(255, 282, "向外施", 8, LG)
    s.t(505, 282, "向内安", 8, LG)
    s.t(380, 316, "不是加威，是减危", 9, BR)
    s.t(380, 348, "上不安，则民不可治", 9, LG)
    s.t(380, 374, "真正的尊，从安里长出来", 9, BR)
    s.save("lj1031a-zhi-zheng-an-jun")


def f1032a():
    s = S()
    s.t(380, 56, "政不正，则君位危", 12, INK)
    s.t(380, 84, "先把病因写在最上面", 9, BR)
    s.rc(200, 128, 170, 56, BR, sw=1.1)
    s.t(285, 162, "政不正", 11, BR)
    s.arr(388, 156, 400, 156, BR, 1.0)
    s.rc(410, 128, 170, 56, OCH, sw=1.1)
    s.t(495, 162, "君位危", 11, OCH)
    s.t(380, 208, "正者，中于礼之谓", 9, LG)
    s.t(380, 240, "危不是已倒，是将倒", 9, BR)
    s.ln(140, 270, 620, 270, LINE, 0.9)
    s.t(380, 298, "归因的起点，决定批评的力度", 9, BR)
    s.t(380, 348, "没有准绳的批评，只是情绪", 9, LG)
    s.t(380, 374, "看得见将倒，才有救的余地", 9, LG)
    s.save("lj1032a-zheng-bu-zheng")


def f1033a():
    s = S()
    s.t(380, 56, "大臣倍　小臣窃", 12, INK)
    s.t(380, 84, "位一不稳，上层找出路，下层找便宜", 9, BR)
    s.rc(220, 126, 320, 46, OCH, sw=1.0)
    s.t(380, 155, "君位危", 11, OCH)
    s.arr(290, 180, 250, 210, BR, 1.0)
    s.arr(470, 180, 510, 210, BR, 1.0)
    s.rc(150, 216, 190, 60, INK, sw=1.0)
    s.t(245, 242, "大臣·倍", 10)
    s.t(245, 262, "背君行私，越关而去", 8, LG)
    s.rc(420, 216, 190, 60, INK, sw=1.0)
    s.t(515, 242, "小臣·窃", 10)
    s.t(515, 262, "盗府库", 8, LG)
    s.t(380, 296, "上层失义，下层失耻", 9, LG)
    s.t(380, 322, "信一失，上者走，下者偷", 9, BR)
    s.t(380, 348, "先看是什么让人不必好", 9, BR)
    s.save("lj1033a-da-chen-bei-xiao-chen-qie")


def f1034a():
    s = S()
    s.t(380, 56, "刑肃而俗敝", 12, INK)
    s.t(380, 84, "越乱越严，越严越乱", 9, BR)
    s.rc(190, 126, 160, 56, OCH, sw=1.1)
    s.t(270, 150, "刑肃", 11, OCH)
    s.t(270, 172, "峻急", 8, LG)
    s.rc(410, 126, 160, 56, INK, sw=1.0)
    s.t(490, 150, "俗敝", 11)
    s.t(490, 172, "凋残", 8, LG)
    s.ln(140, 200, 620, 200, LINE, 0.9)
    s.t(380, 224, "愚君无奈此何，唯知暴怒", 9, LG)
    s.t(380, 254, "手段的猛烈，与把握成反比", 9, BR)
    s.t(380, 284, "以情绪立法，法随情绪而变", 9, OCH)
    s.t(380, 320, "法要落在风俗上，俗散则法无所附", 9, BR)
    s.t(380, 350, "最严的地方，常也是最破的地方", 9, LG)
    s.save("lj1034a-xing-su-su-bi")


def f1035a():
    s = S()
    s.t(380, 56, "法无常而礼无列", 12, INK)
    s.t(380, 84, "一横一竖，两轴皆失", 9, BR)
    s.ln(380, 118, 380, 290, LINE, 1.3)
    s.ln(150, 204, 610, 204, LINE, 1.3)
    s.t(552, 194, "法·横", 8, LG, anchor="start")
    s.t(392, 130, "礼·纵", 8, BR, anchor="start")
    s.dot(380, 204, 3, OCH)
    s.t(380, 316, "法管可否，礼管上下", 9, LG)
    s.t(380, 344, "法一失准，礼立刻失序", 9, BR)
    s.t(380, 372, "仪式的形还在，礼的骨已散", 9, OCH)
    s.save("lj1035a-fa-wu-chang-li-wu-lie")


def f1036a():
    s = S()
    s.t(380, 56, "礼无列，则士不事", 12, INK)
    s.t(380, 84, "士不肯做，不是不肯，是不知算什么", 9, BR)
    s.rc(230, 126, 300, 54, INK, sw=0.9)
    s.t(380, 152, "礼无列", 11)
    s.t(380, 172, "位次散", 8, LG)
    s.arr(380, 186, 380, 214, BR, 1.0)
    s.rc(250, 218, 260, 54, BR, sw=1.1)
    s.t(380, 244, "士不事其事", 10, BR)
    s.t(380, 292, "无名之事，士不肯做", 9, LG)
    s.t(380, 322, "身走可见，心退难测", 9, LG)
    s.ln(140, 340, 620, 340, LINE, 0.9)
    s.t(380, 364, "最懂的人最先沉默，沉默是最重的批评", 9, BR)
    s.save("lj1036a-li-wu-lie-shi-bu-shi")


def f1037a():
    s = S()
    s.t(380, 56, "民弗归", 12, INK)
    s.t(380, 84, "不是逃，是不肯把这里当家", 9, BR)
    s.rc(190, 126, 160, 56, OCH, sw=1.1)
    s.t(270, 150, "刑肃", 10, OCH)
    s.rc(410, 126, 160, 56, INK, sw=1.0)
    s.t(490, 150, "俗敝", 10)
    s.ln(140, 200, 620, 200, LINE, 0.9)
    s.t(380, 226, "同因两果：法失，民散", 9, LG)
    s.t(380, 258, "服是畏，归是愿", 9, BR)
    s.t(380, 290, "留人容易，留心难", 9, OCH)
    s.t(380, 326, "制度的最后检验：人愿不愿意留下", 9, BR)
    s.t(380, 356, "先列症状，最后下诊断", 9, LG)
    s.save("lj1037a-min-fu-gui")


def f1038a():
    s = S()
    s.t(380, 56, "是谓疵国", 12, INK)
    s.t(380, 84, "说病，不说亡", 9, BR)
    rows = (("君危于上", "臣叛于下"), ("刑肃严重", "风俗凋敝"))
    for i, (a, b) in enumerate(rows):
        y = 130 + i * 56
        s.rc(150, y, 200, 44, INK, sw=0.9)
        s.t(250, y + 28, a, 9)
        s.rc(410, y, 200, 44, INK, sw=0.9)
        s.t(510, y + 28, b, 9)
    s.ln(140, 256, 620, 256, LINE, 0.9)
    s.t(380, 266, "皆国之病：不是一处，是一身", 9, OCH)
    s.rc(280, 282, 200, 40, BR, sw=1.2)
    s.t(380, 308, "疵国", 12, BR)
    s.t(380, 350, "判得重，却留了救的口", 9, BR)
    s.save("lj1038a-ci-guo")


for fn in (f1029a, f1030a, f1031a, f1032a, f1033a, f1034a, f1035a, f1036a, f1037a, f1038a):
    fn()
print("story done")
