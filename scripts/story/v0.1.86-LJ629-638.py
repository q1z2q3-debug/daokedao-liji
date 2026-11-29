# -*- coding: utf-8 -*-
"""v0.1.86 批（LJ629-LJ638）图一·故事图：内联 SVG，输出 book/story/*.html"""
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


def f629():
    s = S()
    s.t(380, 62, "季夏行冬令：风寒不时", 12, INK)
    s.pg("M 300 330 L 300 232", BR, sw=1.5)
    for x1, y1, x2, y2 in ((300, 272, 258, 232), (300, 258, 346, 220), (300, 238, 306, 204)):
        s.ln(x1, y1, x2, y2, BR, 1.3)
    for x1, y1, x2, y2 in ((266, 240, 252, 218), (266, 240, 276, 214), (338, 228, 352, 208), (338, 228, 330, 204), (306, 204, 296, 188), (306, 204, 318, 188)):
        s.ln(x1, y1, x2, y2, BR, 1.0)
    for k in range(4):
        y = 120 + k * 26
        s.pg(f"M 430 {y} Q 480 {y - 8} 530 {y + 4}", OCH, sw=1.0)
        s.pg(f"M 470 {y + 12} Q 520 {y + 6} 570 {y + 16}", OCH, sw=0.8)
    s.t(300, 356, "树：不当其时之风", 9, BR)
    s.t(380, 384, "不问其有无，问其当不当其时", 9, LG)
    s.save("lj629a-feng-han-bu-shi")


def f630():
    s = S()
    s.t(380, 62, "中央土：四时之中，无时之处", 12, INK)
    for i, (x, y, w) in enumerate(((180, 150, "春"), (460, 150, "夏"), (180, 250, "秋"), (460, 250, "冬"))):
        s.rc(x, y, 120, 60, BR, sw=1.1)
        s.t(x + 60, y + 36, w, 10, INK)
    s.rc(330, 190, 100, 80, OCH, sw=1.4)
    s.t(380, 236, "土", 13, INK)
    s.t(380, 356, "四时各九十日，土每时寄王十八日", 9, BR)
    s.t(380, 384, "虽每分寄，而位本未宜，处于季夏之末、金火之间", 9, LG)
    s.save("lj630a-zhong-yang-tu")


def f631():
    s = S()
    s.t(380, 62, "其日戊己：戊之言茂，己之言起", 12, INK)
    s.pg("M 260 330 L 260 230", BR, sw=1.4)
    s.pg("M 260 250 Q 230 210 226 180", BR, sw=1.2)
    s.pg("M 260 250 Q 292 210 296 180", BR, sw=1.2)
    for k in range(3):
        s.dot(226 - k * 2, 176 - k * 10, 2.6, LG)
        s.dot(296 + k * 2, 176 - k * 10, 2.6, LG)
    s.pg("M 230 300 Q 226 280 232 262", OCH, sw=1.2)
    s.t(256, 356, "枝叶茂盛", 9, BR)
    s.t(516, 200, "含秀者抑屈而起", 10, OCH)
    s.pg("M 420 330 Q 424 300 428 274", OCH, sw=1.0)
    s.pg("M 428 274 Q 442 258 434 236", OCH, sw=1.1)
    s.dot(434, 232, 2.8, OCH)
    s.t(380, 384, "日之行从黄道，月为之佐", 9, LG)
    s.save("lj631a-wu-yan-mao")


def f632():
    s = S()
    s.t(380, 62, "其帝黄帝，其神后土", 12, INK)
    s.rc(200, 160, 140, 140, BR, sw=1.1)
    s.rc(420, 160, 140, 140, BR, sw=1.1)
    s.t(270, 210, "黄精之君", 10, INK)
    s.t(270, 240, "黄帝轩辕氏", 9, LG)
    s.t(490, 210, "土官之神", 10, INK)
    s.t(490, 240, "犁（颛顼之子）", 9, LG)
    s.ln(345, 230, 415, 230, OCH, 1.2, "4,4")
    s.t(380, 218, "兼", 10, OCH)
    s.t(380, 356, "名是人的，实是气的；神不能两属，一神而两祀则礼无所归", 9, BR)
    s.t(380, 384, "兼字藏相生来路", 9, LG)
    s.save("lj632a-huang-di-hou-tu")


def f633():
    s = S()
    s.t(380, 62, "其虫倮：象物露见不隐藏", 12, INK)
    s.pg("M 320 268 Q 320 244 370 244 Q 424 244 424 268 Q 424 296 370 296 Q 320 296 320 268", BR, sw=1.3)
    s.pg("M 320 262 Q 300 258 306 246 Q 312 240 326 248", BR, sw=1.2)
    s.dot(312, 254, 2.2, INK)
    for x in (334, 358, 392, 414):
        s.ln(x, 296, x - 2, 330, BR, 1.0)
    s.pg("M 424 258 Q 448 246 458 254", BR, sw=1.0)
    s.t(370, 348, "倮：无毛羽鳞介之蔽", 9, BR)
    s.t(540, 200, "虎豹恒浅毛", 9, LG)
    s.t(540, 226, "毛不足蔽，取象不取界", 9, LG)
    s.t(380, 384, "不取五灵：取常以配时，不取异以骇人", 9, LG)
    s.save("lj633a-luo-chong")


def f634():
    s = S()
    s.t(380, 62, "其音宫：宫数八十一，君之象也", 12, INK)
    for i, h in enumerate((150, 120, 96, 72, 54)):
        x = 250 + i * 56
        s.rc(x, 300 - h, 30, h, OCH if i == 0 else BR, sw=1.3 if i == 0 else 1.0)
        s.t(x + 15, 318, ("宫", "商", "角", "徵", "羽")[i], 9, INK)
    s.t(380, 356, "最浊，君之象：最沉者最尊，沉者能容", 9, BR)
    s.t(380, 384, "季夏之气和，则宫声调", 9, LG)
    s.save("lj634a-gong-shu-ba-shi-yi")


def f635():
    s = S()
    s.t(380, 62, "律中黄锺之宫：土无候气之法", 12, INK)
    s.rc(330, 150, 100, 170, BR, sw=1.2)
    s.ln(330, 190, 430, 190, BR, 0.9)
    s.t(380, 180, "黄锺", 10, INK)
    for k in range(3):
        s.pg(f"M {440} {200 + k * 28} Q {470 + k * 6} {188 + k * 28} {500} {200 + k * 28}", OCH, sw=1.0)
        s.pg(f"M {500} {200 + k * 28} Q {530 + k * 6} {212 + k * 28} {560} {200 + k * 28}", OCH, sw=0.8)
    s.t(380, 348, "取黄锺宫声以应土", 9, BR)
    s.t(380, 384, "多「之宫」二字，问题就从气变成了声", 9, LG)
    s.save("lj635a-huang-zhong-zhi-gong")


def f636():
    s = S()
    s.t(380, 62, "其数五：土以生为本", 12, INK)
    for i in range(5):
        x = 250 + i * 56
        s.rc(x, 300 - 12 * (i + 1) * 2, 34, 12 * (i + 2) * 2, BR, sw=1.0)
    s.ring(250 + 4 * 56 + 17, 300 - 12 * 5 * 2 - 18, 9, OCH, 1.2)
    s.t(380, 348, "生数一二三四五；成数六七八九十", 9, BR)
    s.t(380, 384, "四时取成数，中央独取生数", 9, LG)
    s.save("lj636a-qi-shu-wu")


def f637():
    s = S()
    s.t(380, 62, "其祀中霤：室之中央", 12, INK)
    s.pg("M 200 300 L 300 200 L 400 300", BR, sw=1.3)
    s.pg("M 400 300 L 500 200 L 600 300", BR, sw=1.3)
    s.ln(170, 300, 630, 300, BR, 1.2)
    s.rc(330, 226, 60, 50, BR, sw=0.9)
    s.dot(360, 251, 3.2, OCH)
    for k in range(3):
        s.ln(352 + k * 8, 196 + k * 9, 348 + k * 8, 212 + k * 9, OCH, 0.8)
    s.t(360, 322, "中室", 9, BR)
    s.t(380, 356, "古者复穴：开上取明，雨霤之，是以名室为霤", 9, BR)
    s.t(380, 384, "主中央而神在室——土，五行之主", 9, LG)
    s.save("lj637a-zhong-liu")


def f638():
    s = S()
    s.t(380, 62, "祭先心：五藏之次，至此心为尊", 12, INK)
    s.rc(230, 230, 300, 80, BR, sw=1.2)
    for i in range(3):
        s.rc(266 + i * 90, 246, 48, 34, BR, sw=1.0)
        s.t(290 + i * 90, 268, ("心", "肺", "肝")[i], 10, INK)
    s.ring(290, 263, 15, OCH, 1.2)
    s.t(380, 204, "其祭肉，心肺肝各一", 9, LG)
    s.t(380, 348, "设主于牖下，北乡，他皆如祀户之礼", 9, BR)
    s.t(380, 384, "尊随时代，不尊一物", 9, LG)
    s.save("lj638a-ji-xian-xin")


for fn in (f629, f630, f631, f632, f633, f634, f635, f636, f637, f638):
    fn()
print("story ok")
