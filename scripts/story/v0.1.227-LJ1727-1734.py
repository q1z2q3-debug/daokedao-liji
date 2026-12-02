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

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x, y, size, c, anchor, FONT, s))

    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")


def s1727a():
    s = S()
    s.t(380, 44, "动之以四时", 14, INK)
    s.t(380, 68, "万物随节候长，不是被赶着长", 10, LG)
    cx, cy, r = 300, 218, 104
    for i, lab in enumerate(["春", "夏", "秋", "冬"]):
        a0 = -90 + i * 90 + 6
        a1 = -90 + (i + 1) * 90 - 6
        d = []
        for k in range(19):
            a = math.radians(a0 + (a1 - a0) * k / 18)
            d.append("%.1f,%.1f" % (cx + r * math.cos(a), cy + r * math.sin(a)))
        s.p("M" + " L".join(d), BR if i % 2 == 0 else LINE, 1.3)
        a = math.radians(-90 + i * 90 + 45)
        s.t(cx + (r + 16) * math.cos(a), cy + (r + 16) * math.sin(a) + 4, lab, 10, OCH)
    s.ln(cx, cy + 16, cx, cy - 30, BR, 1.3)
    s.ln(cx, cy - 6, cx - 14, cy - 22, BR, 1.0)
    s.ln(cx, cy - 6, cx + 14, cy - 22, BR, 1.0)
    s.ln(cx, cy + 16, cx, cy + 34, LINE, 0.9)
    s.t(cx, cy + 52, "随其候而生", 8.5, LG)
    s.t(560, 176, "节不是催", 9, BR, 'start')
    s.t(560, 196, "是给够时候", 9, BR, 'start')
    s.rc(520, 212, 190, 44, LINE, 0.9, "4 3")
    s.t(615, 236, "非时而长，谓之夭", 8.5, LG)
    s.t(380, 356, "次序：鼓、奋、动、暖，一环也不可越", 9, BR)
    s.t(380, 380, "四时走完，物才长得成", 8.5, LG)
    s.save("lj1727a-si-shi")


def s1728a():
    s = S()
    s.t(380, 44, "暖之以日月", 14, INK)
    s.t(380, 68, "煦者，慢慢温过来，不烤不逼", 10, LG)
    s.cir(380, 130, 26, OCH, 1.4)
    s.t(380, 134, "日", 11, OCH)
    s.p("M300,158 Q380,196 460,158", OCH, 1.2)
    s.cir(380, 262, 20, BR, 1.2)
    s.t(380, 266, "月", 10, BR)
    s.p("M310,232 Q380,206 450,232", BR, 1.1)
    s.cir(380, 300, 9, BR, 1.1)
    s.ln(380, 309, 380, 330, LINE, 0.9)
    s.t(380, 348, "一寒一暑，循环而不骤", 8.5, LG)
    s.t(150, 200, "昼夜", 9, LG)
    s.t(600, 200, "寒暑", 9, LG)
    s.ln(120, 212, 250, 212, LINE, 0.9)
    s.ln(510, 212, 640, 212, LINE, 0.9)
    s.t(380, 372, "过了成旱，缺了成僵：要的是调，不是加", 9, BR)
    s.save("lj1728a-nuan")


def s1729a():
    s = S()
    s.t(380, 44, "而百化兴焉", 14, INK)
    s.t(380, 68, "四事备齐，物自己会兴；人只备条件", 10, LG)
    s.ln(80, 300, 680, 300, BR, 1.4)
    for i, lab in enumerate(["鼓", "奋", "动", "暖"]):
        x = 150 + i * 120
        s.pt(x, 300, 4, BR)
        s.t(x, 322, lab, 9, LG)
    for i in range(12):
        x = 96 + i * 48
        h = 22 + (i * 37) % 46
        s.ln(x, 300, x, 300 - h, BR if i % 3 == 0 else LG, 1.0)
        s.ln(x, 300 - h, x - 7, 300 - h - 10, LINE, 0.8)
        s.ln(x, 300 - h, x + 7, 300 - h - 10, LINE, 0.8)
    s.t(380, 138, "兴", 15, OCH)
    s.t(380, 168, "百物化生由天地", 8.5, LG)
    s.t(380, 356, "不是替它造，是让它兴", 9, BR)
    s.rc(200, 366, 360, 24, LINE, 0.8, "4 3")
    s.t(380, 382, "少一环，兴得就勉强", 8, LG)
    s.save("lj1729a-bai-hua")


def s1730a():
    s = S()
    s.t(380, 44, "乐者，天地之和也", 14, INK)
    s.t(380, 68, "和是别后之合，不是混同", 10, LG)
    s.p("M120,320 Q250,140 380,232", BR, 1.4)
    s.p("M640,320 Q510,140 380,232", BR, 1.4)
    s.cir(380, 232, 10, OCH, 1.4)
    s.t(140, 344, "礼：天地之别", 9, LG, 'start')
    s.t(620, 344, "乐：天地之和", 9, LG, 'start')
    s.t(380, 200, "法象", 9, OCH)
    s.t(380, 262, "取法，不等于等同", 8, LG)
    s.t(380, 300, "先分得清，才合得拢", 9, BR)
    s.rc(170, 356, 420, 26, LINE, 0.8, "4 3")
    s.t(380, 374, "分不清而强求合，是混，不是和", 8, LG)
    s.save("lj1730a-he")


def s1731a():
    s = S()
    s.t(380, 44, "化不时则不生", 14, INK)
    s.t(380, 68, "错过时候，比做错事更难补", 10, LG)
    s.ln(70, 300, 690, 300, BR, 1.4)
    s.rc(275, 226, 210, 78, LINE, 1.0, "3 3")
    s.t(380, 218, "其时", 9, OCH)
    for i in range(4):
        x = 300 + i * 50
        s.ln(x, 300, x, 300 - 34 - (i % 2) * 10, BR, 1.1)
        s.ln(x, 300 - 34 - (i % 2) * 10, x - 6, 300 - 44 - (i % 2) * 10, LINE, 0.8)
        s.ln(x, 300 - 34 - (i % 2) * 10, x + 6, 300 - 44 - (i % 2) * 10, LINE, 0.8)
    s.p("M170,300 L190,262", LG, 1.1)
    s.ln(190, 262, 206, 288, LINE, 0.8)
    s.t(180, 246, "非其候", 8.5, LG)
    s.p("M560,300 L580,262", LG, 1.1)
    s.ln(580, 262, 596, 288, LINE, 0.8)
    s.t(570, 246, "非其候", 8.5, LG)
    s.t(380, 344, "不生物者，非无物，是长不成", 9, BR)
    s.rc(180, 358, 400, 28, LINE, 0.8, "4 3")
    s.t(380, 377, "种子不坏，是落在错的时候", 8, LG)
    s.save("lj1731a-bu-shi")


def s1732a():
    s = S()
    s.t(380, 44, "男女无辨，则乱升", 14, INK)
    s.t(380, 68, "升者，成也：乱是积成的，不是爆出来的", 10, LG)
    s.t(160, 120, "有辨", 9.5, LG)
    s.t(600, 120, "无辨", 9.5, LG)
    for i in range(5):
        y = 150 + i * 32
        s.pt(140, y, 3, BR)
        s.pt(200, y, 3, BR)
        s.ln(140, y, 200, y, LINE, 0.7)
    for i in range(5):
        y = 150 + i * 32
        j = (i * 3) % 5
        s.pt(540 + (i % 2) * 40, y + (j - 2) * 6, 3, BR)
        s.pt(600 - (i % 2) * 40, y - (j - 2) * 6, 3, BR)
        s.ln(520, 150 + i * 18, 660, 158 + i * 18, LINE, 0.6)
    s.p("M330,150 Q380,214 330,286", LINE, 1.0)
    s.t(380, 224, "积", 11, OCH)
    s.t(380, 344, "别是各得其分，不是隔绝", 9, BR)
    s.rc(170, 358, 420, 28, LINE, 0.8, "4 3")
    s.t(380, 377, "一天模糊一点，某天才发现已经成了", 8, LG)
    s.save("lj1732a-wu-bian")


def s1733a():
    s = S()
    s.t(380, 44, "天地之情也", 14, INK)
    s.t(380, 68, "情者，实也：本来就是这样", 10, LG)
    s.ln(100, 132, 660, 132, BR, 1.4)
    s.ln(100, 306, 660, 306, BR, 1.4)
    s.t(86, 136, "天", 9, LG, 'end')
    s.t(86, 310, "地", 9, LG, 'end')
    s.ln(300, 132, 300, 176, BR, 1.0)
    s.rc(232, 176, 136, 40, OCH, 1.0)
    s.t(300, 200, "时则生", 9, OCH)
    s.ln(460, 306, 460, 262, BR, 1.0)
    s.rc(392, 222, 136, 40, OCH, 1.0)
    s.t(460, 246, "别则治", 9, OCH)
    s.t(300, 236, "不时则物不生", 8, LG)
    s.t(460, 282, "无别则乱成", 8, LG)
    s.t(380, 340, "名目可改，实情改不得", 9, BR)
    s.t(380, 376, "「天地无情，以人心而谓之耳」", 8.5, LG)
    s.save("lj1733a-tian-di-qing")


def s1734a():
    s = S()
    s.t(380, 44, "极乎天而蟠乎地", 14, INK)
    s.t(380, 68, "上至、下委：往上用「至」，往下用「委」", 10, LG)
    s.t(380, 108, "天", 9, LG)
    s.ln(300, 150, 300, 118, BR, 1.3)
    s.p("M300,118 L294,132 M300,118 L306,132", BR, 1.0)
    d = []
    for k in range(60):
        a = k / 59.0 * 3.6 * math.pi
        r = 52 * (1 - k / 78.0)
        d.append("%.1f,%.1f" % (520 + r * math.cos(a), 262 + r * math.sin(a) * 0.8))
    s.p("M" + " L".join(d), BR, 1.2)
    s.t(520, 336, "委：盘而附住", 8.5, LG)
    s.t(380, 356, "礼法高下，乐法升降", 9, BR)
    s.t(380, 380, "其间无所不之：不是两头点一下，是全幅铺满", 8.5, LG)
    s.save("lj1734a-ji-pan")


s1727a(); s1728a(); s1729a(); s1730a(); s1731a(); s1732a(); s1733a(); s1734a()
print("ok")
