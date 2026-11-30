# -*- coding: utf-8 -*-
"""v0.1.153 批（LJ1290-LJ1298）图一·故事图"""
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

    def rc(self, x, y, w, h, c=INK, sw=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, c, sw, d))

    def dot(self, x, y, r=3.0, c=INK):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c))

    def ring(self, x, y, r=8, c=INK, sw=1.1):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, c, sw))

    def ell(self, cx, cy, rx, ry, c=INK, sw=1.1):
        self.b.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (cx, cy, rx, ry, c, sw))

    def path(self, d, c=INK, sw=1.1, fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (d, fill, c, sw))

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


def f1290a():
    s = S()
    s.t(380, 56, "三爵而退", 15, INK)
    s.t(380, 84, "一爵肃，二爵和，三爵悦", 10, LG)
    for i, lab in enumerate(["一・洒如", "二・言言", "三・油油"]):
        x = 200 + i * 130
        s.rc(x - 26, 196, 52, 40, INK, 1.0)
        s.path("M %d,236 Q %d,254 %d,236" % (x - 26, x, x + 26), INK, 1.0)
        s.ln(x - 18, 254, x - 18, 264, INK, 0.8)
        s.ln(x + 18, 254, x + 18, 264, INK, 0.8)
        s.t(x, 222, "爵", 9, INK)
        s.t(x, 286, lab, 9, BR)
    s.arr(540, 244, 540, 276, OCH, 1.0)
    s.t(512, 266, "退", 9, OCH)
    s.rc(540, 200, 46, 34, BR, 1.0)
    s.t(563, 222, "屦", 9, INK)
    s.t(563, 286, "取屦・隐辟", 9, LG)
    s.t(380, 314, "受则稽首，饮则俟君，退则跪取", 9, LG)
    s.save("lj1290a-shou-jue")


def f1291a():
    s = S()
    s.t(380, 56, "玄酒在上，尊有其向", 15, INK)
    s.t(380, 84, "最淡的一件放在最高处", 10, LG)
    s.rc(250, 130, 90, 24, BR, 1.0)
    s.t(295, 147, "玄酒", 9, INK)
    s.rc(230, 160, 130, 56, INK, 1.1)
    s.t(295, 194, "酒", 9, INK)
    s.t(295, 240, "必上玄酒", 9, BR)
    s.arr(365, 188, 470, 188, BR, 0.9)
    s.dot(492, 188, 6, LG)
    s.t(492, 216, "君", 9, LG)
    s.t(420, 174, "面尊", 8, LG)
    for x, lab, feet in [(560, "棜", False), (640, "禁", True)]:
        s.rc(x - 30, 268, 60, 34, INK, 1.0)
        if feet:
            s.ln(x - 18, 302, x - 18, 316, INK, 1.0)
            s.ln(x + 18, 302, x + 18, 316, INK, 1.0)
        s.t(x, 256, lab, 9, BR)
    s.t(600, 352, "大夫用棜・士用禁", 9, LG)
    s.save("lj1291a-xuan-jiu")


def f1292a():
    s = S()
    s.t(380, 56, "一冠三段：始冠・常服・丧变", 15, INK)
    s.t(380, 84, "初加用古，成人用饰，丧则去饰", 10, LG)
    s.rc(120, 160, 130, 50, INK, 1.1)
    s.t(185, 190, "缁布冠", 9, INK)
    s.ln(140, 160, 140, 136, BR, 0.8)
    s.ln(230, 160, 230, 136, BR, 0.8)
    s.t(185, 232, "始冠：冠而敝之", 9, BR)
    s.rc(320, 160, 130, 50, INK, 1.1)
    s.t(385, 190, "玄冠", 9, INK)
    s.ln(370, 160, 370, 136, OCH, 1.0)
    s.ln(400, 160, 400, 136, OCH, 1.0)
    s.t(385, 128, "朱组缨", 8, OCH)
    s.t(385, 232, "常服：缨色即等", 9, BR)
    s.rc(520, 160, 130, 50, INK, 1.1)
    s.t(585, 190, "缟冠", 9, INK)
    s.rc(520, 160, 130, 14, BR, 1.0)
    s.t(585, 152, "玄武", 8, BR)
    s.t(585, 232, "丧变：不纯吉", 9, LG)
    s.t(380, 300, "始冠一顶，便把一生分了三段", 9, LG)
    s.save("lj1292a-san-guan")


def f1293a():
    s = S()
    s.t(380, 56, "緌之长短有无：谁能饰，谁不能饰", 15, INK)
    s.t(380, 84, "罚、齿、闲、老、丧、凶，六种由", 10, LG)
    s.rc(200, 140, 120, 44, INK, 1.1)
    s.ln(230, 184, 230, 196, BR, 0.8)
    s.ln(290, 184, 290, 196, BR, 0.8)
    s.t(260, 166, "缁冠", 9, INK)
    s.t(260, 130, "垂緌五寸", 9, BR)
    s.t(260, 224, "惰游之士", 9, LG)
    s.rc(380, 140, 120, 44, INK, 1.1)
    s.rc(380, 140, 120, 14, BR, 1.0)
    s.t(440, 166, "玄冠", 9, INK)
    s.t(440, 130, "缟武", 9, BR)
    s.t(440, 224, "不齿之服", 9, LG)
    s.rc(560, 140, 110, 44, INK, 1.1)
    s.t(615, 166, "居冠", 9, INK)
    s.t(615, 130, "属武・无緌", 9, BR)
    s.t(615, 224, "燕居去饰", 9, LG)
    s.t(380, 274, "五十不散送　亲没不髦　大帛不緌", 10, BR)
    s.t(380, 304, "老、丧、凶：三种减法，各有其由", 9, LG)
    s.save("lj1293a-chui-rui")


def f1294a():
    s = S()
    s.t(380, 56, "深衣之数：三袪・倍要", 15, INK)
    s.t(380, 84, "腰七尺二，摆丈四尺四", 10, LG)
    s.path("M 270,120 L 490,120 L 520,300 L 240,300 Z", INK, 1.1)
    s.ln(270, 120, 270, 300, BR, 0.7)
    s.ln(490, 120, 490, 300, BR, 0.7)
    s.ln(285, 210, 475, 210, LG, 0.8, "4,3")
    s.t(380, 202, "要：七尺二寸", 8, BR)
    s.ln(240, 300, 520, 300, LG, 0.8, "4,3")
    s.t(380, 318, "齐（摆）：丈四尺四寸", 8, OCH)
    s.ln(270, 120, 490, 120, OCH, 1.4)
    s.t(380, 112, "袷二寸（曲领）", 8, OCH)
    s.t(380, 96, "袪尺二寸・缘寸半", 8, LG)
    s.save("lj1294a-shen-yi")


def f1295a():
    s = S()
    s.t(380, 56, "帛里布表：非礼", 15, INK)
    s.t(380, 84, "中外不相称，一件衣就不能成立", 10, LG)
    s.rc(230, 140, 150, 40, OCH, 1.1)
    s.rc(230, 180, 150, 40, INK, 1.1)
    s.t(305, 165, "帛", 10, OCH)
    s.t(305, 205, "布", 10, INK)
    s.ln(398, 158, 420, 182, OCH, 1.8)
    s.ln(420, 158, 398, 182, OCH, 1.8)
    s.t(305, 240, "以帛裹布・非礼", 9, OCH)
    s.rc(430, 140, 120, 26, INK, 1.0)
    s.t(490, 158, "冕服・中衣素", 8, INK)
    s.rc(430, 190, 120, 26, INK, 1.0)
    s.t(490, 208, "朝服・中衣布", 8, INK)
    s.t(490, 240, "中外相称", 9, BR)
    s.t(380, 286, "色：衣正色，裳间色", 9, BR)
    s.t(380, 312, "正者青赤黄白黑，间者绿红碧紫", 9, LG)
    s.save("lj1295a-bo-li-bu")


def f1296a():
    s = S()
    s.t(380, 56, "一衣四名：茧・袍・絅・褶", 15, INK)
    s.t(380, 84, "以絮之新旧、里之有无分名", 10, LG)
    for i, lab in enumerate(["茧", "袍", "絅", "褶"]):
        x = 170 + i * 120
        s.rc(x, 150, 80, 90, INK, 1.1)
        for k in range([3, 2, 0, 1][i]):
            s.ln(x + 6, 176 + k * 30, x + 74, 176 + k * 30, LG, 0.6)
        if i == 2:
            s.t(x + 40, 236, "无里", 7, BR)
        s.t(x + 40, 208, lab, 11, INK)
        s.t(x + 40, 268, ["新绵", "旧絮", "无里", "无著"][i], 8, BR)
    s.t(380, 300, "同是衣里着物，四名各指一端", 9, LG)
    s.save("lj1296a-xi-qiu")


def f1297a():
    s = S()
    s.t(380, 56, "朝服而朝，卒朔然后服之", 15, INK)
    s.t(380, 84, "一服两处，减服有由", 10, LG)
    s.rc(150, 170, 110, 44, INK, 1.1)
    s.t(205, 197, "皮弁", 9, INK)
    s.t(205, 156, "告朔", 9, BR)
    s.arr(262, 192, 330, 192, BR, 0.9)
    s.t(296, 236, "卒朔", 8, BR)
    s.rc(334, 170, 110, 44, INK, 1.1)
    s.t(389, 197, "朝服", 9, INK)
    s.t(389, 156, "卒朔乃服", 9, BR)
    s.rc(500, 170, 110, 44, OCH, 1.1)
    s.t(555, 197, "布衣", 9, OCH)
    s.t(555, 156, "国未道", 9, OCH)
    s.arr(446, 192, 494, 192, LG, 0.8)
    s.t(380, 272, "服随事转，亦随国减", 9, BR)
    s.t(380, 304, "卫文公大布之衣，与此互文", 9, LG)
    s.save("lj1297a-kong-zi")


def f1298a():
    s = S()
    s.t(380, 56, "唯君有黼裘，大裘非古", 15, INK)
    s.t(380, 84, "许一件，禁一件：界在事，也在人", 10, LG)
    for i in range(4):
        for j in range(2):
            if (i + j) % 2 == 0:
                s.b.append('<rect x="%d" y="%d" width="22" height="22" fill="%s"/>' % (230 + i * 22, 160 + j * 22, INK))
    s.rc(230, 160, 88, 44, INK, 1.1)
    s.t(274, 152, "黼裘", 9, BR)
    s.t(274, 226, "君・誓狝", 9, INK)
    s.rc(470, 160, 88, 44, BR, 1.1)
    s.t(514, 152, "大裘", 9, BR)
    s.t(514, 226, "天子・郊天", 9, LG)
    s.ln(398, 160, 424, 186, OCH, 1.8)
    s.ln(424, 160, 398, 186, OCH, 1.8)
    s.t(514, 250, "诸侯服之则僭", 9, OCH)
    s.t(380, 300, "礼给一事配一服，配得极准", 9, LG)
    s.save("lj1298a-fu-qiu")


for fn in [f1290a, f1291a, f1292a, f1293a, f1294a, f1295a, f1296a, f1297a, f1298a]:
    fn()
print("story done")
