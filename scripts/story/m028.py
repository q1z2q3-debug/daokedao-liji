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
    for i, (a, c) in enumerate(items):
        n = len(items)
        x = 380 if n == 1 else (150 + i * (460 // (n - 1)))
        b.append(rc(x - 78, 190, 156, 80, "none", OCH if i == len(items) - 1 else BR, 1.0))
        b.append(t(x, 224, a, 10, INK))
        b.append(t(x, 250, c, 7.6, LG))
    b.append(ln(70, 310, 690, 310, None, 0.8, BR))
    if foot: b.append(t(380, 336, foot, 7.4, LG))
    save(key, tail(b, concl1, concl2))

# 2592 三致
trio("一场酒，三样姿态", "致尊让 · 致絜 · 致敬",
     [("尊让", "拜迎三揖三让"), ("絜", "盥洗扬觯"), ("敬", "拜至拜洗拜受")],
     "一次是客气，三次才成气候", "尊让则不争，絜敬则不慢", "lj2592a-san-zhi",
     "不慢不争 → 远斗辨 → 无暴乱")

# 2593 三处陈设
trio("该共的共，该专的专，该洗的洗", "尊于房户之间，宾主共之",
     [("尊", "宾主共之"), ("羞", "主人自专"), ("洗", "当东荣自洁")],
     "该共的共，该专的专，该洗的洗", "不敢专大惠", "lj2593a-san-chu-chen-she",
     "一尊酒不是我的恩惠，是一桌人的")

# 2594 一堂象天
b = head("一堂象天：四个方位四种气", "宾主象天地，介僎象阴阳")
for i, (a, c) in enumerate([("宾", "西北 · 义"), ("介", "西南 · 阴"), ("僎", "东北 · 阳"), ("主", "东南 · 仁")]):
    x = 190 + (i % 2) * 380
    y = 170 + (i // 2) * 110
    b.append(rc(x - 74, y, 148, 72, "none", OCH if i == 3 else BR, 1.0))
    b.append(t(x, y + 28, a, 10, INK))
    b.append(t(x, y + 50, c, 7.6, LG))
b.append(ln(70, 380, 690, 380, None, 0.8, BR))
b.append(t(380, 372, "仁义接 → 圣（通）→ 礼（奉敬）→ 德（得于身）", 7.4, LG))
save("lj2594a-yi-tang-xiang-tian", tail(b, "礼的终点不在场上，在身上", "德也者，得于身也"))

# 2595 一口酒四步
trio("一口酒分四步喝", "祭荐 · 哜肺 · 啐酒 · 卒觯",
     [("祭", "敬礼"), ("哜", "尝礼"), ("啐", "成礼于席末")],
     "礼要的是那个意思，不是那个量", "是席之正，非专为饮食也", "lj2595a-yi-kou-si-bu",
     "先礼而后财，则民作敬让而不争")

# 2596 齿与豆
b = head("谁坐谁站，几碗菜", "六十者坐，五十者立侍；六十者三豆……九十者六豆")
b.append(ln(90, 300, 690, 300, None, 1.0, BR))
for i, (a, c) in enumerate([("六十", "坐 · 三豆"), ("七十", "四豆"), ("八十", "五豆"), ("九十", "六豆")]):
    x = 150 + i * 150
    h = 40 + i * 26
    b.append(rc(x - 52, 300 - h, 104, h, "none", OCH if i == 3 else BR, 0.9))
    b.append(t(x, 320, a, 8.4, INK))
    b.append(t(x, 300 - h + 18, c, 7.2, LG))
b.append(t(380, 350, "年龄秩序写成了坐次和菜数", 7.6, OCH))
b.append(t(380, 372, "非家至而日见之：造场合，不训话", 7.2, LG))
save("lj2596a-chi-yu-dou", tail(b, "不训话，造场合", "让他在座次里看见自己的位置"))

# 2597 易易
trio("王道本来简单", "孔子曰：吾观於乡，而知王道之易易也",
     [("宾与介", "主人亲速"), ("众宾", "自从自入")],
     "不靠刑罚，只靠一个「请」字的分寸", "尊贤、尚齿，两件事而已", "lj2597a-yi-yi",
     "亲召与自随、受拜与自入：等级分明而无人受辱")

# 2598 隆杀
trio("三级递减：繁 · 省 · 不酢", "尊者礼隆，卑者礼杀",
     [("宾", "献酬三往返"), ("介", "酢则止"), ("众宾", "升受立饮不酢")],
     "简不等于无", "隆杀是分寸，不是怠慢", "lj2598a-long-sha",
     "众宾虽简，仍有一份酒、一次坐祭、一次立饮")

# 2599 四节乐
b = head("乐到最盛处，立刻立规矩", "和乐而不流")
for i, lab in enumerate(["升歌三终", "笙入三终", "间歌三终", "合乐三终"]):
    y = 180 + i * 44
    b.append(rc(120, y, 330, 34, "none", BR, 0.8))
    b.append(t(285, y + 22, lab, 7.6, INK))
    b.append(ln(450, y + 17, 450 + 20 * (i + 1), y + 17, None, 0.8, OCH))
b.append(t(600, 210, "一人扬觯", 8.6, OCH))
b.append(t(600, 234, "乃立司正", 8.6, OCH))
b.append(t(380, 356, "高兴时有人看着——这是礼的聪明", 7.6, LG))
save("lj2599a-si-jie-yue", tail(b, "乐到最盛处，立刻立规矩", "流，犹失礼也"))

# 2600 旅酬
trio("一杯酒传到洗杯子的人", "少长以齿，终於沃洗者",
     [("宾酬主", "起手"), ("主酬介", "推开"), ("没个尽头", "终於沃洗")],
     "礼数的尽头，是最低的那个人", "礼最怕的不是失仪，是漏人", "lj2600a-lv-chou",
     "弟长而无遗：该敬的都敬到了，一个没落")

# 2601 安燕
trio("最松的一刻，仍有一条线", "说屦升坐，脩爵无数",
     [("朝不废朝", "不误早朝"), ("暮不废夕", "不误家事"), ("宾出拜送", "有始有终")],
     "线不在酒桌上，在明天早上", "既朝乃饮，先夕则罢", "lj2601a-an-yan-bu-luan",
     "安燕而不乱")

# 2602 五行
b = head("五件事：两分三合", "贵贱明 · 隆杀辨 · 和乐不流 · 弟长无遗 · 安燕不乱")
for i, lab in enumerate(["贵贱明", "隆杀辨", "和乐不流", "弟长无遗", "安燕不乱"]):
    x = 110 + i * 145
    b.append(rc(x - 58, 190, 116, 70, "none", OCH if i > 1 else BR, 0.9))
    b.append(t(x, 220, lab, 7.6, INK))
    b.append(t(x, 242, "分" if i < 2 else "合", 9, OCH if i > 1 else BR))
b.append(t(380, 300, "足以正身安国，国安而天下安", 8.4, OCH))
b.append(t(380, 340, "不是酒能安天下，是酒里练出的这五件事能", 7.2, LG))
save("lj2602a-wu-xing", tail(b, "王道不难，难在把五件事做全", "先分后合，分中有合"))

# 2603 三象
trio("经之以天地，纪之以日月，参之以三光", "古之制礼也",
     [("天 · 地", "宾象天，主象地"), ("日 · 月", "僎东南出，介西南出"), ("三光", "三宾象三大辰")],
     "连坐在哪个角落，都对着星", "礼的坐标不是人定的，是天的", "lj2603a-san-xiang",
     "经为常法，纪为纲纪，参为三配")

# 2604 三处法象
trio("锅、盆、尊，各有出处", "祖，犹法也",
     [("亨狗东方", "法阳气之发"), ("水在洗东", "法天地左海"), ("尊有玄酒", "教民不忘本")],
     "在最丰盛时，留一个最素的位置", "明明有酒，偏要摆一尊水", "lj2604a-san-chu-fa-xiang",
     "让人记住最初没有酒的日子")

# 2605 四时四德
b = head("一场乡饮酒，收到月亮上", "春蠢 · 夏假 · 秋揫 · 冬中")
for i, (a, c) in enumerate([("春", "蠢 · 圣 · 生"), ("夏", "假 · 仁 · 长"), ("秋", "揫 · 义 · 敛"), ("冬", "中 · 藏")]):
    x = 150 + i * 150
    b.append(rc(x - 58, 180, 116, 76, "none", BR, 0.9))
    b.append(t(x, 210, a, 12, OCH))
    b.append(t(x, 236, c, 7.2, LG))
b.append(ln(70, 296, 690, 296, None, 0.8, BR))
b.append(t(380, 322, "月三日成魄 → 礼有三让", 7.8, INK))
b.append(t(380, 346, "三月成时 → 建国立三卿", 7.8, INK))
b.append(t(380, 370, "三宾象三光 → 礼之大参", 7.8, OCH))
save("lj2605a-si-shi-si-de", tail(b, "把最小的动作，接回天上的秩序", "「三」不是随手，是月的数"))
print("ok")
