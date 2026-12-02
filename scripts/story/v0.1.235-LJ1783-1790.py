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


def a1783():
    s = S()
    s.t(380, 44, "然后立之学等", 14, INK)
    s.t(380, 68, "先有标准，再按人分台阶", 10, LG)
    for i, w in enumerate([300, 240, 180, 120]):
        x = 380 - w / 2
        s.rc(x, 300 - i * 46, w, 32, BR, 1.0)
        s.t(380, 322 - i * 46, ["一等", "二等", "三等", "四等"][i], 8.5, LG)
    s.ln(380, 300, 380, 316, BR, 1.0)
    s.t(380, 130, "各用其才之差", 9, OCH)
    s.t(380, 348, "制而不教，标准就是纸上的字", 9, BR)
    s.t(380, 372, "等是程度，不是人的贵贱", 8.5, LG)
    s.t(380, 392, "分级是让每人在自己那一级往上走", 8.5, BR)
    s.save("lj1783a-li-xue-deng")


def a1784():
    s = S()
    s.t(380, 44, "广其节奏，省其文采", 14, INK)
    s.t(380, 68, "既要练得宽，也要看得细", 10, LG)
    s.rc(120, 170, 250, 120, LINE, 1.0, "5 4")
    for i in range(5):
        s.ln(140 + i * 46, 190, 140 + i * 46, 280, BR, 0.9)
    s.t(245, 306, "广：把范围练宽", 9, OCH)
    s.rc(430, 200, 210, 70, BR, 1.1)
    for i in range(0, 210, 30):
        s.ln(430 + i, 200, 430 + i, 270, LINE, 0.8)
    s.t(535, 190, "省：审察，非省略", 8.5, BR)
    s.t(535, 306, "省：把接缝看紧", 9, OCH)
    s.t(380, 344, "只广不省，练得宽而粗", 9, BR)
    s.t(380, 368, "只省不广，看得细而窄", 9, LG)
    s.t(380, 392, "一放一收，两事不可偏", 8.5, BR)
    s.save("lj1784a-guang-sheng")


def a1785():
    s = S()
    s.t(380, 44, "以绳德厚", 14, INK)
    s.t(380, 68, "先有一根准线，才谈得上深浅", 10, LG)
    s.ln(140, 200, 620, 200, BR, 1.2)
    s.pt(140, 200, 3.5); s.pt(620, 200, 3.5)
    s.t(140, 186, "起", 8.5, LG)
    s.t(620, 186, "止", 8.5, LG)
    for i, h in enumerate([30, 46, 26, 58, 34]):
        x = 232 + i * 74
        s.ln(x, 200, x, 200 + h, OCH, 1.1)
    s.t(380, 292, "德之厚薄，一条一条量出来", 9, BR)
    s.t(380, 344, "绳是墨线，不是绑人的绳", 9, BR)
    s.t(380, 368, "乐不是被评价的，它就是尺", 8.5, LG)
    s.t(380, 392, "尺的刻度是德，不是掌声", 8.5, BR)
    s.save("lj1785a-sheng-de")


def a1786():
    s = S()
    s.t(380, 44, "律小大之称", 14, INK)
    s.t(380, 68, "不是越大越好，是相称才好", 10, LG)
    s.rc(150, 240, 80, 60, BR, 1.0); s.t(190, 278, "小钟", 8.5, LG)
    s.rc(300, 200, 120, 100, BR, 1.0); s.t(360, 278, "中钟", 8.5, LG)
    s.rc(470, 160, 170, 140, LINE, 1.0, "5 4"); s.t(555, 278, "大钟", 8.5, LG)
    s.ln(140, 300, 660, 300, LINE, 0.9)
    s.t(380, 344, "形对了，声才对；形不对，再费料也救不回来", 9, BR)
    s.t(380, 368, "尺寸不是气势，是准", 9, OCH)
    s.t(380, 392, "器大而声散，与器小而声塞，同为一病", 8.5, LG)
    s.save("lj1786a-lv-cheng")


def a1787():
    s = S()
    s.t(380, 44, "比终始之序", 14, INK)
    s.t(380, 68, "先排好次序，才谈得上好听", 10, LG)
    names = ["宫", "商", "角", "徵", "羽"]
    for i, nm in enumerate(names):
        x = 190 + i * 90
        s.cir(x, 230, 26, BR, 1.0)
        s.t(x, 236, nm, 11, INK)
        if i < 4:
            s.ln(x + 28, 230, x + 60, 230, BR, 1.0)
    s.t(190, 282, "始：最长之律", 8.5, LG)
    s.t(550, 282, "终：最短之律", 8.5, LG)
    s.t(380, 330, "比不是比较优劣，是排比成列", 9, BR)
    s.t(380, 356, "杂乱之中无美可言，哪怕每件都精", 9, LG)
    s.t(380, 384, "次序不是附属品，是内容成立的条件", 8.5, BR)
    s.save("lj1787a-bi-xu")


def a1788():
    s = S()
    s.t(380, 44, "以象事行", 14, INK)
    s.t(380, 68, "声音里藏着秩序，听久了就照着做", 10, LG)
    for i, (nm, shi) in enumerate([("宫", "君"), ("商", "臣"), ("角", "民"), ("徵", "事"), ("羽", "物")]):
        x = 180 + i * 100
        s.rc(x - 28, 190, 56, 40, BR, 1.0)
        s.t(x, 216, nm, 11, INK)
        s.ln(x, 230, x, 258, LINE, 0.9)
        s.rc(x - 26, 258, 52, 36, LINE, 1.0, "4 3")
        s.t(x, 282, shi, 10, OCH)
    s.t(380, 336, "象不是比喻，是法象：要人照着做", 9, BR)
    s.t(380, 362, "什么声音都在教人，不只雅乐", 9, BR)
    s.t(380, 388, "秩序不必宣示，日子久了自然入骨", 8.5, LG)
    s.save("lj1788a-xiang-shi")


def a1789():
    s = S()
    s.t(380, 44, "四理皆形见于乐", 14, INK)
    s.t(380, 68, "无形的道理，要靠有形的东西立住", 10, LG)
    for i, (nm, src) in enumerate([("亲疏", "和敬"), ("贵贱", "清浊高下"), ("长幼", "序"), ("男女", "阴阳律吕")]):
        x = 200 + i * 120
        s.ln(x, 178, x, 214, LINE, 0.9)
        s.rc(x - 46, 214, 92, 44, BR, 1.0)
        s.t(x, 242, nm, 10, INK)
        s.ln(x, 258, x, 288, BR, 0.9)
        s.rc(x - 46, 288, 92, 40, LINE, 1.0, "4 3")
        s.t(x, 312, src, 8.5, OCH)
    s.t(380, 350, "理无形，声有形；理借声而形", 9, BR)
    s.t(380, 376, "声音一坏，理也就跟着坏", 8.5, LG)
    s.t(380, 396, "为下文「礼慝而乐淫」伏笔", 8.5, BR)
    s.save("lj1789a-si-li")


def a1790():
    s = S()
    s.t(380, 44, "故曰：乐观其深矣", 14, INK)
    s.t(380, 68, "听得进去是耳，看得进去才是懂", 10, LG)
    s.cir(250, 240, 62, LINE, 1.0, )
    s.t(250, 246, "耳", 13, LG)
    s.t(250, 320, "听", 9, BR)
    s.cir(510, 240, 62, OCH, 1.2)
    s.cir(510, 240, 42, LINE, 0.9)
    s.t(510, 246, "心", 13, OCH)
    s.t(510, 320, "观", 9, BR)
    s.t(380, 348, "听它响不响，是耳的事", 9, LG)
    s.t(380, 372, "看出里面的亲疏贵贱，是心的事", 9, BR)
    s.t(380, 394, "愈观愈见其深", 8.5, OCH)
    s.save("lj1790a-guan-shen")


a1783(); a1784(); a1785(); a1786(); a1787(); a1788(); a1789(); a1790()
print("ok")
