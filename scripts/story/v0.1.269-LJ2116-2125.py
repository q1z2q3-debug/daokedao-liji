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

def a2116():
    s = S()
    s.t(380, 42, "礼到最后，是守住尺寸", 15, INK)
    s.t(380, 64, "韠长三尺，下广二尺，上广一尺", 9.5, LG)
    s.p("M 250 118 L 480 118 L 500 280 L 230 280 Z", BR, 1.2)
    s.ln(250, 138, 480, 138, OCH, 1.0, "5,4")
    s.t(365, 132, "会，去上五寸", 8, OCH)
    s.ln(238, 150, 244, 262, LG, 1.0)
    s.t(212, 210, "纰", 9, LG)
    s.ln(486, 150, 492, 262, LG, 1.0)
    s.t(520, 210, "纯以素", 9, LG)
    s.arr(120, 118, 120, 280, LG, 0.9)
    s.t(94, 200, "三尺", 8.5, LG)
    s.arr(230, 300, 500, 300, LG, 0.9)
    s.t(365, 322, "下广二尺", 8.5, LG)
    s.t(380, 352, "长与绅齐，下广上狭象天地之数", 9, LG)
    s.save("lj2116a-bi-san-chi")

def a2117():
    s = S()
    s.t(380, 42, "人生最后一段，先扫一遍地", 15, INK)
    s.t(380, 64, "疾病，外内皆埽", 9.5, LG)
    s.rc(150, 110, 460, 160, LG, 1.1)
    s.t(380, 100, "内", 8.5, LG)
    s.ln(150, 110, 150, 270, LG, 1.1)
    s.t(196, 148, "屋", 9, LG)
    s.t(370, 148, "室", 9, LG)
    s.t(560, 148, "庭", 9, LG)
    s.ln(170, 200, 590, 200, LINE, 1.0, "3,7")
    s.ln(170, 226, 590, 226, LINE, 1.0, "3,7")
    s.t(380, 216, "外内皆埽", 10, BR)
    s.ln(300, 270, 300, 300, BR, 1.0)
    s.arr(300, 300, 300, 330, BR, 0.9)
    s.t(380, 312, "宾客来问病", 8.5, BR)
    s.t(380, 372, "扫给来的人，不是给自己", 10.5, BR)
    s.save("lj2117a-ji-bing")

def a2118():
    s = S()
    s.t(380, 42, "减到只剩一身朝服", 15, INK)
    s.t(380, 64, "彻县 · 废床 · 彻亵衣 ／ 加新衣 · 属纩", 9.5, LG)
    s.t(200, 116, "去", 11, OCH)
    s.t(545, 116, "加", 11, BR)
    s.ln(380, 100, 380, 320, LINE, 0.9, "5,4")
    for i, lab in enumerate(("彻县", "废床", "彻亵衣")):
        s.t(200, 156 + i * 42, lab, 9.5, LG)
    for i, lab in enumerate(("加新衣", "属纩")):
        s.t(545, 156 + i * 42, lab, 9.5, LG)
    s.rc(420, 236, 250, 62, BR, 1.0)
    s.t(545, 262, "朝服 · 终於正", 9, BR)
    s.t(545, 284, "四人持其手足", 8, LG)
    s.t(380, 344, "减到只剩一身正服，把这一口气候得郑重", 10, BR)
    s.save("lj2118a-shu-kuang")

def a2119():
    s = S()
    s.t(380, 42, "最后一处，不许将就", 15, INK)
    s.t(380, 64, "卒于路寝 · 适寝 · 下室 · 寝", 9.5, LG)
    for i, (lab, sub) in enumerate((("路寝", "君 · 夫人"), ("适寝", "大夫 · 世妇"), ("下室", "内子未命"), ("寝", "士 · 士妻"))):
        y = 108 + i * 58
        s.rc(230, y, 130, 44, BR if i < 2 else OCH, 1.0)
        s.t(295, y + 28, lab, 10, INK)
        s.t(380, y + 28, sub, 8.5, LG, 'start')
    s.arr(295, 152, 295, 166, LG, 0)
    s.t(380, 350, "未命者先死下室，小敛后迁回正寝", 9, BR)
    s.t(380, 380, "一生可将就，最后一处不许", 10.5, BR)
    s.save("lj2119a-lu-qin")

def a2120():
    s = S()
    s.t(380, 42, "先搭梯子，再喊魂", 15, INK)
    s.t(380, 64, "有林麓则虞人设阶，无林麓则狄人设阶", 9.5, LG)
    s.ln(190, 260, 300, 130, BR, 1.3)
    s.ln(230, 260, 340, 130, BR, 1.3)
    for i in range(6):
        s.ln(206 + i * 13, 236 - i * 21, 246 + i * 13, 236 - i * 21, LG, 0.9)
    s.t(300, 132, "屋", 9, LG)
    s.t(150, 280, "阶", 9, LG)
    s.t(150, 148, "有林麓", 8.5, OCH)
    s.t(150, 172, "虞人", 9, OCH)
    s.t(580, 148, "无林麓", 8.5, LG)
    s.t(580, 172, "狄人", 9, LG)
    s.arr(240, 160, 190, 172, LG, 0.8)
    s.arr(520, 160, 330, 176, LG, 0.8)
    s.t(380, 300, "招魂的第一件事，是搭一架能上去的梯子", 9.5, BR)
    s.t(380, 356, "礼先把具备好，才让人去喊", 10.5, BR)
    s.save("lj2120a-she-jie")

def a2121():
    s = S()
    s.t(380, 42, "上屋喊三声，低头下来", 15, INK)
    s.t(380, 64, "升自东荣 · 中屋履危 · 北面三号 · 降自西北荣", 9.5, LG)
    s.p("M 110 272 L 380 128 L 650 272", BR, 1.4)
    s.ln(110, 272, 650, 272, LG, 0.9)
    s.pt(110, 272, 4.5, BR)
    s.pt(380, 128, 5, OCH)
    s.pt(650, 272, 4.5, LG)
    s.t(96, 296, "东荣：升", 8.5, BR, 'end')
    s.t(380, 112, "履危：北面三号", 8.5, OCH)
    s.t(674, 296, "西北荣：降", 8.5, LG, 'start')
    s.t(380, 318, "一号于上 · 一号于下 · 一号于中", 9.5, LG)
    s.t(380, 348, "上中下都问遍，才低头", 9.5, BR)
    s.t(380, 380, "站在屋脊上，把能问的地方都问了", 10.5, BR)
    s.save("lj2121a-xiao-chen-fu")

def a2122():
    s = S()
    s.t(380, 42, "不给人添不祥", 15, INK)
    s.t(380, 64, "公馆复，私馆不复；在野升乘车之左毂", 9.5, LG)
    s.rc(120, 120, 150, 76, BR, 1.0)
    s.t(195, 148, "公馆", 9.5, INK)
    s.t(195, 172, "复", 9, BR)
    s.rc(320, 120, 150, 76, LG, 1.0, "5,4")
    s.t(395, 148, "私馆", 9.5, INK)
    s.t(395, 172, "不复", 9, LG)
    s.rc(520, 120, 150, 76, OCH, 1.0)
    s.t(595, 148, "在野", 9.5, INK)
    s.t(595, 172, "升左毂", 8.5, OCH)
    s.t(380, 236, "私馆不复，是不把凶事栽在主人头上", 9.5, BR)
    s.t(380, 276, "死在野外无屋，就踏自己的车", 9, LG)
    s.t(380, 340, "礼的体贴，有时表现为不做", 10.5, BR)
    s.save("lj2122a-wei-bin")

def a2123():
    s = S()
    s.t(380, 42, "先哭，再上屋喊", 15, INK)
    s.t(380, 64, "复衣不以衣尸 · 妇人复不以袡 · 男称名女称字", 9.5, LG)
    for i, lab in enumerate(("复衣不入敛", "袡非事神之衣", "男称名 · 女称字", "哭在复先")):
        x = 130 + (i % 2) * 270
        y = 120 + (i // 2) * 96
        s.rc(x, y, 230, 62, BR if i < 2 else OCH, 1.0)
        s.t(x + 115, y + 38, lab, 9.5, INK)
    s.line = None
    s.t(380, 316, "复者庶其生：正因盼他活，这些衣才不能当死人的用", 9, LG)
    s.t(380, 358, "气一绝，先让人哭，再上屋去喊", 10.5, BR)
    s.save("lj2123a-fu-yi")

def a2124():
    s = S()
    s.t(380, 42, "八个字，三种声", 15, INK)
    s.t(380, 64, "主人啼 · 兄弟哭 · 妇人哭踊", 9.5, LG)
    for i, (lab, sub) in enumerate((("主人", "啼 · 呜咽不成声"), ("兄弟", "哭 · 有声"), ("妇人", "哭踊 · 连身带脚"))):
        x = 120 + i * 180
        s.cir(x + 80, 180, 46, BR if i == 0 else LG, 1.1)
        s.t(x + 80, 174, lab, 9.5, INK)
        s.t(x + 80, 196, sub, 7.5, LG)
    s.ln(80, 250, 680, 250, LINE, 1.0, "5,4")
    s.t(380, 282, "哀的形状由距离定，不由比较定", 9.5, BR)
    s.t(380, 318, "注：若婴儿中路失母，能勿啼乎", 8.5, LG)
    s.t(380, 360, "不是谁更孝，是谁离得更近", 10.5, BR)
    s.save("lj2124a-shi-zu")

def a2125():
    s = S()
    s.t(380, 42, "先把位置定死，人才知道往哪儿哭", 15, INK)
    s.t(380, 64, "既正尸：男东女西，尊者坐，卑者立", 9.5, LG)
    s.rc(330, 106, 100, 46, OCH, 1.0)
    s.t(380, 134, "尸 · 南首", 8.5, OCH)
    s.rc(150, 106, 150, 46, BR, 0.9)
    s.t(225, 134, "子坐", 9, BR)
    s.rc(480, 106, 150, 46, LG, 0.9)
    s.t(555, 134, "夫人坐", 9, LG)
    s.t(225, 180, "卿 · 大夫 · 父兄 · 子姓 立", 7.5, LG)
    s.t(555, 180, "内命妇 · 姑姊妹 · 子姓 立", 7.5, LG)
    s.rc(250, 202, 260, 52, LG, 0.9, "5,4")
    s.t(380, 232, "有司 · 庶士 哭于堂下，北面", 8, LG)
    s.t(380, 290, "妇人无堂下之位，一概在堂上", 9, BR)
    s.t(380, 340, "最乱的时候先定座次，这是丧礼的定力", 10, BR)
    s.save("lj2125a-ji-zheng-shi")

for f in (a2116, a2117, a2118, a2119, a2120, a2121, a2122, a2123, a2124, a2125):
    f()
print("ok")
