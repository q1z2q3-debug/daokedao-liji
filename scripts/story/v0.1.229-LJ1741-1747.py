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


def s1741a():
    s = S()
    s.t(380, 44, "舜作五弦之琴，以歌《南风》", 14, INK)
    s.t(380, 68, "先有行，后有歌；先有歌，后有教", 10, LG)
    s.rc(118, 150, 74, 168, BR, 1.2)
    for i in range(5):
        y = 168 + i * 32
        s.ln(126, y, 184, y, BR, 0.9)
    s.t(155, 340, "五弦：宫商角徵羽", 8.5, LG)
    for i in range(3):
        s.p("M300,%d Q380,%d 460,%d" % (216 + i * 26, 200 + i * 26, 216 + i * 26), OCH if i == 0 else LINE, 1.2)
    s.t(380, 192, "南风：长养之风", 9, OCH)
    s.p("M548,300 L548,250", BR, 1.2)
    s.ln(548, 250, 534, 232, LINE, 0.9)
    s.ln(548, 250, 562, 232, LINE, 0.9)
    s.t(548, 322, "教天下之孝", 9, BR)
    s.t(380, 356, "琴不是重点，行才是：舜有孝行，才歌此诗", 9, BR)
    s.t(380, 380, "郑云「其辞未闻」：不传就不补", 8.5, LG)
    s.save("lj1741a-nan-feng")


def s1742a():
    s = S()
    s.t(380, 44, "夔始制乐，以赏诸侯", 14, INK)
    s.t(380, 68, "一个人的好，要有人做成能传的样子", 10, LG)
    s.cir(380, 148, 13, BR, 1.2)
    s.ln(380, 161, 380, 208, BR, 1.2)
    s.ln(352, 184, 408, 184, BR, 1.1)
    s.t(380, 128, "夔：典乐之官", 9, OCH)
    s.ln(380, 208, 380, 226, BR, 1.0)
    for i in range(3):
        x = 220 + i * 130
        s.ln(380, 226, x, 268, BR, 0.9)
        s.rc(x - 26, 268, 52, 34, LINE, 1.0)
        s.t(x, 290, "诸侯", 8, LG)
    s.t(196, 246, "制乐以颁", 8.5, BR)
    s.t(380, 330, "乐之始，亦不正在夔：是始用，非始创", 9, BR)
    s.t(380, 356, "赏者，颁其所同，非私其所宠", 9, LG)
    s.t(380, 382, "事情是众人做成的，只记在一个名字上", 8.5, BR)
    s.save("lj1742a-kui-zhi")


def s1743a():
    s = S()
    s.t(380, 44, "德盛而教尊，五穀时熟", 14, INK)
    s.t(380, 68, "三样都备了才赏，是先后，也是门槛", 10, LG)
    labels = ["德盛", "教尊", "穀熟"]
    hs = [96, 66, 46]
    for i in range(3):
        x = 250 + i * 80
        s.rc(x - 22, 300 - hs[i], 44, hs[i], BR if i < 2 else OCH, 1.1)
        s.t(x, 322, labels[i], 9, LG)
    s.ln(160, 300, 596, 300, BR, 1.2)
    s.rc(596, 282, 90, 36, OCH, 1.0)
    s.t(641, 304, "赏乐", 9, OCH)
    s.t(380, 200, "缺一则不与", 8.5, LG)
    s.t(380, 348, "德不德，看年成：民不聊生，德无从谈起", 9, BR)
    s.t(380, 374, "先看三样，再定与不与", 8.5, LG)
    s.save("lj1743a-san-bei")


def s1744a():
    s = S()
    s.t(380, 44, "其治民劳者，其舞行缀远", 14, INK)
    s.t(380, 68, "人少则位宽：远是薄的记号，不是阔气", 10, LG)
    for i in range(3):
        s.pt(270 + i * 110, 210, 4, BR)
    s.ln(200, 250, 560, 250, LINE, 0.8, "4 3")
    for i in range(3):
        s.ln(270 + i * 110, 254, 270 + i * 110, 268, LINE, 0.8)
    s.t(380, 288, "缀远", 9, OCH)
    s.t(380, 330, "治民劳→德薄→舞人少", 9, BR)
    s.t(380, 356, "排场稀疏处，往往正是底气不足处", 9, LG)
    s.t(380, 382, "德之厚薄，不看自述，看民劳不劳", 8.5, BR)
    s.save("lj1744a-lao-yuan")


def s1745a():
    s = S()
    s.t(380, 44, "其治民逸者，其舞行缀短", 14, INK)
    s.t(380, 68, "规制一种，人多则密；不改规矩，只加人数", 10, LG)
    for i in range(11):
        s.pt(200 + i * 32, 210, 4, BR)
    s.ln(180, 250, 580, 250, LINE, 0.8, "4 3")
    for i in range(0, 11, 2):
        s.ln(200 + i * 32, 254, 200 + i * 32, 268, LINE, 0.8)
    s.t(380, 288, "缀短", 9, OCH)
    s.t(380, 330, "治民逸→德盛→舞人多", 9, BR)
    s.t(380, 356, "规矩一改，数字就好看，但那是假的", 9, LG)
    s.t(380, 382, "逸是安闲，不是放任", 8.5, BR)
    s.save("lj1745a-yi-duan")


def s1746a():
    s = S()
    s.t(380, 44, "故观其舞，知其德", 14, INK)
    s.t(380, 68, "舞不是德，是德显出来的样子", 10, LG)
    s.rc(90, 170, 210, 130, LINE, 1.0)
    for i in range(3):
        s.pt(140 + i * 50, 210, 4, BR)
    s.t(195, 158, "所赏之舞：有定数", 8.5, LG)
    s.ln(195, 286, 195, 300, LINE, 0.8)
    s.t(195, 318, "可观、可比", 8.5, BR)
    s.p("M330,235 L420,235", BR, 1.2)
    s.t(375, 222, "表", 9, OCH)
    s.rc(470, 170, 190, 130, BR, 1.1)
    s.t(565, 236, "德", 16, OCH)
    s.t(565, 158, "由表及里", 8.5, LG)
    s.t(380, 340, "看热闹不算观，看其制才算", 9, BR)
    s.t(380, 366, "判断人，不如看他被怎样对待", 9, LG)
    s.t(380, 390, "前提是：赏由公论，不出于私", 8.5, BR)
    s.save("lj1746a-guan-wu")


def s1747a():
    s = S()
    s.t(380, 44, "闻其谥，知其行也", 14, INK)
    s.t(380, 68, "谥不是评价，是行走留下的痕迹", 10, LG)
    s.rc(320, 100, 120, 66, OCH, 1.2)
    s.t(380, 128, "谥", 22, OCH, 'middle', 2)
    s.t(380, 158, "一字定之", 8, LG)
    s.ln(380, 166, 380, 200, BR, 1.0)
    d = [("70,240"), ("170,214"), ("270,262"), ("380,214"), ("490,258"), ("610,222")]
    s.p("M" + " L".join(d), BR, 1.2)
    for x, y in [(70, 240), (170, 214), (270, 262), (380, 214), (490, 258), (610, 222)]:
        s.pt(x, y, 3, BR)
    s.t(380, 236, "行迹", 8.5, LG)
    s.t(380, 300, "评价可以争，痕迹不能争", 9, BR)
    s.t(380, 326, "名可饰，迹不可饰", 9, LG)
    s.t(380, 360, "听其名，不如察其迹", 9, BR)
    s.t(380, 384, "谥出公议，才可为迹", 8.5, LG)
    s.save("lj1747a-shi-xing")


s1741a(); s1742a(); s1743a(); s1744a(); s1745a(); s1746a(); s1747a()
print("ok")
