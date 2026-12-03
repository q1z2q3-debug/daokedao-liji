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

def a2026():
    s = S()
    s.t(380, 44, "借一套服，只为那一场祭", 15, INK)
    s.t(380, 66, "服其除服，卒事反丧服", 9.5, LG)
    s.ln(90, 250, 670, 250, LINE, 0.9)
    s.t(90, 232, "父丧·未没丧", 9, BR, "start")
    s.t(670, 232, "母死·后丧", 9, OCH, "end")
    # 服
    s.rc(180, 150, 120, 60, BR, 1.1)
    s.t(240, 186, "父之除服", 9.5, INK)
    s.t(240, 226, "祥祭之服", 8.5, LG)
    s.arr(240, 210, 240, 246, BR, 0.9)
    s.pt(240, 258, 3, BR)
    s.t(240, 282, "行父大祥", 9, BR)
    # 反
    s.rc(430, 150, 120, 60, OCH, 1.1)
    s.t(490, 186, "母之丧服", 9.5, OCH)
    s.t(490, 226, "仍服之", 8.5, LG)
    s.arr(430, 180, 320, 180, OCH, 0.9)
    s.t(375, 168, "卒事即还", 9, OCH)
    s.t(380, 318, "若母丧未葬，则父之祥服亦不得服：凶时不行吉礼", 9, LG)
    s.t(380, 362, "借来的那一套，做完就还", 11, BR)
    s.save("lj2026a-fu-mu-fu")

def a2027():
    s = S()
    s.t(380, 44, "允许的理由，与不许的界限", 15, INK)
    s.t(380, 66, "骨肉之恩可让，君丧不可让", 9.5, LG)
    rows = ((150, "诸父昆弟·在大丧内", "得除", OCH), (216, "小功缌麻", "不除", LG), (282, "殇长中·已变三年之葛", "乃除", OCH))
    for y, lab, verdict, c in rows:
        s.rc(120, y, 250, 34, BR, 1.0)
        s.t(245, y + 22, lab, 8.5, INK)
        s.t(400, y + 22, verdict, 10, c)
        s.ln(378, y + 22, 392, y + 22, LINE, 0.0)
    # 君丧一条横断
    s.rc(120, 340, 520, 34, OCH, 1.2)
    s.t(340, 362, "唯君之丧不除私服", 10.5, OCH)
    s.ln(120, 318, 640, 318, LG, 0.8, "4,3")
    s.t(500, 336, "服不相易", 9, LG)
    s.t(380, 118, "骨肉之恩　→　可", 9.5, LG)
    s.save("lj2027a-zhu-fu")

def a2028():
    s = S()
    s.t(380, 44, "先让后丧走完，再回头补前丧", 15, INK)
    s.t(380, 66, "后丧既顈，前丧练、祥皆同", 9.5, LG)
    # 两轨
    s.ln(120, 160, 640, 160, LG, 0.9)
    s.ln(120, 220, 640, 220, LG, 0.9)
    s.t(80, 164, "后丧", 9, BR, "end")
    s.t(80, 224, "前丧", 9, BR, "end")
    s.rc(150, 142, 120, 34, BR, 1.0)
    s.t(210, 164, "虞·卒哭", 9, INK)
    s.rc(300, 142, 110, 34, OCH, 1.1)
    s.t(355, 164, "受葛·顈", 9.5, OCH)
    s.rc(452, 202, 90, 34, BR, 1.0)
    s.t(497, 224, "练", 9, INK)
    s.rc(552, 202, 90, 34, BR, 1.0)
    s.t(597, 224, "祥", 9, INK)
    s.arr(262, 159, 296, 159, BR, 0.8)
    s.arr(356, 178, 356, 196, OCH, 0.8)
    s.ln(356, 200, 356, 196, OCH, 0.8)
    # 祔
    s.rc(220, 286, 120, 44, BR, 1.0)
    s.t(280, 314, "王父·未练祥", 8.5, INK)
    s.pt(400, 308, 3.5, OCH)
    s.t(430, 312, "孙死·犹祔", 9, OCH, "start")
    s.arr(340, 308, 392, 308, BR, 0.8)
    s.t(380, 366, "祔认其位，不认其庙：祖虽未二祥，孙仍得祔于祖", 9, LG)
    s.t(380, 388, "次序一顺，两丧都不废", 11, BR)
    s.save("lj2028a-ji-xian")

def a2029():
    s = S()
    s.t(380, 44, "换一间屋，为让人知道你哭谁", 15, INK)
    s.t(380, 66, "有殡闻外丧，哭之他室", 9.5, LG)
    s.rc(110, 150, 190, 120, BR, 1.1)
    s.t(205, 180, "殡宫", 10, BR)
    s.rc(160, 200, 120, 40, BR, 0.9, "4,3")
    s.t(220, 226, "柩", 9.5, LG)
    s.t(205, 288, "哭于此＝哭柩", 8.5, LG)
    s.rc(450, 150, 190, 120, OCH, 1.1)
    s.t(545, 180, "他室", 10, OCH)
    s.t(545, 226, "外丧·兄弟", 9, OCH)
    s.t(545, 288, "另设一位", 8.5, LG)
    s.arr(330, 200, 440, 210, BR, 0.9)
    s.t(380, 192, "别设位", 8.5, BR)
    # 次日
    s.t(380, 330, "次日：入奠殡宫 → 卒奠出 → 改未成服之服 → 即他室之位", 9, LG)
    s.t(380, 358, "先重后轻，位各有归", 10.5, BR)
    s.t(380, 382, "我这一场哭，指向谁", 11, BR)
    s.save("lj2029a-ku-ta-shi")

def a2030():
    s = S()
    s.t(380, 44, "视濯是一条界", 15, INK)
    s.t(380, 66, "已视濯则与祭，未视濯则可告", 9.5, LG)
    s.ln(90, 200, 670, 200, BR, 1.0)
    s.t(90, 184, "未视濯", 9, LG, "start")
    s.t(670, 184, "既视濯", 9, LG, "end")
    s.ln(380, 150, 380, 250, OCH, 1.2)
    s.t(380, 140, "视濯", 9.5, OCH)
    # 左
    s.rc(120, 250, 160, 60, BR, 1.0)
    s.t(200, 276, "使人告君", 9.5, INK)
    s.t(200, 296, "告者反而后哭", 8.5, LG)
    # 右
    s.rc(450, 250, 190, 60, BR, 1.0)
    s.t(545, 276, "犹与祭·次异宫", 9.5, INK)
    s.t(545, 296, "祭毕释服出公门乃哭", 8.5, LG)
    s.arr(300, 280, 440, 280, LINE, 0.6)
    s.t(380, 340, "父母丧：先解祭服后出；期丧：出门乃解——同一先后，缓急之别", 8.5, LG)
    s.t(380, 368, "事入谁手", 10.5, BR)
    s.t(380, 390, "入君手则不可中废", 9.5, LG)
    s.save("lj2030a-shi-zhuo")

def a2031():
    s = S()
    s.t(380, 44, "尊的不是这个人，是他所代表的那位", 15, INK)
    s.t(380, 66, "尸既受宿，不得为私丧哭", 9.5, LG)
    # 私宅封
    s.rc(110, 170, 150, 110, LG, 1.0, "5,4")
    s.t(185, 162, "私宅", 9.5, LG)
    s.ln(150, 180, 220, 250, OCH, 1.2); s.ln(220, 180, 150, 250, OCH, 1.2)
    s.t(185, 300, "内丧不得哭", 8.5, OCH)
    # 公宫
    s.rc(440, 150, 220, 130, BR, 1.1)
    s.t(550, 182, "公宫", 10, BR)
    s.pt(550, 210, 3.5, BR)
    s.t(550, 232, "尸·出舍待事", 9, BR)
    s.arr(300, 210, 430, 210, BR, 0.9)
    s.t(365, 198, "移居", 8.5, BR)
    # 出行仪
    s.ln(120, 340, 640, 340, LINE, 0.9)
    s.t(380, 328, "弁冕而出：卿大夫士皆下之，尸必式，必有前驱", 9, LG)
    s.t(380, 366, "把人与私宅隔开，礼才不被两件事扯裂", 9, LG)
    s.t(380, 388, "我代表谁，所以我不能做什么", 11, BR)
    s.save("lj2031a-wei-shi")

def a2032():
    s = S()
    s.t(380, 44, "吉凶不相干", 15, INK)
    s.t(380, 66, "异宫殡毕可祭，同宫葬而后祭", 9.5, LG)
    # 同宫
    s.rc(110, 130, 200, 170, BR, 1.2)
    s.t(210, 122, "同宫", 9, LG)
    s.rc(140, 150, 80, 50, BR, 1.0)
    s.t(180, 180, "柩", 9, LG)
    s.rc(230, 200, 60, 50, OCH, 1.0, "4,3")
    s.t(260, 230, "新死", 8.5, OCH)
    s.t(210, 280, "葬而后祭", 9.5, OCH)
    # 异宫
    s.rc(430, 130, 130, 110, BR, 1.1)
    s.t(495, 160, "殡宫", 9.5, BR)
    s.rc(590, 130, 110, 110, BR, 1.1)
    s.t(645, 160, "异宫", 9.5, BR)
    s.t(495, 190, "柩", 9, LG); s.t(645, 190, "新死", 9, LG)
    s.t(555, 262, "殡毕即可祭", 9.5, BR)
    s.ln(110, 312, 700, 312, LINE, 0.8)
    s.t(380, 332, "祭时主人升降散等（栗阶），执事亦然，虞祔亦如之", 9, LG)
    s.t(380, 360, "吉祭涉级聚足，丧祭栗阶：祭仍祭，仪稍杀", 9, LG)
    s.t(380, 386, "能不能在同一处办", 11, BR)
    s.save("lj2032a-ji-sang")

def a2033():
    s = S()
    s.t(380, 44, "一口之深浅，见亲疏轻重", 15, INK)
    s.t(380, 66, "哜至齿、啐入口、饮尽", 9.5, LG)
    # 口
    for x, yy, c in ((200, 204, OCH), (380, 220, BR), (560, 240, LG)):
        s.cir(x, 220, 40, c, 1.2)
        s.ln(x - 22, yy, x + 22, yy, c, 1.6)
        s.pt(x, yy, 2.2, c)
    s.t(200, 288, "哜·至齿", 10, OCH)
    s.t(380, 288, "啐·入口", 10, BR)
    s.t(560, 288, "饮·尽", 10, LG)
    s.t(200, 310, "小祥·主人", 8.5, LG)
    s.t(380, 310, "大祥·主人", 8.5, LG)
    s.t(560, 310, "众宾兄弟", 8.5, LG)
    s.ln(240, 220, 336, 220, LINE, 0.8, "4,3")
    s.ln(424, 220, 516, 220, LINE, 0.8, "4,3")
    s.t(380, 350, "受尸之酢则虽丧亦卒爵：神惠为重，不以丧杀", 9, LG)
    s.t(380, 378, "这一口，该到哪一步", 11, BR)
    s.save("lj2033a-ji-zui")

def a2034():
    s = S()
    s.t(380, 44, "礼到，口不到", 15, INK)
    s.t(380, 66, "告宾祭荐而不食", 9.5, LG)
    s.rc(180, 180, 160, 30, BR, 1.0)
    s.t(260, 200, "荐·脯醢", 9.5, INK)
    s.pt(240, 240, 5, BR); s.pt(280, 240, 5, OCH)
    s.t(260, 268, "祭之", 9.5, BR)
    # 不食
    s.cir(560, 210, 40, LG, 1.2)
    s.t(560, 214, "不食", 11, OCH)
    s.arr(360, 210, 500, 210, LG, 0.8)
    s.t(430, 198, "礼到", 8.5, LG)
    s.t(560, 280, "口不到", 9, LG)
    s.t(380, 330, "吉祭：祭竟而食；丧礼不主饮食，故祭而不食", 9, LG)
    s.t(380, 358, "虞祔不献宾，更无此节", 9, LG)
    s.t(380, 384, "这一番招待，到哪一步为止", 11, BR)
    s.save("lj2034a-ji-jian")

def a2035():
    s = S()
    s.t(380, 44, "敬在最上，瘠在最下", 15, INK)
    s.t(380, 66, "敬为上，哀次之，瘠为下", 9.5, LG)
    rows = ((140, "敬", "难能", OCH), (215, "哀", "本色", BR), (290, "瘠", "自然之效", LG))
    for i, (y, lab, note, c) in enumerate(rows):
        s.rc(150, y, 90, 50, c, 1.2)
        s.t(195, y + 32, lab, 14, c)
        s.t(270, y + 30, note, 9, c, "start")
        s.t(120, y + 30, ("上", "次", "下")[i], 9, LG, "end")
    s.ln(400, 130, 400, 350, LINE, 0.8, "3,3")
    s.t(500, 170, "颜色称其情", 9.5, INK, "start")
    s.t(500, 200, "戚容称其服", 9.5, INK, "start")
    s.t(500, 260, "不夺人之丧", 9.5, BR, "start")
    s.t(500, 290, "亦不可夺丧", 9.5, BR, "start")
    s.t(380, 372, "世人以哀毁骨立为高，夫子把「瘠」列在下：敬难能，哀本色", 8.5, LG)
    s.t(380, 394, "把哪一件放在最上", 11, BR)
    s.save("lj2035a-jing-shang")

for f in (a2026, a2027, a2028, a2029, a2030, a2031, a2032, a2033, a2034, a2035):
    f()
print("ok")
