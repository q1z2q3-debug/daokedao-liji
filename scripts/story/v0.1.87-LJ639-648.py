# -*- coding: utf-8 -*-
"""v0.1.87 批（LJ639-LJ648）图一·故事图：内联 SVG，输出 book/story/*.html"""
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


def f639():
    s = S()
    s.t(380, 62, "天子居大庙大室，食稷与牛", 12, INK)
    s.rc(300, 150, 160, 160, BR, sw=1.2)
    s.rc(330, 180, 100, 100, OCH, sw=1.4)
    s.t(380, 240, "大室", 11, INK)
    s.body(210, 190, 330, (-16, 18), (18, 6))
    s.t(210, 356, "天子居中央", 9, BR)
    s.rc(520, 268, 56, 30, BR, sw=1.0)
    s.t(548, 288, "稷", 9, BR)
    s.pg("M 620 268 Q 620 254 638 254 Q 656 254 656 268 L 656 298 L 620 298 Z", BR, sw=1.1)
    s.t(638, 320, "牛", 9, BR)
    s.t(380, 384, "八项皆有象：圜能覆，闳能容，牛能载，稷能养", 9, LG)
    s.save("lj639a-da-miao-da-shi")


def f640():
    s = S()
    s.t(380, 62, "孟秋之月，日在翼", 12, INK)
    s.pg("M 80 330 Q 380 90 690 330", BR, sw=1.2)
    for x, y, n in ((200, 232, "张"), (380, 196, "翼"), (560, 232, "轸")):
        s.ring(x, y, 6, LG, 1.0)
        s.t(x, y - 12, n, 9, LG)
    s.dot(380, 196, 4.0, OCH)
    s.t(380, 178, "此月", 9, OCH)
    s.ln(300, 300, 460, 300, LINE, 0.9, "4,4")
    s.t(380, 320, "昏见建星，旦见毕", 9, BR)
    s.t(380, 384, "三者合起来，才定得住一个月的天象", 9, LG)
    s.save("lj640a-ri-zai-yi")


def f641():
    s = S()
    s.t(380, 62, "其日庚辛：庚之言更，辛之言新", 12, INK)
    s.pg("M 300 330 L 300 232", BR, sw=1.5)
    for x1, y1, x2, y2 in ((300, 280, 264, 240), (300, 268, 340, 236), (300, 240, 306, 208)):
        s.ln(x1, y1, x2, y2, BR, 1.3)
    for x1, y1, x2, y2 in ((272, 248, 260, 226), (272, 248, 282, 222), (332, 244, 344, 224), (332, 244, 326, 220), (306, 208, 298, 192), (306, 208, 316, 192)):
        s.ln(x1, y1, x2, y2, BR, 1.0)
    s.t(300, 356, "枝叶将改", 9, BR)
    s.t(470, 250, "肃然", 11, OCH)
    s.t(470, 274, "改而新", 9, LG)
    s.t(380, 384, "成熟不是长大，是定形", 9, LG)
    s.save("lj641a-geng-xin")


def f642():
    s = S()
    s.t(380, 62, "其帝少皞，其神蓐收", 12, INK)
    s.rc(240, 140, 280, 70, BR, sw=1.1)
    s.t(380, 182, "白精之君　少皞", 11, INK)
    s.ln(380, 214, 380, 250, BR, 1.1, "4,4")
    s.t(430, 236, "君虚而臣实", 9, LG, 'start')
    s.rc(240, 258, 280, 70, BR, sw=1.1)
    s.t(380, 300, "金官之臣　蓐收", 11, INK)
    s.t(380, 356, "蓐收者，言秋时万物摧辱而收敛", 9, BR)
    s.t(380, 384, "神名是一句压缩的时令", 9, LG)
    s.save("lj642a-shao-hao-ru-shou")


def f643():
    s = S()
    s.t(380, 62, "其虫毛：应凉气而备寒", 12, INK)
    s.pg("M 300 268 Q 300 240 372 240 Q 444 240 444 268 Q 444 296 372 296 Q 300 296 300 268", BR, sw=1.2)
    for k in range(6):
        s.ln(312 + k * 20, 245, 308 + k * 20, 233, BR, 0.9)
    for x in (330, 372, 414):
        s.ln(x, 296, x - 2, 330, BR, 1.0)
    s.t(372, 352, "狐貉生旃毛：毛是提前备好的寒衣", 9, BR)
    s.t(380, 384, "物已在备，人岂能不备", 9, LG)
    s.save("lj643a-mao-chong-bei-han")


def f644():
    s = S()
    s.t(380, 62, "其音商：三分徵益一以生商", 12, INK)
    for i in range(3):
        s.rc(200 + i * 44, 210, 36, 40, BR, sw=1.0)
    s.t(252, 200, "54", 9, LG)
    s.ln(360, 230, 392, 230, BR, 1.0)
    s.rc(400, 206, 90, 48, OCH, sw=1.3)
    s.t(445, 236, "72", 12, INK)
    s.t(300, 286, "三分徵，得十八", 9, BR)
    s.t(380, 356, "浊次宫，故为臣：只差一步", 9, BR)
    s.t(380, 384, "乱从次尊处起，而伤及最尊者", 9, LG)
    s.save("lj644a-shang-shu-qi-shi-er")


def f645():
    s = S()
    s.t(380, 62, "律中夷则：五寸七百二十九分寸之四百五十一", 12, INK)
    s.rc(180, 230, 400, 20, BR, sw=1.1)
    for i in range(6):
        s.ln(180 + i * 80, 230, 180 + i * 80, 250, BR, 0.8)
    s.t(400, 288, "五寸", 9, BR)
    s.pg("M 560 262 L 640 262", OCH, sw=1.4)
    s.t(600, 288, "余 451/729", 9, OCH)
    s.t(380, 320, "大吕生夷则，三分去一；分母亦随三分而变", 9, BR)
    s.t(380, 384, "古人算律，也在算单位本身", 9, LG)
    s.save("lj645a-yi-ze-wu-cun")


def f646():
    s = S()
    s.t(380, 62, "其数九：金生数四，成数九", 12, INK)
    for i in range(9):
        s.dot(250 + i * 20, 268, 2.4, OCH if i == 8 else INK)
    s.ring(250 + 8 * 20, 268, 11, OCH, 1.2)
    s.t(250, 302, "四", 9, LG)
    s.t(250 + 8 * 20, 302, "九", 9, OCH)
    s.t(380, 356, "但言九者，亦举其成数", 9, BR)
    s.t(380, 384, "九不是最大的数，是成了的数", 9, LG)
    s.save("lj646a-jiu-wei-cheng-shu")


def f647():
    s = S()
    s.t(380, 62, "其祀门：秋阴气出，祀之于门外", 12, INK)
    s.rc(330, 150, 110, 180, BR, sw=1.0, dash="6,5")
    s.ln(330, 200, 440, 200, BR, 1.0)
    s.t(386, 190, "门", 10, INK)
    s.ln(390, 208, 390, 248, BR, 1.0)
    s.ln(390, 208, 430, 240, BR, 0.8)
    s.dot(300, 236, 3.2, OCH)
    s.t(286, 226, "门外", 9, OCH, 'end')
    s.t(470, 250, "主北面 / 盛在俎东", 9, LG, 'start')
    s.t(380, 356, "祀之先祭肝者，秋为阴中，于藏直肝", 9, BR)
    s.t(380, 384, "以结构定位置，不以名义定位置", 9, LG)
    s.save("lj647a-men-wai-zhi-yin")


def f648():
    s = S()
    s.t(380, 62, "凉风至，白露降，寒蝉鸣", 12, INK)
    for k in range(3):
        s.pg(f"M 160 {180 + k * 26} Q 220 {172 + k * 26} 280 {180 + k * 26}", OCH, sw=1.0)
    s.t(220, 250, "凉风", 9, BR)
    for k in range(4):
        s.dot(400 + k * 30, 190 + (k % 2) * 12, 2.2, LG)
        s.ln(400 + k * 30, 204 + (k % 2) * 12, 398 + k * 30, 216 + (k % 2) * 12, LG, 0.7)
    s.t(460, 250, "白露", 9, BR)
    s.t(600, 192, "寒蝉", 9, BR)
    s.pg("M 596 212 Q 610 228 600 244", BR, sw=0.9)
    s.t(380, 356, "皆记时候也：这不是命令，是记录", 9, BR)
    s.t(380, 384, "秋之来，是层层落下来的", 9, LG)
    s.save("lj648a-liang-feng-bai-lu")


for fn in (f639, f640, f641, f642, f643, f644, f645, f646, f647, f648):
    fn()
print("story ok")
