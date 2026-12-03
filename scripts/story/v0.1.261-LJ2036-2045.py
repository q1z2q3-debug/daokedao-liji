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

def a2036():
    s = S()
    s.t(380, 44, "四段时间，各自守住", 15, INK)
    s.t(380, 66, "三日不怠，三月不解，期悲哀，三年忧", 9.5, LG)
    s.ln(80, 250, 680, 250, LINE, 0.9)
    x = [130, 290, 460, 630]
    labs = [("三日", "不怠", "水浆不入"), ("三月", "不解", "朝奠夕奠"), ("期", "悲哀", "朝哭夕哭"), ("三年", "忧", "憔悴忧戚")]
    for xi, (a, b, c) in zip(x, labs):
        s.ln(xi, 236, xi, 264, BR, 1.2)
        s.t(xi, 224, a, 10, INK)
        s.t(xi, 286, b, 11, BR)
        s.t(xi, 308, c, 8.5, LG)
        s.cir(xi, 250, 4, OCH, 1.0)
    s.t(380, 348, "孔子赞曰「东夷之子也」：礼不择地而生，夷狄亦能知礼", 9.5, LG)
    s.t(380, 380, "长而不绝，淡而不忘", 11, BR)
    s.save("lj2036a-shao-lian")

def a2037():
    s = S()
    s.t(380, 44, "礼连脚步走到哪道门都算清", 15, INK)
    s.t(380, 66, "言而不语，对而不问；不与人坐；非时见母不入门", 9.5, LG)
    # 两栏
    s.rc(70, 120, 180, 120, BR, 1.0)
    s.t(160, 148, "言／语", 9.5, BR)
    s.t(160, 176, "言己事", 9, INK)
    s.t(160, 200, "不为人语", 9, OCH)
    s.rc(290, 120, 150, 120, BR, 1.0)
    s.t(365, 148, "对／问", 9.5, BR)
    s.t(365, 176, "答人问", 9, INK)
    s.t(365, 200, "不自问", 9, OCH)
    # 门
    s.ln(600, 120, 600, 300, BR, 1.4)
    s.t(600, 106, "内门", 9.5, BR)
    s.rc(640, 140, 80, 140, LG, 1.0, "4,4")
    s.t(680, 200, "母", 10, LG)
    s.arr(520, 210, 592, 210, OCH, 0.9)
    s.t(556, 196, "非时不入", 8.5, OCH)
    s.t(380, 330, "庐最严，垩室稍宽；疏衰皆居垩室，不庐", 9.5, LG)
    s.t(380, 358, "庐者哀敬之处，非有其实则不居", 9, LG)
    s.t(380, 384, "我这一步，走到哪道门为止", 11, BR)
    s.save("lj2037a-yan-bu-yu")

def a2038():
    s = S()
    s.t(380, 44, "服有升降，哀照正亲", 15, INK)
    s.t(380, 66, "妻视叔父母，姑姊妹视兄弟，殇视成人", 9.5, LG)
    rows = ((130, "妻", "服期", "比叔父母", "抑之", OCH),
            (220, "姑姊妹（出嫁）", "服降", "比兄弟", "进之", BR),
            (310, "长中下殇", "服最轻", "比成人", "上从本亲", LG))
    for y, a, b, c, d, col in rows:
        s.rc(90, y, 140, 54, BR, 1.0)
        s.t(160, y + 26, a, 9, INK)
        s.t(160, y + 44, b, 8.5, LG)
        s.arr(236, y + 27, 330, y + 27, col, 0.9)
        s.t(420, y + 32, c, 10, col)
        s.t(560, y + 32, d, 9.5, LG)
    s.t(380, 372, "服是给外人看的，哀是给自己守的", 11, BR)
    s.save("lj2038a-shi-shu")

def a2039():
    s = S()
    s.t(380, 44, "服有日月，哀有深浅", 15, INK)
    s.t(380, 66, "亲丧外除，兄弟之丧内除", 9.5, LG)
    for x0, lab, col, d in ((110, "亲丧·外除", OCH, "M%x,160 C%x,160 %x,230 %x,300"),
                            (420, "兄弟丧·内除", BR, "M%x,300 C%x,300 %x,230 %x,160")):
        s.t(x0 + 110, 112, lab, 10, col)
        s.ln(x0, 160, x0, 300, LG, 0.9)
        s.ln(x0, 160, x0 + 190, 160, LG, 0.8)
        s.ln(x0, 300, x0 + 190, 300, LG, 0.8)
        s.t(x0 - 10, 166, "哀未忘", 8.5, LG, "end")
        s.t(x0 - 10, 306, "服已除", 8.5, LG, "end")
        s.p(d % (x0, x0 + 70, x0 + 120, x0 + 180) if False else "", col, 0)
    # 直接重画两条箭头
    s.p("M120,300 C170,300 230,240 290,168", OCH, 1.4)
    s.p("M430,168 C480,168 540,240 600,300", BR, 1.4)
    s.t(150, 322, "先卸外服，后淡内哀", 8.5, OCH, "start")
    s.t(430, 322, "先淡内哀，后卸外服", 8.5, BR, "start")
    s.t(380, 356, "重丧：服尽而哀未尽；轻丧：哀杀而服未释", 9.5, LG)
    s.t(380, 384, "我这一件，先卸还是先淡", 11, BR)
    s.save("lj2039a-wai-chu")

def a2040():
    s = S()
    s.t(380, 44, "防的不是悲伤不够，是安享太显", 15, INK)
    s.t(380, 66, "视君之母与妻，比之兄弟；发诸颜色者亦不饮食", 9.3, LG)
    s.rc(90, 140, 170, 90, BR, 1.0)
    s.t(175, 170, "君母·君妻", 9.5, BR)
    s.t(175, 198, "服轻（亦内除）", 9, LG)
    s.arr(266, 186, 360, 186, BR, 0.9)
    s.t(420, 192, "比之兄弟", 11, BR)
    # 闸门 颜色
    s.ln(120, 290, 680, 290, LINE, 0.9)
    s.ln(380, 250, 380, 330, OCH, 1.2)
    s.t(380, 238, "颜色", 9.5, OCH)
    s.t(250, 316, "不上脸：得饮食", 9.5, LG)
    s.t(540, 316, "上脸：亦不饮食", 9.5, OCH)
    s.t(380, 358, "服轻则哀可轻，唯不可在面上露出安享", 9, LG)
    s.t(380, 386, "我这一顿饭，会不会上脸", 11, BR)
    s.save("lj2040a-shi-jun")

def a2041():
    s = S()
    s.t(380, 44, "无人看见时，还惊不惊", 15, INK)
    s.t(380, 66, "见似目瞿，闻名心瞿", 9.5, LG)
    s.rc(110, 140, 200, 110, BR, 1.0)
    s.t(210, 168, "免丧之后·行于道路", 8.5, LG)
    s.t(210, 200, "见似", 10, INK)
    s.t(210, 230, "目瞿", 11, OCH)
    s.rc(430, 140, 200, 110, BR, 1.0)
    s.t(530, 200, "闻名", 10, INK)
    s.t(530, 230, "心瞿", 11, OCH)
    s.arr(310, 196, 424, 196, LG, 0.7)
    s.ln(90, 282, 680, 282, LINE, 0.8, "4,4")
    s.t(380, 308, "吊死问疾：颜色戚容必有以异于人", 10, BR)
    s.t(380, 338, "能如此，而后可以服三年之丧；其馀直道而行", 9.5, LG)
    s.t(380, 384, "礼不考哭得响不响，考无人看你时惊不惊", 9, LG)
    s.save("lj2041a-mian-sang")

def a2042():
    s = S()
    s.t(380, 44, "让身体先入其节", 15, INK)
    s.t(380, 66, "祥，主人之除也；於夕为期，朝服；祥因其故服", 9.2, LG)
    steps = ((100, "前夕", "告期·朝服缟冠"), (270, "明旦", "祥祭·因其故服"), (440, "既祭", "素缟麻衣"), (610, "逾月", "吉祭·玄冠"))
    for x, a, b in steps:
        s.rc(x, 160, 130, 64, BR, 1.0)
        s.t(x + 65, 186, a, 10, BR)
        s.t(x + 65, 210, b, 8.5, INK)
    s.arr(234, 192, 266, 192, BR, 0.8)
    s.arr(404, 192, 436, 192, BR, 0.8)
    s.arr(574, 192, 606, 192, LG, 0.7)
    s.t(380, 262, "「因」不是「更」：明日之服，就是今晚这一身", 9.5, OCH)
    s.t(380, 300, "祥为始即吉，故前夕先著；祭毕仍非纯吉", 9, LG)
    s.t(380, 336, "练祭不著祭服，祥时乃正著祭服", 9, LG)
    s.t(380, 382, "我这一身，是不是提前穿上了", 11, BR)
    s.save("lj2042a-xiang-fu")

def a2043():
    s = S()
    s.t(380, 44, "迟到的那份情，也要接住", 15, INK)
    s.t(380, 66, "既祥虽不当缟者，必缟，然后反服", 9.5, LG)
    s.ln(110, 210, 660, 210, LINE, 0.9)
    s.rc(110, 240, 150, 60, BR, 1.0)
    s.t(185, 266, "既祥", 10, BR)
    s.t(185, 288, "素缟麻衣", 8.5, LG)
    s.rc(340, 150, 150, 60, OCH, 1.2)
    s.t(415, 176, "必缟", 11, OCH)
    s.t(415, 198, "暂著祥服受之", 8.5, LG)
    s.rc(560, 240, 140, 60, BR, 1.0)
    s.t(630, 266, "反服", 10, BR)
    s.t(630, 288, "还素缟麻衣", 8.5, LG)
    s.arr(200, 240, 260, 200, OCH, 0.8)
    s.arr(500, 200, 560, 240, OCH, 0.8)
    s.t(380, 340, "时已过，礼仍补一回：一穿一脱，是替来人说「接住了」", 9, LG)
    s.t(380, 384, "迟到的那份情，我用什么接", 11, BR)
    s.save("lj2043a-ji-xiang")

def a2044():
    s = S()
    s.t(380, 44, "哀不因客而断，也不因客而省", 15, INK)
    s.t(380, 66, "大夫至则绝踊而拜，士至则事毕乃拜", 9.5, LG)
    s.t(70, 150, "大夫来吊", 9, BR, "start")
    s.t(70, 290, "士来吊", 9, BR, "start")
    for i, lab in enumerate(("当袒当踊", "绝踊", "拜之", "反位改成踊", "乃袭")):
        x = 80 + i * 122
        s.rc(x, 162, 110, 36, OCH if i in (1, 3) else BR, 1.0)
        s.t(x + 55, 185, lab, 8.5, INK)
        if i: s.arr(x - 12, 180, x - 2, 180, BR, 0.6)
    for i, lab in enumerate(("当袒", "事毕成踊", "袭", "拜之")):
        x = 80 + i * 150
        s.rc(x, 302, 130, 36, BR, 1.0)
        s.t(x + 65, 325, lab, 8.5, INK)
        if i: s.arr(x - 20, 320, x - 2, 320, BR, 0.6)
    s.ln(70, 240, 700, 240, LINE, 0.8, "4,4")
    s.t(380, 266, "断而重做，是不曾因尊客减了哀；待而毕，是不必多此一节", 8.8, LG)
    s.t(380, 372, "我被打断了，要不要补回来", 11, BR)
    s.save("lj2044a-dang-tan")

def a2045():
    s = S()
    s.t(380, 44, "虞低一格，成事复原", 15, INK)
    s.t(380, 66, "上大夫虞少牢，卒哭祔大牢；下大夫虞特牲，卒哭祔少牢", 9.0, LG)
    s.t(200, 112, "上大夫", 10, BR)
    s.t(560, 112, "下大夫", 10, BR)
    s.rc(110, 140, 120, 54, BR, 1.0); s.t(170, 166, "少牢", 10, INK); s.t(170, 186, "虞", 8.5, LG)
    s.rc(250, 140, 120, 54, OCH, 1.1); s.t(310, 166, "大牢", 10, OCH); s.t(310, 186, "卒哭·祔", 8.5, LG)
    s.t(230, 220, "依平常→加一等", 8.5, LG)
    s.rc(470, 140, 120, 54, BR, 1.0); s.t(530, 166, "特牲", 10, INK); s.t(530, 186, "虞·降一等", 8.5, LG)
    s.rc(610, 140, 120, 54, BR, 1.0); s.t(670, 166, "少牢", 10, INK); s.t(670, 186, "卒哭·祔", 8.5, LG)
    s.ln(90, 300, 690, 300, LINE, 0.8, "4,4")
    s.t(380, 326, "郑注抓「皆」字，断卒哭祔与虞异；末句「与士虞礼同与」，存疑不强断", 8.8, LG)
    s.t(380, 384, "这一场是初祭还是成事", 11, BR)
    s.save("lj2045a-lao-shu")

for f in (a2036, a2037, a2038, a2039, a2040, a2041, a2042, a2043, a2044, a2045):
    f()
print("ok")
