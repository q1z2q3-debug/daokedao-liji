# -*- coding: utf-8 -*-
import os
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
P = "#F7F4EE"; INK = "#25211D"; OCH = "#994433"; BR = "#7C6D5C"; LG = "#9A9186"; LINE = "#DCD5C8"


class S:
    def __init__(self):
        self.b = ['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>' % (P, BR)]

    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, c, w, d))

    def rc(self, x, y, w, h, c=INK, sw=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, c, sw, d))

    def p(self, d, c=BR, w=1.2, dash=None):
        dd = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (d, c, w, dd))

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x, y, size, c, anchor, FONT, s))

    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")


def head(s, t1, t2):
    s.t(380, 40, t1, 15, INK); s.t(380, 62, t2, 9.5, LG)


def a2443():
    s = S(); head(s, "真正的厚待，是给你一条路", "私惠不归德，君子不自留焉")
    s.rc(80, 92, 260, 62, LG, 1.0); s.t(210, 118, "私惠", 8.6, BR); s.t(210, 140, "时以小物相问遗", 6.8, LG)
    s.t(380, 128, "→", 9, LG)
    s.rc(430, 92, 250, 62, LG, 1.0); s.t(555, 118, "不归德", 8.6, INK); s.t(555, 140, "归不到德，即邪辟之物", 6.6, LG)
    s.ln(70, 174, 690, 174, LINE, 1.0, "5,4")
    s.t(380, 198, "君子不自留：不以身留此人", 7.8, BR)
    s.t(380, 224, "公礼相庆贺可以，私相问遗则有别", 7.0, LG)
    s.ln(170, 244, 590, 244, BR, 1.0, "3,3")
    s.t(380, 270, "人之好我，示我周行", 7.8,OCH)
    s.t(380, 296, "周，忠信；行，道", 7.0, LG)
    s.t(380, 326, "给路，不给物", 7.2, LG)
    s.t(380, 356, "我收下的这份好，归得到德上吗", 7.2, LG)
    s.save("lj2443a-si-hui-bu-gui-de")


def a2444():
    s = S(); head(s, "你不能只有宣称，你总会留下痕迹", "苟有车必见其轼，苟有衣必见其敝")
    rows = [("有车", "必见其轼", "载物看得见"), ("有衣", "必见其敝", "新时不见，破时必露"), ("有言", "必闻其声", "话总会有声音"), ("有行", "必见其成", "事总会有成验")]
    for i, (a, b, c) in enumerate(rows):
        y = 88 + i * 36
        s.rc(80, y, 110, 28, LG, 1.0); s.t(135, y + 19, a, 7.8, BR)
        s.t(215, y + 19, b, 7.6, INK, anchor='start')
        s.t(400, y + 19, c, 6.8, LG, anchor='start')
    s.ln(70, 242, 690, 242, LINE, 1.0, "5,4")
    s.t(380, 266, "四个「必」，把虚称堵死", 7.6, BR)
    s.t(380, 292, "服之无斁：真穿得住，才谈不厌", 7.2,OCH)
    s.t(380, 322, "言不虚也", 7.4, LG)
    s.t(380, 352, "我说过的话，痕迹在哪", 7.2, LG)
    s.save("lj2444a-gou-you-che")


def a2445():
    s = S(); head(s, "玉可以磨，话不能改", "言从而行之，则言不可饰也")
    s.rc(90, 90, 240, 54, LG, 1.0); s.t(210, 114, "言 → 行", 8.0, BR); s.t(210, 134, "话说了就做，没法再修饰", 6.6, LG)
    s.rc(430, 90, 240, 54, LG, 1.0); s.t(550, 114, "行 → 言", 8.0, BR); s.t(550, 134, "做了再说，也没法修饰", 6.6, LG)
    s.ln(70, 160, 690, 160, LINE, 1.0, "5,4")
    s.t(380, 184, "君子寡言而行（寡当作顾）：说一句，回看一句", 7.2, INK)
    s.t(380, 210, "则民不得大其美而小其恶", 7.4, BR)
    s.t(380, 238, "白圭之玷，尚可磨也", 7.4, LG)
    s.t(380, 264, "斯言之玷，不可为也", 8.4,OCH)
    s.t(380, 292, "允也君子，展也大成", 7.2, LG)
    s.t(380, 322, "文王诚信，故天命集于厥躬", 7.0, LG)
    s.t(380, 352, "我上一句话，兑现了吗", 7.2, LG)
    s.save("lj2445a-yan-cong-er-xing")


def a2446():
    s = S(); head(s, "没有常，连神都测不出你", "人而无恒，不可以为卜筮")
    s.rc(90, 94, 200, 56, LG, 1.0); s.t(190, 120, "人而无恒", 8.4, BR); s.t(190, 142, "性行没有常", 6.6, LG)
    s.t(330, 128, "→", 9, LG)
    s.rc(360, 94, 300, 56, LG, 1.0); s.t(510, 120, "不可以为卜筮", 8.4, INK); s.t(510, 142, "卦兆不能见其情", 6.6, LG)
    s.ln(70, 168, 690, 168, LINE, 1.0, "5,4")
    s.t(380, 192, "没有常，就没有可推的理", 7.4, BR)
    s.t(380, 218, "龟筮犹不能知也，而况于人乎", 7.6, INK)
    s.t(380, 246, "我龟既厌，不我告犹", 7.6,OCH)
    s.t(380, 272, "幽王数诬卜筮，连龟都懒得答", 7.0, LG)
    s.t(380, 302, "南人：殷之掌卜者", 7.0, LG)
    s.t(380, 332, "我有没有一样东西是不变的", 7.2, LG)
    s.save("lj2446a-ren-er-wu-heng")


def a2447():
    s = S(); head(s, "爵一给错，民就把他立成准则", "爵无及恶德，不恒其德或承之羞")
    s.rc(90, 92, 170, 54, LG, 1.0); s.t(175, 116, "爵无及恶德", 7.6, BR); s.t(175, 136, "爵不给无恒之人", 6.6, LG)
    s.t(295, 124, "→", 9, LG)
    s.rc(320, 92, 170, 54, LG, 1.0); s.t(405, 116, "民立而正", 7.6, INK); s.t(405, 136, "立成准则，跟着学", 6.6, LG)
    s.t(520, 124, "→", 9, LG)
    s.rc(545, 92, 140, 54, LG, 1.0); s.t(615, 116, "事烦则乱", 7.4,OCH); s.t(615, 136, "事神则难", 6.6, LG)
    s.ln(70, 164, 690, 164, LINE, 1.0, "5,4")
    s.t(380, 188, "不恒其德，或承之羞", 7.6, INK)
    s.t(380, 214, "恒其德贞，妇人吉，夫子凶", 7.6, INK)
    s.t(380, 240, "凡事都要问人，也是一种无恒", 7.0,OCH)
    s.ln(70, 258, 690, 258, LINE, 1.0, "3,3")
    s.t(380, 282, "开篇「爵不渎」，末章「爵无及恶德」", 7.2, BR)
    s.t(380, 308, "爵，是《缁衣》的骨", 7.4, BR)
    s.t(380, 340, "我给出去的位子，会不会成了样板", 7.2, LG)
    s.save("lj2447a-jue-wu-ji-e-de")


for f in (a2443, a2444, a2445, a2446, a2447):
    f()
print("story done")
