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


def a1836():
    s = S()
    s.t(380, 44, "情深而文明", 14, INK)
    s.t(380, 68, "深是先，明是后", 10, LG)
    s.cir(250, 190, 50, BR, 1.1)
    s.t(250, 196, "情", 12, INK)
    s.t(250, 262, "内·思虑深远", 8, LG)
    s.arr(306, 190, 420, 190, BR, 0.9)
    s.rc(430, 160, 150, 60, OCH, 1.1)
    s.t(505, 186, "言", 11, OCH)
    s.t(505, 208, "外·由言而显", 8, LG)
    s.t(380, 320, "深在根，明在花；花不能替根", 10, LG)
    s.t(380, 348, "明而不深者，非技浅，是情浅", 9, LG)
    s.save("lj1836a-shen-qing")


def a1837():
    s = S()
    s.t(380, 44, "气盛而化神", 14, INK)
    s.t(380, 68, "盛是内满，神是外通", 10, LG)
    s.cir(300, 200, 46, BR, 1.1)
    s.t(300, 206, "气", 12, INK)
    for i in range(7):
        s.pt(300 + 52 * math.cos(i * math.pi / 3), 200 + 46 * math.sin(i * math.pi / 3), 2.4, OCH)
    s.arr(352, 200, 430, 200, BR, 0.9)
    s.cir(490, 200, 40, LINE, 1.0)
    s.t(490, 206, "化", 11, LG)
    s.t(300, 276, "蕴积于中，满而溢", 8, LG)
    s.t(490, 276, "及物而变，非造作", 8, LG)
    s.t(380, 320, "先盛后神：神是满后的余事", 10, LG)
    s.t(380, 348, "求神则造势，积中则自化", 9, LG)
    s.save("lj1837a-qi-sheng")


def a1838():
    s = S()
    s.t(380, 44, "和顺积中，英华发外", 14, INK)
    s.t(380, 68, "里面久积什么，外面就发什么", 10, LG)
    s.rc(220, 150, 130, 100, BR, 1.1)
    s.t(285, 186, "中", 11, INK)
    for i in range(4):
        s.ln(240, 206 + i * 12, 330, 206 + i * 12, LINE, 0.7)
    s.t(285, 272, "和顺·日久所积", 8, LG)
    s.arr(356, 200, 412, 200, BR, 0.9)
    s.rc(424, 150, 130, 100, OCH, 1.1)
    s.t(489, 186, "外", 11, OCH)
    for i in range(3):
        s.ln(530, 178 + i * 26, 552, 172 + i * 26, LINE, 0.7)
        s.pt(556, 172 + i * 26, 1.8, OCH)
    s.t(489, 272, "英华·自然发露", 8, LG)
    s.t(380, 320, "同一机制，两个方向：善积善发，恶积恶发", 9.5, LG)
    s.t(380, 348, "要改外面，只能改里面，而且要日久", 9, LG)
    s.save("lj1838a-he-shun")


def a1839():
    s = S()
    s.t(380, 44, "唯乐不可以为伪", 14, INK)
    s.t(380, 68, "不是不许伪，是伪不成", 10, LG)
    s.rc(200, 150, 150, 90, BR, 1.1)
    s.t(275, 184, "心", 11, INK)
    s.t(275, 208, "善积／恶积", 8, LG)
    s.arr(356, 195, 412, 195, BR, 0.9)
    s.rc(424, 150, 150, 90, OCH, 1.1)
    s.t(499, 184, "声", 11, OCH)
    s.t(499, 208, "善声／恶声", 8, LG)
    s.ln(200, 268, 574, 268, LINE, 0.9, "4,3")
    s.t(380, 292, "中间没有可藏之处", 8.5, LG)
    s.t(380, 330, "乐一响，来不及修饰", 10, OCH)
    s.t(380, 358, "你爱听什么，比你说什么更准", 9, LG)
    s.save("lj1839a-bu-ke-wei")


def a1840():
    s = S()
    s.t(380, 44, "乐者，心之动也", 14, INK)
    s.t(380, 68, "乐不在钟鼓，在心先动", 10, LG)
    s.cir(240, 195, 44, BR, 1.1)
    s.t(240, 201, "心", 12, INK)
    s.t(240, 262, "先被触动", 8, LG)
    s.arr(288, 195, 350, 195, BR, 0.9)
    s.cir(392, 195, 38, LINE, 1.0)
    s.t(392, 201, "声", 11, LG)
    s.t(392, 250, "心动而见声", 8, LG)
    s.arr(436, 195, 494, 195, BR, 0.9)
    s.rc(504, 168, 120, 54, OCH, 1.1)
    s.t(564, 194, "乐", 11, OCH)
    s.t(564, 214, "声成而为乐", 8, LG)
    s.t(380, 316, "一层不可省：无心动，则声无所自来", 10, LG)
    s.t(380, 344, "听着热闹而不成乐，多是第一层空着", 9, LG)
    s.save("lj1840a-xin-dong")


def a1841():
    s = S()
    s.t(380, 44, "声者，乐之象也", 14, INK)
    s.t(380, 68, "象是影，不可当形", 10, LG)
    s.cir(260, 195, 42, BR, 1.1)
    s.t(260, 201, "乐", 12, INK)
    s.t(260, 256, "本无体", 8, LG)
    s.arr(306, 195, 372, 195, BR, 0.9)
    s.rc(382, 165, 130, 60, OCH, 1.1)
    s.t(447, 192, "声", 11, OCH)
    s.t(447, 212, "可见之形象", 8, LG)
    s.p("M520,196 Q560,176 604,196 Q560,222 520,196", LINE, 1.0)
    s.t(562, 250, "象，肖也：似而非是", 8, LG)
    s.t(380, 312, "声繁而心不见，则象亡", 10, LG)
    s.t(380, 340, "技术是象，不是本", 9, LG)
    s.save("lj1841a-sheng-xiang")


def a1842():
    s = S()
    s.t(380, 44, "文采节奏，声之饰也", 14, INK)
    s.t(380, 68, "去饰之后还剩下什么", 10, LG)
    s.ln(200, 200, 348, 200, BR, 1.3)
    s.t(200, 186, "质：声之直", 8, LG, 'start')
    for i in range(3):
        s.p("M%d,200 q10,-14 20,0 q10,14 20,0" % (352 + i * 14), LINE, 0.9)
    s.t(392, 172, "曲折", 8, LG, 'start')
    s.rc(430, 172, 150, 58, OCH, 1.1)
    s.t(505, 198, "饰", 11, OCH)
    s.t(505, 218, "文采·节奏", 8, LG)
    s.t(380, 292, "声无曲折则太质素，故饰之使美", 9.5, LG)
    s.t(380, 322, "饰是加美，不是遮盖", 10, BR)
    s.t(380, 350, "以饰为质，则声浮", 9, LG)
    s.save("lj1842a-wen-cai")


def a1843():
    s = S()
    s.t(380, 44, "动其本，乐其象，治其饰", 14, INK)
    s.t(380, 68, "一道不能提上来", 10, LG)
    for i, (nm, sub, col) in enumerate([("本", "心之动", BR), ("象", "声之象", BR), ("饰", "声之饰", OCH)]):
        x = 220 + i * 130
        s.rc(x, 160 + i * 26, 100, 54, col, 1.1)
        s.t(x + 50, 184 + i * 26, nm, 11, INK if i < 2 else OCH)
        s.t(x + 50, 204 + i * 26, sub, 8, LG)
        if i < 2:
            s.arr(x + 100, 187 + i * 26, x + 128, 187 + i * 26, BR, 0.8)
    s.t(380, 320, "本不先动，饰无所附", 10, LG)
    s.t(380, 348, "倒置已成就回头补本，不是再加饰", 9, LG)
    s.save("lj1843a-dong-ben")


def a1844():
    s = S()
    s.t(380, 44, "先鼓以警戒", 14, INK)
    s.t(380, 68, "鼓在乐前：先让人到场", 10, LG)
    s.cir(250, 196, 40, BR, 1.2)
    s.t(250, 202, "鼓", 12, INK)
    for i in range(8):
        ang = i * math.pi / 4
        s.ln(250 + 46 * math.cos(ang), 196 + 46 * math.sin(ang), 250 + 66 * math.cos(ang), 196 + 66 * math.sin(ang), LINE, 0.7)
    s.arr(322, 196, 400, 196, BR, 0.9)
    s.t(420, 190, "众心乃一", 9, LG, 'start')
    s.t(420, 210, "觉而后整，非吓而后止", 8, LG, 'start')
    s.t(380, 300, "一声鼓，使人从别处回来", 10.5, LG)
    s.t(380, 330, "鼓可以在乐中，不可不在其前", 9, LG)
    s.t(380, 358, "开始之前，先让人到场", 8.5, LG)
    s.save("lj1844a-xian-gu")


def a1845():
    s = S()
    s.t(380, 44, "三步以见方", 14, INK)
    s.t(380, 68, "三步即止：不拖不突", 10, LG)
    s.ln(230, 200, 400, 200, LINE, 0.8, "4,3")
    for i in range(3):
        x = 254 + i * 44
        s.p("M%d,200 l10,-14 l10,14" % (x), BR, 1.0)
        s.pt(x + 10, 186, 2.2)
    s.t(264, 232, "起势·可见", 8, LG)
    s.arr(410, 200, 470, 200, BR, 0.9)
    s.rc(480, 174, 110, 52, OCH, 1.1)
    s.t(535, 198, "舞", 10, OCH)
    s.t(535, 216, "渐而将至", 8, LG)
    s.t(380, 300, "三步之内不施力，只示向", 10.5, LG)
    s.t(380, 330, "多则拖，少则不觉", 9, LG)
    s.t(380, 358, "让人看见要开始了，他才跟得上", 8.5, LG)
    s.save("lj1845a-san-bu")


a1836(); a1837(); a1838(); a1839(); a1840()
a1841(); a1842(); a1843(); a1844(); a1845()
print("ok")
