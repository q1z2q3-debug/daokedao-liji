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


def s1735a():
    s = S()
    s.t(380, 44, "行乎阴阳，而通乎鬼神", 14, INK)
    s.t(380, 68, "走在气里，才谈得上通到那头", 10, LG)
    s.ln(80, 250, 680, 250, BR, 1.2, "5 4")
    for i in range(9):
        x = 110 + i * 66
        s.pt(x, 250, 3.5, BR)
        s.t(x, 276, "阴" if i % 2 else "阳", 8.5, LG)
    s.rc(180, 172, 400, 56, LINE, 1.0, "3 3")
    s.t(380, 200, "礼：动静有常　乐：阴阳相摩", 9, INK)
    s.t(380, 222, "气和则四时应　——「四时玉烛」", 8.5, LG)
    s.ln(380, 172, 380, 140, BR, 1.0)
    s.t(380, 130, "通乎鬼神：祭则感", 9, OCH)
    s.t(380, 320, "先祭而后通，不是先通而后祭", 9, BR)
    s.rc(180, 334, 400, 28, LINE, 0.8, "4 3")
    s.t(380, 353, "通不是法术，是敬之至", 8, LG)
    s.t(380, 382, "心不到而求其应，那不是通，是赂", 8.5, BR)
    s.save("lj1735a-xing-tong")


def s1736a():
    s = S()
    s.t(380, 44, "穷高极远，而测深厚", 14, INK)
    s.t(380, 68, "到得了极处，才算真通", 10, LG)
    s.t(380, 96, "三光", 9, LG)
    for i in range(3):
        s.cir(160 + i * 70, 132 + i * 6, 7, BR, 1.1)
    s.t(380, 152, "穷：尽也，到尽处", 9, BR)
    s.ln(380, 168, 380, 208, BR, 1.0, "5 4")
    s.rc(90, 210, 190, 60, LINE, 0.9, "3 3")
    s.t(185, 234, "三光应礼乐而明", 8.5, LG)
    s.t(185, 256, "其应，非其力", 8, LG)
    s.t(380, 240, "测：知也，非丈量", 9, BR)
    s.rc(480, 210, 190, 60, LINE, 0.9, "3 3")
    s.t(575, 234, "山川应礼乐而瑞", 8.5, LG)
    s.t(575, 256, "其感，非其令", 8, LG)
    s.ln(120, 330, 640, 330, BR, 1.0)
    s.t(380, 300, "深厚：山川", 8.5, LG)
    s.t(380, 356, "看见的只是寻常，是因为没做到极处", 9, BR)
    s.t(380, 384, "穷高极远，说的是做到极处的功夫", 8.5, LG)
    s.save("lj1736a-qiong-ce")


def s1737a():
    s = S()
    s.t(380, 44, "乐著大始，而礼居成物", 14, INK)
    s.t(380, 68, "不是乐先礼后，是同时各居一头", 10, LG)
    s.ln(100, 246, 660, 246, BR, 1.2)
    s.cir(230, 246, 8, OCH, 1.2)
    s.cir(530, 246, 8, OCH, 1.2)
    s.t(230, 226, "乐：处大始", 9.5, OCH)
    s.t(530, 226, "礼：居成物", 9.5, OCH)
    s.t(230, 272, "百物之始主", 8.5, LG)
    s.t(530, 272, "禀天气而成形", 8.5, LG)
    s.ln(230, 246, 230, 196, LINE, 0.9)
    s.ln(530, 246, 530, 196, LINE, 0.9)
    s.t(230, 186, "象天", 8.5, LG)
    s.t(530, 186, "法地", 8.5, LG)
    s.t(380, 310, "「著」训「处」：不是显著，是处在那里", 9, BR)
    s.t(380, 340, "「居」是守住，不是占有", 8.5, LG)
    s.t(380, 378, "有始无成，物不成物；有成无始，物无所出", 8.5, BR)
    s.save("lj1737a-zhu-ju")


def s1738a():
    s = S()
    s.t(380, 44, "著不息者天也，著不动者地也", 14, INK)
    s.t(380, 68, "健不是忙，贞不是僵", 10, LG)
    s.ln(380, 108, 380, 330, BR, 1.2)
    for i in range(5):
        y = 128 + i * 44
        s.p("M330,%.0f Q355,%.0f 380,%.0f" % (y, y - 10, y), BR, 1.1)
        s.p("M430,%.0f Q405,%.0f 380,%.0f" % (y, y - 10, y), BR, 1.1)
    s.t(250, 150, "运生：动为了生", 9, BR, 'end')
    s.t(510, 150, "养物：静为了养", 9, BR, 'start')
    s.ln(160, 300, 320, 300, LINE, 0.9)
    s.ln(440, 300, 600, 300, LINE, 0.9)
    s.t(240, 292, "不息：不停止", 8.5, LG)
    s.t(520, 292, "不动：不移其位", 8.5, LG)
    s.t(380, 356, "该动的动到底，该守的守到底", 9, BR)
    s.t(380, 380, "不息的空转与不动的死守，都不算", 8.5, LG)
    s.save("lj1738a-bu-xi")


def s1739a():
    s = S()
    s.t(380, 44, "一动一静者，天地之间也", 14, INK)
    s.t(380, 68, "间不是空处，是百物", 10, LG)
    s.ln(80, 150, 680, 150, BR, 1.0)
    s.ln(80, 320, 680, 320, BR, 1.0)
    s.t(86, 142, "天", 9, LG, 'start')
    s.t(86, 336, "地", 9, LG, 'start')
    for i in range(4):
        x = 170 + i * 90
        s.p("M%d,286 L%d,264 L%d,286" % (x, x + 16, x + 32), BR, 1.0)
        s.t(x + 16, 302, "飞走", 8, LG)
    for i in range(3):
        x = 530 + i * 46
        s.ln(x, 286, x, 236, BR, 1.0)
        s.ln(x, 236, x - 6, 226, LINE, 0.8)
        s.ln(x, 236, x + 6, 226, LINE, 0.8)
        s.t(x, 302, "安伏", 8, LG)
    s.t(380, 200, "感阳则动，感阴则静", 9, BR)
    s.p("M300,182 L460,182", LINE, 0.9)
    s.t(380, 356, "天地说得再高，也要落到眼前这些物上", 9, BR)
    s.t(380, 380, "看得准一物之动静，就摸到天地一半", 8.5, LG)
    s.save("lj1739a-dong-jing")


def s1740a():
    s = S()
    s.t(380, 44, "故圣人曰「礼乐」云", 14, INK)
    s.t(380, 68, "讲到极处，只剩两个字，且要能用", 10, LG)
    s.rc(270, 108, 220, 76, OCH, 1.4)
    s.t(380, 142, "礼　乐", 20, OCH, 'middle', 4)
    s.t(380, 168, "云：如此说", 8.5, LG)
    s.ln(380, 184, 380, 214, BR, 1.0)
    s.t(380, 230, "分言：乐静　礼动", 9, BR)
    s.ln(380, 244, 380, 274, BR, 1.0)
    s.t(380, 290, "合用：同有动静，如百物", 9, BR)
    s.t(380, 320, "法天地：取法，不是等同", 9, LG)
    s.t(380, 356, "用不起来，就是还没讲到极处", 9, BR)
    s.t(380, 380, "一句话收尽一卷三十七", 8.5, LG)
    s.save("lj1740a-li-yue-yun")


s1735a(); s1736a(); s1737a(); s1738a(); s1739a(); s1740a()
print("ok")
