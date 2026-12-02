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


def a1846():
    s = S()
    s.t(380, 44, "再始以著往", 14, INK)
    s.t(380, 68, "一去一还，再往乃成", 10, LG)
    s.rc(200, 168, 110, 54, BR, 1.1)
    s.t(255, 190, "初发", 10, INK)
    s.t(255, 212, "观兵", 8, LG)
    s.arr(316, 196, 356, 196, BR, 0.9)
    s.rc(366, 168, 110, 54, LINE, 1.1, "4,3")
    s.t(421, 190, "还归", 10, LG)
    s.t(421, 212, "二年之待", 8, LG)
    s.arr(482, 196, 508, 196, LINE, 0.9)
    s.rc(516, 168, 110, 54, OCH, 1.1)
    s.t(571, 190, "再始", 10, OCH)
    s.t(571, 212, "往伐", 8, LG)
    s.t(380, 288, "一次未可，非终局；留力再往", 10, LG)
    s.t(380, 320, "乐写事不隐其曲折：还归也奏出来", 9, LG)
    s.t(380, 352, "初发盟津 十一年　再发伐纣 十三年", 8, LG)
    s.save("lj1846a-zai-shi")


def a1847():
    s = S()
    s.t(380, 44, "复乱以饬归", 14, INK)
    s.t(380, 68, "散场的样子，比开场更真", 10, LG)
    for i in range(5):
        s.cir(230 + i * 34, 190, 12, BR, 0.9)
    s.t(316, 224, "舞者复其行位", 8.5, LG)
    s.arr(400, 190, 470, 190, BR, 0.9)
    for i in range(5):
        s.rc(486 + i * 22, 150, 14, 26, LINE, 0.9)
    s.t(518, 196, "整队", 8, LG)
    s.t(380, 276, "鸣铙而退，以整归，不以溃归", 10, LG)
    s.t(380, 310, "开场人人整肃，散场最易露本相", 9, LG)
    s.t(380, 344, "收束是全曲的最后一笔，也是人的最后一笔", 8.5, LG)
    s.save("lj1847a-fu-luan")


def a1848():
    s = S()
    s.t(380, 44, "奋疾而不拔", 14, INK)
    s.t(380, 68, "快到能收得住，才叫快", 10, LG)
    for i in range(4):
        s.ln(240 + i * 30, 210, 262 + i * 30, 170, BR, 1.2)
    s.ln(240, 236, 356, 236, LINE, 0.9, "4,3")
    s.t(298, 258, "疾：奋迅", 8, LG)
    s.arr(368, 200, 430, 200, BR, 0.9)
    s.rc(444, 168, 130, 62, OCH, 1.1)
    s.t(509, 194, "节", 10, OCH)
    s.t(509, 216, "不失其度", 8, LG)
    s.t(380, 298, "拔者，过疾失节，非更快", 10, LG)
    s.t(380, 332, "快而无节，观者只见忙", 9, LG)
    s.t(380, 366, "急起来还守节，才见成熟", 8.5, LG)
    s.save("lj1848a-fen-ji")


def a1849():
    s = S()
    s.t(380, 44, "极幽而不隐", 14, INK)
    s.t(380, 68, "静不是无声，是把别的声让开", 10, LG)
    s.cir(260, 196, 26, BR, 1.0)
    s.t(260, 202, "歌", 10, INK)
    s.t(260, 250, "坐而不动", 8, LG)
    for i in range(4):
        s.cir(400 + i * 44, 196, 8 + i * 4, LINE, 0.8)
    s.t(466, 250, "声发起", 8, LG)
    s.t(380, 300, "形极静，声极显：不是矛盾，是相成", 10, LG)
    s.t(380, 334, "正因为不动，声才不被动作掩去", 9, LG)
    s.t(380, 368, "怕冷场而填满，声反倒隐了", 8.5, LG)
    s.save("lj1849a-ji-you")


def a1850():
    s = S()
    s.t(380, 44, "独乐其志，不厌其道", 14, INK)
    s.t(380, 68, "得意时最见守不守得住", 10, LG)
    s.rc(210, 176, 150, 60, BR, 1.1)
    s.t(285, 202, "志", 10, INK)
    s.t(285, 222, "遂其所欲", 8, LG)
    s.rc(400, 176, 150, 60, OCH, 1.1)
    s.t(475, 202, "道", 10, OCH)
    s.t(475, 222, "恒以道自将", 8, LG)
    s.ln(365, 206, 395, 206, LINE, 1.0, "3,3")
    s.t(380, 160, "常相妨", 8, LG)
    s.t(380, 276, "乐其志者，多违道理", 8.5, LG)
    s.t(380, 314, "失意守道不难，难在志得意满时还守", 10, LG)
    s.t(380, 348, "自将者，自持也：不待人束", 9, LG)
    s.save("lj1850a-zhi-dao")


def a1851():
    s = S()
    s.t(380, 44, "备举其道，不私其欲", 14, INK)
    s.t(380, 68, "道理讲全，方便留给自己", 10, LG)
    for i in range(4):
        s.rc(220 + i * 42, 172, 34, 34, BR, 1.0)
        s.t(237 + i * 42, 194, "道", 9, INK)
    s.t(300, 226, "备：一端不遗", 8.5, LG)
    s.rc(430, 172, 34, 34, LINE, 1.1, "4,3")
    s.t(447, 194, "便", 9, LG)
    s.t(447, 226, "私：留一角", 8.5, LG)
    s.t(380, 286, "道不是挑着行的；择易行者行，不叫备", 10, LG)
    s.t(380, 320, "私不必是大恶，留一处例外即是", 9, LG)
    s.t(380, 354, "连一角也不留，才叫不私", 8.5, LG)
    s.save("lj1851a-bei-ju")


def a1852():
    s = S()
    s.t(380, 44, "是故情见而义立", 14, INK)
    s.t(380, 68, "先让人看见，再让人同意", 10, LG)
    s.rc(240, 176, 130, 72, BR, 1.1)
    s.t(305, 202, "情见", 10, INK)
    s.t(305, 226, "显于乐，可感", 8, LG)
    s.arr(376, 212, 434, 212, BR, 0.9)
    s.rc(446, 176, 130, 72, OCH, 1.1)
    s.t(511, 202, "义立", 10, OCH)
    s.t(511, 226, "因之而兴", 8, LG)
    s.t(380, 288, "义不孤生，附在可见之情上", 10, LG)
    s.t(380, 322, "先立义再找例，义正而人不入", 9, LG)
    s.t(380, 356, "叙事先于事，说理后于情", 8.5, LG)
    s.save("lj1852a-qing-jian")


def a1853():
    s = S()
    s.t(380, 44, "乐终而德尊", 14, INK)
    s.t(380, 68, "曲盛易造，曲终难伪", 10, LG)
    s.ln(220, 200, 540, 200, LINE, 1.0)
    for i in range(6):
        s.pt(240 + i * 54, 200, 3.4, BR)
    s.pt(540, 200, 4.6, OCH)
    s.t(540, 226, "终", 9, OCH)
    s.t(230, 226, "始", 9, LG)
    s.t(380, 278, "一曲之盛，人人可造；曲终不衰，见其德", 10, LG)
    s.t(380, 312, "德不是一处的漂亮，是全曲的积", 9, LG)
    s.t(380, 346, "听完整个，再评此人", 8.5, LG)
    s.save("lj1853a-le-zhong")


def a1854():
    s = S()
    s.t(380, 44, "君子以好善，小人以听过", 14, INK)
    s.t(380, 68, "同一乐，两样用法", 10, LG)
    s.rc(300, 150, 160, 46, BR, 1.1)
    s.t(380, 178, "《大武》之乐", 9, INK)
    s.arr(360, 200, 250, 244, BR, 0.9)
    s.arr(386, 200, 470, 244, OCH, 0.9)
    s.t(228, 262, "君子：好善", 9, BR)
    s.t(228, 284, "向上取法", 8, LG)
    s.t(486, 262, "小人：听过", 9, OCH)
    s.t(486, 284, "向内照过", 8, LG)
    s.t(380, 330, "仰慕容易落空，照见才改得动人", 10, LG)
    s.t(380, 362, "同一内容，须备两种入口", 9, LG)
    s.save("lj1854a-hao-shan")


def a1855():
    s = S()
    s.t(380, 44, "生民之道，乐为大焉", 14, INK)
    s.t(380, 68, "能改人的，才叫大", 10, LG)
    s.rc(250, 160, 260, 52, BR, 1.1)
    s.t(380, 182, "乐", 11, INK)
    s.t(380, 202, "移风易俗·好善·省过", 8, LG)
    for i in range(3):
        s.arr(380, 216, 300 + i * 80, 262, LINE, 0.8)
    for i, nm in enumerate(["风", "俗", "人"]):
        s.cir(300 + i * 80, 276, 14, OCH, 0.9)
        s.t(300 + i * 80, 281, nm, 8.5, LG)
    s.t(380, 330, "大在效之广，不在艺之工", 10, LG)
    s.t(380, 362, "只娱人不改人者，虽工亦小", 9, LG)
    s.save("lj1855a-sheng-min")


a1846(); a1847(); a1848(); a1849(); a1850()
a1851(); a1852(); a1853(); a1854(); a1855()
print("ok")
