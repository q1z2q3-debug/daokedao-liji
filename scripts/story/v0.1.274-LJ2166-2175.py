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

def a2166():
    s = S(); head(s, "把自己放到最低处", "倚庐不涂、寝苫枕凷、非丧事不言")
    s.rc(300, 92, 160, 78, BR, 1.2)
    s.t(380, 116, "倚庐", 10.5, INK)
    s.t(380, 140, "中门外东墙下，倚木", 8, LG)
    s.t(380, 160, "不涂泥", 8.5, BR)
    s.rc(90, 196, 170, 56, LG, 1.0)
    s.t(175, 218, "寝苫", 9.5, INK); s.t(175, 240, "卧草", 8, LG)
    s.rc(290, 196, 170, 56, LG, 1.0)
    s.t(375, 218, "枕凷", 9.5, INK); s.t(375, 240, "枕土块", 8, LG)
    s.rc(490, 196, 180, 56, LG, 1.0)
    s.t(580, 218, "非丧事不言", 9, INK); s.t(580, 240, "志在悲哀", 8, LG)
    s.ln(80, 274, 680, 274, LINE, 1.0, "5,4")
    s.rc(150, 292, 210, 48, LG, 1.0)
    s.t(255, 314, "君：宫之", 9, INK); s.t(255, 332, "帷围如宫墙", 8, LG)
    s.rc(400, 292, 210, 48, BR, 1.1)
    s.t(505, 314, "大夫、士：襢之", 9, INK); s.t(505, 332, "袒露不围", 8, BR)
    s.t(380, 372, "礼不管嘴，管心", 10, INK)
    s.save("lj2166a-yi-lu")

def a2167():
    s = S(); head(s, "涂了里面，偏不涂外面", "既葬柱楣、涂庐、不於显者")
    s.rc(300, 110, 180, 110, LG, 1.0)
    s.t(390, 138, "庐", 10, INK)
    s.ln(300, 172, 480, 172, LG, 1.0)
    s.t(390, 196, "涂泥（避风寒）", 8, BR)
    s.t(390, 216, "柱楣（梢举纳日光）", 8, BR)
    s.ln(488, 110, 488, 220, BR, 1.6)
    s.t(535, 152, "这一面", 8.5, BR)
    s.t(535, 172, "不涂", 10, BR)
    s.t(535, 194, "不涂见面", 8, LG)
    s.arr(470, 240, 470, 262, BR, 1.0)
    s.t(390, 288, "既葬：柱楣 · 涂庐 · 不於显", 9, LG)
    s.ln(80, 306, 680, 306, LINE, 1.0, "5,4")
    s.t(380, 334, "君、大夫、士皆宫之", 9, LG)
    s.t(380, 366, "哀还在，不许把日子过得太像样", 10, INK)
    s.save("lj2167a-zhu-mei")

def a2168():
    s = S(); head(s, "不是贬他，是替他不被人看", "非適子：庐於东南角隐处")
    s.rc(180, 100, 400, 190, LG, 1.0, "5,4")
    s.t(380, 122, "中门外", 8.5, LG)
    s.rc(470, 150, 80, 70, BR, 1.2)
    s.t(510, 176, "適子", 9, INK); s.t(510, 196, "显处", 8, BR)
    s.p("M 200 200 q 60 -14 90 0", LG, 1.2)
    s.t(240, 224, "东南角", 8.5, BR)
    s.t(240, 246, "庶子之庐", 8.5, BR)
    s.t(240, 266, "不欲人属目", 8, LG)
    s.ln(80, 300, 680, 300, LINE, 1.0, "5,4")
    s.t(380, 326, "自未葬已然，既葬犹然", 9, LG)
    s.t(380, 362, "礼给不主丧的人留出不被打量的余地", 10, INK)
    s.save("lj2168a-shu-zi")

def a2169():
    s = S(); head(s, "身回到人群，心不许回到私心", "既葬与人立；言王事不言国事")
    s.t(150, 118, "未葬", 9, LG); s.t(150, 142, "不与人并立", 8, LG)
    s.arr(200, 134, 270, 134, BR, 1.0)
    s.t(360, 118, "既葬", 9.5, INK); s.t(360, 142, "可与并立，犹不群", 8, LG)
    s.ln(80, 172, 680, 172, LINE, 1.0, "5,4")
    s.rc(120, 194, 210, 76, LG, 1.0)
    s.t(225, 218, "君", 9.5, INK); s.t(225, 242, "言王事", 8, BR); s.t(225, 264, "不言国事", 8, BR)
    s.rc(360, 194, 210, 76, LG, 1.0)
    s.t(465, 218, "大夫、士", 9.5, INK); s.t(465, 242, "言公事", 8, BR); s.t(465, 264, "不言家事", 8, BR)
    s.t(380, 300, "此常礼也", 9, LG)
    s.t(380, 338, "允许回到人群，不允许回到私心", 10, INK)
    s.save("lj2169a-yu-ren-li")

def a2170():
    s = S(); head(s, "服制让一步，事情上不让", "此权礼也：王政入国、金革无辟")
    s.rc(90, 100, 200, 80, LG, 1.0)
    s.t(190, 124, "既葬", 9.5, INK); s.t(190, 150, "王政入於国", 8.5, BR); s.t(190, 170, "公政入於家", 8.5, BR)
    s.arr(300, 140, 360, 140, BR, 1.0)
    s.rc(370, 100, 200, 80, BR, 1.1)
    s.t(470, 124, "既卒哭", 9.5, INK); s.t(470, 150, "服王事", 8.5, BR); s.t(470, 170, "弁绖带", 8.5, BR)
    s.arr(580, 140, 630, 140, BR, 1.0)
    s.t(680, 124, "金革", 9, INK); s.t(680, 148, "无辟", 9, BR)
    s.ln(80, 210, 680, 210, LINE, 1.0, "5,4")
    s.rc(140, 230, 200, 60, LG, 1.0, "4,3"); s.t(240, 254, "丧服", 9, LG); s.t(240, 276, "重", 8, LG)
    s.arr(350, 260, 420, 260, BR, 1.0)
    s.rc(430, 230, 200, 60, BR, 1.1); s.t(530, 254, "吊服（弁绖带）", 8.5, INK); s.t(530, 276, "轻，可以即事", 8, LG)
    s.t(380, 316, "常与权，注家用「此权礼也」四字分开", 9, LG)
    s.t(380, 352, "服制让一步，事情上不让", 10, INK)
    s.save("lj2170a-jin-ge")

def a2171():
    s = S(); head(s, "哭不是被禁，是被乐替下去", "庐 → 垩室 → 黝垩；外止于祥，内止于禫")
    stages = [("庐", "初丧"), ("垩室", "既练"), ("黝垩", "既祥")]
    for i, (a, b) in enumerate(stages):
        x = 110 + i * 190
        s.rc(x, 108, 140, 66, LG if i else BR, 1.1)
        s.t(x + 70, 134, a, 10, INK); s.t(x + 70, 158, b, 8, LG)
        if i < 2:
            s.arr(x + 144, 141, x + 184, 141, BR, 1.0)
    s.ln(80, 196, 680, 196, LINE, 1.0, "5,4")
    s.t(190, 222, "祥：鼓素琴", 9, BR); s.t(190, 246, "中门外不哭", 8.5, LG)
    s.t(560, 222, "禫：县八音於庭", 9, BR); s.t(560, 246, "中门内不哭", 8.5, LG)
    s.t(380, 258, "乐作矣故也", 9, INK)
    s.t(380, 300, "不与人居 → 可谋国政家事", 9, LG)
    s.t(380, 338, "礼让哀慢慢退场：不催他别哭，给他别的声音", 10, INK)
    s.save("lj2171a-e-shi")

def a2172():
    s = S(); head(s, "谁的回程和我不一样", "禫而从御、吉祭复寝；妇人练归、葬归")
    s.t(150, 106, "男子", 9.5, BR)
    for i, lab in enumerate(("禫而从御", "吉祭而复寝")):
        y = 122 + i * 34
        s.cir(120, y, 3, BR); s.t(146, y + 4, lab, 8.5, INK, "start")
        s.t(300, y + 4, "一级一级往回走", 8, LG, "start")
    s.t(150, 210, "期与大功", 9.5, BR)
    s.t(120, 232, "终丧不御於内；父在为母为妻、大功九月：三月不御内", 8, LG, "start")
    s.ln(420, 96, 420, 260, LINE, 1.0, "4,3")
    s.t(560, 106, "妇人", 9.5, BR)
    for i, lab in enumerate(("不居庐", "不寝苫", "丧父母：既练而归", "期、九月：既葬而归")):
        y = 128 + i * 32
        s.cir(470, y, 3, BR); s.t(492, y + 4, lab, 8.5, INK, "start")
    s.ln(80, 278, 680, 278, LINE, 1.0, "5,4")
    s.t(380, 302, "注：归，谓归夫家也", 9, BR)
    s.t(380, 334, "同一个丧，男女的回程不同", 10, INK)
    s.t(380, 360, "不是不看见女子，是另有一套安顿她的办法", 8.5, LG)
    s.save("lj2172a-tan-er-cong-yu")

def a2173():
    s = S(); head(s, "一个字的身份，靠归期反推", "「公」非诸侯：大夫俟练，士卒哭")
    s.rc(300, 96, 170, 56, BR, 1.2)
    s.t(385, 120, "公", 11, INK); s.t(385, 142, "有地之公士、大夫", 8, LG)
    s.t(385, 176, "？", 10, LG)
    s.ln(80, 196, 680, 196, LINE, 1.0, "5,4")
    s.rc(110, 216, 250, 76, LG, 1.0)
    s.t(235, 240, "若为正君（杂记）", 8.5, LG); s.t(235, 262, "大夫终丧 · 士练而归", 8, LG)
    s.rc(400, 216, 250, 76, BR, 1.1)
    s.t(525, 240, "此节：大夫练 · 士卒哭", 8.5, INK); s.t(525, 262, "短一截 → 非正君", 8, BR)
    s.arr(370, 254, 392, 254, BR, 1.0)
    s.t(380, 316, "素在君所食都邑之臣，来服而后各反", 8.5, LG)
    s.t(380, 350, "一个字的身份，靠下面两级人的归期反推出来", 10, INK)
    s.save("lj2173a-gong-zhi-sang")

def a2174():
    s = S(); head(s, "守到该守的那天，再按时回来", "庶子练而归其宫；朔望忌日归哭宗室")
    s.rc(90, 100, 200, 70, LG, 1.0)
    s.t(190, 124, "適子", 9, INK); s.t(190, 148, "终丧在殡宫", 8, LG)
    s.rc(360, 100, 260, 70, BR, 1.1)
    s.t(490, 124, "庶子为大夫、士", 9, INK); s.t(490, 148, "练而归其宫", 8, BR)
    s.ln(80, 186, 680, 186, LINE, 1.0, "5,4")
    s.cir(200, 226, 30, BR); s.t(200, 231, "宗室", 8.5, INK)
    s.t(200, 272, "朔 · 望 · 忌日", 8.5, LG)
    s.arr(240, 214, 350, 206, BR, 1.0)
    s.t(470, 202, "归哭于宗室", 9, INK)
    s.t(470, 226, "平时在自己家", 8, LG)
    s.rc(380, 246, 240, 50, LG, 1.0, "4,3")
    s.t(500, 268, "诸父、兄弟：卒哭而归", 8.5, LG)
    s.t(380, 330, "前提：命士以上，父子异宫", 9, LG)
    s.t(380, 364, "守到该守的那一天，然后按时回来哭", 10, INK)
    s.save("lj2174a-shu-zi-gui")

def a2175():
    s = S(); head(s, "哀是一样的，位子不一样", "父不次於子，兄不次於弟")
    s.rc(120, 108, 180, 80, LG, 1.0, "4,3")
    s.t(210, 132, "父", 10, INK); s.t(210, 156, "不次於子", 8.5, BR); s.t(210, 176, "不就其殡宫为次", 8, LG)
    s.rc(400, 108, 180, 80, LG, 1.0, "4,3")
    s.t(490, 132, "兄", 10, INK); s.t(490, 156, "不次於弟", 8.5, BR); s.t(490, 176, "同上", 8, LG)
    s.ln(80, 208, 680, 208, LINE, 1.0, "5,4")
    s.t(380, 234, "尊者不居卑者之殡宫次", 9, BR)
    s.t(380, 264, "情不分尊卑，位不得不分", 9, LG)
    s.ln(300, 292, 460, 292, LG, 1.0, "3,3")
    s.t(380, 322, "十个字，说的是「次」的边界", 9, LG)
    s.t(380, 358, "谁该守在哪儿，谁不该", 10, INK)
    s.save("lj2175a-bu-ci")

for f in (a2166, a2167, a2168, a2169, a2170, a2171, a2172, a2173, a2174, a2175):
    f()
print("story done")
