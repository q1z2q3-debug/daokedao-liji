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

def a1996():
    s = S()
    s.t(380, 44, "只载脯醢", 15, INK)
    s.t(380, 66, "一句「死者不食粮」，砍掉半车", 9.5, LG)
    s.rc(200, 150, 150, 70, INK, 1.0)
    s.cir(236, 238, 16, INK, 0.9); s.cir(314, 238, 16, INK, 0.9)
    s.t(275, 278, "遣车", 9, LG)
    # 米袋 + 叉
    s.p("M390,146 Q416,140 424,166 Q432,194 404,198 Q378,200 380,174 Q382,154 390,146", BR, 1.1)
    s.t(404, 168, "粻", 8, BR)
    s.ln(386, 158, 418, 188, OCH, 1.3); s.ln(418, 158, 386, 188, OCH, 1.3)
    s.t(404, 216, "米粮·非礼", 8.5, OCH)
    # 丧奠二器
    s.cir(560, 186, 22, BR, 1.0)
    s.t(560, 232, "脯", 9, BR)
    s.cir(640, 186, 22, BR, 1.0)
    s.t(640, 232, "醢", 9, BR)
    s.t(600, 268, "丧奠·脯醢而已", 9, LG)
    s.arr(300, 268, 520, 268, LG, 0.8)
    s.t(410, 258, "只留这两样", 8.5, LG)
    s.t(380, 342, "厚不等于合礼：对方受用不到的，装上车也是失", 9, LG)
    s.t(380, 372, "礼在这里不是添，是减", 11, BR)
    s.save("lj1996a-zai-zhang")

def a1997():
    s = S()
    s.t(380, 44, "一个称谓，一道界", 15, INK)
    s.t(380, 66, "虞以前称哀，卒哭以后称孝", 9.5, LG)
    s.ln(90, 210, 670, 210, BR, 1.2)
    for x, lab in ((210, "虞"), (480, "卒哭")):
        s.ln(x, 196, x, 224, OCH, 1.2)
        s.t(x, 186, lab, 9.5, OCH)
    s.t(150, 240, "凶祭", 9, LG); s.t(620, 240, "吉祭", 9, LG)
    s.t(150, 160, "哀子·哀孙", 11, BR)
    s.t(620, 160, "孝子·孝孙", 11, BR)
    s.t(330, 132, "痛慕未申", 8.5, LG)
    s.t(560, 132, "哀已能申", 8.5, LG)
    s.pt(300, 210, 3.5, LG)
    s.t(380, 342, "称谓不是客套，是阶段：先承认做不到，再承认做到了", 9, LG)
    s.t(380, 372, "各以其义称", 11, BR)
    s.save("lj1997a-xiao-ai")

def a1998():
    s = S()
    s.t(380, 44, "这一处，礼偏偏不分等", 15, INK)
    s.t(380, 66, "衣与车，天子至士同一", 9.5, LG)
    for i, x in enumerate((180, 380, 580)):
        s.pt(x, 176, 4, INK)
        s.ln(x, 182, x, 232, INK, 1.0)
        s.rc(x - 44, 232, 88, 60, BR, 1.0)
        s.cir(x - 24, 310, 14, INK, 0.9); s.cir(x + 24, 310, 14, INK, 0.9)
        s.t(x, 356, ("天子", "诸侯", "士")[i], 9.5, LG)
    s.ln(120, 160, 640, 160, LINE, 0.9, "6,4")
    s.t(380, 148, "衣衰同制　恶车同制", 9.5, BR)
    s.t(380, 386, "哀，没法按爵位分", 11, BR)
    s.save("lj1998a-wu-deng")

def a1999():
    s = S()
    s.t(380, 44, "先有卷，才谈得上饰", 15, INK)
    s.t(380, 66, "不蕤是质，而后蕤是序", 9.5, LG)
    # 左：无蕤二冠
    for i, x in enumerate((130, 300)):
        s.p("M%d,180 Q%d,150 %d,180" % (x, x + 70, x + 140), INK, 1.1)
        s.ln(x, 180, x + 140, 180, BR, 1.3)
        s.t(x + 70, 206, ("大白冠", "缁布冠")[i], 9, BR)
        s.t(x + 70, 224, "不蕤", 8.5, LG)
    s.t(215, 258, "质·无饰", 9, LG)
    s.ln(380, 140, 380, 300, LINE, 0.8, "6,5")
    # 右：玄缟 先卷后蕤
    for i, x in enumerate((440, 610)):
        s.p("M%d,180 Q%d,150 %d,180" % (x, x + 70, x + 140), INK, 1.1)
        s.ln(x, 180, x + 140, 180, BR, 1.3)
        s.ln(x + 4, 182, x + 4, 224, OCH, 1.0)
        s.ln(x + 136, 182, x + 136, 224, OCH, 1.0)
        s.t(x + 70, 206, ("玄冠", "缟冠")[i], 9, BR)
        s.t(x + 70, 244, "卷安而蕤垂", 8.5, OCH)
    s.t(525, 288, "先别卷，后加蕤", 9, LG)
    s.t(380, 356, "大白、缁布冠无饰；玄、缟先安冠卷而后加蕤；诸侯缁布冠则蕤", 9, LG)
    s.t(380, 378, "顺序错了，饰就悬空", 11, BR)
    s.save("lj1999a-bu-rui")

def a2000():
    s = S()
    s.t(380, 44, "对君盛，对己从", 15, INK)
    s.t(380, 66, "同一人两套服，中间一条界", 9.5, LG)
    s.t(200, 108, "大夫", 10, BR); s.t(560, 108, "士", 10, BR)
    # 大夫：公=冕，己=弁
    s.rc(130, 130, 140, 60, BR, 1.0); s.t(200, 166, "祭于公·冕", 9, INK)
    s.rc(130, 220, 140, 60, BR, 1.0, "5,4"); s.t(200, 256, "祭于己·弁", 9, LG)
    s.arr(200, 194, 200, 214, BR, 0.8)
    # 士：公=弁，己=冠
    s.rc(490, 130, 140, 60, BR, 1.0); s.t(560, 166, "祭于公·弁", 9, INK)
    s.rc(490, 220, 140, 60, BR, 1.0, "5,4"); s.t(560, 256, "祭于己·冠", 9, LG)
    s.arr(560, 194, 560, 214, BR, 0.8)
    # 亲迎用弁 → 自祭可用
    s.rc(690, 176, 46, 60, OCH, 0.9, "4,3")
    s.t(713, 200, "亲", 8, OCH); s.t(713, 214, "迎", 8, OCH)
    s.arr(686, 218, 636, 252, OCH, 0.9)
    s.t(660, 268, "既用弁", 8.5, OCH)
    s.t(380, 320, "助祭为尊故盛，自祭为卑故降；末句「缘类」留一活口", 9, LG)
    s.t(380, 372, "盛是给人的，从是给事的", 11, BR)
    s.save("lj2000a-gong-ji")

def a2001():
    s = S()
    s.t(380, 44, "一件取气，一件取质", 15, INK)
    s.t(380, 66, "柏香桐洁；桑质削光", 9.5, LG)
    # 臼杵
    s.p("M110,190 Q110,250 110,262 Q160,278 210,262 Q210,250 210,190", BR, 1.2)
    s.t(160, 292, "臼·柏", 9, BR)
    s.ln(178, 150, 196, 258, INK, 1.4)
    s.t(206, 146, "杵·桐", 9, BR)
    s.t(160, 120, "捣郁鬯", 9, LG)
    s.ln(270, 130, 270, 300, LINE, 0.8, "6,5")
    # 枇
    s.ln(330, 170, 420, 246, INK, 1.3)
    s.p("M414,240 Q444,252 440,270 Q420,262 414,240", BR, 1.1)
    s.t(375, 300, "枇·桑三尺", 9, BR)
    # 毕
    s.ln(540, 170, 540, 240, INK, 1.2)
    for k in (-1, 0, 1):
        s.ln(540, 240, 540 + k * 26, 276, INK, 1.0)
    s.ln(524, 276, 556, 276, BR, 1.2)
    s.t(540, 300, "毕·桑三尺·刊柄与末", 9, BR)
    s.t(380, 340, "柏取香、桐取洁，于神为宜；桑取丧质，柄末皆削", 9, LG)
    s.t(380, 372, "吉祭则枇用棘", 11, BR)
    s.save("lj2001a-sang-qi")

def a2002():
    s = S()
    s.t(380, 44, "分别有时靠不做", 15, INK)
    s.t(380, 66, "这条带不缝，只熨", 9.5, LG)
    # 带：两条长条
    for i, (y, n, lab) in enumerate(((150, 5, "诸侯·大夫　五采"), (270, 2, "士　二采"))):
        s.rc(140, y, 380, 54, BR, 1.0)
        for k in range(n):
            s.cir(180 + k * 34, y + 27, 7, OCH if n == 5 else BR, 0.9)
        s.t(330, y + 27, lab, 9, LG, "start")
        # 不缝：虚线段
        s.ln(140, y + 62, 520, y + 62, LINE, 0.8, "3,4")
        s.t(330, y + 78, "不加箴功", 8.5, LG)
    s.t(380, 340, "袭事成于带；不加针线、饰以采色，皆所以异于生", 9, LG)
    s.t(380, 372, "礼的分别，有时靠不做", 11, BR)
    s.save("lj2002a-wu-cai")

def a2003():
    s = S()
    s.t(380, 44, "见内、见外、椁上", 15, INK)
    s.t(380, 66, "次序一乱，器物就压着死者", 9.5, LG)
    s.rc(120, 130, 340, 180, LG, 1.0, "6,4")
    s.t(290, 122, "椁", 9, LG)
    s.rc(160, 150, 190, 130, BR, 1.0, "5,4")
    s.t(255, 142, "见（棺饰）", 8.5, BR)
    s.rc(200, 170, 100, 80, INK, 1.1)
    s.t(250, 216, "棺", 9, INK)
    # 器在见外椁内
    for x, y, lab in ((372, 160, "瓮"), (404, 210, "甒"), (372, 250, "筲")):
        s.rc(x - 16, y, 32, 36, BR, 1.0)
        s.t(x, y + 16, lab, 8, BR)
    s.t(388, 330, "实见间：见外椁内", 8.5, OCH)
    # 折：椁上承席
    s.ln(120, 118, 460, 118, OCH, 1.4)
    s.t(290, 108, "折·承席（最后加）", 9, OCH)
    s.t(380, 340, "瓮盛酱、甒盛酒、筲盛饭，以桁承之；实毕乃加折", 9, LG)
    s.t(380, 372, "先放什么、后盖什么，都是分寸", 11, BR)
    s.save("lj2003a-jian-jian")

def a2004():
    s = S()
    s.t(380, 44, "暂物退场，守着位置", 15, INK)
    s.t(380, 66, "既虞乃埋，埋于所倚", 9.5, LG)
    s.ln(80, 240, 680, 240, BR, 1.1)
    s.t(700, 236, "地", 8.5, LG)
    s.ln(300, 140, 300, 240, INK, 1.3)
    s.rc(282, 120, 36, 22, BR, 1.0)
    s.t(300, 110, "重", 9, BR)
    s.t(300, 262, "道左·主人位", 8.5, LG)
    s.arr(340, 180, 430, 180, LG, 0.9)
    s.t(440, 172, "既虞", 9, OCH)
    s.cir(500, 180, 22, OCH, 1.0)
    s.t(500, 186, "虞", 9, OCH)
    s.arr(540, 190, 600, 220, LG, 0.9)
    s.t(600, 210, "埋", 9, BR)
    s.rc(582, 240, 36, 46, BR, 1.0, "4,3")
    s.t(600, 302, "仍在此处", 8.5, BR)
    s.t(380, 340, "不到虞不埋，不往他处埋：撤除也守位", 9, LG)
    s.t(380, 372, "从哪儿来，回哪儿去", 11, BR)
    s.save("lj2004a-ji-yu")

def a2005():
    s = S()
    s.t(380, 44, "位有所从，拜无所遗", 15, INK)
    s.t(380, 66, "一截讲所属，一截讲待人", 9.5, LG)
    # 爵位：一顶冠覆盖二人
    s.rc(90, 96, 120, 40, BR, 1.0)
    s.t(150, 122, "夫之爵位", 9, BR)
    s.pt(120, 210, 3.5, INK); s.ln(120, 214, 120, 262, INK, 1.0)
    s.t(100, 212, "妇", 8.5, INK)
    s.arr(150, 140, 124, 196, LG, 0.8)
    s.t(150, 176, "从", 8.5, LG)
    # 三事与遍拜
    s.ln(300, 130, 300, 300, LINE, 0.8, "6,5")
    for i, (x, lab) in enumerate(((380, "小敛"), (490, "大敛"), (600, "启"))):
        s.cir(x, 190, 26, BR, 1.0)
        s.t(x, 194, lab, 9, BR)
        s.t(x, 230, "事毕", 8, LG)
    for x in (380, 490, 600):
        s.arr(x, 246, x, 276, OCH, 0.8)
    s.t(490, 300, "遍拜来者", 10, OCH)
    s.t(380, 340, "妇人不自专，位从夫；三事既竟，宾客皆遍拜，不废来者", 9, LG)
    s.t(380, 372, "有所属，也不空人之礼", 11, BR)
    s.save("lj2005a-bian-bai")

for f in (a1996, a1997, a1998, a1999, a2000, a2001, a2002, a2003, a2004, a2005):
    f()
print("ok")
