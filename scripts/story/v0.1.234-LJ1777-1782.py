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


def s1777a():
    s = S()
    s.t(380, 44, "是故先王本之情性", 14, INK)
    s.t(380, 68, "先看人心里有什么，再定规矩", 10, LG)
    s.ln(380, 300, 380, 176, BR, 1.3)
    s.ln(380, 300, 330, 336, BR, 1.1)
    s.ln(380, 300, 430, 336, BR, 1.1)
    s.ln(380, 240, 348, 206, LG, 0.9)
    s.ln(380, 240, 412, 206, LG, 0.9)
    s.ln(380, 300, 380, 340, LINE, 1.0, "4 3")
    s.t(380, 358, "根：情性", 9.5, OCH)
    s.t(300, 268, "性：自然所感", 8.5, LG, 'start')
    s.t(420, 292, "情：因物念虑", 8.5, LG, 'start')
    s.t(380, 386, "本是要长在上面的东西，不是拿来用的料", 8.5, BR)
    s.save("lj1777a-ben-qing")


def s1778a():
    s = S()
    s.t(380, 44, "稽之度数，制之礼义", 14, INK)
    s.t(380, 68, "先量再裁：不量就裁，一定剪坏", 10, LG)
    s.rc(150, 190, 380, 90, LINE, 1.0)
    for i in range(0, 380, 24):
        s.ln(150 + i, 190, 150 + i, 200, LG, 0.8)
    s.t(340, 168, "度数：先考", 9, OCH)
    s.ln(240, 190, 240, 280, BR, 1.0)
    s.t(240, 300, "稽", 11, BR)
    s.ln(530, 190, 530, 280, BR, 1.2)
    s.t(530, 300, "制", 11, OCH)
    s.t(380, 336, "稽是量，制是裁；裁衣不是剪坏布", 9, BR)
    s.t(380, 364, "没有度数的礼义，就是空话", 9, LG)
    s.t(380, 390, "次序是死的：先考后裁", 8.5, BR)
    s.save("lj1778a-ji-zhi")


def s1779a():
    s = S()
    s.t(380, 44, "合生气之和，道五常之行", 14, INK)
    s.t(380, 68, "顺其性，还要引其路", 10, LG)
    d = []
    for i in range(0, 480, 4):
        d.append("%.0f,%.0f" % (140 + i, 240 - 26 * math.sin(i / 70.0)))
    s.p("M" + " L".join(d), BR, 1.2)
    s.t(380, 210, "合：与之和，不相激", 9, OCH)
    s.p("M470,268 Q520,268 552,312 L636,312", BR, 1.1)
    s.t(578, 292, "道：读如导", 8.5, OCH)
    s.t(380, 340, "五常在此是五行，不是仁义礼智信", 9, BR)
    s.t(380, 366, "熟词最易套错，一不留神就套反", 8.5, LG)
    s.t(380, 390, "只有合没有导是随波，只有导没有合是硬拽", 8.5, BR)
    s.save("lj1779a-he-dao")


def s1780a():
    s = S()
    s.t(380, 44, "使之阳而不散，阴而不密", 14, INK)
    s.t(380, 68, "好东西过了头就是病", 10, LG)
    s.cir(250, 230, 52, BR, 1.1)
    for i in range(6):
        a = math.radians(i * 60)
        s.ln(250 + 54 * math.cos(a), 230 + 54 * math.sin(a), 250 + 74 * math.cos(a), 230 + 74 * math.sin(a), LINE, 0.9)
    s.t(250, 236, "阳", 12, OCH)
    s.t(250, 306, "失在散：一放而尽", 8.5, LG)
    s.cir(510, 230, 52, BR, 1.1)
    s.cir(510, 230, 34, LINE, 0.9)
    s.t(510, 236, "阴", 12, OCH)
    s.t(510, 306, "失在密：收而不通", 8.5, LG)
    s.t(380, 340, "不是善恶上分阴阳，是过与不及上用力", 9, BR)
    s.t(380, 366, "热情过头是耗，沉静过头是滞", 8.5, LG)
    s.t(380, 390, "修养不是选边站，是两边都留一条通路", 8.5, BR)
    s.save("lj1780a-yang-yin")


def s1781a():
    s = S()
    s.t(380, 44, "刚气不怒，柔气不慑", 14, INK)
    s.t(380, 68, "不是磨平脾气，是不让它走到暴", 10, LG)
    s.ln(140, 200, 620, 200, LINE, 1.1, "6 4")
    s.t(380, 186, "界", 8.5, LG)
    s.ln(180, 200, 180, 270, INK, 1.3)
    s.ln(180, 200, 210, 236, BR, 1.0)
    s.t(180, 292, "刚：不至暴怒", 9, BR)
    s.p("M420,214 Q452,236 484,214 Q516,192 548,214", BR, 1.1)
    s.t(480, 292, "柔：不至恐惧", 9, LG)
    s.t(380, 336, "气不去，只节其过", 9.5, BR)
    s.t(380, 362, "刚的人可以不怒，柔的人可以不慑", 9, LG)
    s.t(380, 388, "这比改性格难，也比改性格对", 8.5, BR)
    s.save("lj1781a-gang-rou")


def s1782a():
    s = S()
    s.t(380, 44, "四畅交于中，而发作于外", 14, INK)
    s.t(380, 68, "和不是大家都一样，是各在各的位置上", 10, LG)
    s.cir(380, 200, 44, OCH, 1.2)
    s.t(380, 206, "中", 13, OCH)
    for (dx, dy, nm) in [(-1, 0, "阳"), (1, 0, "阴"), (0, -1, "刚"), (0, 1, "柔")]:
        s.ln(380 + dx * 56, 200 + dy * 56, 380 + dx * 92, 200 + dy * 92, BR, 1.0)
        s.t(380 + dx * 112, 200 + dy * 112 + 4, nm, 9.5, LG)
    s.t(380, 340, "安其位：各得其所；不相夺：各有其界", 9, BR)
    s.t(380, 366, "有位居之，有界守之，才叫和", 9, LG)
    s.t(380, 390, "位不正则夺，界不清则乱", 8.5, BR)
    s.save("lj1782a-si-chang")


s1777a(); s1778a(); s1779a(); s1780a(); s1781a(); s1782a()
print("ok")
