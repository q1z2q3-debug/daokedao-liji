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

# 2574 人之所以为人
b = head("人之所以为人，在礼义", "礼义之始：正容体，齐颜色，顺辞令")
b.append(person(380, 300, 110, INK, True))
for i, lab in enumerate(["容体正", "颜色齐", "辞令顺"]):
    x = 200 + i * 180
    b.append(ln(x, 160, 380, 200, None, 0.7, LINE))
    b.append(t(x, 150, lab, 9.0, OCH if i == 2 else INK))
b.append(t(380, 340, "三件最日常的事，都不需要天赋，都需要自律", 7.4, LG))
save("lj2574a-ren-zhi-wei-ren", tail(b, "人先站正，才谈得上成才", "礼义者，人之所以异于禽兽"))

# 2575 三始生三行
b = head("一身之仪，长出三重人伦", "容体正，颜色齐，辞令顺，而后礼义备")
for i, (a, c, d) in enumerate([("正君臣", "仪", "站得正"), ("亲父子", "情", "说得暖"), ("和长幼", "辞", "接得住")]):
    x = 190 + i * 190
    b.append(rc(x - 66, 170, 132, 78, "none", OCH if i == 0 else BR, 1.0))
    b.append(t(x, 204, a, 10, INK))
    b.append(t(x, 232, c + "　" + d, 7.6, LG))
b.append(ln(60, 286, 700, 286, None, 1.0, BR))
b.append(t(380, 312, "礼义备 → 礼义立", 8.6, OCH))
b.append(t(380, 344, "备在己身，立在关系", 7.4, LG))
save("lj2575a-san-shi-sheng-san-xing", tail(b, "人伦不是制度定的，是面对面接出来的", "正 · 亲 · 和"))

# 2576 服备
b = head("冠而后服备，服备而后三始", "故曰：冠者，礼之始也")
b.append(rc(120, 150, 520, 40, "none", LG, 0.9, 0, "3 4"))
b.append(t(380, 176, "童子之服：采衣、总角——未成人", 8.2, LG))
b.append(rc(200, 200, 360, 40, "none", BR, 1.0))
b.append(t(380, 226, "加冠：玄冠玄端——服备", 8.6, INK))
b.append(ln(380, 240, 380, 262, None, 0.9, BR))
for i, lab in enumerate(["容体正", "颜色齐", "辞令顺"]):
    x = 250 + i * 130
    b.append(ring(x, 282, 4, OCH))
    b.append(t(x, 302, lab, 8.4, OCH))
b.append(t(380, 348, "不是先有心再有仪，是先有仪，心才跟上来", 7.4, LG))
save("lj2576a-fu-bei-er-hou-san-shi", tail(b, "先有仪，心才跟上来", "服未备者，未可求以三始"))

# 2577 筮日筮宾
b = head("用最郑重的办法，办最小的事", "筮日、筮宾，所以敬冠事")
for i, lab in enumerate(["蓍", "日", "宾"]):
    x = 160 + i * 70
    b.append(ln(x, 300, x, 180, None, 0.6, LG))
    b.append(t(x, 170, lab, 10, OCH if i == 0 else INK))
b.append(t(250, 322, "筮：以蓍问吉凶", 7.4, LG))
for i, (a, c) in enumerate([("敬冠事", "把小事当大事"), ("重礼", "礼因敬而重"), ("为国本", "国以礼为本")]):
    x = 450 + i * 90
    b.append(rc(x - 40, 200, 80, 56, "none", BR, 0.9))
    b.append(t(x, 222, a, 8.4, INK))
    b.append(t(x, 244, c, 6.8, LG))
b.append(t(380, 348, "一个社会怎么对待成人，就有什么样的礼", 7.4, LG))
save("lj2577a-shi-ri-shi-bin", tail(b, "用最郑重的办法，办最小的事", "筮日筮宾 → 敬 → 重 → 国本"))

# 2578 阼与代
b = head("站哪一级台阶，就是哪一等名分", "故冠於阼，以著代也")
b.append(ln(80, 320, 680, 320, None, 1.0, BR))
b.append(rc(80, 280, 160, 40, "none", BR, 0.9))
b.append(t(160, 306, "阼：主人接宾", 7.8, LG))
b.append(rc(250, 240, 160, 40, "none", OCH, 1.0))
b.append(t(330, 266, "適子冠于此", 8.6, OCH))
b.append(rc(430, 280, 170, 40, "none", LG, 0.9))
b.append(t(515, 306, "房户外：庶子", 7.8, LG))
b.append(person(330, 240, 60, OCH, True))
b.append(t(160, 200, "著代：著者显明，代者代父", 7.6, OCH))
b.append(t(380, 348, "礼不说谁尊谁卑，只安排你站哪儿", 7.4, LG))
save("lj2578a-zuo-yu-zuo", tail(b, "名分不是宣布的，是站出来的", "適子冠于阼，庶子冠于房户外"))

# 2579 三加
b = head("一顶比一顶尊，一层比一层成", "三加弥尊，加有成也")
steps = [(150, 300, "缁布冠", "不忘本"), (330, 262, "皮弁", "能任事"), (510, 224, "爵弁", "通神明")]
for i, (x, y, a, c) in enumerate(steps):
    b.append(rc(x - 80, y, 160, 52, "none", BR, 0.9))
    b.append(t(x, y + 22, a, 9.6, INK))
    b.append(t(x, y + 42, c, 7.4, OCH))
    b.append(t(x, y - 12, "第%s加" % "一二三"[i], 7.2, LG))
b.append(pth("M80,352 L700,352", "none", LG, 0.8, "3 4"))
b.append(t(380, 372, "尊与成是同一件事：加的不是帽子，是分量", 7.4, LG))
save("lj2579a-san-jia-mi-zun", tail(b, "加的不是帽子，是分量", "醮于客位，待之如宾"))

# 2580 字与见
b = head("名字一换，称呼的分寸全变了", "已冠而字之，成人之道也")
b.append(rc(120, 170, 130, 70, "none", LG, 0.9, 0, "3 4"))
b.append(t(185, 200, "未冠称名", 8.4, LG))
b.append(t(185, 222, "名，父母所命", 6.8, LG))
b.append(pth("M268,205 L492,205", "none", BR, 1.0))
b.append(pth("M492,205 L482,200 L482,210 Z", BR, BR, 0.4))
b.append(t(380, 192, "冠而字之", 8.0, OCH))
b.append(rc(510, 170, 130, 70, "none", OCH, 1.0))
b.append(t(575, 200, "既冠称字", 8.6, OCH))
b.append(t(575, 222, "字，所以相尊", 6.8, LG))
for i, lab in enumerate(["见母，母拜", "见兄弟，兄弟拜", "奠挚于君", "见乡先生"]):
    x = 150 + i * 155
    b.append(t(x, 288, lab, 8.0, INK))
b.append(t(380, 348, "拜的不是儿子，是那个成人", 7.6, OCH))
save("lj2580a-zi-yu-jian", tail(b, "拜的不是儿子，是那个成人", "成人而与为礼也"))

# 2581 四责与庙
b = head("成人是一张账单", "将责为人子、为人弟、为人臣、为人少者之礼行焉")
for i, lab in enumerate(["为人子", "为人弟", "为人臣", "为人少者"]):
    x = 160 + i * 148
    b.append(rc(x - 56, 190, 112, 60, "none", BR, 0.9))
    b.append(t(x, 218, lab, 8.4, INK))
    b.append(t(x, 238, "孝　弟　忠　顺"[i * 2:i * 2 + 1] if False else "", 7, LG))
b.append(t(380, 178, "名分一到，账就来", 8.4, OCH))
b.append(ln(60, 282, 700, 282, None, 1.0, BR))
b.append(t(380, 306, "行之於庙：不敢擅重事", 8.6, INK))
b.append(t(380, 330, "自卑而尊先祖——成人礼的最后一步是低头", 7.4, LG))
b.append(t(380, 356, "孝弟忠顺立 → 可以为人 → 可以治人", 7.4, LG))
save("lj2581a-cheng-ren-zhi-ze", tail(b, "成人不是礼物，是账单", "先能被要求，才配要求人"))
print("ok")
