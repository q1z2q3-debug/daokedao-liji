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


def a1810():
    s = S()
    s.t(380, 44, "然后发以声音", 14, INK)
    s.t(380, 68, "先有心，后有声", 10, LG)
    s.cir(200, 200, 40, BR, 1.2); s.t(200, 206, "心", 12, INK)
    s.t(200, 260, "志和、气顺", 8.5, LG)
    s.arr(248, 200, 330, 200, BR, 1.0)
    s.t(290, 186, "发", 9, OCH)
    for i in range(4):
        s.ln(350 + i * 30, 176, 350 + i * 30, 226, BR, 1.0)
    s.t(405, 254, "声音", 9, LG)
    s.t(380, 316, "次序不能倒：不是先作声，再凑心", 9.5, BR)
    s.t(380, 342, "无其心而强其声，声工亦伪", 9, LG)
    s.rc(180, 358, 400, 26, LINE, 0.9, "4,3")
    s.t(380, 376, "声音是心志的动发，不是外加装饰", 8.5, LG)
    s.save("lj1810a-fa-sheng")


def a1811():
    s = S()
    s.t(380, 44, "而文以琴瑟", 14, INK)
    s.t(380, 68, "饰而见质，方谓之文", 10, LG)
    for i in range(5):
        s.ln(250, 170 + i * 22, 510, 170 + i * 22, BR, 0.9)
    s.t(240, 200, "琴瑟", 9, LG, "end")
    s.t(240, 222, "丝声", 8.5, LG, "end")
    s.p("M262,300 Q300,272 338,300 Q376,328 414,300 Q452,272 490,300", LINE, 1.2)
    s.t(376, 330, "声之曲折", 8.5, LG)
    s.t(380, 360, "文者加之而有章，非掩其质", 9.5, BR)
    s.save("lj1811a-wen-qin")


def a1812():
    s = S()
    s.t(380, 44, "动以干戚", 14, INK)
    s.t(380, 68, "听进去的，要用身体再过一遍", 10, LG)
    s.rc(180, 150, 90, 110, BR, 1.2)
    s.ln(225, 158, 225, 252, BR, 0.9)
    s.ln(186, 205, 264, 205, BR, 0.9)
    s.t(225, 290, "干：盾", 9, LG)
    s.p("M400,158 L470,158 L470,240 L400,240 Z", BR, 1.1)
    s.p("M400,240 L400,240 L470,240 Z", BR, 1.1)
    s.ln(435, 158, 435, 240, BR, 0.8)
    s.ln(435, 240, 435, 272, BR, 1.0)
    s.t(435, 290, "戚：斧", 9, LG)
    for i in range(4):
        s.pt(540 + i * 26, 200, 3, BR)
    s.t(578, 232, "节", 9, OCH)
    s.t(380, 330, "武舞执干戚，文舞执羽籥：舞有节，非任意摇动", 9.5, BR)
    s.t(380, 356, "身动则血气行，心所存者才落得实", 9, LG)
    s.save("lj1812a-dong-gan")


def a1813():
    s = S()
    s.t(380, 44, "饰以羽旄，从以箫管", 14, INK)
    s.t(380, 68, "不是所有声音都要当主角", 10, LG)
    s.ln(360, 150, 360, 260, BR, 1.0)
    for i in range(3):
        s.p("M%d,180 Q%d,160 %d,180" % (370 + i * 8, 390 + i * 8, 410 + i * 8), BR, 0.9)
    s.t(400, 146, "羽旄：饰", 9, OCH)
    for i in range(3):
        s.ln(430 + i * 26, 246, 430 + i * 26, 286, LINE, 1.0)
    s.t(465, 308, "箫管：从", 9, LG)
    s.t(380, 344, "箫管不主乐，随诸乐而行", 9.5, BR)
    s.rc(180, 360, 400, 26, LINE, 0.9, "4,3")
    s.t(380, 378, "乐有主有从，位有尊有卑", 8.5, LG)
    s.save("lj1813a-shi-yu")


def a1814():
    s = S()
    s.t(380, 44, "奋至德之光", 14, INK)
    s.t(380, 68, "德本来就在，乐只是把它点着", 10, LG)
    s.cir(380, 200, 34, OCH, 1.3)
    s.t(380, 206, "至德", 10, OCH)
    for i in range(8):
        ang = i * math.pi / 4
        s.ln(380 + 44 * math.cos(ang), 200 + 44 * math.sin(ang), 380 + 62 * math.cos(ang), 200 + 62 * math.sin(ang), OCH, 0.9)
    s.t(200, 200, "乐动之", 9, BR)
    s.arr(250, 200, 330, 200, BR, 0.9)
    s.t(560, 200, "神明来降", 9, BR)
    s.t(380, 306, "降天神·出地祇·假祖考", 9, LG)
    s.t(380, 340, "不是求福的术，是德与德相交", 9.5, BR)
    s.save("lj1814a-fen-guang")


def a1815():
    s = S()
    s.t(380, 44, "动四气之和，以著万物之理", 14, INK)
    s.t(380, 68, "秩序是顺出来的，不是管出来的", 10, LG)
    for i, w in enumerate(["春", "夏", "秋", "冬"]):
        s.rc(180 + i * 70, 150, 56, 40, BR, 1.0)
        s.t(208 + i * 70, 176, w, 9, INK)
    s.t(380, 212, "四气之和", 8.5, OCH)
    s.arr(380, 224, 380, 258, BR, 0.9)
    for i in range(4):
        s.ln(240, 268 + i * 14, 520, 268 + i * 14, LINE, 0.9)
    s.t(380, 334, "万物得其条理", 8.5, LG)
    s.t(380, 366, "乐不造物，只成其理：风雨顺，寒暑时", 9.5, BR)
    s.save("lj1815a-dong-si")


def a1816():
    s = S()
    s.t(380, 44, "清明象天，广大象地", 14, INK)
    s.t(380, 68, "象是似，不是是", 10, LG)
    for i in range(3):
        s.p("M220,%d Q300,%d 380,%d Q460,%d 540,%d" % (150 + i * 18, 132 + i * 18, 90 + i * 18, 132 + i * 18, 150 + i * 18), LINE, 0.9)
    s.t(190, 100, "人声清明：象天", 9, BR, "start")
    for i in range(3):
        s.rc(280, 250 + i * 16, 300, 12, BR, 0.9)
    s.t(270, 262, "钟鼓广大：象地", 9, BR, "end")
    s.t(380, 356, "声不真则象不立，象不立则宏大为布景", 9.5, BR)
    s.save("lj1816a-xiang-tian")


def a1817():
    s = S()
    s.t(380, 44, "终始象四时，周还象风雨", 14, INK)
    s.t(380, 68, "循环不是原地打转", 10, LG)
    s.cir(230, 210, 50, BR, 1.1)
    s.ln(230, 160, 230, 260, LINE, 0.8)
    s.ln(180, 210, 280, 210, LINE, 0.8)
    s.t(230, 196, "宫／羽", 8.5, LG)
    s.t(230, 300, "终而复始", 8.5, LG)
    xs = []
    for i in range(90):
        a = i * math.pi / 22
        r = 12 + i * 0.72
        xs.append("%.1f,%.1f" % (530 + r * math.cos(a), 210 + r * math.sin(a)))
    s.p("M" + " L".join(xs), OCH, 1.1)
    s.t(540, 300, "周匝回还，象风雨【雨】之往复".replace("【雨】", ""), 8.5, LG)
    s.t(380, 348, "每复一过即换一季，故曰四时", 9.5, BR)
    s.save("lj1817a-zhong-shi")


def a1818():
    s = S()
    s.t(380, 44, "五色成文而不乱", 14, INK)
    s.t(380, 68, "有位的多才叫文", 10, LG)
    for i in range(5):
        x = 200 + i * 80
        s.rc(x, 140, 60, 120, BR if i % 2 == 0 else LINE, 1.0)
        for j in range(3):
            s.ln(x + 8, 160 + j * 30, x + 52, 160 + j * 30, LG, 0.7)
        s.t(x + 30, 284, ["青", "赤", "黄", "白", "黑"][i], 9, LG)
    s.t(380, 322, "各依其行，成文章而不错乱", 9, BR)
    s.t(380, 352, "多而无位，反谓之乱", 9.5, LG)
    s.save("lj1818a-wu-se")


def a1819():
    s = S()
    s.t(380, 44, "八风从律而不奸", 14, INK)
    s.t(380, 68, "合于节，是最高的一种准", 10, LG)
    s.cir(380, 210, 66, LINE, 1.0)
    for i in range(12):
        ang = i * math.pi / 6 - math.pi / 2
        s.ln(380 + 58 * math.cos(ang), 210 + 58 * math.sin(ang), 380 + 66 * math.cos(ang), 210 + 66 * math.sin(ang), BR if i % 3 == 0 else LG, 1.0)
    for i in range(8):
        ang = i * math.pi / 4 - math.pi / 2
        s.ln(380 + 74 * math.cos(ang), 210 + 74 * math.sin(ang), 380 + 92 * math.cos(ang), 210 + 92 * math.sin(ang), OCH, 0.9)
    s.t(380, 216, "律", 9, INK)
    s.t(380, 330, "应节而至，不先不后，不暴不烈", 9, BR)
    s.t(380, 358, "八节：四立、二分、二至", 9, LG)
    s.save("lj1819a-ba-feng")


for fn in (a1810, a1811, a1812, a1813, a1814, a1815, a1816, a1817, a1818, a1819):
    fn()
print("ok")
