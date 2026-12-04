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
    def dot(self, x, y, r=2.4, c=BR):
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

def head(s, t1, t2):
    s.t(380, 40, t1, 15, INK); s.t(380, 62, t2, 9.5, LG)

def a2216():
    s = S(); head(s, "不敢说一定来，只说或者来", "谕其志意；慌惚以与神明交，庶或飨之")
    s.rc(160, 100, 200, 70, LG, 1.0); s.t(260, 128, "孝子", 9, INK); s.t(260, 152, "志意", 8, LG)
    s.arr(370, 135, 470, 135, BR, 1.0); s.t(420, 122, "祝告", 7.5, BR)
    s.rc(480, 100, 180, 70, BR, 1.2); s.t(570, 128, "神明", 9, INK); s.t(570, 152, "庶或来飨", 8, BR)
    s.t(380, 214, "慌惚：似相接，不确定", 8.5, LG)
    s.ln(70, 240, 690, 240, LINE, 1.0, "5,4")
    s.t(380, 268, "庶 或 飨 之", 12, INK)
    s.t(380, 292, "或，犹有也——想见其仿佛来", 8, LG)
    s.t(380, 334, "祭到不能确定的地方", 9, LG)
    s.t(380, 366, "只剩「庶或」两个字撑着", 10, INK)
    s.save("lj2216a-yu-zhi-yi")

def a2217():
    s = S(); head(s, "四个「尽」，一个「不过失」", "尽其悫、信、敬，尽其礼而不过失")
    for i, lab in enumerate(("悫", "信", "敬")):
        x = 130 + i * 120
        s.rc(x, 104, 100, 56, BR, 1.1); s.t(x + 50, 128, "尽" + lab, 9, INK); s.t(x + 50, 148, "内 · 外", 7.5, BR)
    s.rc(500, 104, 100, 56, LG, 1.0); s.t(550, 128, "尽礼", 9, INK); s.t(550, 148, "非可极", 7.5, LG)
    s.arr(550, 164, 550, 196, BR, 1.0)
    s.rc(430, 200, 240, 44, BR, 1.2); s.t(550, 228, "不过失", 9.5, INK)
    s.t(260, 232, "礼包众事，不能「尽」", 8, LG)
    s.ln(70, 268, 690, 268, LINE, 1.0, "5,4")
    s.t(380, 294, "进退必敬，如亲听命", 9, BR)
    s.t(380, 322, "如亲听命，则或使之也", 8.5, LG)
    s.t(380, 356, "这四个「尽」管心，「不过失」管分寸", 9.5, INK)
    s.save("lj2217a-jin-qi-que")

def a2218():
    s = S(); head(s, "五貌可知", "立以诎 · 进以愉 · 荐以欲 · 退如受命 · 彻犹敬齐")
    labs = (("立", "诎", "喜貌"), ("进", "愉", "色和"), ("荐", "欲", "婉顺"), ("退", "受命", "如将"), ("彻", "敬齐", "不绝"))
    for i, (a, b, c) in enumerate(labs):
        x = 76 + i * 136
        s.rc(x, 106, 108, 84, BR if i % 2 == 0 else LG, 1.0)
        s.t(x + 54, 132, a, 10, INK)
        s.t(x + 54, 156, b, 8.5, BR)
        s.t(x + 54, 176, c, 7.5, LG)
        if i < 4: s.arr(x + 110, 148, x + 134, 148, LG, 0.8)
    s.ln(70, 216, 690, 216, LINE, 1.0, "5,4")
    s.t(380, 240, "观其貌而知其心", 9.5, BR)
    s.t(380, 274, "不问你心里有没有，只看五个动作", 9, LG)
    s.t(380, 306, "敬不是板着脸，敬里有喜", 9.5, INK)
    s.t(380, 348, "最后一个动作，还敬不敬", 9, LG)
    s.t(380, 378, "孝子之祭可知也", 10, INK)
    s.save("lj2218a-ke-zhi")

def a2219():
    s = S(); head(s, "反面五病：失之矣", "固 · 疏 · 不爱 · 敖 · 忘本")
    labs = (("立而不诎", "固"), ("进而不愉", "疏"), ("荐而不欲", "不爱"), ("退不如受命", "敖"), ("彻无敬齐之色", "忘本"))
    for i, (a, b) in enumerate(labs):
        y = 96 + i * 38
        s.t(230, y + 20, a, 8.5, INK, "start")
        s.arr(390, y + 14, 470, y + 14, LG, 0.9)
        s.t(520, y + 20, b, 9.5, BR if i < 4 else INK)
    s.ln(70, 292, 690, 292, LINE, 1.0, "5,4")
    s.t(380, 316, "五病一条不错地错下来", 8.5, LG)
    s.t(380, 344, "不是失仪，是忘本", 9.5, BR)
    s.t(380, 376, "如是而祭，失之矣", 10, INK)
    s.save("lj2219a-wu-bing")

def a2220():
    s = S(); head(s, "不失其孺子之心", "深爱 → 和气 → 愉色 → 婉容")
    for i, lab in enumerate(("深爱", "和气", "愉色", "婉容")):
        x = 90 + i * 160
        s.rc(x, 104, 120, 50, BR if i == 0 else LG, 1.2 if i == 0 else 1.0)
        s.t(x + 60, 136, lab, 9.5, INK)
        if i < 3: s.arr(x + 122, 129, x + 156, 129, BR, 0.9)
    s.t(380, 186, "由内而外，一层生一层", 8, LG)
    s.ln(70, 206, 690, 206, LINE, 1.0, "5,4")
    s.rc(130, 226, 220, 56, LG, 1.0); s.t(240, 250, "如执玉，如奉盈", 8.5, BR); s.t(240, 270, "敬慎", 7.5, LG)
    s.rc(420, 226, 220, 56, BR, 1.0); s.t(530, 250, "严威俨恪", 8.5, INK); s.t(530, 270, "成人之道", 7.5, BR)
    s.t(380, 306, "事亲当和顺卑柔", 8, LG)
    s.t(380, 340, "严威俨恪是对外的样子", 9, LG)
    s.t(380, 372, "对亲，要退回小孩", 10, INK)
    s.save("lj2220a-shen-ai")

def a2221():
    s = S(); head(s, "治国有家道", "贵有德 · 贵贵 · 贵老 · 敬长 · 慈幼")
    s.dot(380, 200, 4, BR)
    s.t(380, 196, "家", 9, INK)
    s.t(380, 220, "亲 · 兄 · 子", 7.5, LG)
    pts = ((380, 116, "贵老", "近于亲", "↑"), (560, 200, "敬长", "近于兄", "→"),
           (470, 292, "慈幼", "近于子", "↘"), (290, 292, "贵有德", "近于道", "↙"),
           (200, 200, "贵贵", "近于君", "←"))
    for x, y, a, b, d in pts:
        s.rc(x - 62, y - 26, 124, 48, LG, 1.0)
        s.t(x, y - 6, a, 8.5, INK); s.t(x, y + 12, b, 7, LG)
        dx, dy = x - 380, y - 200
        n = math.hypot(dx, dy)
        s.arr(380 + dx / n * 40, 200 + dy / n * 40, 380 + dx / n * (n - 56), 200 + dy / n * (n - 56), BR, 0.9)
    s.t(380, 356, "五根柱子，都是家里关系的影子", 9, LG)
    s.t(380, 384, "先王之教，因而弗改", 10, INK)
    s.save("lj2221a-zhi-tian-xia")

def a2222():
    s = S(); head(s, "从最近的那个人开始", "立爱自亲始，立教自长始")
    s.rc(110, 110, 180, 60, BR, 1.2); s.t(200, 136, "亲", 10, INK); s.t(200, 156, "爱 · 睦", 7.5, BR)
    s.rc(470, 110, 180, 60, BR, 1.2); s.t(560, 136, "长", 10, INK); s.t(560, 156, "敬 · 顺", 7.5, BR)
    s.arr(210, 182, 210, 214, LG, 0.9); s.arr(550, 182, 550, 214, LG, 0.9)
    s.t(200, 236, "教民睦", 8, LG); s.t(560, 236, "教民顺", 8, LG)
    s.ln(70, 258, 690, 258, LINE, 1.0, "5,4")
    s.t(380, 284, "民贵有亲 · 民贵用命", 8.5, BR)
    s.t(380, 314, "孝以事亲，顺以听命", 8.5, LG)
    s.t(380, 350, "错诸天下，无所不行", 9.5, INK)
    s.t(380, 380, "两个「始」字：不是从道理开始", 9, LG)
    s.save("lj2222a-li-ai")

def a2223():
    s = S(); head(s, "把凶留在门外", "丧者不敢哭，凶服者不敢入国门")
    s.rc(60, 236, 200, 40, BR, 0.6, "4,4")
    s.t(160, 262, "国 门", 9, LG)
    s.ln(260, 236, 260, 276, BR, 1.2)
    s.t(300, 214, "郊之祭", 10, INK); s.t(300, 236, "吉礼大事", 7.5, LG)
    s.rc(430, 130, 190, 56, LG, 1.0); s.t(525, 152, "丧者", 8.5, INK); s.t(525, 172, "不敢哭", 7.5, BR)
    s.rc(430, 210, 190, 56, LG, 1.0); s.t(525, 232, "凶服者", 8.5, INK); s.t(525, 252, "不敢入国门", 7.5, BR)
    s.ln(70, 292, 690, 292, LINE, 1.0, "5,4")
    s.t(380, 318, "不是不许，是不敢", 9, LG)
    s.t(380, 346, "不欲闻见凶人", 8.5, BR)
    s.t(380, 376, "敬之至也", 10, INK)
    s.save("lj2223a-jiao-ji")

def a2224():
    s = S(); head(s, "一根毛也有讲究", "君牵牲 · 穆答君 · 丽于碑 · 毛牛尚耳 · 取膟膋")
    steps = ("君牵牲", "穆答君", "卿大夫序从", "丽于碑", "毛牛尚耳", "鸾刀刲 · 取膟膋")
    for i, lab in enumerate(steps):
        x = 88 + i * 106
        s.rc(x, 108, 92, 58, BR if i in (0, 4) else LG, 1.0)
        s.t(x + 46, 142, lab, 7.2, INK)
        if i < 5: s.arr(x + 94, 137, x + 104, 137, LG, 0.8)
    s.t(380, 192, "耳主听，欲使神听之", 8.5, BR)
    s.ln(70, 216, 690, 216, LINE, 1.0, "5,4")
    s.t(380, 240, "爓祭 · 祭腥 · 而退", 8.5, LG)
    s.t(380, 272, "像一份操作记录：谁牵、谁跟、系在哪、割什么", 8, LG)
    s.t(380, 306, "礼的精密度，常在一根毛的取舍上", 9, LG)
    s.t(380, 344, "敬之至也", 10, INK)
    s.t(380, 376, "取耳毛，是要神听见", 9, BR)
    s.save("lj2224a-qian-sheng")

def a2225():
    s = S(); head(s, "同一件事，做多久是身份的事", "夏尚黑祭闇 · 殷尚白祭阳 · 周尚文朝及闇")
    s.ln(90, 160, 660, 160, LG, 1.0)
    s.dot(180, 160, 3, BR); s.dot(380, 160, 3, BR); s.dot(560, 160, 3, BR)
    s.t(180, 140, "夏", 9, INK); s.t(380, 140, "殷", 9, INK); s.t(560, 140, "周", 9, INK)
    s.t(180, 182, "闇：昏时", 7.5, BR); s.t(380, 182, "阳：日中", 7.5, BR); s.t(560, 182, "朝及闇", 7.5, BR)
    s.t(180, 202, "尚黑", 7, LG); s.t(380, 202, "尚白", 7, LG); s.t(560, 202, "尚文", 7, LG)
    s.rc(500, 216, 160, 40, BR, 1.1, "3,3"); s.t(580, 242, "终日有事", 8.5, INK)
    s.ln(70, 268, 690, 268, LINE, 1.0, "5,4")
    s.t(380, 292, "大报天而主日，配以月", 8.5, LG)
    s.t(380, 322, "天无形，日月最著", 8.5, LG)
    s.t(380, 356, "不是择一个时辰，是一整天", 9.5, INK)
    s.t(380, 382, "礼多则时长", 9, LG)
    s.save("lj2225a-jiao-shi")

for f in (a2216, a2217, a2218, a2219, a2220, a2221, a2222, a2223, a2224, a2225):
    f()
print("story done")
