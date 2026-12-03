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

    def t(self, x, y, s, size=10, c=LG, anchor='middle', ls=0):
        a = ' letter-spacing="%s"' % ls if ls else ''
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s"%s>%s</text>' % (x, y, size, c, anchor, FONT, a, s))

    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1, y1, x2, y2, c, w)
        ang = math.atan2(y2 - y1, x2 - x1)
        for k in (0.42, -0.42):
            self.ln(x2, y2, x2 - 9 * math.cos(ang - k), y2 - 9 * math.sin(ang - k), c, w)

    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")


def a1886():
    s = S()
    s.t(380, 44, "其溺音乎", 14, INK)
    s.t(380, 68, "一字之「乎」，留人自省", 10, LG)
    s.rc(220, 170, 130, 70, BR, 1.1)
    s.t(285, 196, "问乐", 9, INK)
    s.t(285, 218, "名在此", 8, LG)
    s.arr(356, 205, 414, 205, BR, 0.9)
    s.rc(426, 170, 150, 70, OCH, 1.1)
    s.t(501, 196, "疑：其溺音乎", 8, OCH)
    s.t(501, 218, "不下断语", 8, LG)
    s.t(380, 296, "直斥则人拒，设疑则人自反", 10, LG)
    s.t(380, 326, "所好之名，由德定，不由声定", 8.5, LG)
    s.t(380, 356, "把断语改成疑问，结论留在对方口里", 8.5, LG)
    s.save("lj1886a-ni-yin")


def a1887():
    s = S()
    s.t(380, 44, "溺音何从出", 14, INK)
    s.t(380, 68, "来处一明，去处可断", 10, LG)
    for i, nm in enumerate(["场合", "句子", "时辰"]):
        s.rc(200 + i * 120, 176, 100, 50, BR, 1.0)
        s.t(250 + i * 120, 206, nm, 9, INK)
    s.arr(240, 232, 320, 272, BR, 0.7)
    s.arr(360, 232, 380, 272, BR, 0.7)
    s.arr(480, 232, 440, 272, BR, 0.7)
    s.rc(300, 278, 160, 44, OCH, 1.1)
    s.t(380, 306, "问其源", 9, OCH)
    s.t(380, 356, "玩习之久，连来处都想不起来", 10, LG)
    s.t(380, 386, "肯问来处，已是转身之始", 8.5, LG)
    s.save("lj1887a-cong-chu")


def a1888():
    s = S()
    s.t(380, 44, "郑音好滥，淫志", 14, INK)
    s.t(380, 68, "所好越分，志亦越分", 10, LG)
    s.rc(250, 180, 200, 100, LINE, 1.1)
    s.t(350, 210, "分内", 8.5, LG)
    s.cir(470, 200, 12, BR, 1.0)
    s.arr(430, 200, 500, 200, BR, 1.0)
    s.t(470, 240, "窃取于分外", 8.5, BR)
    s.t(380, 320, "「滥」不是声音淫，是好越分", 10, LG)
    s.t(380, 350, "以为别人的生活可取而看之", 8.5, LG)
    s.t(380, 380, "先辨「分」，再辨「好」", 8.5, LG)
    s.save("lj1888a-hao-lan")


def a1889():
    s = S()
    s.t(380, 44, "宋音燕女，溺志", 14, INK)
    s.t(380, 68, "不出格，只是不出门", 10, LG)
    s.cir(320, 220, 62, OCH, 1.1)
    s.t(320, 216, "一处温软", 8, LG)
    s.t(320, 240, "安之", 8.5, OCH)
    s.arr(390, 220, 470, 220, LINE, 0.8)
    s.t(500, 220, "不出", 8.5, LG)
    s.t(380, 316, "安之溺，比偷之淫更难觉", 10, LG)
    s.t(380, 346, "怀与安，实败名", 9, BR)
    s.t(380, 376, "所安的那处，是歇，还是不再想起", 8.5, LG)
    s.save("lj1889a-yan-nv")


def a1890():
    s = S()
    s.t(380, 44, "卫音趋数，烦志", 14, INK)
    s.t(380, 68, "节太密，则志无隙", 10, LG)
    for i in range(14):
        s.ln(200 + i * 26, 190, 200 + i * 26, 250, BR if i % 2 else OCH, 0.9)
    s.t(380, 272, "一事未了，一事又起", 8.5, LG)
    s.ln(200, 300, 560, 300, LINE, 0.9, "4,3")
    s.rc(430, 316, 130, 40, LINE, 1.0)
    s.t(495, 342, "一隙", 8.5, BR)
    s.t(380, 396, "不必求慢，只求有隙", 8.5, LG)
    s.save("lj1890a-cu-su")


def a1891():
    s = S()
    s.t(380, 44, "齐音敖辟，乔志", 14, INK)
    s.t(380, 68, "高而无据，是为骄", 10, LG)
    s.rc(300, 178, 160, 44, OCH, 1.1)
    s.t(380, 206, "自觉高", 9, OCH)
    s.ln(318, 226, 318, 292, LINE, 0.9, "4,3")
    s.ln(442, 226, 442, 292, LINE, 0.9, "4,3")
    s.t(380, 286, "底下空着", 8.5, LG)
    s.t(380, 348, "骄最善自饰：人以为风骨", 10, LG)
    s.t(380, 378, "我这份高，底下可据的是什么", 8.5, LG)
    s.save("lj1891a-ao-pi")


def a1892():
    s = S()
    s.t(380, 44, "淫于色，害于德", 14, INK)
    s.t(380, 68, "界一立，德有所养", 10, LG)
    s.rc(230, 180, 300, 40, BR, 1.1)
    s.t(380, 206, "四国：郑宋卫齐", 9, INK)
    s.arr(380, 224, 380, 262, BR, 0.9)
    s.rc(230, 268, 300, 50, OCH, 1.1)
    s.t(380, 298, "祭祀弗用：划界，非禁绝", 8.5, OCH)
    s.t(380, 352, "不是仇，是留一处清净地", 10, LG)
    s.t(380, 382, "某个时辰、某间屋子，不携此声而入", 8.5, LG)
    s.save("lj1892a-ji-bu-yong")


def a1893():
    s = S()
    s.t(380, 44, "肃雍和鸣", 14, INK)
    s.t(380, 68, "敬为骨，和为肉", 10, LG)
    s.rc(250, 176, 110, 150, BR, 1.0)
    s.t(305, 250, "敬", 13, INK)
    s.t(305, 274, "骨", 8, LG)
    s.rc(400, 176, 110, 150, OCH, 1.0)
    s.t(455, 250, "和", 13, OCH)
    s.t(455, 274, "肉", 8, LG)
    s.t(380, 352, "敬而不和则硬，和而不敬则软", 10, LG)
    s.t(380, 382, "敬且和，何事不行", 9, LG)
    s.save("lj1893a-su-yong")


def a1894():
    s = S()
    s.t(380, 44, "谨其所好恶", 14, INK)
    s.t(380, 68, "上所好，即下之化", 10, LG)
    s.rc(220, 176, 120, 60, BR, 1.1)
    s.t(280, 204, "上：好恶", 8.5, INK)
    s.t(280, 224, "不必下令", 8, LG)
    s.arr(350, 206, 420, 206, BR, 0.9)
    s.rc(430, 176, 120, 60, OCH, 1.1)
    s.t(490, 204, "下：为从", 8.5, OCH)
    s.t(490, 224, "如影随形", 8, LG)
    s.t(380, 300, "一个「而已矣」，治道收得极窄", 10, LG)
    s.t(380, 330, "多看一件、多赞一声，即是无声之令", 8.5, LG)
    s.t(380, 360, "凡在上者，皆此「君」", 8.5, LG)
    s.save("lj1894a-shang-xing")


def a1895():
    s = S()
    s.t(380, 44, "六者，德音之音", 14, INK)
    s.t(380, 68, "质者为本，华者为末", 10, LG)
    for i, nm in enumerate(["鼗", "鼓", "椌", "楬", "埙", "篪"]):
        s.rc(180 + i * 70, 186, 56, 50, BR, 1.0)
        s.t(208 + i * 70, 216, nm, 9, INK)
    s.t(380, 260, "六器声质：不饰", 8.5, LG)
    s.ln(160, 286, 600, 286, LINE, 0.9, "4,3")
    s.rc(250, 300, 260, 44, LINE, 1.0)
    s.t(380, 326, "钟磬竽瑟以和，干戚旄狄以舞", 8, LG)
    s.t(380, 372, "本不立，文愈盛而愈虚", 10, LG)
    s.t(380, 388, "先立那件质而无饰的", 8, LG)
    s.save("lj1895a-liu-qi")


a1886(); a1887(); a1888(); a1889(); a1890()
a1891(); a1892(); a1893(); a1894(); a1895()
print("ok")
