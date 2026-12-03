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

def a2066():
    s = S()
    s.t(380, 42, "避乐也有刻度", 15, INK)
    s.t(380, 64, "大功至则辟琴瑟，小功至则不绝乐", 9.5, LG)
    s.rc(120, 120, 240, 100, BR, 1.2)
    s.t(240, 156, "大功", 11, INK)
    s.t(240, 180, "辟琴瑟", 9.5, OCH)
    s.rc(420, 120, 220, 100, LG, 1.0, "5,4")
    s.t(530, 156, "小功", 11, INK)
    s.t(530, 180, "不绝乐", 9.5, LG)
    for x, n in ((240, 3), (530, 1)):
        for i in range(n):
            s.ln(x - 24 + i * 24, 236, x - 24 + i * 24, 260, BR, 1.4)
    s.t(240, 278, "重：先让", 8.5, OCH)
    s.t(530, 278, "轻：可留", 8.5, LG)
    s.t(380, 330, "礼不一刀切：同是闻乐，两个等", 10.5, BR)
    s.save("lj2066a-xiao-gong")

def a2067():
    s = S()
    s.t(380, 42, "她属于哪里，认到最后一程", 15, INK)
    s.t(380, 64, "妇人之丧，主必得夫之姓类", 9.5, LG)
    s.t(380, 110, "姑姊妹：无子、寡死", 9.5, BR)
    s.ln(380, 122, 380, 146, LG, 1.0)
    s.t(240, 168, "夫党有兄弟？", 9.5, LG)
    s.t(520, 168, "无兄弟（无缌之亲）", 9.5, LG)
    s.arr(380, 146, 280, 160, BR, 0.8)
    s.arr(380, 146, 470, 160, BR, 0.8)
    s.rc(180, 180, 170, 74, LG, 1.0)
    s.t(265, 208, "夫之族人主丧", 9.5, INK)
    s.t(265, 230, "仍归夫姓", 8.5, LG)
    s.rc(440, 180, 190, 74, BR, 1.2)
    s.t(535, 208, "妻之党虽亲", 9.5, BR)
    s.t(535, 230, "弗主", 10.5, OCH)
    s.t(380, 300, "不是薄待娘家，是把「她属于哪里」认到底", 10, BR)
    s.t(380, 340, "外成于夫，则祔亦在夫之祖姑", 9.5, LG)
    s.save("lj2067a-zhu-sang")

def a2068():
    s = S()
    s.t(380, 42, "丧可以无亲，不可以无主", 15, INK)
    s.t(380, 64, "夫族 → 邻里 → 里尹", 9.5, LG)
    row = ((150, "夫之族人"), (330, "前后东西家"), (530, "里尹"), (680, "？"))
    for x, lab in row[:3]:
        s.rc(x - 70, 150, 140, 66, BR, 1.1)
        s.t(x, 178, lab, 9.5, INK)
    s.t(150, 202, "先", 8.5, LG)
    s.t(330, 202, "次", 8.5, LG)
    s.t(530, 202, "又次", 8.5, LG)
    s.arr(222, 183, 258, 183, BR, 0.9)
    s.arr(402, 183, 458, 183, BR, 0.9)
    s.t(680, 178, "无其人", 9, LG)
    s.ln(610, 170, 630, 196, OCH, 1.4)
    s.ln(610, 196, 630, 170, OCH, 1.4)
    s.t(380, 268, "里尹：闾胥、里宰之属，百户为里，里一尹", 9.5, LG)
    s.t(380, 306, "其禄如庶人在官者", 9, LG)
    s.t(380, 348, "丧无无主也——制度替人情收尾", 10.5, BR)
    s.save("lj2068a-li-yin")

def a2069():
    s = S()
    s.t(380, 42, "礼不许一半归这边", 15, INK)
    s.t(380, 64, "或曰主之，而附于夫之党", 9.5, LG)
    s.rc(120, 130, 260, 90, LG, 1.0, "5,4")
    s.t(250, 158, "或曰：妻党主丧", 9.5, INK)
    s.t(250, 182, "祔则附夫党", 9, LG)
    s.rc(400, 130, 240, 90, BR, 1.2)
    s.t(520, 158, "郑：非也", 10.5, OCH)
    s.t(520, 182, "主祔一体", 9, BR)
    s.arr(384, 175, 396, 175, BR, 0.8)
    s.t(380, 260, "既主其丧，则祔亦自主：不得更附夫党", 10, BR)
    s.t(380, 296, "夫之党，其祖、姑也", 9.5, LG)
    s.t(380, 344, "聪明在折中，礼在不可分", 10.5, BR)
    s.save("lj2069a-huo-yue")

def a2070():
    s = S()
    s.t(380, 42, "可以换，不可以叠", 15, INK)
    s.t(380, 64, "麻者不绅　执玉不麻　麻不加于采", 9.5, LG)
    rows = ((120, "麻者不绅", "绖已代大带"), (210, "执玉不麻", "吉礼不裹凶服"), (300, "麻不加于采", "凶饰不入玄纁"))
    for y, a, b in rows:
        s.ln(120, y, 170, y, BR, 1.4)
        s.t(190, y + 4, a, 10, INK, 'start')
        s.t(444, y + 4, b, 9, LG, 'start')
        s.ln(400, y - 10, 418, y + 10, OCH, 1.3)
        s.ln(400, y + 10, 418, y - 10, OCH, 1.3)
    s.t(380, 352, "吉凶不相干：一身不容两事", 10.5, BR)
    s.save("lj2070a-ma-bu-shen")

def a2071():
    s = S()
    s.t(380, 42, "哭可以停，奠不能停", 15, INK)
    s.t(380, 64, "国禁哭则止；朝夕之奠，即位，自因", 9.5, LG)
    s.rc(140, 110, 210, 110, LG, 1.0)
    s.t(245, 146, "哭：声", 10, INK)
    s.t(245, 172, "可止", 10, OCH)
    s.ln(245, 186, 245, 200, LG, 1.0)
    s.t(245, 214, "国禁", 8.5, LG)
    s.rc(410, 110, 210, 110, BR, 1.2)
    s.t(515, 146, "奠：事", 10, INK)
    s.t(515, 172, "不可废", 10, BR)
    s.ln(515, 186, 515, 200, BR, 1.0)
    s.t(515, 214, "即位·自因", 8.5, LG)
    s.t(380, 274, "私哀与公禁，各留一半", 10, BR)
    s.t(380, 340, "非常之时，仍用故事", 10.5, LG)
    s.save("lj2071a-guo-jin-ku")

def a2072():
    s = S()
    s.t(380, 42, "礼不拿成人的尺量孩子", 15, INK)
    s.t(380, 64, "童子：哭不偯、不踊、不杖、不菲、不庐", 9.5, LG)
    items = ("偯", "踊", "杖", "菲", "庐")
    for i, it in enumerate(items):
        x = 130 + i * 130
        s.rc(x, 130, 90, 90, LG, 1.0, "5,4")
        s.t(x + 45, 168, it, 12, LG)
        s.ln(x + 20, 182, x + 70, 208, OCH, 1.3)
        s.ln(x + 70, 182, x + 20, 208, OCH, 1.3)
        s.t(x + 45, 214, "不能", 8, LG)
    s.t(380, 258, "未成人者，不能备礼", 10, BR)
    s.t(380, 292, "唯当室则杖：家主不可倒", 9.5, OCH)
    s.t(380, 348, "不是不许，是做不到；礼的量以人为尺", 10.5, BR)
    s.save("lj2072a-tong-zi")

def a2073():
    s = S()
    s.t(380, 42, "服重者踊轻", 15, INK)
    s.t(380, 64, "服按亲等，踊按骨肉", 9.5, LG)
    s.rc(150, 120, 220, 90, BR, 1.1)
    s.t(260, 150, "伯母叔母 · 齐衰", 9.5, INK)
    s.t(260, 176, "义服 · 踊不绝地", 9, LG)
    s.rc(430, 120, 220, 90, OCH, 1.2)
    s.t(540, 150, "姑姊妹 · 大功", 9.5, INK)
    s.t(540, 176, "骨肉 · 踊绝于地", 9, OCH)
    s.ln(380, 130, 380, 210, LG, 0.8, "4,4")
    s.t(380, 250, "服：齐衰重于大功", 10, BR)
    s.t(380, 276, "踊：骨肉重于义服", 10, BR)
    s.t(380, 322, "一身之上，文与情各自成序", 10, LG)
    s.t(380, 356, "「如知此者，由文矣哉」", 11, OCH)
    s.save("lj2073a-you-wen")

def a2074():
    s = S()
    s.t(380, 42, "一次偏，就成了后来者的例", 15, INK)
    s.t(380, 64, "相者由左；世柳之徒由右相", 9.5, LG)
    s.rc(300, 130, 160, 140, BR, 1.2)
    s.t(380, 160, "主人", 9.5, LG)
    s.t(200, 200, "左（常）", 9.5, BR)
    s.t(560, 200, "右（失）", 9.5, OCH)
    s.pt(250, 200, 4, BR)
    s.pt(510, 200, 4, OCH)
    s.arr(262, 200, 292, 200, BR, 0.8)
    s.arr(498, 200, 470, 200, BR, 0.8)
    s.t(380, 300, "世柳之母死犹由左；世柳死，门徒改由右", 9.5, BR)
    s.t(380, 340, "偏于所亲，礼遂失位", 10.5, LG)
    s.save("lj2074a-xiang-zhe")

def a2075():
    s = S()
    s.t(380, 42, "连口中几枚贝，也有等级", 15, INK)
    s.t(380, 64, "天子九，诸侯七，大夫五，士三", 9.5, LG)
    for i, (lab, n) in enumerate((("天子", 9), ("诸侯", 7), ("大夫", 5), ("士", 3))):
        y = 100 + i * 52
        s.t(210, y + 4, lab, 10, INK, 'end')
        for k in range(n):
            s.pt(250 + k * 26, y, 4.5, BR)
        s.t(250 + n * 26 + 12, y + 4, str(n), 8.5, LG, 'start')
    s.t(380, 340, "九·七·五·三：数即位，位即数", 10.5, BR)
    s.t(380, 372, "夏用贝，周用玉——郑以「盖」字存疑", 9, LG)
    s.save("lj2075a-fan-bei")

for f in (a2066, a2067, a2068, a2069, a2070, a2071, a2072, a2073, a2074, a2075):
    f()
print("ok")
