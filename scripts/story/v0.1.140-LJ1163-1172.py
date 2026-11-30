# -*- coding: utf-8 -*-
"""v0.1.140 批（LJ1163-LJ1172）图一·故事图"""
import os, sys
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




def f1163a():
    s = S()
    s.t(380, 56, "天子大蜡八", 15, INK)
    s.t(380, 84, "一年到头，把散在各处的恩收拢来还", 10, LG)
    names = ["先啬", "司啬", "农", "邮表畷", "猫虎", "坊", "水庸", "昆虫"]
    for i, n in enumerate(names):
        r, c = divmod(i, 4)
        x = 150 + c * 150
        y = 150 + r * 90
        s.rc(x - 55, y, 110, 58, OCH if i == 0 else INK, "none", 1.1)
        s.t(x, y + 26, n, 10, OCH if i == 0 else INK)
        s.t(x, y + 46, "主" if i == 0 else ("从" if i == 1 else "八神之一"), 8, LG)
    s.t(380, 306, "八神皆「有益於人」：日月象物去人远，不入数", 9, BR)
    s.save("lj1163a-ba-shen")


def f1164a():
    s = S()
    s.t(380, 56, "飨农及邮表畷、禽兽", 15, INK)
    s.t(380, 84, "仁是不忘恩，义是有功必报", 10, LG)
    s.rc(230, 196, 300, 96, INK, "none", 1.1)
    for i in range(5):
        s.ln(262 + i * 56, 204, 262 + i * 56, 284, LG, 0.8, "6 4")
    s.t(380, 190, "田", 10, INK)
    s.ring(140, 224, 9, INK, 1.0)
    s.t(140, 206, "猫", 9, INK)
    s.t(140, 250, "食田鼠", 8, LG)
    s.ring(140, 292, 9, BR, 1.0)
    s.t(140, 274, "虎", 9, BR)
    s.t(140, 314, "食田豕", 8, LG)
    s.arr(160, 224, 220, 232, BR, 0.9)
    s.arr(160, 292, 220, 274, BR, 0.9)
    s.t(380, 310, "坊（蓄水亦障水）　水庸（受水亦泄水）", 9, LG)
    s.t(380, 326, "", 9, BR)
    s.save("lj1164a-ying-mao")


def f1165a():
    s = S()
    s.t(380, 56, "土反其宅，水归其壑", 15, INK)
    s.t(380, 84, "三句归，一句止——礼的秩序有两种做法", 10, LG)
    rows = [("土反其宅", "不崩"), ("水归其壑", "不溢"), ("昆虫毋作", "不为灾"), ("草木归其泽", "不害嘉谷")]
    for i, (a, b) in enumerate(rows):
        y = 152 + i * 44
        s.t(150, y, a, 11, OCH if i == 2 else INK, 'start')
        s.arr(330, y - 4, 470, y - 4, BR, 0.8)
        s.t(560, y, b, 9, LG)
    s.t(380, 316, "有知者不假辞，无知者特有辞——辞是给听不懂的用的", 9, BR)
    s.save("lj1165a-zhu-ci")


def f1166a():
    s = S()
    s.t(380, 56, "皮弁素服，葛带榛杖", 15, INK)
    s.t(380, 84, "给将终的万物办一场丧", 10, LG)
    s.rc(200, 160, 90, 120, INK, "none", 1.1)
    s.t(245, 224, "素服", 10, INK)
    s.ln(196, 236, 294, 236, BR, 1.2)
    s.t(245, 258, "葛带", 8, BR)
    s.ln(320, 150, 336, 292, LG, 1.2)
    s.t(352, 226, "榛杖", 8, LG)
    s.rc(470, 176, 90, 88, BR, "none", 1.1)
    s.t(515, 214, "黄衣黄冠", 9, BR)
    s.t(515, 240, "息田夫", 8, BR)
    s.arr(376, 220, 462, 220, BR, 0.9)
    s.t(418, 210, "既蜡而腊", 8, BR)
    s.t(380, 316, "素服送终，葛带榛杖为丧杀——仁至义尽，也在送别上", 9, BR)
    s.save("lj1166a-su-fu")


def f1167a():
    s = S()
    s.t(380, 56, "野夫黄冠，草服也", 15, INK)
    s.t(380, 84, "让他穿回自己的本相", 10, LG)
    s.pg("M 312,196 L 324,154 L 356,154 L 368,196 Z", INK, "none", 1.1)
    s.ln(300, 196, 380, 196, INK, 1.2)
    s.t(340, 218, "黄冠（草）", 9, LG)
    for i, x in enumerate((180, 216, 452, 488)):
        s.ln(x, 282, x - 8, 250, LG, 1.0)
        s.ln(x, 282, x + 2, 252, LG, 1.0)
    s.ln(150, 292, 610, 292, BR, 1.1)
    s.t(340, 244, "季秋草木黄落", 9, BR)
    s.t(380, 316, "同一个色名，来路不同，义就不同：此黄出于草", 9, LG)
    s.save("lj1167a-huang-guan")


def f1168a():
    s = S()
    s.t(380, 56, "大罗氏：致鹿与女", 15, INK)
    s.t(380, 84, "不是礼物，是教材", 10, LG)
    s.rc(130, 170, 110, 56, INK, "none", 1.1)
    s.t(185, 196, "鹿", 11, INK)
    s.t(185, 218, "田猎所得", 8, LG)
    s.rc(130, 250, 110, 56, BR, "none", 1.1)
    s.t(185, 276, "女", 11, BR)
    s.t(185, 298, "亡国之女", 8, BR)
    s.arr(256, 240, 400, 240, BR, 1.0)
    s.rc(420, 200, 200, 80, OCH, "none", 1.2)
    s.t(520, 232, "好田、好女者", 10, OCH)
    s.t(520, 258, "亡其国", 10, OCH)
    s.t(380, 316, "蜡本欢庆，末尾却接一句亡国", 9, LG)
    s.save("lj1168a-luo-shi")


def f1169a():
    s = S()
    s.t(380, 56, "八蜡以记四方", 15, INK)
    s.t(380, 84, "一场祭的有无，就是一份年报", 10, LG)
    s.rc(110, 150, 230, 120, INK, "none", 1.1)
    s.t(225, 178, "年不顺成", 10, INK)
    s.t(225, 206, "八蜡不通", 10, BR)
    s.t(225, 234, "以谨民财", 9, LG)
    s.rc(420, 150, 230, 120, BR, "none", 1.1)
    s.t(535, 178, "顺成之方", 10, BR)
    s.t(535, 206, "其蜡乃通", 10, BR)
    s.t(535, 234, "以移民（羡）", 9, LG)
    s.ln(110, 300, 650, 300, BR, 1.0)
    s.t(380, 288, "既蜡而收，民息已；君子不兴农功", 9, LG)
    s.t(380, 322, "礼知道自己不是第一位的", 9, BR)
    s.save("lj1169a-tong-bu-tong")


def f1170a():
    s = S()
    s.t(380, 56, "可陈，而不可好", 15, INK)
    s.t(380, 84, "一杯一席都可用，一样也不能私用", 10, LG)
    rows = [("酒醴之美", "尚玄酒明水"), ("黼黻之美", "尚疏布"), ("莞簟之安", "尚蒲越藁鞂"), ("丹漆雕几", "乘素车")]
    for i, (a, b) in enumerate(rows):
        y = 150 + i * 40
        s.t(180, y, a, 10, LG, 'start')
        s.arr(330, y - 4, 420, y - 4, BR, 0.8)
        s.t(440, y, b, 10, INK, 'start')
    s.t(380, 306, "贵其质而已矣", 11, OCH)
    s.save("lj1170a-zhi-shang")


def f1171a():
    s = S()
    s.t(380, 56, "三加弥尊，喻其志", 15, INK)
    s.t(380, 84, "冠一次比一次高，志一次比一次大", 10, LG)
    for i, (lab, note) in enumerate((("缁布", "尚质重古"), ("皮弁", "行三王之德"), ("爵弁", "敬事神明"))):
        x = 190 + i * 150
        h = 44 + i * 16
        s.rc(x - 45, 280 - h, 90, h, OCH if i == 2 else INK, "none", 1.1)
        s.t(x, 250, lab, 10, OCH if i == 2 else INK)
        s.t(x, 268, note, 8, LG)
    s.ln(140, 280, 620, 280, BR, 1.0)
    s.t(380, 118, "初加 → 再加 → 三加", 9, BR)
    s.t(380, 316, "天下无生而贵者：天子元子，也只是士", 9, LG)
    s.save("lj1171a-san-jia")


def f1172a():
    s = S()
    s.t(380, 56, "天地合，而后万物兴", 15, INK)
    s.t(380, 84, "最深的一层反差：最重的事，最不喧腾", 10, LG)
    s.ring(300, 184, 58, INK, 1.1)
    s.ring(470, 184, 58, BR, 1.1)
    s.t(300, 188, "天", 11, INK)
    s.t(470, 188, "地", 11, BR)
    s.rc(320, 258, 140, 44, OCH, "none", 1.1)
    s.t(390, 284, "昏礼：万世之始", 9, OCH)
    s.ln(300, 242, 380, 258, LG, 0.8)
    s.ln(470, 242, 460, 258, LG, 0.8)
    s.t(380, 318, "不用乐（幽阴）　不贺（有序）", 9, BR)
    s.save("lj1172a-tong-xing")


for fn in (f1163a, f1164a, f1165a, f1166a, f1167a,
           f1168a, f1169a, f1170a, f1171a, f1172a):
    fn()
print("done 10 story 140")
