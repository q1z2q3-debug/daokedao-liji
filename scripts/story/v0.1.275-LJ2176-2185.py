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
    dot = pt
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

def head(s, t1, t2):
    s.t(380, 40, t1, 15, INK)
    s.t(380, 62, t2, 9.5, LG)

def a2176():
    s = S(); head(s, "礼把恩情量成了时辰", "大敛为常，小敛为赐；卿则未袭而往")
    rows = [("未袭", "最重之赐", 0), ("小敛", "为之赐", 1), ("大敛", "常", 2)]
    for i, (a, b, hl) in enumerate(rows):
        x = 110 + i * 190
        s.rc(x, 110, 150, 64, BR if hl == 2 else LG, 1.2 if hl == 2 else 1.0)
        s.t(x + 75, 134, a, 10.5, INK); s.t(x + 75, 156, b, 8, LG)
    s.arr(300, 142, 264, 142, LG, 1.0)
    s.arr(490, 142, 454, 142, LG, 1.0)
    s.t(380, 190, "← 来得越早，恩越重", 9, BR)
    s.ln(80, 210, 680, 210, LINE, 1.0, "5,4")
    s.t(380, 236, "君於大夫：大敛常 · 小敛赐", 9, INK)
    s.t(380, 262, "於内命妇（世妇）：同", 9, LG)
    s.t(380, 288, "卿：未袭而往（更高一等）", 9, LG)
    s.t(380, 330, "柳庄非卿，卫君即吊：急吊贤者，破格", 8.5, BR)
    s.t(380, 362, "礼有常格，也有为贤者破的一格", 10, INK)
    s.save("lj2176a-jun-lin-da-fu")

def a2177():
    s = S(); head(s, "轻在一个时辰上", "外命妇：既加盖而君至")
    s.rc(180, 100, 120, 70, BR, 1.2)
    s.t(240, 126, "棺", 10, INK); s.t(240, 148, "已加盖", 8, BR)
    s.arr(310, 135, 380, 135, BR, 1.0)
    s.t(470, 126, "君至", 10.5, INK)
    s.t(470, 150, "最晚的一趟", 8, LG)
    s.ln(80, 190, 680, 190, LINE, 1.0, "5,4")
    s.t(180, 216, "外命妇", 9, INK); s.t(180, 240, "卿大夫之妻", 8, LG)
    s.t(500, 216, "注四字：於臣之妻略也", 9, BR)
    s.t(500, 244, "不解释为什么轻，只记下轻在哪个时辰", 8, LG)
    s.t(380, 300, "由此反推：大夫与世妇未加盖前至", 9, LG)
    s.t(380, 348, "早晚本身就是一种语言", 10, INK)
    s.save("lj2177a-wai-ming-fu")

def a2178():
    s = S(); head(s, "一张表：君与夫人，四行两列", "士殡后、世妇大敛、诸妻赐大敛、大夫外命妇殡后")
    s.t(300, 96, "君", 10, BR, "start"); s.t(540, 96, "夫人", 10, BR, "start")
    s.ln(160, 104, 700, 104, LG, 1.0, "3,3")
    rows = [("士", "既殡而往 · 赐则大敛", "—"),
            ("世妇", "大敛 · 赐则小敛", "大敛 · 赐则小敛"),
            ("诸妻", "同士礼", "赐则大敛"),
            ("大夫、外命妇", "既殡而往", "既殡而往 · 无差降")]
    for i, (a, b, c) in enumerate(rows):
        y = 130 + i * 48
        s.t(140, y, a, 9, INK, "start")
        s.t(300, y, b, 8, LG, "start")
        s.t(540, y, c, 8, LG, "start")
        if i < 3: s.ln(140, y + 14, 700, y + 14, LINE, 0.8, "2,3")
    s.t(380, 334, "夫人一列，末格「无恩赐差降」——礼数排到尽头，不再加", 8.5, BR)
    s.t(380, 366, "谁先谁后，就是谁重谁轻", 10, INK)
    s.save("lj2178a-shi-bin")

def a2179():
    s = S(); head(s, "谁在替他数拍子", "君吊已殡：戒 · 殷奠 · 释菜 · 负墉 · 视祝而踊")
    steps = ["使人戒之", "主人具殷奠", "俟于门外", "见马首先入门右", "巫止门外·祝代之先", "释菜于门内", "祝升阼阶·负墉南面", "君即位于阼", "小臣执戈夹阶", "拜稽颡·称言", "视祝而踊"]
    for i, lab in enumerate(steps):
        y = 88 + i * 27
        s.pt(110, y, 2.2, BR)
        s.t(130, y + 3.5, lab, 8, INK, "start")
        if i < len(steps) - 1: s.ln(110, y + 4, 110, y + 23, LG, 0.8)
    s.rc(420, 110, 250, 120, LG, 1.0)
    s.t(545, 136, "祝负墉南面", 9.5, INK)
    s.t(545, 160, "在君之北，房户之东", 8, BR)
    s.t(545, 184, "相君之礼，当节之", 8, BR)
    s.t(545, 210, "君看祝而踊，主人从踊", 8, LG)
    s.t(380, 320, "哀在礼里不是放任的，是被托住的", 9, LG)
    s.t(380, 356, "托住它的，是一个站在墙角的人", 10, INK)
    s.save("lj2179a-jun-diao")

def a2180():
    s = S(); head(s, "拜迎就成了要君回拜", "迎不拜，拜送；三问三往与一问一往")
    s.rc(110, 100, 190, 70, LG, 1.0, "4,3")
    s.t(205, 126, "迎", 10.5, INK); s.t(205, 150, "不拜", 9, BR)
    s.rc(390, 100, 190, 70, BR, 1.2)
    s.t(485, 126, "送", 10.5, INK); s.t(485, 150, "拜稽颡", 9, BR)
    s.t(380, 188, "拜迎则为君之答己", 8.5, LG)
    s.ln(80, 210, 680, 210, LINE, 1.0, "5,4")
    s.t(200, 238, "大夫：三问 · 三往", 9, INK)
    s.t(560, 238, "士：一问 · 一往", 9, INK)
    s.t(200, 262, "殷勤有数", 8, LG)
    s.t(560, 262, "殷勤也有数", 8, LG)
    s.t(380, 306, "大夫奠可也；士出俟门外，命之反奠乃反", 8.5, LG)
    s.t(380, 348, "一处只许一个人拜，一处也只许一个人殷勤", 10, INK)
    s.save("lj2180a-song-jun")

def a2181():
    s = S(); head(s, "为君退回一层", "既殡成服之后君来，则复殡服")
    s.rc(120, 104, 200, 76, LG, 1.0)
    s.t(220, 130, "已加丧服", 9.5, INK); s.t(220, 156, "主人成服", 8, LG)
    s.arr(330, 142, 400, 142, BR, 1.0)
    s.rc(410, 104, 240, 76, BR, 1.2)
    s.t(530, 130, "复殡服", 10.5, INK); s.t(530, 156, "首绖 · 免 · 布深衣", 8, BR)
    s.t(380, 200, "新君事也", 9.5, BR)
    s.ln(80, 220, 680, 220, LINE, 1.0, "5,4")
    s.t(380, 248, "不散带：散带是未成服之节", 9, LG)
    s.t(380, 280, "《小记》：君吊，虽不当免时，主人必免，不散麻", 8.5, LG)
    s.t(380, 322, "丧服一层层加上去，君来却能让人退回去", 9.5, INK)
    s.t(380, 356, "悲哀之上还有一个人，礼承认这一点", 9, BR)
    s.save("lj2181a-fu-bin-fu")

def a2182():
    s = S(); head(s, "一处只许一个人拜", "夫人吊：主妇拜于堂下，主人送而不拜")
    s.t(380, 96, "夫人 升堂 即位（阼阶西向）", 8.5, LG)
    s.arr(380, 108, 380, 130, BR, 1.0)
    s.rc(290, 132, 180, 50, BR, 1.1)
    s.t(380, 162, "主妇降自西阶，拜于下", 8, INK)
    s.t(200, 190, "世子前导，如祝从君", 8, LG, "start")
    s.t(560, 190, "夫人视世子而踊", 8, LG, "start")
    s.ln(80, 212, 680, 212, LINE, 1.0, "5,4")
    s.t(380, 238, "奠如君至之礼", 9, LG)
    s.t(380, 266, "夫人退：主妇送于寝门内，拜稽颡", 9, BR)
    s.t(380, 292, "主人送于大门之外，不拜", 9, BR)
    s.t(380, 330, "丧无二主，主妇已拜，故主人不拜", 9.5, INK)
    s.t(380, 362, "礼算的不是男女谁尊，是哪一刻由谁出面", 8.5, LG)
    s.save("lj2182a-fu-ren-diao")

def a2183():
    s = S(); head(s, "谁尊谁拜客", "大夫君：不迎门外、位在堂下、代主人拜宾")
    s.rc(290, 96, 160, 56, LG, 1.0, "4,3")
    s.t(370, 120, "大夫君", 9.5, INK); s.t(370, 140, "家臣称其大夫", 7.5, LG)
    s.t(370, 180, "入即位于堂下（阼阶下西向）", 8.5, LG)
    s.t(370, 206, "主人北面 · 众主人南面 · 妇人在房中", 8.5, LG)
    s.t(600, 96, "不迎于门外", 8, BR, "start")
    s.t(600, 116, "贬于正君", 7.5, LG, "start")
    s.ln(80, 226, 680, 226, LINE, 1.0, "5,4")
    s.rc(120, 246, 200, 56, LG, 1.0)
    s.t(220, 268, "君命 · 命夫命妇之命", 7.5, LG); s.t(220, 288, "四邻宾客", 7.5, LG)
    s.arr(330, 274, 390, 274, BR, 1.0)
    s.t(500, 268, "大夫君代拜", 9, INK)
    s.t(500, 292, "主人陪其后", 8, LG)
    s.t(380, 330, "丧用尊者拜宾", 9.5, INK)
    s.t(380, 360, "谁来拜客，不看亲疏，看谁尊", 9, LG)
    s.save("lj2183a-da-fu-jun")

def a2184():
    s = S(); head(s, "哭可空对，踊不可", "见尸柩而后踊；涂后虽往不踊")
    s.rc(120, 100, 190, 70, LG, 1.0)
    s.t(215, 126, "见尸柩", 10, INK); s.t(215, 150, "→ 踊", 8.5, BR)
    s.rc(390, 100, 190, 70, LG, 1.0, "4,3")
    s.t(485, 126, "不见", 10, INK); s.t(485, 150, "→ 不踊", 8.5, LG)
    s.ln(80, 192, 680, 192, LINE, 1.0, "5,4")
    s.t(380, 218, "既殡未涂，视祝而踊；涂之后，虽往不踊", 9, LG)
    s.t(380, 250, "不戒而往，不具殷奠；君退，必奠", 9, LG)
    s.t(380, 292, "哀要落在实物上；落不到，就不跳", 9.5, INK)
    s.t(380, 330, "隔了一层，就不跳了", 9, BR)
    s.t(380, 366, "荣君之来：君去之后，还要设奠告殡", 8.5, LG)
    s.save("lj2184a-jian-shi")

def a2185():
    s = S(); head(s, "最后剩下几寸", "棺制：三重 → 二重 → 不重")
    rows = [("君", ["大棺 8", "属 6", "椑 4"], 3), ("上大夫", ["大棺 8", "属 6"], 2),
            ("下大夫", ["大棺 6", "属 4"], 2), ("士", ["大棺 6"], 1)]
    x0 = 90
    for i, (a, bars, n) in enumerate(rows):
        y = 100 + i * 62
        s.t(x0 - 8, y + 16, a, 8.5, INK, "end")
        for k in range(n):
            s.rc(x0 + 10 + k * 46, y, 40, 26, BR if i == 0 else LG, 1.1)
            s.t(x0 + 30 + k * 46, y + 18, bars[k], 6.5, INK)
        s.t(330, y + 16, "%d 重" % n if n > 1 else "不重", 8, BR, "start")
    s.t(90, 356, "天子四重 · 上公三重 · 诸侯二重 · 庶人四寸", 8, LG, "start")
    s.t(300, 378, "三重 → 二重 → 不重", 8.5, BR, "start")
    s.ln(400, 96, 400, 330, LINE, 1.0, "4,3")
    s.t(430, 130, "士无属，不重也", 8.5, BR, "start")
    s.t(430, 156, "三个字，等差压到最简", 8, LG, "start")
    s.t(430, 200, "寸数即等级", 9.5, INK, "start")
    s.t(430, 226, "人到最后，剩的是一块木头的厚度", 8, LG, "start")
    s.save("lj2185a-guan-zhi")

for f in (a2176, a2177, a2178, a2179, a2180, a2181, a2182, a2183, a2184, a2185):
    f()
print("story done")
