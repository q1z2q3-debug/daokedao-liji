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
b = head("刻在洗澡盆上的三句话", "苟日新，日日新，又日新")
b.append(pth("M200,200 L520,200 L470,320 L250,320 Z", "none", BR, 1.1))
b.append(pth("M215,232 Q360,246 505,232", "none", LG, 1.0))
b.append(pth("M236,268 Q360,282 484,268", "none", LG, 1.0))
for i, lab in enumerate(["苟日新", "日日新", "又日新"]):
    b.append(t(150, 176 + i * 34, lab, 9.0, OCH if i == 2 else INK, "end"))
b.append(t(600, 210, "盘：沐浴之器", 7.4, LG, "start"))
b.append(t(600, 232, "刻戒其上", 7.4, LG, "start"))
b.append(t(360, 356, "洗澡是一日一次的事——自新也做成一日一次的事", 7.2, LG))
save("lj2562a-pan-ming-ri-xin", tail(b, "不靠顿悟，靠频率", "三句丁宁，一遍比一遍重"))

# 2563 五止
b = head("鸟择木而落，人择事而止", "为人君止于仁……与国人交止于信")
b.append(ln(60, 300, 700, 300, None, 1.0, BR))
for i, (a, c) in enumerate([("君", "仁"), ("臣", "敬"), ("子", "孝"), ("父", "慈"), ("交", "信")]):
    x = 130 + i * 125
    b.append(rc(x - 42, 190, 84, 70, "none", OCH if i == 4 else BR, 1.0))
    b.append(t(x, 220, a, 11, INK))
    b.append(t(x, 246, c, 12, OCH))
b.append(t(380, 160, "五止：各止其分", 8.6, BR))
b.append(t(120, 120, "缗蛮黄鸟，止于丘隅", 7.2, LG, "start"))
b.append(t(640, 120, "可以人而不如鸟乎", 7.2, LG, "end"))
b.append(t(380, 344, "不是各止其位，是各止其分", 7.4, LG))
save("lj2563a-bang-ji-wu-zhi", tail(b, "鸟择静密而落，人却常常随便落", "缉熙：光明而又敬其所止"))

# 2564 听讼
b = head("他要的不是断得准，是没人来告", "听讼，吾犹人也。必也使无讼乎")
b.append(rc(240, 210, 280, 90, "none", BR, 1.0))
b.append(t(380, 240, "两造 · 虚辞", 8.4, LG))
b.append(person(200, 300, 54, INK)); b.append(person(560, 300, 54, LG))
b.append(ln(240, 250, 268, 222, None, 0.8, LINE))
b.append(ln(520, 250, 492, 222, None, 0.8, LINE))
b.append(t(380, 160, "无情者不得尽其辞", 8.6, OCH))
b.append(t(380, 344, "争讼的根，在人心不诚", 7.4, LG))
save("lj2564a-ting-song-zhi-ben", tail(b, "争讼的根，在人心不诚", "郑注：本，谓「诚其意」也"))

# 2565 四不正
b = head("心一不在，五官全废", "身有所忿懥，则不得其正……食而不知其味")
b.append(ring(380, 210, 40, OCH, 1.2))
b.append(t(380, 218, "心", 16, OCH))
for i, lab in enumerate(["忿懥", "恐惧", "好乐", "忧患"]):
    x = 150 + i * 152
    b.append(ln(x, 290, 340 + i * 26, 250, None, 0.8, LG))
    b.append(t(x, 312, lab, 8.4, INK))
    b.append(ring(x, 290, 3, LG))
b.append(t(380, 160, "有所：不是有情绪，是被占住", 8.0, BR))
b.append(t(380, 352, "视而不见　听而不闻　食而不知其味", 7.6, LG))
save("lj2565a-zheng-xin-si-bu", tail(b, "不是有情绪，是被情绪占住", "因怒而违于理——「因」字最要紧"))

# 2566 五辟
b = head("五种态度，五副眼镜", "之其所亲爱而辟焉……之其所敖惰而辟焉")
b.append(ln(380, 140, 380, 320, None, 1.0, BR))
for i, (a, c) in enumerate([("亲爱", "爱遮眼"), ("贱恶", "厌遮眼"), ("畏敬", "敬遮眼"), ("哀矜", "怜遮眼"), ("敖惰", "轻遮眼")]):
    y = 160 + i * 38
    b.append(t(360, y, a, 9.0, INK, "end"))
    b.append(t(400, y, c, 8.0, OCH, "start"))
b.append(t(380, 120, "五辟", 9.4, BR))
b.append(t(380, 350, "人莫知其子之恶，莫知其苗之硕", 7.4, LG))
save("lj2566a-wu-pi", tail(b, "一个是爱遮眼，一个是贪遮眼", "郑注：反以喻己，则身修与否可自知"))

# 2567 机
b = head("动在门内，应在一国", "一家仁，一国兴仁……其机如此")
b.append(rc(110, 180, 150, 100, "none", BR, 1.0))
b.append(t(185, 172, "家", 8.4, BR))
b.append(t(185, 226, "一家仁让", 8.0, OCH))
b.append(t(185, 250, "一人贪戾", 8.0, LG))
b.append(rc(500, 180, 150, 100, "none", BR, 1.0))
b.append(t(575, 172, "国", 8.4, BR))
b.append(t(575, 226, "一国兴仁", 8.0, OCH))
b.append(t(575, 250, "一国作乱", 8.0, LG))
b.append(pth("M268,230 L492,230", "none", BR, 1.2))
b.append(pth("M492,230 L482,225 L482,235 Z", BR, BR, 0.4))
b.append(t(380, 210, "机", 11, OCH))
b.append(t(380, 330, "一言偾事　一人定国", 8.6, INK))
save("lj2567a-bu-chu-jia", tail(b, "禁与好相悖，令就是废纸", "有诸己而后求诸人"))

# 2568 絜矩
b = head("一把尺子，六个方向", "所恶于上，毋以使下……此之谓絜矩之道")
b.append(rc(300, 176, 160, 120, "none", BR, 1.0))
b.append(t(380, 240, "絜矩", 14, OCH))
for x, y, lab in [(240, 236, "上"), (520, 236, "下"), (380, 140, "前"), (380, 336, "后"), (256, 300, "左"), (504, 300, "右")]:
    b.append(ring(x, y, 3, LG))
    b.append(t(x, y - 8, lab, 7.6, LG))
b.append(ln(340, 236, 246, 236, None, 0.8, LG)); b.append(ln(420, 236, 514, 236, None, 0.8, LG))
b.append(ln(380, 200, 380, 148, None, 0.8, LG)); b.append(ln(380, 272, 380, 330, None, 0.8, LG))
b.append(t(380, 366, "六个方向不是修辞，是穷举：一个人能站的位置全在这里", 7.0, LG))
save("lj2568a-xie-ju", tail(b, "你受过的、恨过的，不要转手给别人", "郑注：治国之要尽于此"))

# 2569 德本财末
b = head("财聚则民散，财散则民聚", "德者本也，财者末也")
b.append(ln(380, 150, 380, 120, None, 1.0, BR))
b.append(ln(230, 150, 530, 150, None, 1.0, BR))
b.append(dot(380, 150, 4, BR))
b.append(t(380, 110, "德 · 本", 9.0, OCH))
b.append(rc(170, 170, 120, 40, "none", OCH, 1.0)); b.append(t(230, 195, "有人 · 有土", 7.8, OCH))
b.append(rc(470, 170, 120, 40, "none", LG, 1.0)); b.append(t(530, 195, "有财 · 有用", 7.8, LG))
b.append(t(380, 260, "外本内末　争民施夺", 8.4, INK))
b.append(t(380, 286, "言悖而出者，亦悖而入", 8.0, BR))
b.append(t(380, 310, "货悖而入者，亦悖而出", 8.0, BR))
b.append(t(380, 348, "不问你来得多快，只问你来路正不正", 7.2, LG))
save("lj2569a-de-ben-cai-mo", tail(b, "不问你来得多快，只问你来路正不正", "财是本末之验，德是本末之判"))

# 2570 三宝
b = head("三块宝：命、善、仁亲", "惟命不于常／惟善以为宝／仁亲以为宝")
for i, (a, c, d) in enumerate([("命", "不于常", "天"), ("善", "惟善为宝", "国"), ("仁亲", "不以丧规利", "身")]):
    x = 160 + i * 220
    b.append(rc(x - 70, 170, 140, 90, "none", OCH if i == 2 else BR, 1.0))
    b.append(t(x, 204, a, 12, OCH if i == 2 else INK))
    b.append(t(x, 232, c, 8.0, LG))
    b.append(t(x, 288, d, 7.6, LG))
b.append(t(380, 330, "越说越近：天 → 国 → 身", 7.4, LG))
save("lj2570a-san-bao", tail(b, "不在丧事上谋利，这就是仁亲", "舅犯对秦使：秦穆公劝他趁丧归国"))

# 2571 秦誓容贤
b = head("断断无他技，休休如有容", "人之有技，若己有之；人之彦圣，其心好之")
b.append(rc(90, 150, 200, 180, "none", OCH, 1.0))
b.append(t(190, 142, "能容者", 8.4, OCH))
for i, lab in enumerate(["如己有之", "衷心好之", "如自口出"]):
    b.append(t(190, 186 + i * 40, lab, 8.6, INK))
b.append(rc(470, 150, 200, 180, "none", LG, 1.0))
b.append(t(570, 142, "不能容者", 8.4, LG))
for i, lab in enumerate(["媢嫉以恶之", "违之俾不通", "寔不能容"]):
    b.append(t(570, 186 + i * 40, lab, 8.6, LG))
b.append(t(380, 344, "唯仁人为能爱人，能恶人——爱憎都有准头", 7.2, LG))
save("lj2571a-qin-shi-rong-xian", tail(b, "不是自己不出色，是不许别人出色", "「不啻若自其口出」——称善不打折"))

# 2572 四失
b = head("做了一半，就是没做", "举而不能先，命也；退而不能远，过也")
b.append(ln(120, 300, 640, 300, None, 1.0, BR))
for i, lab in enumerate(["见贤", "举之", "先之"]):
    x = 180 + i * 90
    b.append(rc(x - 36, 250 - i * 40, 72, 30, "none", BR if i < 2 else OCH, 1.0))
    b.append(t(x, 270 - i * 40, lab, 8.4, OCH if i == 2 else INK))
b.append(t(180, 330, "半截：举了不让位", 7.4, LG))
for i, lab in enumerate(["见不善", "退之", "远之"]):
    x = 450 + i * 90
    b.append(rc(x - 40, 250 - i * 40, 80, 30, "none", BR if i < 2 else OCH, 1.0))
    b.append(t(x, 270 - i * 40, lab, 8.4, OCH if i == 2 else INK))
b.append(t(540, 330, "半截：退了不走远", 7.4, LG))
b.append(t(380, 366, "忠信以得之，骄泰以失之", 7.6, INK))
save("lj2572a-si-shi", tail(b, "荐而不让位，等于没荐", "好人之所恶，恶人之所好——灾必逮身"))

# 2573 生财四事
b = head("生之者众，食之者寡，为之者疾，用之者舒", "则财恒足矣")
for i, (a, c) in enumerate([("生", "众"), ("食", "寡"), ("为", "疾"), ("用", "舒")]):
    x = 140 + i * 160
    b.append(rc(x - 46, 180, 92, 76, "none", BR, 1.0))
    b.append(t(x, 214, a, 14, INK))
    b.append(t(x, 240, c, 12, OCH))
b.append(ln(60, 292, 700, 292, None, 1.0, BR))
b.append(t(380, 324, "仁者以财发身　不仁者以身发财", 8.6, INK))
b.append(t(380, 350, "与其有聚敛之臣，宁有盗臣", 7.6, LG))
save("lj2573a-sheng-cai-si-shi", tail(b, "财是器，不是的", "全篇收于「以义为利」四字"))
print("ok")
