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

def head(s, t1, t2):
    s.t(380, 40, t1, 15, INK)
    s.t(380, 62, t2, 9.5, LG)

def a2206():
    s = S(); head(s, "太密则烦，太疏则忘", "祭不欲数，祭不欲疏；春禘秋尝")
    s.rc(90, 104, 230, 110, LG, 1.0); s.t(205, 128, "数（太频）", 9.5, INK)
    s.t(205, 154, "烦", 10, BR); s.arr(205, 164, 205, 178, BR, 0.9); s.t(205, 196, "不敬", 9.5, BR)
    s.rc(440, 104, 230, 110, LG, 1.0); s.t(555, 128, "疏（太疏）", 9.5, INK)
    s.t(555, 154, "怠", 10, LG); s.arr(555, 164, 555, 178, LG, 0.9); s.t(555, 196, "忘", 9.5, LG)
    s.t(380, 160, "两 头 都 错", 8, LG)
    s.ln(70, 240, 690, 240, LINE, 1.0, "5,4")
    s.rc(250, 262, 260, 46, BR, 1.1); s.t(380, 291, "合诸天道：春禘 · 秋尝", 9, INK)
    s.t(380, 336, "礼像一个呼吸：太急则乱，太缓则断", 9.5, LG)
    s.t(380, 368, "忘与不敬，违礼莫大焉", 10, INK)
    s.save("lj2206a-ji-bu-yu-shu")

def a2207():
    s = S(); head(s, "祭前三天，把人想起来", "致齐于内，散齐于外；五思先粗后精")
    s.rc(120, 96, 220, 140, LG, 1.0); s.t(230, 120, "内：致齐", 9, INK)
    s.t(230, 146, "专一", 8, BR)
    s.rc(420, 96, 220, 140, LG, 1.0); s.t(530, 120, "外：散齐七日", 9, INK)
    s.t(530, 146, "不御 · 不乐 · 不吊", 7.5, BR)
    s.rc(120, 248, 520, 56, BR, 1.0, "3,3")
    s.t(150, 282, "五思", 8, BR, "start")
    for i, lab in enumerate(("居处", "笑语", "志意", "所乐", "所嗜")):
        s.t(240 + i * 80, 282, lab, 8.5, INK)
    s.t(150, 320, "先粗", 7.5, LG, "start"); s.t(660, 320, "渐精", 7.5, LG, "end")
    s.arr(190, 330, 620, 330, LG, 0.9)
    s.t(380, 352, "齐三日，乃见其所为齐者", 9.5, BR)
    s.t(380, 380, "不是招魂，是想得够熟，人就自己来了", 10, INK)
    s.save("lj2207a-zhi-qi")

def a2208():
    s = S(); head(s, "三个「必有」", "入室见其位；出户闻容声；出户听叹息")
    s.rc(160, 96, 200, 80, LG, 1.0); s.t(260, 128, "庙室", 8, LG); s.t(260, 156, "僾然见其位", 8.5, BR)
    s.rc(160, 196, 200, 80, LG, 1.0); s.t(260, 228, "出户", 8, LG); s.t(260, 256, "肃然闻容声", 8.5, BR)
    s.rc(160, 296, 200, 62, LG, 1.0); s.t(260, 322, "出户而听", 8, LG); s.t(260, 342, "忾然闻叹息", 8.5, BR)
    for i in range(2): s.arr(260, 178 + i * 20, 260, 194 + i * 20, BR, 0.9)
    s.arr(260, 278, 260, 294, BR, 0.9)
    s.t(480, 128, "见", 11, BR); s.t(480, 152, "其位", 7.5, LG)
    s.t(480, 220, "闻", 11, BR); s.t(480, 244, "容声", 7.5, LG)
    s.t(480, 314, "闻", 11, BR); s.t(480, 338, "叹息", 7.5, LG)
    s.t(640, 220, "三 个 必 有", 8, LG)
    s.t(380, 384, "不是可能有，是必有", 9.5, INK)
    s.save("lj2208a-ai-ran")

def a2209():
    s = S(); head(s, "爱使他活着，敬使他显形", "色不忘乎目，声不绝乎耳，志欲不忘乎心")
    for i, (a, b) in enumerate((("色", "目"), ("声", "耳"), ("志 · 欲", "心"))):
        y = 104 + i * 56
        s.t(180, y + 16, a, 9.5, INK)
        s.arr(240, y + 12, 340, y + 12, LG, 1.0)
        s.t(390, y + 18, b, 10, BR)
        s.t(470, y + 18, "不忘", 8, LG, "start")
    s.ln(70, 246, 690, 246, LINE, 1.0, "5,4")
    s.rc(150, 264, 190, 60, LG, 1.0); s.t(245, 288, "致爱 → 存", 9, BR); s.t(245, 308, "如亲犹在", 7.5, LG)
    s.rc(420, 264, 190, 60, BR, 1.2); s.t(515, 288, "致悫 → 著", 9, BR); s.t(515, 308, "如亲显见", 7.5, LG)
    s.t(380, 354, "存、著则谓其思念也", 8.5, LG)
    s.t(380, 382, "不是鬼神来格，是思念到极处", 9.5, INK)
    s.save("lj2209a-cun-zhu")

def a2210():
    s = S(); head(s, "三年有尽，忌日无终", "君子有终身之丧，忌日之谓也")
    s.rc(90, 110, 170, 70, LG, 1.0); s.t(175, 138, "三年之丧", 9, INK); s.t(175, 162, "有期", 8, LG)
    s.rc(90, 200, 170, 70, BR, 1.2); s.t(175, 228, "忌日", 9.5, INK); s.t(175, 252, "终身", 8, BR)
    s.arr(268, 145, 320, 145, LG, 0.9); s.t(345, 148, "而", 8, LG, "start")
    s.rc(400, 150, 220, 70, LG, 1.0); s.t(510, 178, "忌日不用", 9, INK); s.t(510, 202, "不举他事", 8, LG)
    s.t(510, 240, "非不祥也", 8.5, BR)
    s.ln(70, 276, 690, 276, LINE, 1.0, "5,4")
    s.t(380, 304, "言夫日志有所至", 9, BR)
    s.t(380, 336, "而不敢尽其私也", 9, BR)
    s.t(380, 372, "这一天不是凶日，是归他的一天", 10, INK)
    s.save("lj2210a-ji-ri")

def a2211():
    s = S(); head(s, "飨者，向也", "心向着谁，谁才会来享")
    s.rc(120, 120, 180, 76, LG, 1.0); s.t(210, 148, "祭品", 9, INK); s.t(210, 172, "摆上去", 7.5, LG)
    s.rc(440, 120, 180, 76, BR, 1.2); s.t(530, 148, "飨", 10, INK); s.t(530, 172, "神来享", 7.5, BR)
    s.arr(310, 158, 430, 158, BR, 1.0)
    s.t(370, 144, "不靠", 7.5, LG)
    s.t(380, 220, "飨 者 ， 乡 也", 12, INK)
    s.t(380, 244, "乡即「向」：心向过去", 8.5, BR)
    s.ln(70, 266, 690, 266, LINE, 1.0, "5,4")
    s.t(230, 292, "飨帝：唯圣人能", 8.5, LG)
    s.t(530, 292, "飨亲：唯孝子能", 8.5, BR)
    s.t(380, 330, "两件事一样难", 9, LG)
    s.t(380, 368, "不是献上去，是心向过去", 10, INK)
    s.save("lj2211a-xiang")

def a2212():
    s = S(); head(s, "文王的四折", "事死如事生 · 思死如不欲生 · 忌日必哀 · 称讳如见亲")
    for i, (a, b) in enumerate((("事死", "如事生"), ("思死", "如不欲生"), ("忌日", "必哀"), ("称讳", "如见亲"))):
        y = 96 + i * 46
        s.t(190, y + 18, a, 8.5, INK)
        s.arr(240, y + 14, 330, y + 14, LG, 0.9)
        s.t(440, y + 18, b, 9, BR)
    s.t(600, 300, "其文王与？", 8.5, LG)
    s.ln(70, 292, 690, 292, LINE, 1.0, "5,4")
    s.t(380, 318, "如见亲之所爱，如欲色然", 8.5, BR)
    s.t(380, 344, "注：以时人于色厚，假以喻之", 8, LG)
    s.t(380, 378, "拿世人最切的东西，比这份思念之切", 9.5, INK)
    s.save("lj2212a-wen-wang")

def a2213():
    s = S(); head(s, "祭时没有仪态可摆", "仲尼尝：奉荐而进，其亲也悫，其行趋趋以数")
    s.rc(120, 130, 120, 46, LG, 1.0); s.t(180, 160, "庙门", 7.5, LG)
    for i, x in enumerate((180, 250, 320, 390)):
        s.pt(x, 206 - i * 4, 2.4, BR)
    s.arr(160, 230, 420, 190, BR, 1.0)
    s.t(300, 240, "趋趋以数：脚步急促", 8, BR)
    s.t(560, 190, "悫：质实少文", 8.5, LG)
    s.t(560, 212, "少威仪", 8, BR)
    s.t(560, 240, "数之言速", 7.5, LG)
    s.ln(70, 262, 690, 262, LINE, 1.0, "5,4")
    s.t(380, 288, "祭不是摆仪态，是急着把东西送到", 9, LG)
    s.t(380, 320, "物先于人", 9.5, INK)
    s.t(380, 352, "孔门记礼，常在这种小处留真", 9, BR)
    s.save("lj2213a-zhong-ni-chang")

def a2214():
    s = S(); head(s, "事备而心空", "虑事不豫 · 具物不备 · 虚中以治之")
    for i, (a, b, hl) in enumerate((("虑事", "不可以不豫", 0), ("具物", "不可以不备", 0), ("虚中", "不兼念余事", 1))):
        y = 100 + i * 52
        s.rc(150, y, 180, 40, LG if not hl else BR, 1.0 if not hl else 1.2)
        s.t(240, y + 26, a, 9, INK)
        s.t(420, y + 26, b, 8.5, BR if hl else LG)
    s.t(560, 160, "有", 9.5, LG); s.t(560, 212, "无", 9.5, BR)
    s.ln(70, 274, 690, 274, LINE, 1.0, "5,4")
    s.t(380, 300, "前两句都是「有」，第三句是「无」", 8.5, LG)
    s.t(380, 330, "把心里腾空", 10, BR)
    s.t(380, 364, "事备而心空，才叫治", 10, INK)
    s.save("lj2214a-xu-zhong")

def a2215():
    s = S(); head(s, "敬不在脸上，在手上", "如弗胜，如将失之")
    s.rc(250, 130, 260, 60, LG, 1.0); s.t(380, 166, "祭品", 9, INK)
    s.p("M330,208 q-12,-26 6,-40", BR, 1.0)
    s.p("M430,208 q12,-26 -6,-40", BR, 1.0)
    s.t(380, 226, "如弗胜：捧不动", 8, BR)
    s.t(380, 250, "如将失之：怕失手", 8, BR)
    s.ln(70, 268, 690, 268, LINE, 1.0, "5,4")
    s.t(380, 292, "洞洞乎，属属乎——严敬之貌", 8.5, LG)
    s.t(380, 318, "其孝敬之心至也与", 9, BR)
    s.t(380, 352, "越是郑重，越觉得捧不动", 9.5, INK)
    s.t(380, 380, "敬不在脸上，在手上", 10, INK)
    s.save("lj2215a-feng-cheng")

for f in (a2206, a2207, a2208, a2209, a2210, a2211, a2212, a2213, a2214, a2215):
    f()
print("story done")
