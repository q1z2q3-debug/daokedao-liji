# -*- coding: utf-8 -*-
import os, sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG, LINE
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"

class S:
    def __init__(self):
        self.b = ['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>' % (P, BR)]
    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, c, w, d))
    def rc(self, x, y, w, h, c=INK, sw=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, c, sw, d))
    def p(self, d, c=BR, w=1.2):
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (d, c, w))
    def pt(self, x, y, r=2.5, c=BR):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c))
    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x, y, size, c, anchor, FONT, s))
    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1, y1, x2, y2, c, w)
        ang = math.atan2(y2 - y1, x2 - x1)
        for k in (0.42, -0.42):
            self.ln(x2, y2, x2 - 9 * math.cos(ang - k), y2 - 9 * math.sin(ang - k), c, w)
    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")

def head(s, t1, t2):
    s.t(380, 40, t1, 15, INK)
    s.t(380, 62, t2, 9.5, LG)

def a2196():
    s = S(); head(s, "一部大书，以一句不知道收尾", "君里椁、虞筐；大夫不里椁，士不虞筐")
    s.rc(200, 100, 240, 150, INK, 1.2); s.t(320, 94, "椁", 8, LG)
    s.rc(230, 122, 180, 106, LG, 1.0); s.t(320, 154, "棺", 8, LG)
    s.t(320, 196, "里：加衬", 8, BR)
    s.rc(480, 122, 70, 50, BR, 1.0, "4,3")
    s.t(515, 142, "虞筐", 7.5, BR); s.t(515, 160, "其制未详", 7, LG)
    s.ln(70, 264, 690, 264, LINE, 1.0, "5,4")
    s.t(380, 292, "郑注：「里椁之物，虞筐之文，未闻也」", 9, BR)
    s.t(380, 322, "疏：卢氏虽有解释，郑云未闻，略而不录", 8, LG)
    s.t(380, 358, "十六字收一篇，三个字收一部", 10, INK)
    s.save("lj2196a-jun-li-guo")

def a2197():
    s = S(); head(s, "四代十六个名字，一格一格对下去", "禘配天 · 郊配上帝 · 祖配五帝 · 宗配五神")
    cols = ["禘", "郊", "祖", "宗"]
    for i, c in enumerate(cols):
        s.t(230 + i * 110, 100, c, 9.5, BR)
    rows = [("有虞氏", "黄帝", "喾", "颛顼", "尧"), ("夏后氏", "黄帝", "鲧", "颛顼", "禹"),
            ("殷人", "喾", "冥", "契", "汤"), ("周人", "喾", "稷", "文王", "武王")]
    for j, (a, b, c, d, e) in enumerate(rows):
        y = 134 + j * 44
        s.t(150, y, a, 8.5, INK, "start")
        for i, v in enumerate((b, c, d, e)):
            s.t(230 + i * 110, y, v, 9, INK)
        if j < 3: s.ln(140, y + 13, 690, y + 13, LINE, 0.8, "2,3")
    s.ln(70, 320, 690, 320, LINE, 1.0, "5,4")
    s.t(380, 346, "注：虞以上尚德，配用有德者而已；夏以下稍用其姓", 8.5, BR)
    s.t(380, 376, "配谁，先看德，后看血缘", 10, INK)
    s.save("lj2197a-di-jiao")

def a2198():
    s = S(); head(s, "烟往上，牲往下", "燔柴于泰坛 · 瘗埋于泰折 · 用骍犊")
    s.ln(120, 200, 640, 200, INK, 1.2)
    s.t(380, 212, "地", 9, LG)
    s.p("M300,198 L380,120 L460,198 z", BR, 1.1)
    s.t(380, 186, "泰坛", 8, BR)
    for i, x in enumerate((350, 380, 410)):
        s.pt(x, 118 - i * 4, 2, OCH)
    s.arr(380, 108, 380, 78, OCH, 1.0)
    s.t(430, 88, "燔：取玉与牲置柴上", 7.5, LG)
    s.t(430, 104, "使气达于天", 7.5, BR)
    s.p("M300,206 L380,300 L460,206 z", LG, 1.0, )
    s.t(380, 268, "泰折", 8, LG)
    s.arr(380, 286, 380, 310, LG, 1.0)
    s.t(500, 300, "瘗：埋牲于坛之地下", 7.5, LG)
    s.t(380, 348, "一个向上，一个向下", 10, INK)
    s.t(380, 374, "祭祀的方向，就是宇宙的方向", 9, LG)
    s.save("lj2198a-tan-zhe")

def a2199():
    s = S(); head(s, "群神各有坛名", "泰昭 · 坎坛 · 王宫 · 夜明 · 幽宗 · 雩宗 · 四坎坛")
    items = [("泰昭", "四时", 0), ("坎坛", "寒暑", 1), ("王宫", "日", 2), ("夜明", "月", 3),
             ("幽宗", "星", 4), ("雩宗", "水旱", 5), ("四坎坛", "四方", 6)]
    for i, (a, b, k) in enumerate(items):
        x = 70 + (i % 4) * 175
        y = 96 + (i // 4) * 96
        s.rc(x, y, 140, 64, BR if k < 2 else LG, 1.0)
        s.t(x + 70, y + 30, a, 9, INK); s.t(x + 70, y + 50, b, 7.5, LG)
    s.ln(70, 292, 690, 292, LINE, 1.0, "5,4")
    s.t(380, 318, "山林川谷能出云为风雨者，皆曰神", 8.5, LG)
    s.t(380, 346, "有天下者祭百神；诸侯在其地则祭之", 8.5, BR)
    s.t(380, 376, "亡其地则不祭——祭权跟着土地走", 10, INK)
    s.save("lj2199a-tai-zhao")

def a2200():
    s = S(); head(s, "三个名：命、折、鬼", "生皆曰命；物死曰折；人死曰鬼")
    s.rc(90, 110, 170, 90, LG, 1.0); s.t(175, 144, "命", 14, INK); s.t(175, 172, "受天之赋而生", 7.5, LG)
    s.arr(270, 155, 320, 155, LG, 1.0)
    s.rc(330, 96, 160, 70, LG, 1.0); s.t(410, 126, "折", 12, INK); s.t(410, 150, "弃败 · 万物", 7.5, LG)
    s.rc(330, 186, 160, 70, BR, 1.2); s.t(410, 216, "鬼", 12, INK); s.t(410, 240, "归 · 人", 7.5, BR)
    s.arr(410, 168, 410, 184, BR, 1.0)
    s.t(580, 210, "鬼之言归也", 9.5, BR)
    s.t(580, 232, "死不是消失，是回去", 8, LG)
    s.ln(70, 280, 690, 280, LINE, 1.0, "5,4")
    s.t(380, 308, "异其名，嫌同也：不肯把人与草木混为一谈", 8.5, LG)
    s.t(380, 344, "此五代之所不变也", 9.5, INK)
    s.save("lj2200a-ming-zhe")

def a2201():
    s = S(); head(s, "一级一级往外推", "庙 → 祧 → 坛 → 墠 → 鬼")
    for i, (a, b) in enumerate((("庙", "月祭"), ("祧", "享尝"), ("坛", "有祷乃祭"), ("墠", "有祷乃祭"), ("鬼", "无祭"))):
        x = 60 + i * 140
        s.rc(x, 120, 110, 76, BR if i == 0 else LG, 1.2 if i == 0 else 1.0, "4,3" if i == 4 else None)
        s.t(x + 55, 152, a, 12, INK); s.t(x + 55, 176, b, 7.5, LG)
        if i < 4: s.arr(x + 112, 158, x + 136, 158, BR, 0.9)
    s.t(380, 220, "王之七庙：五庙月祭 + 二祧享尝；诸侯五庙，大夫三庙二坛", 8, LG)
    s.ln(70, 244, 690, 244, LINE, 1.0, "5,4")
    s.t(380, 270, "庙之言貌：让人看见祖先的样子", 8.5, LG)
    s.t(380, 296, "祧之言超：让远祖超脱出去", 8.5, LG)
    s.t(380, 330, "等级不是歧视，是记忆的距离", 9.5, INK)
    s.t(380, 364, "去墠曰鬼：推到没有地方放，就叫鬼", 9, BR)
    s.save("lj2201a-qi-miao")

def a2202():
    s = S(); head(s, "庙往上追祖先，社往下安土地", "大社 · 王社 · 国社 · 侯社 · 置社")
    rows = [("王", "大社（群姓）", "王社（自为）"), ("诸侯", "国社（百姓）", "侯社（自为）"),
            ("大夫以下", "置社", "百家以上共立")]
    for j, (a, b, c) in enumerate(rows):
        y = 104 + j * 64
        s.t(120, y + 18, a, 8.5, INK, "start")
        s.rc(180, y, 180, 40, BR if j < 2 else LG, 1.0); s.t(270, y + 24, b, 8.5, INK)
        s.rc(400, y, 180, 40, LG, 1.0); s.t(490, y + 24, c, 8.5, LG)
    s.ln(70, 300, 690, 300, LINE, 1.0, "5,4")
    s.t(380, 326, "注：大夫不得特立社，与民族居", 8.5, BR)
    s.t(380, 354, "今时里社是也", 8.5, LG)
    s.t(380, 382, "社不是特权，够一百家就能立", 10, INK)
    s.save("lj2202a-da-she")

def a2203():
    s = S(); head(s, "七祀管的全是日常", "司命 · 中霤 · 国门 · 国行 · 泰厉 · 户 · 灶")
    s.rc(290, 140, 180, 110, INK, 1.2); s.t(380, 200, "人", 12, INK)
    pos = [((380, 196, "中霤 堂室")[0], 196, "中霤 堂室"), (210, 110, "国门"), (550, 110, "国行"),
           (170, 220, "户"), (590, 220, "灶"), (300, 108, "司命"), (460, 108, "泰厉")]
    for x, y, lab in pos:
        s.pt(x, y, 2.6, BR)
        s.t(x, y - 10, lab, 7.5, LG)
    s.ln(70, 276, 690, 276, LINE, 1.0, "5,4")
    s.t(380, 302, "王七 · 诸侯五 · 大夫三 · 適士二 · 庶人一", 9, INK)
    s.t(380, 332, "皆小神：居人之间，司察小过", 8.5, LG)
    s.t(380, 364, "不降大福，只挑小错", 10, BR)
    s.save("lj2203a-qi-si")

def a2204():
    s = S(); head(s, "没长大的死者", "王五殇 · 诸侯三 · 大夫二 · 士庶一")
    for i, (a, b) in enumerate((("王", 5), ("诸侯", 3), ("大夫", 2), ("適士庶人", 1))):
        y = 96 + i * 40
        s.t(150, y + 14, a, 8.5, INK, "start")
        for k in range(5):
            s.rc(210 + k * 40, y, 30, 24, BR if (i < 2 and k == 0) else LG, 0.9)
            if k >= b: s.ln(210 + k * 40 + 5, y + 5, 210 + k * 40 + 25, y + 19, LG, 0.8, "2,2")
    s.ln(70, 262, 690, 262, LINE, 1.0, "5,4")
    s.rc(120, 280, 150, 50, LG, 1.0); s.t(195, 300, "阴厌：庙之奥", 8, LG)
    s.rc(300, 280, 170, 50, LG, 1.0); s.t(385, 300, "阳厌：当室之白", 8, LG)
    s.t(560, 300, "凡庶殇不祭", 9, BR)
    s.t(380, 356, "祭殇不是怜幼，是重適", 9.5, INK)
    s.save("lj2204a-ji-shang")

def a2205():
    s = S(); head(s, "一句筛子收全篇", "五条 → 有功烈于民者 → 非此族不在祀典")
    for i, lab in enumerate(("法施于民", "以死勤事", "以劳定国", "御大菑", "捍大患")):
        s.rc(90 + i * 120, 90, 104, 34, BR, 1.0)
        s.t(142 + i * 120, 112, lab, 7.5, INK)
    for i in range(5): s.arr(142 + i * 120, 126, 380, 152, LG, 0.8)
    s.rc(300, 156, 160, 40, BR, 1.2); s.t(380, 181, "有功烈于民者", 9, BR)
    names = ["农", "弃", "后土", "喾", "尧", "舜", "鲧", "禹", "黄帝", "颛顼", "契", "冥", "汤", "文王", "武王"]
    for i, n in enumerate(names):
        s.t(110 + (i % 8) * 76, 226 + (i // 8) * 26, n, 8, INK)
    s.t(380, 288, "及日月星辰、山林川谷，民所瞻仰取用者", 8, LG)
    s.ln(70, 306, 690, 306, LINE, 1.0, "5,4")
    s.t(380, 334, "非此族也，不在祀典", 11, BR)
    s.t(380, 366, "祭祀的第一资格，是功，不是位", 10, INK)
    s.save("lj2205a-si-dian")

for f in (a2196, a2197, a2198, a2199, a2200, a2201, a2202, a2203, a2204, a2205):
    f()
print("story done")
