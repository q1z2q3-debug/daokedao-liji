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


# 2553 三纲领
b = head("三处落点：己、人、所归", "在明明德，在亲民，在止于至善")
b.append(ln(70, 300, 700, 300, None, 1.0, BR))
for x, a, c, n in [(180, "明", "明德", "己"), (380, "亲", "民", "人"), (580, "止", "至善", "所归")]:
    b.append(ring(x, 220, 34, OCH, 1.0))
    b.append(t(x, 228, a, 20, OCH))
    b.append(t(x, 276, c, 9.0, INK))
    b.append(t(x, 322, n, 8.0, LG))
b.append(pth("M216,220 L344,220", "none", BR, 0.8, "4,4")); b.append(pth("M416,220 L544,220", "none", BR, 0.8, "4,4"))
b.append(t(380, 140, "大学之道", 10, BR))
b.append(t(380, 366, "德本自有，明是后起的功夫", 7.4, LG))
save("lj2553a-san-gang-ling", tail(b, "三个「在」，是三处落点，不是三句口号", "郑注：止，犹自处也——止是择定而久居"))

# 2554 知止六步
b = head("五级台阶，一级不到，上一级是虚的", "知止 → 定 → 静 → 安 → 虑 → 得")
for i, lab in enumerate(["知止", "定", "静", "安", "虑", "得"]):
    x = 90 + i * 100
    y = 300 - i * 26
    b.append(rc(x - 40, y, 80, 26, "none", OCH if i == 5 else BR, 1.0))
    b.append(t(x, y + 18, lab, 9.0, OCH if i == 5 else INK))
    if i:
        b.append(ln(x - 60, y + 26, x - 40, y + 26, None, 0.8, LG))
b.append(ln(60, 326, 700, 326, None, 1.0, BR))
b.append(t(380, 352, "得者，得事之宜也——不是得到什么，是办得恰好", 7.2, LG))
save("lj2554a-zhi-zhi-liu-bu", tail(b, "不知道停在哪里，一身力气都散在选路上", "未定而求静，是压着；未安而求虑，是空想"))

# 2555 本末终始
b = head("一棵树，一条线，一次判断", "物有本末，事有终始，知所先后")
b.append(ln(60, 300, 300, 300, None, 1.0, BR))
b.append(ln(190, 300, 190, 210, None, 1.6, BR))
b.append(pth("M190,244 Q160,228 140,206", "none", BR, 0.9))
b.append(pth("M190,244 Q220,228 240,206", "none", BR, 0.9))
b.append(ln(150, 300, 150, 330, None, 1.6, BR))
b.append(ln(230, 300, 230, 326, None, 1.6, BR))
b.append(t(190, 200, "本", 9.6, OCH))
b.append(t(190, 322, "本（身）", 7.0, OCH))
b.append(t(120, 200, "末", 8.0, LG))
b.append(ln(340, 268, 660, 268, None, 1.0, BR))
b.append(ring(340, 268, 4, BR)); b.append(ring(660, 268, 4, BR))
b.append(t(340, 290, "始", 8.6, INK)); b.append(t(660, 290, "终", 8.6, INK))
b.append(t(500, 250, "先后", 8.6, OCH))
b.append(t(380, 350, "知先后只是「近道」，不是「至道」", 7.4, LG))
save("lj2555a-ben-mo-zhong-shi", tail(b, "知先后只是靠近，不是到达", "郑注只注四字：近，附近之近"))

# 2556 八目逆推
b = head("从天下退到格物：一条往回走的链", "欲明明德于天下者，先治其国……致知在格物")
steps = ["天下", "国", "家", "身", "心", "意", "知", "物"]
for i, lab in enumerate(steps):
    x = 110 + i * 74
    y = 300 - i * 22
    b.append(rc(x - 28, y, 56, 24, "none", OCH if i == 7 else BR, 1.0))
    b.append(t(x, y + 17, lab, 8.6, OCH if i == 7 else INK))
    if i:
        b.append(ln(x - 46, y + 24, x - 28, y + 24, None, 0.8, LG))
b.append(t(150, 336, "欲→先", 7.4, LG))
b.append(t(596, 150, "致知在格物", 8.4, OCH))
b.append(ln(60, 330, 700, 330, None, 1.0, BR))
save("lj2556a-ba-mu-ni-tui", tail(b, "一切从认知起——链子末端在「知」上", "六句「先」，末一句换了句式：「在」"))

# 2557 八目顺推
b = head("同一条链，往回走一遍", "物格而后知至……国治而后天下平")
cx, cy, r = 380, 228, 112
import math
pts = []
for i in range(8):
    ang = -math.pi / 2 + i * 2 * math.pi / 8
    pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang) * 0.86))
for i, (x, y) in enumerate(pts):
    b.append(ring(x, y, 5, BR, 0.9))
    b.append(t(x, y - 12, steps[i], 8.0, INK))
for i in range(8):
    x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % 8]
    b.append(pth("M%.0f,%.0f Q%.0f,%.0f %.0f,%.0f" % (x1, y1, (x1 + x2) / 2 + 22, (y1 + y2) / 2 + 22, x2, y2), "none", LG, 0.8))
b.append(t(380, 232, "而后", 9.0, OCH))
b.append(t(380, 356, "逆读教人谦，顺读教人信——但七环皆可断", 7.2, LG))
save("lj2557a-ba-mu-shun-tui", tail(b, "逆读教人谦，顺读教人信", "不是自动扶梯：任何一环虚了，后面都落空"))

# 2558 修身为本
b = head("天子的本，与庶人的本，是同一个本", "自天子以至于庶人，壹是皆以修身为本")
b.append(ln(70, 300, 700, 300, None, 1.0, BR))
b.append(person(230, 300, 62, OCH, robe=True)); b.append(t(230, 322, "天子", 8.0, OCH))
b.append(person(530, 300, 62, INK, robe=True)); b.append(t(530, 322, "庶人", 8.0, INK))
b.append(ln(330, 240, 430, 240, None, 1.4, BR))
b.append(t(380, 226, "身", 11, BR))
b.append(ln(330, 240, 330, 254, None, 0.8, LG)); b.append(ln(430, 240, 430, 254, None, 0.8, LG))
b.append(t(380, 150, "壹是", 10, OCH))
b.append(t(380, 172, "一律，无例外", 7.2, LG))
b.append(t(380, 352, "本乱而末治者否矣　厚者薄而薄者厚，未之有也", 7.0, LG))
save("lj2558a-xiu-shen-wei-ben", tail(b, "没有谁的修身可以外包给别人", "知之至：不是博，是知本"))

# 2559 诚意慎独
b = head("门一关，还有十只在看", "毋自欺也……故君子必慎其独也")
b.append(rc(150, 120, 230, 176, "none", BR, 1.0))
b.append(t(265, 112, "独处", 7.6, BR))
b.append(person(265, 296, 86, INK, robe=True))
b.append(pth("M265,268 L265,250", "none", OCH, 0.8))
b.append(t(320, 166, "不欺", 8.4, OCH, "start"))
b.append(t(320, 184, "自己", 8.4, OCH, "start"))
b.append(rc(450, 160, 150, 76, "none", LINE, 0.9, 3))
b.append(t(525, 190, "厌然 · 闭藏", 7.6, LG))
b.append(t(525, 212, "揜其不善", 7.0, LG))
b.append(ln(404, 220, 444, 220, None, 0.8, BR))
b.append(t(525, 268, "人之视己，如见肺肝", 7.6, INK))
b.append(t(380, 344, "诚于中，形于外——藏不住的是肝肺", 7.4, LG))
save("lj2559a-cheng-yi-shen-du", tail(b, "藏不住的不是言行，是肝肺", "「谦」读为「慊」：慊然安静，不作伪"))

# 2560 十目十手
b = head("十目所视，十手所指", "其严乎？富润屋，德润身，心广体胖")
b.append(person(380, 300, 90, INK, robe=True))
import math
for i in range(10):
    ang = -math.pi / 2 + i * 2 * math.pi / 10
    x = 380 + 150 * math.cos(ang); y = 196 + 90 * math.sin(ang)
    b.append(ring(x, y, 5, LG, 0.8)); b.append(dot(x, y, 1.6, LG))
    x2 = 380 + 205 * math.cos(ang); y2 = 196 + 116 * math.sin(ang)
    b.append(t(x2, y2, "手" if i % 2 else "目", 6.4, LG))
b.append(t(380, 340, "富润屋，德润身——内里有实，外面自见", 7.4, LG))
save("lj2560a-shi-mu-shi-shou", tail(b, "德不是藏在心里的账，是会渗出来的东西", "切磋是学，琢磨是修：两截不可缺一"))

# 2561 皆自明
b = head("三处古书，只落在一个「自」字", "康诰曰克明德／大甲曰顾諟天之明命／帝典曰克明峻德")
for i, (x, a, c) in enumerate([(170, "康诰", "克明德"), (380, "大甲", "顾諟天之明命"), (590, "帝典", "克明峻德")]):
    b.append(rc(x - 85, 150, 170, 76, "none", LINE, 0.9, 2))
    b.append(t(x, 178, a, 9.4, BR))
    b.append(t(x, 204, c, 8.4, INK))
b.append(ring(380, 300, 34, OCH, 1.2))
b.append(t(380, 308, "自", 26, OCH))
b.append(pth("M170,240 L340,286", "none", BR, 0.7, "3,4"))
b.append(pth("M380,240 L380,266", "none", BR, 0.7, "3,4"))
b.append(pth("M590,240 L420,286", "none", BR, 0.7, "3,4"))
b.append(t(380, 356, "德不从外来，明不由人代", 7.6, LG))
save("lj2561a-jie-zi-ming", tail(b, "德不从外来，明不由人代", "孔疏：此《记》之意，与《尚书》异也"))
print("ok")
