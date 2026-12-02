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

    def pt(self, x, y, r=3, c=BR):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c))

    def p(self, d, c=BR, w=1.2, fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (d, fill, c, w))

    def t(self, x, y, s, size=10, c=LG, anchor='middle', ls=0):
        a = ' letter-spacing="%s"' % ls if ls else ''
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s"%s>%s</text>' % (x, y, size, c, anchor, FONT, a, s))

    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")


def s1748a():
    s = S()
    s.t(380, 44, "《大章》，章之也", 14, INK)
    s.t(380, 68, "乐名即德之评：一个字评一代", 10, LG)
    s.ln(80, 268, 680, 268, BR, 1.2)
    s.p("M300,268 A80,80 0 0 1 460,268", OCH, 1.4)
    s.t(380, 200, "章", 22, OCH)
    s.t(380, 230, "明也", 8.5, LG)
    s.t(380, 292, "尧德章明于天下", 9, BR)
    s.ln(120, 300, 250, 300, LINE, 0.8, "4 3")
    s.t(185, 320, "乐名", 8.5, LG)
    s.ln(120, 340, 250, 340, LINE, 0.8, "4 3")
    s.t(185, 360, "德评", 8.5, LG)
    s.t(560, 316, "名不副实", 9, LG, 'start')
    s.t(560, 340, "则乐为空名", 9, LG, 'start')
    s.t(380, 382, "郑云「《周礼》阙之，或作《大卷》」：对不上就记着对不上", 8.5, BR)
    s.save("lj1748a-da-zhang")


def s1749a():
    s = S()
    s.t(380, 44, "《咸池》，备矣", 14, INK)
    s.t(380, 68, "池之言施：德无一处不施，故曰备", 10, LG)
    for i in range(3):
        s.p("M180,%d Q380,%d 580,%d" % (200 + i * 26, 184 + i * 26, 200 + i * 26), BR if i == 0 else LINE, 1.2)
    s.t(380, 174, "咸：皆也", 9, OCH)
    for i in range(9):
        s.pt(200 + i * 45, 288, 3, LG)
    s.t(380, 312, "施：无一物不沾", 8.5, BR)
    s.t(380, 342, "池：施也——水散而为泽", 9, BR)
    s.t(380, 366, "备者，周遍无缺，非器具备足", 9, LG)
    s.t(380, 390, "尧增脩而用之：旧乐不废，只加修治", 8.5, BR)
    s.save("lj1749a-xian-chi")


def s1750a():
    s = S()
    s.t(380, 44, "《韶》，继也", 14, INK)
    s.t(380, 68, "韶之言绍：接上那条线，不是照抄那个样子", 10, LG)
    s.ln(120, 230, 360, 230, BR, 1.3)
    s.ln(400, 230, 640, 230, BR, 1.3)
    s.cir(380, 230, 9, OCH, 1.2)
    s.t(240, 210, "尧之德", 9, LG)
    s.t(520, 210, "舜之德", 9, LG)
    s.t(380, 258, "绍", 10, OCH)
    s.ln(380, 272, 380, 296, LINE, 0.8, "4 3")
    s.t(380, 316, "继其绪，非袭其迹", 9, BR)
    s.t(380, 348, "样子可以变，线不能断", 9, LG)
    s.t(380, 382, "孔子称《韶》尽美尽善：善在能续，不在能新", 8.5, BR)
    s.save("lj1750a-shao-ji")


def s1751a():
    s = S()
    s.t(380, 44, "《夏》，大也", 14, INK)
    s.t(380, 68, "光大是加厚，不是吹大", 10, LG)
    for i, (w, h) in enumerate([(70, 70), (130, 118), (196, 166)]):
        s.rc(380 - w / 2, 268 - h, w, h, BR if i == 2 else LINE, 1.1)
    s.t(380, 210, "大", 16, OCH)
    s.t(380, 292, "禹能光大尧舜之德", 9, BR)
    s.t(380, 322, "把中原治好，就是光大前人的德", 9, LG)
    s.t(380, 356, "自大是自己说大，光大是别人看得出大", 9, BR)
    s.t(380, 384, "禹三过家门不入：真大的，往往不喊", 8.5, LG)
    s.save("lj1751a-xia-da")


def s1752a():
    s = S()
    s.t(380, 44, "殷、周之乐尽矣", 14, INK)
    s.t(380, 68, "尽者，人事之理尽极，非乐之终止", 10, LG)
    s.ln(90, 250, 620, 250, BR, 1.3)
    names = ["大章", "咸池", "韶", "夏", "大濩", "大武"]
    for i, n in enumerate(names):
        x = 120 + i * 96
        s.cir(x, 250, 5, OCH if i < 4 else BR, 1.1)
        s.t(x, 274, n, 8, LG)
    s.t(240, 190, "文德", 9, OCH)
    s.t(515, 190, "武功", 9, OCH)
    s.ln(160, 200, 320, 200, LINE, 0.8)
    s.ln(435, 200, 595, 200, LINE, 0.8)
    s.rc(632, 282, 60, 60, LINE, 1.0, "3 3")
    s.t(662, 316, "尽", 11, OCH)
    s.t(380, 316, "为民除残伐暴，民得以生", 9, BR)
    s.t(380, 348, "手段从文德换成武功，目的没换", 9, BR)
    s.t(380, 382, "判断标准不是手段，是民得生全与否", 8.5, LG)
    s.save("lj1752a-jin-yi")


def s1753a():
    s = S()
    s.t(380, 44, "寒暑不时则疾，风雨不节则饥", 14, INK)
    s.t(380, 68, "不是讲天气，是给下文立一个比", 10, LG)
    d = []
    for i in range(0, 480, 4):
        d.append("%.0f,%.0f" % (150 + i, 200 - 46 * math.sin(i / 52.0)))
    s.p("M" + " L".join(d), BR, 1.2)
    s.ln(150, 220, 630, 220, LINE, 0.9, "4 3")
    s.t(150, 244, "以时为节", 8.5, LG)
    s.p("M500,200 L520,150", OCH, 1.2)
    s.t(540, 152, "过：疾", 8.5, OCH)
    s.p("M300,200 L320,258", OCH, 1.2)
    s.t(340, 258, "不及：饥", 8.5, OCH)
    s.t(380, 300, "寒暑喻教，风雨喻事", 9, BR)
    s.t(380, 330, "好东西给错了时候，就成害", 9, LG)
    s.t(380, 358, "给过了头，也成害", 9, LG)
    s.t(380, 386, "这一段讲的不是「要不要做」，是「几时做、做几分」", 8.5, BR)
    s.save("lj1753a-han-shu")


def s1754a():
    s = S()
    s.t(380, 44, "教者，民之寒暑也", 14, INK)
    s.t(380, 68, "伤的不是一个人，是一世的风气", 10, LG)
    s.ln(80, 296, 680, 296, BR, 1.2)
    s.ln(300, 296, 300, 228, BR, 1.2)
    s.ln(300, 258, 286, 242, LG, 0.9)
    s.ln(300, 258, 314, 242, LG, 0.9)
    s.t(300, 212, "时未至而强教", 8.5, OCH)
    s.ln(300, 296, 300, 316, LINE, 0.8, "3 3")
    s.ln(240, 316, 360, 316, LINE, 0.8, "3 3")
    s.t(300, 334, "民力未足", 8.5, LG)
    s.cir(560, 272, 26, OCH, 1.1)
    s.t(560, 278, "一世", 9.5, OCH)
    s.t(560, 316, "几十年才转得回来", 8.5, LG)
    s.t(380, 366, "一个人教坏了还能改，一世的风气坏了难转", 9, BR)
    s.t(380, 392, "分寸在：民有余力、心有所向之时", 8.5, LG)
    s.save("lj1754a-jiao-shi")


def s1755a():
    s = S()
    s.t(380, 44, "事者，民之风雨也", 14, INK)
    s.t(380, 68, "把人耗空了，事也就不成了", 10, LG)
    s.ln(120, 240, 560, 240, BR, 1.2)
    s.ln(120, 264, 560, 264, BR, 1.2)
    for i in range(6):
        x = 160 + i * 70
        s.ln(x, 240, x, 264, LINE, 0.8)
    s.pt(600, 252, 3.5, OCH)
    s.pt(630, 252, 3.5, OCH)
    s.pt(660, 252, 3.5, OCH)
    s.t(630, 234, "溢：无节", 8.5, OCH)
    s.t(380, 300, "教喻寒暑而曰伤，事喻风雨而曰无功", 9, BR)
    s.t(380, 328, "伤是暗损，无功是明耗", 9, LG)
    s.t(380, 356, "做了而无功，是把本钱也赔进去", 9, BR)
    s.t(380, 384, "节不是少做：该做的做到位，也是节", 8.5, LG)
    s.save("lj1755a-shi-jie")


def s1756a():
    s = S()
    s.t(380, 44, "以法治也，善则行象德矣", 14, INK)
    s.t(380, 68, "上头的品味，就是下头的风气", 10, LG)
    s.rc(120, 150, 130, 66, BR, 1.1)
    s.t(185, 190, "乐", 16, OCH)
    s.ln(250, 183, 300, 183, BR, 1.0)
    s.rc(300, 150, 130, 66, LINE, 1.1)
    s.t(365, 190, "法", 15, INK)
    s.ln(365, 216, 365, 250, BR, 1.0)
    s.t(365, 270, "民之行", 9, BR)
    s.ln(250, 282, 480, 282, LINE, 0.8, "4 3")
    s.t(365, 302, "象君之德", 9, OCH)
    s.t(380, 340, "乐善则治得其善，乐不善则治乖于法", 9, BR)
    s.t(380, 366, "民不看你怎么说，看你爱听什么", 9, LG)
    s.t(380, 390, "法可以立，风气却由乐来带", 8.5, BR)
    s.save("lj1756a-yi-fa")


s1748a(); s1749a(); s1750a(); s1751a(); s1752a(); s1753a(); s1754a(); s1755a(); s1756a()
print("ok")
