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


# 2544 忧思
b = head("他与今人同住，与古人同坐", "今人与居，古人与稽／身可危也，而志不可夺也")
b.append(ln(60, 300, 700, 300, None, 1.0, BR))
b.append(person(200, 300, 62, INK, robe=True)); b.append(t(200, 322, "今人 · 同世而居", 7.6, INK))
b.append(person(320, 300, 62, LG, robe=True)); b.append(t(320, 322, "古人 · 意合", 7.6, LG))
b.append(rc(430, 186, 120, 114, "none", BR, 1.0, 3))
b.append(t(490, 178, "身", 7.6, BR))
for y in (208, 232, 256, 280):
    b.append(ln(550, y, 596, y, None, 0.8, OCH)); b.append(pth("M596,%s L588,%s L588,%s Z" % (y, y-4, y+4), OCH, OCH, 0.4))
b.append(t(602, 226, "谗谄比党而危之", 6.8, OCH, "start"))
b.append(t(602, 244, "身可危", 6.8, OCH, "start"))
b.append(ln(490, 300, 490, 326, None, 1.2, INK)); b.append(t(490, 342, "志不可夺", 8.2, INK))
b.append(t(120, 152, "上弗援", 7.4, LG))
b.append(ln(160, 158, 220, 250, None, 0.6, LINE))
b.append(t(250, 152, "下弗推", 7.4, LG))
b.append(ln(300, 158, 290, 250, None, 0.6, LINE))
b.append(t(380, 132, "今世行之，后世以为楷", 8.2, OCH))
b.append(t(380, 358, "忧不在己身之危，在百姓之病", 7.4, LG))
save("lj2544a-jin-ren-gu-ren", tail(b, "忧的不是自己的处境，是别人的病", "「起居竟信其志」——信，读作伸"))

# 2545 宽裕
b = head("他把方角磨掉，才合得上瓦", "毁方而瓦合／博学不穷，笃行不倦")
b.append(rc(110, 170, 120, 120, "none", BR, 1.1))
b.append(t(170, 162, "方 · 圭角", 7.6, BR))
for cx, cy, dx, dy in [(110, 170, 1, 1), (230, 170, -1, 1), (110, 290, 1, -1), (230, 290, -1, -1)]:
    b.append(ln(cx, cy, cx + 26 * dx, cy, None, 0.9, OCH)); b.append(ln(cx, cy, cx, cy + 26 * dy, None, 0.9, OCH))
b.append(t(170, 312, "去其大圭角", 7.2, OCH))
for r in range(3):
    y = 190 + r * 44
    for i2 in range(4):
        x = 400 + i2 * 62
        b.append(pth("M%s,%s a 30,30 0 0,1 60,0" % (x, y), "none", LG, 0.9))
b.append(t(560, 162, "瓦合 · 相入而不相碍", 7.6, LG))
b.append(ln(360, 150, 360, 300, None, 0.8, LINE))
b.append(t(380, 344, "学到不穷，行到不倦；穷不放纵，达不露怯", 7.4, LG))
save("lj2545a-bo-xue-bu-qiong", tail(b, "原则留在里面，棱角削在外面", "「去己之大圭角，下与众人小合」"))

# 2546 举贤援能
b = head("他举了仇人，也举了儿子", "内称不辟亲，外举不辟怨／程功积事")
b.append(ln(380, 200, 380, 130, None, 1.1, BR))
b.append(ln(180, 200, 580, 200, None, 1.1, BR))
b.append(ring(380, 200, 6, BR, 1.0))
b.append(t(380, 122, "程功积事", 9.0, INK))
b.append(ln(180, 200, 180, 216, None, 0.7, LINE)); b.append(ln(580, 200, 580, 216, None, 0.7, LINE))
b.append(rc(126, 216, 108, 40, "none", OCH, 1.0))
b.append(t(180, 241, "解狐 · 雠", 7.8, OCH))
b.append(rc(526, 216, 108, 40, "none", OCH, 1.0))
b.append(t(580, 241, "祁午 · 子", 7.8, OCH))
b.append(t(180, 282, "不为谄", 7.4, LG)); b.append(t(580, 282, "不为比", 7.4, LG))
b.append(t(160, 150, "外举不辟怨", 8.0, LG)); b.append(t(600, 150, "内称不辟亲", 8.0, LG))
b.append(t(380, 344, "苟利国家，不求富贵——荐人者是通道，不是庄家", 7.2, LG))
save("lj2546a-nei-cheng-bu-pi-qin", tail(b, "荐人者是通道，不是庄家", "祁奚两举：称其雠不为谄，立其子不为比"))

# 2547 任举
b = head("位子先让出去，人自己跑过去", "爵位相先／久相待，远相致")
for x, a, c in [(120, "告", "闻善"), (270, "示", "见善"), (420, "让", "爵位"), (570, "死", "患难")]:
    b.append(rc(x - 40, 120, 80, 46, "none", LINE, 0.9, 3))
    b.append(t(x, 140, a, 11, OCH))
    b.append(t(x, 158, c, 6.6, LG))
b.append(t(690, 146, "四相", 7.4, BR))
b.append(ln(60, 300, 700, 300, None, 1.0, BR))
b.append(person(210, 300, 62, INK, robe=True)); b.append(t(210, 322, "我 · 先让", 7.6, INK))
b.append(person(440, 300, 62, OCH, robe=True)); b.append(t(440, 322, "友 · 久在下位", 7.6, OCH))
b.append(rc(300, 226, 70, 36, "none", OCH, 1.0, 3)); b.append(t(335, 249, "位", 8.4, OCH))
b.append(ln(252, 262, 296, 244, None, 0.9, BR)); b.append(pth("M296,244 L288,241 L290,250 Z", BR, BR, 0.4))
b.append(pth("M492,272 Q570,240 632,214", "none", BR, 0.9, "4,4"))
b.append(t(600, 202, "远相致", 8.0, BR))
b.append(t(600, 236, "友在小国不得志", 6.6, LG))
b.append(t(380, 344, "同进同退：最容易的是说好话，最难的是让位子", 7.2, LG))
save("lj2547a-wen-shan-xiang-gao", tail(b, "最容易的是说好话，最难的是让位子", "「相先」郑注：相让也"))

# 2548 特立独行
b = head("话说出去，人就伏下来", "陈言而伏，静而正之／粗而翘之，又不急为")
b.append(rc(110, 196, 130, 84, "none", BR, 1.1, 4))
b.append(pth("M120,220 Q175,242 230,220", "none", LG, 1.0))
b.append(pth("M120,246 Q175,268 230,246", "none", LG, 1.0))
b.append(t(175, 188, "澡身浴德", 7.8, BR))
b.append(t(175, 302, "洗身，以德自清", 6.6, LG))
b.append(person(430, 300, 70, INK, robe=True))
b.append(t(430, 322, "陈言而伏", 7.8, INK))
for k2, (dx, dy) in enumerate([(0, 0), (24, -16), (48, -32)]):
    b.append(t(520 + dx, 236 + dy, "言", 8.4 + k2 * 1.2, OCH, "start", 1 - k2 * 0.28))
b.append(pth("M492,246 Q530,232 566,214", "none", OCH, 0.7, "2,4"))
b.append(t(612, 198, "不急为", 8.0, BR))
b.append(t(612, 216, "催得急，君答得快", 6.6, LG))
b.append(t(612, 232, "答得快，是把大事当小事", 6.6, LG))
for k2, lab in enumerate(["不高", "不多", "不轻", "不沮"]):
    b.append(t(140 + k2 * 70, 344, lab, 7.4, LG))
b.append(ln(110, 330, 400, 330, None, 0.8, LINE))
b.append(t(600, 344, "同弗与，异弗非", 7.4, BR))
save("lj2548a-zao-shen-yu-de", tail(b, "催得急，就是把大事当小事办", "「己为之疾，则君纳之速」"))

# 2549 规为
b = head("一国之封，他放在锱铢那一头", "虽分国如锱铢，不臣不仕")
b.append(ln(300, 180, 300, 120, None, 1.0, BR)); b.append(ln(160, 180, 440, 180, None, 1.0, BR))
b.append(ln(160, 180, 160, 200, None, 0.7, LINE)); b.append(ln(440, 180, 440, 200, None, 0.7, LINE))
b.append(rc(96, 200, 128, 52, "none", LG, 1.0)); b.append(t(160, 232, "分国", 8.4, LG))
b.append(rc(400, 200, 96, 52, "none", OCH, 1.0)); b.append(t(448, 232, "锱铢", 8.4, OCH))
b.append(t(380, 112, "视之轻重", 8.0, BR))
b.append(ln(300, 180, 300, 196, None, 0.7, BR))
b.append(person(620, 300, 58, INK, robe=True)); b.append(t(620, 322, "不臣 · 不仕", 7.6, INK))
b.append(ln(60, 300, 560, 300, None, 1.0, BR))
b.append(t(380, 344, "慎静尚宽，强毅以与人；博学以知服，砥厉廉隅", 7.0, LG))
save("lj2549a-shang-bu-chen-tian-zi", tail(b, "账算清了，一国之封只值几铢", "伯夷叔齐、长沮桀溺——孔疏所举"))

# 2550 交友
b = head("朋友不在场，他替他挡了那句话", "久不相见，闻流言不信")
b.append(ln(60, 300, 700, 300, None, 1.0, BR))
b.append(person(170, 300, 62, INK, robe=True)); b.append(t(170, 322, "友 · 久不相见", 7.6, INK))
b.append(person(600, 300, 62, OCH, robe=True)); b.append(t(600, 322, "我 · 守这一句", 7.6, OCH))
b.append(rc(300, 186, 160, 60, "none", LINE, 0.9, 3))
b.append(t(380, 222, "流言", 8.6, LG))
for y in (196, 216, 236):
    b.append(pth("M300,%s l-34,%s" % (y, 12), "none", LG, 0.8))
    b.append(pth("M460,%s l46,%s" % (y, 12), "none", OCH, 0.8))
b.append(t(560, 196, "不信", 8.4, OCH, "start"))
b.append(t(380, 150, "合志同方　营道同术", 8.4, BR))
b.append(t(380, 344, "同而进，不同而退——进退随义，不随人", 7.4, LG))
save("lj2550a-he-zhi-tong-fang", tail(b, "朋友不在场时，替他守一道门", "并立则乐，相下不厌"))

# 2551 尊让
b = head("八件事都做到了，他还是退开半步", "温良者仁之本也……犹且不敢言仁")
rows = [(140, "温良", "本"), (166, "敬慎", "地"), (192, "宽裕", "作"), (218, "孙接", "能"),
        (244, "礼节", "貌"), (270, "言谈", "文"), (296, "歌乐", "和"), (322, "分散", "施")]
for y, a, c in rows:
    b.append(t(300, y, a, 8.6, INK, "end"))
    b.append(ln(320, y - 3, 452, y - 3, None, 0.8, LINE))
    b.append(t(466, y, c, 8.6, OCH, "start"))
b.append(t(380, 118, "仁 · 由内而外八个位置", 8.2, BR))
b.append(ring(560, 232, 26, OCH, 0.9))
b.append(t(560, 236, "仁", 13, OCH))
b.append(ln(486, 232, 532, 232, None, 0.8, BR)); b.append(pth("M532,232 L524,228 L524,236 Z", BR, BR, 0.4))
b.append(t(560, 282, "不敢言仁", 8.0, LG))
b.append(t(380, 358, "做到了，不说——这一挪，就是尊让", 7.4, LG))
save("lj2551a-wen-liang-ren-zhi-ben", tail(b, "八件都做到了，还是不敢自称仁", "孔子嫌若斥己，假仁以为说"))

# 2552 夫子自谓
b = head("儒这个字，写在五个「不」上", "不陨穫于贫贱，不充诎于富贵……故曰儒")
b.append(ln(380, 96, 380, 330, None, 1.0, BR))
items = [(140, "贫贱", "不陨穫", "穷不失志"), (182, "富贵", "不充诎", "达不失节"),
         (224, "君王", "不慁", "不因受辱而违道"), (266, "长上", "不累", "不因系累而违道"),
         (308, "有司", "不闵", "不因病苦而违道")]
for y, a, c, d in items:
    b.append(t(364, y, a, 8.4, LG, "end"))
    b.append(ln(374, y - 9, 386, y + 3, None, 1.0, OCH)); b.append(ln(386, y - 9, 374, y + 3, None, 1.0, OCH))
    b.append(t(398, y, c, 8.6, INK, "start"))
    b.append(t(474, y, d, 6.8, LG, "start"))
b.append(t(380, 88, "五不 · 皆是不违道", 8.2, BR))
b.append(t(380, 358, "十七条铺到这里，只剩五个「不」和一个「儒」字", 7.4, LG))
save("lj2552a-bu-yun-huo", tail(b, "儒不是身份，是一条不肯挪的线", "首课破「服」，末课立「线」"))
print("ok")
