# -*- coding: utf-8 -*-
"""v0.1.149 批（LJ1251-LJ1260）图一·故事图"""
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"


class S:
    def __init__(self):
        self.b = ['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>' % (P, BR),
                  '<line x1="40" y1="330" x2="720" y2="330" stroke="%s" stroke-width="1.1"/>' % BR]

    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, c, w, d))

    def rc(self, x, y, w, h, c=INK, sw=1.1):
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, c, sw))

    def dot(self, x, y, r=3.0, c=INK):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c))

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x, y, size, c, anchor, FONT, s))

    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1, y1, x2, y2, c, w)
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L
        k = 7
        self.ln(x2, y2, x2 - ux * k + uy * k * 0.5, y2 - uy * k - ux * k * 0.5, c, w)
        self.ln(x2, y2, x2 - ux * k - uy * k * 0.5, y2 - uy * k + ux * k * 0.5, c, w)

    def ring(self, x, y, r=8, c=INK, sw=1.1):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, c, sw))

    def path(self, d, c=INK, w=1.4):
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (d, c, w))

    def save(self, key):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n"
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(svg)


def f1251a():
    s = S()
    s.t(380, 56, "接子择日：五等之牲", 15, INK)
    s.t(380, 84, "等级不是后来的，是礼自带的", 10, LG)
    steps = [("庶人", "特豚"), ("士", "特豕"), ("大夫", "少牢"), ("国君世子", "大牢")]
    for i, (a, b) in enumerate(steps):
        y = 108 + i * 40
        s.rc(220, y, 90, 30, INK, 0.9)
        s.t(265, y + 20, a, 9, INK)
        s.rc(330, y, 80, 30, OCH if i == 3 else BR, 0.9)
        s.t(370, y + 20, b, 9, OCH if i == 3 else BR)
    s.t(440, 128, "非冢子", 9, INK, 'start')
    s.t(440, 154, "皆降一等", 9, OCH, 'start')
    s.t(380, 300, "择日：喜事也要择时", 9, BR)
    s.t(380, 320, "一个「皆」字，管住所有例外", 9, LG)
    s.save("lj1251a-jie-zi")


def f1252a():
    s = S()
    s.t(380, 56, "孺子室：三人守一室", 15, INK)
    s.t(380, 84, "择人不看貌，看六个字", 10, LG)
    s.rc(300, 112, 160, 150, INK, 1.2)
    s.t(380, 138, "孺子室", 10, INK)
    s.ring(380, 196, 34, OCH, 1.2)
    s.t(380, 200, "孺子", 9, OCH)
    s.t(180, 128, "子师", 9, INK, 'end')
    s.t(180, 148, "教善道", 8, LG, 'end')
    s.t(180, 190, "慈母", 9, INK, 'end')
    s.t(180, 210, "知嗜欲", 8, LG, 'end')
    s.t(180, 252, "保母", 9, INK, 'end')
    s.t(180, 272, "安居处", 8, LG, 'end')
    s.arr(214, 126, 296, 136, BR, 0.8)
    s.arr(214, 188, 296, 180, BR, 0.8)
    s.arr(214, 250, 296, 224, BR, 0.8)
    s.t(380, 288, "宽裕・慈惠・温良・恭敬・慎而寡言", 8, BR)
    s.t(380, 316, "他人无事不往——少打扰就是保护", 9, LG)
    s.save("lj1252a-ru-zi-shi")


def f1253a():
    s = S()
    s.t(380, 56, "翦发为鬌：留哪一撮", 15, INK)
    s.t(380, 84, "区别要可画，规矩要留退路", 10, LG)
    s.rc(190, 112, 170, 190, INK, 1.0)
    s.t(275, 138, "男・角", 10, INK)
    s.ring(275, 186, 40, BR, 0.8)
    s.dot(255, 186, 3, OCH)
    s.dot(295, 186, 3, OCH)
    s.t(275, 258, "夹囟两旁", 8, LG)
    s.rc(400, 112, 170, 190, OCH, 1.0)
    s.t(485, 138, "女・羁", 10, OCH)
    s.path("M 460 176 L 460 226 M 440 200 L 480 200", BR, 1.2)
    s.t(485, 258, "午达相通", 8, LG)
    s.t(380, 316, "否则男左女右：做不到也有办法", 9, LG)
    s.save("lj1253a-jian-fa")


def f1254a():
    s = S()
    s.t(380, 56, "当楣而立", 15, INK)
    s.t(380, 84, "见面的第一件事是站对位置", 10, LG)
    s.ln(140, 250, 620, 250, BR, 1.6)
    s.ln(140, 250, 140, 120, LG, 0.9)
    s.ln(620, 250, 620, 120, LG, 0.9)
    s.t(380, 282, "楣", 9, BR)
    s.rc(240, 150, 90, 74, INK, 1.0)
    s.t(285, 178, "夫", 11, INK)
    s.t(285, 204, "西乡", 9, LG)
    s.rc(430, 150, 90, 74, OCH, 1.0)
    s.t(475, 178, "妻・子", 11, OCH)
    s.t(475, 204, "东面", 9, LG)
    s.t(285, 296, "阼阶（主人）", 8, LG)
    s.t(475, 296, "当楣", 8, LG)
    s.t(380, 316, "相对，才叫相见", 9, LG)
    s.save("lj1254a-dang-mei")


def f1255a():
    s = S()
    s.t(380, 56, "三句话围住一个名", 15, INK)
    s.t(380, 84, "一敬、一循、一记", 10, LG)
    s.rc(120, 120, 150, 54, INK, 1.0)
    s.t(195, 154, "夫：钦有帅", 9, INK)
    s.rc(305, 120, 150, 54, OCH, 1.2)
    s.t(380, 148, "父：执右手", 9, OCH)
    s.t(380, 166, "咳而名之", 8, LG)
    s.rc(490, 120, 150, 54, INK, 1.0)
    s.t(565, 154, "妻：记有成", 9, INK)
    s.arr(272, 147, 300, 147, BR, 0.9)
    s.arr(458, 147, 486, 147, BR, 0.9)
    s.t(195, 210, "敬循善道", 8, LG)
    s.t(380, 210, "承颐而命", 8, LG)
    s.t(565, 210, "期其成德", 8, LG)
    s.t(380, 260, "执右手，是把「做事」交给他", 9, BR)
    s.t(380, 292, "名一落，两副担子同时上肩", 9, INK)
    s.t(380, 316, "先教父，才教子", 9, LG)
    s.save("lj1255a-ming-zi")


def f1256a():
    s = S()
    s.t(380, 56, "书为二，藏三级", 15, INK)
    s.t(380, 84, "礼把「记得」做成了制度", 10, LG)
    s.rc(90, 112, 170, 60, INK, 1.0)
    s.t(175, 138, "宰：书名", 9, INK)
    s.t(175, 158, "某年某月某日某生", 7, LG)
    s.arr(264, 142, 306, 142, BR, 1.0)
    s.rc(310, 112, 140, 60, BR, 1.0)
    s.t(380, 138, "闾史", 9, BR)
    s.t(380, 158, "书为二", 8, LG)
    s.arr(380, 176, 380, 200, BR, 0.9)
    s.rc(310, 202, 140, 44, BR, 0.9)
    s.t(380, 228, "其一藏闾府", 8, BR)
    s.arr(452, 142, 494, 142, BR, 1.0)
    s.rc(498, 112, 170, 60, INK, 1.0)
    s.t(583, 138, "州史→州伯", 9, INK)
    s.t(583, 158, "藏州府", 8, LG)
    s.t(380, 280, "只记年月日，不记吉凶相貌", 9, BR)
    s.t(380, 306, "大事之后归于常：食如养礼", 9, LG)
    s.t(380, 322, "备份这件事，礼已经做了", 9, LG)
    s.save("lj1256a-shu-er")


def f1257a():
    s = S()
    s.t(380, 56, "世子生：一起洗，一起站", 15, INK)
    s.t(380, 84, "同洁才是同敬", 10, LG)
    s.rc(140, 116, 190, 140, INK, 1.0)
    s.t(235, 144, "君", 11, INK)
    s.t(235, 172, "沐浴・朝服", 9, LG)
    s.t(235, 202, "立阼・西乡", 9, LG)
    s.t(235, 232, "名之", 9, BR)
    s.rc(430, 116, 190, 140, OCH, 1.0)
    s.t(525, 144, "夫人", 11, OCH)
    s.t(525, 172, "亦如之", 9, LG)
    s.t(525, 202, "同立阼阶", 9, LG)
    s.t(380, 200, "同立", 10, BR)
    s.ln(120, 288, 640, 288, BR, 0.8)
    s.t(380, 316, "子由西阶升：新来者不由主位", 9, LG)
    s.save("lj1257a-shi-zi-sheng")


def f1258a():
    s = S()
    s.t(380, 56, "适庶见父：留动作，去言语", 15, INK)
    s.t(380, 84, "省的是辞，不是礼", 10, LG)
    s.rc(140, 112, 200, 76, INK, 1.0)
    s.t(240, 140, "世子", 10, INK)
    s.t(240, 168, "阼阶・执右手・有辞", 8, LG)
    s.rc(420, 112, 200, 76, OCH, 1.0)
    s.t(520, 140, "适子・庶子", 10, OCH)
    s.t(520, 168, "外寝・抚首・无辞", 8, LG)
    s.t(380, 220, "降其处　简其手　省其辞", 9, BR)
    s.t(380, 262, "咳而名之，仍留着", 9, INK)
    s.t(380, 300, "等级先落在空间", 9, LG)
    s.t(380, 322, "礼宁可少说，不肯少做", 9, LG)
    s.save("lj1258a-wai-qin")


def f1259a():
    s = S()
    s.t(380, 56, "名子三禁", 15, INK)
    s.t(380, 84, "为将来避讳的人打算", 10, LG)
    for i, (a, b) in enumerate([("不以日月", "干支・月名"), ("不以国", "国名"), ("不以隐疾", "暗疾")]):
        x = 120 + i * 180
        s.rc(x, 124, 150, 90, INK, 1.0)
        s.t(x + 75, 156, a, 10, INK)
        s.t(x + 75, 186, b, 8, LG)
    s.rc(380, 232, 300, 44, OCH, 1.0)
    s.t(530, 260, "大夫士之子，不与世子同名", 9, OCH)
    s.t(380, 300, "为其难讳也——限制来自他人", 9, BR)
    s.t(380, 322, "不占公共的词，名里不带短处", 9, LG)
    s.save("lj1259a-san-jin")


def f1260a():
    s = S()
    s.t(380, 56, "妾生子：礼之如始入室", 15, INK)
    s.t(380, 84, "以「重来」化解「已卑」", 10, LG)
    s.rc(110, 112, 220, 60, INK, 1.0)
    s.t(220, 138, "妻", 10, INK)
    s.t(220, 158, "日再问・燕寝", 8, LG)
    s.rc(430, 112, 220, 60, OCH, 1.0)
    s.t(540, 138, "妾", 10, OCH)
    s.t(540, 158, "日一问・内寝", 8, LG)
    s.rc(180, 200, 400, 60, BR, 1.0)
    s.t(380, 226, "礼之如始入室", 11, BR)
    s.t(380, 248, "待她如初嫁入门之时", 8, LG)
    s.t(380, 294, "君已食，彻焉，使之特馂", 9, INK)
    s.t(380, 322, "余食给她，是给她一份独享的时刻", 9, LG)
    s.save("lj1260a-qie-sheng")


for fn in (f1251a, f1252a, f1253a, f1254a, f1255a,
           f1256a, f1257a, f1258a, f1259a, f1260a):
    fn()
print("done 10 story 149")
