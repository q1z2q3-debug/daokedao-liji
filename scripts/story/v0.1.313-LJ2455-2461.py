# -*- coding: utf-8 -*-
import os
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
P = "#F7F4EE"; INK = "#25211D"; OCH = "#994433"; BR = "#7C6D5C"; LG = "#9A9186"; LINE = "#DCD5C8"


class S:
    def __init__(self):
        self.b = ['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>' % (P, BR)]

    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, c, w, d))

    def rc(self, x, y, w, h, c=INK, sw=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, c, sw, d))

    def p(self, d, c=BR, w=1.2, dash=None):
        dd = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (d, c, w, dd))

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x, y, size, c, anchor, FONT, s))

    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")


def head(s, t1, t2):
    s.t(380, 40, t1, 15, INK); s.t(380, 62, t2, 9.5, LG)


# 2455
s = S(); head(s, "轻丧迟归，处处降一等", "齐衰以下，不及殡，先之墓")
s.p("M130 262 Q 380 200 630 262", BR, 1.2); s.t(380, 238, "墓", 9.6, INK)
s.t(250, 292, "西面哭", 7.6, OCH); s.t(250, 310, "不北面：统于主人", 6.4, LG)
s.t(520, 292, "免麻于东方", 7.6, BR); s.t(520, 310, "不括发，轻一等", 6.4, LG)
s.ln(70, 330, 690, 330, LINE, 1.0, "5,4")
s.t(200, 354, "遂冠归家：补一遍礼", 7.0, BR)
s.t(200, 374, "又哭、三哭免袒", 6.4, LG)
s.t(560, 354, "三日成服 · 五哭告事毕", 7.0, BR)
s.t(560, 374, "哀有节数", 6.4, LG)
s.t(380, 108, "郑注：又哭、三哭之「袒」，衍字也", 7.6, OCH)
s.t(380, 132, "轻丧而袒非其宜——注家敢删经", 6.8, LG)
s.save("lj2455a-qi-shuai-bu-ji-bin")


# 2456
s = S(); head(s, "奔不了，就在此地立一个位", "闻丧不得奔丧，乃为位")
s.rc(120, 96, 520, 96, BR, 1.2)
s.t(380, 122, "为位", 12, INK)
s.t(380, 148, "如于家朝夕哭位", 7.4, LG)
s.t(380, 172, "括发袒 · 成踊 · 袭绖绞带 · 拜宾", 7.2, BR)
s.t(380, 206, "君命在身，一步也走不开", 7.2, LG)
s.ln(70, 226, 690, 226, LINE, 1.0, "5,4")
s.rc(110, 246, 250, 54, LG, 1.0); s.t(235, 268, "不言就次", 8.0, INK); s.t(235, 288, "不可以丧服废公职", 6.6, LG)
s.rc(400, 246, 250, 54, LG, 1.0); s.t(525, 268, "在官亦告就次", 8.0, BR); s.t(525, 288, "官舍里搭庐", 6.6, LG)
s.t(380, 330, "五哭而止：以迫公事，五日哀杀", 7.4, BR)
s.t(380, 356, "礼承认人力所不及，也给一个可以停的界", 7.0, LG)
s.save("lj2456a-wen-sang-bu-de-ben")


# 2457
s = S(); head(s, "礼不问你爱得多深，只问你有没有赶上", "若除丧而后归，则之墓")
seq = [("除丧", "服已除"), ("归", "回到乡里"), ("之墓", "先到墓上"), ("遂除", "除于墓"), ("于家不哭", "门内无哭位")]
for i, (a, b) in enumerate(seq):
    x = 60 + i * 128
    s.rc(x, 96, 108, 56, LG, 1.0)
    s.t(x + 54, 120, a, 8.4, OCH if i == 4 else INK)
    s.t(x + 54, 140, b, 6.4, LG)
    if i < 4:
        s.t(x + 122, 128, "→", 8, LG)
s.ln(70, 178, 690, 178, LINE, 1.0, "5,4")
s.t(380, 204, "在家的主人：无变于服，与之哭，不踊", 7.4, BR)
s.t(380, 230, "「无变于服」，自若时服也", 6.6, LG)
s.t(380, 266, "迟归不加礼，也不加罪：该做的补做完", 7.2, INK)
s.t(380, 292, "多做一步，是把私情铺到礼上", 6.8, LG)
s.p("M300 318 L 460 318", LG, 1.0, "3,3")
s.t(380, 344, "礼的期限是硬的", 7.2, BR)
s.save("lj2457a-chu-sang-er-hou-gui")


# 2458
s = S(); head(s, "礼的详略，本身就是等级", "自齐衰以下，所以异者免麻")
s.t(200, 100, "父母：除丧而归", 8.2, INK)
s.t(560, 100, "齐衰以下：除丧而归", 8.2, INK)
rows = [("之墓", "之墓"), ("括发袒", "免麻"), ("拜宾成踊", "哭而已"), ("遂除", "哭罢即除"), ("于家不哭", "—")]
for i, (a, b) in enumerate(rows):
    y = 132 + i * 32
    s.t(200, y, a, 7.2, BR)
    s.t(560, y, b, 7.6, OCH if i == 1 else BR)
    s.ln(70, y + 12, 690, y + 12, LINE, 0.6, "2,6")
s.t(380, 316, "七字概一等：唯着免麻，不括发", 7.4, INK)
s.t(380, 342, "「此免麻者，当谓至缌麻也」", 6.8, LG)
s.t(380, 368, "最轻的一档，也在这七个字里", 6.8, LG)
s.save("lj2458a-mian-ma-er-yi")


# 2459
s = S(); head(s, "三日五哭：数的是朝夕", "凡为位，非亲丧，齐衰以下皆即位")
days = [("初闻", ["一哭", ""]), ("明日", ["朝", "夕"]), ("又明日", ["朝", "夕"])]
for i, (d, cells) in enumerate(days):
    x = 110 + i * 190
    s.t(x, 96, d, 8.0, BR)
    s.rc(x - 60, 108, 120, 44, LG, 1.0)
    if cells[0]:
        s.b.append('<circle cx="%s" cy="130" r="3.4" fill="%s"/>' % (x - 24, OCH)); s.t(x - 24, 146, cells[0], 6.4, LG)
    if cells[1]:
        s.b.append('<circle cx="%s" cy="130" r="3.4" fill="%s"/>' % (x + 26, OCH)); s.t(x + 26, 146, cells[1], 6.4, LG)
s.t(380, 176, "三日之内哭五次，急欲奔丧，日程压到最紧", 7.2, LG)
s.ln(70, 196, 690, 196, LINE, 1.0, "5,4")
s.t(380, 222, "五哭，卒：主人出送宾，众主人兄弟皆出门", 7.2, BR)
s.t(380, 248, "哭止，相者告事毕，成服，拜宾", 7.2, BR)
s.rc(150, 276, 460, 54, LG, 1.0)
s.t(380, 298, "若所为位家远，则成服而往", 8.0, OCH)
s.t(380, 318, "外丧恩轻，故哀情缓；道远，容待赍送之物", 6.6, LG)
s.t(380, 356, "礼不是一味催人快，它算路程", 7.0, LG)
s.save("lj2459a-san-ri-wu-ku")


# 2460
s = S(); head(s, "恩越重，哭得越早", "齐衰望乡，大功望门，小功至门，缌麻即位")
s.ln(80, 220, 680, 220, BR, 1.2)
for x, a, b in [(120, "乡", "齐衰 · 望乡而哭"), (320, "门", "大功 · 望门而哭"), (500, "门内", "小功 · 至门而哭"), (650, "位", "缌麻 · 即位而哭")]:
    s.ln(x, 214, x, 226, INK, 1.2)
    s.t(x, 250, a, 9.0, INK)
    s.t(x, 272, b, 6.4, LG)
s.p("M110 300 Q 380 258 660 300", OCH, 1.2, "4,4")
s.t(380, 322, "从多远开始哭，就是心里的轻重", 7.2, OCH)
s.t(380, 348, "《杂记》作「大功望乡」，此作「望门」", 6.8, LG)
s.t(380, 372, "疏：彼谓本齐衰而降服大功者", 6.8, LG)
s.save("lj2460a-wang-xiang-er-ku")


# 2461
s = S(); head(s, "地方即关系", "哭父之党于庙，母妻之党于寝")
places = [("庙", "父之党", 90, 96), ("寝", "母、妻之党", 250, 96), ("庙门外", "师", 470, 96)]
for a, b, x, y in places:
    s.rc(x, y, 150, 58, LG, 1.0); s.t(x + 75, y + 24, a, 9.0, INK); s.t(x + 75, y + 46, b, 6.4, LG)
s.rc(90, 178, 150, 58, LG, 1.0); s.t(165, 202, "寝门外", 9.0, INK); s.t(165, 224, "朋友", 6.4, LG)
s.rc(290, 178, 300, 58, LG, 1.0); s.t(440, 202, "野张帷", 9.0, OCH); s.t(440, 224, "所识：最远，最轻", 6.4, LG)
s.ln(70, 258, 690, 258, LINE, 1.0, "5,4")
s.t(380, 284, "逸《奔丧礼》：壹哭而已，不踊", 7.4, BR)
s.t(380, 310, "言壹哭，则不为位矣", 6.8, LG)
s.t(380, 344, "无服亦哭，但只给地方，不给位", 7.2, INK)
s.t(380, 370, "母党在寝在庙，皇、熊二说并存", 6.8, LG)
s.save("lj2461a-ku-fu-zhi-dang")
print("story done")
