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


def a1826():
    s = S()
    s.t(380, 44, "故曰：乐者，乐也", 14, INK)
    s.t(380, 68, "使人不乐者，不得谓之乐", 10, LG)
    s.rc(200, 170, 130, 60, BR, 1.1)
    s.t(265, 198, "乐（岳）", 11, INK)
    s.t(265, 218, "其名·其体", 8, LG)
    s.rc(430, 170, 130, 60, OCH, 1.1)
    s.t(495, 198, "乐（洛）", 11, OCH)
    s.t(495, 218, "其实·心所乐", 8, LG)
    s.arr(334, 200, 426, 200, BR, 0.9)
    s.t(380, 186, "名从实起", 8.5, LG)
    s.t(380, 290, "名与实，本是一事：不乐，则乐亡", 9.5, BR)
    s.rc(180, 316, 400, 26, LINE, 0.9, "4,3")
    s.t(380, 334, "乐而乱者，是淫乐，不是乐", 8.5, LG)
    s.t(380, 366, "问乐先问：它让人乐不乐", 9, LG)
    s.save("lj1826a-yue-zhe")


def a1827():
    s = S()
    s.t(380, 44, "君子乐得其道，小人乐得其欲", 14, INK)
    s.t(380, 68, "你长期为什么高兴", 10, LG)
    s.ln(380, 120, 380, 250, BR, 1.0)
    s.t(380, 110, "乐", 9.5, OCH)
    s.arr(380, 250, 270, 290, BR, 0.9)
    s.arr(380, 250, 490, 290, BR, 0.9)
    s.t(250, 308, "道：仁义", 9, INK)
    s.t(250, 328, "得其道则乐", 8, LG)
    s.t(510, 308, "欲：邪淫", 9, OCH)
    s.t(510, 328, "得其欲亦乐", 8, LG)
    s.t(380, 366, "同是乐，所乐不同，人遂两分", 9.5, BR)
    s.t(380, 388, "君子小人以所乐分，不以位分", 8.5, LG)
    s.save("lj1827a-jun-zi")


def a1828():
    s = S()
    s.t(380, 44, "以道制欲，则乐而不乱", 14, INK)
    s.t(380, 68, "给欲望定个位，不是删除它", 10, LG)
    s.ln(180, 240, 580, 240, LINE, 5.0)
    s.t(196, 226, "欲：如水", 8.5, LG, "start")
    s.rc(360, 150, 40, 130, BR, 1.0)
    s.ln(380, 150, 380, 250, BR, 0.9)
    s.t(380, 138, "道：闸", 9, OCH)
    s.t(380, 292, "裁之则位定，位定则乐", 9, BR)
    s.t(260, 300, "不禁其流", 8, LG)
    s.t(500, 300, "但定其界", 8, LG)
    s.t(380, 376, "禁者外束，制者内裁：一苦一乐", 9.5, BR)
    s.save("lj1828a-zhi-yu")


def a1829():
    s = S()
    s.t(380, 44, "以欲忘道，则惑而不乐", 14, INK)
    s.t(380, 68, "越追越空，是方向错了", 10, LG)
    s.cir(300, 210, 56, LINE, 1.0)
    s.t(300, 216, "欲", 11, LG)
    s.t(300, 300, "满而空", 8.5, OCH)
    s.ln(410, 250, 456, 288, BR, 1.0)
    s.rc(396, 214, 46, 22, BR, 0.9)
    s.t(419, 230, "道", 8.5, LG)
    s.t(430, 316, "路牌倒了", 8.5, LG)
    s.t(560, 210, "忘：不是不知", 9, BR)
    s.t(560, 232, "是不觉", 9, BR)
    s.t(380, 360, "本为求乐而逐欲，反不得乐", 9.5, BR)
    s.save("lj1829a-yu-wang")


def a1830():
    s = S()
    s.t(380, 44, "反情以和其志，广乐以成其教", 14, INK)
    s.t(380, 68, "教化不是加内容，是讲透", 10, LG)
    s.cir(240, 200, 46, BR, 1.0)
    s.t(240, 206, "情", 10, INK)
    s.p("M240,154 Q300,132 322,186", OCH, 1.0)
    s.arr(312, 178, 300, 196, OCH, 0.9)
    s.t(300, 126, "反：转回", 8.5, OCH)
    s.t(240, 286, "归位而非压住", 8.5, LG)
    for i in range(3):
        s.cir(470 + i * 50, 200, 18, LINE, 0.9)
    s.t(520, 250, "广：义理铺开", 8.5, LG)
    s.t(380, 330, "反非压：压则反弹，转则归位", 9.5, BR)
    s.t(380, 356, "广非多：广其义，非增其器", 9, LG)
    s.save("lj1830a-fan-qing")


def a1831():
    s = S()
    s.t(380, 44, "乐行而民乡方，可以观德矣", 14, INK)
    s.t(380, 68, "作品把人往哪里带", 10, LG)
    s.rc(180, 180, 90, 60, BR, 1.1)
    s.t(225, 216, "乐", 11, INK)
    for i in range(3):
        s.arr(280 + i * 10, 210, 400 + i * 10, 160 + i * 40, BR, 0.9)
    s.t(462, 142, "乡方", 9, OCH)
    s.t(430, 300, "民归向仁义之道", 8.5, LG)
    s.t(380, 340, "民向何处，即见其德何在", 9.5, BR)
    s.rc(180, 358, 400, 26, LINE, 0.9, "4,3")
    s.t(380, 376, "乐是镜子，不是作品", 8.5, LG)
    s.save("lj1831a-min-xiang")


def a1832():
    s = S()
    s.t(380, 44, "德者，性之端也；乐者，德之华也", 14, INK)
    s.t(380, 68, "先问根，再问花", 10, LG)
    for i in range(5):
        ang = -math.pi / 2 + i * 2 * math.pi / 5
        s.cir(380 + 34 * math.cos(ang), 176 + 30 * math.sin(ang), 15, OCH, 0.9)
    s.t(380, 126, "乐：德之华", 9, OCH)
    s.ln(380, 210, 380, 250, BR, 1.4)
    s.rc(320, 250, 120, 50, BR, 1.0)
    s.t(380, 282, "德：性之端", 9, INK)
    s.ln(380, 300, 380, 330, BR, 1.0)
    s.t(380, 348, "性：本然", 9, LG)
    s.t(380, 372, "华生于实，非外加：华而不实者，古人谓之妖", 9, LG)
    s.save("lj1832a-xing-de")


def a1833():
    s = S()
    s.t(380, 44, "金石丝竹，乐之器也", 14, INK)
    s.t(380, 68, "工具再好，也不是那件事", 10, LG)
    s.rc(330, 150, 100, 40, BR, 1.0)
    s.t(380, 176, "德华", 9.5, INK)
    for i, nm in enumerate(["金", "石", "丝", "竹"]):
        x = 250 + i * 70
        s.rc(x, 240, 54, 46, LINE, 0.9)
        s.t(x + 27, 268, nm, 9, LG)
    for i in range(4):
        s.ln(277 + i * 70, 192, 277 + i * 70, 236, LINE, 0.8, "4,3")
    s.t(380, 320, "无器则声不立；然器止是器", 9.5, BR)
    s.t(380, 346, "把器拿走，还剩不剩下东西", 9, LG)
    s.save("lj1833a-jin-shi")


def a1834():
    s = S()
    s.t(380, 44, "诗言其志，歌咏其声，舞动其容", 14, INK)
    s.t(380, 68, "说不尽就唱，唱不尽就动", 10, LG)
    for i, (nm, no) in enumerate([("诗：言志", "言"), ("歌：咏声", "咏"), ("舞：动容", "动")]):
        y = 150 + i * 70
        s.rc(200 + i * 40, y, 180, 40, BR if i < 2 else OCH, 1.0)
        s.t(290 + i * 40, y + 26, nm, 9, INK if i < 2 else OCH)
        if i < 2:
            s.arr(390 + i * 40, y + 20, 390 + (i + 1) * 40, y + 60, BR, 0.9)
    s.t(150, 178, "不足", 8, LG)
    s.t(150, 248, "不足", 8, LG)
    s.t(380, 356, "三句都用「其」：都是他的，不是外加的", 9.5, BR)
    s.save("lj1834a-shi-ge")


def a1835():
    s = S()
    s.t(380, 44, "三者本于心，然后乐器从之", 14, INK)
    s.t(380, 68, "先有可发，再谈条件", 10, LG)
    for i, nm in enumerate(["心", "志", "声", "舞", "器"]):
        x = 190 + i * 100
        s.cir(x, 200, 26, BR if i < 4 else LINE, 1.0)
        s.t(x, 206, nm, 10, INK if i < 4 else LG)
        if i < 4:
            s.arr(x + 30, 200, x + 66, 200, BR, 0.9)
    s.t(380, 260, "本在心，器最后跟上", 8.5, LG)
    s.t(380, 320, "次序即本末：不是先备条件，再找可发", 9.5, BR)
    s.rc(180, 344, 400, 26, LINE, 0.9, "4,3")
    s.t(380, 362, "无本于内，声亦不立", 8.5, LG)
    s.save("lj1835a-ben-xin")


for fn in (a1826, a1827, a1828, a1829, a1830, a1831, a1832, a1833, a1834, a1835):
    fn()
print("ok")
