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

    def t(self, x, y, s, size=10, c=LG, anchor='middle', ls=0):
        a = ' letter-spacing="%s"' % ls if ls else ''
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s"%s>%s</text>' % (x, y, size, c, anchor, FONT, a, s))

    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")


def a1791():
    s = S()
    s.t(380, 44, "土敝则草木不长", 14, INK)
    s.t(380, 68, "不是没本事，是地被用尽了", 10, LG)
    s.ln(120, 250, 640, 250, BR, 1.4)
    for i in range(0, 7):
        x = 160 + i * 68
        s.ln(x, 250, x, 250 + 12 if i % 3 else 250 + 6, LG, 0.9)
    for i in range(4):
        x = 200 + i * 110
        s.p("M%d,250 C%d,232 %d,222 %d,226" % (x, x - 4, x + 8, x + 14), BR, 0.9)
    s.t(380, 300, "垄还在，苗起不来", 9, OCH)
    s.t(380, 340, "敝不是贫：贫是本来没有，敝是用尽了", 9.5, BR)
    s.t(380, 366, "连年不休，肥力先竭；再好的种子也不长", 9, LG)
    s.t(380, 392, "只取不予，只演不养", 8.5, BR)
    s.save("lj1791a-tu-bi")


def a1792():
    s = S()
    s.t(380, 44, "水烦则鱼鳖不大", 14, INK)
    s.t(380, 68, "不是折腾坏了，是折腾得长不大", 10, LG)
    s.ln(120, 236, 640, 236, LG, 0.9)
    for i in range(6):
        s.p("M%d,236 Q%d,214 %d,236" % (140 + i * 84, 182 + i * 84, 224 + i * 84), BR, 0.9)
    for i in range(5):
        s.ln(200 + i * 90, 170, 200 + i * 90, 228, LINE, 1.0)
        s.ln(200 + i * 90, 170, 214 + i * 90, 158, LINE, 0.8)
    for i, (x, y) in enumerate([(250, 262), (380, 276), (520, 260)]):
        s.pt(x, y, 3, OCH)
        s.ln(x + 4, y - 2, x + 12, y - 4, OCH, 0.8)
    s.t(380, 316, "鱼还在，长不大", 9, OCH)
    s.t(380, 350, "土喻竭，水喻扰：一断粮，一乱心", 9.5, BR)
    s.t(380, 376, "许多事不是资源不够，是折腾太多", 9, LG)
    s.t(380, 396, "安静本身就是生产力", 8.5, BR)
    s.save("lj1792a-shui-fan")


def a1793():
    s = S()
    s.t(380, 44, "气衰则生物不遂", 14, INK)
    s.t(380, 68, "不是没开始，是起头了却成不了", 10, LG)
    s.ln(120, 290, 640, 290, BR, 1.2)
    s.ln(300, 290, 300, 190, INK, 1.3)
    s.ln(300, 220, 326, 200, LG, 0.9)
    s.ln(300, 190, 286, 172, BR, 0.9)
    s.p("M286,172 Q300,164 316,176", BR, 0.8)
    s.t(300, 312, "半成而折", 9, OCH)
    s.t(430, 232, "已生", 8.5, LG)
    s.t(430, 252, "未成", 8.5, BR)
    s.ln(430, 224, 430, 268, LINE, 0.9, "4 3")
    s.t(380, 344, "遂，犹成也：不生不可惜，不成才可惜", 9.5, BR)
    s.t(380, 370, "衰乱，不是衰微：弱只是不足，乱是方向错了", 9, LG)
    s.t(380, 394, "真正让人痛心的，是起了头、费了力、终于没成", 8.5, BR)
    s.save("lj1793a-qi-shuai")


def a1794():
    s = S()
    s.t(380, 44, "世乱则礼慝而乐淫", 14, INK)
    s.t(380, 68, "规矩还在只是脏了，热闹还在只是过了", 10, LG)
    s.rc(150, 190, 170, 110, BR, 1.1)
    s.t(235, 220, "礼", 12, INK)
    for i, (x, y) in enumerate([(190, 246), (215, 266), (250, 240), (275, 272), (205, 236)]):
        s.pt(x, y, 2.2, OCH)
    s.t(235, 322, "慝：秽也，恶也", 8.5, OCH)
    s.cir(540, 245, 46, BR, 1.1)
    s.t(540, 250, "乐", 12, INK)
    for i in range(6):
        a = math.radians(i * 60)
        s.ln(540 + 48 * math.cos(a), 245 + 48 * math.sin(a), 540 + 74 * math.cos(a), 245 + 74 * math.sin(a), OCH, 0.9)
    s.t(540, 322, "淫：过也", 8.5, OCH)
    s.t(380, 344, "礼还在走，只是上下无序；乐还在响，只是男女无节", 9, BR)
    s.t(380, 368, "崩坏是没了，慝淫是还在——只是脏了、过了", 9, LG)
    s.t(380, 392, "旧形式保住，新分寸丢掉", 8.5, BR)
    s.save("lj1794a-li-te-yin")


def a1795():
    s = S()
    s.t(380, 44, "哀而不庄，乐而不安", 14, INK)
    s.t(380, 68, "哭得凶不算真，笑得响不算好", 10, LG)
    s.p("M210,190 Q218,250 210,286 Q202,250 210,190", BR, 1.0)
    s.pt(210, 264, 2, OCH)
    s.t(210, 314, "哀：涕泗", 8.5, LG)
    s.ln(150, 300, 270, 300, LINE, 0.9, "4 3")
    s.t(210, 330, "而不庄", 9.5, OCH)
    for i in range(28):
        a = math.radians(i * 13)
        r = 10 + i * 2.4
        s.pt(540 + r * math.cos(a), 238 + r * math.sin(a) * 0.6, 1.6, OCH)
    s.t(540, 314, "乐：昼夜颠倒", 8.5, LG)
    s.ln(460, 300, 620, 300, LINE, 0.9, "4 3")
    s.t(540, 330, "而不安", 9.5, OCH)
    s.t(380, 356, "哀与乐本来都不是病，病在「而」后那两个字", 9, BR)
    s.t(380, 382, "缺的从来不是情，是节", 9, LG)
    s.save("lj1795a-ai-le")


def a1796():
    s = S()
    s.t(380, 44, "慢易以犯节，流湎以忘本", 14, INK)
    s.t(380, 68, "先是没了分寸，后是忘了从哪来", 10, LG)
    s.ln(160, 200, 600, 200, LG, 0.9, "5 4")
    s.t(380, 186, "节", 8.5, LG)
    s.ln(300, 156, 340, 244, BR, 1.3)
    s.t(330, 268, "慢易：一踩就过", 8.5, OCH)
    s.ln(420, 330, 420, 298, BR, 1.3)
    s.ln(420, 284, 420, 250, LINE, 1.2, "4 3")
    s.ln(408, 298, 432, 298, OCH, 1.2)
    s.ln(408, 284, 432, 284, OCH, 1.2)
    s.t(470, 312, "本：断在这里", 8.5, OCH)
    s.t(380, 372, "犯节可改，忘本难回", 9.5, BR)
    s.t(380, 394, "犯规看得见，忘本没有声音", 8.5, LG)
    s.save("lj1796a-man-yi")


def a1797():
    s = S()
    s.t(380, 44, "广则容奸，狭则思欲", 14, INK)
    s.t(380, 68, "太松混进坏的，太紧催出贪的", 10, LG)
    for i in range(5):
        s.pt(180 + i * 60, 210, 3, BR)
    s.t(180 + 60, 190, "空处大", 8.5, LG)
    s.pt(240, 210, 4.5, OCH)
    s.t(300, 248, "奸声混进来", 8.5, OCH)
    for i in range(11):
        s.pt(160 + i * 20, 300, 3, BR)
    s.t(380, 328, "节间迫促", 8.5, LG)
    s.ln(500, 300, 500, 240, OCH, 1.1)
    s.p("M500,240 L494,252 L506,252 Z", OCH, 0.9, "none")
    s.t(560, 258, "欲念被催起", 8.5, OCH)
    s.t(380, 356, "缓急本身没有善恶，善恶在度", 9.5, BR)
    s.t(380, 380, "该问的不是该松该紧，是这一段几分松几分紧", 9, LG)
    s.save("lj1797a-guang-xia")


def a1798():
    s = S()
    s.t(380, 44, "感条畅之气，而灭平和之德", 14, INK)
    s.t(380, 68, "先乱了气，后坏了性", 10, LG)
    d = []
    for i in range(0, 420, 4):
        d.append("%.0f,%.0f" % (170 + i, 200 - 18 * math.sin(i / 42.0)))
    s.p("M" + " L".join(d), BR, 1.1)
    s.ln(392, 176, 392, 224, OCH, 2.0)
    s.t(230, 168, "条畅之气：远而舒", 8.5, LG)
    s.t(430, 168, "截断", 8.5, OCH)
    s.rc(250, 268, 260, 26, BR, 1.0)
    s.t(380, 286, "平和之德", 9, INK)
    s.ln(380, 294, 380, 306, OCH, 1.4)
    s.ln(360, 306, 400, 322, OCH, 1.2)
    s.ln(400, 306, 360, 322, OCH, 1.2)
    s.t(380, 348, "气是损，德是灭：损可复，灭难生", 9.5, BR)
    s.t(380, 372, "声先动气，气久成习，习久成性", 9, LG)
    s.t(380, 394, "防淫声不在讲理，在入口", 8.5, BR)
    s.save("lj1798a-gan-mie")


def a1799():
    s = S()
    s.t(380, 44, "是以君子贱之也", 14, INK)
    s.t(380, 68, "不必骂它，只要不用它", 10, LG)
    for i in range(6):
        s.p("M%d,238 Q%d,218 %d,238" % (160 + i * 56, 188 + i * 56, 216 + i * 56), BR, 0.9)
    s.ln(120, 238, 640, 238, LG, 0.9)
    s.ln(380, 180, 380, 254, OCH, 3.0)
    s.t(380, 170, "止", 10, OCH)
    s.t(380, 288, "抚而止之：手一按，声就断", 9, BR)
    s.t(380, 336, "贱之不是道德姿态，是操作", 9.5, BR)
    s.t(380, 360, "骂的时候其实还在听，弃的时候连耳朵都收回", 9, LG)
    s.t(380, 384, "越辩它越有声，不用它就没了声", 8.5, BR)
    s.save("lj1799a-jian-zhi")


a1791(); a1792(); a1793(); a1794(); a1795(); a1796(); a1797(); a1798(); a1799()
print("ok")
