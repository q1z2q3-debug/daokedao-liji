# -*- coding: utf-8 -*-
"""v0.1.118 批（LJ949-LJ958）图一·故事图"""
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
        self.ln(x - r, y + r, x + r, y - r, c, 1.2)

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


def f949a():
    s = S()
    s.t(380, 56, "适馔省醴，养老之珍具", 12, INK)
    s.t(380, 84, "席已设，食已备，仍要亲看", 9, BR)
    s.ln(120, 268, 400, 268, INK, 1.6)
    s.ln(140, 268, 140, 300, INK, 1.0)
    s.ln(380, 268, 380, 300, INK, 1.0)
    s.pg("M180 268 L180 226 Q180 214 196 214 L214 214 Q230 214 230 226 L230 268", BR, sw=1.2)
    s.t(205, 246, "醴", 10, BR)
    for i in range(2):
        s.pg(f"M290 {268} L290 {242} Q290 232 302 232 L312 232 Q322 232 322 242 L322 268", LINE, sw=1.0)
    s.t(340, 250, "珍具", 9, LG)
    s.body(470, 150, 300)
    s.t(470, 132, "天子", 9, BR)
    s.arr(430, 190, 350, 240, BR, 1.0)
    s.t(395, 226, "亲省", 9, BR)
    s.t(380, 348, "省的不是味道，是器与酒备不备", 9, BR)
    s.t(380, 374, "亲手验过的，才配亲手献上", 9, LG)
    s.save("lj949a-shi-zhuan-sheng-li")


def f950a():
    s = S()
    s.t(380, 56, "遂发咏焉", 12, INK)
    s.t(380, 84, "以乐纳之：先发声，再请人", 9, BR)
    s.rc(440, 130, 150, 190, LINE, sw=1.0)
    s.ln(590, 130, 590, 320, LINE, 1.0)
    s.t(530, 154, "学宫", 9, LG)
    for i in range(3):
        s.pg(f"M300 {170 + i * 22} Q330 {160 + i * 22} 360 {170 + i * 22}", OCH, sw=1.0)
        s.pg(f"M300 {180 + i * 22} Q330 {190 + i * 22} 360 {180 + i * 22}", OCH, sw=1.0)
    s.t(330, 262, "歌咏先起", 9, BR)
    s.body(420, 180, 300)
    s.t(420, 148, "三老", 9, BR)
    s.arr(430, 210, 470, 210, BR, 1.0)
    s.t(474, 216, "随乐入", 8, BR)
    s.t(380, 348, "客人未入门，乐已在门里等着", 9, BR)
    s.t(380, 374, "最好的引领，被引领的人不觉得被牵引", 9, LG)
    s.save("lj950a-fa-yong")


def f951a():
    s = S()
    s.t(380, 56, "退修之，以孝养也", 12, INK)
    s.t(380, 84, "尊者退一步，礼才进一层", 9, BR)
    s.rc(120, 130, 200, 60, LINE, sw=1.0)
    s.t(220, 166, "上位", 9, LG)
    s.rc(120, 230, 200, 60, BR, sw=1.1)
    s.t(220, 266, "退就酌位", 9, BR)
    s.arr(220, 196, 220, 226, BR, 1.1)
    s.t(258, 214, "退", 9, BR, 'start')
    s.pg("M400 250 L400 208 Q400 196 412 196 L424 196 Q436 196 436 208 L436 250", OCH, sw=1.2)
    s.t(418, 226, "醴", 10, OCH)
    s.body(540, 150, 300)
    s.t(540, 132, "三老五更", 9, BR)
    s.arr(440, 200, 500, 200, BR, 1.0)
    s.t(470, 186, "献", 9, BR)
    s.t(380, 348, "献的是 949 亲验过的那一壶醴", 9, BR)
    s.t(380, 374, "心换算成动作，才可验收", 9, LG)
    s.save("lj951a-tui-xiu-zhi")


def f952a():
    s = S()
    s.t(380, 56, "反，登歌《清庙》", 12, INK)
    s.t(380, 84, "工登堂，老就席", 9, BR)
    s.ln(80, 220, 680, 220, BR, 1.4)
    s.t(100, 208, "堂", 9, LG, 'start')
    s.t(100, 244, "阶下", 9, LG, 'start')
    s.body(300, 140, 218)
    s.t(300, 122, "工·歌者", 9, BR)
    for i in range(3):
        s.ring(330 + i * 26, 160, 4, OCH, 0.9)
    s.t(490, 196, "《清庙》", 11, OCH)
    s.rc(430, 250, 130, 60, INK, sw=1.0)
    s.t(495, 286, "三老·坐", 9, INK)
    s.arr(380, 190, 430, 250, LINE, 0.9)
    s.t(380, 348, "歌者在堂上，听者坐着不必起身", 9, BR)
    s.t(380, 374, "体谅，是把不方便留给自己这一边", 9, LG)
    s.save("lj952a-deng-ge-qing-miao")


def f953a():
    s = S()
    s.t(380, 56, "既歌而语，以成之也", 12, INK)
    s.t(380, 84, "歌给感觉，语给道理", 9, BR)
    s.body(170, 160, 300)
    s.t(170, 142, "三老", 9, BR)
    s.body(590, 160, 300)
    s.t(590, 142, "群老", 9, BR)
    s.rc(290, 210, 180, 60, LINE, sw=1.0)
    s.t(380, 236, "旅酬举杯", 9, LG)
    s.t(380, 258, "趁此时说话", 9, LG)
    s.arr(240, 220, 286, 230, LINE, 0.9)
    s.arr(520, 220, 474, 230, LINE, 0.9)
    s.t(380, 306, "父子·君臣·长幼", 10, OCH)
    s.t(380, 348, "话长在旅酬的节上，才说得进去", 9, BR)
    s.t(380, 374, "把关系说清，一场礼才算成", 9, LG)
    s.save("lj953a-ji-ge-er-yu")


def f954a():
    s = S()
    s.t(380, 56, "下管《象》，舞《大武》", 12, INK)
    s.t(380, 84, "管在堂下，舞在庭中", 9, BR)
    s.ln(90, 200, 690, 200, BR, 1.3)
    s.t(100, 186, "堂", 9, LG, 'start')
    s.ln(90, 250, 690, 250, LINE, 1.0)
    s.t(100, 268, "庭", 9, LG, 'start')
    for i in range(4):
        s.pg(f"M300 {222 - i * 6} L340 {222 - i * 6} L340 {214 - i * 6} L300 {214 - i * 6} Z", INK, sw=0.9)
    s.t(320, 240, "管", 9, INK)
    for i in range(3):
        s.body(480 + i * 55, 270, 320)
    s.pg("M455 306 Q520 296 640 306", OCH, sw=1.0)
    s.t(560, 292, "前歌后舞", 9, OCH)
    s.t(380, 348, "学士不是在台下看，是在其中做", 9, BR)
    s.t(380, 374, "达有神：天命；兴有德：人之德", 9, LG)
    s.save("lj954a-xia-guan-xiang-wu")


def f955a():
    s = S()
    s.t(380, 56, "正君臣之位，贵贱之等", 12, INK)
    s.t(380, 84, "位置先在乐里排好", 9, BR)
    s.rc(140, 130, 480, 66, BR, sw=1.1)
    s.t(240, 170, "《清庙》·文王·君诗", 10, BR)
    s.t(560, 170, "上", 9, BR)
    s.rc(140, 214, 480, 66, INK, sw=1.0)
    s.t(240, 254, "《象》《大武》·武王·臣诗", 10, INK)
    s.t(560, 254, "下", 9, LG)
    s.arr(700, 196, 700, 240, LINE, 0.9)
    s.t(380, 306, "乐排好了位，人才坐得对", 9, OCH)
    s.t(380, 348, "等差不是隔绝，是让各人知道自己的分", 9, BR)
    s.t(380, 374, "礼成不成，看义有没有走起来", 9, LG)
    s.save("lj955a-zheng-jun-chen-zhi-wei")


def f956a():
    s = S()
    s.t(380, 56, "有司告以乐阕", 12, INK)
    s.t(380, 84, "凡不设限处，须有人喊停", 9, BR)
    s.body(180, 160, 300)
    s.t(180, 130, "有司", 9, BR)
    s.body(560, 160, 300)
    s.t(560, 130, "天子", 9, BR)
    s.arr(240, 200, 500, 200, BR, 1.1)
    s.t(370, 186, "告：乐终", 9, BR)
    for i in range(3):
        s.ring(370 + i * 30, 258, 5, LINE, 0.9)
        s.ln(362 + i * 30, 272, 378 + i * 30, 244, LINE, 0.7)
    s.t(480, 262, "无筭乐", 9, LG)
    s.t(380, 348, "享者沉浸在礼里，把「到没到」交给有司", 9, BR)
    s.t(380, 374, "礼最难的不是开始，是停", 9, LG)
    s.save("lj956a-gao-yi-yue-que")


def f957a():
    s = S()
    s.t(380, 56, "王乃命公、侯、伯、子、男及群吏", 12, INK)
    s.t(380, 84, "「反，养老幼于东序」", 9, BR)
    s.body(150, 140, 300)
    s.t(150, 122, "王", 10, BR)
    s.t(210, 190, "命", 9, BR, 'start')
    for i, lab in enumerate(("公", "侯", "伯", "子", "男")):
        s.rc(300 + i * 62, 160, 46, 60, INK, sw=0.9)
        s.t(323 + i * 62, 196, lab, 9, INK)
    s.rc(300, 250, 300, 46, LINE, sw=0.9)
    s.t(450, 279, "群吏：乡、遂之官", 9, LG)
    s.arr(200, 170, 296, 190, BR, 0.9)
    s.arr(450, 222, 450, 246, BR, 0.8)
    s.t(380, 348, "一句口，礼走遍天下", 9, BR)
    s.t(380, 374, "养老之外添一个幼，人才接得上", 9, LG)
    s.save("lj957a-ming-zhu-hou")


def f958a():
    s = S()
    s.t(380, 56, "终之以仁也", 12, INK)
    s.t(380, 84, "礼是那一天的场面，仁是其余的日子", 9, BR)
    s.ln(110, 240, 650, 240, BR, 2.0)
    s.dot(200, 240, 7, OCH)
    s.t(200, 220, "一场大礼", 9, OCH)
    s.t(200, 264, "一日", 9, LG)
    for i in range(5):
        s.dot(340 + i * 50, 240, 3.2, LINE)
    s.t(500, 264, "常年", 9, LG)
    s.t(650, 220, "推及诸侯州里", 9, BR, 'end')
    s.ring(380, 150, 22, BR, 1.2)
    s.t(380, 122, "仁", 11, BR)
    s.arr(380, 174, 380, 226, BR, 1.0)
    s.t(380, 348, "仁不到别人身上，不算完成", 9, BR)
    s.t(380, 374, "起于一声鼓，收于一个字", 9, LG)
    s.save("lj958a-zhong-zhi-yi-ren")


for fn in (f949a, f950a, f951a, f952a, f953a, f954a, f955a, f956a, f957a, f958a):
    fn()
print("story done")
