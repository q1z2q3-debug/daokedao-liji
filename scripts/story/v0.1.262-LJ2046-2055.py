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

def a2046():
    s = S()
    s.t(380, 44, "一个字，定一段关系", 15, INK)
    s.t(380, 66, "子孙曰哀，夫曰乃，兄弟曰某", 9.5, LG)
    rows = ((130, "子卜葬父", "哀子某", "哀"),
            (200, "孙卜葬祖", "哀孙某", "哀"),
            (270, "夫卜葬妻", "乃某", "乃"),
            (340, "兄弟相为", "某卜葬兄伯子某", "某"))
    for y, a, b, c in rows:
        s.rc(90, y, 170, 44, BR, 1.0)
        s.t(175, y + 27, a, 9.5, INK)
        s.ln(280, y + 22, 310, y + 22, LINE, 0.8)
        s.t(320, y + 27, b, 9.5, LG, "start")
        s.t(660, y + 27, c, 12, OCH if c != "某" else BR)
    s.t(380, 382, "礼不形容，只换一个自称", 11, BR)
    s.save("lj2046a-zhu-cheng")

def a2047():
    s = S()
    s.t(380, 44, "礼器一旦当工具，就要加限", 15, INK)
    s.t(380, 66, "古者贵贱皆杖；有爵而后杖", 9.5, LG)
    s.rc(90, 140, 150, 60, BR, 1.0)
    s.t(165, 166, "古", 10, LG)
    s.t(165, 188, "贵贱皆杖", 9.5, INK)
    s.arr(246, 170, 330, 170, BR, 0.9)
    # 轮
    s.cir(400, 190, 46, BR, 1.2)
    s.ln(400, 190, 470, 140, BR, 1.6)
    s.t(400, 260, "轮人", 8.5, LG)
    s.p("M330,190 L400,190", OCH, 1.6)
    s.t(360, 176, "杖", 9, OCH)
    s.rc(560, 140, 150, 60, BR, 1.0)
    s.t(635, 166, "今", 10, LG)
    s.t(635, 188, "有爵而后杖", 9.5, BR)
    s.t(380, 300, "杖本扶病扶哀之物，被拿去关毂輠轮，就失了分量", 9, LG)
    s.t(380, 330, "礼之改，多因礼器被当成了工具", 9, LG)
    s.t(380, 382, "我手里这件东西，被当成了什么", 11, BR)
    s.save("lj2047a-jie-zhang")

def a2048():
    s = S()
    s.t(380, 44, "把亲人当外人防，就是失礼", 15, INK)
    s.t(380, 66, "凿巾以饭，公羊贾为之", 9.5, LG)
    # 面与巾
    s.cir(220, 200, 62, BR, 1.2)
    s.ln(160, 230, 280, 230, OCH, 1.4)
    s.t(220, 246, "凿口", 8.5, OCH)
    s.t(220, 292, "大夫以上：宾含，覆巾凿口", 8.8, LG)
    s.cir(520, 200, 62, BR, 1.2)
    s.t(520, 292, "士：子自含，露面不凿", 8.8, LG)
    s.arr(292, 200, 448, 200, LG, 0.7)
    s.t(380, 186, "贵贱之分", 8.5, LG)
    s.t(380, 336, "公羊贾是士而凿巾——等于把亲人当外人防", 9, LG)
    s.t(380, 384, "我这是防谁", 11, BR)
    s.save("lj2048a-zao-jin")

def a2049():
    s = S()
    s.t(380, 44, "一层遮盖，让人所见是亲不是形", 15, INK)
    s.t(380, 66, "冒者何也？所以揜形也", 9.5, LG)
    s.rc(180, 130, 140, 210, BR, 1.2)
    s.t(250, 120, "冒", 9.5, BR)
    s.ln(180, 200, 320, 200, LG, 0.8, "4,4")
    s.ln(180, 280, 320, 280, LG, 0.8, "4,4")
    s.t(250, 176, "上冒", 9, LG)
    s.t(250, 246, "下冒", 9, LG)
    s.t(250, 312, "自袭至小敛", 8.5, LG)
    s.t(380, 330, "不设冒则形见，人将恶之；设冒则不使人见形，只见亲", 9, LG)
    s.t(380, 372, "这一层，是为哀者遮的", 9.5, BR)
    s.t(380, 394, "我这一层遮盖，是为谁", 10.5, BR)
    s.save("lj2049a-mao")

def a2050():
    s = S()
    s.t(380, 44, "同一动作，换一把尺子就换了义", 15, INK)
    s.t(380, 66, "既遣而包其馀，犹既食而裹其馀与", 9.5, LG)
    s.rc(110, 140, 170, 80, BR, 1.0)
    s.t(195, 166, "食之尺", 9, LG)
    s.t(195, 194, "裹走剩食＝伤廉", 9, INK)
    s.rc(480, 140, 170, 80, OCH, 1.1)
    s.t(565, 166, "宾之尺", 9, OCH)
    s.t(565, 194, "归俎于宾馆＝厚之", 9, INK)
    s.arr(290, 180, 470, 180, BR, 0.8)
    s.t(380, 166, "换尺", 8.5, LG)
    s.ln(90, 264, 690, 264, LINE, 0.8, "4,4")
    s.t(380, 292, "曾子曰：夫大飨，既飨，卷三牲之俎归于宾馆", 9.5, LG)
    s.t(380, 330, "父母而宾客之，所以为哀也", 10.5, BR)
    s.t(380, 380, "我这是用哪把尺子在量", 11, BR)
    s.save("lj2050a-da-qian")

def a2051():
    s = S()
    s.t(380, 44, "先认哪里断了，再读能读的", 15, INK)
    s.t(380, 66, "非为人丧，问与？赐与？", 9.5, LG)
    s.ln(120, 190, 640, 190, LG, 1.0)
    s.ln(330, 190, 370, 190, P, 8)
    s.t(350, 172, "此上灭脱", 9, OCH)
    s.rc(150, 220, 180, 60, BR, 1.0)
    s.t(240, 246, "问", 11, INK)
    s.t(240, 268, "平敌相遗", 8.5, LG)
    s.rc(430, 220, 180, 60, BR, 1.0)
    s.t(520, 246, "赐", 11, INK)
    s.t(520, 268, "卑下受赐", 8.5, LG)
    s.t(380, 330, "郑注直说「未闻其首云何」，不硬补", 9, LG)
    s.t(380, 382, "这一处，我该不该承认不知道", 11, BR)
    s.save("lj2051a-wen-yu")

def a2052():
    s = S()
    s.t(380, 44, "两个动作一样，次序就是轻重", 15, INK)
    s.t(380, 66, "三年之丧以其丧拜，非三年以吉拜", 9.5, LG)
    s.t(190, 104, "丧拜：稽颡而后拜", 9.5, OCH)
    s.t(560, 104, "吉拜：拜而后稽颡", 9.5, BR)
    for i, lab in enumerate(("稽颡", "拜")):
        s.rc(130 + i * 130, 130, 110, 50, OCH, 1.1)
        s.t(185 + i * 130, 162, lab, 12, INK)
    s.t(250, 204, "先尽其哀", 8.8, LG)
    for i, lab in enumerate(("拜", "稽颡")):
        s.rc(500 + i * 130, 130, 110, 50, BR, 1.1)
        s.t(555 + i * 130, 162, lab, 12, INK)
    s.t(620, 204, "先尽其仪", 8.8, LG)
    s.ln(90, 250, 690, 250, LINE, 0.8, "4,4")
    s.t(380, 278, "重丧心有馀而礼不足，故先叩；轻丧礼为主，故先拜", 9, LG)
    s.t(380, 330, "杖期以上皆为丧拜，不杖期以下为吉拜", 9, LG)
    s.t(380, 382, "我这一拜，先做哪一个动作", 11, BR)
    s.save("lj2052a-sang-bai")

def a2053():
    s = S()
    s.t(380, 44, "受下来不等于用得上", 15, INK)
    s.t(380, 66, "遗之酒肉，受之必三辞；主人衰绖而受之", 9.2, LG)
    # 三段
    s.rc(110, 140, 150, 60, BR, 1.0)
    s.t(185, 166, "受之", 10, INK)
    s.t(185, 188, "不拒人情", 8.5, LG)
    s.rc(320, 140, 150, 60, OCH, 1.1)
    s.t(395, 166, "必三辞", 10, OCH)
    s.t(395, 188, "不敢当厚", 8.5, LG)
    s.rc(530, 140, 150, 60, BR, 1.0)
    s.t(605, 166, "衰绖而受", 9.5, INK)
    s.t(605, 188, "不以凶慢礼", 8.5, LG)
    s.arr(264, 170, 316, 170, BR, 0.7)
    s.arr(474, 170, 526, 170, BR, 0.7)
    s.ln(90, 250, 690, 250, BR, 1.2)
    s.t(150, 236, "受：礼", 9, BR)
    s.t(640, 236, "食：权", 9, OCH)
    s.t(380, 292, "尊者赐食乃得食肉，酒则辞", 9.5, LG)
    s.t(380, 330, "礼把「收」与「用」拆成两件事", 9, LG)
    s.t(380, 382, "我收了，是不是就等于用了", 11, BR)
    s.save("lj2053a-yi-jiu-rou")

def a2054():
    s = S()
    s.t(380, 44, "一个断然，一个薄削", 15, INK)
    s.t(380, 66, "三年之丧如斩，期之丧如剡", 9.5, LG)
    # 斩
    s.ln(150, 140, 150, 300, LG, 0.8)
    s.t(150, 124, "斩", 11, OCH)
    s.p("M110,190 L190,190", OCH, 2.4)
    s.t(150, 320, "一刀断然", 8.8, LG)
    # 剡
    s.ln(560, 140, 560, 300, LG, 0.8)
    s.t(560, 124, "剡", 11, BR)
    for i in range(4):
        s.p("M510,%d L610,%d" % (178 + i * 14, 178 + i * 14), BR, 1.0)
    s.t(560, 320, "层层薄削", 8.8, LG)
    s.ln(90, 340, 690, 340, LINE, 0.8, "4,4")
    s.t(300, 240, "重丧只受不施；轻丧卒哭后可施；君命不敢辞而荐庙", 8.8, LG)
    s.t(380, 372, "痛之浅深，不在话多，在动作的形态", 9.5, BR)
    s.save("lj2054a-jun-ming")

def a2055():
    s = S()
    s.t(380, 44, "服换了，人还不出门", 15, INK)
    s.t(380, 66, "期丧：十一练、十三祥、十五禫；三年虽功衰不吊，练则吊", 8.8, LG)
    s.ln(110, 200, 660, 200, LINE, 0.9)
    for x, a, b in ((160, "十一月", "练"), (330, "十三月", "祥"), (500, "十五月", "禫")):
        s.ln(x, 186, x, 214, BR, 1.2)
        s.t(x, 174, a, 9, LG)
        s.t(x, 236, b, 10.5, BR)
    s.t(620, 236, "期丧之节", 8.5, LG)
    s.ln(90, 276, 690, 276, LINE, 0.8, "4,4")
    s.rc(140, 296, 200, 50, OCH, 1.1)
    s.t(240, 320, "三年·虽功衰", 9.5, OCH)
    s.t(240, 338, "衰轻而痛重：不吊", 8.5, LG)
    s.rc(430, 296, 200, 50, BR, 1.1)
    s.t(530, 320, "练则吊", 9.5, BR)
    s.t(530, 338, "父在故轻于出", 8.5, LG)
    s.t(380, 380, "服与心，两本账", 11, BR)
    s.save("lj2055a-gong-shuai")

for f in (a2046, a2047, a2048, a2049, a2050, a2051, a2052, a2053, a2054, a2055):
    f()
print("ok")
