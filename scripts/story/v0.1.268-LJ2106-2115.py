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

def a2106():
    s = S()
    s.t(380, 42, "她还走完这段夫人的路", 15, INK)
    s.t(380, 64, "以夫人之礼行；至，以夫人入", 9.5, LG)
    s.ln(90, 236, 600, 236, LG, 1.4)
    s.t(90, 264, "出", 9, LG)
    s.pt(180, 236, 5, BR)
    s.pt(300, 236, 5, BR)
    s.pt(420, 236, 5, BR)
    s.arr(180, 210, 420, 210, BR, 0.9)
    s.t(300, 196, "一路仍以夫人之礼", 9, BR)
    s.ln(600, 170, 600, 300, OCH, 1.4, "6,5")
    s.t(612, 200, "至其国", 9, LG, 'start')
    s.t(470, 292, "致命其家，义乃绝", 9.5, OCH)
    s.t(380, 330, "断在一个明确的地方，不在一路上", 9.5, LG)
    s.t(380, 364, "断得清楚，才不伤人", 10.5, BR)
    s.save("lj2106a-chu-fu-ren")

def a2107():
    s = S()
    s.t(380, 42, "辞令不是说清事实，是包住事实", 15, INK)
    s.t(380, 64, "寡君不敏 / 寡君敢不敬须以俟命", 9.5, LG)
    s.rc(100, 120, 230, 110, BR, 1.0)
    s.t(215, 148, "使者", 9.5, INK)
    s.t(215, 176, "寡君不敏", 10, OCH)
    s.t(215, 200, "不能从事社稷宗庙", 8, LG)
    s.rc(430, 120, 230, 110, LG, 1.0, "5,4")
    s.t(545, 148, "主人", 9.5, INK)
    s.t(545, 176, "前辞不教矣", 10, LG)
    s.t(545, 200, "敢不敬须以俟命", 8, LG)
    s.arr(336, 175, 424, 175, BR, 0.9)
    s.t(380, 258, "两段话里，没有一句提罪状", 9.5, BR)
    s.t(380, 292, "男家引过自归，女家自退", 9.5, LG)
    s.t(380, 336, "彼此都把对方的脸面留住", 10.5, BR)
    s.save("lj2107a-jiang-ming")

def a2108():
    s = S()
    s.t(380, 42, "付也以官，受也以官", 15, INK)
    s.t(380, 64, "有司官陈器皿，主人有司亦官受之", 9.5, LG)
    s.rc(130, 150, 160, 90, BR, 1.0)
    s.t(210, 180, "使者有司", 9, INK)
    s.t(210, 210, "官陈器皿", 9, OCH)
    s.arr(300, 195, 400, 195, BR, 1.0)
    s.t(350, 180, "还主国", 8.5, LG)
    s.rc(410, 150, 160, 90, LG, 1.0)
    s.t(490, 180, "主人有司", 9, INK)
    s.t(490, 210, "官受之", 9, LG)
    s.t(380, 280, "注引律文：弃妻畀所赍", 9.5, LG)
    s.t(380, 312, "两个「官」字，不私相授受", 9.5, BR)
    s.t(380, 348, "把最难堪的事，办成衙门间的交割", 10.5, BR)
    s.save("lj2108a-qi-min")

def a2109():
    s = S()
    s.t(380, 42, "理由只说不能共祭", 15, INK)
    s.t(380, 64, "不能从而共粢盛", 9.5, LG)
    s.cir(300, 190, 46, BR, 1.2)
    s.t(300, 184, "粢盛", 10, INK)
    s.t(300, 206, "祭器所盛", 8, LG)
    s.ln(360, 190, 520, 190, LINE, 1.0, "4,4")
    s.pt(390, 190, 3, LG)
    s.t(560, 190, "夫妇共承", 9, LG)
    s.xm(440, 190, 9, OCH, 1.4)
    s.t(440, 162, "断在此", 8.5, OCH)
    s.t(380, 272, "不说性情，不说家务，只说不能一同承祭", 9.5, LG)
    s.t(380, 306, "祭是夫妇共同的本分，这一条断了，婚姻的理由也断", 9.5, LG)
    s.t(380, 348, "出妻之辞，把话说在这件事上", 10.5, BR)
    s.save("lj2109a-qi-chu")

def a2110():
    s = S()
    s.t(380, 42, "重事不由一个人发", 15, INK)
    s.t(380, 64, "如舅在则称舅，舅没则称兄，无兄则称夫", 9.5, LG)
    for i, (lab, sub) in enumerate((("舅", "夫之父"), ("兄", "夫之兄"), ("夫", "本人"))):
        y = 120 + i * 66
        w = 200 - i * 0
        s.rc(240, y, 130, 44, BR if i < 2 else OCH, 1.0)
        s.t(305, y + 28, lab, 11, INK)
        s.t(390, y + 28, sub, 8.5, LG, 'start')
        if i < 2:
            s.arr(305, y + 44, 305, y + 62, BR, 0.9)
    s.t(380, 330, "一级一级往下退，退到无人可称才称己名", 9.5, LG)
    s.t(380, 362, "命当由尊者出", 10.5, BR)
    s.save("lj2110a-cheng-jiu")

def a2111():
    s = S()
    s.t(380, 42, "一句同辞，替全家挡了追问", 15, INK)
    s.t(380, 64, "某之子不肖 / 如姑姊妹亦皆称之", 9.5, LG)
    for i, lab in enumerate(("女", "姑", "姊妹")):
        s.rc(130 + i * 90, 120, 70, 44, BR, 0.9)
        s.t(165 + i * 90, 148, lab, 10, INK)
        s.arr(165 + i * 90, 168, 300 + i * 80, 236, LG, 0.8)
    s.rc(250, 240, 260, 56, OCH, 1.1)
    s.t(380, 264, "某之子不肖", 11, OCH)
    s.t(380, 284, "某之姑、某之姊若妹不肖", 8, LG)
    s.t(380, 330, "身份不同，答辞不变", 9.5, LG)
    s.t(380, 362, "一家一齐低头，事已至此，不争是非", 10, BR)
    s.save("lj2111a-zhu-ren-ci")

def a2112():
    s = S()
    s.t(380, 42, "礼的用处，是让人吃饱", 15, INK)
    s.t(380, 64, "少施氏食我以礼：两次作而辞", 9.5, LG)
    s.t(200, 150, "孔子行祭", 9.5, INK)
    s.arr(200, 168, 200, 196, BR, 0.9)
    s.t(200, 214, "主人起·不足祭", 9, OCH)
    s.t(500, 150, "孔子加饭", 9.5, INK)
    s.arr(500, 168, 500, 196, BR, 0.9)
    s.t(500, 214, "主人起·不敢伤", 9, OCH)
    s.ln(80, 250, 680, 250, LINE, 1.0, "5,4")
    s.t(380, 286, "别家倨慢，客拘谨不敢饱；此家以礼，客得饱", 9.5, LG)
    s.t(380, 322, "两次拦客人的客气，是让人放松", 9.5, BR)
    s.t(380, 362, "注：时人倨慢，若季氏则不以礼", 8.5, LG)
    s.save("lj2112a-shao-shi")

def a2113():
    s = S()
    s.t(380, 42, "每个单位都在说成双", 15, INK)
    s.t(380, 64, "纳币一束，束五两，两五寻", 9.5, LG)
    for i in range(10):
        s.ln(150 + i * 22, 150, 150 + i * 22, 190, BR, 1.1)
    s.t(260, 210, "一束：十个", 9, LG)
    s.rc(400, 140, 90, 60, BR, 1.0)
    s.rc(500, 140, 90, 60, BR, 1.0)
    s.t(445, 176, "两", 10, INK)
    s.t(545, 176, "两", 10, INK)
    s.t(470, 220, "两两相合为一两", 8.5, LG)
    s.t(380, 262, "八尺为寻 · 五寻为两 · 四十尺为一匹", 10, INK)
    s.t(380, 296, "注末一问：今谓之匹，犹匹偶之云与", 9, BR)
    s.t(380, 336, "数算得清，义也就在数里", 10.5, BR)
    s.save("lj2113a-na-bi")

def a2114():
    s = S()
    s.t(380, 42, "一遍走过，就算都见了", 15, INK)
    s.t(380, 64, "兄弟、姑、姊妹皆立于堂下，西面，北上", 9.5, LG)
    s.rc(250, 100, 260, 90, BR, 1.1)
    s.t(380, 134, "堂上：舅姑", 9.5, INK)
    s.ln(250, 200, 510, 200, LG, 1.0)
    for i in range(6):
        s.cir(290 + i * 36, 230, 11, LG, 0.9)
    s.t(380, 264, "堂下：兄弟 · 姑 · 姊妹（西面北上）", 8.5, LG)
    s.arr(380, 288, 380, 320, OCH, 0.9)
    s.t(380, 300, "妇自南门入", 8.5, OCH)
    s.xm(560, 240, 8, LG, 0)
    s.t(380, 344, "见主于尊者：重头在舅姑，余者是陪", 9.5, LG)
    s.t(380, 372, "不复特见：省礼数，留意思", 10, BR)
    s.save("lj2114a-fu-jian")

def a2115():
    s = S()
    s.t(380, 42, "给了名分，还留着位置", 15, INK)
    s.t(380, 64, "年二十而笄，妇人执其礼；燕则鬈首", 9.5, LG)
    # 左：二十而笄
    s.ln(200, 130, 200, 230, BR, 1.6)
    s.ln(182, 176, 218, 176, BR, 1.8)
    s.cir(200, 130, 5, BR, 1.0)
    s.t(200, 258, "二十而笄", 11, INK)
    s.t(200, 282, "成人之名，仪从简", 8.5, LG)
    # 右：燕则鬈首
    s.cir(520, 180, 44, LG, 1.0)
    s.t(520, 172, "髻", 10, INK)
    s.t(520, 196, "分发", 8, LG)
    s.t(520, 258, "燕则鬈首", 11, INK)
    s.t(520, 282, "日常仍旧少女之容", 8.5, LG)
    s.ln(340, 110, 340, 300, LINE, 0.9, "5,4")
    s.t(380, 340, "名分与她，位置也替她留着", 10.5, BR)
    s.t(380, 368, "礼给了成人的名，又留下少女的位", 9.5, LG)
    s.save("lj2115a-er-shi-jia")

for f in (a2106, a2107, a2108, a2109, a2110, a2111, a2112, a2113, a2114, a2115):
    f()
print("ok")
