# -*- coding: utf-8 -*-
import os, sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG, LINE
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"


class S:
    def __init__(self):
        self.b = ['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>' % (P, BR)]

    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, c, w, d))

    def rc(self, x, y, w, h, c=INK, sw=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, c, sw, d))

    def cir(self, x, y, r, c=BR, w=1.0):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, c, w))

    def p(self, d, c=BR, w=1.2, fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (d, fill, c, w))

    def pt(self, x, y, r=2.5, c=BR):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c))

    def t(self, x, y, s, size=10, c=LG, anchor='middle', ls=0):
        a = ' letter-spacing="%s"' % ls if ls else ''
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s"%s>%s</text>' % (x, y, size, c, anchor, FONT, a, s))

    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1, y1, x2, y2, c, w)
        ang = math.atan2(y2 - y1, x2 - x1)
        for k in (0.42, -0.42):
            self.ln(x2, y2, x2 - 9 * math.cos(ang - k), y2 - 9 * math.sin(ang - k), c, w)

    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")


def a1876():
    s = S()
    s.t(380, 44, "进俯退俯", 14, INK)
    s.t(380, 68, "曲不是罪，不齐才是", 10, LG)
    for i in range(4):
        s.p("M%d,170 q10,20 0,40" % (250 + i * 46), BR, 1.1)
        s.p("M%d,240 q10,20 0,40" % (250 + i * 46), LINE, 1.1)
    s.t(330, 300, "众身各曲", 8.5, LG)
    s.rc(430, 180, 120, 90, OCH, 1.1)
    s.t(490, 214, "行伍散", 9, OCH)
    s.t(490, 238, "无一节", 8, LG)
    s.t(380, 350, "古乐之齐在直身俱进俱退", 10, LG)
    s.t(380, 378, "新乐之病不在曲，在人人各曲", 8.5, LG)
    s.save("lj1876a-jin-fu")


def a1877():
    s = S()
    s.t(380, 44, "奸声以滥，溺而不止", 14, INK)
    s.t(380, 68, "不是人不肯止，是声里无器可止", 10, LG)
    s.ln(180, 200, 580, 200, LINE, 1.0)
    for i in range(6):
        s.p("M%d,200 Q%d,240 %d,200" % (200 + i * 60, 230 + i * 60, 260 + i * 60), BR if i < 3 else OCH, 1.1)
    s.t(300, 268, "滥：越来越满", 8.5, LG)
    s.rc(430, 300, 150, 56, LINE, 1.0)
    s.t(505, 324, "无相无雅", 9, OCH)
    s.t(380, 170, "声自流而人不自持", 8.5, LG)
    s.t(380, 386, "治乱之器，先备而后言和", 8.5, LG)
    s.save("lj1877a-jian-sheng")


def a1878():
    s = S()
    s.t(380, 44, "优侏獶杂，不知父子", 14, INK)
    s.t(380, 68, "场先乱，伦后亡", 10, LG)
    s.rc(230, 170, 90, 60, BR, 1.0)
    s.t(275, 194, "优", 9, INK)
    s.t(275, 214, "戏", 8, LG)
    s.rc(335, 170, 90, 60, BR, 1.0)
    s.t(380, 194, "侏", 9, INK)
    s.t(380, 214, "短", 8, LG)
    s.rc(440, 170, 90, 60, OCH, 1.0)
    s.t(485, 194, "獶", 9, OCH)
    s.t(485, 214, "如猴", 8, LG)
    s.t(300, 268, "男女无别", 9, LG)
    s.arr(380, 290, 380, 330, BR, 0.9)
    s.rc(310, 336, 140, 50, OCH, 1.1)
    s.t(380, 366, "不知父子", 9, OCH)
    s.t(380, 412, "不是忘了伦，是场里已无位可放", 8.5, LG)
    s.save("lj1878a-you-zhu")


def a1879():
    s = S()
    s.t(380, 44, "乐终，不可以语，不可以道古", 14, INK)
    s.t(380, 68, "散场之后，还剩什么", 10, LG)
    s.ln(200, 236, 560, 236, LINE, 1.0)
    s.t(230, 220, "古乐终", 8.5, LG)
    s.t(530, 220, "新乐终", 8.5, OCH)
    s.arr(250, 260, 250, 300, BR, 0.8)
    s.arr(510, 260, 510, 300, OCH, 0.8)
    s.t(250, 322, "可语·可道古", 8, BR)
    s.t(510, 322, "无可语·无可溯", 8, OCH)
    s.t(380, 372, "判高下不在开头热闹，在终了可语", 9, LG)
    s.t(380, 392, "热闹不判，终了才判", 8.5, LG)
    s.save("lj1879a-bu-ke-yu")


def a1880():
    s = S()
    s.t(380, 44, "所问者乐也，所好者音也", 14, INK)
    s.t(380, 68, "名高而实下", 10, LG)
    s.rc(210, 180, 140, 60, BR, 1.1)
    s.t(280, 204, "所问", 9, INK)
    s.t(280, 226, "乐", 8.5, LG)
    s.rc(420, 180, 140, 60, OCH, 1.1)
    s.t(490, 204, "所好", 9, OCH)
    s.t(490, 226, "音", 8.5, LG)
    s.ln(280, 244, 280, 290, BR, 0.8, "4,3")
    s.ln(490, 244, 490, 290, OCH, 0.8, "4,3")
    s.t(280, 310, "名", 8, BR)
    s.t(490, 310, "实", 8, OCH)
    s.t(380, 356, "终身问乐而好音", 10, LG)
    s.t(380, 384, "把两个词摆在自己面前", 8.5, LG)
    s.save("lj1880a-suo-hao")


def a1881():
    s = S()
    s.t(380, 44, "与音相近而不同", 14, INK)
    s.t(380, 68, "材料同，根上不同", 10, LG)
    s.rc(220, 176, 130, 130, BR, 1.0)
    s.t(285, 214, "音", 9, INK)
    s.t(285, 244, "心邪声乱", 8, LG)
    s.rc(410, 176, 130, 130, OCH, 1.0)
    s.t(475, 214, "乐", 9, OCH)
    s.t(475, 244, "德正声和", 8, LG)
    s.t(380, 200, "同", 8.5, LG)
    s.t(380, 340, "同一套律吕，两种立与不立", 9, LG)
    s.t(380, 368, "相近故易混，不同故须辨", 9, LG)
    s.t(380, 386, "这一堆材料，立起来没有", 8.5, LG)
    s.save("lj1881a-xiang-jin")


def a1882():
    s = S()
    s.t(380, 44, "此之谓大当", 14, INK)
    s.t(380, 68, "六件俱到，才叫当", 10, LG)
    for i, nm in enumerate(["天地顺", "四时当", "民有德", "谷昌", "无疫", "无妖祥"]):
        x = 170 + (i % 3) * 150
        y = 160 + (i // 3) * 74
        s.rc(x, y, 130, 50, BR if i < 3 else OCH, 1.0)
        s.t(x + 65, y + 30, nm, 8, INK if i < 3 else OCH)
    s.t(380, 330, "乐在最末：先有一世之当", 10, LG)
    s.t(380, 358, "世不当，乐再工也是空响", 9, LG)
    s.t(380, 386, "先问所载的那一世，当不当", 8.5, LG)
    s.save("lj1882a-da-dang")


def a1883():
    s = S()
    s.t(380, 44, "父子君臣，以为纪纲", 14, INK)
    s.t(380, 68, "位不立，和是假和", 10, LG)
    s.ln(380, 160, 380, 240, LINE, 1.0)
    s.ln(240, 160, 520, 160, LINE, 1.0)
    for i, nm in enumerate(["父", "子", "君", "臣"]):
        s.cir(240 + i * 93, 296, 4, BR, 0.9)
        s.t(240 + i * 93, 322, nm, 9, INK)
    s.t(380, 354, "纲举则目张，各得其位", 9.5, LG)
    s.t(380, 382, "纪纲正，天下定；伦不立，乐无所附", 8.5, LG)
    s.save("lj1883a-ji-gang")


def a1884():
    s = S()
    s.t(380, 44, "正六律，和五声，弦歌诗颂", 14, INK)
    s.t(380, 68, "律·声·诗，三级相属", 10, LG)
    for i, nm in enumerate(["律", "声", "诗"]):
        s.rc(230 + i * 100, 180, 80, 60, BR if i < 2 else OCH, 1.1)
        s.t(270 + i * 100, 208, nm, 11, INK if i < 2 else OCH)
        s.t(270 + i * 100, 230, ["正", "和", "颂"][i], 8, LG)
        if i < 2:
            s.arr(316 + i * 100, 210, 326 + i * 100, 210, BR, 0.7)
    s.arr(380, 260, 380, 300, BR, 0.9)
    s.rc(310, 306, 140, 50, OCH, 1.1)
    s.t(380, 336, "德音", 10, OCH)
    s.t(380, 382, "所载者德，才叫乐；否则只是音", 9.5, LG)
    s.t(380, 410, "看声里载的是什么", 8.5, LG)
    s.save("lj1884a-de-yin")


def a1885():
    s = S()
    s.t(380, 44, "莫其德音，其德克明", 14, INK)
    s.t(380, 68, "七目皆从「莫」发出", 10, LG)
    s.cir(300, 216, 30, OCH, 1.2)
    s.t(300, 222, "莫", 11, OCH)
    s.t(300, 262, "静定", 8, LG)
    for i, nm in enumerate(["明", "类", "长", "君", "顺", "比"]):
        ang = -1.0 + i * 0.4
        x, y = 300 + 150 * abs(0.85), 216 - 60 + i * 26
        s.rc(450, y, 40, 22, BR, 1.0)
        s.t(470, y + 15, nm, 8, INK)
        s.arr(332, 216, 446, y + 11, LINE, 0.7)
    s.t(380, 372, "静定而后能照临、无私、教、政、和、择善", 8.5, LG)
    s.t(380, 398, "缺一条，音便缺那一块", 8.5, LG)
    s.save("lj1885a-mo-de")


a1876(); a1877(); a1878(); a1879(); a1880()
a1881(); a1882(); a1883(); a1884(); a1885()
print("ok")
