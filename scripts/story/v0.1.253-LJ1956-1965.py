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

def a1956():
    s = S()
    s.t(380, 44, "一处同听，各得其分", 15, INK)
    s.t(380, 66, "同一支乐，三种关系", 9.5, LG)
    for i, (lab, x) in enumerate((("宗庙", 150), ("乡里", 380), ("闺门", 610))):
        s.rc(x - 60, 150, 120, 90, BR if i % 2 == 0 else OCH, 0.9)
        s.t(x, 178, lab, 9, INK)
        for k in range(3):
            s.pt(x - 30 + k * 30, 208, 3.2, LG)
    for x in (150, 380, 610):
        s.arr(x, 126, x, 148, LINE, 0.8)
    s.t(380, 120, "同听", 9, OCH)
    s.t(150, 280, "和敬", 8, LG)
    s.t(380, 280, "和顺", 8, LG)
    s.t(610, 280, "和亲", 8, LG)
    s.t(380, 330, "敬、顺、亲：同一场里，各安其分", 9, BR)
    s.save("lj1956a-tong-ting")

def a1957():
    s = S()
    s.t(380, 44, "审一以定和", 15, INK)
    s.t(380, 66, "先有准，再有器，最后成文", 9.5, LG)
    s.ln(380, 130, 380, 260, BR, 1.4)
    s.pt(380, 130, 4, OCH)
    s.t(380, 118, "一·人声", 8, OCH)
    for i in range(4):
        x = 300 + i * 54
        s.ln(x, 200, x, 250, LINE, 0.8)
        s.cir(x, 258, 5, LINE, 0.8)
    s.t(380, 286, "比物·八音", 8, LG)
    s.rc(300, 300, 160, 26, OCH, 0.9)
    s.t(380, 318, "节奏合以成文", 8, OCH)
    s.t(380, 350, "次序一乱，越用力越散", 9, BR)
    s.save("lj1957a-shen-yi")

def a1958():
    s = S()
    s.t(380, 44, "合和父子君臣，附亲万民", 14.5, INK)
    s.t(380, 66, "先近后远，不可倒", 9.5, LG)
    for i in range(3):
        s.cir(380, 220, 34 + i * 40, BR if i == 0 else LINE, 0.9)
    s.pt(380, 220, 3, BR)
    s.t(380, 226, "", 8)
    s.t(380, 282, "父子君臣", 8, LG)
    s.t(380, 318, "乡里　万民", 8, LG)
    s.t(380, 358, "近处不和，远处也附不上", 9, BR)
    s.save("lj1958a-fu-qin")

def a1959():
    s = S()
    s.t(380, 44, "四个「得」", 15, INK)
    s.t(380, 66, "都在身上验得出", 9.5, LG)
    rows = [("听声·志意得广", "心"), ("执器·容貌得庄", "貌"), ("行位·行列得正", "行"), ("要节·进退得齐", "步")]
    for i, (a, b) in enumerate(rows):
        y = 140 + i * 46
        s.rc(200, y - 20, 300, 34, BR if i % 2 == 0 else OCH, 0.9)
        s.t(230, y + 2, b, 9, LG, anchor='start')
        s.t(420, y + 2, a, 8.5, INK)
        s.pt(540, y - 3, 3, LG)
    s.t(380, 356, "乐的功效不在感想里，在身上", 9, BR)
    s.save("lj1959a-si-de")

def a1960():
    s = S()
    s.t(380, 44, "天地之命，中和之纪", 14.5, INK)
    s.t(380, 66, "上、中、下三层，一线贯之", 9.5, LG)
    for i, lab in enumerate(("天　地", "中　和", "人　情")):
        y = 140 + i * 56
        s.ln(240, y, 520, y, BR if i % 2 == 0 else OCH, 1.2)
        s.t(230, y + 4, lab, 9, INK, anchor='end')
    s.ln(380, 128, 380, 290, OCH, 1.4)
    s.t(380, 320, "乐贯三层：通天地、主中和、本人情", 9, BR)
    s.save("lj1960a-san-ceng")

def a1961():
    s = S()
    s.t(380, 44, "饰喜与饰怒", 15, INK)
    s.t(380, 66, "喜怒都得有配得上的出口", 9.5, LG)
    s.p("M250,180 C250,150 290,150 290,180 L290,260 C290,278 250,278 250,260 Z", BR, 1.0)
    s.t(270, 226, "乐", 9, INK)
    s.t(270, 300, "饰喜", 8, OCH)
    s.ln(430, 170, 430, 250, OCH, 1.0)
    s.p("M430,170 C440,180 450,192 430,200 C410,192 420,180 430,170", OCH, 0.9, P)
    s.rc(400, 240, 60, 26, OCH, 0.9)
    s.t(430, 258, "鈇钺", 8, OCH)
    s.t(430, 300, "饰怒", 8, OCH)
    s.t(380, 340, "看一个人的修养，看他的怒放在哪里", 9, BR)
    s.save("lj1961a-shi-xi")

def a1962():
    s = S()
    s.t(380, 44, "礼乐可谓盛矣", 15, INK)
    s.t(380, 66, "软硬两头，都在", 9.5, LG)
    s.cir(280, 210, 48, BR, 0.9)
    s.t(280, 216, "和", 9, BR)
    s.rc(432, 162, 96, 96, OCH, 0.9)
    s.t(480, 216, "畏", 9, OCH)
    s.ln(200, 300, 560, 300, LINE, 1.0)
    s.t(280, 322, "只软是纵", 7.5, LG)
    s.t(480, 322, "只硬是暴", 7.5, LG)
    s.t(380, 352, "两样都在，才叫盛", 9, BR)
    s.save("lj1962a-ke-wei-sheng")

def a1963():
    s = S()
    s.t(380, 44, "如赐者宜何歌", 15, INK)
    s.t(380, 66, "不问哪支最好，问哪支与我合", 9.5, LG)
    s.cir(330, 210, 34, BR, 1.0)
    s.rc(344, 204, 42, 12, LINE, 0.8)
    s.ln(386, 206, 386, 214, LINE, 0.8)
    s.ln(386, 202, 386, 206, LINE, 0.8)
    s.ln(386, 214, 386, 218, LINE, 0.8)
    s.cir(452, 213, 9, OCH, 1.0)
    s.ln(461, 213, 512, 213, OCH, 1.2)
    s.ln(500, 213, 500, 226, OCH, 1.2)
    s.ln(508, 213, 508, 222, OCH, 1.2)
    s.t(330, 260, "性", 8, LG)
    s.t(478, 258, "歌", 8, LG)
    s.t(380, 310, "合不合，只有试过才知道", 9, BR)
    s.save("lj1963a-wen-ge")

def a1964():
    s = S()
    s.t(380, 44, "四等容量", 15, INK)
    s.t(380, 66, "不是高下，是容得下多少", 9.5, LG)
    data = [("颂", 110, "宽静柔正"), ("大雅", 90, "广大疏达"), ("小雅", 70, "恭俭好礼"), ("风", 50, "正直廉谦")]
    for i, (lab, w, who) in enumerate(data):
        x = 230 + i * 120
        s.rc(x, 200 - w, w, w, BR if i % 2 == 0 else OCH, 0.9)
        s.t(x + w / 2, 200 - w + 18, lab, 8.5, INK)
        s.t(x + w / 2, 222, who, 6.8, LG)
    s.ln(200, 200, 620, 200, LINE, 0.9)
    s.t(380, 300, "德狭而唱颂，唱不动", 9, BR)
    s.save("lj1964a-si-yi")

def a1965():
    s = S()
    s.t(380, 44, "肆直须慈，温良须断", 14.5, INK)
    s.t(380, 66, "刚里带软，软里有断", 9.5, LG)
    s.rc(210, 170, 130, 60, BR, 0.9)
    s.t(275, 196, "肆直", 8.5, INK)
    s.t(275, 218, "商", 8, OCH)
    s.rc(210, 250, 130, 60, BR, 0.9)
    s.t(275, 276, "慈爱", 8.5, BR)
    s.t(275, 298, "", 8)
    s.ln(275, 232, 275, 248, LINE, 0.8)
    s.rc(430, 170, 130, 60, OCH, 0.9)
    s.t(495, 196, "温良", 8.5, OCH)
    s.t(495, 218, "齐", 8, OCH)
    s.rc(430, 250, 130, 60, OCH, 0.9)
    s.t(495, 276, "能断", 8.5, OCH)
    s.ln(495, 232, 495, 248, LINE, 0.8)
    s.t(380, 340, "看自己缺哪一样，就知道该唱哪一支", 9, BR)
    s.save("lj1965a-yi-shang")

for f in (a1956, a1957, a1958, a1959, a1960, a1961, a1962, a1963, a1964, a1965):
    f()
print("ok")
