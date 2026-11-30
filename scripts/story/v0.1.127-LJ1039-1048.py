# -*- coding: utf-8 -*-
"""v0.1.127 批（LJ1039-LJ1048）图一·故事图"""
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

    def body(self, x, top=170, foot=320, arm_l=(-18, 20), arm_r=(20, 16)):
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












def f1039a():
    s = S()
    s.t(380, 56, "政者，君之所以藏身", 12, INK)
    s.t(380, 84, "人不见君，只见其政", 9, BR)
    s.rc(300, 118, 160, 44, BR, sw=1.1)
    s.t(380, 146, "政", 12, BR)
    s.t(300, 186, "君在其中", 8, LG)
    s.ln(140, 214, 620, 214, LINE, 0.9)
    s.t(380, 242, "政美则藏，政败则露", 9, BR)
    s.t(380, 274, "日月有光无体，人见其明", 9, LG)
    s.t(380, 306, "真正的在场，是不必露面而在", 9, BR)
    s.t(380, 348, "要藏得住，先要接得住源", 9, LG)
    s.t(380, 374, "讲道理，先讲代价", 9, LG)
    s.save("lj1039a-cang-shen")


def f1040a():
    s = S()
    s.t(380, 56, "政必本于天", 12, INK)
    s.t(380, 84, "殽者，效也：不是照抄，是取则", 9, BR)
    s.rc(190, 126, 150, 46, INK, sw=1.0)
    s.t(265, 152, "天", 11)
    s.t(265, 172, "远·本", 8, LG)
    s.arr(340, 149, 380, 149, BR, 1.0)
    s.rc(388, 126, 150, 46, BR, sw=1.1)
    s.t(463, 152, "命", 11, BR)
    s.t(463, 172, "教令", 8, BR)
    s.t(380, 208, "效星辰 → 婚媾姻亚", 9, LG)
    s.t(380, 238, "效阴阳 → 刑狱赏罚", 9, LG)
    s.ln(140, 268, 620, 268, LINE, 0.9)
    s.t(380, 292, "合法性先向更高的东西负责", 9, BR)
    s.t(380, 324, "最玄的话，落在最实的事上", 9, OCH)
    s.t(380, 356, "本与效，是两种关系", 9, LG)
    s.save("lj1040a-ben-yu-tian")


def f1041a():
    s = S()
    s.t(380, 56, "命降于社，谓之殽地", 12, INK)
    s.t(380, 84, "一神一形，同名二义", 9, BR)
    s.rc(190, 128, 150, 56, BR, sw=1.1)
    s.t(265, 154, "社", 11, BR)
    s.t(265, 174, "神", 8, BR)
    s.rc(410, 128, 150, 56, INK, sw=1.0)
    s.t(485, 154, "地", 11)
    s.t(485, 174, "形", 8, LG)
    s.t(380, 208, "五土之物，各不相同", 9, LG)
    s.ln(140, 236, 620, 236, LINE, 0.9)
    s.t(380, 264, "法地者，不能以一法齐五方", 9, BR)
    s.t(380, 296, "统一原则，不统一做法", 9, OCH)
    s.t(380, 330, "中转的环节，最易被当作源头", 9, BR)
    s.t(380, 362, "省略处，正是用功处", 9, LG)
    s.save("lj1041a-jiang-yu-she")


def f1042a():
    s = S()
    s.t(380, 56, "降于祖庙，谓之仁义", 12, INK)
    s.t(380, 84, "一条家族线，往上一段、往下一段", 9, BR)
    s.t(380, 118, "祖", 12, INK)
    s.rc(330, 128, 100, 34, LINE, sw=0.8)
    s.t(380, 150, "义·重", 8, BR)
    s.t(380, 190, "祢", 12, INK)
    s.rc(330, 200, 100, 34, LINE, sw=0.8)
    s.t(380, 222, "仁·轻", 8, BR)
    s.t(150, 120, "上：远者轻", 8, LG, anchor="start")
    s.t(150, 214, "下：高者重", 8, LG, anchor="start")
    s.t(380, 254, "父亲仁，祖尊义", 9, LG)
    s.t(380, 284, "德目从关系里量出来", 9, BR)
    s.t(380, 316, "没有分寸的爱，最后失礼", 9, OCH)
    s.t(380, 348, "最抽象的字，根子在最近的脸", 9, BR)
    s.t(380, 374, "讲秩序的次序，本身就是秩序", 9, LG)
    s.save("lj1042a-jiang-yu-zu-miao")


def f1043a():
    s = S()
    s.t(380, 56, "降于山川，谓之兴作", 12, INK)
    s.t(380, 84, "山川不是风景，是材料库", 9, BR)
    s.rc(200, 126, 160, 50, INK, sw=1.0)
    s.t(280, 150, "山川", 11)
    s.t(280, 170, "草木禽兽", 8, LG)
    s.arr(372, 150, 402, 150, BR, 1.0)
    s.rc(412, 126, 160, 50, BR, sw=1.1)
    s.t(492, 150, "器物", 11, BR)
    s.t(492, 170, "共国事", 8, BR)
    s.t(380, 200, "先识其材，后成其器", 9, BR)
    s.ln(140, 228, 620, 228, LINE, 0.9)
    s.t(380, 256, "资源的正当性，在于为谁所用", 9, BR)
    s.t(380, 288, "伦理先于器物", 9, OCH)
    s.t(380, 320, "最高的技艺，是顺着材料走", 9, LG)
    s.t(380, 356, "逆着材料做的东西，好看不久", 9, LG)
    s.save("lj1043a-jiang-yu-shan-chuan")


def f1044a():
    s = S()
    s.t(380, 56, "降于五祀，谓之制度", 12, INK)
    s.t(380, 84, "五个家常的位置，定下怎么住", 9, BR)
    for i, nm in enumerate(("中霤", "门", "户", "灶", "行")):
        x = 180 + i * 100
        s.rc(x - 42, 126, 84, 40, INK, sw=0.9)
        s.t(x, 152, nm, 9)
    s.arr(380, 176, 380, 200, BR, 1.0)
    s.rc(300, 204, 160, 40, BR, sw=1.1)
    s.t(380, 230, "宫室制度", 9, BR)
    s.t(380, 262, "制度有起点：始为宫室", 9, LG)
    s.t(380, 290, "尺寸也有神学根据", 9, LG)
    s.t(380, 316, "先有家室的秩序，才有国的秩序", 9, BR)
    s.t(380, 350, "讲不到门坎的道理，是没讲完的", 9, BR)
    s.save("lj1044a-jiang-yu-wu-si")


def f1045a():
    s = S()
    s.t(380, 56, "此圣人所以藏身之固也", 12, INK)
    s.t(380, 84, "安是一时，固是长久", 9, BR)
    for i, nm in enumerate(("天", "地", "祖", "山川", "五祀")):
        x = 180 + i * 100
        s.dot(x, 130, 9, LINE)
        s.t(x, 160, nm, 8, LG)
    s.t(380, 190, "所来既重，故得藏身安固", 9, LG)
    s.ln(140, 218, 620, 218, LINE, 0.9)
    s.rc(250, 232, 260, 44, BR, sw=1.1)
    s.t(380, 260, "政之行如此", 9, BR)
    s.t(380, 300, "何用城郭沟池之为", 11, OCH)
    s.t(380, 350, "最用力的防守，说明最没有底气", 9, BR)
    s.t(380, 374, "牢固来自根系，不来自外壳", 9, LG)
    s.save("lj1045a-cang-shen-zhi-gu")


def f1046a():
    s = S()
    s.t(380, 56, "参于天地，并于鬼神", 12, INK)
    s.t(380, 84, "治政的姿势：把自己摆进更大的秩序", 9, BR)
    s.rc(190, 126, 170, 50, INK, sw=1.0)
    s.t(275, 156, "天地·大", 10)
    s.rc(400, 126, 170, 50, INK, sw=1.0)
    s.t(485, 156, "鬼神·小", 10)
    s.arr(285, 182, 330, 214, BR, 1.0)
    s.arr(475, 182, 430, 214, BR, 1.0)
    s.rc(300, 218, 160, 40, BR, sw=1.1)
    s.t(380, 244, "以治政也", 11, BR)
    s.t(380, 288, "参是配，不是并肩；并是比，不是等同", 9, LG)
    s.t(380, 322, "效法一个东西，不等于成为它", 9, BR)
    s.t(380, 350, "所有的高处，都要有一条下来的路", 9, BR)
    s.save("lj1046a-can-tian-di")


def f1047a():
    s = S()
    s.t(380, 56, "处其所存，礼之序也", 12, INK)
    s.t(380, 84, "先看清楚，再摆出来", 9, BR)
    for i, nm in enumerate(("天·历数", "地·物产", "庙·伦理")):
        x = 210 + i * 170
        s.rc(x - 64, 126, 128, 46, INK, sw=0.9)
        s.t(x, 154, nm, 8)
    s.arr(380, 180, 380, 204, BR, 1.0)
    s.rc(300, 208, 160, 40, BR, sw=1.1)
    s.t(380, 234, "处·各得其位", 9, BR)
    s.t(380, 274, "「存」训察：不是存在", 9, LG)
    s.t(380, 306, "乱了先后，比乱了高低更难补", 9, BR)
    s.t(380, 348, "好的秩序，让本来的东西各归其处", 9, BR)
    s.t(380, 374, "所有关于民的话，前面都有一句礼的话", 9, LG)
    s.save("lj1047a-chu-qi-suo-cun")


def f1048a():
    s = S()
    s.t(380, 56, "玩其所乐，民之治也", 12, INK)
    s.t(380, 84, "「玩」不是玩物，是细细体味", 9, BR)
    s.rc(200, 126, 160, 50, INK, sw=1.0)
    s.t(280, 156, "民之所乐", 10)
    s.rc(400, 126, 160, 50, BR, sw=1.1)
    s.t(480, 156, "乐其事居", 10, BR)
    s.t(380, 204, "一件好用的器物，一间合宜的房子", 9, LG)
    s.ln(140, 232, 620, 232, LINE, 0.9)
    s.t(380, 260, "治的注：乐其事居", 9, BR)
    s.t(380, 292, "衡量治理，最后看人的表情", 9, BR)
    s.t(380, 324, "只有规矩则苦，只有欢乐则散", 9, OCH)
    s.t(380, 350, "真正的治理，长在被治者的日子里", 9, LG)
    s.save("lj1048a-wan-qi-suo-le")


for fn in (f1039a, f1040a, f1041a, f1042a, f1043a, f1044a, f1045a, f1046a, f1047a, f1048a):
    fn()
print("story done")
