# -*- coding: utf-8 -*-
"""v0.1.96 批（LJ729-LJ738）图一·故事图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import P, INK, OCH, BR, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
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

    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-family="{FONT}">{s}</text>')

    def body(self, x, top=170, foot=330, arm_l=(-18, 20), arm_r=(20, 16)):
        self.b.append(f'<circle cx="{x}" cy="{top - 10}" r="8" fill="none" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top - 2}" x2="{x}" y2="{top + 46}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x - 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x + 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_l[0]}" y2="{top + arm_l[1]}" stroke="{INK}" stroke-width="1.0"/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_r[0]}" y2="{top + arm_r[1]}" stroke="{INK}" stroke-width="1.0"/>')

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


def f729a():
    s = S()
    s.t(380, 56, "冰益壮，地始坼，鹖旦不鸣，虎始交", 12, INK)
    for y in (322, 326):
        s.ln(100, y, 250, y, BR, 1.1)
    s.t(175, 356, "冰益壮", 9, LG)
    s.ln(392, 330, 392, 346, INK, 1.0)
    s.ln(416, 330, 416, 346, INK, 1.0)
    s.t(404, 366, "地坼", 9, LG)
    s.ln(500, 330, 512, 236, BR, 1.1)
    s.ln(512, 236, 536, 214, BR, 0.9)
    s.ln(512, 236, 494, 210, BR, 0.9)
    s.ring(520, 200, 5, INK, 0.9)
    s.t(530, 176, "鹖旦不鸣", 9, LG)
    s.ring(608, 316, 7, BR, 1.0)
    s.ring(624, 316, 7, BR, 1.0)
    s.t(620, 352, "虎始交", 9, LG)
    s.t(380, 384, "冬最深时，一切都在下面动", 9, LG)
    s.save("lj729a-bing-yi-zhuang")


def f730a():
    s = S()
    s.t(380, 56, "天子居玄堂大庙", 12, INK)
    x0, y0, c, g = 300, 150, 56, 6
    for r in range(3):
        for k in range(3):
            s.rc(x0 + k * (c + g), y0 + r * (c + g), c, c, LINE, sw=0.9)
    s.rc(x0 + c + g, y0 + c + g, c, c, OCH, sw=1.5)
    s.t(x0 + c + g + c / 2, y0 + c + g + 32, "大庙", 9, OCH)
    s.rc(x0, y0 + c + g, c, c, BR, sw=1.0, dash="4 3")
    s.t(x0 + c / 2, y0 + c + g + 32, "左个", 9, BR)
    s.body(200, 200, 330, arm_l=(-20, 4), arm_r=(26, -18))
    s.t(200, 356, "天子", 9, LG)
    s.t(380, 384, "一季只动一格：从偏室搬进正室", 9, LG)
    s.save("lj730a-xuan-tang-da-miao")


def f731a():
    s = S()
    s.t(380, 56, "饬死事：整军士，使有死志", 12, INK)
    s.body(270, 180, 330, arm_l=(-22, 8), arm_r=(30, -22))
    s.ln(300, 162, 300, 332, INK, 1.3)
    s.ln(300, 162, 322, 150, OCH, 1.0)
    s.ln(300, 176, 318, 176, BR, 0.9)
    s.t(300, 356, "执戈", 9, LG)
    for k in range(3):
        s.ln(430 + k * 26, 210 + k * 12, 484 + k * 26, 190 + k * 12, BR, 0.9)
    s.t(500, 300, "杀气之盛", 9, LG)
    s.t(600, 314, "冬气", 9, LG)
    s.t(380, 384, "借其气，不避其时", 9, LG)
    s.save("lj731a-chi-si-shi")


def f732a():
    s = S()
    s.t(380, 56, "土事毋作，慎毋发盖，命之曰畅月", 12, INK)
    s.rc(300, 180, 180, 150, INK, sw=1.1)
    s.rc(372, 268, 46, 62, OCH, sw=1.2)
    s.ln(366, 300, 424, 306, OCH, 1.4)
    s.t(390, 168, "毋发盖", 9, LG)
    s.t(286, 220, "土事毋作", 9, LG, "end")
    s.t(496, 220, "毋发室屋", 9, LG, "start")
    s.t(390, 356, "起大众", 9, LG)
    s.t(120, 210, "天地亦一房", 10, LG, "start")
    s.t(120, 236, "房有盖，有屋，有门", 9, LG, "start")
    s.t(120, 262, "开之即泄", 9, LG, "start")
    s.t(380, 384, "闭的反面不是开，是泄", 9, LG)
    s.save("lj732a-tian-di-zhi-fang")


def f733a():
    s = S()
    s.t(380, 56, "命奄尹申宫令，必重闭", 12, INK)
    s.rc(320, 200, 170, 130, INK, sw=1.1)
    s.rc(362, 222, 86, 108, BR, sw=1.0)
    for x, y in ((320 + 0, 200),):
        pass
    s.ln(322, 262, 350, 262, BR, 1.2)
    s.ln(366, 276, 392, 276, OCH, 1.2)
    s.ln(418, 276, 444, 276, OCH, 1.2)
    s.t(405, 192, "门闾", 9, LG)
    s.t(405, 352, "房室·重闭", 9, OCH)
    s.body(240, 190, 330, arm_l=(-18, 8), arm_r=(24, -14))
    s.t(240, 356, "奄尹", 9, LG)
    s.t(536, 286, "外内两重", 9, LG, "start")
    s.t(380, 384, "越往里越紧", 9, LG)
    s.save("lj733a-gong-men-chong-bi")


def f734a():
    s = S()
    s.t(380, 56, "乃命大酋：兼用六物，大酋监之", 12, INK)
    labs = ["秫", "麹", "湛", "泉", "陶", "火"]
    for i, lab in enumerate(labs):
        x = 150 + i * 82
        s.rc(x, 232, 30, 96, BR, sw=1.0)
        s.t(x + 15, 288, lab, 11, INK)
    s.body(96, 190, 330, arm_l=(-16, 8), arm_r=(26, -12))
    s.t(96, 356, "大酋", 9, LG)
    s.t(380, 384, "六物者事：由料到工，由工到火", 9, LG)
    s.save("lj734a-da-qiu-liu-wu")


def f735a():
    s = S()
    s.t(380, 56, "天子命有司祈祀四海、大川、名源、渊泽、井泉", 12, INK)
    s.pg("M 120 300 Q 152 286 184 300 Q 216 314 248 300 Q 280 286 312 300 Q 344 314 376 300 Q 408 286 440 300 Q 472 314 504 300 Q 536 286 568 300 Q 600 314 632 300", BR, sw=1.1)
    s.ring(180, 250, 9, INK, 1.0)
    s.t(180, 232, "海", 9, LG)
    s.ln(268, 250, 296, 250, INK, 1.1)
    s.t(282, 232, "川", 9, LG)
    s.dot(400, 250, 3.0, INK)
    s.t(400, 232, "源", 9, LG)
    s.ring(500, 250, 6, INK, 1.0)
    s.t(500, 232, "泽", 9, LG)
    s.dot(590, 250, 2.0, INK)
    s.t(590, 232, "泉", 9, LG)
    s.t(380, 356, "由大而小，井泉亦在祭列", 9, LG)
    s.t(380, 384, "冬天是水的季节", 9, LG)
    s.save("lj735a-qi-si-wu-shui")


def f736a():
    s = S()
    s.t(380, 56, "农有不收藏积聚者，取之不诘", 12, INK)
    for i, y in enumerate((312, 300, 288)):
        w = 150 - i * 30
        s.ln(300 - w / 2, y, 300 + w / 2, y, BR, 1.1)
    s.t(300, 356, "谷堆", 9, LG)
    s.body(170, 200, 330, arm_l=(-18, 10), arm_r=(46, -18))
    s.t(170, 356, "农", 9, LG)
    s.t(500, 300, "无人问其罪", 9, OCH)
    s.t(380, 384, "不罚取者，是逼藏者", 9, LG)
    s.save("lj736a-qu-zhi-bu-jie")


def f737a():
    s = S()
    s.t(380, 56, "山林薮泽：野虞教道之，侵夺者罪之不赦", 12, INK)
    s.body(230, 190, 330, arm_l=(-18, 10), arm_r=(40, -20))
    s.t(230, 356, "野虞", 9, LG)
    for x in (380, 406):
        s.ln(x, 210, x, 330, BR, 1.1)
        s.ln(x, 250, x + 14, 240, BR, 0.8)
        s.ln(x, 280, x + 14, 270, BR, 0.8)
    s.t(393, 356, "竹箭", 9, LG)
    s.ring(520, 260, 7, INK, 0.9)
    s.t(520, 286, "禽兽", 9, LG)
    s.t(500, 190, "教其取", 9, LG)
    s.t(380, 384, "许人向天讨食，不许人向人夺食", 9, LG)
    s.save("lj737a-ye-yu-jiao-dao")


def f738a():
    s = S()
    s.t(380, 56, "日短至，阴阳争，诸生荡", 12, INK)
    s.ln(100, 306, 380, 306, BR, 1.0, dash="6 5")
    s.t(240, 332, "夜长", 9, LG)
    s.ring(600, 306, 16, OCH, 1.2)
    s.t(600, 340, "日短至", 9, OCH)
    s.arr(300, 300, 300, 226, BR, 1.1)
    s.t(300, 210, "阳起", 9, BR)
    s.t(380, 384, "极处即反处", 9, LG)
    s.save("lj738a-ri-duan-zhi")


for fn in (f729a, f730a, f731a, f732a, f733a, f734a, f735a, f736a, f737a, f738a):
    fn()
print("story done 10")
