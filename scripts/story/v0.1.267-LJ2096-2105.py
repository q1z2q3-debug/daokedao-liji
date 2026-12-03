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

def a2096():
    s = S()
    s.t(380, 42, "同一场火，拜数随人", 15, INK)
    s.t(380, 64, "厩焚，孔子拜乡人为火来者", 9.5, LG)
    s.rc(120, 150, 120, 80, BR, 1.1)
    s.t(180, 186, "厩", 11, INK)
    s.p("M 150 210 Q 165 178 180 208 Q 195 176 210 210", OCH, 1.4)
    s.t(180, 250, "火", 8.5, OCH)
    s.t(300, 130, "乡人来慰问", 9, LG)
    s.arr(250, 190, 300, 190, BR, 0.9)
    s.cir(360, 170, 20, BR, 1.0)
    s.t(360, 176, "士", 9.5, INK)
    s.t(430, 176, "一拜", 9.5, LG, 'start')
    s.cir(360, 236, 20, OCH, 1.1)
    s.t(360, 242, "大夫", 9, OCH)
    s.t(430, 242, "再拜", 9.5, OCH, 'start')
    s.t(380, 300, "注引《宗伯职》：以吊礼哀祸灾", 9.5, LG)
    s.t(380, 340, "礼不在大小事上分等，在人身上分等", 10.5, BR)
    s.save("lj2096a-jiu-fen")

def a2097():
    s = S()
    s.t(380, 42, "罪与材，分开看", 15, INK)
    s.t(380, 64, "管仲遇盗，取二人上以为公臣", 9.5, LG)
    s.t(120, 100, "群盗之中", 9, LG)
    for i in range(8):
        s.pt(120 + i * 30, 140 + (i % 3) * 18, 3, LG)
    s.pt(180, 158, 5, OCH)
    s.pt(300, 140, 5, OCH)
    s.cir(180, 158, 12, OCH, 1.0)
    s.cir(300, 140, 12, OCH, 1.0)
    s.arr(240, 200, 240, 250, OCH, 1.0)
    s.t(240, 222, "简取二人", 9, OCH)
    s.rc(160, 258, 160, 50, BR, 1.1)
    s.t(240, 290, "桓公之臣", 10, INK)
    s.t(380, 210, "所与游，辟也", 9.5, LG, 'start')
    s.t(380, 236, "其人，可也", 9.5, OCH, 'start')
    s.t(380, 340, "不恕其罪，也不废其材", 10.5, BR)
    s.save("lj2097a-guan-zhong-dao")

def a2098():
    s = S()
    s.t(380, 42, "礼被君命推开一道缝", 15, INK)
    s.t(380, 64, "宦于大夫者之为之服，自管仲始", 9.5, LG)
    s.rc(140, 120, 150, 60, BR, 1.0)
    s.t(215, 156, "大夫之臣", 9.5, INK)
    s.arr(300, 150, 380, 150, BR, 0.9)
    s.t(340, 136, "升", 8.5, LG)
    s.rc(390, 120, 150, 60, LG, 1.0)
    s.t(465, 156, "公臣", 9.5, LG)
    s.arr(465, 190, 465, 240, LG, 1.0)
    s.xm(465, 264, 8, LG, 1.4)
    s.t(480, 268, "礼不反服", 8.5, LG, 'start')
    s.arr(380, 262, 300, 262, OCH, 1.2)
    s.t(340, 250, "君命", 9, OCH)
    s.t(380, 316, "桓公使二人服管仲", 9.5, LG)
    s.t(380, 348, "一记失礼所由，一善不忘贤者", 10.5, BR)
    s.save("lj2098a-guan-zhong-si")

def a2099():
    s = S()
    s.t(380, 42, "说错了，就站起来", 15, INK)
    s.t(380, 64, "过而举君之讳则起；同名则称字", 9.5, LG)
    s.rc(110, 130, 230, 90, BR, 1.0)
    s.t(225, 156, "误言君讳", 9.5, INK)
    s.t(225, 186, "则起", 10, OCH)
    s.arr(346, 175, 420, 175, BR, 0.9)
    s.rc(430, 130, 220, 90, LG, 1.0, "5,4")
    s.t(540, 156, "名与君讳同", 9.5, LG)
    s.t(540, 186, "则称字", 10, LG)
    s.t(380, 258, "不起立遮掩，而起立自新", 9.5, BR)
    s.t(380, 292, "把错误摆到明处，是礼要的动作", 9.5, LG)
    s.t(380, 340, "对「称」这件事谨慎，其深处是对人谨慎", 10.5, BR)
    s.save("lj2099a-hui")

def a2100():
    s = S()
    s.t(380, 42, "哪一头不能退", 15, INK)
    s.t(380, 64, "内乱不与焉，外患弗辟也", 9.5, LG)
    s.rc(120, 120, 200, 150, BR, 1.1)
    s.t(220, 150, "内", 13, INK)
    s.t(220, 186, "同僚为乱", 8.5, LG)
    s.t(220, 212, "力不能讨则不与", 8.5, LG)
    s.t(220, 246, "可退", 10, LG)
    s.rc(430, 120, 200, 150, OCH, 1.2)
    s.t(530, 150, "外", 13, INK)
    s.t(530, 186, "邻国为寇", 8.5, LG)
    s.t(530, 212, "虽力不能讨", 8.5, LG)
    s.t(530, 246, "不可退", 10, OCH)
    s.ln(380, 110, 380, 290, LINE, 1.0, "5,4")
    s.t(380, 316, "分界不在难之大小，在难从哪一头来", 9.5, BR)
    s.t(380, 348, "一半可以退，一半必须站住", 10.5, BR)
    s.save("lj2100a-nei-luan")

def a2101():
    s = S()
    s.t(380, 42, "尺寸之差，就是位之差", 15, INK)
    s.t(380, 64, "圭：公九寸、侯伯七寸、子男五寸", 9.5, LG)
    for i, (lab, n) in enumerate((("公", 9), ("侯伯", 7), ("子男", 5))):
        y = 120 + i * 56
        s.t(120, y + 5, lab, 10, INK, 'end')
        s.rc(140, y - 10, n * 26, 20, BR if i == 0 else LG, 1.0)
        s.t(150 + n * 26, y + 5, "%d寸" % n, 9, LG, 'start')
    s.ln(140, 306, 420, 306, LG, 1.0)
    s.ln(140, 296, 140, 316, BR, 1.0)
    s.ln(420, 296, 420, 316, BR, 1.0)
    s.t(280, 330, "博三寸 · 厚半寸（五等同制）", 9, LG)
    s.t(530, 150, "藻：三采六等", 9.5, BR)
    s.t(530, 176, "朱 · 白 · 苍，各二行", 8.5, LG)
    s.t(380, 362, "器数是死的，长短之差就是位之差", 10, BR)
    s.save("lj2101a-zan-da-hang")

def a2102():
    s = S()
    s.t(380, 42, "问出身，答最低那个位子", 15, INK)
    s.t(380, 64, "子之食奚当？——文公之下执事也", 9.5, LG)
    s.t(180, 150, "哀公", 10, INK)
    s.t(380, 130, "子之食奚当？", 13, INK)
    s.t(560, 232, "子羔", 10, INK)
    s.t(380, 260, "文公之下执事也", 13, OCH)
    s.ln(180, 200, 540, 200, LINE, 1.0, "4,4")
    s.t(380, 316, "问的不是官，是从哪一代人起吃这碗饭", 9.5, LG)
    s.t(380, 350, "不夸今职，只说先人当初最低的位子", 10.5, BR)
    s.save("lj2102a-zi-gao")

def a2103():
    s = S()
    s.t(380, 42, "把新屋交给它所祀的神", 15, INK)
    s.t(380, 64, "成庙则衅之：尊而神之", 9.5, LG)
    s.rc(250, 110, 260, 130, BR, 1.2)
    s.t(380, 140, "庙", 11, LG)
    s.t(380, 172, "新成", 8.5, LG)
    s.p("M 350 210 Q 380 186 410 210", OCH, 1.2)
    s.t(380, 228, "羊血", 8.5, OCH)
    for i, lab in enumerate(("祝", "宗人", "宰夫", "雍人")):
        x = 180 + i * 130
        s.cir(x, 300, 16, BR, 1.0)
        s.t(x, 305, lab, 8.5, INK)
    s.t(380, 348, "爵弁纯衣 · 宰夫摄主北面碑南", 9.5, LG)
    s.t(380, 374, "行事之前，宗人先请命于君", 10, BR)
    s.save("lj2103a-xin-miao")

def a2104():
    s = S()
    s.t(380, 42, "所衅越小，所荐越轻", 15, INK)
    s.t(380, 64, "庙用羊；门、夹室皆用鸡", 9.5, LG)
    s.rc(240, 100, 280, 120, BR, 1.1)
    s.t(380, 130, "庙", 10, LG)
    s.t(380, 156, "羊", 9, OCH)
    s.rc(150, 258, 130, 80, LG, 1.0)
    s.t(215, 288, "门", 9.5, INK)
    s.t(215, 312, "鸡", 8.5, LG)
    s.rc(470, 258, 130, 80, LG, 1.0)
    s.t(535, 288, "夹室", 9.5, INK)
    s.t(535, 312, "鸡", 8.5, LG)
    s.arr(380, 224, 380, 254, BR, 0.9)
    s.t(400, 240, "先门后夹室", 8.5, LG, 'start')
    s.t(380, 366, "其卹皆于屋下：先拔耳毛荐神，告神欲其听", 9.5, BR)
    s.save("lj2104a-jia-shi")

def a2105():
    s = S()
    s.t(380, 42, "给神的用血，给人的用酒", 15, INK)
    s.t(380, 64, "衅屋者，交神明之道也", 9.5, LG)
    s.rc(110, 120, 230, 130, BR, 1.1)
    s.t(225, 150, "庙 · 名器", 10, INK)
    s.t(225, 186, "衅：以牲血涂之", 9.5, OCH)
    s.t(225, 222, "交神明", 9, LG)
    s.rc(430, 120, 230, 130, LG, 1.0, "5,4")
    s.t(545, 150, "路寝", 10, INK)
    s.t(545, 186, "考：盛馔以落之", 9.5, LG)
    s.t(545, 222, "生人所居", 9, LG)
    s.t(380, 292, "血与酒，两种落成，两种归属", 10, BR)
    s.t(380, 330, "涉神明才涂血；细器成则不衅", 9.5, LG)
    s.t(380, 366, "礼的边界，就画在这一句上", 10.5, BR)
    s.save("lj2105a-lu-qin")

for f in (a2096, a2097, a2098, a2099, a2100, a2101, a2102, a2103, a2104, a2105):
    f()
print("ok")
