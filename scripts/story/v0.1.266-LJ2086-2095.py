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
    def xm(self, x, y, s, c=BR, w=1.2):
        self.ln(x - s, y - s, x + s, y + s, c, w)
        self.ln(x + s, y - s, x - s, y + s, c, w)
    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")

def a2086():
    s = S()
    s.t(380, 42, "亲到极处，仍留一道界", 15, INK)
    s.t(380, 64, "嫂不抚叔，叔不抚嫂", 9.5, LG)
    s.cir(260, 200, 46, BR, 1.2)
    s.t(260, 205, "嫂", 12, INK)
    s.cir(500, 200, 46, BR, 1.2)
    s.t(500, 205, "叔", 12, INK)
    s.ln(310, 200, 450, 200, LG, 1.0, "4,4")
    s.xm(380, 200, 9, OCH, 1.4)
    s.t(380, 172, "不抚", 9.5, OCH)
    s.t(260, 268, "同气之亲", 8.5, LG)
    s.t(500, 268, "同气之亲", 8.5, LG)
    s.t(380, 300, "郑注只二字：远别", 10, BR)
    s.t(380, 330, "别不是疏远，是把某种近留在界外", 10, LG)
    s.t(380, 364, "礼之深，常在这种「到此处为止」", 10.5, BR)
    s.save("lj2086a-sao-shu")

def a2087():
    s = S()
    s.t(380, 42, "忧的不是没有，是得了用不上", 15, INK)
    s.t(380, 64, "君子有三患：闻 · 学 · 行", 9.5, LG)
    for i, (lab, sub) in enumerate((("闻", "怕听不到"), ("学", "怕学不进"), ("行", "怕做不到"))):
        y = 290 - i * 74
        s.rc(180, y, 150, 40, BR if i < 2 else OCH, 1.1)
        s.t(255, y + 26, lab, 12, INK)
        s.t(360, y + 26, sub, 9, LG, 'start')
    s.arr(255, 250, 255, 216, BR, 0.9)
    s.arr(255, 176, 255, 142, BR, 0.9)
    s.t(500, 130, "由外入内", 9.5, LG)
    s.t(500, 176, "一级深一级", 9.5, BR)
    s.t(500, 240, "世人多止于第一患", 9.5, LG)
    s.t(380, 366, "闻而不学、学而不行，前功尽废", 10.5, BR)
    s.save("lj2087a-san-huan")

def a2088():
    s = S()
    s.t(380, 42, "耻心一半照己，一半照所治", 15, INK)
    s.t(380, 64, "五耻：位 · 言 · 得 · 民 · 功", 9.5, LG)
    items = (("居其位，无其言", "虚位"), ("有其言，无其行", "虚言"), ("既得之，又失之", "虚得"))
    for i, (a, b) in enumerate(items):
        y = 110 + i * 40
        s.rc(120, y, 230, 28, BR, 0.9)
        s.t(235, y + 19, a, 9, INK)
        s.t(370, y + 19, b, 8.5, OCH, 'start')
    s.ln(80, 248, 680, 248, LINE, 1.0, "5,4")
    items2 = (("地有余而民不足", "不能养民"), ("众寡均而倍焉", "不能率众"))
    for i, (a, b) in enumerate(items2):
        y = 266 + i * 40
        s.rc(120, y, 230, 28, LG, 0.9)
        s.t(235, y + 19, a, 9, INK)
        s.t(370, y + 19, b, 8.5, OCH, 'start')
    s.t(600, 130, "向内：五虚", 9, LG)
    s.t(600, 290, "向外：两不能", 9, LG)
    s.t(380, 372, "同一颗耻心，一半照自己，一半照所治", 10, BR)
    s.save("lj2088a-wu-chi")

def a2089():
    s = S()
    s.t(380, 42, "难时先减自己的排场", 15, INK)
    s.t(380, 64, "凶年：乘驽马，祀以下牲", 9.5, LG)
    s.ln(90, 150, 670, 150, LG, 1.0)
    for i, lab in enumerate(("种", "戎", "齐", "道", "田", "驽")):
        x = 120 + i * 100
        s.ln(x, 150, x, 128, BR, 1.2)
        s.t(x, 120, lab, 9, INK)
    s.t(620, 186, "驽：负重载远，最下", 9, OCH, 'start')
    s.pt(620, 150, 4, OCH)
    s.t(380, 236, "大牢 → 少牢 → 特豕 → 特豚", 11, INK)
    s.t(380, 262, "天子诸侯降一等，卿大夫降一等，士降一等", 9, LG)
    s.t(380, 316, "注：自贬损，亦取易供", 10, BR)
    s.t(380, 350, "君先减自己，民才减得下去", 10.5, BR)
    s.save("lj2089a-xiong-nian")

def a2090():
    s = S()
    s.t(380, 42, "一篇礼因一次问学才回到纸上", 15, INK)
    s.t(380, 64, "恤由之丧，哀公使孺悲之孔子", 9.5, LG)
    s.cir(200, 180, 40, BR, 1.2)
    s.t(200, 186, "孔子", 10, INK)
    s.cir(470, 180, 40, LG, 1.0)
    s.t(470, 186, "孺悲", 10, LG)
    s.arr(430, 180, 246, 180, OCH, 1.0)
    s.t(338, 168, "学士丧礼", 9, OCH)
    s.t(200, 240, "礼在人身", 9, LG)
    s.t(470, 240, "礼在纸上", 9, LG)
    s.rc(560, 300, 120, 50, OCH, 1.0)
    s.t(620, 330, "士丧礼", 9.5, OCH)
    s.arr(500, 216, 574, 296, BR, 0.9)
    s.t(380, 322, "时人僣上，士丧礼已废", 9.5, LG)
    s.t(380, 366, "「于是乎书」：录而存之，非创为之", 10, BR)
    s.save("lj2090a-xu-you")

def a2091():
    s = S()
    s.t(380, 42, "他只见醉，未见序", 15, INK)
    s.t(380, 64, "子贡观于蜡：一国之人皆若狂", 9.5, LG)
    s.rc(100, 110, 250, 110, BR, 1.0)
    s.t(225, 138, "饮之初", 9.5, OCH)
    s.t(225, 166, "正齿位", 9, LG)
    s.t(225, 190, "六十者坐，五十者立", 8.5, LG)
    s.rc(420, 110, 250, 110, LG, 1.0, "5,4")
    s.t(545, 138, "饮之末", 9.5, LG)
    s.t(545, 166, "无不醉者", 9, LG)
    s.t(545, 190, "如狂", 8.5, LG)
    s.arr(356, 165, 414, 165, BR, 0.9)
    s.t(380, 254, "子贡到得晚", 9.5, BR)
    s.t(380, 300, "蜡之乐不在醉，在醉之前的齿位", 10, LG)
    s.t(380, 340, "孔子不驳他，只把镜头往前拉", 10.5, BR)
    s.save("lj2091a-zi-gong")

def a2092():
    s = S()
    s.t(380, 42, "那一日的狂，是拿一百日换的", 15, INK)
    s.t(380, 64, "百日之蜡，一日之泽", 9.5, LG)
    for i in range(20):
        s.ln(80 + i * 17, 190, 80 + i * 17, 150, BR, 1.1)
    s.t(240, 210, "百日之劳", 9.5, LG)
    s.cir(640, 170, 26, OCH, 1.2)
    s.t(640, 175, "一日", 9.5, OCH)
    s.t(640, 214, "之泽", 8.5, OCH)
    s.ln(80, 240, 680, 240, LINE, 1.0, "5,4")
    s.t(380, 276, "蜡祭主先啬：祭教人稼穑者", 9.5, LG)
    s.t(380, 306, "大饮烝，劳农以休息之", 9.5, LG)
    s.t(380, 352, "看不懂这一层，只见醉；看懂了，见醉底下的一百天", 10, BR)
    s.save("lj2092a-bai-ri")

def a2093():
    s = S()
    s.t(380, 42, "不是折中，是按时候换手", 15, INK)
    s.t(380, 64, "一张一弛，文武之道", 9.5, LG)
    # 张：弓弧 + 绷直之弦
    s.p("M 110 250 Q 180 110 250 250", BR, 1.6)
    s.ln(110, 250, 250, 250, BR, 1.0)
    s.t(180, 128, "张", 13, INK)
    s.t(180, 282, "久张则绝其力 · 弗能", 8.5, LG)
    # 弛：弓弧 + 落弦松垂
    s.p("M 420 250 Q 490 110 560 250", BR, 1.6)
    s.p("M 420 250 Q 490 286 560 250", LG, 1.0, "none")
    s.t(490, 128, "弛", 13, INK)
    s.t(490, 318, "久弛则失其体 · 弗为", 8.5, LG)
    s.t(380, 348, "一时须张，一时须弛；劳逸相参，乃得中道", 10, BR)
    s.save("lj2093a-yi-zhang")

def a2094():
    s = S()
    s.t(380, 42, "礼的时候不许人重排", 15, INK)
    s.t(380, 64, "献子以冬至对夏至，祭天对祭祖", 9.5, LG)
    s.rc(110, 120, 220, 90, BR, 1.1)
    s.t(220, 148, "正月日至（冬至）", 9, LG)
    s.t(220, 176, "有事于上帝 · 是", 9.5, OCH)
    s.rc(430, 120, 220, 90, LG, 1.0, "5,4")
    s.t(540, 148, "七月日至（夏至）", 9, LG)
    s.t(540, 176, "有事于祖 · 非", 9.5, LG)
    s.arr(336, 165, 424, 165, BR, 0.9)
    s.t(380, 150, "对月", 8.5, BR)
    s.t(540, 226, "七月而禘，献子为之", 9, BR)
    s.t(380, 268, "鲁之宗庙大祭，用夏时孟月，即周六月", 10, INK)
    s.t(380, 296, "失礼不在心，在节", 10, OCH)
    s.t(380, 340, "好心失礼：太想尊祖，反失其节", 10.5, BR)
    s.save("lj2094a-meng-xian")

def a2095():
    s = S()
    s.t(380, 42, "礼不是被废，是没人再走", 15, INK)
    s.t(380, 64, "夫人之不命于天子，自鲁昭公始", 9.5, LG)
    s.rc(150, 150, 130, 90, BR, 1.0)
    s.t(215, 180, "鲁", 11, INK)
    s.t(215, 204, "姬姓", 8.5, LG)
    s.rc(450, 150, 130, 90, LG, 1.0)
    s.t(515, 180, "吴", 11, INK)
    s.t(515, 204, "亦姬姓", 8.5, LG)
    s.ln(290, 195, 440, 195, LG, 1.0, "4,4")
    s.xm(365, 195, 9, OCH, 1.4)
    s.t(365, 168, "同姓百世不通婚", 8.5, OCH)
    s.t(380, 268, "昭公取于吴，讳称「吴孟子」", 9.5, LG)
    s.t(380, 292, "不告于天子，天子亦不命", 9.5, LG)
    s.t(380, 336, "自此后娶者遂不告，命遂废", 10, BR)
    s.t(380, 368, "礼的崩，常从没人再走那一步开始", 10.5, BR)
    s.save("lj2095a-fu-ren-bu-ming")

for f in (a2086, a2087, a2088, a2089, a2090, a2091, a2092, a2093, a2094, a2095):
    f()
print("ok")
