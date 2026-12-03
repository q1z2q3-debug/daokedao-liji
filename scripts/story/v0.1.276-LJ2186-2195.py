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
    def p(self, d, c=BR, w=1.2, fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (d, fill, c, w))
    def pt(self, x, y, r=2.5, c=BR):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c))
    dot = pt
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
    s.t(380, 40, t1, 15, INK)
    s.t(380, 62, t2, 9.5, LG)

def a2186():
    s = S(); head(s, "棺盖合上以后，礼还在写", "里棺：朱四方、绿四角；钉分金银牙与牛骨")
    s.rc(250, 96, 260, 130, INK, 1.3)
    s.t(380, 90, "棺（内壁展开）", 8, LG)
    s.t(380, 152, "四方皆朱缯", 11, OCH)
    s.t(380, 176, "四角皆绿缯", 11, INK)
    s.t(258, 116, "朱", 8.5, OCH, "start"); s.t(258, 210, "朱", 8.5, OCH, "start")
    for x, y in ((252, 98), (508, 98), (252, 224), (508, 224)):
        s.pt(x, y, 3.2, BR)
    s.ln(70, 250, 690, 250, LINE, 1.0, "5,4")
    s.t(150, 276, "君：朱四方 · 绿四角", 9, INK, "start")
    s.t(150, 300, "杂金鐕：金钉与象牙钉杂用", 8, BR, "start")
    s.t(150, 326, "大夫：四面玄 · 四角绿 · 牛骨鐕", 8, LG, "start")
    s.t(150, 352, "士：不绿，悉用玄（钉从大夫）", 8, LG, "start")
    s.t(560, 290, "鐕", 12, BR); s.t(560, 312, "所以琢著里", 8, LG)
    s.save("lj2186a-li-guan")

def a2187():
    s = S(); head(s, "一个燕尾，咬住棺盖", "衽为小要；君三衽三束，大夫士二衽二束")
    s.rc(150, 100, 460, 56, INK, 1.2)
    s.t(170, 134, "棺盖", 8.5, LG, "start")
    s.rc(150, 176, 460, 56, INK, 1.2)
    s.t(170, 210, "棺身", 8.5, LG, "start")
    for i in range(3):
        x = 250 + i * 130
        s.p("M%d,156 l14,20 l-7,0 l-7,-20 z" % x, BR, 1.1)
        s.rc(x - 12, 160, 24, 32, BR, 1.0)
    s.t(380, 258, "衽（小要）：燕尾嵌进合缝，再以牛皮一束", 8.5, LG)
    s.ln(70, 276, 690, 276, LINE, 1.0, "5,4")
    s.t(200, 302, "君", 9, INK); s.t(200, 326, "漆 + 三衽三束", 8, BR)
    s.t(380, 302, "大夫", 9, INK); s.t(380, 326, "漆 + 二衽二束", 8, LG)
    s.t(560, 302, "士", 9, INK); s.t(560, 326, "不漆 + 二衽二束", 8, LG)
    s.t(380, 362, "该省的省，不该省的守住", 10, INK)
    s.save("lj2187a-gai-qi-ren-shu")

def a2188():
    s = S(); head(s, "同一个字，两处意思", "绿读为角：君大夫实发爪于棺角，士盛而埋之")
    s.rc(210, 96, 180, 120, INK, 1.2)
    s.t(300, 90, "棺", 8, LG)
    for x, y in ((216, 102), (382, 102), (216, 208), (382, 208)):
        s.pt(x, y, 3, BR)
        s.rc(x - 9, y - 9, 18, 18, BR, 0.9)
    s.t(300, 160, "四隅：角", 9, INK)
    s.arr(400, 150, 470, 150, BR, 1.0)
    s.rc(480, 118, 130, 64, LG, 1.0)
    s.t(545, 144, "小囊", 9.5, INK); s.t(545, 166, "鬊 · 爪", 8, BR)
    s.ln(70, 240, 690, 240, LINE, 1.0, "5,4")
    s.t(180, 266, "君、大夫", 9, INK); s.t(180, 292, "实于棺角", 8.5, BR)
    s.t(500, 266, "士", 9, INK); s.t(500, 292, "盛而埋之", 8.5, LG)
    s.t(380, 330, "注：绿当为角，声之误也", 8.5, LG)
    s.t(380, 364, "一个字读错了，整句就通了", 10, INK)
    s.save("lj2188a-shun-zhua")

def a2189():
    s = S(); head(s, "涂到离棺几寸", "君尽涂如屋、大夫涂不暨棺、士涂上帷之")
    s.rc(90, 96, 180, 210, LG, 1.0)
    s.t(180, 118, "君", 9.5, INK)
    s.rc(130, 140, 100, 40, INK, 1.1); s.t(180, 165, "棺", 8.5, LG)
    s.p("M118,136 L242,136 L242,186 L118,186 z", LG, 1.0)
    s.t(180, 210, "輴 · 四面欑", 8, BR)
    s.t(180, 232, "上覆如屋 · 尽涂", 8, BR)
    s.rc(300, 96, 170, 210, LG, 1.0)
    s.t(385, 118, "大夫", 9.5, INK)
    s.rc(320, 150, 90, 40, INK, 1.1); s.t(365, 174, "棺", 8.5, LG)
    s.ln(410, 146, 410, 194, LG, 1.0)
    s.t(385, 214, "帱 · 三面倚西序", 8, LG)
    s.t(385, 236, "涂不暨于棺", 8, BR)
    s.rc(500, 96, 170, 210, LG, 1.0)
    s.t(585, 118, "士", 9.5, INK)
    s.rc(550, 150, 70, 36, INK, 1.1); s.t(585, 172, "棺", 8, LG)
    s.ln(542, 186, 628, 186, BR, 1.2)
    s.t(585, 210, "见衽 · 木覆上涂之", 8, LG)
    s.t(585, 232, "帷之", 8, BR)
    s.t(380, 340, "差别不在材料，在涂泥停在离棺几寸", 9.5, INK)
    s.save("lj2189a-bin-chuan-cuan")

def a2190():
    s = S(); head(s, "替一具尸身防虫", "熬谷：君四种八筐，大夫三种六筐，士二种四筐")
    s.rc(250, 118, 120, 80, INK, 1.2); s.t(310, 152, "棺", 10, INK); s.t(310, 176, "将涂", 8, LG)
    for i, (n, lab) in enumerate(((8, "君"), (6, "大夫"), (4, "士"))):
        x0 = 90 + i * 200
        for k in range(min(n, 8)):
            cx = x0 + (k % 4) * 32
            cy = 250 + (k // 4) * 22
            s.rc(cx, cy, 24, 16, LG if i else BR, 0.9)
        s.t(x0 + 50, 300, "%s %d 筐" % (lab, n), 8.5, INK)
    s.t(310, 96, "熬：火熬其谷使香", 8.5, LG)
    s.arr(310, 118, 310, 104, BR, 1.0)
    s.ln(70, 316, 690, 316, LINE, 1.0, "5,4")
    s.t(380, 342, "感蚍蜉，使不至棺也", 9, BR)
    s.t(380, 372, "礼在这里很朴素：它替一具尸身防虫", 10, INK)
    s.save("lj2190a-ao-gu")

def a2191():
    s = S(); head(s, "不愿旁人嫌恶自己的亲人", "饰棺：帷荒池振容褚纽齐翣戴披")
    s.rc(190, 96, 380, 150, INK, 1.3)
    s.t(380, 90, "柳车（象宫室）", 8, LG)
    s.ln(200, 130, 560, 130, BR, 1.2)
    s.t(380, 118, "荒（上覆）· 黼荒 · 火黼三列", 8, INK)
    s.ln(190, 162, 190, 236, LG, 1.0); s.ln(570, 162, 570, 236, LG, 1.0)
    s.t(150, 200, "帷", 9, INK); s.t(610, 200, "帷", 9, INK)
    s.t(380, 176, "素锦褚（白锦为屋，覆棺）", 8, BR)
    for x in (240, 330, 430, 520):
        s.ln(x, 162, x, 190, LG, 0.9)
    s.t(380, 210, "三池：竹笼衣青布，象承霤", 8, LG)
    s.t(380, 232, "振容：画雉之幡，车行则动", 8, LG)
    s.ln(70, 258, 690, 258, LINE, 1.0, "5,4")
    for i, lab in enumerate(("黼翣", "黻翣", "画翣")):
        x = 250 + i * 100
        s.p("M%d,282 l30,-20 l0,44 l-30,-20 z" % x, BR if i == 0 else LG, 1.0)
        s.t(x + 15, 302, lab, 7.5, INK)
    s.t(560, 290, "六翣皆戴圭", 8, BR)
    s.t(380, 344, "以华道路及圹中", 9, LG)
    s.t(380, 372, "不是摆阔，是不愿旁人嫌恶自己的亲人", 10, INK)
    s.save("lj2191a-shi-guan")

def a2192():
    s = S(); head(s, "一根绳的三个名字", "在棺曰綍，行道曰引，至圹将窆又曰綍")
    s.rc(90, 110, 150, 60, INK, 1.1); s.t(165, 145, "棺", 9.5, INK)
    s.ln(240, 140, 330, 140, BR, 1.2)
    s.t(285, 132, "綍", 8, BR)
    s.rc(330, 100, 20, 80, LG, 1.0)  # 碑
    s.t(340, 92, "碑", 8, BR)
    s.pt(340, 140, 6, BR)
    s.ln(348, 140, 420, 140, BR, 1.2)
    s.t(400, 132, "鹿卢", 7.5, LG)
    s.arr(430, 140, 480, 140, LG, 1.0)
    s.t(530, 132, "人背碑负引", 8.5, LG)
    s.p("M600,110 l0,60", LG, 1.2)
    s.t(600, 96, "背碑而立", 8, LG)
    s.ln(70, 200, 690, 200, LINE, 1.0, "5,4")
    s.t(180, 226, "君", 9, INK); s.t(180, 250, "四綍二碑 · 羽葆", 8, BR)
    s.t(380, 226, "大夫", 9, INK); s.t(380, 250, "二綍二碑 · 茅", 8, LG)
    s.t(570, 226, "士", 9, INK); s.t(570, 250, "二綍无碑 · 功布", 8, LG)
    s.t(380, 292, "注改三字：輴当为辁，国当作团", 8.5, LG)
    s.t(380, 340, "同一根绳，随地点改名", 9.5, INK)
    s.t(380, 372, "礼的命名跟着动作走", 9, BR)
    s.save("lj2192a-zang-che-fu-bei")

def a2193():
    s = S(); head(s, "这一下最重，谁在数拍", "君封以衡 · 以鼓封 · 毋哗")
    s.rc(120, 100, 160, 56, LG, 1.1); s.t(200, 134, "棺", 9, INK)
    s.ln(280, 128, 430, 128, BR, 1.2); s.t(355, 120, "綍", 8, BR)
    s.ln(300, 128, 300, 160, LG, 1.0)
    s.t(300, 174, "衡（横木贯缄）", 7.5, LG)
    s.rc(430, 104, 18, 56, LG, 1.0); s.t(439, 96, "碑", 7.5, BR)
    s.pt(439, 132, 5, BR)
    s.arr(455, 132, 510, 132, LG, 1.0)
    s.t(560, 124, "负引渐下", 8.5, LG)
    s.ln(70, 190, 690, 190, LINE, 1.0, "5,4")
    s.t(200, 216, "君", 9, INK); s.t(200, 240, "以衡 · 击鼓为节", 8, BR)
    s.t(430, 216, "大夫", 9, INK); s.t(430, 240, "以缄 · 命毋哭", 8, LG)
    s.t(620, 216, "士", 9, INK); s.t(620, 240, "以缄 · 哭者相止", 8, LG)
    for i, lab in enumerate(("鼓", "毋哭", "相止")):
        x = 220 + i * 130
        s.rc(x, 268, 100, 34, BR if i == 0 else LG, 1.0)
        s.t(x + 50, 290, lab, 8.5, INK)
    s.t(380, 334, "这么大的一场，要静", 9, LG)
    s.t(380, 368, "靠的不是力气，是节拍", 10, INK)
    s.save("lj2193a-feng-bian")

def a2194():
    s = S(); head(s, "包住棺的那一层", "君松椁，大夫柏椁，士杂木椁")
    for i, (lab, sub, c) in enumerate((("松", "黄肠松心", BR), ("柏", "下天子一等", LG), ("杂木", "不得同君", LG))):
        x = 130 + i * 200
        s.rc(x, 110, 150, 100, c, 1.2 if i == 0 else 1.0)
        s.rc(x + 30, 140, 90, 50, LG, 1.0)
        s.t(x + 75, 172, "棺", 7.5, LG)
        s.t(x + 75, 130, lab, 10, INK)
        s.t(x + 75, 232, sub, 7.5, LG)
    s.t(380, 268, "注：尊者用大材，卑者用小材", 8.5, BR)
    s.ln(70, 290, 690, 290, LINE, 1.0, "5,4")
    s.t(380, 316, "天子柏椁以端长六尺 · 庶人椁五寸", 8, LG)
    s.t(380, 348, "六等之差，郑玄说：未闻其差所定", 8.5, LG)
    s.t(380, 378, "注家有不知道的时候，也照实写", 10, INK)
    s.save("lj2194a-guo-mu")

def a2195():
    s = S(); head(s, "用能装下什么，说有多大", "君容柷 · 大夫容壶 · 士容甒")
    s.rc(280, 100, 200, 150, INK, 1.2)
    s.rc(300, 120, 160, 110, LG, 1.0)
    s.t(380, 152, "棺", 8, LG)
    s.t(380, 220, "椁", 8, LG)
    for i, (lab, name, h) in enumerate((("君", "柷（如漆筒）", 40), ("大夫", "壶（漏水器）", 34), ("士", "甒（盛酒器）", 26))):
        x = 120 + i * 200
        s.rc(x, 276, 60, h, BR, 1.0)
        s.t(x + 30, 268, lab, 8.5, INK)
        s.t(x + 30, 288 + h, name, 7.5, LG)
        s.arr(x + 30, 274, x + 30, 258, LG, 0.9)
    s.ln(70, 336, 690, 336, LINE, 1.0, "5,4")
    s.t(380, 360, "间可以藏物，因以为节", 8.5, BR)
    s.t(380, 386, "空的地方，礼拿它当尺子", 10, INK)
    s.save("lj2195a-guan-guo-jian")

for f in (a2186, a2187, a2188, a2189, a2190, a2191, a2192, a2193, a2194, a2195):
    f()
print("story done")
