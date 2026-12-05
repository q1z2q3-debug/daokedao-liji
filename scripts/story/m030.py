# -*- coding: utf-8 -*-
"""v0.1.324 儒行 故事图（图一）9 幅，760x400。"""
import os, math
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
INK, OCH, BR, LG, LINE, PAPER = "#25211D", "#994433", "#7C6D5C", "#9A9186", "#DCD5C8", "#F7F4EE"
F = 'font-family="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"'

def t(x, y, s, size=8.4, fill=INK, anchor="middle", op=1):
    o = ' opacity="%s"' % op if op != 1 else ""
    return '<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s"%s %s>%s</text>' % (x, y, size, fill, anchor, o, F, s)

def ln(x1, y1, x2, y2, dash=None, w=0.8, stroke=LINE):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, stroke, w, d)

def rc(x, y, w, h, fill="none", stroke=INK, sw=0.8, rx=0, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, rx, fill, stroke, sw, d)

def pth(d, fill="none", stroke=INK, sw=0.9, dash=None):
    da = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<path d="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (d, fill, stroke, sw, da)

def dot(x, y, r=2, fill=INK, op=1):
    o = ' opacity="%s"' % op if op != 1 else ""
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"%s/>' % (x, y, r, fill, o)

def ring(x, y, r=5, stroke=OCH, sw=0.9):
    return '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, stroke, sw)

def person(x, y, h=40, stroke=INK, robe=False):
    r = h * 0.15
    cy = y - h + r
    s = dot(x, cy, r, PAPER).replace("/>", ' stroke="%s" stroke-width="0.9"/>' % stroke)
    if robe:
        s += pth("M%s,%s L%s,%s L%s,%s L%s,%s Z" % (x - h * 0.14, y, x - h * 0.12, cy + r * 1.6, x + h * 0.12, cy + r * 1.6, x + h * 0.14, y), stroke=stroke, sw=0.9)
    else:
        s += ln(x, cy + r, x, y - h * 0.3, None, 0.9, stroke)
        s += pth("M%s,%s L%s,%s" % (x, y - h * 0.3, x - h * 0.14, y), stroke=stroke, sw=0.9)
        s += pth("M%s,%s L%s,%s" % (x, y - h * 0.3, x + h * 0.14, y), stroke=stroke, sw=0.9)
    s += pth("M%s,%s L%s,%s" % (x, cy + r * 1.3, x - h * 0.17, cy + r * 1.3 + h * 0.24), stroke=stroke, sw=0.9)
    s += pth("M%s,%s L%s,%s" % (x, cy + r * 1.3, x + h * 0.17, cy + r * 1.3 + h * 0.24), stroke=stroke, sw=0.9)
    return s

def head(title, sub=""):
    return ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">',
            rc(0.5, 0.5, 759, 399, PAPER, BR, 0.8), t(380, 38, title, 15), t(380, 60, sub, 9.5, LG)]

def tail(b, concl, note=""):
    s = list(b)
    if note: s.append(t(380, 366, note, 7.2, LG))
    s.append(t(380, 386, concl, 8.2, INK))
    s.append("</svg>")
    return "\n".join(s)

def save(k, txt):
    open(os.path.join(OUT, k + ".html"), "w", encoding="utf-8").write(txt)


def trio(title, sub, items, concl1, concl2, key, foot=""):
    b = head(title, sub)
    n = len(items)
    for i, (a, c) in enumerate(items):
        x = 380 if n == 1 else (150 + i * (460 // (n - 1)))
        b.append(rc(x - 78, 190, 156, 80, "none", OCH if i == n - 1 else BR, 1.0))
        b.append(t(x, 224, a, 10, INK))
        b.append(t(x, 250, c, 7.6, LG))
    b.append(ln(70, 310, 690, 310, None, 0.8, BR))
    if foot: b.append(t(380, 336, foot, 7.4, LG))
    save(key, tail(b, concl1, concl2))

trio("先说官，后说酒", "古者周天子之官有庶子官",
     [("戒令", "纪律"), ("教治", "教学治身"), ("等与位", "贵贱朝位")],
     "先得有人管住最年轻的那几位", "庶子者，众子也，非妾生", "lj2619a-guan-yu-cui",
     "燕礼上庶子执烛：他是这场酒里最年轻的一档")

b = head("三种情形，三种办法", "国有大事，则率国子而致於大子")
for i, (a, c, col) in enumerate([("大事", "致於大子，唯所用之", BR), ("甲兵", "授车甲，以军法治，司马弗正", BR), ("常政", "存游卒，不干其事", OCH)]):
    y = 150 + i * 62
    b.append(rc(90, y, 400, 48, "none", col, 0.9))
    b.append(t(160, y + 30, a, 9, INK))
    b.append(t(300, y + 30, c, 8.0, LG))
b.append(t(600, 190, "春合诸学", 9, INK))
b.append(t(600, 214, "秋合诸射", 9, INK))
b.append(t(600, 250, "考其艺而进退之", 7.6, LG))
b.append(t(380, 366, "不役之，而后能用之", 8.2, LG))
save("lj2620a-zhi-yu-tai-zi", tail(b, "不役之，而后能用之", "一年两次，一修德，一试艺"))

b = head("一场酒的开头不是敬酒，是排位", "君立阼阶之东南，南乡")
b.append(rc(120, 175, 300, 40, "none", BR, 0.9))
b.append(t(270, 200, "君　南乡特立", 9.4, INK))
b.append(t(270, 240, "尔卿 → 卿西面北上", 8.2, LG))
b.append(t(270, 266, "尔大夫 → 大夫少进", 8.2, LG))
b.append(t(270, 292, "卿大夫皆定位", 8.2, OCH))
b.append(ln(470, 170, 470, 320, "3 4", 0.8, LG))
b.append(t(580, 220, "莫敢適", 10, OCH))
b.append(t(580, 244, "无人并肩", 7.6, LG))
save("lj2621a-ding-wei-yu-te-li", tail(b, "先把上下变成看得见的一件事", "君独升立席上，西面特立"))

b = head("两个不敢：君让主位，臣让尊荣", "使宰夫为献主，不以公卿为宾")
b.append(rc(90, 170, 240, 86, "none", BR, 0.9))
b.append(t(210, 200, "宰夫为献主", 9, INK))
b.append(t(210, 226, "臣不敢与君亢礼", 7.4, LG))
b.append(rc(430, 170, 250, 86, "none", BR, 0.9))
b.append(t(555, 200, "以大夫为宾", 9, INK))
b.append(t(555, 226, "公卿近君，恐其相疑", 7.4, LG))
b.append(ln(90, 296, 690, 296, None, 0.8, BR))
b.append(t(380, 322, "宾入中庭，君降一等而揖之", 8.6, OCH))
b.append(t(380, 350, "君仍在上，却愿意下来一级", 7.6, LG))
save("lj2622a-xian-zhu-yu-yuan-xian", tail(b, "君仍在上，却愿意下来一级", "礼的公平，往往就在这一等里"))

b = head("礼无不答：上位者不白拿", "君答拜之，礼无不答，明君上之礼也")
b.append(rc(90, 170, 200, 86, "none", BR, 0.9))
b.append(t(190, 200, "臣", 10, INK))
b.append(t(190, 226, "竭力立功", 7.6, LG))
b.append(ln(300, 212, 400, 212, None, 1.0, OCH))
b.append(t(350, 196, "报", 7.6, OCH))
b.append(rc(410, 170, 260, 86, "none", OCH, 0.9))
b.append(t(540, 200, "君", 10, INK))
b.append(t(540, 224, "爵禄 · 什一", 7.8, LG))
b.append(t(540, 242, "明正道以道民", 6.8, LG))
b.append(t(380, 300, "上用足而下不匮，上下和亲而不相怨", 8.0, LG))
b.append(t(380, 330, "和宁，礼之用也", 9, OCH))
save("lj2623a-da-bai-yu-shi-yi", tail(b, "一场酒的道理，变成一国的税法", "礼无不答，言上之不虚取於下也"))

b = head("席 · 献 · 俎豆：三样一起说贵贱", "所以明贵贱也")
for i, (a, c) in enumerate([("上卿", "宾席之东"), ("小卿", "次上卿"), ("大夫", "次小卿"), ("士 · 庶子", "就位於下")]):
    x = 130 + i * 165
    y = 200
    b.append(rc(x - 74, y, 148, 60, "none", OCH if i == 3 else BR, 0.9))
    b.append(t(x, y + 26, a, 8.4, INK))
    b.append(t(x, y + 46, c, 6.9, LG))
b.append(t(380, 356, "全篇从庶子官说起，到庶子收尾", 7.6, LG))
save("lj2624a-xi-xian-zu-dou", tail(b, "把最低的一档，郑重写进首尾", "礼从不宣布等级，只安排座位与盘数"))
print("ok")
