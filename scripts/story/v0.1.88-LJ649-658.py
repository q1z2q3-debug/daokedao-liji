# -*- coding: utf-8 -*-
"""v0.1.88 批（LJ649-LJ658）图一·故事图：内联 SVG，输出 book/story/*.html"""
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

    def body(self, x, top=170, foot=330, arm_l=(-18, 20), arm_r=(20, 16), dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<circle cx="{x}" cy="{top - 10}" r="8" fill="none" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top - 2}" x2="{x}" y2="{top + 46}" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x - 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 46}" x2="{x + 10}" y2="{foot}" stroke="{INK}" stroke-width="1.2"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_l[0]}" y2="{top + arm_l[1]}" stroke="{INK}" stroke-width="1.0"{d}/>')
        self.b.append(f'<line x1="{x}" y1="{top + 12}" x2="{x + arm_r[0]}" y2="{top + arm_r[1]}" stroke="{INK}" stroke-width="1.0"{d}/>')

    def xmark(self, x, y, r=16, c=INK):
        self.ln(x - r, y - r, x + r, y + r, c, 1.2)
        self.ln(x + r, y - r, x - r, y + r, c, 1.2)

    def save(self, key):
        body = "\n".join(self.b)
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'
               '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
               f'<path d="M0,0 L7,3 L0,6 z" fill="{BR}"/></marker></defs>\n' + body + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


def f649():
    s = S()
    s.t(380, 62, "天子居总章左个", 12, INK)
    gx, gy, gw = 260, 128, 56
    for i in range(3):
        for j in range(3):
            s.rc(gx + j * gw, gy + i * gw, gw, gw, BR, sw=1.0)
    s.rc(gx + gw, gy + gw, gw, gw, OCH, sw=1.4)
    s.t(gx + gw + 30, gy + gw + 36, "大庙", 10, OCH)
    s.t(gx + gw / 2, gy + 2 * gw + 62, "左个·南偏", 8, BR)
    s.t(gx + 2.5 * gw, gy + 2 * gw + 62, "右个", 8, LG)
    s.t(580, 200, "一季三室", 9, BR)
    s.t(580, 224, "左个、大庙、右个", 9, LG)
    s.t(380, 384, "制度以空间记时间", 9, LG)
    s.save("lj649a-zong-zhang-zuo-ge")


def f650():
    s = S()
    s.t(380, 62, "立秋之日，迎秋于西郊", 12, INK)
    s.body(280, 190, 330, (-14, 18), (16, 6))
    s.body(340, 196, 330, (-12, 16), (14, 6))
    s.t(310, 356, "天子亲帅三公九卿", 9, BR)
    s.pg("M 400 250 L 520 250", BR, sw=1.2)
    s.pg("M 512 244 L 522 250 L 512 256", BR, sw=1.0)
    s.t(470, 236, "西", 10, BR)
    s.rc(560, 210, 90, 90, OCH, sw=1.3, dash="5,4")
    s.t(605, 262, "白帝兆", 9, OCH)
    s.t(380, 384, "礼一半敬天，一半算天", 9, LG)
    s.save("lj650a-ying-qiu-xi-jiao")


def f651():
    s = S()
    s.t(380, 62, "选士厉兵，简练桀俊，专任有功", 12, INK)
    s.body(250, 190, 330, (-16, 20), (18, 10))
    s.t(250, 356, "选士", 9, BR)
    s.ln(370, 330, 370, 200, BR, 1.3)
    for k in range(3):
        s.ln(370, 220 + k * 34, 410, 206 + k * 34, BR, 1.0)
        s.ln(410, 206 + k * 34, 410, 236 + k * 34, BR, 1.0)
    s.t(400, 356, "厉兵", 9, BR)
    s.body(540, 190, 330, (-16, 20), (18, 10))
    s.ring(540, 190, 7, OCH, 1.2)
    s.t(540, 356, "专任有功", 9, OCH)
    s.t(380, 384, "人先于器，器先于练，练先于任", 9, LG)
    s.save("lj651a-xuan-shi-li-bing")


def f652():
    s = S()
    s.t(380, 62, "脩法制，缮囹圄，具桎梏", 12, INK)
    s.ln(300, 180, 300, 300, BR, 1.2)
    s.ln(380, 180, 380, 300, BR, 1.2)
    for k in range(4):
        s.ln(300, 196 + k * 26, 380, 196 + k * 26, BR, 0.9)
    s.t(340, 330, "囹圄", 9, BR)
    s.ring(490, 236, 30, OCH, 1.3)
    s.ring(552, 246, 16, OCH, 1.3)
    s.ln(518, 232, 538, 226, OCH, 1.2)
    s.t(520, 300, "桎梏", 9, OCH)
    s.t(340, 356, "从律令到处处设防", 9, BR)
    s.t(380, 384, "等到要用了才修，已经晚了一个季节", 9, LG)
    s.save("lj652a-xiu-fa-zhi")


def f653():
    s = S()
    s.t(380, 62, "瞻伤，察创，视折", 12, INK)
    s.rc(300, 170, 160, 160, BR, sw=1.2)
    s.ln(380, 172, 380, 328, LINE, 1.0, "4,4")
    s.t(380, 254, "", 9)
    s.dot(360, 210, 3.0, LG)
    s.dot(360, 250, 3.4, BR)
    s.dot(360, 296, 3.6, OCH)
    s.t(340, 214, "伤", 9, LG, 'end')
    s.t(340, 254, "创", 9, BR, 'end')
    s.t(340, 300, "折", 9, OCH, 'end')
    s.t(470, 210, "皮", 9, LG, 'start')
    s.t(470, 254, "肉", 9, BR, 'start')
    s.t(470, 300, "骨", 9, OCH, 'start')
    s.t(380, 356, "律是文字，人是身体：不验伤则断罪无据", 9, BR)
    s.t(380, 384, "刑的起点不是律，是身上的伤", 9, LG)
    s.save("lj653a-zhan-shang-cha-chuang")


def f654():
    s = S()
    s.t(380, 62, "农乃登穀，天子尝新", 12, INK)
    for k in range(3):
        s.ln(180 + k * 26, 330, 178 + k * 26, 250, BR, 1.3)
        s.pg(f"M {178 + k * 26} 268 Q {190 + k * 26} 256 {200 + k * 26} 268", BR, sw=0.9)
    s.t(205, 356, "登谷", 9, BR)
    s.pg("M 290 260 L 380 260", BR, sw=1.1)
    s.pg("M 372 254 L 382 260 L 372 266", BR, sw=1.0)
    s.rc(420, 200, 130, 110, OCH, sw=1.3)
    s.t(485, 244, "寝庙", 11, INK)
    s.t(485, 274, "先荐", 9, OCH)
    s.t(380, 384, "新得之物，先给祖先", 9, LG)
    s.save("lj654a-nong-deng-gu")


def f655():
    s = S()
    s.t(380, 62, "完隄坊，谨壅塞，以备水潦", 12, INK)
    s.pg("M 200 300 L 240 220 L 300 220 L 300 300", BR, sw=1.3)
    s.pg("M 460 300 L 460 220 L 520 220 L 560 300", BR, sw=1.3)
    for k in range(3):
        s.pg(f"M 330 {272 + k * 14} Q 380 {264 + k * 14} 430 {272 + k * 14}", LINE, sw=1.0)
    s.t(380, 318, "水", 9, LG)
    s.t(250, 330, "隄", 9, BR)
    s.t(510, 330, "坊", 9, BR)
    s.t(380, 360, "堤御于外，塞填于内", 9, BR)
    s.t(380, 384, "备的价值全在早", 9, LG)
    s.save("lj655a-shi-shou-lian")


def f656():
    s = S()
    s.t(380, 62, "毋以封诸侯，立大官，割地", 12, INK)
    s.rc(280, 190, 120, 80, BR, sw=1.1)
    s.ln(280, 230, 400, 230, BR, 0.9)
    s.t(340, 220, "封", 11, INK)
    s.t(340, 254, "诸侯", 9, LG)
    s.xmark(340, 230, 22, OCH)
    s.body(560, 200, 330, (-14, 18), (16, 6))
    s.t(560, 356, "分土于此月，非其时", 9, BR)
    s.t(340, 356, "此月禁分：收的季节", 9, BR)
    s.t(380, 384, "同一个禁令，逐条评判", 9, LG)
    s.save("lj656a-wu-feng-zhu-hou")


def f657():
    s = S()
    s.t(380, 62, "介虫败穀：稻蟹无遗种", 12, INK)
    for k in range(3):
        s.ln(300 + k * 40, 330, 298 + k * 40, 230, BR, 1.3)
        for j in range(3):
            s.pg(f"M {296 + k * 40} {240 + j * 20} Q {310 + k * 40} {232 + j * 20} {322 + k * 40} {240 + j * 20}", BR, sw=0.8)
    s.t(360, 356, "稻", 9, BR)
    for k in range(2):
        s.pg(f"M {480 + k * 60} 300 Q {480 + k * 60} 282 {504 + k * 60} 282 Q {528 + k * 60} 282 {528 + k * 60} 300", OCH, sw=1.2)
        s.ln(504 + k * 60, 300, 496 + k * 60, 322, OCH, 0.9)
        s.ln(504 + k * 60, 300, 512 + k * 60, 322, OCH, 0.9)
    s.t(540, 332, "蟹", 9, OCH)
    s.t(380, 384, "乘是叠加不是替换，其害在混不在克", 9, LG)
    s.save("lj657a-jie-chong-bai-gu")


def f658():
    s = S()
    s.t(380, 62, "行春令，则其国乃旱", 12, INK)
    s.ring(250, 210, 34, OCH, 1.3)
    for k in range(6):
        a = k * 60
        import math
        s.ln(250 + 40 * math.cos(math.radians(a)), 210 + 40 * math.sin(math.radians(a)),
             250 + 54 * math.cos(math.radians(a)), 210 + 54 * math.sin(math.radians(a)), OCH, 0.9)
    s.pg("M 320 230 Q 400 216 480 230", BR, sw=1.0)
    s.pg("M 320 260 Q 400 246 480 260", BR, sw=1.0)
    s.t(400, 192, "云雨以风除", 9, BR)
    s.ln(470, 210, 520, 264, BR, 1.0)
    s.t(540, 250, "风", 10, BR)
    s.t(380, 356, "旱不是缺水，是雨被带走了", 9, BR)
    s.t(380, 384, "能生而不能成", 9, LG)
    s.save("lj658a-yun-yu-yi-feng-chu")


for fn in (f649, f650, f651, f652, f653, f654, f655, f656, f657, f658):
    fn()
print("story ok")
