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

b = head("礼不是发明出来的，是描下来的", "体天地，法四时，则阴阳，顺人情")
for i, (a, c) in enumerate([("体 天地", "大纲所体"), ("法 四时", "变而从宜"), ("则 阴阳", "吉凶异道"), ("顺 人情", "恩理节权")]):
    x = 120 + i * 175
    b.append(rc(x - 72, 185, 144, 74, "none", OCH if i == 3 else BR, 0.9))
    b.append(t(x, 214, a, 9.4, INK))
    b.append(t(x, 238, c, 7.2, LG))
b.append(t(380, 300, "訾之者，是不知礼之所由生也", 9.0, LG))
b.append(t(380, 332, "从天上慢慢收到身上", 8.4, OCH))
save("lj2635a-li-zhi-da-ti", tail(b, "礼是照着描下来的，不是发明出来的", "骂礼的人，是不知道礼从哪儿来"))

b = head("四制配四德", "恩 · 理 · 节 · 权")
for i, (a, c) in enumerate([("恩", "仁"), ("理", "义"), ("节", "礼"), ("权", "知")]):
    x = 140 + i * 160
    b.append(rc(x - 56, 180, 112, 60, "none", OCH if i == 3 else BR, 0.9))
    b.append(t(x, 218, a, 10, INK))
    b.append(ln(x, 244, x, 278, None, 0.9, LG))
    b.append(t(x, 300, c, 10, LG))
b.append(t(380, 345, "仁义礼知，人道具矣", 9.4, OCH))
save("lj2636a-si-zhi-suo-chu", tail(b, "不讲仁义礼知，就不算人", "不是「礼具矣」，是「人具矣」"))

b = head("同一个人，两套准则", "门内之治恩揜义，门外之治义断恩")
b.append(rc(95, 180, 210, 86, "none", BR, 0.9))
b.append(t(200, 212, "门内", 10, INK))
b.append(t(200, 238, "恩揜义", 9, LG))
b.append(t(200, 258, "家有三年之丧，君不呼其门", 6.8, LG))
b.append(rc(455, 180, 210, 86, "none", OCH, 0.9))
b.append(t(560, 212, "门外", 10, INK))
b.append(t(560, 238, "义断恩", 9, LG))
b.append(t(560, 258, "卒哭之后，金革无辟", 6.8, LG))
b.append(t(380, 300, "资于事父以事君，而敬同", 8.8, OCH))
b.append(t(380, 330, "为父斩衰三年，为君亦斩衰三年", 8.0, LG))
save("lj2637a-en-zhi-yu-yi-zhi", tail(b, "同一个人，两套准则，各有其门", "恩制与义制，两不相掩"))

b = head("毁不灭性：礼不许你把命搭进去", "三日而食，三月而沐")
for i, (a, c) in enumerate([("三日", "食粥"), ("三月", "而沐"), ("十三月", "练冠"), ("三年", "而祥")]):
    x = 120 + i * 175
    b.append(rc(x - 72, 180, 144, 64, "none", BR, 0.9))
    b.append(t(x, 208, a, 9.2, INK))
    b.append(t(x, 230, c, 7.6, LG))
b.append(t(380, 288, "苴衰不补　坟墓不培　祥日鼓素琴", 8.6, LG))
b.append(t(380, 326, "告民有终也", 9.6, OCH))
b.append(t(380, 352, "三年不听乐，那天拂一拂琴上的灰", 7.4, LG))
save("lj2638a-hui-bu-mie-xing", tail(b, "礼不鼓励你殉，它命令你活", "礼最要紧的功能，是告诉人这一切会结束"))

b = head("天无二日，家无二尊", "资于事父以事母，而爱同")
for i, (a, c) in enumerate([("天", "无二日"), ("土", "无二王"), ("国", "无二君"), ("家", "无二尊")]):
    y = 172 + i * 52
    b.append(rc(110, y, 176, 42, "none", OCH if i == 3 else BR, 0.9))
    b.append(t(150, y + 28, a, 9.6, INK))
    b.append(t(224, y + 28, c, 8.4, LG))
b.append(rc(430, 180, 230, 120, "none", BR, 0.9))
b.append(t(545, 210, "爱同", 10, INK))
b.append(t(545, 236, "服异", 8.6, LG))
b.append(t(545, 262, "见无二尊", 8.6, OCH))
b.append(t(545, 286, "父在为母齐衰期", 7.4, LG))
save("lj2639a-wu-er-zun", tail(b, "爱可以两人同给，尊只能一人担", "不在爱上做减法，只在尊上定唯一"))

b = head("权制八条：能做多少，就做多少", "杖者何也？爵也")
for i, (a, c) in enumerate([("扶而起", "王侯"), ("杖而起", "大夫士"), ("面垢而已", "庶人")]):
    x = 150 + i * 170
    b.append(rc(x - 74, 178, 148, 66, "none", BR, 0.9))
    b.append(t(x, 206, a, 9.2, INK))
    b.append(t(x, 228, c, 7.6, LG))
b.append(t(380, 272, "秃者不髽　伛者不袒　跛者不踊　老病不止酒肉", 8.2, OCH))
b.append(t(380, 302, "妇人与童子不杖，不能病也", 8.4, LG))
b.append(t(380, 334, "不能行的地方，礼替你免了", 8.8, INK))
save("lj2640a-quan-zhi-ba-zhe", tail(b, "不能行的地方，礼替你免了", "礼不要求你装出比实际更重的哀"))

b = head("哀有退坡，话也有退坡", "恩之杀也")
b.append(t(88, 230, "哀", 9, LG))
for i, (a, c) in enumerate([("三日", "不怠"), ("三月", "不解"), ("期", "悲哀"), ("三年", "忧")]):
    x = 170 + i * 140
    b.append(rc(x - 58, 200, 116, 58, "none", BR, 0.9))
    b.append(t(x, 226, a, 9.2, INK))
    b.append(t(x, 248, c, 8.0, LG))
b.append(t(88, 320, "言", 9, LG))
for i, (a, c) in enumerate([("斩衰", "唯而不对"), ("齐衰", "对而不言"), ("大功", "言而不议"), ("缌小功", "议不及乐")]):
    x = 170 + i * 140
    b.append(rc(x - 58, 290, 116, 58, "none", OCH if i == 0 else BR, 0.9))
    b.append(t(x, 316, a, 9.0, INK))
    b.append(t(x, 338, c, 7.4, LG))
save("lj2641a-en-zhi-sha", tail(b, "礼把「说不说话」也排成了梯子", "贤者不得过，不肖者不得不及"))

b = head("三节三观：三年走完，人才看清", "比终兹三节者")
for i, (a, c) in enumerate([("初丧至沐", "第一关"), ("十三月练", "第二关"), ("三年而祥", "第三关")]):
    x = 150 + i * 175
    b.append(rc(x - 76, 172, 152, 66, "none", BR, 0.9))
    b.append(t(x, 200, a, 9.2, INK))
    b.append(t(x, 222, c, 7.6, LG))
b.append(t(380, 268, "仁者观其爱　知者观其理　强者观其志", 8.8, OCH))
b.append(t(380, 300, "礼以治之，义以正之", 9.4, INK))
b.append(t(380, 330, "孝子 · 弟弟 · 贞妇，皆可得而察焉", 8.4, LG))
save("lj2642a-san-jie-san-guan", tail(b, "把看不见的德，变成看得见的行", "一部书从头到尾，只做这一件事"))
print("ok")
