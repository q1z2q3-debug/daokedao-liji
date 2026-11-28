# -*- coding: utf-8 -*-
"""生成 v0.1.69 批（LJ459–LJ468）图一·故事图：内联 SVG 手绘，输出 book/story/*.html"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "book", "story")
P, INK, OCH, BR, LG = "#F7F4EE", "#25211D", "#994433", "#7C6D5C", "#9A9186"
W, H = 760, 400


class S:
    def __init__(self):
        self.b = [f'<rect x="0.5" y="0.5" width="759" height="399" fill="{P}" stroke="{BR}" stroke-width="0.8"/>']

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

    def ring(self, x, y, r=8, c=INK, sw=1.0):
        self.b.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{sw}"/>')

    def arr(self, x1, y1, x2, y2, c=BR, w=1.1, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{d} '
                      f'marker-end="url(#ah)"/>')

    def xm(self, x, y, s=5, c=OCH, w=1.3):
        self.b += [f'<line x1="{x-s}" y1="{y-s}" x2="{x+s}" y2="{y+s}" stroke="{c}" stroke-width="{w}"/>',
                   f'<line x1="{x-s}" y1="{y+s}" x2="{x+s}" y2="{y-s}" stroke="{c}" stroke-width="{w}"/>']

    def man(self, x, y, h=52, robe=False, c=INK):
        """y 为脚底；头圆，身竖，两腿两臂"""
        self.ring(x, y - h, 8, c, 1.2)
        self.ln(x, y - h + 8, x, y - 22, c, 1.2)
        if robe:
            self.pg(f"M{x-11},{y-22} L{x+11},{y-22} L{x+15},{y} L{x-15},{y} Z", c, "none", 1.1)
        else:
            self.ln(x, y - 22, x - 9, y, c, 1.2)
            self.ln(x, y - 22, x + 9, y, c, 1.2)
        self.ln(x, y - h + 18, x - 13, y - h + 34, c, 1.1)
        self.ln(x, y - h + 18, x + 13, y - h + 34, c, 1.1)

    def save(self, key):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">\n'
               '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto">'
               f'<path d="M0,0 L7,3 L0,6 z" fill="{BR}"/></marker></defs>\n' + "\n".join(self.b) + "\n</svg>\n")
        os.makedirs(OUT, exist_ok=True)
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write(svg)
        return key


def s459():
    s = S()
    s.ln(40, 320, 720, 320, BR)
    # 司空执尺量地
    s.man(118, 320, 56, robe=True)
    s.ln(96, 300, 206, 300, INK, 1.6)           # 尺，横置于地
    for i in range(1, 8):
        s.ln(96 + i * 13, 300, 96 + i * 13, 288, OCH, 0.9)
    s.ln(96, 300, 96, 284, OCH, 1.2)
    # 山川
    s.pg("M196,320 L232,250 L268,320", BR)
    s.pg("M250,320 L290,266 L330,320", BR)
    for i in range(3):
        s.pg(f"M196,{300+i*7} q12,-8 24,0 q12,8 24,0", BR, "none", 0.9)
    # 沮泽：草与水
    s.pg("M352,320 q26,-4 52,0", BR, "none", 0.9)
    for x in (366, 380, 394):
        s.ln(x, 316, x - 3, 300, LG, 0.9)
        s.ln(x, 316, x + 3, 300, LG, 0.9)
    # 四时
    s.rc(280, 92, 4 * 34, 34, BR, "none", 1.0)
    for i, x in enumerate((280, 314, 348, 382)):
        s.ln(x, 92, x, 126, BR, 0.8)
        if i == 0:
            s.ln(x + 5, 104, x + 29, 104, LG, 0.9)
        elif i == 1:
            s.dot(x + 17, 109, 5, OCH)
        elif i == 2:
            s.ln(x + 8, 100, x + 26, 118, LG, 0.9)
            s.ln(x + 26, 100, x + 8, 118, LG, 0.9)
        else:
            s.ln(x + 7, 114, x + 27, 114, LG, 0.9)
    s.t = None
    # 邑：九宫
    for i in range(3):
        for j in range(3):
            s.rc(470 + j * 34, 200 + i * 34, 34, 34, BR, "none", 0.9)
    s.rc(470, 200, 102, 102, BR, "none", 1.2)
    s.dot(487, 217, 3.2, OCH)
    # 兴事：夯者
    s.man(628, 320, 54, robe=True)
    s.ln(652, 252, 652, 300, INK, 1.6)          # 杵
    s.rc(644, 244, 16, 12, INK, "none", 1.1)
    for y in (300, 308):
        s.ln(640, y, 668, y, LG, 0.9)
    return s.save("lj459a-sikong-du-di")


def s460():
    s = S()
    s.ln(40, 322, 720, 322, BR)
    # 老人扶杖
    s.man(110, 322, 50, robe=True)
    s.ln(132, 276, 132, 322, INK, 1.2)
    # 老人之担：两小筐，三刻
    s.ln(78, 268, 142, 268, BR, 1.1)
    for x in (82, 138):
        s.pg(f"M{x-9},268 L{x+9},268 L{x+6},244 L{x-6},244 Z", BR, "none", 1.0)
    for i in range(3):
        s.ln(84 + i * 4, 262, 84 + i * 4, 250, OCH, 0.8)
    # 壮者
    s.man(560, 322, 66, robe=False)
    s.ln(516, 250, 604, 250, BR, 1.1)
    for x in (520, 600):
        s.pg(f"M{x-13},250 L{x+13},250 L{x+9},210 L{x-9},210 Z", BR, "none", 1.0)
    for i in range(5):
        s.ln(524 + i * 5, 242, 524 + i * 5, 220, OCH, 0.8)
    for i in range(5):
        s.ln(588 + i * 5, 242, 588 + i * 5, 220, OCH, 0.8)
    # 中间：两碗，一小一大；一碗满
    s.pg("M322,300 q18,20 36,0 Z" if False else "M322,296 q18,22 36,0 q-4,26 -18,26 q-14,0 -18,-26 Z", BR)
    s.pg("M400,282 q24,28 48,0 q-6,34 -24,34 q-18,0 -24,-34 Z", BR)
    s.ln(352, 300, 352, 300, BR, 0.1)
    # 满粮：碗上三弧
    s.pg("M324,298 q16,-9 32,0", OCH, "none", 1.3)
    s.pg("M402,284 q22,-11 44,0", OCH, "none", 1.3)
    # 天平：横梁，左小右大
    s.ln(240, 150, 500, 150, INK, 1.4)
    s.ln(370, 150, 370, 214, BR, 1.0)
    s.pg("M370,214 L346,214 L394,214 Z", BR, "none", 1.0)
    s.pg("M240,150 L240,152" if False else "M228,150 L252,150 L240,168 Z", BR, "none", 1.0)
    s.pg("M488,150 L512,150 L500,176 Z", BR, "none", 1.0)
    s.dot(240, 186, 4, OCH)
    s.dot(500, 196, 5, OCH)
    return s.save("lj460a-lao-shi-zhuang-shi")


def s461():
    s = S()
    s.ln(380, 70, 380, 340, LINE := "#DCD5C8", 1.0, "4,4")
    s.ln(60, 205, 700, 205, "#DCD5C8", 1.0, "4,4")
    # 左上 寒：雪
    for x, y in ((110, 110), (200, 110), (155, 150), (240, 150)):
        for a in range(3):
            pass
        s.ln(x - 8, y + 6, x + 8, y - 6, LG, 0.9)
        s.ln(x - 8, y - 6, x + 8, y + 6, LG, 0.9)
        s.ln(x, y - 8, x, y + 8, LG, 0.9)
    s.man(170, 190, 46, robe=True)
    s.dot(170, 190 - 46, 8, INK)
    # 右上 暖：日
    s.ring(560, 110, 22, OCH, 1.3)
    for a in range(8):
        pass
    import math
    for k in range(8):
        ax, ay = math.cos(k * math.pi / 4), math.sin(k * math.pi / 4)
        s.ln(560 + ax * 30, 110 + ay * 30, 560 + ax * 42, 110 + ay * 42, OCH, 1.0)
    s.man(560, 190, 46, robe=True)
    # 左下 燥：裂土
    s.ln(70, 316, 250, 316, BR, 1.0)
    s.pg("M96,316 l10,12 l-6,10 l12,10", OCH, "none", 1.3)
    s.pg("M150,316 l10,14 l-6,10 l12,10", OCH, "none", 1.3)
    s.man(196, 316, 44, robe=True)
    # 右下 湿：水
    for i in range(3):
        s.pg(f"M430,{300+i*9} q26,-9 52,0 q26,9 52,0", BR, "none", 1.0)
    s.man(470, 300, 44, robe=True)
    return s.save("lj461a-yin-cai-ju-di")


def s462():
    s = S()
    # 六物：谷、川、性、味、器、衣
    items = [180, 260, 340, 420, 500, 580]
    # 谷
    s.ln(180, 250, 180, 190, INK, 1.1)
    for dy in (-16, 0, 16):
        s.ln(180, 190 + dy, 196, 178 + dy, BR, 0.9)
        s.ln(180, 190 + dy, 164, 178 + dy, BR, 0.9)
    # 川
    for i in range(2):
        s.pg(f"M240,{200+i*16} q20,-10 40,0", BR, "none", 1.0)
    # 性：心形（两弧）
    s.ring(322, 202, 12, BR, 1.1)
    s.ring(338, 202, 12, BR, 1.1)
    s.pg("M310,206 L330,246 L350,206", BR, "none", 1.1)
    # 味：三碗
    for x in (398, 420, 442):
        s.pg(f"M{x-10},238 q10,14 20,0 q-2,16 -10,16 q-8,0 -10,-16 Z", BR, "none", 1.0)
        s.pg(f"M{x-6},{232} q6,-7 12,0", OCH, "none", 1.0)
    # 器：锤
    s.rc(488, 198, 30, 18, BR, "none", 1.3)
    s.ln(503, 216, 503, 252, INK, 1.3)
    s.ln(503, 252, 516, 252, INK, 1.1)
    # 衣
    s.pg("M566,246 L566,214 L556,204 L546,214 M566,214 L576,204 L586,214 L586,246 "
         "M566,246 L586,246", BR, "none", 1.1)
    s.pg("M572,246 q7,10 14,0", LG, "none", 0.9)
    # 两界：两条不动之线，柱托之
    s.ln(90, 300, 670, 300, BR, 1.2)
    s.ln(90, 322, 670, 322, BR, 1.2)
    for x in (150, 610):
        s.rc(x, 292, 14, 36, OCH, "none", 1.3)
    s.pg("M90,300 L90,322", BR, "none", 1.1)
    s.pg("M670,300 L670,322", BR, "none", 1.1)
    return s.save("lj462a-liu-yi-liang-bu-yi")


def s463():
    import math
    s = S()
    # 中心城
    s.rc(340, 180, 80, 60, OCH, "none", 1.4)
    for x in (348, 364, 380, 396, 412):
        s.rc(x, 172, 10, 8, OCH, "none", 1.1)
    s.rc(370, 214, 20, 26, OCH, "none", 1.2)
    # 四方人
    s.man(180, 200, 54, robe=True)
    s.man(580, 200, 54, robe=True)
    s.man(380, 100, 54, robe=True)
    s.man(380, 356, 54, robe=True)
    # 外圈虚圆＋四叉
    s.ring(380, 200, 152, BR, 1.0)
    for a in (0, 90, 180, 270):
        ang = a * math.pi / 180
        ex, ey = 380 + math.cos(ang) * 168, 200 + math.sin(ang) * 168
        s.ln(380 + math.cos(ang) * 152, 200 + math.sin(ang) * 152, ex, ey, BR, 1.0)
        s.xm(ex, ey, 6)
    return s.save("lj463a-wu-fang-zhi-xing")


def s464():
    s = S()
    s.ln(380, 90, 380, 340, "#DCD5C8", 1.0, "4,4")
    # 东夷：被发
    s.man(180, 300, 60, robe=True)
    for dx, bend in ((-9, -16), (0, 0), (9, 16)):
        s.pg(f"M{180+dx},236 q{bend},24 {bend*1.1},44", INK, "none", 1.0)
    for dy in (0, 12, 24):
        s.ln(170, 256 + dy, 178, 262 + dy, OCH, 1.5)
        s.ln(190, 256 + dy, 198, 262 + dy, OCH, 1.5)
    s.rc(172, 252, 16, 28, OCH, "none", 0.8, "3,2")
    # 南蛮：雕题交趾
    s.man(560, 300, 60, robe=True)
    s.ln(548, 238, 572, 238, OCH, 2.0)
    s.dot(560, 232, 2.8, OCH)
    s.pg("M544,244 q16,-6 32,0", LG, "none", 0.9)
    # 交趾：两足交叉
    s.ln(548, 300, 566, 292, INK, 1.2)
    s.ln(556, 300, 572, 292, INK, 1.2)
    # 不火食：左边生鱼，右边果
    s.pg("M208,330 q20,-12 40,0 q-6,10 -20,10 q-14,0 -20,-10 Z", BR)
    s.dot(214, 328, 1.8, INK)
    s.ring(508, 330, 11, BR, 1.1)
    s.ln(508, 319, 508, 312, LG, 0.9)
    # 下方海波
    for i in range(2):
        s.pg(f"M260,{352+i*10} q30,-8 60,0 q30,8 60,0", BR, "none", 0.9)
    return s.save("lj464a-dong-nan-er-fang")


def s465():
    s = S()
    s.ln(380, 90, 380, 340, "#DCD5C8", 1.0, "4,4")
    # 西戎：皮衣＋羊
    s.man(170, 300, 58, robe=True)
    s.pg("M148,262 L166,250 L192,262", BR, "none", 1.2)
    s.pg("M152,278 L188,278", BR, "none", 0.9)
    for x in (238, 286):
        s.pg(f"M{x-18},300 q6,-18 18,-18 q8,0 10,8 q8,-8 14,0 q8,0 8,10", BR, "none", 1.1)
        s.ring(x + 26, 292, 7, BR, 1.0)
        s.ln(x - 12, 300, x - 12, 314, BR, 0.9)
        s.ln(x + 12, 300, x + 12, 314, BR, 0.9)
    # 北狄：羽衣、穴居、无谷
    s.man(560, 300, 58, robe=True)
    for dx in (-10, 0, 10):
        s.pg(f"M{560+dx},252 q{dx*0.5},-14 {dx*0.8},-24", INK, "none", 0.9)
    s.pg("M508,332 q0,-56 46,-56 q46,0 46,56", BR, "none", 1.3)   # 穴
    s.ln(508, 332, 600, 332, BR, 1.0)
    for tail in ((618, 314), (618, 340)):
        s.ln(tail[0], tail[1], tail[0] + 30, tail[1], INK, 1.2)
        s.dot(tail[0], tail[1], 3.4, INK)
        s.dot(tail[0] + 30, tail[1], 3.4, INK)
        s.dot(tail[0] + 30, tail[1] + (4 if tail[1] < 330 else -4), 2.6, INK)
    # 雪
    for x, y in ((110, 120), (200, 100), (300, 130), (470, 118), (660, 140), (640, 96)):
        s.ln(x - 6, y, x + 6, y, LG, 0.9)
        s.ln(x, y - 6, x, y + 6, LG, 0.9)
    return s.save("lj465a-xi-bei-er-fang")


def s466():
    s = S()
    xs = [90, 218, 346, 474, 602]
    for i, x in enumerate(xs):
        s.rc(x, 150, 100, 100, BR, "none", 1.1)
    # 安居：屋
    s.pg("M104,215 L140,180 L176,215 Z", INK, "none", 1.2)
    s.rc(128, 215, 24, 26, INK, "none", 1.1)
    # 和味：碗
    s.pg("M246,222 q20,24 40,0 q-4,30 -20,30 q-16,0 -20,-30 Z", BR, "none", 1.2)
    s.pg("M252,214 q14,-8 28,0", OCH, "none", 1.2)
    # 宜服：衣
    s.pg("M366,240 L366,206 L354,194 L344,204 L344,240 M366,206 L378,194 L388,204 L388,240 "
         "M366,240 L388,240", INK, "none", 1.2)
    # 利用：锄
    s.ln(500, 160, 526, 232, INK, 1.6)
    s.pg("M516,232 q14,-8 26,4 l-8,14 q-14,2 -20,-10 Z", BR)
    # 备器：架与三器
    s.ln(614, 196, 692, 196, BR, 1.2)
    s.ln(614, 224, 692, 224, BR, 1.2)
    for x, y in ((624, 174), (650, 168), (676, 174)):
        s.rc(x, y, 16, 16, INK, "none", 1.0)
    # 底：五者有序，一道长箭头
    s.arr(100, 300, 690, 300, BR, 1.0)
    for x in (150, 370, 590):
        s.dot(x, 300, 3, LG)
    return s.save("lj466a-wu-you-zi-zu")


def s467():
    s = S()
    # 中央传语者
    s.man(380, 300, 62, robe=True)
    s.ring(380, 238, 8, OCH, 1.4)
    # 四方人
    s.man(150, 150, 46, robe=True)
    s.man(610, 150, 46, robe=True)
    s.man(150, 316, 46, robe=True)
    s.man(610, 316, 46, robe=True)
    # 四虚线达中
    for (x, y) in ((150, 150), (610, 150), (150, 316), (610, 316)):
        s.ln(x + (24 if x < 380 else -24), y, 380 + (-26 if x < 380 else 26), 250, BR, 0.9, "5,4")
    # 四名之牌（空框，形制各别）
    s.rc(196, 104, 30, 22, BR, "none", 1.0)
    s.rc(534, 104, 30, 22, BR, "none", 1.0)
    s.rc(196, 330, 30, 22, BR, "none", 1.0)
    s.rc(534, 330, 30, 22, BR, "none", 1.0)
    s.ln(200, 126, 200, 118, LG, 0.8)
    s.ln(544, 126, 544, 118, LG, 0.8)
    s.dot(211, 337, 2.2, OCH)
    s.dot(549, 337, 2.2, OCH)
    return s.save("lj467a-si-yi-zhi-guan")


def s468():
    s = S()
    s.ln(40, 320, 720, 320, BR)
    # 民居三间
    for i in range(3):
        x = 70 + i * 66
        s.pg(f"M{x},280 L{x+26},252 L{x+52},280 Z", INK, "none", 1.1)
        s.rc(x + 22, 288, 16, 32, INK, "none", 1.0)
    # 井田
    s.rc(290, 240, 100, 80, BR, "none", 1.2)
    s.ln(324, 240, 324, 320, BR, 0.8)
    s.ln(357, 240, 357, 320, BR, 0.8)
    s.ln(290, 267, 390, 267, BR, 0.8)
    s.ln(290, 294, 390, 294, BR, 0.8)
    s.dot(324, 253, 2.6, OCH)
    # 学：一堂二阶
    s.pg("M470,270 L540,222 L610,270 Z", OCH, "none", 1.5)
    s.rc(478, 270, 124, 50, OCH, "none", 1.4)
    s.rc(524, 284, 32, 36, OCH, "none", 1.2)
    s.ln(470, 320, 610, 320, OCH, 1.2)
    for x in (506, 544, 582):
        s.ln(x, 270, x, 320, "#DCD5C8", 0.9)
    s.ln(482, 326, 606, 326, OCH, 1.0)
    s.ln(492, 332, 596, 332, OCH, 1.0)
    # 次第箭头
    s.arr(200, 306, 274, 306, BR, 1.0)
    s.arr(412, 306, 462, 306, BR, 1.0)
    s.dot(680, 300, 3, LG)
    return s.save("lj468a-xian-an-hou-jiao")


if __name__ == "__main__":
    for fn in (s459, s460, s461, s462, s463, s464, s465, s466, s467, s468):
        print(fn())
