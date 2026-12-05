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

# 2535
b = head("他问的是衣裳，孔子答的是乡里", "夫子之服，其儒服与？／其服也乡")
b.append(ln(60, 300, 700, 300, None, 1.0, BR))
b.append(person(250, 300, 58, INK, robe=True))
b.append(t(250, 322, "哀公", 8.6, INK))
b.append(person(510, 300, 58, OCH, robe=True))
b.append(t(510, 322, "孔子 · 侍坐", 8.6, OCH))
b.append(ln(510, 186, 570, 186, "2,4")); b.append(t(576, 189, "章甫之冠（宋）", 7.2, BR, "start"))
b.append(ln(510, 258, 570, 268, "2,4")); b.append(t(576, 272, "逢掖之衣（鲁）", 7.2, BR, "start"))
b.append(t(120, 244, "士大夫", 7.0, LG)); b.append(t(120, 258, "朝祭侈袂", 6.6, LG))
b.append(t(380, 140, "服不同，人未必不同", 8.6, BR))
b.append(t(380, 344, "丘闻之也，君子之学也博，其服也乡", 7.4, LG))
save("lj2535a-ru-fu-zhi-wen", tail(b, "你问衣裳，我说乡里——问错了东西，就先把它拨回来", "「不知儒服」四字，是不承认有此一目"))

# 2536
b = head("席上摊开的，是他要给你的东西", "席上之珍以待聘　夙夜强学以待问")
b.append(rc(210, 250, 340, 56, "none", BR, 1.0, 2))
for i in range(7):
    b.append(ln(232 + i * 42, 250, 232 + i * 42, 306, None, 0.7, LINE))
b.append(t(380, 226, "席 · 铺陈古圣之道", 8.4, BR))
for x, y, lab in [(120, 150, "待聘"), (300, 128, "待问"), (470, 128, "待举"), (650, 150, "待取")]:
    b.append(ln(380, 240, x, y + 14, None, 0.8, LG))
    b.append(ring(x, y, 4, OCH, 0.9))
    b.append(t(x, y - 8, lab, 8.4, OCH))
b.append(t(380, 344, "四者皆「待」：功夫在己，用不用在人", 7.6, LG))
save("lj2536a-xi-shang-zhi-zhen", tail(b, "可以不被用，不可以不备", "珍不藏在怀，摊在席上——这才是「待」"))

# 2537
b = head("他看起来不像个能干的人", "大让如慢，小让如伪；粥粥若无能")
b.append(person(380, 300, 96, INK, robe=True))
b.append(ln(380, 214, 380, 196, None, 0.8, LINE))
b.append(t(380, 192, "衣冠中", 8.0, BR))
b.append(t(180, 140, "大让 → 如慢", 8.2, OCH)); b.append(ln(240, 146, 330, 216, None, 0.7, LINE))
b.append(t(580, 140, "小让 → 如伪", 8.2, OCH)); b.append(ln(520, 146, 430, 216, None, 0.7, LINE))
b.append(t(180, 254, "大处 → 如威", 8.2, BR)); b.append(ln(244, 258, 334, 262, None, 0.7, LINE))
b.append(t(580, 254, "小处 → 如愧", 8.2, BR)); b.append(ln(516, 258, 426, 262, None, 0.7, LINE))
b.append(t(380, 330, "粥粥：卑谦之貌，若无能也", 8.0, LG))
save("lj2537a-yi-guan-zhong", tail(b, "把力气留给事，不留给脸色", "四个「如」：像，而不是是——这正是礼的容色"))

# 2538
b = head("连这条路，他也不争", "道涂不争险易之利，冬夏不争阴阳之和")
b.append(ln(60, 300, 700, 300, None, 1.0, BR))
b.append(pth("M110,300 L230,190 L350,300", "none", BR, 1.2))
b.append(pth("M110,300 L310,300", "none", LG, 1.2, "4,4"))
b.append(t(200, 178, "险", 8.0, BR)); b.append(t(360, 296, "易", 8.0, LG))
b.append(t(120, 322, "不争", 7.6, OCH))
b.append(rc(520, 244, 120, 56, "none", BR, 1.0))
b.append(t(580, 236, "环堵之室", 7.6, BR))
b.append(person(580, 244, 44, INK))
b.append(t(380, 156, "爱其死以有待　养其身以有为", 9.2, OCH))
b.append(t(380, 344, "所有的克制，都为一件还没做的事留着本钱", 7.6, LG))
save("lj2538a-ju-chu-qi-nan", tail(b, "不占小便宜，才不落进小纠纷", "所争者大，故所让者多"))

# 2539
b = head("他换过三样财产", "不宝金玉，而忠信以为宝")
rows = [(140, "金玉", "忠信", "宝"), (216, "土地", "立义", "土地"), (292, "多积", "多文", "富")]
for y, a, c, n in rows:
    b.append(t(150, y + 4, a, 10.0, LG, "end"))
    b.append(ln(180, y + 4, 528, y + 4, None, 0.9, BR))
    b.append(pth("M528,%s L520,%s L520,%s Z" % (y+4, y, y+8), BR, BR, 0.5))
    b.append(t(610, y + 4, c, 10.0, OCH, "start"))
    b.append(t(548, y + 8, n, 7.0, LG, "start"))
b.append(ln(90, 316, 670, 316, None, 0.8, LINE))
b.append(t(380, 338, "难得而易禄：请你很难，用你很便宜", 8.0, BR))
save("lj2539a-bu-bao-jin-yu", tail(b, "别人置田，他置义", "三换之后，价钱全反过来了"))

# 2540
b = head("四道考题，他都不量自己", "委之以货财／劫之以众／鸷虫攫搏／过言不再")
qs = [("利", "货财乐好", "不亏其义", 130, 150), ("死", "众劫兵沮", "不更其守", 380, 122),
      ("力", "鸷虫重鼎", "不程不量", 630, 150), ("言", "过言流言", "不再不极", 380, 258)]
for k, q, a, x, y in qs:
    b.append(rc(x - 86, y - 26, 172, 66, "none", LINE, 0.9))
    b.append(t(x, y - 4, q, 8.6, INK))
    b.append(t(x, y + 12, a, 8.2, OCH))
    b.append(t(x, y + 30, k, 14.0, LINE.replace("#DCD5C8", "#EAE4D8")))
b.append(t(380, 344, "硬在事上，静在心上", 8.2, BR))
save("lj2540a-wei-zhi-yi-huo-cai", tail(b, "遇猛兽就搏，遇重鼎就举——不先量自己够不够", "「当之则往」，不是逞勇，是不推"))

# 2541
b = head("三个「可」，三个「不可」", "可亲 · 可近 · 可杀　／　不可劫 · 不可迫 · 不可辱")
b.append(ln(380, 100, 380, 330, None, 0.9, LINE))
for i, s in enumerate(["亲", "近", "杀"]):
    b.append(t(250, 140 + i * 60, s, 14.0, OCH))
    b.append(t(250, 158 + i * 60, "可", 8.0, LG))
for i, s in enumerate(["劫", "迫", "辱"]):
    b.append(t(510, 140 + i * 60, s, 14.0, INK))
    b.append(t(510, 158 + i * 60, "不可", 8.0, LG))
b.append(t(380, 356, "命可以给，面不能给", 8.4, BR))
save("lj2541a-ke-qin-bu-ke-jie", tail(b, "刚毅不在声高，在这条界线上", "「可杀而不可辱」——六个字，是全篇最硬的一句"))

# 2542
b = head("别人披铁，他披忠信", "忠信以为甲胄，礼义以为干橹")
b.append(person(380, 300, 110, INK, robe=True))
b.append(rc(334, 208, 92, 56, "none", OCH, 1.1, 3))
b.append(t(380, 200, "甲胄 · 忠信", 8.0, OCH))
b.append(rc(300, 214, 26, 46, "none", BR, 0.9))
b.append(t(266, 240, "干", 8.0, BR))
b.append(rc(434, 214, 26, 46, "none", BR, 0.9))
b.append(t(494, 240, "橹", 8.0, BR))
b.append(t(170, 160, "戴仁而行", 8.2, OCH))
b.append(t(590, 160, "抱义而处", 8.2, OCH))
b.append(t(380, 344, "甲胄御兵，忠信御人——护甲长在人心里", 7.4, LG))
save("lj2542a-zhong-xin-wei-jia-zhou", tail(b, "虽有暴政，不更其所", "「人不敢侵侮」——这就是他的护甲"))

# 2543
b = head("一亩之宅，两日一食", "一亩之宫，环堵之室，筚门圭窬，蓬户瓮牖")
b.append(rc(150, 110, 200, 190, "none", BR, 1.1))
b.append(t(250, 102, "一亩之宫（墙方六丈）", 7.4, BR))
b.append(rc(180, 150, 140, 150, "none", LINE, 0.9))
b.append(t(250, 142, "环堵之室", 7.2, LG))
b.append(ln(180, 220, 180, 260, None, 0.9, OCH))
b.append(t(168, 244, "筚门", 6.8, OCH, "end"))
b.append(rc(240, 160, 26, 20, "none", BR, 0.8))
b.append(t(253, 154, "瓮牖", 6.6, BR))
b.append(ln(300, 240, 300, 262, None, 0.9, BR))
b.append(t(310, 258, "圭窬", 6.8, BR, "start"))
for i in range(2):
    b.append(ring(470 + i * 46, 160, 8, LG, 0.9))
b.append(t(500, 140, "两日一食", 7.6, LG))
b.append(t(500, 196, "并日而食", 7.0, LG))
b.append(t(560, 240, "上答之不敢以疑", 7.4, INK, "start"))
b.append(t(560, 258, "上不答不敢以谄", 7.4, INK, "start"))
b.append(t(380, 330, "易衣而出：出门才换得出一件像样的", 7.2, LG))
save("lj2543a-yi-mu-zhi-gong", tail(b, "位可以小，饭可以并日，脸色不能变", "穷到这个程度，才显出「两不敢」的分量"))
print("ok")
