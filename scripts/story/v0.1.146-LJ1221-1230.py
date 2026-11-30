# -*- coding: utf-8 -*-
"""v0.1.146 批（LJ1221-LJ1230）图一·故事图"""
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "book", "story")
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
        s = 7
        self.ln(x2, y2, x2 - ux * s + uy * s * 0.5, y2 - uy * s - ux * s * 0.5, c, w)
        self.ln(x2, y2, x2 - ux * s - uy * s * 0.5, y2 - uy * s + ux * s * 0.5, c, w)

    def save(self, key):
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n"
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(svg)


def f1221a():
    s = S()
    s.t(380, 56, "燕食所加庶羞：三十一物", 15, INK)
    s.t(380, 84, "切法一变，就换一个名字", 10, LG)
    groups = [("肉", ["脩", "脯", "豕", "麋", "麕"], 96),
              ("禽", ["雉", "兔", "爵", "鴽"], 214),
              ("虫", ["蜩", "范"], 332),
              ("果木", ["芝", "栭", "菱", "椇", "枣", "栗"], 396),
              ("味", ["姜", "桂"], 556)]
    for name, items, x0 in groups:
        s.t(x0 + 26, 120, name, 9, LG)
        for i, it in enumerate(items):
            x = x0 + i * 20
            s.rc(x, 132, 20, 46, INK, 0.8)
            s.t(x + 10, 160, it, 7, INK)
    s.t(380, 210, "枣・栗・榛・柿・瓜・桃・李・梅・杏・柤・梨（十一）", 9, LG)
    s.ln(60, 232, 700, 232, LG, 0.8, "6 4")
    s.t(380, 264, "脩捶治　脯直干　轩藿叶大切", 9, BR)
    s.t(380, 292, "天子羞百二十品", 9, LG)
    s.t(380, 316, "记者不能次录——注家自认不全", 9, OCH)
    s.save("lj1221a-san-shi-yi")


def f1222a():
    s = S()
    s.t(380, 56, "燕食之等：不两设", 15, INK)
    s.t(380, 84, "等差在「删去重复的那一样」", 10, LG)
    rows = [("大夫", "有脍无脯　有脯无脍", 120), ("士", "不贰羹胾", 190), ("庶人耆老", "不徒食（必有肉）", 260)]
    for a, b, y in rows:
        s.t(150, y + 22, a, 11, INK, 'end')
        s.rc(170, y, 150, 44, INK, 1.0)
        s.t(245, y + 27, b, 8, LG)
    s.t(380, 316, "尊卑差也　—　礼的节制，删重复而不减必需", 9, BR)
    s.save("lj1222a-yan-shi")


def f1223a():
    s = S()
    s.t(380, 56, "调和之宜：两条坐标", 15, INK)
    s.t(380, 84, "一条随时，一条随物", 10, LG)
    # 上：时
    s.ln(90, 130, 670, 130, INK, 1.0)
    s.t(120, 122, "时", 9, LG)
    s.t(250, 156, "春", 10, INK)
    s.t(430, 156, "秋", 10, INK)
    s.t(250, 182, "脍用葱", 8, BR)
    s.t(430, 182, "脍用芥", 8, BR)
    s.t(250, 206, "豚用韭", 8, BR)
    s.t(430, 206, "豚用蓼", 8, BR)
    # 下：物
    s.ln(90, 240, 670, 240, LG, 0.9, "4 4")
    pairs = [("脂", "葱", 130, 268), ("膏", "薤", 240, 268), ("三牲", "藙", 350, 268), ("家畜", "醯", 460, 268)]
    s.t(570, 268, "野兽", 9, INK)
    s.arr(600, 264, 620, 264, BR, 0.8)
    s.t(636, 268, "梅", 9, OCH)
    for a, b, x, y in pairs:
        s.t(x, y, a, 9, INK)
        s.arr(x + 26, y - 4, x + 52, y - 4, BR, 0.8)
        s.t(x + 70, y, b, 9, BR)
    s.t(380, 316, "鲂鱮烝・雏烧・雉：用苏荏，无蓼", 9, LG)
    s.save("lj1223a-tiao-he")


def f1224a():
    s = S()
    s.t(380, 56, "去害与治择", 15, INK)
    s.t(380, 84, "先说不吃什么，再说怎么治", 10, LG)
    s.rc(70, 108, 300, 190, INK, 1.0)
    s.t(220, 132, "去（不利人）", 10, INK)
    items = ["狼肠", "狗肾", "狸脊", "兔尻", "狐首", "豚脑", "鱼乙", "鳖丑"]
    for i, it in enumerate(items):
        x = 92 + (i % 4) * 68
        y = 158 + (i // 4) * 46
        s.rc(x, y, 58, 32, INK, 0.8)
        s.t(x + 29, y + 21, it, 8, INK)
    s.rc(400, 108, 300, 190, OCH, 1.0)
    s.t(550, 132, "择（治择之名）", 10, OCH)
    acts = [("肉", "脱"), ("鱼", "作"), ("枣", "新"), ("栗", "撰"), ("桃", "胆"), ("梨", "攒")]
    for i, (a, b) in enumerate(acts):
        x = 424 + (i % 3) * 94
        y = 158 + (i // 3) * 52
        s.t(x + 40, y + 8, a, 9, LG)
        s.t(x + 40, y + 34, "曰" + b, 10, OCH)
    s.t(380, 316, "不食雏鳖（伏乳者）", 9, BR)
    s.save("lj1224a-qu-ze")


def f1225a():
    s = S()
    s.t(380, 56, "因形知味：六牲六征", 15, INK)
    s.t(380, 84, "察肉先察畜", 10, LG)
    rows = [("牛", "夜鸣", "庮", 118), ("羊", "泠毛而毳", "膻", 152), ("狗", "赤股而躁", "臊", 186),
            ("鸟", "皫色沙鸣", "郁", 220), ("豕", "望视交睫", "星", 254), ("马", "黑脊般臂", "蝼", 288)]
    for a, b, c, y in rows:
        s.t(110, y + 4, a, 10, INK)
        s.t(210, y + 4, b, 8, LG)
        s.t(340, y + 4, c, 10, BR)
    s.ln(90, 106, 380, 106, INK, 0.8)
    s.t(620, 130, "弃其部位", 9, OCH)
    s.t(620, 158, "鹅鸭翠・鹄鸮胖", 8, LG)
    s.t(620, 180, "鸡肝・雁肾", 8, LG)
    s.t(620, 202, "鸨奥・鹿胃", 8, LG)
    s.ln(560, 106, 700, 106, LG, 0.8)
    s.t(380, 316, "腥读为星，漏读为蝼：循声求义", 9, BR)
    s.save("lj1225a-liu-zheng")


def f1226a():
    s = S()
    s.t(380, 56, "切法四级：菹・轩・辟鸡・宛脾", 15, INK)
    s.t(380, 84, "刀口的深浅，就是名的差别", 10, LG)
    steps = [("菹", "聂而不切", 110), ("轩", "聂而不切", 170), ("辟鸡", "聂而切之", 230), ("宛脾", "聂而切之", 290)]
    for i, (a, b, y) in enumerate(steps):
        s.rc(150, y, 120, 36, OCH if i > 1 else INK, 1.0)
        s.t(210, y + 23, a, 11, OCH if i > 1 else INK)
        s.t(290, y + 23, b, 8, LG, 'start')
        if i < 3:
            s.arr(210, y + 36, 210, y + 58, BR, 0.7)
    s.t(380, 316, "脍必先轩——细切之前先大切", 9, BR)
    s.save("lj1226a-qie-fa")


def f1227a():
    s = S()
    s.t(380, 56, "无等与有等", 15, INK)
    s.t(380, 84, "必需平权，多余分等", 10, LG)
    s.rc(80, 108, 200, 44, INK, 1.0)
    s.t(180, 136, "羹", 11, INK)
    s.rc(300, 108, 200, 44, INK, 1.0)
    s.t(400, 136, "食（饭）", 11, INK)
    s.ln(80, 160, 500, 160, INK, 1.3)
    s.t(380, 180, "自诸侯以下至于庶人，无等", 9, BR)
    for i, (a, n) in enumerate([("天子", 5), ("公侯伯", 5), ("大夫", 3), ("士", 1)]):
        y = 210 + i * 24
        s.t(120, y, a, 9, INK, 'start')
        for k in range(n):
            s.rc(210 + k * 22, y - 12, 16, 14, OCH, 0.7)
    s.t(380, 316, "庶羞乃异耳　—　等级挪到「多余」上", 9, BR)
    s.save("lj1227a-wu-deng")


def f1228a():
    s = S()
    s.t(380, 56, "养老：十年一格", 15, INK)
    s.t(380, 84, "年越高，所处越尊", 10, LG)
    s.ln(90, 160, 670, 160, INK, 1.3)
    marks = [(50, "乡"), (60, "国"), (70, "学"), (80, "朝"), (90, "就其室")]
    for i, (age, where) in enumerate(marks):
        x = 140 + i * 125
        s.ln(x, 146, x, 174, INK, 1.4)
        s.t(x, 138, str(age), 9, LG)
        s.t(x, 194, where, 8, BR)
    for i in range(5):
        s.t(140 + i * 125, 214, "杖" if i < 4 else "问", 8, LG)
    s.t(380, 264, "五十异粻・六十宿肉・七十二膳", 9, LG)
    s.t(380, 288, "八十常珍・九十饮食不违寝", 9, LG)
    s.t(380, 316, "絞紟衾冒，死而后制", 9, BR)
    s.save("lj1228a-yang-lao")


def f1229a():
    s = S()
    s.t(380, 56, "孝子之养老：四层与终身", 15, INK)
    s.t(380, 84, "终孝子之身，非终父母之身", 10, LG)
    for i, (w) in enumerate(["心・志", "耳目", "寝处", "饮食"]):
        x = 70 + i * 105
        s.rc(x, 120, 90, 90, OCH if i == 0 else INK, 1.0)
        s.t(x + 45, 176, w, 8 if i == 0 else 9, OCH if i == 0 else INK)
    s.t(380, 236, "乐其心・不违其志　→　忠养", 9, BR)
    s.ln(60, 258, 700, 258, LG, 0.9, "6 4")
    s.t(380, 288, "父母虽没，行孝道与亲在无异", 10, OCH)
    s.t(380, 316, "犬马尽然，而况于人", 9, LG)
    s.save("lj1229a-zhong-shen")


def f1230a():
    s = S()
    s.t(380, 56, "宪与乞言", 15, INK)
    s.t(380, 84, "求其言而能不切", 10, LG)
    s.rc(70, 108, 290, 180, INK, 1.0)
    s.t(215, 132, "五帝", 10, INK)
    s.t(215, 170, "宪・养气体", 9, LG)
    s.t(215, 200, "不乞言", 10, BR)
    s.t(215, 236, "有善记为惇史", 9, LG)
    s.rc(400, 108, 290, 180, OCH, 1.0)
    s.t(545, 132, "三王", 10, OCH)
    s.t(545, 170, "宪・乞言", 9, LG)
    s.t(545, 200, "微其礼", 10, OCH)
    s.t(545, 236, "皆有惇史", 9, LG)
    s.t(380, 316, "依违言之，求而不切——问得太急，敬就变成取", 9, BR)
    s.save("lj1230a-qi-yan")


for fn in (f1221a, f1222a, f1223a, f1224a, f1225a,
           f1226a, f1227a, f1228a, f1229a, f1230a):
    fn()
print("done 10 story 146")
