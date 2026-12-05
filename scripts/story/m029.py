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

trio("先喝一场，再射", "古者诸侯之射也，必先行燕礼",
     [("燕礼", "明君臣之义"), ("乡饮酒", "明长幼之序")],
     "先定序，后比艺", "别尊卑老稚，然后射", "lj2606a-she-qian-liang-li",
     "射是礼的最后一节，不是礼外的竞技")

b = head("礼 → 志正体直 → 审固 → 中", "故射者进退周还必中礼")
for i, (a, c) in enumerate([("外形", "进退周还中礼"), ("内", "志正"), ("外", "体直"), ("手", "持弓审固"), ("果", "可以言中")]):
    y = 150 + i * 52
    b.append(rc(120, y, 250, 40, "none", OCH if i == 4 else BR, 0.9))
    b.append(t(136, y + 26, a, 8.0, LG, "start"))
    b.append(t(206, y + 26, c, 8.4, INK, "start"))
    if i < 4: b.append(ln(245, y + 40, 245, y + 52, None, 0.9, OCH))
b.append(t(600, 210, "正取正", 9, OCH))
b.append(t(600, 234, "鹄取直", 9, OCH))
b.append(t(600, 270, "靶名即要求", 7.6, LG))
b.append(t(380, 430, "把看不见的心，变成看得见的中", 8, LG))
save("lj2607a-nei-wai-san-xiang", tail(b, "把看不见的心，变成看得见的中", "中不是运气，是整体状态"))

b = head("每一箭都绑着一首诗", "其节：天子以驺虞为节")
for i, (a, c) in enumerate([("天子", "驺虞 · 官备"), ("诸侯", "貍首 · 会时"), ("卿大夫", "采蘋 · 循法"), ("士", "采蘩 · 不失职")]):
    x = 150 + i * 150
    b.append(rc(x - 62, 180, 124, 76, "none", BR, 0.9))
    b.append(t(x, 210, a, 9, INK))
    b.append(t(x, 236, c, 7.2, LG))
b.append(t(380, 300, "明乎其节之志，以不失其事", 9, OCH))
b.append(t(380, 330, "诗里绑着本分：听懂诗，就守住事", 7.6, LG))
save("lj2608a-si-shi-si-jie", tail(b, "一支箭上绑着一首诗", "功成而德行立，则无暴乱之祸"))

trio("射是男子之事，礼乐把它饰成德", "事之尽礼乐而可数为以立德行者，莫若射",
     [("选", "先考德行，后决于射"), ("饰", "容体比礼，节比乐"), ("数", "可反复为之")],
     "反复做，才能反复校正自己", "先考德行，后决于射", "lj2609a-xuan-yu-shi",
     "诸侯继世、卿大夫有功乃升：射不凭起家")

b = head("射的是士，赏罚的是君", "诸侯岁献，贡士於天子，天子试之於射宫")
b.append(rc(90, 170, 200, 90, "none", BR, 0.9))
b.append(t(190, 200, "士  射", 9, INK))
b.append(t(190, 226, "容体 · 节 · 中", 7.6, LG))
b.append(ln(300, 215, 400, 215, None, 1.0, OCH))
b.append(t(350, 200, "得失", 7.2, OCH))
b.append(rc(410, 170, 250, 90, "none", OCH, 0.9))
b.append(t(535, 200, "君  庆 / 让", 9, INK))
b.append(t(535, 226, "益地 / 削地", 7.6, LG))
b.append(t(380, 300, "射者，射为诸侯也", 9.5, OCH))
b.append(t(380, 330, "制度之力：让上级为下级的表现负责", 7.6, LG))
save("lj2610a-gong-shi-shang-fa", tail(b, "让上级为下级的表现负责", "习礼乐而流亡者，未之有也"))

b = head("不打仗的养法", "天子之所以养诸侯而兵不用")
b.append(rc(90, 180, 200, 80, "none", BR, 0.9))
b.append(t(190, 212, "四正具举", 8.6, INK))
b.append(t(190, 236, "四献毕而后射", 7.2, LG))
b.append(rc(330, 180, 180, 80, "none", BR, 0.9))
b.append(t(420, 212, "小大莫处", 8.6, INK))
b.append(t(420, 236, "无人不来", 7.2, LG))
b.append(rc(550, 180, 160, 80, "none", OCH, 0.9))
b.append(t(630, 212, "则燕则誉", 8.6, INK))
b.append(t(630, 236, "安且有名", 7.2, LG))
b.append(t(380, 300, "让他在靶上分高下，就不必在战场上分", 8, LG))
save("lj2611a-shi-zheng-er-yong", tail(b, "给竞争一个礼的容器", "自为正之具"))

b = head("门口那三句话", "孔子射於矍相之圃，观者如堵墙")
for i, (a, c) in enumerate([("贲军之将", "无勇"), ("亡国之大夫", "不忠无智"), ("与为人后", "贪财")]):
    y = 170 + i * 56
    b.append(rc(100, y, 200, 44, "none", BR, 0.9))
    b.append(t(112, y + 28, a, 8.4, INK, "start"))
    b.append(t(316, y + 28, "不入 · " + c, 8.4, LG, "start"))
b.append(ln(420, 170, 420, 300, "3 4", 0.8, LG))
b.append(t(560, 216, "去者半", 10, OCH))
b.append(t(560, 240, "入者半", 10, OCH))
b.append(t(380, 356, "不点名，不驱逐，只把标准念一遍", 7.6, LG))
save("lj2612a-san-bu-ru", tail(b, "只把门框立在那里", "观者畏其义"))

b = head("两遍「者不」：一面镜子", "古者於旅也语")
b.append(rc(80, 165, 300, 96, "none", BR, 0.9))
b.append(t(230, 194, "第一遍", 8.0, OCH))
b.append(t(230, 214, "幼壮孝弟 · 耆耋好礼", 7.2, INK))
b.append(t(230, 232, "不从流俗 · 修身以俟死", 7.2, INK))
b.append(t(230, 252, "去者半，处者半", 8.2, OCH))
b.append(rc(400, 165, 300, 96, "none", OCH, 0.9))
b.append(t(550, 194, "第二遍", 8.0, OCH))
b.append(t(550, 214, "好学不倦 · 好礼不变", 7.2, INK))
b.append(t(550, 232, "旄期称道不乱", 7.2, INK))
b.append(t(550, 252, "盖有存者", 8.2, OCH))
b.append(t(380, 310, "人不减于驱逐，而减于自问", 8.4, LG))
save("lj2613a-liang-ju-zhi", tail(b, "它不判你，它让你自己照", "能留下来的，是自己愿意留下来的"))

b = head("靶是公的，鹄是私的", "射之为言绎也，或曰舍也")
b.append(ring(380, 200, 46, BR, 1.0))
b.append(ring(380, 200, 24, OCH, 1.0))
b.append(dot(380, 200, 5, OCH))
for i, lab in enumerate(["父鹄", "子鹄", "君鹄", "臣鹄"]):
    x = 150 + i * 150
    b.append(t(x, 290, lab, 8.6, INK))
    b.append(ln(x, 300, 380, 246, "3 4", 0.7, LG))
b.append(t(380, 340, "中之则成人，不中之则不成人", 8.6, OCH))
save("lj2614a-yi-yu-she", tail(b, "靶是公的，鹄是私的", "同一支箭，赌的是各人的身份"))

b = head("泽与射宫：两处场地，两道关", "天子将祭，必先习射於泽")
b.append(rc(110, 180, 220, 80, "none", BR, 0.9))
b.append(t(220, 212, "泽宫", 9.4, INK))
b.append(t(220, 236, "试武 · 择士", 7.4, LG))
b.append(ln(340, 220, 420, 220, None, 1.0, OCH))
b.append(rc(430, 180, 220, 80, "none", BR, 0.9))
b.append(t(540, 212, "射宫", 9.4, INK))
b.append(t(540, 236, "比礼乐 · 课中否", 7.4, LG))
b.append(t(380, 300, "赏先赏轻的，罚先罚轻的", 8.6, OCH))
b.append(t(380, 330, "进则先进爵，退则先削地", 7.4, LG))
save("lj2615a-ze-yu-she-gong", tail(b, "赏先赏轻的，罚先罚轻的", "给人留余地，也给自己留余地"))

b = head("先射六箭，再喂奶", "男子生，桑弧蓬矢六，以射天地四方")
b.append(person(200, 250, 120, INK, PAPER))
for i, (dx, dy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1), (0, -1.3), (0, 1.3)]):
    b.append(ln(230, 190, 230 + dx * 150, 190 + dy * 110, None, 0.8, OCH))
    b.append(dot(230 + dx * 150, 190 + dy * 110, 3.4, OCH))
b.append(t(560, 200, "天地四方", 9, INK))
b.append(t(560, 224, "男子之所有事", 7.4, LG))
b.append(t(560, 260, "先有志，后用穀", 8.6, OCH))
save("lj2616a-liu-shi-yong-gu", tail(b, "志要立得大，器要守得朴", "桑弧蓬矢，取其质"))

b = head("输了，只能怪自己", "射求正诸己，己正而后发")
b.append(rc(90, 180, 180, 80, "none", BR, 0.9))
b.append(t(180, 212, "己正", 9.4, INK))
b.append(t(180, 236, "而后发", 7.4, LG))
b.append(ln(280, 220, 360, 220, None, 1.0, OCH))
b.append(rc(370, 180, 180, 80, "none", BR, 0.9))
b.append(t(460, 212, "发而不中", 9.4, INK))
b.append(t(460, 236, "不怨胜己", 7.4, LG))
b.append(ln(540, 220, 600, 220, None, 1.0, OCH))
b.append(t(640, 224, "反求诸己", 9.4, OCH))
b.append(t(380, 300, "其争也君子：升也揖让，降也揖让", 8.2, LG))
save("lj2617a-fan-qiu-zhu-ji", tail(b, "争而不失礼，斯为君子之争", "目标同一个，距离一样，弓自备"))

b = head("耳、手、眼：三件事同时", "射者何以射？何以听？")
b.append(rc(110, 180, 160, 80, "none", BR, 0.9))
b.append(t(190, 212, "耳", 10, INK))
b.append(t(190, 236, "听乐节", 7.4, LG))
b.append(rc(300, 180, 160, 80, "none", BR, 0.9))
b.append(t(380, 212, "手", 10, INK))
b.append(t(380, 236, "循声而发", 7.4, LG))
b.append(rc(490, 180, 160, 80, "none", BR, 0.9))
b.append(t(570, 212, "眼", 10, INK))
b.append(t(570, 236, "不失正鹄", 7.4, LG))
b.append(t(380, 300, "求中以辞爵者，辞养也", 9, OCH))
b.append(t(380, 330, "我不老不病，无功不敢受养", 7.4, LG))
save("lj2618a-xun-sheng-ci-yang", tail(b, "能中而不受其报", "射的最后一层不是求胜，是辞让"))
print("ok")
