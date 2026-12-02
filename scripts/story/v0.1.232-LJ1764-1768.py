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


def s1764a():
    s = S()
    s.t(380, 44, "是故先王有大事，必有礼以哀之", 14, INK)
    s.t(380, 68, "悲伤也需要一个能安放它的形式", 10, LG)
    s.rc(160, 150, 440, 90, LINE, 1.0, "5 4")
    s.t(380, 190, "丧", 20, INK)
    s.t(380, 216, "大事：死丧", 8.5, LG)
    s.ln(380, 240, 380, 262, BR, 1.0)
    s.rc(300, 262, 160, 40, OCH, 1.1)
    s.t(380, 288, "礼：表其哀", 10, OCH)
    s.t(380, 328, "礼不禁哭，禁的是无序", 9, BR)
    s.t(380, 356, "哭有哭的节，服有服的等，日子有日子的限", 9, LG)
    s.t(380, 384, "不是压情，是替情撑住", 8.5, BR)
    s.save("lj1764a-da-shi")


def s1765a():
    s = S()
    s.t(380, 44, "有大福，必有礼以乐之", 14, INK)
    s.t(380, 68, "高兴也要有分寸，不然就成了疯", 10, LG)
    s.ln(160, 250, 600, 250, BR, 1.2)
    s.ln(180, 250, 180, 296, LG, 1.0)
    s.ln(580, 250, 580, 296, LG, 1.0)
    s.p("M250,250 Q250,214 286,214 Q322,214 322,250", OCH, 1.2)
    s.t(286, 236, "福", 12, OCH)
    s.p("M420,250 Q420,208 462,208 Q504,208 504,250", BR, 1.2)
    s.t(462, 232, "庆", 12, INK)
    s.t(380, 322, "祭祀、飨燕：礼之所托", 9, BR)
    s.t(380, 350, "喜要有托，不然喜就散了", 9, LG)
    s.t(380, 378, "上文酒祸，正是「大福无礼」的实例", 8.5, BR)
    s.save("lj1765a-da-fu")


def s1766a():
    s = S()
    s.t(380, 44, "哀乐之分，皆以礼终", 14, INK)
    s.t(380, 68, "情绪可以有，收场得有个样子", 10, LG)
    s.ln(380, 130, 380, 236, LINE, 1.0, "6 5")
    s.ln(120, 200, 360, 200, BR, 1.1)
    s.t(140, 188, "哀", 12, INK, 'start')
    s.ln(400, 200, 640, 200, BR, 1.1)
    s.t(600, 188, "乐", 12, INK, 'start')
    s.rc(340, 240, 80, 40, OCH, 1.1)
    s.t(380, 266, "礼", 13, OCH)
    s.t(380, 300, "情起于中，礼定其终", 8.5, LG)
    s.t(380, 356, "情自己收不住，礼替它收", 9.5, BR)
    s.t(380, 384, "哭有卒哭，喜有撤俎：事完了，情也就收了", 8.5, LG)
    s.save("lj1766a-ai-le-fen")


def s1767a():
    s = S()
    s.t(380, 44, "乐也者，圣人之所乐也", 14, INK)
    s.t(380, 68, "自己先被打动，才谈得上打动别人", 10, LG)
    s.cir(280, 226, 34, BR, 1.2)
    s.t(280, 232, "圣", 18, INK)
    s.t(280, 282, "先自乐于其中", 8.5, LG)
    for i in range(3):
        s.p("M340,%d Q384,%d 428,%d" % (200 + i * 26, 182 + i * 36, 200 + i * 26), LG if i else BR, 1.1)
    s.rc(452, 176, 96, 100, OCH, 1.1)
    s.t(500, 232, "乐", 17, OCH)
    s.t(380, 330, "「可以」二字：能善，非必善", 9.5, BR)
    s.t(380, 356, "善在所用，不在其器", 9, LG)
    s.t(380, 384, "先乐身，后化民", 8.5, BR)
    s.save("lj1767a-sheng-ren")


def s1768a():
    s = S()
    s.t(380, 44, "其感人深，其移风易俗，故先王著其教焉", 14, INK)
    s.t(380, 68, "风气可以改，但要有人长期去做", 10, LG)
    s.rc(280, 122, 200, 40, OCH, 1.1)
    s.t(380, 148, "司乐 · 著其教", 9.5, OCH)
    s.ln(380, 162, 380, 186, BR, 1.0)
    d = []
    for i in range(0, 240, 4):
        d.append("%.0f,%.0f" % (150 + i, 224 - 22 * math.sin(i / 44.0)))
    s.p("M" + " L".join(d), BR, 1.2)
    s.t(270, 262, "风：水土之气，数代乃移", 8.5, BR)
    d = []
    for i in range(0, 240, 8):
        d.append("%.0f,%.0f" % (380 + i, 224 + (10 if (i // 8) % 2 else -10)))
    s.p("M" + " L".join(d), OCH, 1.2)
    s.t(500, 262, "俗：君上之情，一年可变", 8.5, OCH)
    s.t(380, 310, "教国子，非一时之感", 9, BR)
    s.t(380, 340, "感人不难，难在使之常", 9.5, BR)
    s.t(380, 368, "深故须久，久故须官", 9, LG)
    s.t(380, 392, "分不清风与俗，急也白急", 8.5, LG)
    s.save("lj1768a-zhu-jiao")


s1764a(); s1765a(); s1766a(); s1767a(); s1768a()
print("ok")
