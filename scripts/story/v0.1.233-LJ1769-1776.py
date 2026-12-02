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


def s1769a():
    s = S()
    s.t(380, 44, "夫民有血气心知之性，而无哀乐喜怒之常", 13, INK)
    s.t(380, 68, "人不是天生定型的，是被感出来的", 10, LG)
    s.cir(380, 236, 56, BR, 1.2)
    s.pt(380, 236, 5, OCH)
    s.t(380, 166, "性：血气心知", 8.5, BR)
    for i in range(3):
        s.p("M260,%d Q380,%d 500,%d" % (236 + i * 22, 210 + i * 44, 236 + i * 22), LG, 1.0)
    s.t(380, 320, "情：哀乐喜怒，无常", 9, OCH)
    s.t(380, 352, "性是一定的，情是不定的", 9, BR)
    s.t(380, 380, "情无定，教化才有位置", 8.5, LG)
    s.save("lj1769a-xue-qi")


def s1770a():
    s = S()
    s.t(380, 44, "应感起物而动，然后心术形焉", 14, INK)
    s.t(380, 68, "一个人被什么打动，就露了他走哪条路", 10, LG)
    s.rc(150, 200, 90, 56, LINE, 1.0)
    s.t(195, 234, "物", 12, LG)
    s.ln(240, 228, 296, 228, BR, 1.0)
    s.cir(330, 228, 30, OCH, 1.2)
    s.t(330, 234, "动", 11, OCH)
    s.ln(360, 228, 420, 228, BR, 1.0)
    s.rc(420, 200, 110, 56, BR, 1.1)
    s.t(475, 234, "心术", 11, BR)
    s.t(380, 300, "不是心，是心所走的那条路", 9.5, BR)
    s.t(380, 330, "看他为什么动，比看他说什么准", 9, LG)
    s.t(380, 360, "乐出于人，还感人：如雨出山还雨山", 8.5, BR)
    s.t(380, 386, "所以做乐的人，先要看清自己的路", 8.5, LG)
    s.save("lj1770a-xin-shu")


def s1771a():
    s = S()
    s.t(380, 44, "志微、噍杀之音作，而民思忧", 14, INK)
    s.t(380, 68, "上头格局小，下头心就窄", 10, LG)
    s.ln(120, 214, 640, 214, LINE, 0.9, "5 4")
    s.t(150, 200, "不越此界", 8.5, LG, 'start')
    s.ln(120, 300, 640, 300, BR, 1.1)
    for i in range(14):
        x = 150 + i * 34
        s.ln(x, 300, x, 300 - (56 + (i % 3) * 10), LINE, 0.9)
    s.t(380, 328, "短促而碎：细", 9, OCH)
    s.t(380, 358, "君志细碎，故音噍杀", 9, BR)
    s.t(380, 386, "季札听《郑风》：其细已甚，民弗堪也", 8.5, LG)
    s.save("lj1771a-zhi-wei")


def s1772a():
    s = S()
    s.t(380, 44, "啴谐、慢易、繁文、简节之音作", 14, INK)
    s.t(380, 68, "让人松下来的东西，才是好东西", 10, LG)
    d = []
    for i in range(0, 470, 4):
        d.append("%.0f,%.0f" % (150 + i, 240 - 30 * math.sin(i / 78.0)))
    s.p("M" + " L".join(d), BR, 1.3)
    s.t(380, 176, "宽而有节", 9.5, OCH)
    s.t(380, 292, "文采多、节奏少：有余力，故不逼人", 9, BR)
    s.t(380, 322, "宽不是松散，是有余", 9, LG)
    s.t(380, 352, "好的东西让人松，坏的东西让人紧", 9, BR)
    s.t(380, 380, "啴、谐、慢、易、繁、简：六字皆是「有余」", 8.5, LG)
    s.save("lj1772a-chan-xie")


def s1773a():
    s = S()
    s.t(380, 44, "粗厉、猛起、奋末、广贲之音作", 14, INK)
    s.t(380, 68, "刚毅是好的，刚过了头就是暴", 10, LG)
    d = []
    for i in range(0, 480, 24):
        d.append("%.0f,%d" % (150 + i, 260 - (70 if (i // 24) % 2 else 110)))
    s.p("M" + " L".join(d), BR, 1.4)
    s.t(196, 138, "贲读为愤：气满", 8.5, OCH)
    s.t(380, 300, "粗而不精，猛而不缓，动而不静，满而不留", 9, BR)
    s.t(380, 328, "能打、能守、能任事，但不能容、不能久", 9, LG)
    s.t(380, 358, "刚毅可以用，要有宽裕来兜住", 9, BR)
    s.t(380, 386, "六条不判善恶，只判偏正", 8.5, LG)
    s.save("lj1773a-gang-yi")


def s1774a():
    s = S()
    s.t(380, 44, "廉直、劲正、庄诚之音作，而民肃敬", 14, INK)
    s.t(380, 68, "让人真心敬你，靠的是诚不是威", 10, LG)
    s.rc(300, 170, 160, 120, BR, 1.2)
    s.t(380, 236, "正", 14, INK)
    s.pt(380, 268, 4, OCH)
    s.t(380, 310, "庄在外，诚在内", 9, LG)
    s.t(380, 340, "有庄无诚：民畏而不敬", 9, OCH)
    s.t(380, 368, "敬是自愿的，畏是被迫的", 9, BR)
    s.t(380, 392, "装得出来庄，装不出来诚", 8.5, LG)
    s.save("lj1774a-su-jing")


def s1775a():
    s = S()
    s.t(380, 44, "宽裕、肉好、顺成、和动之音作", 14, INK)
    s.t(380, 68, "厚道的人才养得出厚道的心", 10, LG)
    s.cir(380, 230, 68, BR, 1.2)
    s.cir(380, 230, 58, BR, 1.2)
    s.t(380, 236, "肉：厚", 10.5, OCH)
    s.t(380, 320, "肉：厚重，不是肥腻", 9, BR)
    s.t(380, 348, "宽是有余而不失度，纵是有余而无度", 9, LG)
    s.t(380, 376, "从宽滑到纵，慈就变成好说话", 8.5, BR)
    s.save("lj1775a-ci-ai")


def s1776a():
    s = S()
    s.t(380, 44, "流辟、邪散、狄成、涤滥之音作", 14, INK)
    s.t(380, 68, "太快太满的东西，最后都收不住", 10, LG)
    d = []
    for i in range(0, 460, 10):
        d.append("%.0f,%.0f" % (150 + i, 240 + (14 if (i // 10) % 2 else -14)))
    s.p("M" + " L".join(d), BR, 1.4)
    for i in range(4):
        s.pt(620 + i * 18, 240 + (10 if i % 2 else -10), 2.5, OCH)
    s.t(380, 296, "往来疾速，速疾而成，疾速而止", 9, BR)
    s.t(380, 326, "淫：过而无度，不是专指男女", 9, OCH)
    s.t(380, 356, "坐不住，就收不回", 9, BR)
    s.t(380, 384, "注八字总批：此皆民心无常之效也", 8.5, LG)
    s.save("lj1776a-yin-luan")


s1769a(); s1770a(); s1771a(); s1772a(); s1773a(); s1774a(); s1775a(); s1776a()
print("ok")
