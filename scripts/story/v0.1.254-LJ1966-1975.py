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

def a1966():
    s = S()
    s.t(380, 44, "吾子自执", 15, INK)
    s.t(380, 66, "我递材料，你自己量", 9.5, LG)
    for i in range(4):
        s.rc(160, 140 + i * 8, 90, 70, LG, 0.7)
    s.t(205, 196, "所闻", 8.5, INK)
    s.arr(268, 190, 330, 190, BR, 1.0)
    s.rc(340, 130, 170, 110, BR, 1.0)
    s.ln(360, 160, 490, 160, LINE, 0.8)
    s.ln(360, 180, 490, 180, LINE, 0.8)
    s.ln(360, 200, 460, 200, LINE, 0.8)
    s.t(425, 232, "自执", 9, BR)
    s.t(380, 300, "判断不替你下，材料给到底", 9, BR)
    s.save("lj1966a-zi-zhi")

def a1967():
    s = S()
    s.t(380, 44, "直己而陈德", 15, INK)
    s.t(380, 66, "己先摆直，四应才来", 9.5, LG)
    s.ln(300, 120, 300, 280, BR, 1.6)
    s.t(300, 300, "己", 9, BR)
    s.cir(330, 200, 17, LINE, 0.9)
    s.t(330, 205, "德", 8, LINE)
    for i, lab in enumerate(("天地", "四时", "星辰", "万物")):
        y = 140 + i * 46
        s.arr(350, 200, 400, y, LINE, 0.7)
        s.t(420, y + 4, lab, 8.5, LG, anchor='start')
    s.t(380, 340, "德不直，四应一个都不来", 9, BR)
    s.save("lj1967a-zhi-ji")

def a1968():
    s = S()
    s.t(380, 44, "遗声与得名", 14.5, INK)
    s.t(380, 66, "声有五帝三代，名从识者", 9.5, LG)
    s.t(180, 150, "五帝", 9, LG); s.rc(130, 160, 100, 44, BR, 0.9)
    s.t(180, 188, "《商》", 8.5, BR)
    s.t(520, 150, "三代", 9, LG); s.rc(470, 160, 100, 44, OCH, 0.9)
    s.t(520, 188, "《齐》", 8.5, OCH)
    s.arr(232, 182, 356, 182, LINE, 0.7)
    s.arr(356, 182, 356, 236, LINE, 0.7)
    s.arr(520, 204, 520, 236, LINE, 0.7)
    s.rc(300, 240, 120, 44, LG, 0.8, "4,3")
    s.t(360, 268, "宋人识之", 8, LG)
    s.rc(440, 240, 120, 44, LG, 0.8, "4,3")
    s.t(500, 268, "齐人识之", 8, LG)
    s.t(380, 330, "名字不是作者起的，是记得它的人叫的", 8.5, BR)
    s.save("lj1968a-yi-sheng")

def a1969():
    s = S()
    s.t(380, 44, "当场那一下", 15, INK)
    s.t(380, 66, "事到即断，利到即让", 9.5, LG)
    s.ln(240, 210, 300, 210, BR, 1.0)
    s.ln(300, 210, 380, 150, BR, 1.2)
    s.ln(300, 210, 380, 270, OCH, 1.2)
    s.t(230, 214, "事", 9, INK)
    s.pt(300, 210, 3, BR)
    s.rc(380, 130, 100, 40, BR, 0.9)
    s.t(430, 155, "屡断", 9, BR)
    s.rc(380, 250, 100, 40, OCH, 0.9)
    s.t(430, 275, "见利而让", 8, OCH)
    s.t(380, 340, "平日说得再好，这两下就露了本相", 9, BR)
    s.save("lj1969a-lin-shi")

def a1970():
    s = S()
    s.t(380, 44, "非歌孰能保此", 15, INK)
    s.t(380, 66, "一养住，一照出", 9.5, LG)
    s.p("M300,190 L300,268 C300,290 362,290 362,268 L362,190", BR, 1.2)
    s.p("M331,262 C318,240 344,228 331,206 C321,190 342,186 331,170", OCH, 1.6)
    s.t(331, 306, "安·养住", 8.5, BR)
    for i in range(4):
        s.ln(378 + i * 16, 176, 420 + i * 16, 150, LINE, 0.7, "3,3")
    s.t(470, 150, "知·照出", 8.5, OCH, anchor='start')
    s.t(380, 340, "勇义在内里，歌把它养住，也把它照出来", 9, BR)
    s.save("lj1970a-yong-yi")

def a1971():
    s = S()
    s.t(380, 44, "声音的四个形状", 15, INK)
    s.t(380, 66, "举、坠、折、止", 9.5, LG)
    s.ln(220, 240, 220, 150, BR, 1.4); s.arr(220, 150, 220, 140, BR, 0.8)
    s.t(220, 270, "上如抗", 8, LG)
    s.ln(330, 150, 330, 240, OCH, 1.4); s.arr(330, 240, 330, 250, OCH, 0.8)
    s.t(330, 270, "下如队", 8, LG)
    s.p("M430,150 L430,220 L490,220", BR, 1.4)
    s.t(470, 270, "曲如折", 8, LG)
    s.ln(570, 150, 570, 214, LINE, 1.2)
    s.ln(570, 214, 570, 226, LINE, 0.8, "3,3")
    s.rc(552, 226, 36, 8, LG, 0.8)
    s.t(570, 270, "止如槁木", 8, LG)
    s.t(380, 330, "四喻说的不是唱法，是听感", 9, BR)
    s.save("lj1971a-si-ru")

def a1972():
    s = S()
    s.t(380, 44, "合矩、中钩、贯珠", 14.5, INK)
    s.t(380, 66, "有准，还要接得上", 9.5, LG)
    s.ln(180, 200, 240, 200, BR, 1.2); s.ln(240, 200, 240, 260, BR, 1.2)
    s.t(240, 292, "矩", 8, LG)
    s.p("M340,150 C340,210 400,210 400,250", OCH, 1.2)
    s.t(370, 292, "钩", 8, LG)
    s.ln(460, 210, 600, 210, LINE, 0.7)
    for i in range(6):
        s.cir(470 + i * 24, 210, 5, BR if i % 2 == 0 else OCH, 0.9)
    s.t(560, 292, "贯珠", 8, LG)
    s.t(380, 340, "准与整：方也中矩，屈也中钩，串起来才成珠", 8.5, BR)
    s.save("lj1972a-guan-zhu")

def a1973():
    s = S()
    s.t(380, 44, "言之不足，故长言之", 14.5, INK)
    s.t(380, 66, "歌是话到尽处生长出来的", 9.5, LG)
    s.t(180, 180, "悦", 9, LG)
    s.rc(150, 190, 80, 40, BR, 0.9)
    s.arr(232, 210, 300, 210, LINE, 0.8)
    s.t(320, 190, "言", 9, LG)
    s.rc(300, 190, 80, 40, BR, 0.9)
    s.arr(382, 210, 440, 210, LINE, 0.8)
    s.t(470, 190, "不足", 8, OCH)
    s.arr(430, 218, 470, 250, LINE, 0.7)
    s.ln(440, 260, 620, 260, OCH, 1.4)
    s.t(530, 286, "长言", 9, OCH)
    s.t(380, 330, "跳过前两级，声音再美也无根", 9, BR)
    s.save("lj1973a-chang-yan")

def a1974():
    s = S()
    s.t(380, 44, "到「不知」处", 15, INK)
    s.t(380, 66, "一级比一级更不由人做主", 9.5, LG)
    s.ln(160, 200, 340, 200, BR, 1.0)
    s.t(160, 226, "言", 8, LG)
    s.ln(160, 240, 440, 240, BR, 1.4)
    s.t(160, 266, "长言", 8, LG)
    s.p("M160,290 C220,270 280,310 340,290 C400,270 460,310 520,290", OCH, 1.4)
    s.t(160, 322, "嗟叹", 8, LG)
    s.p("M520,290 C560,250 596,204 626,166", BR, 1.4)
    s.t(650, 160, "舞蹈", 9, BR)
    s.t(380, 356, "到不由人做主那一层，才最诚", 9, BR)
    s.save("lj1974a-bu-zhi")

def a1975():
    s = S()
    s.t(380, 44, "乐记十一篇毕", 15, INK)
    s.t(380, 66, "以一问一答收一部大书", 9.5, LG)
    names = ["乐本", "乐论", "乐礼", "乐施", "乐言", "乐象", "乐情", "魏文侯", "宾牟贾", "乐化", "师乙"]
    for i, n in enumerate(names):
        x = 130 + i * 58
        s.pt(x, 220, 4 if i < 10 else 6, BR if i < 10 else OCH)
        s.t(x, 244, n, 6.5, LG)
    s.ln(120, 220, 700, 220, LINE, 0.8)
    s.ln(684, 168, 684, 214, LINE, 0.7, "3,3")
    s.rc(640, 122, 88, 44, OCH, 0.9)
    s.t(684, 148, "子贡问乐", 7, OCH)
    s.t(380, 300, "不讲乐如何伟大，结在贱工与弟子的问答里", 9, BR)
    s.save("lj1975a-shi-yi-shou")

for f in (a1966, a1967, a1968, a1969, a1970, a1971, a1972, a1973, a1974, a1975):
    f()
print("ok")
