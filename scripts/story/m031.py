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

b = head("两国之君说话，却不直接说", "介绍而传命，弗敢质")
b.append(rc(90, 190, 120, 60, "none", BR, 0.9))
b.append(t(150, 226, "宾", 10, INK))
for i in range(3):
    x = 240 + i * 70
    b.append(rc(x, 200, 56, 40, "none", BR, 0.9))
    b.append(t(x + 28, 226, "介", 8.6, LG))
b.append(rc(460, 190, 120, 60, "none", OCH, 0.9))
b.append(t(520, 226, "主", 10, INK))
b.append(t(380, 290, "上公七介 · 侯伯五介 · 子男三介", 8.6, OCH))
b.append(t(380, 320, "人是尺子：几介，就把地位量出来了", 7.6, LG))
save("lj2625a-jie-shu", tail(b, "话要传，不要撞", "戴一层才见重"))

trio("五让三揖：走三步，退两步", "三让而后传命，三揖而后至阶",
     [("传命前", "三让"), ("入庙门", "三让"), ("升阶前", "三让 · 三揖")],
     "不让你说谦虚的话，让你做谦虚的事", "此揖让，主谓宾也", "lj2626a-wu-rang-san-yi",
     "每一次让都在说：「我不敢当」")

b = head("从边境迎到庙堂：四级", "君使士迎於竟，大夫郊劳")
for i, (a, c) in enumerate([("竟", "士迎"), ("近郊", "大夫郊劳"), ("大门", "君亲拜迎"), ("庙", "亲受 · 拜贶")]):
    x = 110 + i * 180
    b.append(rc(x - 70, 190, 140, 70, "none", OCH if i == 3 else BR, 0.9))
    b.append(t(x, 220, a, 10, INK))
    b.append(t(x, 242, c, 7.4, LG))
    if i < 3: b.append(ln(x + 74, 225, x + 106, 225, None, 0.9, LG))
b.append(t(380, 300, "拜的不是这个人，是「聘君之命来屈辱也」", 8.0, LG))
b.append(t(380, 330, "宾一路让，主一路敬", 8.6, OCH))
save("lj2627a-si-ying", tail(b, "礼不是单方面的低姿态", "两头都做到，才叫不相侵陵"))

trio("三摈与七事：谁出面即何义", "设大礼则宾客之，使臣则君臣也",
     [("卿·大夫·士", "三摈迎宾"), ("君亲礼宾", "待客"), ("臣致饔饩", "君臣")],
     "谁出面，就意味着这是什么性质的事", "宾私面私觌", "lj2628a-san-bin-qi-shi",
     "亲做的是待客，派做的是君臣")

b = head("比年小聘，三年大聘", "相厉以礼")
b.append(rc(110, 190, 220, 70, "none", BR, 0.9))
b.append(t(220, 220, "每年 小聘", 9, INK))
b.append(t(220, 242, "使大夫往", 7.4, LG))
b.append(rc(430, 190, 220, 70, "none", BR, 0.9))
b.append(t(540, 220, "三年 大聘", 9, INK))
b.append(t(540, 242, "使卿往", 7.4, LG))
b.append(t(380, 300, "聘而误：主君弗亲飨食", 8.6, OCH))
b.append(t(380, 330, "取消「亲」，就是最重的罚", 8.6, LG))
save("lj2629a-xiao-pin-da-pin", tail(b, "取消「亲」，就是最重的罚", "养诸侯而兵不用，自为正之具"))

b = head("最重的玉，要还回去", "轻财而重礼")
b.append(rc(110, 180, 220, 90, "none", BR, 0.9))
b.append(t(220, 212, "圭璋", 10, INK))
b.append(t(220, 236, "聘礼所用 · 必还", 7.6, LG))
b.append(rc(430, 180, 220, 90, "none", OCH, 0.9))
b.append(t(540, 212, "璧琮", 10, INK))
b.append(t(540, 236, "享礼所用 · 可留", 7.6, LG))
b.append(t(380, 300, "重者难报，用本物还之", 8.4, LG))
b.append(t(380, 326, "轻者易偿，以他物赠之", 8.4, LG))
save("lj2630a-huan-yu", tail(b, "把钱和礼分清楚", "礼要还，财可留"))

b = head("一张清单：供养不是请客", "主国待客，出入三积")
for i, (a, c) in enumerate([("五牢", "饪一腥二饩二"), ("米禾", "各三十车"), ("刍薪", "倍禾六十车"), ("乘禽", "日五双")]):
    x = 120 + i * 175
    b.append(rc(x - 72, 190, 144, 70, "none", BR, 0.9))
    b.append(t(x, 220, a, 9.4, INK))
    b.append(t(x, 242, c, 7.2, LG))
b.append(t(380, 300, "群介皆有饩牢，壹食再飨，燕与时赐无数", 8.0, LG))
b.append(t(380, 330, "厚的是那件事，不是这个人", 8.6, OCH))
save("lj2631a-dai-ke-zhi-hou", tail(b, "花在「事」上叫礼，花在「人」上叫贿", "钱花在哪里，是学问"))

b = head("一把两头的尺子", "不能均如此，然用财如此其厚者，尽之於礼也")
b.append(rc(90, 180, 200, 80, "none", BR, 0.9))
b.append(t(190, 212, "穷国", 9.4, INK))
b.append(t(190, 236, "无则从其实，不废礼", 7.2, LG))
b.append(rc(470, 180, 200, 80, "none", BR, 0.9))
b.append(t(570, 212, "富国", 9.4, INK))
b.append(t(570, 236, "尽于礼则止，不得过", 7.2, LG))
b.append(t(380, 290, "礼", 12, OCH))
b.append(t(380, 320, "奢侈与吝啬，是同一种失度", 8.2, LG))
save("lj2632a-jin-yu-li", tail(b, "奢侈与吝啬，在礼看来是同一种失度", "钱花在礼上，天下就安"))

b = head("渴不敢饮，饥不敢食", "聘射之礼，至大礼也")
b.append(rc(110, 175, 160, 70, "none", BR, 0.9))
b.append(t(190, 205, "酒清", 9.4, INK))
b.append(t(190, 228, "人渴不敢饮", 7.4, LG))
b.append(rc(300, 175, 160, 70, "none", BR, 0.9))
b.append(t(380, 205, "肉乾", 9.4, INK))
b.append(t(380, 228, "人饥不敢食", 7.4, LG))
b.append(rc(490, 175, 170, 70, "none", BR, 0.9))
b.append(t(575, 205, "日暮", 9.4, INK))
b.append(t(575, 228, "齐庄正齐不懈", 7.2, LG))
b.append(t(380, 290, "众人所难而君子行之 → 有行 → 有义 → 勇敢", 8.0, OCH))
b.append(t(380, 320, "勇力用于礼义战胜则无敌，用于争斗则乱人", 7.6, LG))
save("lj2633a-yi-zheng-tian", tail(b, "勇敢不是能打，是能守礼的耐力", "礼没走完，就不喝不吃"))

b = head("一块玉，十一种德", "君子比德於玉焉")
de = ["仁", "知", "义", "礼", "乐", "忠", "信", "天", "地", "德", "道"]
for i, d in enumerate(de):
    x = 110 + (i % 6) * 108
    y = 180 + (i // 6) * 64
    b.append(rc(x - 48, y, 96, 48, "none", OCH if i == 10 else BR, 0.9))
    b.append(t(x, y + 30, d, 10, INK))
b.append(t(380, 340, "从手感走到天道：摸温润 → 看纹理 → 听声音 → 通天地", 7.6, LG))
save("lj2634a-shi-yi-de", tail(b, "聘礼用玉，是因为人想成为玉", "言念君子，温其如玉"))
print("ok")
