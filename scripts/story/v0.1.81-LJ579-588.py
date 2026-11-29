# -*- coding: utf-8 -*-
"""v0.1.81 批（LJ579–LJ588）图一·故事图：内联 SVG，输出 book/story/*.html"""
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

    def arrowh(self, x1, x2, y, c=INK, w=1.0):
        sgn = 1 if x2 > x1 else -1
        self.ln(x1, y, x2, y, c, w)
        self.pg(f"M {x2 - sgn * 7} {y - 4} L {x2} {y} L {x2 - sgn * 7} {y + 4}", c, sw=1.0)

    def save(self, key):
        body = "\n".join(self.b)
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'
               '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
               f'<path d="M0,0 L7,3 L0,6 z" fill="{BR}"/></marker></defs>\n' + body + "\n</svg>\n")
        with open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8") as f:
            f.write(svg)


# 579 始絺：裘挂起，絺上身
def f579():
    s = S()
    s.t(380, 62, "天子始絺", 12, INK)
    s.ln(110, 150, 270, 150, BR, 1.2)
    s.pg("M 150 150 L 150 236 L 190 246 L 230 236 L 230 150", BR, sw=1.0)
    s.ln(150, 164, 128, 226, BR, 1.0)
    s.ln(230, 164, 252, 226, BR, 1.0)
    s.ln(190, 150, 190, 246, BR, 0.8, "3,3")
    s.t(190, 268, "裘 · 挂起", 9, LG)
    s.ln(380, 130, 380, 330, BR, 1.1, "5,4")
    s.t(380, 118, "气之界", 9, BR)
    s.body(560, 180, 330, (-22, 14), (26, 8))
    s.pg("M 546 196 L 574 196 L 578 240 L 542 240 Z", OCH, sw=1.0)
    s.t(560, 268, "絺 · 暑服", 9, LG)
    s.t(380, 356, "门槛由气定，不由历定", 9, LG)
    s.save("lj579a-shi-chu-shu-fu")


# 580 劳农劝民：官持简，农列田间
def f580():
    s = S()
    s.t(380, 62, "命野虞出行田原，劳农劝民", 12, INK)
    for x in (150, 200, 250):
        s.ln(x, 330, x, 268, BR, 1.0)
        s.dot(x, 264, 2.6, BR)
    s.t(200, 352, "田", 9, LG)
    s.body(360, 176, 330, (-16, 20), (26, 6))
    s.rc(378, 190, 16, 46, BR, sw=1.0, dash="3,2")
    s.t(360, 268, "野虞（持简）", 9, LG)
    s.body(500, 200, 330, (-14, 18), (20, 10))
    s.body(590, 200, 330, (-14, 18), (20, 10))
    s.t(545, 268, "农", 9, LG)
    s.pg("M 424 300 L 452 300 L 448 330 L 428 330 Z", BR, sw=1.0)
    s.t(438, 276, "壶", 9, LG)
    s.arrowh(400, 478, 210)
    s.t(440, 198, "劳", 9, LG)
    s.save("lj580a-lao-nong-quan-min")


# 581 循行县鄙：司徒持节，县鄙小邑
def f581():
    s = S()
    s.t(380, 62, "命司徒循行县鄙", 12, INK)
    for x, h in ((120, 70), (250, 58), (380, 50)):
        s.rc(x, 330 - h, 96, h, BR, sw=1.0)
        s.ln(x, 330 - h + 14, x + 96, 330 - h + 14, BR, 0.7, "3,3")
        s.t(x + 48, 330 - h - 10, "鄙", 9, LG)
    s.arrowh(160, 250, 250)
    s.arrowh(290, 380, 250)
    s.body(560, 180, 330, (-16, 22), (28, 4))
    s.ln(588, 196, 588, 152, BR, 1.1)
    s.ring(588, 148, 4, BR, 1.0)
    s.t(560, 268, "司徒（持节）", 9, LG)
    s.arrowh(530, 450, 214)
    s.t(380, 356, "巡者，依次而遍", 9, LG)
    s.save("lj581a-xun-xing-xian-bi")


# 582 驱兽护谷：兽离谷，人持杖
def f582():
    s = S()
    s.t(380, 62, "驱兽毋害五穀", 12, INK)
    for x in (250, 285, 320):
        s.ln(x, 330, x, 258, BR, 1.1)
        for k in range(2):
            s.ln(x, 258 + k * 12, x - 8, 250 + k * 12, BR, 0.9)
            s.ln(x, 258 + k * 12, x + 8, 250 + k * 12, BR, 0.9)
        s.dot(x, 254, 2.2, BR)
    s.t(285, 352, "五穀", 9, LG)
    s.pg("M 424 300 Q 440 284 462 296 Q 480 306 486 300 L 486 314 L 424 314 Z", BR, sw=1.0)
    s.ln(432, 314, 432, 330, BR, 1.0)
    s.ln(448, 314, 448, 330, BR, 1.0)
    s.ln(468, 314, 468, 330, BR, 1.0)
    s.ln(480, 314, 480, 330, BR, 1.0)
    s.dot(422, 298, 2.6, BR)
    s.ln(486, 296, 498, 288, BR, 0.9)
    s.t(452, 352, "兽", 9, LG)
    s.arrowh(392, 330, 290, OCH)
    s.t(378, 278, "驱", 9, OCH)
    s.body(620, 200, 330, (-14, 20), (6, 40))
    s.ln(638, 230, 664, 236, BR, 1.1)
    s.t(620, 352, "驱者持杖", 9, LG)
    s.save("lj582a-qu-shou-wu-hai")


# 583 尝麦荐庙：庙门、麦束、彘
def f583():
    s = S()
    s.t(380, 62, "以彘尝麦，先荐寝庙", 12, INK)
    s.rc(110, 180, 130, 150, BR, sw=1.1)
    s.ln(175, 180, 175, 330, BR, 0.8, "3,3")
    s.ln(110, 180, 240, 180, BR, 1.3)
    s.t(175, 356, "寝庙", 9, LG)
    s.arrowh(390, 250, 210)
    s.t(320, 198, "先荐", 9, BR)
    s.body(430, 190, 330, (-16, 18), (30, 6))
    for x in (486, 500):
        s.ln(x, 214, x, 172, BR, 1.0)
        s.dot(x, 168, 3.0, BR)
    s.t(494, 356, "麦", 9, LG)
    s.pg("M 556 300 Q 572 284 594 296 Q 612 306 618 300 L 618 314 L 556 314 Z", BR, sw=1.0)
    s.ln(564, 314, 564, 330, BR, 1.0)
    s.ln(580, 314, 580, 330, BR, 1.0)
    s.ln(600, 314, 600, 330, BR, 1.0)
    s.ln(612, 314, 612, 330, BR, 1.0)
    s.dot(554, 298, 2.6, BR)
    s.t(592, 356, "彘（水畜）", 9, LG)
    s.save("lj583a-chang-mai-jian-miao")


# 584 聚药·靡草·麦秋
def f584():
    s = S()
    s.t(380, 62, "聚畜百药，靡草死，麦秋至", 12, INK)
    s.pg("M 150 264 L 230 264 L 220 330 L 160 330 Z", BR, sw=1.1)
    for x in (170, 190, 210):
        s.pg(f"M {x} 268 L {x} 236 Q {x - 7} 226 {x - 12} 238", BR, sw=0.9)
    s.t(190, 356, "聚药（采而储之）", 9, LG)
    for x in (330, 362, 394):
        s.pg(f"M {x} 330 L {x} 312 Q {x - 8} 300 {x - 18} 318", LINE, sw=1.0)
        s.pg(f"M {x} 326 Q {x + 8} 310 {x + 16} 322", LINE, sw=0.9)
    s.t(362, 356, "靡草死（枝叶靡细）", 9, LG)
    for x in (520, 556, 592):
        s.ln(x, 330, x, 268, BR, 1.1)
        for k in range(2):
            s.ln(x, 268 + k * 14, x - 9, 258 + k * 14, BR, 0.9)
            s.ln(x, 268 + k * 14, x + 9, 258 + k * 14, BR, 0.9)
        s.dot(x, 264, 2.2, BR)
    s.t(556, 356, "麦秋至", 9, LG)
    s.save("lj584a-ju-yao-mi-cao")


# 585 出轻系：狱门开，人出
def f585():
    s = S()
    s.t(380, 62, "断薄刑，决小罪，出轻系", 12, INK)
    s.rc(470, 170, 180, 160, BR, sw=1.2)
    s.ln(560, 170, 560, 330, BR, 1.2)
    s.t(560, 356, "狱", 9, LG)
    s.t(560, 152, "门开", 9, BR)
    s.body(360, 220, 330, (-16, 18), (22, 12))
    s.arrowh(462, 348, 244, OCH)
    s.t(400, 232, "出", 9, OCH)
    s.rc(120, 240, 90, 46, BR, sw=1.0, dash="3,3")
    s.t(165, 268, "轻系", 9, LG)
    s.t(380, 300, "断·决则不许　出则许", 9, BR)
    s.save("lj585a-chu-qing-xi")


# 586 后妃献茧：内命妇奉茧，后妃受
def f586():
    s = S()
    s.t(380, 62, "蚕事毕，后妃献茧", 12, INK)
    s.body(200, 200, 330, (-20, 20), (24, 6))
    s.ring(200, 168, 4.4, BR, 1.0)
    s.t(200, 268, "内命妇", 9, LG)
    s.ring(280, 236, 10, BR, 1.0)
    s.dot(280, 236, 2.4, BR)
    s.t(280, 268, "茧", 9, LG)
    s.arrowh(300, 462, 222)
    s.t(380, 208, "献", 9, OCH)
    s.body(500, 186, 330, (-18, 20), (18, 20))
    s.ring(486, 160, 3.6, BR, 1.0)
    s.ring(500, 154, 3.6, BR, 1.0)
    s.ring(514, 160, 3.6, BR, 1.0)
    s.t(500, 268, "后妃（受）", 9, LG)
    s.t(380, 356, "示于君，献于夫人——夫人不献", 9, LG)
    s.save("lj586a-hou-fei-xian-jian")


# 587 饮酎于朝：朝阶、爵、乐
def f587():
    s = S()
    s.t(380, 62, "天子饮酎，用礼乐", 12, INK)
    s.pg("M 200 330 L 240 268 L 520 268 L 560 330", BR, sw=1.1)
    s.t(380, 356, "朝", 9, LG)
    s.pg("M 326 268 L 328 228 Q 356 216 384 228 L 386 268 Z", OCH, sw=1.1)
    s.ln(320, 226, 392, 226, OCH, 1.2)
    s.ln(384, 226, 404, 218, OCH, 1.0)
    s.ln(340, 268, 340, 290, OCH, 0.9)
    s.ln(372, 268, 372, 290, OCH, 0.9)
    s.t(356, 250, "爵", 9, BR)
    s.ln(430, 196, 430, 268, BR, 1.2)
    s.ring(430, 200, 6, BR, 1.0)
    s.ln(430, 216, 470, 216, BR, 0.9)
    s.pg("M 466 206 L 474 226 L 458 226 Z", BR, sw=0.9)
    s.t(450, 250, "乐", 9, LG)
    s.t(300, 150, "重酿之酒，春酿夏成", 9, LG)
    s.save("lj587a-yin-zhou-yu-chao")


# 588 苦雨入保：冷雨、小城、人入
def f588():
    s = S()
    s.t(380, 62, "孟夏行秋令：苦雨数来，四鄙入保", 12, INK)
    for i in range(8):
        x = 90 + i * 52
        s.ln(x, 120, x - 8, 176, BR, 0.9, "5,4")
    s.t(90, 110, "苦雨（白露之类）", 9, LG, 'start')
    s.rc(320, 230, 150, 100, BR, sw=1.2)
    for x in (320, 360, 400, 440, 470):
        s.ln(x, 230, x, 216, BR, 1.0)
    s.t(395, 356, "保（小城）", 9, LG)
    s.body(560, 240, 330, (-16, 16), (22, 10))
    s.arrowh(540, 476, 290, OCH)
    s.t(510, 278, "入", 9, OCH)
    s.t(395, 196, "四鄙之民入保", 9, BR)
    s.save("lj588a-ku-yu-shu-lai")


for fn in (f579, f580, f581, f582, f583, f584, f585, f586, f587, f588):
    fn()
print("story done")
