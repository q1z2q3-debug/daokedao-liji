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

def a2126():
    s = S()
    s.t(380, 42, "哭是同一场，坐立分了爵", 15, INK)
    s.t(380, 64, "大夫：有命夫命妇则坐，无则皆立；士：尊卑皆坐", 9.5, LG)
    s.rc(120, 108, 280, 120, LG, 1.0)
    s.t(260, 134, "大夫之丧", 9.5, INK)
    s.t(260, 164, "有命夫命妇 → 坐", 8.5, BR)
    s.t(260, 192, "无 → 皆立", 8.5, LG)
    s.rc(440, 108, 220, 120, LG, 1.0)
    s.t(550, 134, "士之丧", 9.5, INK)
    s.t(550, 170, "尊卑皆坐", 9, BR)
    s.t(550, 200, "位下则人齐", 8, LG)
    s.ln(80, 258, 680, 258, LINE, 1.0, "5,4")
    s.cir(380, 296, 26, BR, 1.0)
    s.ln(352, 328, 408, 328, BR, 1.4)
    s.t(380, 366, "承衾而哭：哀慕若欲攀援", 10, BR)
    s.save("lj2126a-da-fu-zhi-sang")

def a2127():
    s = S()
    s.t(380, 42, "哀再重，也只给尊者出门", 15, INK)
    s.t(380, 64, "君丧为寄公国宾出；大夫丧为君命出；士丧为大夫出", 9.5, LG)
    for i, (a, b) in enumerate((("君之丧", "寄公 · 国宾"), ("大夫之丧", "君命"), ("士之丧", "大夫 · 不当敛"))):
        y = 110 + i * 60
        s.rc(150, y, 130, 44, BR if i == 0 else LG, 1.0)
        s.t(215, y + 28, a, 9, INK)
        s.arr(282, y + 22, 330, y + 22, BR, 0.9)
        s.t(360, y + 27, b, 9, OCH if i == 0 else LG, 'start')
    s.t(380, 310, "出也分远近：或至庭，或至门", 9.5, LG)
    s.t(380, 348, "非所尊不出：哀中有界", 10.5, BR)
    s.save("lj2127a-wei-ji-gong")

def a2128():
    s = S()
    s.t(380, 42, "狼狈的样子，正是礼的样子", 15, INK)
    s.t(380, 64, "徒跣 · 扱衽 · 拊心 · 降自西阶", 9.5, LG)
    s.cir(240, 180, 30, BR, 1.0)
    s.t(240, 172, "徒跣", 9, INK)
    s.t(240, 194, "赤足", 7.5, LG)
    s.rc(340, 152, 70, 56, LG, 1.0)
    s.t(375, 176, "扱衽", 9, INK)
    s.t(375, 198, "掖裳", 7.5, LG)
    s.cir(500, 180, 30, BR, 1.0)
    s.t(500, 172, "拊心", 9, INK)
    s.t(500, 194, "抚胸", 7.5, LG)
    s.arr(240, 220, 240, 256, LG, 0.9)
    s.arr(375, 220, 375, 256, LG, 0.9)
    s.arr(500, 220, 500, 256, LG, 0.9)
    s.t(380, 276, "皆降自西阶：不忍当主位", 9.5, BR)
    s.t(380, 316, "三样都是失仪之状，礼定为正样", 9.5, LG)
    s.t(380, 354, "连站的地方都退一步", 10.5, BR)
    s.save("lj2128a-tu-xian")

def a2129():
    s = S()
    s.t(380, 42, "男子的出到庭，妇人的出到房门", 15, INK)
    s.t(380, 64, "妇人不下堂，出房而拜于堂上", 9.5, LG)
    s.t(200, 108, "男子", 10.5, BR)
    s.t(560, 108, "妇人", 10.5, LG)
    s.ln(380, 96, 380, 340, LINE, 0.9, "5,4")
    s.rc(120, 130, 160, 44, OCH, 1.0)
    s.t(200, 158, "西阶", 9, OCH)
    s.arr(200, 176, 200, 226, BR, 0.9)
    s.t(200, 254, "庭", 9, BR)
    s.rc(120, 276, 160, 44, LG, 1.0)
    s.t(200, 300, "拜宾于庭", 8.5, LG)
    s.rc(480, 130, 160, 44, LG, 1.0)
    s.t(560, 158, "房", 9, LG)
    s.arr(560, 176, 560, 210, BR, 0.9)
    s.t(560, 236, "堂", 9, BR)
    s.rc(480, 254, 160, 44, BR, 1.0)
    s.t(560, 280, "拜于堂上", 8.5, BR)
    s.t(380, 348, "妇人无外事：内外之界划在堂阶", 10, BR)
    s.save("lj2129a-fu-ren-chu")

def a2130():
    s = S()
    s.t(380, 42, "敛一毕，就伏上去跳一阵", 15, INK)
    s.t(380, 64, "冯之踊 · 袒 · 说髦 · 括发以麻", 9.5, LG)
    for i, lab in enumerate(("即位户内", "卒敛冯踊", "袒说髦", "括发以麻")):
        x = 110 + i * 152
        s.rc(x, 130, 110, 56, BR if i == 0 else LG, 1.0)
        s.t(x + 55, 163, lab, 8.5, INK)
        if i < 3:
            s.arr(x + 112, 158, x + 148, 158, LG, 0.8)
    s.ln(80, 240, 680, 240, LINE, 1.0, "5,4")
    s.t(380, 272, "妇人髽、带麻于西房", 9.5, LG)
    s.t(380, 306, "从这一刻起，孝子换了形貌，三年不换回", 9.5, BR)
    s.t(380, 348, "衣裳刚裹好，人还热着，就伏上去跳", 10.5, BR)
    s.save("lj2130a-xiao-lian")

def a2131():
    s = S()
    s.t(380, 42, "不是抬，是陪着走", 15, INK)
    s.t(380, 64, "彻帷，男女奉尸夷于堂，降拜", 9.5, LG)
    s.rc(200, 120, 360, 100, LG, 1.1)
    s.rc(200, 120, 360, 40, BR, 1.1)
    s.t(380, 148, "帷（初死遮之）", 8.5, BR)
    s.t(380, 196, "尸", 10, INK)
    s.arr(380, 222, 380, 258, BR, 0.9)
    s.t(380, 246, "奉之而出", 8, BR, 'start')
    s.ln(230, 274, 530, 274, OCH, 1.2)
    for i in range(6):
        s.cir(270 + i * 44, 300, 9, LG, 0.9)
    s.t(380, 336, "主人主妇以下，皆从", 9, LG)
    s.t(380, 372, "搬一具尸身，礼要全家陪着走", 10.5, BR)
    s.save("lj2131a-che-wei")

def a2132():
    s = S()
    s.t(380, 42, "主客轮流，一起把哀做完", 15, INK)
    s.t(380, 64, "尊者特拜，众宾氾拜；吊者与主人拾踊", 9.5, LG)
    s.rc(130, 116, 200, 74, BR, 1.0)
    s.t(230, 142, "特拜", 10, INK)
    s.t(230, 172, "一一而拜：尊者", 8, LG)
    s.rc(430, 116, 200, 74, LG, 1.0)
    s.t(530, 142, "氾拜", 10, INK)
    s.t(530, 172, "众拜：众宾", 8, LG)
    s.ln(80, 224, 680, 224, LINE, 1.0, "5,4")
    s.t(250, 258, "主人", 9.5, INK)
    s.t(510, 258, "吊者", 9.5, INK)
    s.arr(290, 286, 420, 286, BR, 0.9)
    s.arr(420, 310, 290, 310, LG, 0.9)
    s.t(380, 280, "踊", 7.5, LG)
    s.t(380, 332, "袭带绖 · 加武", 8.5, LG)
    s.t(380, 370, "丧不是各哭各的，是轮流把这场哀做完", 10.5, BR)
    s.save("lj2132a-bai-bin")

def a2133():
    s = S()
    s.t(380, 42, "连悲伤都要编班", 15, INK)
    s.t(380, 64, "乃官代哭：以漏刻分时，不使声绝", 9.5, LG)
    s.p("M 250 130 L 330 130 L 310 210 L 270 210 Z", BR, 1.1)
    s.t(290, 168, "壶", 10, INK)
    s.ln(258, 196, 322, 196, LG, 0.8)
    s.t(290, 232, "漏水计时", 8, LG)
    for i in range(3):
        s.cir(430 + i * 70, 160, 16, LG, 0.9)
        s.t(430 + i * 70, 164, "班", 8, LG)
    s.t(500, 206, "官属分时更代", 8.5, LG)
    s.t(380, 270, "未殡，哭不绝声——人总要倦", 9.5, LG)
    s.t(380, 306, "君四烛 · 大夫三烛 · 士二烛", 9, BR)
    s.t(380, 348, "把硬规矩落成人办得到的事", 10.5, BR)
    s.save("lj2133a-dai-ku")

def a2134():
    s = S()
    s.t(380, 42, "宾走了，帷才撤", 15, INK)
    s.t(380, 64, "宾出，彻帷：君与大夫之礼", 9.5, LG)
    s.ln(200, 140, 560, 140, LG, 1.1)
    s.ln(220, 140, 220, 270, LG, 1.1)
    s.ln(540, 140, 540, 270, LG, 1.1)
    s.t(380, 168, "帷在此", 8.5, BR)
    s.arr(600, 200, 460, 200, OCH, 1.0)
    s.t(620, 204, "宾出", 8.5, OCH, 'start')
    s.t(380, 300, "士则小敛一毕即彻：礼俭", 9.5, LG)
    s.t(380, 336, "位愈尊，礼愈从容，不赶", 9.5, BR)
    s.t(380, 372, "一开一合，替死者守最后体面", 10.5, BR)
    s.save("lj2134a-che-wei")

def a2135():
    s = S()
    s.t(380, 42, "为了给奔丧的人让位", 15, INK)
    s.t(380, 64, "主人在东，外来者在西，诸妇南乡", 9.5, LG)
    s.t(180, 130, "主人", 9.5, BR)
    s.t(180, 154, "东", 8.5, LG)
    s.t(580, 130, "外来者", 9.5, LG)
    s.t(580, 154, "西（原妇人之位）", 7.5, LG)
    s.rc(330, 118, 100, 56, OCH, 1.0)
    s.t(380, 152, "尸", 9.5, OCH)
    s.ln(200, 176, 330, 176, LG, 0.8, "4,4")
    s.ln(430, 176, 560, 176, LG, 0.8, "4,4")
    s.t(380, 224, "诸妇：本西面东乡，移辟而南乡", 9, BR)
    s.arr(380, 240, 380, 274, LG, 0.9)
    s.t(380, 302, "礼的秩序，常是挪半尺的分寸", 9.5, LG)
    s.t(380, 348, "肯不肯挪半步", 10.5, BR)
    s.save("lj2135a-ku-shi")

for f in (a2126, a2127, a2128, a2129, a2130, a2131, a2132, a2133, a2134, a2135):
    f()
print("ok")
