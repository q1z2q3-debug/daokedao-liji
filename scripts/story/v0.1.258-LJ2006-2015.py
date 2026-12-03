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

def a2006():
    s = S()
    s.t(380, 44, "一道帷，两种时候", 15, INK)
    s.t(380, 66, "哭时卷起，哭罢放下", 9.5, LG)
    # 左：哭时不帷
    s.ln(120, 130, 120, 300, INK, 1.1)
    s.ln(320, 130, 320, 300, INK, 1.1)
    s.ln(120, 130, 320, 130, INK, 1.1)
    s.p("M120,142 Q220,168 320,142", OCH, 1.2)
    s.t(220, 190, "帷·褰举", 9, OCH)
    s.rc(160, 210, 120, 60, BR, 1.0)
    s.t(220, 246, "殡", 9, BR)
    s.t(220, 320, "孝子见殡", 9, LG)
    # 右：哭竟施下
    s.ln(440, 130, 440, 300, INK, 1.1)
    s.ln(640, 130, 640, 300, INK, 1.1)
    s.ln(440, 130, 640, 130, INK, 1.1)
    s.p("M440,130 L440,296 M640,130 L640,296", LG, 1.1)
    s.ln(440, 296, 640, 296, LG, 1.1)
    s.t(540, 178, "帷·施下", 9, LG)
    s.rc(480, 220, 120, 60, BR, 1.0, "4,3")
    s.t(540, 256, "殡", 9, LG)
    s.t(540, 320, "鬼神尚幽暗", 9, LG)
    s.t(380, 356, "开是让活人见一次，合是让死者安一处", 9, LG)
    s.t(380, 378, "一开一合，各得其所", 11, BR)
    s.save("lj2006a-bu-wei")

def a2007():
    s = S()
    s.t(380, 44, "设施跟着事走", 15, INK)
    s.t(380, 66, "帷是给柩设的，不是给堂设的", 9.5, LG)
    s.ln(100, 290, 660, 290, INK, 1.1)
    s.t(690, 286, "堂", 9, LG)
    s.rc(220, 200, 140, 90, BR, 1.0)
    s.t(290, 250, "柩", 10, BR)
    s.p("M200,190 L200,300 M380,190 L380,300", LG, 1.1)
    s.p("M200,190 Q290,166 380,190", BR, 1.2)
    s.t(290, 172, "帷·盖其上", 8.5, OCH)
    s.t(290, 322, "有柩：设帷", 9, LG)
    # 右：无柩
    s.rc(520, 240, 100, 50, LG, 0.9, "4,3")
    s.t(570, 268, "空堂", 8.5, LG)
    s.t(570, 322, "无柩：不帷", 9, LG)
    s.arr(400, 250, 470, 250, BR, 0.8)
    s.t(380, 356, "柩在则帷，柩去则彻：礼的设施随事，不随房子", 9, LG)
    s.t(380, 378, "还对着那件事吗", 11, BR)
    s.save("lj2007a-wu-jiu")

def a2008():
    s = S()
    s.t(380, 44, "让位，也要周到", 15, INK)
    s.t(380, 66, "拜在宾位，踊在门右，先出门待", 9.5, LG)
    # 车（柩已载）
    s.rc(280, 170, 150, 60, INK, 1.0)
    s.t(355, 206, "柩车·已载", 9, BR)
    s.cir(310, 258, 14, INK, 0.9); s.cir(400, 258, 14, INK, 0.9)
    # 君在车东
    s.pt(470, 176, 3.5, BR); s.ln(470, 180, 470, 220, BR, 1.0)
    s.t(496, 180, "君", 9, BR)
    # 主人在车西，东面拜
    s.pt(220, 196, 3.5, INK); s.ln(220, 200, 220, 240, INK, 1.0)
    s.arr(224, 204, 270, 204, LG, 0.8)
    s.t(196, 230, "主人", 9, INK)
    # 门右
    s.ln(120, 130, 120, 300, LG, 1.0, "5,4")
    s.t(104, 216, "庙门", 8.5, LG, "end")
    s.pt(150, 250, 3, OCH)
    s.t(150, 272, "门右·北面踊", 8.5, OCH)
    s.arr(160, 246, 208, 240, OCH, 0.8)
    # 出待
    s.arr(200, 310, 140, 340, LG, 0.9)
    s.t(170, 360, "出待", 9, LG)
    s.t(380, 330, "君命反，乃设奠告柩", 9.5, LG)
    s.t(380, 378, "退让与周到，是一件事", 11, BR)
    s.save("lj2008a-chu-dai")

def a2009():
    s = S()
    s.t(380, 44, "错常在一处细节上", 15, INK)
    s.t(380, 66, "曾子只讥「袭妇服」一句", 9.5, LG)
    # 五称
    for i in range(5):
        y = 300 - i * 34
        s.rc(230, y, 170, 26, BR, 1.0)
        s.t(315, y + 17, ("茧衣+税衣+纁袡", "素端", "皮弁", "爵弁", "玄冕")[i], 8.5, INK)
    # 朱红线标在第一称
    s.ln(414, 288, 430, 288, OCH, 2.0)
    s.t(452, 292, "纁袡·妇服", 9, OCH, "start")
    s.arr(430, 288, 416, 288, BR, 0.0)
    s.t(315, 320, "五称", 9, LG)
    s.t(380, 356, "首称以亵衣表以税衣，合为一称，本无不可；问题只在绛色裳缘", 8.5, LG)
    s.t(380, 378, "对了一半，仍算失", 11, BR)
    s.save("lj2009a-fu-fu")

def a2010():
    s = S()
    s.t(380, 44, "界限落在「此地属谁」", 15, INK)
    s.t(380, 66, "公馆则复，私馆则不复", 9.5, LG)
    # 公馆
    s.rc(120, 180, 150, 120, BR, 1.0)
    s.p("M110,180 L195,140 L280,180", BR, 1.2)
    s.t(195, 320, "公馆·公宫与离宫别馆", 8.5, LG)
    s.ln(195, 110, 195, 150, INK, 1.2)
    s.p("M180,110 L210,110 L210,132 L180,132 Z", OCH, 1.0)
    s.t(195, 100, "复·招魂", 9, OCH)
    # 私馆
    s.rc(460, 180, 150, 120, BR, 1.0, "5,4")
    s.p("M450,180 L535,140 L620,180", BR, 1.2)
    s.t(535, 320, "私馆·卿大夫以下", 8.5, LG)
    s.ln(520, 106, 550, 136, OCH, 1.3); s.ln(550, 106, 520, 136, OCH, 1.3)
    s.t(535, 100, "不复", 9, OCH)
    s.t(380, 356, "同为为君出使而死：死于公地则招魂，死于私地则不招", 9, LG)
    s.t(380, 378, "身属君事，地属他人", 11, BR)
    s.save("lj2010a-gong-guan")

def a2011():
    s = S()
    s.t(380, 44, "数与序", 15, INK)
    s.t(380, 66, "七·五·三，主·妇·宾", 9.5, LG)
    n = 7
    for i in range(n):
        x = 120 + i * 62
        y = 270
        s.pt(x, y, 3, INK)
        s.ln(x, y + 4, x, y + 22, INK, 0.9)
    s.t(104, 274, "公七踊", 9, BR, "end")
    for i in range(5):
        x = 120 + i * 62
        s.pt(x, 200, 2.6, LG)
    s.t(104, 204, "大夫五踊", 9, LG, "end")
    for i in range(3):
        x = 120 + i * 62
        s.pt(x, 150, 2.4, LG)
    s.t(104, 154, "士三踊", 9, LG, "end")
    s.ln(560, 120, 560, 320, LINE, 0.8, "5,4")
    s.t(610, 160, "主人", 9, INK); s.t(610, 200, "妇人", 9, OCH); s.t(610, 240, "宾", 9, LG)
    s.arr(586, 200, 630, 200, OCH, 0.7)
    s.t(610, 300, "踊必拾", 9, LG)
    s.t(380, 348, "次数依殡期定，次序依宾主定：哭声里也有位置", 9, LG)
    s.t(380, 378, "数有等，次有序", 11, BR)
    s.save("lj2011a-ju-jian")

def a2012():
    s = S()
    s.t(380, 44, "谁贴身，就显谁的分量", 15, INK)
    s.t(380, 66, "九称：上服在内，褒衣最外", 9.5, LG)
    labs = ("卷衣", "玄端", "朝服", "素积", "纁裳", "爵弁", "爵弁", "玄冕", "褒衣")
    for i, lab in enumerate(labs):
        y = 300 - i * 19
        s.rc(200, y, 220, 15, BR if i not in (0, 8) else OCH, 0.9)
        s.t(310, y + 11, lab, 8, INK)
    s.t(450, 322, "← 上服·亲身", 8.5, OCH, "start")
    s.t(450, 148, "← 褒衣·最外", 8.5, OCH, "start")
    # 二带
    s.ln(150, 200, 150, 260, INK, 1.1)
    s.t(150, 276, "朱绿小带", 8, BR)
    s.ln(120, 300, 120, 340, LG, 1.1)
    s.ln(108, 322, 132, 322, OCH, 1.0)
    s.t(120, 360, "大带·重", 8, OCH)
    s.t(380, 380, "虽变，必备二带：小带束衣，大带象生", 8.5, LG)
    s.save("lj2012a-jiu-cheng")

def a2013():
    s = S()
    s.t(380, 44, "缠与绞，一字之别", 15, INK)
    s.t(380, 66, "一股周缠为环绖，两股相交为绞", 9.5, LG)
    # 环绖：盘绕
    for i, r in enumerate((46, 34, 22)):
        s.cir(220, 210, r, BR, 1.0)
    s.t(220, 290, "环绖·一股周缠", 9.5, BR)
    s.t(220, 312, "公·大夫·士一也", 9, LG)
    # 绞：两股交叉
    s.ln(470, 170, 610, 250, INK, 1.2)
    s.ln(610, 170, 470, 250, INK, 1.2)
    s.ln(470, 210, 610, 210, LG, 0.9, "4,3")
    s.t(540, 290, "绞·两股相交", 9.5, LG)
    s.t(540, 312, "非环绖", 9, LG)
    s.t(380, 356, "前者贵贱同一；首服则士素委貌、大夫以上素爵弁，有别", 9, LG)
    s.t(380, 378, "分别落在哪一个字上", 11, BR)
    s.save("lj2013a-huan-jing")

def a2014():
    s = S()
    s.t(380, 44, "重铺一次，示谁在场", 15, INK)
    s.t(380, 66, "主人铺而彻之，商祝更铺乃敛", 9.5, LG)
    # 三步
    for i, (x, lab, dash) in enumerate(((140, "主人先铺", None), (380, "闻君至·彻", "5,4"), (620, "商祝更铺", None))):
        s.rc(x - 70, 190, 140, 40, BR, 1.0, dash)
        s.t(x, 216, lab, 9, INK if dash is None else LG)
        s.ln(x - 60, 240, x + 60, 240, LG, 0.9, "4,3")
    s.arr(216, 210, 300, 210, BR, 0.8)
    s.arr(456, 210, 540, 210, BR, 0.8)
    s.pt(620, 150, 3.5, OCH)
    s.t(620, 140, "君升堂", 9, OCH)
    s.t(380, 300, "撤旧铺新，把这件事的「开始」交给君", 9.5, LG)
    s.t(380, 322, "既荣君之来，也示事由君", 9, LG)
    s.t(380, 358, "礼有时用一次重复，来表示谁在场", 9, LG)
    s.t(380, 380, "该由谁起头", 11, BR)
    s.save("lj2014a-gong-shi")

def a2015():
    s = S()
    s.t(380, 44, "对了一半，仍算失", 15, INK)
    s.t(380, 66, "数对了，尺寸短了", 9.5, LG)
    # 三玄二纁
    for i in range(3):
        s.rc(150 + i * 46, 150, 38, 90, INK, 1.0)
    for i in range(2):
        s.rc(300 + i * 46, 150, 38, 90, OCH, 1.0)
    s.t(200, 262, "玄三", 9, INK); s.t(320, 262, "纁二", 9, OCH)
    s.t(380, 132, "其数不差", 9, LG)
    # 尺寸：短
    s.ln(150, 296, 470, 296, LINE, 0.9, "4,4")
    s.t(380, 288, "应为丈八尺", 8.5, LG)
    s.ln(150, 340, 300, 340, BR, 1.4)
    s.t(380, 344, "实只广尺·长终幅", 9, OCH)
    s.t(380, 356, "玄纁三二照旧，长短却短了一截，礼就漏在尺寸上", 9, LG)
    s.t(380, 380, "我以为对的那一半，另一半呢", 11, BR)
    s.save("lj2015a-zeng-shi")

for f in (a2006, a2007, a2008, a2009, a2010, a2011, a2012, a2013, a2014, a2015):
    f()
print("ok")
