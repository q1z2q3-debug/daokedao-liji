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

    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")


def a1800():
    s = S()
    s.t(380, 44, "凡奸声感人，而逆气应之", 14, INK)
    s.t(380, 68, "坏东西不是塞进来的，是被请出来的", 10, LG)
    s.cir(200, 232, 44, LINE, 1.0)
    s.t(200, 238, "奸声", 11, LG)
    s.t(200, 300, "外来", 8.5, LG)
    s.cir(560, 232, 44, OCH, 1.2)
    s.t(560, 238, "逆气", 11, OCH)
    s.t(560, 300, "内起", 8.5, OCH)
    s.ln(248, 216, 500, 216, BR, 1.0)
    s.p("M500,216 L488,210 L488,222", BR, 0.9, "none")
    s.ln(512, 248, 260, 248, BR, 1.0)
    s.p("M260,248 L272,242 L272,254", BR, 0.9, "none")
    s.t(380, 186, "应", 9.5, BR)
    s.t(380, 340, "不是声把人弄坏，是心里那股气先应了", 9, BR)
    s.t(380, 366, "奸声唤不出人心里没有的东西", 9, LG)
    s.t(380, 392, "外面只负责敲门，开门的是里面那股气", 8.5, BR)
    s.save("lj1800a-jian-sheng")


def a1801():
    s = S()
    s.t(380, 44, "逆气成象，而淫乐兴焉", 14, INK)
    s.t(380, 68, "先是应了一声，后来成了风格", 10, LG)
    for i, (w, h, y) in enumerate([(14, 6, 250), (26, 12, 236), (44, 22, 216), (70, 38, 186)]):
        s.rc(380 - w / 2, y, w, h, BR if i < 3 else OCH, 1.0)
    s.t(380, 266, "", 8.5, LG)
    s.t(300, 214, "应", 9, LG)
    s.t(300, 194, "习", 9, LG)
    s.t(300, 168, "成象", 9, OCH)
    s.t(380, 306, "一点点积，最后有了一件作品", 9, BR)
    s.t(380, 340, "起初其奸邪未甚，久了不可救止", 9, LG)
    s.t(380, 366, "到了成象，靠劝是劝不回来的", 8.5, BR)
    s.t(380, 392, "所以防要防在「应」的时候", 8.5, BR)
    s.save("lj1801a-cheng-xiang")


def a1802():
    s = S()
    s.t(380, 44, "正声感人，而顺气应之", 14, INK)
    s.t(380, 68, "好话也得有人肯应", 10, LG)
    s.cir(200, 232, 44, LINE, 1.0)
    s.t(200, 238, "正声", 11, LG)
    s.cir(560, 232, 44, BR, 1.1)
    s.t(560, 238, "顺气", 11, BR)
    s.ln(248, 216, 500, 216, BR, 1.0)
    s.p("M500,216 L488,210 L488,222", BR, 0.9, "none")
    s.ln(512, 248, 260, 248, BR, 1.0)
    s.p("M260,248 L272,242 L272,254", BR, 0.9, "none")
    s.t(380, 186, "应", 9.5, BR)
    s.t(380, 330, "善恶走的是同一条路：外有所感，内有所应", 9, BR)
    s.t(380, 356, "正声再正，气不应，也进不去", 9, LG)
    s.t(380, 382, "教化的一半在声音，一半在肯应", 8.5, BR)
    s.save("lj1802a-zheng-sheng")


def a1803():
    s = S()
    s.t(380, 44, "顺气成象，而和乐兴焉", 14, INK)
    s.t(380, 68, "好风气也是一天天养出来的", 10, LG)
    for i, (w, h, y) in enumerate([(14, 6, 264), (26, 12, 250), (44, 22, 226), (70, 38, 186)]):
        s.rc(380 - w / 2, y, w, h, BR if i < 4 else OCH, 1.0)
    s.t(380, 292, "应—习—成象—兴", 9, BR)
    s.t(380, 330, "颂声不是下令作的，是天下太平久了自然起来的", 9, BR)
    s.t(380, 356, "善恶都不是一次决定，都是长期积累", 9, LG)
    s.t(380, 382, "想让一个地方有好声音，先得有那股顺气", 8.5, BR)
    s.save("lj1803a-he-yue")


def a1804():
    s = S()
    s.t(380, 44, "倡和有应", 14, INK)
    s.t(380, 68, "你唱什么，就有什么来和", 10, LG)
    s.t(150, 176, "倡：先唱", 9, OCH)
    s.t(610, 176, "和：后应", 9, OCH)
    for i in range(3):
        x = 210 + i * 60
        s.p("M%d,232 Q%d,210 %d,232" % (x, x + 30, x + 60), BR, 0.9)
    s.ln(210, 232, 390, 232, LG, 0.9)
    s.pt(330, 232, 3, OCH)
    s.t(330, 258, "声", 8.5, LG)
    for i in range(3):
        x = 430 + i * 60
        s.p("M%d,232 Q%d,254 %d,232" % (x, x + 30, x + 60), BR, 0.9)
    s.ln(430, 232, 610, 232, LG, 0.9)
    s.pt(490, 232, 3, BR)
    s.t(490, 258, "气", 8.5, LG)
    s.t(380, 296, "声先唱，气后和：次序不可倒", 9, BR)
    s.t(380, 322, "善倡则善和，恶倡则恶和", 9.5, BR)
    s.t(380, 348, "责任放在「倡」的一边：先发声的人先担", 9, LG)
    s.t(380, 374, "沉默、敷衍、走过场，也是一种唱", 8.5, OCH)
    s.save("lj1804a-chang-he")


def a1805():
    s = S()
    s.t(380, 44, "回邪曲直，各归其分", 14, INK)
    s.t(380, 68, "什么种什么，各回各的地", 10, LG)
    s.rc(150, 190, 130, 100, BR, 1.0)
    s.t(215, 218, "善", 12, INK)
    for i in range(3):
        s.pt(186 + i * 32, 248, 2.4, BR)
    s.t(215, 320, "善归善分", 8.5, BR)
    s.rc(480, 190, 130, 100, LINE, 1.0)
    s.t(545, 218, "恶", 12, LG)
    for i in range(3):
        s.pt(516 + i * 32, 248, 2.4, OCH)
    s.t(545, 320, "恶归恶分", 8.5, OCH)
    s.t(380, 232, "各", 9, LG)
    s.t(380, 254, "归", 9, LG)
    s.ln(368, 232, 392, 232, LINE, 0.8, "3 3")
    s.t(380, 350, "分是界限，不是分数", 9.5, BR)
    s.t(380, 376, "善替恶担、恶借善名，都不会长久", 8.5, LG)
    s.t(380, 396, "时候到了，分自会清", 8.5, BR)
    s.save("lj1805a-ge-gui")


def a1806():
    s = S()
    s.t(380, 44, "万物之理，各以类相动", 14, INK)
    s.t(380, 68, "你跟什么同类，就被什么推着走", 10, LG)
    s.cir(300, 200, 24, BR, 1.0); s.t(300, 206, "类", 10, INK)
    s.cir(300, 310, 24, BR, 1.0); s.t(300, 316, "类", 10, INK)
    s.ln(300, 226, 300, 284, OCH, 1.2)
    s.p("M296,284 L300,276 L304,284", OCH, 0.9, "none")
    s.p("M296,226 L300,234 L304,226", OCH, 0.9, "none")
    s.t(360, 256, "相动", 9, OCH)
    s.cir(520, 200, 20, LINE, 0.9); s.t(520, 205, "他", 9, LG)
    s.cir(520, 310, 20, LINE, 0.9); s.t(520, 315, "他", 9, LG)
    s.ln(324, 200, 500, 200, LINE, 0.8, "4 3")
    s.ln(324, 310, 500, 310, LINE, 0.8, "4 3")
    s.t(380, 350, "不同类则不应：动的通道只有一条", 9, BR)
    s.t(380, 376, "过程是双向的、无声的，你自己未必觉察", 8.5, LG)
    s.t(380, 396, "问一句：我现在天天与什么同类", 8.5, BR)
    s.save("lj1806a-lei-dong")


def a1807():
    s = S()
    s.t(380, 44, "反情以和其志，比类以成其行", 14, INK)
    s.t(380, 68, "不是压住情绪，是把它转回本处", 10, LG)
    s.p("M170,250 Q230,180 300,250", BR, 1.1)
    s.p("M300,250 Q370,320 440,250", OCH, 1.1)
    s.pt(300, 250, 3.5, BR)
    s.t(235, 288, "情", 9, LG)
    s.t(486, 300, "转回本处", 8.5, OCH)
    s.t(300, 220, "反", 9, BR)
    s.t(530, 202, "比类", 10, OCH)
    s.cir(530, 250, 26, BR, 1.0)
    s.t(530, 256, "善", 10, INK)
    for i in range(3):
        s.cir(600 + i * 0, 0, 0, LINE, 0.1)
    s.ln(556, 250, 610, 250, BR, 0.9)
    s.cir(632, 250, 14, LINE, 0.9)
    s.t(632, 255, "行", 8.5, LG)
    s.t(380, 344, "一内一外：治内治外，缺一不可", 9, BR)
    s.t(380, 370, "情绪不必压，压了会反弹；要转", 9, LG)
    s.t(380, 394, "德行之成，一半靠自省，一半靠身边是什么人", 8.5, BR)
    s.save("lj1807a-fan-qing")


def a1808():
    s = S()
    s.t(380, 44, "奸声乱色不留聪明", 14, INK)
    s.t(380, 68, "不是不许它来，是不许它住", 10, LG)
    for i, (nm, sub) in enumerate([("耳目", "不留"), ("心术", "不接"), ("身体", "不设")]):
        y = 152 + i * 58
        s.rc(200, y, 360, 44, BR if i < 3 else OCH, 1.0)
        s.t(380, y + 28, nm + "：" + sub, 10, INK if i < 2 else OCH)
    s.ln(300, 196, 300, 210, LG, 0.8)
    s.ln(300, 254, 300, 268, LG, 0.8)
    s.t(660, 178, "来可以", 8.5, LG)
    s.t(660, 246, "住不行", 8.5, OCH)
    s.t(380, 340, "三关之序：由外入内，一路收紧", 9, BR)
    s.t(380, 364, "前两关守住了，第三关就无隙可乘", 9, LG)
    s.t(380, 388, "修养不在屏蔽，在清场——不让它过夜", 8.5, BR)
    s.save("lj1808a-san-guan")


def a1809():
    s = S()
    s.t(380, 44, "使耳目鼻口心知百体皆由顺正", 14, INK)
    s.t(380, 68, "守到无须守，才叫成", 10, LG)
    names = ["目", "耳", "鼻", "口", "心"]
    for i, nm in enumerate(names):
        x = 200 + i * 90
        s.cir(x, 220, 22, LINE, 0.9)
        s.t(x, 225, nm, 10, LG)
        s.ln(x, 242, 380, 288, BR, 0.7)
    s.rc(300, 288, 160, 36, OCH, 1.0)
    s.t(380, 312, "顺正", 11, OCH)
    s.ln(380, 324, 380, 342, BR, 1.0)
    s.t(380, 360, "行其义", 9.5, BR)
    s.t(380, 386, "不必时时把守，因为无处不顺", 8.5, LG)
    s.save("lj1809a-you-shun")


a1800(); a1801(); a1802(); a1803(); a1804(); a1805(); a1806(); a1807(); a1808(); a1809()
print("ok")
