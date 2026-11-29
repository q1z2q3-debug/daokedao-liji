# -*- coding: utf-8 -*-
"""v0.1.85 批（LJ619-LJ628）图一·故事图：内联 SVG，输出 book/story/*.html"""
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


def f619():
    s = S()
    s.t(380, 62, "虞人入山行木，毋有斩伐", 12, INK)
    for x in (250, 300, 350, 400, 450, 500):
        s.pg(f"M {x} 200 Q {x - 8} 250 {x - 4} 330", BR, sw=1.3)
        s.pg(f"M {x} 240 Q {x + 14} 250 {x + 10} 268", BR, sw=0.9)
    s.body(160, 200, 330, (-16, 16), (20, 4))
    s.t(160, 356, "虞人入山", 9, BR)
    s.xmark(320, 190, 12, OCH)
    s.t(380, 380, "山虞：仲冬斩阳木，仲夏斩阴木——有斩之时", 9, LG)
    s.t(600, 220, "未坚刃，不得取", 9, OCH)
    s.save("lj619a-yu-ren-xing-mu")


def f620():
    s = S()
    s.t(380, 62, "不可以兴土功，合诸侯，起兵动众", 12, INK)
    for i, x in enumerate((200, 355, 510)):
        s.ring(x, 240, 32, BR, 1.2)
        s.t(x, 245, ("土", "会", "兵")[i], 11, INK)
        s.xmark(x, 240, 19, OCH)
    s.t(200, 318, "兴土功", 9, LG)
    s.t(355, 318, "合诸侯", 9, LG)
    s.t(510, 318, "起兵动众", 9, LG)
    s.t(380, 356, "三事同禁：土将用事，气欲静", 9, BR)
    s.save("lj620a-san-bu-ke")


def f621():
    s = S()
    s.t(380, 62, "毋举大事，以摇养气", 12, INK)
    for i in range(4):
        s.pg(f"M {180 + i * 30} 330 Q {200 + i * 30} 280 {196 + i * 30} 210", BR, sw=1.2)
    s.t(210, 180, "养气", 10, INK)
    s.xmark(210, 196, 12, OCH)
    for x in (420, 480, 540, 600):
        s.rc(x, 250, 40, 30, BR, sw=1.0)
        s.ln(x + 6, 300, x + 34, 320, BR, 0.9)
    s.t(510, 226, "徭役 · 有为", 9, BR)
    s.t(380, 356, "大事不在规模，在「有为」", 9, LG)
    s.save("lj621a-yao-yang-qi")


def f622():
    s = S()
    s.t(380, 62, "毋发令而待，以妨神农之事", 12, INK)
    s.rc(160, 200, 120, 90, BR, sw=1.1)
    s.t(220, 226, "先发令", 10, INK)
    s.pg("M 300 245 Q 380 245 420 245", BR, sw=1.0, dash="4,3")
    s.rc(420, 200, 120, 90, OCH, sw=1.1, dash="4,3")
    s.t(480, 226, "后待时", 10, INK)
    s.t(480, 268, "民已知之", 9, LG)
    s.body(620, 200, 330, (-16, 16), (18, 10))
    s.t(620, 356, "民惊则心动", 9, OCH)
    s.t(380, 356, "土神神农，主稼穑", 9, BR)
    s.save("lj622a-wu-fa-ling-er-dai")


def f623():
    s = S()
    s.t(380, 62, "水潦盛昌，神农将持功", 12, INK)
    for y in (150, 172, 194, 216):
        s.pg(f"M 160 {y} Q 240 {y - 14} 320 {y} Q 400 {y + 12} 480 {y}", BR, sw=0.9)
    s.t(320, 130, "水潦盛昌", 9, OCH)
    s.pg("M 470 268 Q 560 250 650 268", BR, sw=1.0, dash="4,3")
    s.t(560, 296, "地受天泽，含养万物", 9, BR)
    s.t(380, 366, "六月主未，未有东井，东井是水", 9, LG)
    s.save("lj623a-shui-lao-sheng-chang")


def f624():
    s = S()
    s.t(380, 62, "土润溽暑", 12, INK)
    s.rc(160, 180, 440, 150, BR, sw=1.3)
    for y in (200, 226, 252, 278):
        s.pg(f"M 176 {y} Q 240 {y + 8} 300 {y} Q 360 {y - 8} 420 {y}", BR, sw=0.8)
    for y in (214, 240, 266):
        s.pg(f"M 430 {y} Q 490 {y + 10} 560 {y}", OCH, sw=0.8)
    s.t(240, 320, "润：水之入", 9, LG)
    s.t(500, 320, "溽：暑之蒸", 9, LG)
    s.t(380, 366, "不云降，降止是下耳；故言其流义，故云行", 9, BR)
    s.save("lj624a-tu-run-ru-shu")


def f625():
    s = S()
    s.t(380, 62, "大雨时行，烧薙行水，利以杀草", 12, INK)
    for i, (x, txt) in enumerate(((150, "芟"), (300, "烧"), (450, "渍"))):
        s.rc(x, 210, 110, 90, BR, sw=1.1)
        s.t(x + 55, 250, txt, 12, INK)
        if i < 2:
            s.ln(x + 116, 255, x + 144, 255, BR, 1.0)
            s.pg(f"M {x + 138} 251 L {x + 145} 255 L {x + 138} 259", BR, sw=0.8)
    s.t(205, 320, "去其茎", 9, LG)
    s.t(355, 320, "焚根株与种", 9, LG)
    s.t(505, 320, "壅水闷其根", 9, LG)
    s.t(380, 360, "五月夏至芟而暴之，六月烧之，雨后渍之", 9, BR)
    s.save("lj625a-shao-ti-xing-shui")


def f626():
    s = S()
    s.t(380, 62, "可以粪田畴，可以美土彊", 12, INK)
    s.rc(150, 210, 200, 90, BR, sw=1.1)
    s.t(250, 262, "田畴", 12, INK)
    s.rc(410, 210, 200, 90, BR, sw=1.1)
    s.t(510, 262, "土彊", 12, INK)
    s.pg("M 360 254 Q 380 244 400 254 Q 390 268 370 262 Z", OCH, sw=1.0)
    s.t(250, 320, "粪 · 壅苗之根", 9, LG)
    s.t(510, 320, "美 · 渍而壅粪", 9, LG)
    s.t(380, 360, "粪、美互文：亦可美田畴、粪土彊", 9, BR)
    s.save("lj626a-fen-tian-chou")


def f627():
    s = S()
    s.t(380, 62, "季夏行春令，则谷实鲜落", 12, INK)
    s.ln(140, 220, 640, 220, LINE, 1.0)
    for x in (200, 260, 320, 380, 440, 500):
        s.pg(f"M {x} 220 Q {x - 6} 250 {x - 2} 286", BR, sw=1.1)
    s.t(260, 306, "风多则实落", 9, LG)
    for x in (560, 590):
        s.pg(f"M {x} 240 Q {x + 8} 260 {x + 4} 280", BR, sw=1.0)
    s.dot(600, 300, 4, OCH)
    s.t(620, 320, "鲜少堕落", 9, OCH)
    s.body(140, 240, 330, (-16, 14), (18, 10))
    s.t(140, 356, "民乃迁徙：象风转移物", 9, BR)
    s.save("lj627a-gu-shi-xian-luo")


def f628():
    s = S()
    s.t(380, 62, "季夏行秋令，则丘隰水潦", 12, INK)
    s.pg("M 180 330 Q 230 200 320 214 L 340 260", BR, sw=1.4)
    s.pg("M 420 260 L 440 214 Q 530 200 580 330", BR, sw=1.4)
    s.ln(340, 260, 420, 260, BR, 1.4)
    s.t(255, 190, "丘", 10, LG)
    s.t(380, 288, "隰", 10, LG)
    for y in (272, 292, 312):
        s.pg(f"M 300 {y} Q 380 {y + 8} 460 {y}", OCH, sw=0.9)
    s.t(380, 356, "高下皆水：写灾不写大，写它及于不该及之处", 9, BR)
    s.save("lj628a-qiu-xi-shui-lao")


for fn in (f619, f620, f621, f622, f623, f624, f625, f626, f627, f628):
    fn()
print("ok")
