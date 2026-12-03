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
    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x, y, size, c, anchor, FONT, s))
    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1, y1, x2, y2, c, w)
        ang = math.atan2(y2 - y1, x2 - x1)
        for k in (0.42, -0.42):
            self.ln(x2, y2, x2 - 9 * math.cos(ang - k), y2 - 9 * math.sin(ang - k), c, w)
    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")

def a1976():
    s = S()
    s.t(380, 44, "易三件，留两件", 15, INK)
    s.t(380, 66, "换的是重的，留的是同的", 9.5, LG)
    s.rc(180, 130, 150, 170, BR, 1.0)
    s.t(255, 118, "易", 9, BR)
    for i, lab in enumerate(("冠", "要带", "衰")):
        s.t(255, 176 + i * 38, lab, 9, INK)
        s.arr(330, 172 + i * 38, 366, 172 + i * 38, BR, 0.8)
    s.rc(380, 130, 150, 170, OCH, 1.0, "4,3")
    s.t(455, 118, "不易", 9, OCH)
    for i, lab in enumerate(("杖", "绳屦")):
        s.t(455, 186 + i * 44, lab, 9, LG)
    s.rc(410, 176 + 0, 0, 0, 0, 0, None) if False else None
    s.t(380, 330, "先分重与同，才知动哪一件、留哪一件", 9, BR)
    s.save("lj1976a-yi-bu-yi")

def a1977():
    s = S()
    s.t(380, 44, "功衰在外，练冠在内", 14.5, INK)
    s.t(380, 66, "服不加重，称却要加敬", 9.5, LG)
    s.rc(160, 140, 190, 170, BR, 1.0)
    s.t(255, 128, "己·功衰", 8.5, BR)
    s.cir(255, 232, 26, OCH, 1.0)
    s.t(255, 238, "殇", 9, OCH)
    s.t(255, 286, "练冠祔之", 8, LG)
    s.rc(410, 170, 190, 90, LINE, 0.9)
    s.t(505, 200, "阳童某甫", 9, INK)
    s.t(505, 226, "不名", 8, OCH)
    s.t(380, 340, "轻其服，重其称", 9, BR)
    s.save("lj1977a-bu-ming")

def a1978():
    s = S()
    s.t(380, 44, "唯以哭对", 15, INK)
    s.t(380, 66, "这一刻，问话都省了", 9.5, LG)
    s.rc(150, 170, 150, 80, LG, 0.9)
    s.t(225, 205, "告者", 9, LG)
    s.t(225, 228, "来报丧", 7.5, LG)
    s.arr(310, 210, 400, 210, BR, 1.0)
    s.rc(410, 170, 180, 80, BR, 1.0)
    s.t(500, 220, "哭", 20, BR)
    s.t(380, 290, "不问细节，不讲客套，只哭", 9, BR)
    s.t(380, 330, "礼不是废了，是缓了一步", 9, BR)
    s.save("lj1978a-yi-ku-dui")

def a1979():
    s = S()
    s.t(380, 44, "两种节奏", 15, INK)
    s.t(380, 66, "疏者随人，亲者自终", 9.5, LG)
    s.ln(150, 200, 610, 200, LINE, 1.0)
    for i in range(5):
        s.ln(150 + i * 115, 192, 150 + i * 115, 208, LINE, 0.7)
    s.rc(150, 150, 230, 34, BR, 0.9)
    s.t(265, 172, "疏者·与主人同成", 7.5, BR)
    s.rc(380, 150, 230, 34, OCH, 0.9)
    s.t(495, 172, "亲者·终其日数", 7.5, OCH)
    s.ln(380, 236, 610, 236, OCH, 1.2)
    s.t(495, 258, "一日不少", 8, OCH)
    s.t(380, 320, "亲者不肯少服一日", 9, BR)
    s.save("lj1979a-ri-shu")

def a1980():
    s = S()
    s.t(380, 44, "摄而不可移", 15, INK)
    s.t(380, 66, "祔亲主，练祥归子，殡祭不入正室", 8.5, LG)
    s.rc(200, 150, 150, 120, BR, 1.0)
    s.t(275, 200, "正室", 10, INK)
    s.t(275, 226, "適", 7.5, LG)
    s.arr(400, 210, 350, 210, LINE, 0.9)
    s.ln(352, 196, 352, 224, OCH, 1.6)
    s.rc(420, 150, 150, 120, LINE, 0.9)
    s.t(495, 200, "别祭", 9, LG)
    s.t(495, 226, "坛", 8, LG)
    s.t(380, 300, "能代其事，不能移其位", 9, BR)
    s.t(380, 336, "祔祖姑必亲，练祥归子，殡祭在偏", 8.5, LG)
    s.save("lj1980a-she-wei")

def a1981():
    s = S()
    s.t(380, 44, "服随位改", 15, INK)
    s.t(380, 66, "位一变，服就变", 9.5, LG)
    s.p("M270,150 L270,270 L330,270 L330,150 L300,150 L300,240", BR, 1.2)
    s.t(300, 300, "妾·服女君之党", 8, BR)
    s.ln(360, 210, 430, 210, LINE, 0.8)
    s.pt(445, 210, 5, OCH)
    s.t(470, 205, "摄女君", 8.5, OCH, anchor='start')
    s.p("M520,150 L520,270 L580,270 L580,150 L550,150 L550,240", LG, 1.0, "none")
    s.t(550, 300, "不再服", 8, LG)
    s.t(380, 340, "服不只是哀，也是防", 9, BR)
    s.save("lj1981a-fu-sui-wei")

def a1982():
    s = S()
    s.t(380, 44, "望乡即哭", 15, INK)
    s.t(380, 66, "哭有界，脚有去处", 9.5, LG)
    s.ln(180, 250, 580, 250, BR, 1.2, "6,4")
    s.t(380, 274, "丧者之乡", 8, LG)
    for i in range(3):
        s.p("M%d,250 C%d,%d %d,%d %d,250" % (300 - i * 30, 300 - i * 30, 190 - i * 8, 330 + i * 26, 190 - i * 8, 360 + i * 26), LINE, 1.0, "none")
    s.t(240, 190, "哭", 9, BR)
    s.pt(180, 250, 3, BR)
    s.t(380, 320, "哭不必到家，望乡即哭；赶不上也自己走完", 8.5, BR)
    s.save("lj1982a-bu-dai")

def a1983():
    s = S()
    s.t(380, 44, "无人主，则疏者主", 14.5, INK)
    s.t(380, 66, "礼不看亲疏，看有没有人做", 8.5, LG)
    s.rc(210, 190, 120, 60, BR, 1.0)
    s.t(270, 226, "无主之丧", 8, INK)
    s.arr(340, 220, 400, 220, OCH, 1.0)
    s.rc(410, 190, 120, 60, OCH, 1.0)
    s.t(470, 218, "虞祔", 9, OCH)
    s.t(470, 240, "收尾", 7.5, LG)
    s.t(380, 310, "收尾没人做，丧就不算完", 9, BR)
    s.save("lj1983a-wu-zhu")

def a1984():
    s = S()
    s.t(380, 44, "己减，客不减", 15, INK)
    s.t(380, 66, "两套时间对不上", 9.5, LG)
    s.ln(200, 280, 200, 130, BR, 1.2)
    for i, y in enumerate((260, 230, 200, 175)):
        s.ln(192, y, 208, y, LG, 0.7)
    s.t(200, 300, "己·礼已将尽", 8, LG)
    s.ln(470, 280, 470, 130, OCH, 1.4)
    for y in (280, 250, 215, 180, 150):
        s.ln(462, y, 478, y, OCH, 0.7)
    s.t(470, 300, "客·初来", 8, OCH)
    s.t(380, 340, "不能拿自己的末尾，应付人家的开头", 8.5, BR)
    s.save("lj1984a-bu-sha")

def a1985():
    s = S()
    s.t(380, 44, "弁绖：一套公服", 14.5, INK)
    s.t(380, 66, "穿上它，先把自家的事卸下", 8.5, LG)
    for i, lab in enumerate(("哭大夫", "与殡", "兄弟轻丧")):
        x = 210 + i * 160
        s.p("M%d,190 L%d,190 L%d,164 L%d,164 Z" % (x - 26, x + 26, x + 18, x - 18), BR, 1.1, P)
        s.ln(x - 34, 190, x + 34, 190, BR, 1.2)
        s.t(x, 214, lab, 8, INK)
    s.t(380, 280, "私丧再重，也不穿着自家的衰去临人", 9, BR)
    s.t(380, 320, "安慰人时，带的是他的事，不是自己的事", 8.5, LG)
    s.save("lj1985a-bian-jing")

for f in (a1976, a1977, a1978, a1979, a1980, a1981, a1982, a1983, a1984, a1985):
    f()
print("ok")
