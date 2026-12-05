# -*- coding: utf-8 -*-
"""v0.1.323 投壶 故事图（图一）22 幅，纯 SVG，760x400。"""
import os, math
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "book", "story")
os.makedirs(OUT, exist_ok=True)
INK, OCH, BR, LG, LINE, PAPER = "#25211D", "#994433", "#7C6D5C", "#9A9186", "#DCD5C8", "#F7F4EE"
F = 'font-family="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"'

def t(x, y, s, size=8.4, fill=INK, anchor="middle", ls=0, op=1):
    extra = ' letter-spacing="%s"' % ls if ls else ""
    o = ' opacity="%s"' % op if op != 1 else ""
    return '<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s"%s%s %s>%s</text>' % (
        x, y, size, fill, anchor, extra, o, F, s)

def ln(x1, y1, x2, y2, dash=None, w=0.8, stroke=LINE):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, stroke, w, d)

def rc(x, y, w, h, fill="none", stroke=INK, sw=0.8, rx=0, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (
        x, y, w, h, rx, fill, stroke, sw, d)

def pth(d, fill="none", stroke=INK, sw=0.9, dash=None, op=1):
    da = ' stroke-dasharray="%s"' % dash if dash else ""
    o = ' opacity="%s"' % op if op != 1 else ""
    return '<path d="%s" fill="%s" stroke="%s" stroke-width="%s"%s%s/>' % (d, fill, stroke, sw, da, o)

def dot(x, y, r=2.0, fill=INK, op=1):
    o = ' opacity="%s"' % op if op != 1 else ""
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"%s/>' % (x, y, r, fill, o)

def ring(x, y, r=3.0, stroke=OCH, sw=0.9):
    return '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, stroke, sw)

def arr(x1, y1, x2, y2, stroke=BR, sw=0.9, dash=None):
    ang = math.atan2(y2 - y1, x2 - x1)
    L, a = 5.0, 0.42
    xa, ya = x2 - L * math.cos(ang - a), y2 - L * math.sin(ang - a)
    xb, yb = x2 - L * math.cos(ang + a), y2 - L * math.sin(ang + a)
    return ln(x1, y1, x2, y2, dash, sw, stroke) + '<path d="M%s,%s L%s,%s L%s,%s" fill="%s"/>' % (xa, ya, x2, y2, xb, yb, stroke)

def arc(x, y, r, a1, a2, stroke=LG, sw=0.8):
    def pt(a):
        return x + r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a))
    x1, y1 = pt(a1); x2, y2 = pt(a2)
    large = 1 if abs(a2 - a1) > 180 else 0
    return '<path d="M%s,%s A%s,%s 0 %s 0 %s,%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x1, y1, r, r, large, x2, y2, stroke, sw)

def hu(x, y, s=1.0, fill="none", stroke=INK, sw=1.0):
    """壶：以 (x,y) 为底心，s 缩放。颈细腹鼓。"""
    p = ("M%s,%s C%s,%s %s,%s %s,%s L%s,%s C%s,%s %s,%s %s,%s "
         "C%s,%s %s,%s %s,%s %s,%s L%s,%s")
    pts = [
        (x - 7 * s, y), (x - 9 * s, y - 4 * s), (x - 12 * s, y - 12 * s), (x - 12 * s, y - 16 * s),
        (x - 5 * s, y - 17 * s),
        (x - 5 * s, y - 36 * s), (x - 8 * s, y - 40 * s), (x - 8 * s, y - 46 * s), (x - 8 * s, y - 52 * s),
        (x + 8 * s, y - 52 * s),
        (x + 8 * s, y - 46 * s), (x + 8 * s, y - 40 * s), (x + 5 * s, y - 36 * s),
        (x + 5 * s, y - 17 * s), (x + 12 * s, y - 16 * s), (x + 12 * s, y - 12 * s), (x + 9 * s, y - 4 * s),
        (x + 7 * s, y)]
    d = "M%s,%s " % (pts[0][0], pts[0][1])
    d += "C%s,%s %s,%s %s,%s " % (pts[1] + pts[2] + pts[3])
    d += "L%s,%s " % pts[4]
    d += "C%s,%s %s,%s %s,%s " % (pts[5] + pts[6] + pts[7])
    d += "L%s,%s " % pts[8]
    d += "L%s,%s " % pts[9]
    d += "C%s,%s %s,%s %s,%s " % (pts[10] + pts[11] + pts[12])
    d += "L%s,%s " % pts[13]
    d += "C%s,%s %s,%s %s,%s " % (pts[14] + pts[15] + pts[16])
    d += "L%s,%s" % pts[17]
    return pth(d, fill, stroke, sw)

def person(x, y, h=34, stroke=INK, fill=None, sw=0.9):
    """简人：y 为足底。"""
    r = h * 0.16
    cy = y - h + r
    s = dot(x, cy, r, fill or PAPER) if not fill else dot(x, cy, r, fill)
    s = s.replace("/>", ' stroke="%s" stroke-width="%s"/>' % (stroke, sw))
    s += ln(x, cy + r, x, y - h * 0.34, None, sw, stroke)
    s += pth("M%s,%s L%s,%s" % (x, y - h * 0.34, x - h * 0.14, y), stroke=stroke, sw=sw)
    s += pth("M%s,%s L%s,%s" % (x, y - h * 0.34, x + h * 0.14, y), stroke=stroke, sw=sw)
    s += pth("M%s,%s L%s,%s" % (x, cy + r * 1.3, x - h * 0.16, cy + r * 1.3 + h * 0.26), stroke=stroke, sw=sw)
    s += pth("M%s,%s L%s,%s" % (x, cy + r * 1.3, x + h * 0.16, cy + r * 1.3 + h * 0.26), stroke=stroke, sw=sw)
    return s

def head(title, sub=""):
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">',
         rc(0.5, 0.5, 759, 399, PAPER, BR, 0.8),
         t(380, 38, title, 15),
         t(380, 60, sub, 9.5, LG)]
    return s

def tail(body, concl, note=""):
    s = list(body)
    if note:
        s.append(t(380, 366, note, 7.2, LG))
    s.append(t(380, 386, concl, 8.2, INK, ls=0.6))
    s.append("</svg>")
    return "\n".join(s)

def save(key, txt):
    p = os.path.join(OUT, key + ".html")
    open(p, "w", encoding="utf-8").write(txt)

# ---------------------------------------------------------------- 2524
def f2524a():
    b = head("三样器物，三个人，都在西阶", "主人奉矢 / 司射奉中 / 使人执壶")
    b.append(ln(60, 300, 700, 300, None, 1.0, BR))
    b.append(ln(606, 300, 606, 120, None, 0.9, BR))
    b.append(t(620, 126, "西阶", 8.0, BR, "start"))
    b.append(t(60, 316, "阼阶", 7.6, LG, "start"))
    b.append(person(140, 300, 46))
    b.append(t(140, 322, "主人 · 奉矢", 8.2, INK))
    for i in range(3):
        b.append(ln(158 + i * 8, 258 - i * 2, 184 + i * 8, 258 - i * 2, None, 1.4, OCH))
    b.append(t(200, 254, "矢三", 7.0, OCH, "start"))
    b.append(person(360, 300, 46))
    b.append(t(360, 322, "司射 · 奉中", 8.2, INK))
    b.append(rc(392, 252, 30, 16, "none", INK, 0.9, 2))
    b.append(pth("M400,252 C400,245 414,245 414,252", stroke=INK, sw=0.9))
    b.append(t(430, 264, "中（鹿中，盛筭）", 7.2, BR, "start"))
    b.append(person(540, 300, 46))
    b.append(t(540, 322, "使人 · 执壶", 8.2, INK))
    b.append(hu(540, 262, 0.5))
    b.append(t(576, 232, "壶", 7.4, OCH, "start"))
    b.append(t(700, 316, "皆西阶上，北面，欲就宾处", 7.2, LG, "end"))
    save("lj2524a-zhu-ren-feng-shi", tail(b, "三器三位：礼先给人各一个位置，再给事一个开头", "「唯云使人、不言官者，以贱略之也」——连省略都有分寸"))

def f2524b():
    b = head("三请三辞，一句比一句重", "敢辞 → 敢固辞 → 固辞不得命")
    rows = [("主人", "某有枉矢哨壶，请以乐宾", OCH, "start"),
            ("宾", "子有旨酒嘉肴，某既赐矣，又重以乐，敢辞", INK, "end"),
            ("主人", "枉矢哨壶不足辞也，敢以请", OCH, "start"),
            ("宾", "某既赐矣，又重以乐，敢固辞", INK, "end"),
            ("主人", "枉矢哨壶不足辞也，敢固以请", OCH, "start"),
            ("宾", "某固辞不得命，敢不敬从", BR, "end")]
    y = 96
    for i, (who, say, col, an) in enumerate(rows):
        x = 380 - 4 if an == "start" else 380 + 4
        b.append(t(x, y, say, 8.0, col, an))
        b.append(t(380, y + 12, who, 6.8, LG, "middle"))
        if i < len(rows) - 1:
            b.append(ln(380, y + 18, 380, y + 28, "2,4"))
        y += 40
    b.append(ln(70, 90, 70, 330, None, 0.8, LINE))
    b.append(t(70, 84, "请", 7.4, LG))
    b.append(t(690, 84, "辞", 7.4, LG))
    save("lj2524b-zhu-ren-feng-shi", tail(b, "把自己说低一分，对方才好高一分地答应", "三辞而后从——不是推托，是让这一个「诺」有重量"))

# ---------------------------------------------------------------- 2525
def f2525a():
    b = head("一个拜，一个转身", "宾再拜受 · 主人般还曰辟")
    b.append(ln(70, 300, 690, 300, None, 1.0, BR))
    b.append(person(240, 300, 46))
    b.append(t(240, 320, "宾 · 再拜受", 8.2, INK))
    b.append(person(520, 300, 46))
    b.append(t(520, 320, "主人 · 般还", 8.2, OCH))
    b.append(arc(240, 300, 60, 100, 60, LG, 0.9))
    b.append(arr(292, 240, 300, 232, LG, 0.8))
    b.append(t(310, 226, "拜", 8.0, LG, "start"))
    b.append(arc(520, 300, 62, 120, 150, OCH, 0.9))
    b.append(arr(466, 240, 458, 232, OCH, 0.8))
    b.append(t(452, 226, "辟（转身）", 8.0, OCH, "end"))
    b.append(t(380, 356, "受人之敬，也要辞；辞了才受，敬才成立", 7.3, LG))
    save("lj2525a-bin-zai-bai-shou", tail(b, "拜者与被拜者同时退——这就是「俱南面相就」的前一刻", "疏：「欲止宾之拜也」——不是不领情，是不敢当"))

def f2525b():
    b = head("两楹之间，主东宾西，授矢", "已拜，受矢，进即两楹间，退反位，揖宾就筵")
    b.append(ln(60, 300, 700, 300, None, 1.0, BR))
    b.append(ln(200, 300, 200, 110, None, 0.8, LINE))
    b.append(ln(560, 300, 560, 110, None, 0.8, LINE))
    b.append(t(200, 104, "楹", 8.0, LG))
    b.append(t(560, 104, "楹", 8.0, LG))
    b.append(person(330, 300, 44))
    b.append(person(430, 300, 44))
    b.append(t(330, 320, "主人（东）", 8.0, OCH))
    b.append(t(430, 320, "宾（西）", 8.0, INK))
    b.append(ln(348, 246, 412, 246, None, 0.9, OCH))
    b.append(dot(380, 246, 2.2, OCH))
    b.append(t(380, 234, "授矢", 7.6, OCH))
    b.append(arr(330, 330, 250, 330, LG, 0.7, "2,4"))
    b.append(t(240, 336, "退反位", 7.0, LG, "start"))
    b.append(arr(430, 330, 510, 330, LG, 0.7, "2,4"))
    b.append(t(520, 336, "揖宾就筵", 7.0, LG, "start"))
    save("lj2525b-bin-zai-bai-shou", tail(b, "一个不肯受拜的人，反而走得更近", "辞让不是疏远，是把位置摆正之后再相接"))

# ---------------------------------------------------------------- 2526
def f2526a():
    b = head("礼跟着光走", "室中 · 堂上 · 庭中，各随光明之处")
    xs = [(160, "室中", "五扶 / 五尺", 0.35), (380, "堂上", "七扶 / 七尺", 0.7), (600, "庭中", "九扶 / 九尺", 1.0)]
    for x, name, num, lt in xs:
        b.append(rc(x - 80, 100, 160, 176, "none", LINE, 0.8))
        b.append(dot(x + 56, 122, 5 + 7 * lt, OCH, 0.16 + 0.22 * lt))
        b.append(t(x, 126, name, 9.0, INK))
        b.append(ln(x - 54, 176, x + 54, 176, None, 0.7, LINE))
        b.append(t(x, 188, "席", 6.8, LG))
        b.append(hu(x, 250, 0.4, "none", BR, 0.8))
        b.append(ln(x - 4, 262, x + 4, 262, None, 0.0, PAPER))
        b.append(t(x, 272, "壶", 6.6, BR))
        b.append(t(x, 292, num, 7.6, OCH))
        b.append(t(x, 306, "距席二矢半", 6.8, LG))
    b.append(t(380, 330, "日中则于室　日晚则于堂　太晚则于庭", 8.0, BR))
    save("lj2526a-si-she-jin-du-hu", tail(b, "地方变了，分寸不变——距席总是二矢半", "礼不与人争光：人走到哪里亮，礼就在哪里行"))

def f2526b():
    b = head("矢随地长，三处三长", "室中五扶 · 堂上七扶 · 庭中九扶（四指曰扶，广四寸）")
    data = [("室中", 5, 200), ("堂上", 7, 250), ("庭中", 9, 290)]
    for i, (name, fu, w) in enumerate(data):
        y = 130 + i * 78
        b.append(t(120, y + 4, name, 8.6, INK, "end"))
        b.append(ln(140, y, 140 + w, y, None, 1.4, OCH if i == 2 else BR))
        b.append(pth("M%s,%s L%s,%s L%s,%s" % (140 + w, y, 140 + w - 8, y - 3, 140 + w - 8, y + 3), OCH if i == 2 else BR, OCH if i == 2 else BR, 0.6))
        b.append(dot(140, y, 2.4, INK))
        b.append(t(150 + w, y + 4, "%s 扶（约 %s）" % (fu, ["二尺", "二尺八寸", "三尺六寸"][i]), 7.6, BR, "start"))
    b.append(ln(140, 100, 140, 330, None, 0.7, LINE))
    b.append(t(140, 94, "本端", 6.8, LG))
    b.append(t(380, 350, "矢长随地方广狭，壶距席却不随", 7.8, LG))
    save("lj2526b-si-she-jin-du-hu", tail(b, "变的是矢与地方，不变的是那个「二矢半」", "四指为扶——以身为度，礼在手上"))

# ---------------------------------------------------------------- 2527
def f2527a():
    b = head("本末不倒，才算入", "顺投为入 · 以末入者不名为入")
    b.append(ln(90, 316, 670, 316, None, 1.0, BR))
    b.append(hu(250, 300, 0.75))
    b.append(hu(510, 300, 0.75))
    b.append(t(250, 322, "顺投（矢本入）", 8.4, OCH))
    b.append(t(510, 322, "以末入", 8.4, LG))
    b.append(ln(250, 150, 250, 236, None, 1.6, OCH))
    b.append(dot(250, 150, 3.2, OCH))
    b.append(ln(510, 150, 510, 236, "3,4", 1.6, LG))
    b.append(dot(510, 150, 3.2, LG))
    b.append(ring(250, 250, 12, OCH, 1.0))
    b.append("<path d=\"M504,244 L516,256 M516,244 L504,256\" stroke=\"%s\" stroke-width=\"1.0\"/>" % LG)
    b.append(t(600, 200, "本（粗端）", 7.4, OCH, "start"))
    b.append(t(600, 214, "末（细端）", 7.4, LG, "start"))
    b.append(t(150, 200, "释一筭", 7.4, OCH, "start"))
    b.append(t(150, 214, "不释", 7.4, LG, "start"))
    save("lj2527a-shun-tou-wei-ru", tail(b, "矢有本末，人也有本末——倒着进去，入也不算", "「本」不是技术上的一端，是这件事该有的方向"))

def f2527b():
    b = head("一马从二马：以少足多", "三马既立，请庆多马")
    # 左 2 + 右 1
    b.append(t(250, 108, "宾党 二胜", 8.6, INK))
    b.append(t(510, 108, "主党 一胜", 8.6, LG))
    for i in range(2):
        b.append(rc(190 + i * 62, 126, 46, 34, "none", OCH, 1.0))
        b.append(t(213 + i * 62, 148, "马", 9.4, OCH))
    b.append(rc(482, 126, 46, 34, "none", LG, 1.0, 0, "3,4"))
    b.append(t(505, 148, "马", 9.4, LG))
    b.append(arr(505, 190, 320, 214, LG, 1.0))
    b.append(t(430, 216, "以少足益于多", 7.6, LG))
    b.append(t(380, 246, "成 三 马", 10.5, BR, ls=2))
    for i in range(3):
        b.append(rc(268 + i * 56, 258, 44, 30, "none", BR, 1.0))
        b.append(t(290 + i * 56, 278, "马", 9.0, BR))
    b.append(ln(120, 300, 640, 300, "2,5"))
    b.append(t(380, 320, "一胜不得庆", 8.0, INK))
    save("lj2527b-shun-tou-wei-ru", tail(b, "一胜不庆：庆的不是赢一次，是赢得成", "「以助胜者为荣」——把别人的一分也记成他的荣"))

# ---------------------------------------------------------------- 2528
def f2528a():
    b = head("节要匀，矢要落在节上", "请奏《貍首》，间若一")
    x0, y0 = 90, 210
    for i in range(9):
        x = x0 + i * 70
        b.append(ln(x, 176, x, 196, None, 0.8, LINE))
        b.append(t(x, 168, "♪", 10.0, BR if i % 2 == 0 else LG))
    b.append(ln(x0, 236, x0 + 8 * 70, 236, None, 0.7, BR))
    for i in (2, 5):
        x = x0 + i * 70
        b.append(arr(x - 34, 296, x, 250, OCH, 1.0))
        b.append(dot(x, 246, 3.0, OCH))
    b.append(t(380, 318, "疏数如一　→　听之以为志，取投合于乐节", 7.8, LG))
    b.append(t(380, 340, "不止入壶，还要合节", 8.4, INK))
    save("lj2528a-zou-li-shou", tail(b, "不是投得准，是投得合", "乐在这里不是伴奏，是标准——节不匀，投无从合"))

def f2528b():
    b = head("礼越轻，乐越早", "乡射三番，第三番用乐；投壶头一番即用乐")
    b.append(t(120, 118, "乡射", 8.8, INK, "start"))
    for i in range(3):
        x = 160 + i * 160
        hot = (i == 2)
        b.append(rc(x, 130, 120, 30, "none", OCH if hot else LINE, 1.1 if hot else 0.9))
        b.append(t(x + 60, 149, "第%s番" % "一二三"[i], 7.6, OCH if hot else LG))
        if hot:
            b.append(t(x + 60, 120, "用乐", 7.4, OCH))
    b.append(ln(160, 178, 640, 178, "2,5"))
    b.append(t(120, 224, "投壶", 8.8, INK, "start"))
    for i in range(3):
        x = 160 + i * 160
        hot = (i == 0)
        b.append(rc(x, 236, 120, 30, "none", OCH if hot else LINE, 1.1 if hot else 0.9))
        b.append(t(x + 60, 255, "第%s番" % "一二三"[i], 7.6, OCH if hot else LG))
        if hot:
            b.append(t(x + 60, 226, "用乐", 7.4, OCH))
    b.append(ln(160, 284, 640, 284, "2,5"))
    b.append(t(380, 306, "投壶礼轻，主于欢乐故也", 7.8, BR))
    save("lj2528b-zou-li-shou", tail(b, "礼越轻，乐越早——分寸不看热闹，看轻重", "乡射礼重则缓，投壶礼轻则速：同一套乐，两种用法"))

# ---------------------------------------------------------------- 2529
def f2529a():
    b = head("拾：你投一支，我投一支", "请拾投 —— 拾，更也")
    b.append(ln(80, 300, 680, 300, None, 1.0, BR))
    b.append(hu(380, 288, 0.62))
    b.append(person(200, 300, 42))
    b.append(person(560, 300, 42))
    b.append(t(200, 320, "宾党", 8.2, INK))
    b.append(t(560, 320, "主党", 8.2, INK))
    b.append(pth("M214,258 Q300,196 372,232", "none", OCH, 0.9)+arr(350,214,374,230,OCH,0.9))
    b.append(pth("M546,258 Q470,196 392,236", "none", BR, 0.9, "3,4")+arr(414,214,390,232,BR,0.9,"3,4"))
    b.append(t(300, 190, "一投", 7.4, OCH))
    b.append(t(470, 190, "一投", 7.4, BR))
    b.append(t(380, 340, "不得以前既入喜悦，不待后人而己频投", 7.5, LG))
    save("lj2529a-qing-shi-tou", tail(b, "「比投不释」不是苛法，是这一字的必然——不交替，礼就断了", "交递之间，胜负才有对手"))

def f2529b():
    b = head("一入一算，宾右主左", "有入者，则司射坐而释一筭焉")
    b.append(ln(80, 306, 680, 306, None, 1.0, BR))
    b.append(person(380, 306, 46))
    b.append(t(380, 326, "司射 · 东面坐", 8.2, INK))
    for i in range(4):
        b.append(rc(470 + i * 22, 286, 16, 5, "none", INK, 0.7))   # 右 宾党 ans
    for i in range(3):
        b.append(rc(190 + i * 22, 286, 16, 5, "none", INK, 0.7))   # 左 主党
    b.append(t(560, 276, "宾党（右 · 南）", 7.4, BR))
    b.append(t(240, 276, "主党（左 · 北）", 7.4, BR))
    b.append(ln(380, 250, 380, 200, None, 0.7, LINE))
    b.append(t(380, 194, "筭　筭　筭　筭", 8.0, LG))
    save("lj2529b-qing-shi-tou", tail(b, "胜负从第一矢就开始记，只是记的人不出声", "「已投者退，各反其位」——连退，都有位置"))

# ---------------------------------------------------------------- 2530
def f2530a():
    b = head("二算为纯，一算为奇", "一纯以取，一筭为奇；十纯则缩而委之")
    b.append(t(210, 130, "纯　二筭为一全", 8.0, OCH))
    for i in range(4):
        b.append(ln(140 + i * 26, 190, 140 + i * 26, 172, None, 1.3, OCH))
    b.append(rc(128, 198, 100, 16, "none", OCH, 0.9, 2, "2,4"))
    b.append(t(178, 232, "一纯一取", 7.2, OCH))
    b.append(t(178, 246, "成双而数", 6.8, LG))
    b.append(t(540, 130, "奇　余一为单", 8.0, BR))
    b.append(ln(528, 190, 528, 172, None, 1.3, BR))
    b.append(rc(516, 198, 24, 16, "none", BR, 0.9, 2, "2,4"))
    b.append(t(528, 232, "一筭为奇", 7.2, BR))
    b.append(t(528, 246, "缩诸纯下", 6.8, LG))
    b.append(ln(380, 200, 380, 274, "2,5"))
    b.append(t(380, 292, "假令十数则云五纯，九筭则云九奇", 7.2, LG))
    b.append(t(380, 312, "数的时候成双，报的时候才说得出「若干纯」", 7.6, INK))
    save("lj2530a-zu-tou-qing-shu", tail(b, "两个才成一个整数——礼连算数都不肯零散", "成双不是算术，是让人与人不零散地相较"))

def f2530b():
    b = head("一句话，把输赢说成了才艺", "某贤于某若干纯")
    words = [("某", "胜方", 150, OCH), ("贤于", "胜", 320, BR), ("某", "负方", 470, INK), ("若干纯", "几双", 610, LG)]
    b.append(ln(90, 210, 690, 210, None, 0.8, LINE))
    for w, g, x, c in words:
        b.append(t(x, 200, w, 13.0, c))
        b.append(t(x, 228, g, 7.2, LG))
    b.append(t(380, 268, "以胜为贤，尚技艺也　—— 郑注", 7.8, BR))
    b.append(t(380, 300, "若曰「你输三分」，这一局就只剩输；", 7.4, INK))
    b.append(t(380, 316, "若曰「某贤于某五纯」，输的人也还有技艺。", 7.4, INK))
    save("lj2530b-zu-tou-qing-shu", tail(b, "礼的语言在这里露了底：明明在比输赢，说的是「贤」", "措辞不是修饰，是把人放在什么位置上看"))

# ---------------------------------------------------------------- 2531
def kneel(x, y, h=40, stroke=INK):
    """跪者：y 为膝着地之线。"""
    r = h * 0.15
    cy = y - h * 0.78
    o = dot(x, cy, r, PAPER).replace("/>", ' stroke="%s" stroke-width="0.9"/>' % stroke)
    o += ln(x, cy + r, x, y - h * 0.26, None, 0.9, stroke)                       # 身
    o += pth("M%s,%s L%s,%s" % (x, y - h * 0.26, x - h * 0.2, y), stroke=stroke, sw=0.9)   # 股
    o += pth("M%s,%s L%s,%s" % (x - h * 0.2, y, x + h * 0.16, y), stroke=stroke, sw=0.9)   # 胫
    o += pth("M%s,%s L%s,%s" % (x, cy + r * 1.4, x + h * 0.22, cy + r * 1.4 + h * 0.2), stroke=stroke, sw=0.9)
    return o

def f2531a():
    b = head("一个跪着奉觞，一个跪着答", "当饮者皆跪，奉觞曰「赐灌」；胜者跪曰「敬养」")
    b.append(ln(80, 300, 680, 300, None, 1.0, BR))
    b.append(rc(330, 288, 100, 12, "none", BR, 0.9, 2))
    b.append(ring(380, 278, 7, OCH, 1.0))
    b.append(t(380, 318, "丰 · 觯", 7.2, LG))
    b.append(kneel(250, 300, 62, INK))
    b.append(pth("M262,240 Q320,268 356,274", "none", INK, 0.9))
    b.append(t(140, 232, "赐灌", 12.0, INK))
    b.append(t(140, 250, "蒙赐饮也", 7.0, LG))
    b.append(kneel(510, 300, 62, OCH))
    b.append(pth("M498,240 Q440,268 404,274", "none", OCH, 0.9))
    b.append(t(620, 232, "敬养", 12.0, OCH))
    b.append(t(620, 250, "敬以此觞养不能", 7.0, LG))
    b.append(t(380, 170, "俱升西阶，胜者在东，不胜者跪取丰上之爵", 7.4, BR))
    b.append(t(380, 190, "灌，犹饮也——言「赐灌」者，服而为尊敬辞也", 7.0, LG))
    save("lj2531a-qing-xing-shang", tail(b, "让输的人不觉得被辱，让赢的人不显得凌人", "一罚一饮，两句客套：一个把罚说成恩，一个把胜说成侍"))

def f2531b():
    b = head("同一套器物，两种手", "罚：弟子酌，奠于丰　／　庆：偶亲酌，无丰")
    b.append(ln(60, 190, 700, 190, None, 0.8, LINE))
    b.append(t(200, 118, "罚　不胜者", 8.8, INK))
    b.append(t(560, 118, "庆　多马者", 8.8, OCH))
    b.append(person(150, 300, 40))
    b.append(t(150, 320, "弟子", 7.4, LG))
    b.append(rc(240, 276, 60, 12, "none", BR, 0.9, 2))
    b.append(t(270, 302, "丰", 7.2, BR))
    b.append(arr(176, 244, 236, 272, BR, 0.8))
    b.append(t(200, 216, "贱其无能", 7.2, LG))
    b.append(person(510, 300, 40))
    b.append(t(510, 320, "胜者之偶", 7.4, OCH))
    b.append(ring(566, 268, 7, OCH, 0.9))
    b.append(arr(536, 244, 560, 262, OCH, 0.8))
    b.append(t(612, 258, "亲酌", 7.2, OCH, "start"))
    b.append(t(612, 272, "不用丰", 7.2, OCH, "start"))
    b.append(t(560, 216, "尊贤之实", 7.2, OCH))
    save("lj2531b-qing-xing-shang", tail(b, "罚用弟子的手，庆用自己的手——尊贤要落到实处", "「手自授之」：礼不是态度，是动作"))

# ---------------------------------------------------------------- 2532
def f2532a():
    b = head("马各直其筭：每一分荣都有它的位置", "所立之马，各当其初释筭之前")
    b.append(ln(90, 300, 670, 300, None, 1.0, BR))
    for i in range(4):
        x = 160 + i * 120
        b.append(ln(x, 292, x, 282, None, 1.2, LG))
        b.append(rc(x - 12, 258, 24, 34, "none", LINE, 0.8, 0, "3,4"))
        b.append(t(x, 320, "筭", 7.0, LG))
    for i in (0, 2):
        x = 160 + i * 120
        b.append(rc(x - 12, 182, 24, 46, "none", OCH, 1.1))
        b.append(t(x, 210, "马", 9.2, OCH))
        b.append(ln(x, 230, x, 256, None, 0.7, OCH))
    b.append(t(380, 152, "直，当也", 8.6, BR))
    b.append(t(380, 344, "不是随便插一支旗，是每一马都有它的位置", 7.4, LG))
    save("lj2532a-li-ma-yi-qing", tail(b, "荣有定处：这一分，落在这一筭上", "「各当其初释筭之前」——凭据在前，荣在后"))

def f2532b():
    b = head("三马既备，乃庆；庆毕，彻马", "一胜不得庆 · 正爵既行，请彻马")
    b.append(t(120, 120, "立", 8.8, INK))
    b.append(t(380, 120, "备", 8.8, INK))
    b.append(t(640, 120, "彻", 8.8, INK))
    for i in range(3):
        b.append(rc(96 + i * 52, 150, 40, 52, "none", OCH, 1.0, 2))
        b.append(t(116 + i * 52, 182, "马", 9.0, OCH))
    for i in range(3):
        b.append(rc(340 + i * 52, 150, 40, 52, "none", BR, 1.1, 2))
        b.append(t(360 + i * 52, 182, "马", 9.0, BR))
    for i in range(3):
        b.append(rc(600 + i * 52, 150, 40, 52, "none", LG, 0.8, 2, "3,4"))
        b.append(t(620 + i * 52, 182, "马", 9.0, LG, op=0.6))
    b.append(arr(290, 176, 336, 176, BR, 0.9))
    b.append(arr(520, 176, 594, 176, LG, 0.9))
    b.append(t(380, 240, "庆礼：请庆多马，宾主皆曰诺", 8.0, INK))
    b.append(ln(96, 262, 700, 262, "2,5"))
    b.append(t(380, 284, "既彻马，无筭爵乃行", 7.6, LG))
    b.append(t(380, 330, "立也要有辞，收也要有辞——礼的开合都是明说的", 7.4, LG))
    save("lj2532b-li-ma-yi-qing", tail(b, "庆不是顺手，是「请」；彻也不是收拾，是「请」", "一场游戏，从开头到撤场，每一步都有人应「诺」"))

# ---------------------------------------------------------------- 2533
def f2533a():
    b = head("一只壶的量法", "颈修七寸 · 腹修五寸 · 口径二寸半 · 容斗五升")
    b.append(ln(140, 320, 640, 320, None, 1.0, BR))
    b.append(hu(300, 316, 1.45, "none", INK, 1.0))
    for i in range(7):
        b.append(dot(292 + (i % 3) * 8, 318 - (i // 3) * 6 + 6, 1.6, LG))
    b.append(t(240, 292, "实小豆（防矢跃出）", 7.0, LG, "end"))
    b.append(ln(322, 196, 400, 196, "2,4"))
    b.append(t(406, 199, "口径二寸半", 7.4, BR, "start"))
    b.append(ln(322, 236, 400, 236, "2,4"))
    b.append(t(406, 239, "颈七寸", 7.4, BR, "start"))
    b.append(ln(322, 262, 400, 268, "2,4"))
    b.append(t(406, 271, "腹五寸 · 容斗五升", 7.4, BR, "start"))
    b.append(ln(140, 320, 300, 320, None, 1.0, BR))
    b.append(t(380, 350, "为其矢之跃而出也——不是把壶做死，是让中者留得住", 7.4, LG))
    save("lj2533a-suan-duo-shao", tail(b, "礼的器物，每一样都有它的理", "壶里放豆：古人连「中了一支别跳出来」都替你想到了"))

def f2533b():
    b = head("器数四则", "筭视其坐 · 矢随地长 · 壶有其制 · 矢有其材")
    items = [("筭", "多少视其坐　人四矢，亦人四筭"),
             ("矢", "室中五扶　堂上七扶　庭中九扶"),
             ("壶", "颈七寸　腹五寸　容斗五升　实小豆"),
             ("材", "以柘若棘，毋去其皮——取其坚且重")]
    y = 116
    for k, v in items:
        b.append(t(140, y, k, 12.0, OCH, "middle"))
        b.append(t(200, y, v, 8.2, INK, "start"))
        b.append(ln(120, y + 14, 660, y + 14, "2,5"))
        y += 56
    b.append(t(380, 356, "注算自疑：二尺七寸之围，受斗五升，数不相会", 7.0, LG))
    save("lj2533b-suan-duo-shao", tail(b, "每一样器物都合着人的身体来定", "四指为扶，一矢为度——礼的尺，长在手上"))

# ---------------------------------------------------------------- 2534
def f2534a():
    b = head("同一篇辞，鲁一套，薛一套", "礼衰乖异，不知孰是")
    b.append(ln(380, 96, 380, 332, None, 0.8, LINE))
    b.append(t(200, 112, "鲁", 12.0, OCH))
    b.append(t(560, 112, "薛", 12.0, BR))
    for i, s in enumerate(["毋幠", "毋敖", "毋偝立", "毋逾言"]):
        y = 148 + i * 30
        b.append(t(200, y, s, 8.6, INK))
        b.append(t(560, y, s, 8.6, INK))
    b.append(t(200, 284, "偝立、逾言有常爵", 8.2, OCH))
    b.append(t(560, 284, "若是者浮", 8.2, BR))
    b.append(t(380, 320, "其言辞详略虽异，其意则同", 7.6, LG))
    save("lj2534a-lu-xue-ling-di-zi", tail(b, "录者并存而不裁——存异，是一本礼书的敬意", "「不知孰是」四个字，比任何裁决都难得"))

def f2534b():
    b = head("一堂之上，人人有党", "司射、庭长、冠士属宾党；乐人、使者、童子属主党")
    b.append(ln(380, 100, 380, 330, None, 0.8, LINE))
    b.append(t(200, 118, "宾党", 10.0, OCH))
    b.append(t(560, 118, "主党", 10.0, BR))
    left = ["司射", "庭长", "冠士"]
    right = ["乐人", "使者", "童子"]
    for i, s in enumerate(left):
        y = 168 + i * 52
        b.append(person(150, y, 30, OCH))
        b.append(t(196, y - 6, s, 8.2, OCH, "start"))
    for i, s in enumerate(right):
        y = 168 + i * 52
        b.append(person(510, y, 30, BR))
        b.append(t(556, y - 6, s, 8.2, BR, "start"))
    b.append(t(380, 350, "「此皆与于投壶」——不是来看的，是入其朋的", 7.3, LG))
    save("lj2534b-lu-xue-ling-di-zi", tail(b, "礼的第一件事：让每个人知道自己站在哪一边", "分党不是分彼此，是先有位置，才谈相与"))

for fn in [f2524a, f2524b, f2525a, f2525b, f2526a, f2526b, f2527a, f2527b,
           f2528a, f2528b, f2529a, f2529b, f2530a, f2530b, f2531a, f2531b,
           f2532a, f2532b, f2533a, f2533b, f2534a, f2534b]:
    fn()
print("story ok", len(os.listdir(OUT)))
