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

def a2056():
    s = S()
    s.t(380, 42, "哀有下限，也有上限", 15, INK)
    s.t(380, 64, "饥而废事非礼，饱而忘哀亦非礼", 9.5, LG)
    s.ln(110, 150, 650, 150, LG, 1.0)
    s.t(110, 138, "饥", 10, BR)
    s.t(650, 138, "饱", 10, BR)
    s.ln(110, 170, 650, 170, LG, 1.0, "4,4")
    s.t(380, 196, "丧食：必充饥", 11, INK)
    s.rc(230, 150, 300, 20, OCH, 1.2)
    s.t(380, 164, "足", 9, OCH)
    for i, (x, a, b) in enumerate(((150, "有疾", "饮酒食肉"), (280, "五十", "不致毁"), (410, "六十", "不毁"), (560, "七十", "饮酒食肉"))):
        s.ln(x, 236, x, 262, BR, 1.0)
        s.t(x, 254, a, 9, BR)
        s.t(x, 276, b, 8.5, LG)
    s.t(380, 320, "皆为疑死：怕哀把人也带走", 10.5, BR)
    s.t(380, 348, "毁而死，君子谓之无子", 11, OCH)
    s.save("lj2056a-sang-shi")

def a2057():
    s = S()
    s.t(380, 42, "免只许在两条路上用", 15, INK)
    s.t(380, 64, "非从柩与反哭，无免於堩", 9.5, LG)
    s.ln(80, 210, 680, 210, LG, 2.0)
    s.ln(80, 210, 120, 210, BR, 2.4)
    s.ln(640, 210, 680, 210, BR, 2.4)
    s.rc(220, 186, 90, 48, OCH, 1.2)
    s.t(265, 200, "从柩", 9.5, OCH)
    s.t(265, 218, "去时免", 8.5, OCH)
    s.rc(450, 186, 90, 48, OCH, 1.2)
    s.t(495, 200, "反哭", 9.5, OCH)
    s.t(495, 218, "还时免", 8.5, OCH)
    s.t(150, 268, "其余出入：皆冠", 10, BR)
    s.arr(150, 282, 265, 240, BR, 0.8)
    s.t(380, 322, "远葬者：路仍冠，至郊乃免", 10, LG)
    s.t(380, 350, "免是代冠：哀到极处，头也得有个交代", 10.5, BR)
    s.save("lj2057a-mian-geng")

def a2058():
    s = S()
    s.t(380, 42, "洗不洗，挂在祭上", 15, INK)
    s.t(380, 64, "非虞、附、练、祥，无沐浴", 9.5, LG)
    s.cir(170, 190, 46, BR, 1.1)
    s.ln(150, 190, 190, 190, OCH, 1.4)
    s.t(170, 258, "一桶水", 9, LG)
    s.ln(250, 190, 320, 190, BR, 1.0)
    s.arr(300, 190, 330, 190, BR, 0.9)
    marks = ((420, "虞"), (490, "祔"), (560, "练"), (630, "祥"))
    s.ln(390, 190, 660, 190, LG, 1.2)
    for x, w in marks:
        s.ln(x, 168, x, 212, BR, 1.4)
        s.t(x, 232, w, 10, BR)
        s.t(x, 154, "沐", 8, OCH)
    s.t(380, 286, "有祭则饰，无祭则粗：洁净也是修饰", 10.5, BR)
    s.t(380, 314, "三年丧虞而沐不栉；祔明日沐而加栉，曰弥自饰", 9.5, LG)
    s.t(380, 348, "同一桶水，洗到哪一步都有分寸", 10.5, OCH)
    s.save("lj2058a-mu-yu")

def a2059():
    s = S()
    s.t(380, 42, "可见人，不可求见人", 15, INK)
    s.t(380, 64, "人请见之则见，不请见人", 9.5, LG)
    s.rc(280, 130, 200, 96, BR, 1.2)
    s.t(380, 160, "重丧者", 10, INK)
    s.t(380, 184, "既葬", 9, LG)
    s.arr(200, 178, 272, 178, BR, 1.0)
    s.t(150, 174, "人来请", 9, OCH)
    s.t(150, 196, "则见", 9.5, BR)
    s.arr(488, 178, 560, 178, LG, 1.0)
    s.ln(548, 166, 572, 190, OCH, 1.6)
    s.ln(548, 190, 572, 166, OCH, 1.6)
    s.t(620, 174, "己往求", 9, LG)
    s.t(620, 196, "不请见", 9, BR)
    s.t(380, 258, "父母之丧：不辟涕泣而见人", 10, BR)
    s.t(380, 300, "小功可请见人；大功不以执挚", 9.5, LG)
    s.t(380, 348, "礼不把人关死，只不许人上门去求", 10.5, BR)
    s.save("lj2059a-jian-ren")

def a2060():
    s = S()
    s.t(380, 42, "服越轻，回来得越早", 15, INK)
    s.t(380, 64, "祥、卒哭、既葬、既殡：一条阶梯", 9.5, LG)
    rows = ((140, 380, "三年", "祥而从政", "二十五月"), (140, 340, "期", "卒哭而从政", "百日"),
            (140, 300, "九月", "既葬而从政", "三月"), (140, 260, "小功缌", "既殡而从政", "既殡"))
    y = 120
    for x, w, a1, b1, c1 in rows:
        s.ln(x, y + 12, x + w, y + 12, BR, 1.0)
        s.rc(x, y, w, 8, OCH, 1.0)
        s.t(x + 60, y - 6, a1, 9.5, INK)
        s.t(x + w + 30, y + 12, b1, 9, BR)
        s.t(x + 62, y + 26, c1, 8, LG)
        y += 44
    s.t(380, 318, "士大夫正礼：期不从政；权礼：卒哭金革无辟", 9.5, LG)
    s.t(380, 344, "哭父母有常声乎？「中路婴儿失其母，何常声之有」", 10, BR)
    s.save("lj2060a-cong-zheng")

def a2061():
    s = S()
    s.t(380, 42, "讳的边界跟着父亲的心走", 15, INK)
    s.t(380, 64, "卒哭而讳：以鬼道事之", 9.5, LG)
    s.rc(230, 120, 300, 56, BR, 1.2)
    s.t(380, 144, "王父母　兄弟　世父叔父　姑姊妹", 9.5, INK)
    s.t(380, 166, "父为之讳，子不敢不从", 8.5, LG)
    s.ln(380, 176, 380, 196, BR, 1.0)
    s.arr(380, 186, 380, 198, BR, 0.8)
    s.rc(120, 200, 170, 56, OCH, 1.0)
    s.t(205, 224, "母之讳：宫中", 9, OCH)
    s.rc(300, 200, 160, 56, OCH, 1.0)
    s.t(380, 224, "妻之讳：其侧", 9, OCH)
    s.rc(470, 200, 170, 56, BR, 1.0)
    s.t(555, 224, "同名从祖昆弟", 9, BR)
    s.t(555, 242, "到处皆讳", 8.5, LG)
    s.t(380, 296, "不是按自己的服算，是按「谁在为谁讳」算", 10.5, BR)
    s.t(380, 330, "孝子闻名心瞿：讳是护心，不只是护口", 10, LG)
    s.save("lj2061a-hui-ming")

def a2062():
    s = S()
    s.t(380, 42, "喜事嵌进哀的节奏里", 15, INK)
    s.t(380, 64, "以丧冠者，虽三年之丧可也", 9.5, LG)
    s.rc(150, 110, 200, 116, BR, 1.2, "6,4")
    s.t(250, 134, "庐次", 9, LG)
    s.rc(180, 146, 140, 34, OCH, 1.2)
    s.t(250, 168, "加冠于此", 9.5, OCH)
    s.arr(358, 168, 396, 168, BR, 1.0)
    s.t(430, 150, "入哭踊", 9.5, BR)
    s.t(430, 172, "三者三＝九踊", 8.5, LG)
    for i in range(3):
        for j in range(3):
            s.pt(478 + j * 26, 174 + i * 26, 3.0, BR)
    s.arr(568, 200, 606, 200, BR, 1.0)
    s.t(650, 204, "乃出", 9.5, BR)
    s.t(380, 290, "冠是成人，丧是凶事：不取消一件，把冠因在丧服上", 10, BR)
    s.t(380, 330, "非其冠月，则待变除卒哭而冠", 9.5, LG)
    s.save("lj2062a-sang-guan")

def a2063():
    s = S()
    s.t(380, 42, "吉礼有三档，越往后越难放", 15, INK)
    s.t(380, 64, "大功之末、小功之末、下殇之小功", 9.5, LG)
    s.rc(140, 130, 130, 150, LG, 1.0)
    s.t(205, 118, "大功之末", 9.5, BR)
    s.t(205, 158, "冠子", 9, INK)
    s.t(205, 182, "嫁子", 9, INK)
    s.rc(310, 110, 130, 170, OCH, 1.0)
    s.t(375, 98, "父小功之末", 9.5, OCH)
    s.t(375, 138, "冠子", 9, INK)
    s.t(375, 162, "嫁子", 9, INK)
    s.t(375, 186, "取妇", 9, OCH)
    s.rc(480, 96, 130, 184, LG, 1.0)
    s.t(545, 84, "己小功卒哭", 9.5, BR)
    s.t(545, 124, "冠", 9, INK)
    s.t(545, 148, "取妻", 9, INK)
    s.rc(620, 60, 40, 220, BR, 1.0, "4,4")
    s.t(640, 50, "下殇", 9, BR)
    s.t(640, 172, "不", 10, OCH)
    s.t(380, 306, "必偕祭乃行：父子同服，才办得成", 10.5, BR)
    s.t(380, 336, "取妇最迟：有酒食之会，涉近欢乐", 9.5, LG)
    s.save("lj2063a-guan-jia")

def a2064():
    s = S()
    s.t(380, 42, "一只袖子的宽窄，就是身份", 15, INK)
    s.t(380, 64, "凡弁绖，其衰侈袂", 9.5, LG)
    s.p("M 150 150 L 250 150 L 250 250 L 150 250", BR, 1.2)
    s.p("M 250 150 L 330 178 L 330 222 L 250 250", BR, 1.2)
    s.t(190, 138, "常服", 9.5, LG)
    s.t(290, 286, "袂 二尺二寸", 9, LG)
    s.p("M 440 130 L 540 130 L 540 270 L 440 270", OCH, 1.2)
    s.p("M 540 130 L 660 158 L 660 242 L 540 270", OCH, 1.2)
    s.t(480, 118, "吊服", 9.5, OCH)
    s.t(610, 306, "袂 三尺三寸", 9, OCH)
    s.t(380, 330, "半而益一：多出的不是布，是「这不是常服」", 10, BR)
    s.t(380, 358, "士不侈，故其礼服称「端」", 9.5, LG)
    s.save("lj2064a-dui-mei")

def a2065():
    s = S()
    s.t(380, 42, "哀还没进门，声音先让开", 15, INK)
    s.t(380, 64, "父、母、妻有服，乐之避有三层", 9.5, LG)
    rings = ((380, 210, 118, "妻：不举于侧"), (380, 210, 84, "母：闻声不举"), (380, 210, 50, "父：不与会"))
    for cx, cy, r, lab in rings:
        s.cir(cx, cy, r, LG, 1.0)
        s.t(cx, cy - r + 14, lab, 8.5, LG)
    s.ln(360, 196, 400, 212, OCH, 1.6)
    s.ln(400, 196, 360, 212, OCH, 1.6)
    s.t(380, 216, "乐", 9, LG)
    s.rc(560, 130, 150, 60, BR, 1.0, "4,4")
    s.t(635, 156, "大功将至", 9.5, BR)
    s.t(635, 176, "先辟琴瑟", 9, OCH)
    s.arr(556, 160, 510, 172, BR, 0.8)
    s.t(380, 350, "不是来了才避，是「将至」就先撤", 10.5, BR)
    s.save("lj2065a-bu-ju-yue")

for f in (a2056, a2057, a2058, a2059, a2060, a2061, a2062, a2063, a2064, a2065):
    f()
print("ok")
