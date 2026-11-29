# -*- coding: utf-8 -*-
"""v0.1.91 批（LJ679-LJ688）图一·故事图"""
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

    def xmark(self, x, y, r=7, c=OCH):
        self.ln(x - r, y - r, x + r, y + r, c, 1.2)
        self.ln(x + r, y - r, x - r, y + r, c, 1.2)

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


def f679a():
    s = S()
    s.t(380, 62, "行冬令，则风灾数起", 12, INK)
    for k in range(3):
        s.ln(70 + k * 14, 120 + k * 26, 250 + k * 14, 160 + k * 26, BR, 1.2)
    s.t(180, 214, "北风杀物", 9, BR)
    # 雷早早被收：雷符在云下被叉
    s.pg("M 320 128 Q 344 108 368 128 Q 392 148 416 128", BR, sw=1.3)
    s.ln(368, 140, 368, 204, LG, 1.0, "4 4")
    s.xmark(368, 222, 7, OCH)
    s.t(368, 246, "收雷先行（早）", 9, OCH)
    # 草木蚤死：一株倒伏
    for k in range(3):
        s.ln(560, 330, 520 + k * 16, 240 - k * 6, BR, 1.2)
    s.t(540, 356, "草木蚤死", 9, BR)
    s.t(150, 356, "风灾数起", 9, BR)
    s.t(380, 384, "三报皆有一「早」字：不是做错，是做过了头", 9, LG)
    s.save("lj679a-feng-zai-shu-qi")


def f680a():
    s = S()
    s.t(380, 62, "季秋之月，日在房", 12, INK)
    s.ring(120, 180, 26, OCH)
    s.t(120, 234, "日", 9, OCH)
    for (x, y, name, tag) in [(430, 138, "房", "日所在"), (560, 216, "虚", "昏中"), (660, 138, "柳", "旦中")]:
        s.ring(x, y, 7, INK, 1.0)
        s.dot(x, y, 2.2, INK)
        s.t(x, y + 34, name, 10, INK)
        s.t(x, y + 52, tag, 9, LG)
    s.arr(158, 172, 412, 148, BR, 1.0)
    s.t(380, 356, "日月会于大火，斗建戌", 9, BR)
    s.t(380, 384, "第三次同一句：格式的重复，本身就是礼", 9, LG)
    s.save("lj680a-ri-zai-fang")


def f681a():
    s = S()
    s.t(380, 62, "律中无射", 12, INK)
    s.rc(300, 120, 56, 210, BR, sw=1.3)
    s.ln(300, 148, 356, 148, LINE, 1.0)
    s.ln(300, 176, 356, 176, LINE, 1.0)
    s.ln(300, 204, 356, 204, LINE, 1.0)
    s.t(328, 112, "管", 9, BR)
    s.t(378, 160, "四寸", 10, INK, "start")
    s.t(378, 184, "六千五百六十一分", 9, BR, "start")
    s.t(378, 206, "之六千五百二十四", 9, BR, "start")
    s.t(240, 300, "夹锺下生", 9, LG)
    s.arr(268, 296, 296, 240, BR, 1.0)
    s.t(560, 300, "宣布令德，示民轨仪", 9, OCH)
    s.t(380, 356, "物已终（厌），而气不尽（无射）", 9, BR)
    s.t(380, 384, "法简而数繁：三分一次，单位亦三分", 9, LG)
    s.save("lj681a-wu-yi-zhi-lv")


def f682a():
    s = S()
    s.t(380, 62, "鸿雁来宾，爵入大水为蛤", 12, INK)
    # 雁：三笔 V，一群在上面（来），一群落地（宾）
    for k in range(3):
        x = 180 + k * 40
        s.ln(x, 150, x + 14, 138, BR, 1.3)
        s.ln(x + 14, 138, x + 28, 150, BR, 1.3)
    s.t(260, 126, "来：过境", 9, BR)
    for k in range(3):
        x = 180 + k * 40
        s.ln(x, 320, x + 14, 308, BR, 1.3)
        s.ln(x + 14, 308, x + 28, 320, BR, 1.3)
    s.t(260, 348, "宾：客止未去", 9, OCH)
    s.ln(90, 320, 360, 320, LINE, 0.9)
    # 雀入海为蛤
    s.pg("M 470 250 Q 500 236 530 250", LG, sw=1.0)
    s.t(500, 238, "雀", 9, LG)
    s.arr(500, 262, 500, 290, BR, 1.0)
    s.pg("M 468 306 Q 500 288 532 306 L 532 322 L 468 322 Z", OCH, sw=1.1)
    s.t(500, 348, "蛤（大水，海也）", 9, BR)
    s.t(620, 300, "豺祭兽戮禽", 10, INK)
    s.t(620, 322, "初得祭，后得不祭", 9, BR)
    s.t(380, 384, "同一个动作，第二个月换了名：关系变了，名就变", 9, LG)
    s.save("lj682a-yan-lai-bin")


def f683a():
    s = S()
    s.t(380, 62, "天子居总章右个", 12, INK)
    s.pg("M 160 320 L 160 180 L 600 180 L 600 320", BR, sw=1.3)
    for x in (306, 454):
        s.ln(x, 320, x, 180, BR, 1.0)
    s.rc(160, 180, 146, 140, BR, "#EFEAE0", 1.1)
    s.rc(306, 180, 148, 140, BR, sw=1.1)
    s.rc(454, 180, 146, 140, OCH, sw=1.4)
    s.t(233, 168, "南偏 · 左个", 9, BR)
    s.t(380, 168, "当大室", 9, BR)
    s.t(527, 168, "北偏 · 右个", 9, OCH)
    s.body(527, 200, 318)
    s.arr(380, 348, 300, 348, LG, 1.0)
    s.arr(380, 348, 470, 348, LG, 1.0)
    s.t(380, 372, "孟在南　仲在中　季在北", 9, BR)
    s.t(380, 384, "", 9, LG)
    s.save("lj683a-you-ge")


def f684a():
    s = S()
    s.t(380, 62, "命百官贵贱无不务内", 12, INK)
    # 库：一箱，门开着被叉
    s.pg("M 130 320 L 130 220 L 330 220 L 330 320", BR, sw=1.3)
    s.rc(150, 250, 70, 70, BR, sw=1.0)
    s.rc(250, 250, 70, 70, BR, sw=1.0)
    s.t(185, 296, "廪", 9, LG)
    s.t(285, 296, "瓮", 9, LG)
    s.t(230, 206, "贵与贱", 9, BR)
    # 向内的箭头：物入
    s.arr(400, 250, 350, 250, BR, 1.1)
    s.t(420, 246, "务内", 10, OCH, "start")
    s.t(420, 272, "收敛入之", 9, BR, "start")
    # 宣出：向外散点被叉
    for k in range(4):
        s.dot(560 + k * 24, 200 + (k % 2) * 22, 3, LG)
    s.ln(540, 240, 640, 200, LINE, 0.9, "4 4")
    s.xmark(620, 244, 9, OCH)
    s.t(600, 292, "无有宣出", 9, OCH)
    s.t(380, 356, "会犹聚也，又犹趣也：物聚，心亦趣", 9, BR)
    s.t(380, 384, "藏的反面不是少，是露", 9, LG)
    s.save("lj684a-wu-you-xuan-chu")


def f685a():
    s = S()
    s.t(380, 62, "农事备收，藏帝藉之收于神仓", 12, INK)
    # 囷仓
    s.pg("M 150 320 L 150 230 Q 215 186 280 230 L 280 320", BR, sw=1.3)
    s.ln(150, 262, 280, 262, LINE, 1.0)
    s.t(215, 356, "神仓", 9, OCH)
    s.arr(330, 250, 290, 250, BR, 1.1)
    s.t(340, 246, "五穀之要", 9, BR, "start")
    # 天子扶耒
    s.body(500, 200, 328)
    s.ln(500, 232, 540, 300, BR, 1.3)
    s.ln(532, 306, 552, 294, BR, 1.0)
    s.t(500, 356, "冕而朱纮，躬秉耒", 9, BR)
    # 簿
    s.rc(600, 230, 50, 64, BR, sw=1.0)
    s.ln(608, 248, 642, 248, LINE, 0.9)
    s.ln(608, 262, 642, 262, LINE, 0.9)
    s.ln(608, 276, 642, 276, LINE, 0.9)
    s.t(625, 314, "租税之簿", 9, BR)
    s.t(380, 384, "备犹尽也：不是预备，是收尽；收尽即记账", 9, LG)
    s.save("lj685a-shen-cang")


def f686a():
    s = S()
    s.t(380, 62, "霜始降，则百工休", 12, INK)
    # 霜：六角星几点
    import math
    for (x, y) in [(120, 132), (180, 112), (240, 134)]:
        for a in (0, 60, 120):
            rad = math.radians(a)
            s.ln(x - 9 * math.cos(rad), y - 9 * math.sin(rad), x + 9 * math.cos(rad), y + 9 * math.sin(rad), LG, 1.0)
    s.t(180, 96, "霜始降", 9, BR)
    # 工匠：身体 + 举锤落下
    s.body(360, 200, 328, arm_l=(-22, 26), arm_r=(26, 10))
    s.ln(386, 212, 400, 250, BR, 1.2)
    s.rc(392, 250, 24, 16, BR, "#EFEAE0")
    s.t(360, 356, "百工休", 9, OCH)
    # 胶漆桶
    s.pg("M 470 300 L 470 262 L 520 262 L 520 300 Z", BR, sw=1.1)
    s.t(495, 320, "胶漆", 9, BR)
    s.xmark(495, 278, 6, OCH)
    s.t(495, 348, "寒则 不坚好", 9, BR)
    s.t(640, 240, "民力不堪", 10, INK)
    s.t(640, 262, "其皆入室", 9, BR)
    s.t(640, 314, "寒气总至", 9, BR)
    s.t(380, 384, "停工的理由是物性，不是人心", 9, LG)
    s.save("lj686a-bai-gong-xiu")


def f687a():
    s = S()
    s.t(380, 62, "上丁，命乐正入学习吹", 12, INK)
    # 三位吹者
    for k in range(3):
        x = 220 + k * 90
        s.body(x, 200, 328)
        s.ln(x + 14, 232, x + 60, 224, BR, 1.2)
        s.dot(x + 62, 224, 2.4, BR)
    s.t(220, 356, "乐正率而习之", 9, BR)
    # 丁日牌
    s.rc(600, 140, 56, 56, OCH, sw=1.2)
    s.t(628, 176, "丁", 13, OCH)
    s.t(628, 216, "取丁壮成就之义", 9, BR)
    # 舞与吹的分季
    s.t(120, 240, "春夏重舞", 9, LG)
    s.t(120, 264, "秋冬重吹", 9, OCH)
    s.t(380, 384, "习吹为将飨帝：备不在临事", 9, LG)
    s.save("lj687a-shang-ding-xi-chui")


def f688a():
    s = S()
    s.t(380, 62, "大飨帝，尝牺牲告备", 12, INK)
    names = ["苍", "赤", "黄", "白", "黑"]
    for i in range(5):
        x = 96 + i * 84
        s.rc(x, 108, 64, 56, BR, sw=1.0)
        s.t(x + 32, 142, names[i] + "帝", 10, INK)
    s.t(380, 96, "遍祭五帝，故曰大飨", 9, BR)
    # 坛与天子
    s.pg("M 300 320 L 300 288 L 460 288 L 460 320 Z", BR, "#EFEAE0", 1.2)
    s.t(380, 310, "帝", 10, OCH)
    s.body(380, 200, 286, arm_l=(-20, 30), arm_r=(20, 30))
    s.t(380, 356, "天子亲尝帝", 9, OCH)
    # 有司于侧
    s.body(560, 230, 328)
    s.t(560, 356, "有司祭群神", 9, BR)
    s.t(380, 384, "不问卜：五帝皆飨，莫适卜可从", 9, LG)
    s.save("lj688a-da-xiang-di")


for fn in (f679a, f680a, f681a, f682a, f683a, f684a, f685a, f686a, f687a, f688a):
    fn()
print("story done 10")
