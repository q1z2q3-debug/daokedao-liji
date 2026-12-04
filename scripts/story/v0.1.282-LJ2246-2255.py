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
    def p(self, d, c=BR, w=1.2):
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (d, c, w))
    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x, y, size, c, anchor, FONT, s))
    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1, y1, x2, y2, c, w)
        ang = math.atan2(y2 - y1, x2 - x1)
        for k in (0.42, -0.42):
            self.ln(x2, y2, x2 - 9 * math.cos(ang - k), y2 - 9 * math.sin(ang - k), c, w)
    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")

def head(s, t1, t2):
    s.t(380, 40, t1, 15, INK); s.t(380, 62, t2, 9.5, LG)

def a2246():
    s = S(); head(s, "紧挨孝的下一格", "四代盛王，未有遗年者；年之贵乎天下久矣")
    for i, a in enumerate(("虞", "夏", "殷", "周")):
        x = 150 + i * 120
        s.rc(x, 100, 90, 44, LG, 1.0); s.t(x + 45, 128, a, 11, INK)
    s.t(380, 166, "天下之盛王，更无他善以加之", 8.5, LG)
    s.ln(70, 184, 690, 184, LINE, 1.0, "5,4")
    s.rc(200, 206, 120, 40, BR, 1.2); s.t(260, 231, "事亲·孝", 8.5, INK)
    s.rc(430, 214, 120, 40, LG, 1.0); s.t(490, 239, "贵年·齿", 8.5, INK)
    s.arr(330, 226, 424, 226, BR, 0.9); s.t(377, 214, "次", 7.5, BR)
    s.t(380, 282, "不是同格，也不是更低", 8.5, LG)
    s.t(380, 310, "紧挨着的下一格", 10, INK)
    s.t(380, 340, "四代只有这一条共通", 8.5, BR)
    s.t(380, 372, "我把敬老放在第几位", 9, LG)
    s.save("lj2246a-ci-hu-qin")

def a2247():
    s = S(); head(s, "礼数跟着「问」走", "朝廷同爵则尚齿")
    s.rc(100, 96, 250, 46, LG, 1.0); s.t(225, 124, "同爵 → 尚齿：年长在前", 7.8, INK)
    s.rc(120, 164, 200, 54, BR, 1.2); s.t(220, 186, "七十：杖于朝", 8, INK); s.t(220, 206, "君问 → 布席堂上", 7.2, BR)
    s.rc(400, 164, 200, 54, LG, 1.0); s.t(500, 186, "八十：不俟朝", 8, INK); s.t(500, 206, "君揖即退", 7.2, LG)
    s.arr(520, 222, 520, 246, LG, 0.9)
    s.t(500, 264, "君有问 → 就其家", 7.5, BR)
    s.t(225, 246, "朝位本立于庭", 7.2, LG)
    s.ln(70, 286, 690, 286, LINE, 1.0, "5,4")
    s.t(380, 310, "弟达乎朝廷", 9.5, INK)
    s.t(380, 336, "许致仕则礼倒：七十不俟朝、八十杖于朝", 7.8, LG)
    s.t(380, 366, "我这儿的老人，还站着吗", 9, BR)
    s.save("lj2247a-chao-ting")

def a2248():
    s = S(); head(s, "并肩走是不敬", "肩而不并，不错则随，见老者则车徒辟")
    def fig(x, y, r=7, c=LG):
        s.p("M%d,%d a%d,%d 0 1,0 %d,0 a%d,%d 0 1,0 -%d,0" % (x - r, y, r, r, 2 * r, r, r, 2 * r), c, 1.0)
        s.ln(x, y + 8, x, y + 30, c, 1.0)
        s.ln(x - 10, y + 16, x + 10, y + 16, c, 0.8)
    s.t(150, 96, "并肩（禁）", 7.5, BR); s.t(380, 96, "雁行（兄党）", 7.5, LG); s.t(610, 96, "随行（父党）", 7.5, LG)
    fig(126, 112, 6, BR); fig(154, 112, 6, BR)
    s.ln(112, 168, 168, 168, BR, 0.8, "3,3")
    fig(356, 112, 6); fig(384, 124, 6)
    fig(584, 104, 6); fig(584, 140, 6)
    s.t(380, 196, "见老者则车、徒辟", 8.5, BR)
    s.ln(70, 214, 690, 214, LINE, 1.0, "5,4")
    s.rc(240, 234, 130, 40, BR, 1.2); s.t(305, 259, "斑白不以任", 8, INK)
    s.t(400, 259, "少者代挑", 8, LG, "start")
    s.t(380, 300, "居乡以齿：老穷不遗，强不犯弱，众不暴寡", 8, LG)
    s.t(380, 330, "敬老不是礼貌，是乡里的秩序", 9, INK)
    s.t(380, 366, "我今天和谁并了肩", 9, BR)
    s.save("lj2248a-dao-lu")

def a2249():
    s = S(); head(s, "带怨气的追忆", "古之道：五十不为甸徒，颁禽隆诸长者")
    for r in range(4):
        for c in range(4):
            s.rc(96 + c * 14, 100 + r * 14, 12, 12, LG, 0.8)
    s.t(150, 176, "甸 64 井", 7.5, LG, "start")
    s.arr(230, 128, 300, 128, LG, 0.9); s.t(265, 116, "一乘", 7, LG)
    s.t(380, 128, "长毂一乘 + 步卒七十二", 8, LG)
    s.rc(480, 104, 180, 44, BR, 1.2); s.t(570, 132, "五十不为甸徒", 8, INK)
    s.t(380, 186, "颁禽隆诸长者：多其老者", 8, BR)
    s.ln(70, 208, 690, 208, LINE, 1.0, "5,4")
    s.t(200, 232, "獀狩", 9, INK); s.t(560, 232, "军旅", 9, INK)
    s.t(200, 254, "什伍同爵则尚齿", 7.5, LG); s.t(560, 254, "部曲之中亦让", 7.5, LG)
    s.t(380, 290, "礼最难行的两个地方：田与兵", 9, LG)
    s.t(380, 322, "「古之道」：周末力役烦重，却道周初之事", 8, LG)
    s.t(380, 356, "最难让的地方，我让了吗", 9, BR)
    s.save("lj2249a-sou-shou")

def a2250():
    s = S(); head(s, "一条道，五处", "发诸朝廷 · 行乎道路 · 至乎州巷 · 放乎獀狩 · 脩乎军旅")
    st = (("朝廷", "发"), ("道路", "行"), ("州巷", "至"), ("獀狩", "放"), ("军旅", "脩"))
    for i, (a, b) in enumerate(st):
        x = 60 + i * 132
        s.rc(x, 108, 104, 50, LG, 1.0)
        s.t(x + 52, 130, a, 8.5, INK); s.t(x + 52, 148, b, 7.5, BR)
        if i < 4: s.arr(x + 106, 133, x + 128, 133, LG, 0.8)
    s.t(380, 178, "同一条道，动词换了五个", 8.5, LG)
    s.ln(70, 196, 690, 196, LINE, 1.0, "5,4")
    s.t(380, 220, "众以义死之", 10, BR)
    s.t(380, 244, "注只四字：死此孝弟之礼", 7.5, LG)
    s.t(380, 274, "上文只言弟，此兼言孝：以孝故能弟", 8, LG)
    s.t(380, 306, "守到死，才算守", 9.5, INK)
    s.t(380, 340, "这条道，我走到第几处断了", 9, BR)
    s.t(380, 372, "教化不是讲出来的，是走出来的", 8.5, LG)
    s.save("lj2250a-wu-chu")

def a2251():
    s = S(); head(s, "五场五材", "五者，天下之大教也")
    five = (("明堂", "祀文王", "孝"), ("大学", "食三老五更", "弟"), ("西学", "祀先贤", "德"), ("藉田", "亲耕", "养"), ("朝觐", "诸侯朝", "臣"))
    for i, (a, b, c) in enumerate(five):
        x = 50 + i * 134
        s.rc(x, 100, 118, 66, BR if c in ("孝", "弟") else LG, 1.0)
        s.t(x + 59, 122, a, 8, INK); s.t(x + 59, 140, b, 6.8, LG); s.t(x + 59, 158, "教" + c, 8.5, BR)
    s.t(380, 190, "五个场地，就是五种教材", 8.5, LG)
    s.ln(70, 208, 690, 208, LINE, 1.0, "5,4")
    s.t(380, 232, "西学在国之西郊，即虞庠", 8, LG)
    s.t(380, 258, "三老五更本养老，属弟者：与上孝对文", 8, LG)
    s.t(380, 288, "五者为周公制礼后事，不独论武王", 8, BR)
    s.t(380, 322, "天下之大教，非一国之教", 9.5, INK)
    s.t(380, 354, "我拿什么教人", 9, BR)
    s.save("lj2251a-wu-jiao")

def a2252():
    s = S(); head(s, "天子下场跳舞", "袒割 · 执酱而馈 · 执爵而酳 · 冕而总干")
    acts = ("袒而割牲", "执酱而馈", "执爵而酳", "冕而总干")
    for i, a in enumerate(acts):
        x = 110 + i * 140
        s.rc(x, 100, 118, 48, BR if i == 3 else LG, 1.2 if i == 3 else 1.0)
        s.t(x + 59, 130, a, 7.6, INK)
        if i < 3: s.arr(x + 120, 124, x + 138, 124, LG, 0.8)
    s.t(380, 172, "冕：最尊之服　　干：盾，最粗之器", 8, BR)
    s.ln(70, 190, 690, 190, LINE, 1.0, "5,4")
    s.t(380, 214, "乡里有齿 · 老穷不遗 · 强不犯弱 · 众不暴寡", 7.6, LG)
    s.t(380, 238, "此由大学来者也", 8, BR)
    s.t(380, 268, "天子设四学：周 · 殷 · 夏 · 虞", 8, LG)
    s.t(380, 294, "当入学而大子齿：太子亦论年", 8, LG)
    s.t(380, 326, "最尊的服饰配最粗的动作", 9, INK)
    s.t(380, 358, "我肯为谁下场", 9, BR)
    s.save("lj2252a-yang-lao")

def a2253():
    s = S(); head(s, "次序就是态度", "诸侯待于竟，天子先见百年者")
    s.ln(70, 150, 690, 150, LG, 1.0, "6,4"); s.t(380, 142, "竟（境）", 7.5, LG)
    s.rc(470, 100, 140, 40, LG, 1.0); s.t(540, 126, "诸侯：待于竟", 7.6, INK)
    s.rc(110, 164, 150, 44, BR, 1.2); s.t(185, 192, "百年者", 9, INK)
    s.arr(470, 122, 270, 180, BR, 1.0); s.t(370, 130, "天子先入", 7.5, BR)
    s.ln(70, 222, 690, 222, LINE, 1.0, "5,4")
    s.t(380, 246, "八十九十：东西行，弗敢过", 8, LG)
    s.t(380, 270, "道经之则必往就见", 7.6, LG)
    s.t(380, 296, "欲言政者，君就之可也", 8, BR)
    s.t(380, 328, "不是召来，是走上去", 9.5, INK)
    s.t(380, 360, "我是召他来，还是走上去", 9, BR)
    s.save("lj2253a-xun-shou")

def a2254():
    s = S(); head(s, "官高仍后入", "壹命齿于乡里，再命齿于族，三命不齿")
    for i, (a, b) in enumerate((("壹命", "齿于乡里"), ("再命", "齿于族"), ("三命", "不齿·席宾东"))):
        y = 96 + i * 48
        s.rc(150, y, 100, 38, LG, 1.0); s.t(200, y + 24, a, 8.5, INK)
        s.t(270, y + 24, b, 8, BR, "start")
    s.rc(470, 96, 160, 86, BR, 1.2); s.t(550, 120, "族有七十者", 8.5, INK)
    s.t(550, 142, "三命者弗敢先", 8, BR); s.t(550, 162, "待一人举觯乃入", 7, LG)
    s.ln(70, 202, 690, 202, LINE, 1.0, "5,4")
    s.t(380, 226, "七十者不有大故不入朝", 8, LG)
    s.t(380, 250, "若入，君先与之揖让，而后及爵者", 8, BR)
    s.t(380, 282, "官爵可以让年辈", 9, LG)
    s.t(380, 308, "但不能让到「我先你后」", 9, INK)
    s.t(380, 342, "我的位置，让到哪一格为止", 9, BR)
    s.t(380, 372, "乡射饮酒时，以年次立若坐", 8, LG)
    s.save("lj2254a-ming-chi")

def a2255():
    s = S(); head(s, "善不敢据为己有", "天子让德于天，士庶人本诸父母")
    four = (("天子", "天"), ("诸侯", "天子"), ("卿大夫", "诸侯"), ("士庶人", "父母 · 长老"))
    for i, (a, b) in enumerate(four):
        y = 96 + i * 48
        s.rc(110, y, 90, 38, LG, 1.0); s.t(155, y + 24, a, 7.8, INK)
        s.arr(206, y + 19, 296, y + 19, BR, 0.8)
        s.t(340, y + 24, b, 8, BR, "start")
    s.ln(70, 296, 690, 296, LINE, 1.0, "5,4")
    s.t(380, 318, "禄爵庆赏，成诸宗庙", 8.5, LG)
    s.t(380, 342, "示以敬顺之道，不敢专也", 8.5, BR)
    s.t(380, 372, "我这一件好事，记在谁名下", 9, INK)
    s.save("lj2255a-rang-shan")

for f in (a2246, a2247, a2248, a2249, a2250, a2251, a2252, a2253, a2254, a2255):
    f()
print("story done")
