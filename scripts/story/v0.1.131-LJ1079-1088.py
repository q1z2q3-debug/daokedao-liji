# -*- coding: utf-8 -*-
"""v0.1.131 批（LJ1079-LJ1088）图一·故事图"""
import os, sys, math
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import P, INK, OCH, BR, LG

ROOT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji"
OUT = os.path.join(ROOT, "book", "story")
LINE = "#DCD5C8"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"


class S:
    def __init__(self):
        self.b = [f'<rect x="0.5" y="0.5" width="759" height="399" fill="{P}" stroke="{BR}" stroke-width="0.8"/>',
                  f'<line x1="40" y1="330" x2="720" y2="330" stroke="{BR}" stroke-width="1.1"/>']

    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{d}/>')

    def rc(self, x, y, w, h, c=INK, fill="none", sw=1.1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{d}/>')

    def pg(self, d, c=INK, fill="none", sw=1.1, dash=None):
        dd = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{dd}/>')

    def dot(self, x, y, r=3.0, c=INK):
        self.b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

    def ring(self, x, y, r=8, c=INK, sw=1.1):
        self.b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{sw}"/>')

    def xmark(self, x, y, r=7, c=OCH):
        self.ln(x - r, y - r, x + r, y + r, c, 1.2)
        self.ln(x - r, y + r, x + r, y - r, c, 1.2)

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-family="{FONT}">{s}</text>')

    def arr(self, x1, y1, x2, y2, c=BR, w=1.1):
        self.ln(x1, y1, x2, y2, c, w)
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L
        s = 8
        self.ln(x2, y2, x2 - ux * s + uy * s * 0.5, y2 - uy * s - ux * s * 0.5, c, w - 0.1)
        self.ln(x2, y2, x2 - ux * s - uy * s * 0.5, y2 - uy * s + ux * s * 0.5, c, w - 0.1)

    def save(self, key):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' +
               "\n".join(self.b) + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


def f1079a():
    s = S()
    s.t(380, 56, "一　曲　两　酒", 15, INK)
    s.t(380, 84, "共用一麹，分半而酿", 10, LG)
    s.rc(120, 150, 90, 54, INK, "none", 1.0)
    s.t(165, 182, "糵", 12, INK)
    s.t(165, 224, "一", 9, LG)
    s.arr(214, 168, 300, 150, LG, 0.9)
    s.arr(214, 190, 300, 226, LG, 0.9)
    s.pg("M330 132 L410 132 L398 248 L342 248 Z", INK, "none", 1.1)
    s.t(370, 168, "精米嘉器", 9, BR)
    s.t(370, 272, "醇　厚", 10, INK)
    s.pg("M470 176 L530 176 L521 248 L479 248 Z", INK, "none", 1.1)
    s.t(500, 206, "粗米弊器", 8, LG)
    s.t(500, 272, "醨　薄", 9, LG)
    s.t(380, 300, "曲同而器异，故味分厚薄", 9, BR)
    s.t(380, 348, "礼不偏心，人各有其器", 9, BR)
    s.save("lj1079a-niang-jiu")


def f1080a():
    s = S()
    s.t(380, 56, "一　柄　一　序", 15, INK)
    s.t(380, 84, "义之柄可握，礼之序可循", 10, LG)
    s.ln(180, 126, 180, 254, INK, 1.5)
    s.rc(162, 196, 36, 22, INK, "none", 1.1)
    s.t(180, 274, "柄：操也", 9, BR)
    s.t(180, 294, "执持而用", 8, LG)
    for i in range(3):
        x = 420 + i * 60
        s.rc(x, 240 - i * 34, 60, 34, INK, "none", 1.0)
    s.t(568, 274, "序：礼之次序", 9, BR)
    s.t(480, 300, "先　后", 8, LG)
    s.t(380, 200, "治人情者，两手并用", 9, BR)
    s.t(380, 348, "没有柄的道理只能谈，不能用力", 9, BR)
    s.save("lj1080a-er-bing")


def f1081a():
    s = S()
    s.t(380, 56, "圣　王　之　田", 15, INK)
    s.t(380, 84, "耕·种·耨·聚·安", 10, LG)
    s.rc(150, 112, 460, 74, LG, "none", 0.9)
    for r in range(3):
        s.ln(150, 142 + r * 24, 610, 142 + r * 24, LINE, 1.2)
    s.t(164, 128, "人情", 9, BR, "start")
    steps = [(150, "耕", "礼"), (265, "种", "义"), (380, "耨", "学"),
             (495, "聚", "仁"), (610, "安", "乐")]
    for i, (x, a, b) in enumerate(steps):
        s.rc(x - 34, 214, 68, 40, INK, "none", 1.0)
        s.t(x, 238, a, 12, INK)
        s.t(x, 270, b, 9, LG)
        if i:
            s.arr(x - 84, 234, x - 40, 234, LG, 0.8)
    s.t(380, 300, "耨最难：苗出则草亦出", 9, LG)
    s.t(380, 348, "治人情如种田，次序不能倒", 9, BR)
    s.save("lj1081a-wu-gong")


def f1082a():
    s = S()
    s.t(380, 56, "华　与　实", 15, INK)
    s.t(380, 84, "义为华，礼为实", 10, LG)
    s.ln(380, 130, 380, 250, INK, 1.3)
    s.ln(320, 190, 380, 178, LINE, 1.0)
    s.ln(380, 178, 440, 196, LINE, 1.0)
    s.ring(300, 176, 11, OCH, 1.1)
    s.t(268, 180, "义", 9, OCH)
    s.ring(456, 200, 8, OCH, 1.0)
    s.t(482, 204, "礼", 9, OCH)
    s.dot(380, 232, 5, INK)
    s.t(380, 274, "根", 9, LG)
    s.t(380, 300, "花开过才有果，果是花的兑现", 9, BR)
    s.t(380, 348, "义不行成礼，就只是开过一场", 9, BR)
    s.save("lj1082a-hua-yu-shi")


def f1083a():
    s = S()
    s.t(380, 56, "练冠受吊", 15, INK)
    s.t(380, 84, "先王无此礼，主人以义起之", 10, LG)
    s.rc(300, 128, 160, 96, BR, "none", 1.2)
    s.rc(360, 184, 40, 40, INK, "none", 1.0)
    s.ln(380, 184, 380, 128, INK, 1.0)
    s.t(380, 118, "庙", 9, BR)
    s.t(320, 146, "外", 8, LG, "start")
    s.rc(250, 168, 34, 14, INK, "none", 1.0)
    s.t(267, 200, "练冠", 8, BR)
    s.dot(500, 176, 2.4, BR)
    s.dot(500, 190, 2.4, BR)
    s.t(520, 186, "涕洟", 8, BR, "start")
    s.rc(470, 150, 26, 34, LG, "none", 0.9, "4 3")
    s.t(483, 142, "越人", 8, LG)
    s.t(380, 262, "量事制宜：冠取半吉，哀存未尽，位守于庙", 9, LG)
    s.t(380, 348, "新礼看起来是新的，其实是量出来的", 9, BR)
    s.save("lj1083a-liang-shi-zhi-yi")


def f1084a():
    s = S()
    s.t(380, 56, "裁　断", 15, INK)
    s.t(380, 84, "才有分，爱有节", 10, LG)
    s.rc(120, 150, 200, 30, INK, "none", 1.0)
    s.t(220, 170, "才（艺）", 10, INK)
    s.rc(440, 220, 200, 30, INK, "none", 1.0)
    s.t(540, 240, "爱（仁）", 10, INK)
    s.pg("M330 120 L376 120 L388 220 L330 220 Z", OCH, "none", 1.3)
    s.ln(340, 200, 212, 172, OCH, 1.0, "5 4")
    s.ln(340, 214, 452, 232, OCH, 1.0, "5 4")
    s.t(330, 100, "义", 11, OCH)
    s.t(380, 274, "才过量则滥，爱过量则溺", 9, BR)
    s.t(380, 300, "过失多是好东西失控造的", 9, LG)
    s.t(380, 348, "说不出分寸的爱，必溺", 9, BR)
    s.save("lj1084a-cai-duan")


def f1085a():
    s = S()
    s.t(380, 56, "本　与　体", 15, INK)
    s.t(380, 84, "仁为义之本，为顺之体", 10, LG)
    s.ln(380, 140, 380, 250, INK, 1.4)
    for k in range(3):
        s.pg(f"M380 250 Q{330 - k * 6} 288 {300 - k * 14} 300", LG, "none", 1.0)
        s.pg(f"M380 250 Q{430 + k * 6} 288 {460 + k * 14} 300", LG, "none", 1.0)
    s.t(380, 128, "义", 11, INK)
    s.t(396, 226, "仁", 12, OCH, "start")
    s.dot(380, 250, 4.5, OCH)
    s.t(380, 318, "根在下，用在上", 9, LG)
    s.t(380, 348, "刀是树上的，树不是刀削出来的", 9, BR)
    s.save("lj1085a-ben-yu-ti")


def f1086a():
    s = S()
    s.t(380, 56, "六　喻　一　链", 15, INK)
    s.t(380, 84, "每步都做了，每步都差最后一下", 10, LG)
    xs = [96, 190, 284, 378, 472, 566]
    ws = ["无耜", "弗种", "弗耨", "弗获", "弗食", "弗肥"]
    for i, x in enumerate(xs):
        s.rc(x, 140, 86, 40, OCH if i == 5 else INK, "none", 1.0, "5 4" if i == 5 else None)
        s.t(x + 43, 165, ws[i], 10, OCH if i == 5 else INK)
        if i < 5:
            s.ln(x + 86, 160, x + 90, 160, LINE, 0.9)
    s.xmark(664, 160, 5)
    s.t(380, 216, "弗者，不之深也（何休注《公羊》）", 9, BR)
    s.t(380, 246, "耕·种·耨·获·食·肥，断面随处可断", 9, LG)
    s.t(380, 274, "吃了，可看不出吃过", 9, LG)
    s.t(380, 348, "程序全对，人没长，是最典型的空转", 9, BR)
    s.save("lj1086a-liu-yu")


def f1087a():
    s = S()
    s.t(380, 56, "四　级　皆　肥", 15, INK)
    s.t(380, 84, "身、家、国、天下", 10, LG)
    steps = [(120, 236, "人", "四体正"), (250, 206, "家", "三伦和"),
             (380, 176, "国", "四职序"), (510, 146, "天下", "五等相")]
    for i, (x, y, a, b) in enumerate(steps):
        s.rc(x, y, 110, 44, OCH if i == 3 else INK, "none", 1.1)
        s.t(x + 55, y + 22, a, 12, INK)
        s.t(x + 55, y + 38, b, 8, LG)
        s.ln(x + 110, y + 22, x + 130, y - 8, LINE, 0.9)
    s.t(200, 300, "下不肥，上不能肥", 9, BR)
    s.t(380, 348, "国富兵强而人瘦，按此标准不算肥", 9, BR)
    s.save("lj1087a-si-fei")


def f1088a():
    s = S()
    s.t(380, 56, "三　事　之　常", 15, INK)
    s.t(380, 84, "皆有礼，用无匮乏", 10, LG)
    xs = [190, 380, 570]
    ns = ["养生", "送死", "事鬼神"]
    sub = ["饮食·衣服·医药", "丧葬", "祭祀"]
    for i, x in enumerate(xs):
        s.rc(x - 70, 130, 140, 88, INK, "none", 1.1)
        s.t(x, 172, ns[i], 12, INK)
        s.t(x, 198, sub[i], 8, LG)
    s.ln(190, 240, 570, 240, OCH, 1.0, "6 4")
    s.t(380, 266, "皆有礼 · 用无匮乏", 9, OCH)
    s.t(380, 300, "生事之以礼，死葬之以礼", 9, LG)
    s.t(380, 348, "顺的最高形态，是不违礼，不是不违人", 9, BR)
    s.save("lj1088a-san-chang")


for fn in (f1079a, f1080a, f1081a, f1082a, f1083a, f1084a, f1085a, f1086a, f1087a, f1088a):
    fn()
print("ok")
