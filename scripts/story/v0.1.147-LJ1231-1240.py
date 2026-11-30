# -*- coding: utf-8 -*-
"""v0.1.147 批（LJ1231-LJ1240）图一·故事图"""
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

    def ring(self, x, y, r=8, c=INK, sw=1.1):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, c, sw))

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

    def save(self, key):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n"
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(svg)


def f1231a():
    s = S()
    s.t(380, 56, "淳熬：煎・加・沃", 15, INK)
    s.t(380, 84, "浇上去不算，要渗进去", 10, LG)
    steps = [("煎醢", 150), ("加于饭上", 320), ("沃之以膏", 490)]
    for a, x in steps:
        s.rc(x, 128, 120, 52, INK, 1.0)
        s.t(x + 60, 160, a, 10, INK)
    s.arr(272, 154, 316, 154, BR, 1.0)
    s.arr(442, 154, 486, 154, BR, 1.0)
    # 渗入：点从膏入饭
    for i in range(4):
        s.dot(500 + i * 16, 200 + i * 10, 2.2, OCH)
    s.t(556, 244, "使味相湛渍", 9, OCH, 'start')
    s.t(380, 286, "陆稻之饭　恐其味薄　更沃以膏", 9, BR)
    s.t(380, 316, "名从做法来，不从材料来", 9, LG)
    s.save("lj1231a-chun-ao")


def f1232a():
    s = S()
    s.t(380, 56, "淳毋：一模一样的第二珍", 15, INK)
    s.t(380, 84, "毋读曰模——不是不要，是照样", 10, LG)
    s.rc(80, 116, 280, 152, INK, 1.0)
    s.t(220, 142, "淳熬", 11, INK)
    s.t(220, 172, "煎醢・沃膏", 9, LG)
    s.t(220, 206, "陆稻", 10, BR)
    s.rc(400, 116, 280, 152, OCH, 1.0)
    s.t(540, 142, "淳毋", 11, OCH)
    s.t(540, 172, "煎醢・沃膏", 9, LG)
    s.t(540, 206, "黍", 10, OCH)
    s.t(380, 292, "用黍为异，余皆同", 9, BR)
    s.t(380, 310, "不言陆者：黍皆在陆，无在水之嫌", 8, LG)
    s.save("lj1232a-chun-wu")


def f1233a():
    s = S()
    s.t(380, 56, "炮：包・涂・烧・剥・摩", 15, INK)
    s.t(380, 84, "以泥烧为名", 10, LG)
    s.rc(230, 112, 300, 120, BR, 1.4)
    s.t(380, 136, "泥（墐涂，掺穰草）", 8, LG)
    s.rc(268, 148, 224, 76, INK, 1.0)
    s.t(380, 170, "萑（芦草）", 8, LG)
    s.rc(310, 176, 140, 40, OCH, 1.0)
    s.t(380, 200, "豚・实枣于腹", 9, OCH)
    s.t(380, 254, "涂皆干　→　擘之　→　濯手摩之，去其皽", 9, BR)
    s.t(380, 292, "将读为牂（牡羊）　谨读为墐（穰草之泥）", 9, LG)
    s.t(380, 316, "泥干即肉熟，火候有可看的标志", 9, LG)
    s.save("lj1233a-pao")


def f1234a():
    s = S()
    s.t(380, 56, "膏必灭之，汤毋灭鼎", 15, INK)
    s.t(380, 84, "三日三夜毋绝火", 10, LG)
    s.rc(180, 112, 170, 120, INK, 1.0)
    s.t(265, 140, "钜镬（汤）", 9, INK)
    s.rc(215, 152, 100, 68, OCH, 1.2)
    s.t(265, 186, "小鼎・芗脯", 9, OCH)
    s.t(265, 208, "汤不没鼎", 8, LG)
    s.t(430, 150, "豚：全", 9, BR, 'start')
    s.t(430, 174, "羊：解析", 9, BR, 'start')
    s.t(430, 206, "敷稻粥于外", 9, LG, 'start')
    # 三刻
    for i in range(3):
        s.ln(200 + i * 46, 252, 200 + i * 46, 282, INK, 1.4)
    s.t(200, 300, "三日三夜", 9, BR)
    s.t(380, 252, "调以醯醢在其后", 9, LG)
    s.t(380, 316, "时间是配方的一部分", 9, OCH)
    s.save("lj1234a-san-ri")


def f1235a():
    s = S()
    s.t(380, 56, "捣珍：必脄", 15, INK)
    s.t(380, 84, "取材先取美处", 10, LG)
    for i, m in enumerate(["牛", "羊", "麋", "鹿", "麕"]):
        x = 110 + i * 66
        s.rc(x, 118, 46, 40, INK, 0.9)
        s.t(x + 23, 144, m, 9, INK)
    s.t(380, 182, "皆取脊侧之脄　每物与牛若一", 9, BR)
    s.ln(70, 206, 690, 206, LG, 0.8, "6 4")
    acts = [("捶・反侧", 130), ("去饵（筋腱）", 300), ("熟出・去皽", 470)]
    for a, x in acts:
        s.t(x, 240, a, 9, INK)
    s.arr(216, 232, 292, 232, BR, 0.8)
    s.arr(410, 232, 462, 232, BR, 0.8)
    s.t(380, 286, "柔其肉：以汁和之", 10, OCH)
    s.t(380, 316, "去硬，才谈得上柔", 9, LG)
    s.save("lj1235a-dao-zhen")


def f1236a():
    s = S()
    s.t(380, 56, "渍：切・浸・蘸", 15, INK)
    s.t(380, 84, "生的东西不靠火，靠酒", 10, LG)
    s.rc(120, 120, 150, 90, INK, 1.0)
    s.t(195, 148, "新杀牛肉", 9, INK)
    s.t(195, 174, "薄切・绝理", 8, LG)
    s.arr(274, 165, 316, 165, BR, 1.0)
    s.rc(320, 120, 140, 90, OCH, 1.0)
    s.t(390, 148, "美酒", 9, OCH)
    s.t(390, 174, "期朝", 8, LG)
    s.arr(464, 165, 506, 165, BR, 1.0)
    s.rc(510, 120, 140, 90, INK, 1.0)
    s.t(580, 148, "蘸食", 9, INK)
    s.t(580, 174, "醢／醯／醷", 8, LG)
    s.t(380, 246, "鲜是前提　刀有方向　时有限", 9, BR)
    s.t(380, 286, "酒兼调味与制生", 9, LG)
    s.t(380, 316, "礼给自由，但只在「这三样之内」", 9, OCH)
    s.save("lj1236a-zi")


def f1237a():
    s = S()
    s.t(380, 56, "为熬：一法两吃", 15, INK)
    s.t(380, 84, "注云「人自由也」", 10, LG)
    s.rc(120, 112, 200, 44, INK, 1.0)
    s.t(220, 140, "捶・去皽・布肉", 9, INK)
    s.rc(360, 112, 200, 44, INK, 1.0)
    s.t(460, 140, "屑桂姜・洒・盐", 9, INK)
    s.rc(600, 112, 80, 44, OCH, 1.0)
    s.t(640, 140, "干", 9, OCH)
    s.arr(322, 134, 356, 134, BR, 0.9)
    s.arr(562, 134, 596, 134, BR, 0.9)
    s.rc(140, 208, 200, 70, OCH, 1.0)
    s.t(240, 236, "濡：释而煎以醢", 9, OCH)
    s.rc(420, 208, 200, 70, INK, 1.0)
    s.t(520, 236, "干：捶而食", 9, INK)
    s.t(380, 300, "施羊、麋、鹿、麕皆如牛羊", 9, BR)
    s.t(380, 316, "一法可移于数物", 9, LG)
    s.save("lj1237a-ao")


def f1238a():
    s = S()
    s.t(380, 56, "糁：米二肉一", 15, INK)
    s.t(380, 84, "礼的味，常常是算出来的", 10, LG)
    for i, m in enumerate(["牛", "羊", "豕"]):
        x = 120 + i * 46
        s.rc(x, 122, 38, 34, INK, 0.9)
        s.t(x + 19, 144, m, 9, INK)
    s.t(268, 144, "三如一", 9, BR, 'start')
    # 比例：米二 肉一
    for i in range(2):
        s.rc(140 + i * 56, 196, 50, 34, BR, 1.0)
        s.t(165 + i * 56, 218, "米", 9, BR)
    s.rc(268, 196, 50, 34, OCH, 1.0)
    s.t(293, 218, "肉", 9, OCH)
    s.t(360, 218, "＝ 二 比 一", 9, LG, 'start')
    s.t(380, 268, "小切・合以为饵・煎之", 9, INK)
    s.t(380, 300, "三牲在这道菜里是平的", 9, LG)
    s.t(380, 316, "比例是配方，也是口感", 9, OCH)
    s.save("lj1238a-san")


def f1239a():
    s = S()
    s.t(380, 56, "肝膋：以脂裹肝", 15, INK)
    s.t(380, 84, "外焦是内熟的标志", 10, LG)
    s.ring(380, 180, 66, OCH, 1.6)
    s.t(380, 152, "膋（肠间脂）", 8, OCH)
    s.ring(380, 186, 26, INK, 1.2)
    s.t(380, 190, "狗肝", 9, INK)
    s.t(380, 262, "濡炙之　举燋其膋", 9, BR)
    s.t(380, 292, "不蓼——该省的要写出来", 9, LG)
    s.t(380, 316, "取于同体，用为一体", 9, LG)
    s.save("lj1239a-gan-liao")


def f1240a():
    s = S()
    s.t(380, 56, "酏当从餰", 15, INK)
    s.t(380, 84, "名不正，则法不明", 10, LG)
    s.rc(150, 126, 160, 80, INK, 1.0)
    s.t(230, 154, "稻米・糔溲", 9, INK)
    s.t(230, 180, "拌水", 8, LG)
    s.rc(360, 126, 160, 80, OCH, 1.0)
    s.t(440, 154, "狼臅膏", 9, OCH)
    s.t(440, 180, "臆中脂，小切", 8, LG)
    s.arr(314, 166, 356, 166, BR, 1.0)
    s.rc(310, 226, 300, 40, BR, 1.0)
    s.t(460, 252, "同煮为餰（稠食）", 9, BR)
    s.t(380, 300, "似今之膏饘——郑以今物释古", 9, LG)
    s.t(380, 316, "酏是粥，非膏煎稻米", 9, LG)
    s.save("lj1240a-zhou")


for fn in (f1231a, f1232a, f1233a, f1234a, f1235a,
           f1236a, f1237a, f1238a, f1239a, f1240a):
    fn()
print("done 10 story 147")
