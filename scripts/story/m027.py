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


# 2562 盘铭

# 2582 昏礼三重
b = head("昏礼不是喜事，是大事", "合二姓之好，上事宗庙，下继后世")
b.append(person(310, 300, 90, INK, True)); b.append(person(450, 300, 90, OCH, True))
b.append(t(310, 320, "壻", 7.6, LG)); b.append(t(450, 320, "妇", 7.6, LG))
for x, y, lab, c in [(380, 150, "上以事宗庙", BR), (380, 366, "下以继后世", BR), (620, 220, "合二姓之好", LG)]:
    b.append(t(x, y, lab, 8.6, c))
b.append(ln(380, 172, 380, 210, None, 0.8, LG))
b.append(ln(380, 344, 380, 320, None, 0.8, LG))
b.append(ln(560, 232, 500, 258, None, 0.8, LG))
b.append(t(380, 236, "五礼皆筵几于庙、听命于庙", 7.4, LG))
save("lj2582a-hun-li-zhi-zhong", tail(b, "昏礼不是喜事，是大事", "听命于庙：不由一家说了算"))

# 2583 亲迎
b = head("做一段、放一手、先一步", "父亲醮子而命之迎，男先于女也")
for i, (a, c) in enumerate([("父醮子", "替家去迎"), ("奠雁", "不敢自主"), ("御轮三周", "做一段便放手")]):
    x = 160 + i * 220
    b.append(rc(x - 84, 180, 168, 84, "none", OCH if i == 2 else BR, 1.0))
    b.append(t(x, 212, a, 10, INK))
    b.append(t(x, 240, c, 7.6, LG))
b.append(t(380, 300, "先俟于门外：先到一步，然后等她", 8.2, OCH))
b.append(ln(60, 330, 700, 330, None, 0.8, BR))
b.append(t(380, 352, "六礼之中，唯亲迎是壻亲往", 7.4, LG))
save("lj2583a-qin-ying", tail(b, "做一段、放一手、先一步", "男先于女，此后一生之次序定于此"))

# 2584 合卺
b = head("你的那一半，是我的一半", "共牢而食，合卺而酳")
b.append(pth("M270,240 Q380,180 370,250 Q380,320 270,260 Z", "none", BR, 1.0))
b.append(pth("M490,240 Q380,180 390,250 Q380,320 490,260 Z", "none", BR, 1.0))
b.append(t(300, 350, "一瓠剖为两瓢", 8.0, LG))
b.append(t(460, 350, "各执一瓢而酳", 8.0, LG))
b.append(ln(380, 200, 380, 300, "3 4", 0.6, LINE))
b.append(t(380, 150, "共牢：同一牲之俎", 8.4, OCH))
b.append(t(380, 386, "合体，同尊卑——此席无高下", 7.6, OCH))
save("lj2584a-gong-lao-he-jin", tail(b, "你的那一半，是我的一半", "一片不成器，两片才成卺"))

# 2585 四层递推
b = head("别 → 义 → 亲 → 正", "敬慎重正，而后亲之")
b.append(t(380, 150, "先敬，后亲", 9.4, OCH))
for i, (a, c) in enumerate([("男女有别", "各是独立的人"), ("夫妇有义", "有恩有义"), ("父子有亲", "孝慈生"), ("君臣有正", "忠由此推")]):
    x = 110 + i * 170
    y = 220
    b.append(rc(x - 64, y, 128, 56, "none", BR if i < 3 else OCH, 0.9))
    b.append(t(x, y + 24, a, 8.2, INK))
    b.append(t(x, y + 44, c, 6.6, LG))
    if i < 3:
        b.append(t(x + 85, y + 26, "→", 9, BR))
b.append(t(380, 366, "昏礼者，礼之本也", 8.6, OCH))
save("lj2585a-jing-shen-er-hou-qin", tail(b, "先敬后亲，次序不可倒", "无敬之亲，久必离异"))

# 2586 五字五分量
b = head("五个字，五种分量", "始於冠，本於昏，重於丧祭，尊於朝聘，和於射乡")
for i, (a, c, d) in enumerate([("始", "冠", "犹根"), ("本", "昏", "犹幹"), ("重", "丧祭", "报亲"), ("尊", "朝聘", "上下"), ("和", "射乡", "乡邻")]):
    x = 90 + i * 145
    b.append(rc(x - 56, 180, 112, 100, "none", OCH if i == 4 else BR, 1.0))
    b.append(t(x, 216, a, 14, OCH if i == 4 else INK))
    b.append(t(x, 244, c, 8.2, LG))
    b.append(t(x, 264, d, 7.0, LG))
b.append(ln(60, 320, 700, 320, None, 1.0, BR))
b.append(t(380, 346, "此礼之大体也", 8.4, INK))
save("lj2586a-li-zhi-wu-ti", tail(b, "五个字，五种分量", "冠是根，昏是幹"))

# 2587 三日三步
b = head("三天走三步：认人、做事、接位", "成妇礼 · 明妇顺 · 著代")
for i, (a, c, d) in enumerate([("第一日", "执笲见舅姑", "认人"), ("第二日", "特豚馈食", "做事"), ("第三日", "飨妇，降自阼阶", "接位")]):
    x = 150 + i * 230
    b.append(rc(x - 90, 180, 180, 100, "none", OCH if i == 2 else BR, 1.0))
    b.append(t(x, 208, a, 8.4, LG))
    b.append(t(x, 236, c, 8.6, INK))
    b.append(t(x, 262, d, 9.0, OCH))
b.append(t(380, 320, "枣栗取早自谨敬，段脩取断断自修饰", 7.4, LG))
b.append(t(380, 348, "姑把阼阶让出来，就是把这个家让出来", 7.4, OCH))
save("lj2587a-san-ri-san-li", tail(b, "顺不是嘴上说的，是端上来的那碗肉", "一场交接，只用一次下台阶完成"))

# 2588 妇顺三层
b = head("先顺舅姑，次和室人，然后当于夫", "所以重责妇顺焉也")
for i, (a, c) in enumerate([("舅姑", "对长辈"), ("室人", "对同辈"), ("夫", "然后才称")]):
    x = 150 + i * 230
    b.append(ring(x, 215, 52, OCH if i == 2 else BR, 1.0))
    b.append(t(x, 212, a, 10, INK))
    b.append(t(x, 236, c, 7.0, LG))
b.append(ln(60, 300, 700, 300, None, 0.9, BR))
b.append(t(380, 328, "成丝麻布帛之事，审守委积盖藏", 8.0, LG))
b.append(t(380, 354, "有产出、守得住，才叫顺", 7.6, OCH))
save("lj2588a-fu-shun-san-shi", tail(b, "顺是能力，不是姿态", "不顺舅姑，虽有善者，犹不为称夫"))

# 2589 四德
b = head("嫁前三个月，一场岗前培训", "教以妇德、妇言、妇容、妇功")
for i, (a, c) in enumerate([("妇德", "贞顺"), ("妇言", "辞令"), ("妇容", "婉娩"), ("妇功", "丝麻")]):
    x = 130 + i * 165
    b.append(rc(x - 62, 190, 124, 76, "none", BR, 0.9))
    b.append(t(x, 222, a, 9.6, INK))
    b.append(t(x, 248, c, 8.2, OCH))
b.append(t(380, 300, "教成，祭之：牲用鱼，芼之以蘋藻", 8.2, LG))
b.append(t(380, 328, "皆水物、阴类，告事而已，非正祭", 7.2, LG))
b.append(t(380, 356, "这门手艺学成了，可以出门了", 7.6, OCH))
save("lj2589a-si-de-zhi-jiao", tail(b, "这门手艺学成了，可以出门了", "不是嫁过去再学，是走之前专门学"))

# 2590 内外两套
b = head("一百二十对一百二十", "天子听男教，后听女顺")
b.append(rc(80, 170, 260, 150, "none", BR, 1.0))
b.append(t(210, 158, "外治", 8.6, BR))
for i, lab in enumerate(["六官", "三公", "九卿", "大夫", "元士"]):
    b.append(t(210, 200 + i * 24, lab, 7.8, INK))
b.append(rc(420, 170, 260, 150, "none", OCH, 1.0))
b.append(t(550, 158, "内治", 8.6, OCH))
for i, lab in enumerate(["六宫", "三夫人", "九嫔", "世妇", "御妻"]):
    b.append(t(550, 200 + i * 24, lab, 7.8, INK))
b.append(t(380, 344, "取其相应，有象大数——不是需要这么多人，是要对得上", 7.2, LG))
b.append(t(380, 370, "内治，妇学之法也：内政落在教", 7.6, OCH))
save("lj2590a-nei-wai-liang-tao-guan", tail(b, "一百二十对一百二十", "内外是同一件事的两面"))

# 2591 日月之责
b = head("天出问题，说明人这边有账没结", "男教不修，日为之食；妇顺不修，月为之食")
b.append(ring(220, 220, 46, BR, 1.2))
b.append(t(220, 226, "日", 13, BR))
b.append(ring(400, 220, 44, LG, 1.0))
b.append(t(400, 226, "月", 12, LG))
b.append(t(220, 300, "男教不修 → 日食", 8.0, LG))
b.append(t(400, 300, "妇顺不修 → 月食", 8.0, LG))
b.append(t(600, 210, "素服", 9.6, OCH)); b.append(t(600, 234, "修六官之职", 7.4, LG))
b.append(t(380, 348, "適之言责也：不是天怒，是天讨账", 7.6, OCH))
b.append(t(380, 372, "为天王斩衰，为后齐衰：把国认成家", 7.4, LG))
save("lj2591a-ri-yue-zhi-ze", tail(b, "出了事，先查自己那一摊", "换上素服，把活重干一遍"))
print("ok")
