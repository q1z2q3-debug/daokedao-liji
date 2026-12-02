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

    def pt(self, x, y, r=3, c=BR):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c))

    def p(self, d, c=BR, w=1.2, fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (d, fill, c, w))

    def t(self, x, y, s, size=10, c=LG, anchor='middle', ls=0):
        a = ' letter-spacing="%s"' % ls if ls else ''
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s"%s>%s</text>' % (x, y, size, c, anchor, FONT, a, s))

    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")


def s1757a():
    s = S()
    s.t(380, 44, "夫豢豕为酒，非以为祸也", 14, INK)
    s.t(380, 68, "东西本身不惹祸，是喝的人惹祸", 10, LG)
    s.rc(150, 140, 120, 56, LINE, 1.0)
    s.t(210, 166, "豢豕", 11, INK)
    s.t(210, 186, "以穀养之", 8, LG)
    s.ln(270, 168, 330, 168, BR, 1.0)
    s.rc(330, 140, 120, 56, BR, 1.1)
    s.t(390, 166, "为酒", 11, OCH)
    s.t(390, 186, "为行礼", 8, LG)
    s.ln(450, 168, 520, 168, BR, 1.0)
    s.t(560, 146, "飨祀", 9, LG)
    s.t(560, 172, "养贤", 9, LG)
    s.ln(160, 230, 600, 230, LINE, 0.9, "4 3")
    s.t(380, 258, "本意不为祸", 9.5, BR)
    s.t(380, 292, "祸是后来的事：饮之无节", 9, LG)
    s.t(380, 322, "不把祸归给物，只归给用", 9, BR)
    s.t(380, 356, "所以下文的办法不是废酒，是立酒礼", 9, LG)
    s.t(380, 384, "不禁其物，节其用", 8.5, BR)
    s.save("lj1757a-huan-shi")


def s1758a():
    s = S()
    s.t(380, 44, "而狱讼益繁，则酒之流生祸也", 14, INK)
    s.t(380, 68, "管住扩散的过程，比禁掉那个东西更要紧", 10, LG)
    for i in range(3):
        s.p("M300,220 Q%d,220 %d,220" % (380 + i * 20, 460 + i * 60), LG if i else BR, 1.0)
        s.p("M300,220 Q%d,268 %d,268" % (380 + i * 20, 460 + i * 60), LG if i else BR, 1.0)
    s.pt(292, 244, 4, OCH)
    s.t(292, 276, "一杯", 8, LG)
    s.t(380, 200, "流", 13, OCH)
    s.ln(140, 300, 620, 300, BR, 1.2)
    s.t(180, 322, "斗", 9, LG)
    s.t(380, 322, "杀伤", 9, LG)
    s.t(560, 322, "狱讼", 9, BR)
    s.t(380, 356, "不是酒生祸，是「酒之流」生祸", 9.5, BR)
    s.t(380, 384, "祸不在物，在物的扩散", 9, LG)
    s.save("lj1758a-yu-song")


def s1759a():
    s = S()
    s.t(380, 44, "是故先王因为酒礼", 14, INK)
    s.t(380, 68, "好的规矩，都是从毛病里长出来的", 10, LG)
    s.ln(120, 210, 320, 210, BR, 1.2)
    s.ln(440, 210, 640, 210, BR, 1.2)
    s.ln(320, 210, 352, 190, OCH, 1.0)
    s.t(380, 186, "弊", 10, OCH)
    s.rc(340, 226, 80, 40, OCH, 1.1)
    s.t(380, 252, "酒礼", 11, OCH)
    s.t(240, 240, "不禁", 8.5, LG)
    s.t(520, 240, "不废", 8.5, LG)
    s.t(380, 300, "礼从不假装人没有毛病，它假定有，然后给一个度", 9, BR)
    s.t(380, 330, "因是顺实情定节，迎合是顺欲望放它过去", 9, LG)
    s.t(380, 360, "两者只差一个「节」字", 9, BR)
    s.t(380, 388, "一切制度皆有所因", 8.5, LG)
    s.save("lj1759a-jiu-li")


def s1760a():
    s = S()
    s.t(380, 44, "壹献之礼，宾主百拜", 14, INK)
    s.t(380, 68, "把工夫下在敬上，不在量上", 10, LG)
    s.rc(180, 150, 120, 90, LINE, 1.0)
    s.pt(240, 196, 4, OCH)
    s.t(240, 266, "酒：一献", 9, BR)
    s.t(240, 290, "少到极处", 8, LG)
    for i in range(10):
        for j in range(10):
            s.pt(330 + i * 8, 150 + j * 8, 1.4, BR)
    s.t(370, 266, "拜：百拜", 9, BR)
    s.t(370, 290, "多到极处", 8, LG)
    s.t(380, 320, "是意在於敬，不在酒也", 9.5, OCH)
    s.t(380, 350, "用有限的酒，换无限的敬", 9, BR)
    s.t(380, 380, "百拜是「喻多」，不是账簿", 8.5, LG)
    s.save("lj1760a-bai-bai")


def s1761a():
    s = S()
    s.t(380, 44, "终日饮酒而不得醉焉", 14, INK)
    s.t(380, 68, "最好的防线，是让人自己停得住", 10, LG)
    s.ln(120, 220, 640, 220, LINE, 1.2, "5 4")
    s.t(380, 204, "醉之界", 8.5, LG)
    s.p("M330,320 L330,292 Q330,278 344,278 L416,278 Q430,278 430,292 L430,320", BR, 1.2)
    s.ln(330, 320, 430, 320, BR, 1.0)
    s.ln(380, 278, 380, 246, LG, 0.9)
    s.p("M380,246 l-4,10 l8,0 z", LG, 0.9, INK)
    s.t(380, 342, "杯不越界", 9, BR)
    s.t(380, 366, "不是有人拦你，是你自己停得住", 9, LG)
    s.t(380, 390, "上策自止，中策他止，下策不敢", 8.5, BR)
    s.save("lj1761a-bei-jiu")


def s1762a():
    s = S()
    s.t(380, 44, "故酒食者，所以合欢也", 14, INK)
    s.t(380, 68, "聚在一起的高兴，要有规矩才合得起来", 10, LG)
    for (dx, dy, nm) in [(-160, -40, "宾"), (0, -74, "主"), (160, -40, "众")]:
        cx, cy = 380 + dx, 240 + dy
        s.cir(cx, cy, 26, LG, 1.0)
        s.t(cx, cy + 4, nm, 8.5, LG)
        vx, vy = 380 - cx, 250 - cy
        L = math.hypot(vx, vy)
        ux, uy = vx / L, vy / L
        s.ln(cx + 27 * ux, cy + 27 * uy, 380 - 18 * ux, 250 - 18 * uy, LINE, 0.9, "4 3")
    s.cir(380, 250, 16, OCH, 1.2)
    s.t(380, 254, "合", 10, OCH)
    s.t(380, 310, "一个人的欢不需要酒，众人的欢才需要", 9, BR)
    s.t(380, 340, "人各有欢，合在一处就容易撞", 9, LG)
    s.t(380, 370, "忘了合，只剩喝，「合」就没了", 9, BR)
    s.t(380, 392, "酒食只是引子，礼才是那个合的法子", 8.5, LG)
    s.save("lj1762a-he-huan")


def s1763a():
    s = S()
    s.t(380, 44, "乐者所以象德也，礼者所以缀淫也", 14, INK)
    s.t(380, 68, "一个给方向，一个给刹车", 10, LG)
    s.ln(120, 180, 460, 180, BR, 1.3)
    s.p("M460,180 l-14,-5 l0,10 z", BR, 1.0, BR)
    s.t(290, 164, "乐：象德", 9.5, OCH)
    s.ln(380, 240, 620, 240, BR, 1.3)
    s.ln(620, 240, 620, 210, OCH, 1.2)
    s.ln(620, 240, 620, 270, OCH, 1.2)
    s.t(560, 224, "礼：缀淫", 9.5, OCH)
    s.t(380, 300, "缀，犹止也——不是断绝，是收住", 9, BR)
    s.t(380, 330, "只有方向没有刹车：跑得快，翻得也快", 9, LG)
    s.t(380, 360, "只有刹车没有方向：站得稳，也走不动", 9, LG)
    s.t(380, 388, "《乐记》的礼，从来不是压抑，是节度", 8.5, BR)
    s.save("lj1763a-xiang-zhui")


s1757a(); s1758a(); s1759a(); s1760a(); s1761a(); s1762a(); s1763a()
print("ok")
