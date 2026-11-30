# -*- coding: utf-8 -*-
"""v0.1.150 批（LJ1261-LJ1269）图一·故事图"""
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"


class S:
    def __init__(self):
        self.b = ['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>' % (P, BR),
                  '<line x1="40" y1="330" x2="720" y2="330" stroke="%s" stroke-width="1.1"/>' % BR]

    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, c, w, d))

    def rc(self, x, y, w, h, c=INK, sw=1.1):
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, c, sw))

    def dot(self, x, y, r=3.0, c=INK):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c))

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x, y, size, c, anchor, FONT, s))

    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1, y1, x2, y2, c, w)
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L
        k = 7
        self.ln(x2, y2, x2 - ux * k + uy * k * 0.5, y2 - uy * k - ux * k * 0.5, c, w)
        self.ln(x2, y2, x2 - ux * k - uy * k * 0.5, y2 - uy * k + ux * k * 0.5, c, w)

    def ring(self, x, y, r=8, c=INK, sw=1.1):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, c, sw))

    def path(self, d, c=INK, w=1.4):
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (d, c, w))

    def save(self, key):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n"
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(svg)


def f1261a():
    s = S()
    s.t(380, 56, "公庶子生：母见君，摈者抱子", 15, INK)
    s.t(380, 84, "君尊，虽妾不抱子", 10, LG)
    s.rc(120, 110, 180, 140, INK, 1.1)
    s.t(210, 136, "君", 12, INK)
    s.t(210, 168, "受见・命名", 9, LG)
    s.t(210, 210, "有赐者自名", 9, BR)
    s.rc(470, 110, 180, 140, BR, 1.0)
    s.t(560, 136, "妾・庶子之母", 9, BR)
    s.t(560, 166, "沐浴・朝服", 9, LG)
    s.t(560, 210, "不抱子", 9, LG)
    s.ring(380, 200, 26, OCH, 1.1)
    s.t(380, 204, "子", 10, OCH)
    s.t(380, 166, "摈者抱之", 8, LG)
    s.arr(352, 200, 306, 200, BR, 0.9)
    s.arr(466, 214, 410, 206, LG, 0.7)
    s.t(380, 300, "有赐者君自名，众子使有司名", 9, BR)
    s.t(380, 320, "抱的人不定，名的人才有分量", 9, LG)
    s.save("lj1261a-gong-shu-zi")


def f1262a():
    s = S()
    s.t(380, 56, "庶人无侧室：夫出居群室", 15, INK)
    s.t(380, 84, "让的是自己的正寝", 10, LG)
    s.rc(160, 110, 210, 150, INK, 1.1)
    s.t(265, 134, "夫之寝", 10, INK)
    s.t(265, 170, "妻将生子", 9, LG)
    s.t(265, 200, "居此", 9, BR)
    s.rc(440, 110, 170, 150, BR, 1.0)
    s.t(525, 134, "群室", 10, BR)
    s.t(525, 170, "夫出居", 9, LG)
    s.t(525, 200, "避之", 9, LG)
    s.arr(410, 186, 436, 186, BR, 1.0)
    s.t(380, 296, "问：日再问　见：执右手・咳名・有辞", 9, BR)
    s.t(380, 318, "「无以异」三字，是礼的底线", 9, LG)
    s.save("lj1262a-chu-ju")


def f1263a():
    s = S()
    s.t(380, 56, "孙见祖：祖亦名之，无辞", 15, INK)
    s.t(380, 84, "名可给，辞不可给", 10, LG)
    s.rc(290, 100, 180, 50, BR, 1.0)
    s.t(380, 130, "祖", 11, BR)
    s.rc(140, 190, 160, 46, INK, 1.0)
    s.t(220, 218, "父", 10, INK)
    s.rc(460, 190, 160, 46, INK, 1.0)
    s.t(540, 218, "孙", 10, INK)
    s.arr(300, 152, 250, 186, BR, 0.9)
    s.arr(460, 152, 510, 186, BR, 0.9)
    s.ln(300, 213, 456, 213, LG, 0.7, "4 3")
    s.t(380, 236, "父在", 8, LG)
    s.t(380, 286, "执右手・咳名皆同，唯省钦有帅・记有成", 9, BR)
    s.t(380, 310, "辞随传重而来：适孙有，庶孙无", 9, LG)
    s.save("lj1263a-sun-jian-zu")


def f1264a():
    s = S()
    s.t(380, 56, "食子者三年而出", 15, INK)
    s.t(380, 84, "亲可借，情不可久占", 10, LG)
    s.rc(120, 110, 190, 130, INK, 1.0)
    s.t(215, 136, "食子者", 10, INK)
    s.t(215, 168, "士妻・大夫之妾", 8, LG)
    s.t(215, 198, "食国君之子", 9, BR)
    s.arr(314, 172, 372, 172, BR, 1.0)
    s.rc(376, 110, 150, 130, BR, 1.0)
    s.t(451, 140, "三年", 11, BR)
    s.t(451, 176, "出归其家", 9, LG)
    s.arr(530, 172, 588, 172, BR, 1.0)
    s.rc(592, 110, 150, 130, OCH, 1.0)
    s.t(667, 140, "见公宫", 10, OCH)
    s.t(667, 176, "则劬・劳赐", 9, LG)
    s.t(380, 286, "大夫之子有食母；士之妻自养其子", 9, BR)
    s.t(380, 310, "礼的等差，有时表现为「不用」", 9, LG)
    s.save("lj1264a-shi-zi-zhe")


def f1265a():
    s = S()
    s.t(380, 56, "均而见，与未食已食", 15, INK)
    s.t(380, 84, "同时者齐见，轻重仍分", 10, LG)
    s.rc(110, 116, 300, 78, INK, 1.0)
    s.t(260, 142, "命士・大夫：旬（均）而见", 10, INK)
    s.t(260, 172, "适妾同生，以生先后为次", 9, LG)
    s.rc(430, 104, 290, 44, OCH, 1.0)
    s.t(575, 132, "未食而见冢子：执右手", 9, OCH)
    s.rc(430, 168, 290, 44, BR, 1.0)
    s.t(575, 196, "已食而见适庶：循其首", 9, BR)
    s.t(380, 292, "一为托付，一为疼爱，同一双手", 9, LG)
    s.t(380, 316, "急正缓庶：先后之差，比牲牢之差更难改", 9, BR)
    s.save("lj1265a-jun-er-jian")


def f1266a():
    s = S()
    s.t(380, 56, "教自能食始：三事", 15, INK)
    s.t(380, 84, "礼的第一课，是不碍着别人", 10, LG)
    s.ring(250, 200, 46, INK, 1.1)
    s.t(250, 198, "食", 12, INK)
    s.t(250, 222, "右手", 9, BR)
    s.t(110, 206, "共器不碍人", 9, LG, 'start')
    s.rc(360, 160, 120, 40, BR, 1.0)
    s.t(420, 186, "唯 / 俞", 10, BR)
    s.t(420, 218, "应诺之声", 8, LG)
    s.rc(360, 244, 120, 40, OCH, 1.0)
    s.t(420, 270, "鞶革 / 鞶丝", 9, OCH)
    s.t(420, 300, "佩物见质", 8, LG)
    s.t(600, 206, "韦刚・缯柔", 9, LG, 'start')
    s.t(380, 316, "教不在学堂始，在第一次伸手取食时始", 9, LG)
    s.save("lj1266a-jiao-you-shou")


def f1267a():
    s = S()
    s.t(380, 56, "六至九：四年四级", 15, INK)
    s.t(380, 84, "先给尺子，次立界限，次定次序，终知时", 10, LG)
    rows = [("六岁", "数与方名", INK), ("七岁", "不同席・不共食", BR),
            ("八岁", "后长者・教让", BR), ("九岁", "数日（朔望六甲）", OCH)]
    for i, (a, b, c) in enumerate(rows):
        y = 108 + i * 44
        s.rc(210, y, 80, 32, c, 0.9)
        s.t(250, y + 21, a, 9, c)
        s.rc(300, y, 210, 32, LG, 0.8)
        s.t(405, y + 21, b, 9, LG)
    s.t(380, 300, "让不是一句话，是三个动作", 9, BR)
    s.t(380, 322, "六岁知数，九岁知时", 9, LG)
    s.save("lj1267a-si-ji")


def f1268a():
    s = S()
    s.t(380, 56, "男子一生之节", 15, INK)
    s.t(380, 84, "能学则学，可仕则仕，可退则退", 10, LG)
    pts = [("十", "就外傅"), ("十三", "乐・诗・勺"), ("二十", "冠・学礼"),
           ("三十", "有室"), ("四十", "始仕"), ("七十", "致事")]
    for i, (a, b) in enumerate(pts):
        x = 80 + i * 112
        s.ring(x, 190, 5, OCH if i in (0, 5) else INK, 1.0)
        s.t(x, 172, a, 10, OCH if i in (0, 5) else INK)
        s.t(x, 216, b, 8, LG)
    s.ln(96, 190, 624, 190, BR, 1.0)
    s.t(380, 268, "衣不帛以护其体；舞与射御以强其身", 9, LG)
    s.t(380, 294, "博学不教，内而不出：未成不为人谋", 9, BR)
    s.t(380, 318, "凡男拜，尚左手", 9, LG)
    s.save("lj1268a-yi-sheng-zhi-jie")


def f1269a():
    s = S()
    s.t(380, 56, "女子之序：内教与嫁时", 15, INK)
    s.t(380, 84, "教之所不在外，则在外者不教", 10, LG)
    s.rc(120, 110, 250, 140, INK, 1.0)
    s.t(245, 136, "十年不出・姆教", 10, INK)
    s.t(245, 166, "婉・娩・听从", 9, LG)
    s.t(245, 194, "麻枲・丝茧・织纴", 9, LG)
    s.t(245, 222, "观祭・纳酒浆笾豆", 9, BR)
    s.arr(380, 170, 430, 170, BR, 1.0)
    s.rc(434, 110, 120, 60, BR, 1.0)
    s.t(494, 134, "十五", 10, BR)
    s.t(494, 158, "而笄", 9, LG)
    s.rc(434, 190, 120, 60, OCH, 1.0)
    s.t(494, 214, "二十", 10, OCH)
    s.t(494, 238, "而嫁", 9, LG)
    s.t(380, 292, "聘则为妻，奔则为妾：名由礼定", 9, BR)
    s.t(380, 316, "凡女拜，尚右手", 9, LG)
    s.save("lj1269a-nv-zi-zhi-xu")


for fn in (f1261a, f1262a, f1263a, f1264a, f1265a, f1266a, f1267a, f1268a, f1269a):
    fn()
print("done 9 story 150")
