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

def a2076():
    s = S()
    s.t(380, 42, "位越尊，隔得越久；唯葬即虞同", 15, INK)
    s.t(380, 64, "葬 · 卒哭 · 虞 三事之差", 9.5, LG)
    rows = ((120, "士", "三月葬", "是月卒哭", "三虞"), (210, "大夫", "三月葬", "五月卒哭", "五虞"), (300, "诸侯", "五月葬", "七月卒哭", "七虞"))
    for y, lab, a, b, c in rows:
        s.t(96, y + 4, lab, 10, INK, 'end')
        s.rc(110, y - 12, 120, 26, BR, 1.0)
        s.t(170, y + 4, a, 9, LG)
        s.arr(232, y - 2, 264, y - 2, BR, 0.8)
        s.rc(268, y - 12, 120, 26, OCH, 1.0)
        s.t(328, y + 4, b, 9, OCH)
        s.t(420, y + 4, c, 9, INK, 'start')
    s.t(380, 344, "葬毕即虞：贵贱同然，不忍一日离", 10.5, BR)
    s.save("lj2076a-zang-qi")

def a2077():
    s = S()
    s.t(380, 42, "五事一日，次序有由", 15, INK)
    s.t(380, 64, "吊 · 含 · 襚 · 赗 · 临", 9.5, LG)
    for i, (w1, w2) in enumerate((("吊", "急宣君命"), ("含", "饮食为急"), ("襚", "食后须衣"), ("赗", "衣后车马"), ("临", "君事毕而私礼"))):
        y = 108 + i * 52
        s.rc(140, y, 90, 38, BR, 1.0)
        s.t(185, y + 24, w1, 11, INK)
        s.t(250, y + 24, w2, 9, LG, 'start')
        if i < 4:
            s.arr(232, y + 44, 232, y + 52, BR, 0.8)
    s.ln(400, 96, 400, 352, LINE, 0.8, "5,4")
    s.t(520, 130, "君事→私礼", 9, LG)
    s.t(520, 160, "一日之内毕", 9.5, BR)
    s.save("lj2077a-diao-li")

def a2078():
    s = S()
    s.t(380, 42, "君恩也有刻度", 15, INK)
    s.t(380, 64, "问之数、不食肉、不举乐", 9.5, LG)
    s.rc(110, 110, 240, 100, BR, 1.1)
    s.t(230, 142, "卿大夫", 10.5, INK)
    s.t(230, 166, "问之无筭", 9, OCH)
    s.t(230, 190, "不食肉至葬 · 不举乐至卒哭", 8.5, LG)
    s.rc(420, 110, 240, 100, LG, 1.0, "5,4")
    s.t(540, 142, "士", 10.5, INK)
    s.t(540, 166, "壹问之", 9, LG)
    s.t(540, 190, "不举乐至殡", 8.5, LG)
    s.t(380, 250, "同是君，同是丧，天数不同", 10, BR)
    s.t(380, 300, "礼的厚薄，不靠言语表，靠这些天数", 10.5, LG)
    s.save("lj2078a-jun-wen")

def a2079():
    s = S()
    s.t(380, 42, "等级落在可数的人上", 15, INK)
    s.t(380, 64, "诸侯五百人，大夫三百人", 9.5, LG)
    s.rc(90, 110, 250, 110, BR, 1.2)
    s.t(215, 140, "诸侯", 10, INK)
    s.t(215, 164, "执綍五百人", 9, OCH)
    s.t(215, 188, "綍四 · 司马执铎左右各八", 8.5, LG)
    s.rc(420, 110, 250, 110, LG, 1.0, "5,4")
    s.t(545, 140, "大夫", 10, INK)
    s.t(545, 164, "执引三百人", 9, LG)
    s.t(545, 188, "铎各四 · 御柩以茅", 8.5, LG)
    for x, n in ((215, 4), (545, 2)):
        for i in range(n):
            s.ln(x - 30 + i * 20, 238, x - 30 + i * 20, 262, BR, 1.3)
    s.t(215, 280, "綍 / 引", 8.5, LG)
    s.t(380, 322, "衔枚止喧，铎以号令，羽葆前导", 9.5, LG)
    s.t(380, 352, "礼的等级，到这里变成可数的人", 10.5, BR)
    s.save("lj2079a-sheng-zheng")

def a2080():
    s = S()
    s.t(380, 42, "僭不是抬高自己，是抽掉别人的地", 15, INK)
    s.t(380, 64, "管仲六器，皆越一级", 9.5, LG)
    items = (("镂簋", "天子"), ("朱纮", "天子"), ("山节藻棁", "天子"), ("旅树", "诸侯"), ("反坫", "诸侯"))
    for i, (a, b) in enumerate(items):
        y = 100 + i * 44
        s.t(200, y + 4, a, 9.5, INK, 'end')
        s.ln(220, y, 300, y, BR, 1.0)
        s.t(310, y + 4, b, 8.5, OCH, 'start')
    s.t(520, 140, "贤大夫也", 10, BR)
    s.t(520, 176, "而难为上", 10.5, OCH)
    s.ln(380, 100, 380, 320, LINE, 0.8, "5,4")
    s.t(380, 350, "他把上面的规格用了，上面的人再往上就没处站", 10, BR)
    s.save("lj2080a-guan-zhong")

def a2081():
    s = S()
    s.t(380, 42, "俭到成了别人的标准，也失礼", 15, INK)
    s.t(380, 64, "晏平仲：豚肩不揜豆", 9.5, LG)
    s.cir(250, 200, 62, BR, 1.1)
    s.t(250, 196, "豆", 10, INK)
    s.t(250, 216, "径尺", 8.5, LG)
    s.p("M 316 168 L 420 178 L 420 222 L 316 232", OCH, 1.2)
    s.t(360, 160, "豚肩", 9, OCH)
    s.t(470, 200, "小得盖不住", 9.5, LG, 'start')
    s.t(380, 300, "贤而俭，美也；俭成样子，则下者无处可俭", 10, BR)
    s.t(380, 336, "奢与俭，一旦成了给人看的样子，都失礼", 10.5, LG)
    s.save("lj2081a-yan-ping")

def a2082():
    s = S()
    s.t(380, 42, "让每一层都留出可站的地方", 15, INK)
    s.t(380, 64, "上不僣上，下不偪下", 9.5, LG)
    s.rc(300, 100, 160, 60, BR, 1.2)
    s.t(380, 138, "君", 12, INK)
    s.rc(300, 240, 160, 60, LG, 1.0)
    s.t(380, 278, "下", 11, LG)
    s.arr(380, 168, 380, 232, OCH, 1.2)
    s.ln(360, 196, 400, 212, OCH, 1.4)
    s.ln(400, 196, 360, 212, OCH, 1.4)
    s.t(430, 200, "不偪", 9, OCH, 'start')
    s.arr(380, 232, 380, 236, BR, 0.0)
    s.t(380, 340, "中道不是折中，是两头都不越界", 10.5, BR)
    s.save("lj2082a-bu-jian")

def a2083():
    s = S()
    s.t(380, 42, "例外只给生身之恩", 15, INK)
    s.t(380, 64, "妇人非三年之丧，不逾封而吊", 9.5, LG)
    s.ln(80, 210, 300, 210, LG, 1.6)
    s.ln(460, 210, 680, 210, LG, 1.6)
    s.ln(300, 150, 300, 270, BR, 2.0, "6,5")
    s.ln(460, 150, 460, 270, BR, 2.0, "6,5")
    s.t(300, 290, "封", 9.5, BR)
    s.t(460, 290, "封", 9.5, BR)
    s.t(190, 186, "本国", 9, LG)
    s.t(570, 186, "他国", 9, LG)
    s.t(380, 210, "三年", 9, OCH)
    s.t(380, 232, "乃可", 9, OCH)
    s.t(380, 330, "唯父母之丧得越境，余丧皆止", 10, BR)
    s.save("lj2083a-bu-yu-feng")

def a2084():
    s = S()
    s.t(380, 42, "回去做女儿，不失夫人的位", 15, INK)
    s.t(380, 64, "以诸侯之吊礼；待之若待诸侯", 9.5, LG)
    s.rc(110, 110, 240, 96, BR, 1.1)
    s.t(230, 142, "女儿", 10.5, INK)
    s.t(230, 166, "归奔父母之丧", 9, LG)
    s.t(230, 190, "哭踊髽麻", 8.5, LG)
    s.rc(420, 110, 240, 96, OCH, 1.2)
    s.t(540, 142, "夫人", 10.5, INK)
    s.t(540, 166, "行道车服依吊礼", 9, OCH)
    s.t(540, 190, "主国待若诸侯", 8.5, OCH)
    s.ln(360, 120, 360, 200, LINE, 0.8, "5,4")
    s.t(380, 270, "既降为女以哭，又不降其尊以行", 10, BR)
    s.t(380, 306, "非三年之丧，则不归", 9.5, LG)
    s.t(380, 348, "两条线同时成立，一条也没让", 10.5, BR)
    s.save("lj2084a-fu-ren-gui")

def a2085():
    s = S()
    s.t(380, 42, "亲与宾，就在这几步路里分开", 15, INK)
    s.t(380, 64, "入自闱门，升自侧阶，君在阼", 9.5, LG)
    s.rc(300, 110, 220, 190, BR, 1.2)
    s.t(410, 140, "庙", 10, LG)
    # 闱门：左侧墙开一小口，门前一段侧阶
    s.ln(300, 200, 300, 240, P, 4.0)
    s.ln(300, 200, 300, 240, OCH, 1.4)
    s.t(282, 224, "闱", 8.5, OCH, 'end')
    for i in range(3):
        s.ln(250 + i * 16, 246 + i * 8, 300, 246 + i * 8, LG, 1.0)
    s.t(268, 292, "侧阶", 8.5, OCH)
    # 大门：右侧墙开一口，前一段正阶
    s.ln(520, 200, 520, 240, P, 4.0)
    s.ln(520, 200, 520, 240, LG, 1.4)
    s.t(538, 224, "大", 8.5, LG, 'start')
    for i in range(4):
        s.ln(520, 250 + i * 9, 580, 250 + i * 9, LG, 1.0)
    s.t(560, 292, "正阶", 8.5, LG)
    s.arr(240, 268, 296, 222, OCH, 1.0)
    s.t(210, 260, "夫人", 9, OCH, 'end')
    s.arr(600, 300, 536, 246, LG, 1.0)
    s.t(620, 306, "女宾", 9, LG, 'start')
    s.pt(410, 210, 4, BR)
    s.t(410, 198, "君在阼", 8.5, BR)
    s.t(380, 340, "君在阼，不降阶迎", 9.5, BR)
    s.t(380, 366, "她是父母的女儿，不是来吊的客", 10.5, LG)
    s.save("lj2085a-wei-men")

for f in (a2076, a2077, a2078, a2079, a2080, a2081, a2082, a2083, a2084, a2085):
    f()
print("ok")
