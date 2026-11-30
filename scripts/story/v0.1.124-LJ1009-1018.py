# -*- coding: utf-8 -*-
"""v0.1.124 批（LJ1009-LJ1018）图一·故事图"""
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






def f1009a():
    s = S()
    s.t(380, 56, "此礼之大成也", 12, INK)
    s.t(380, 84, "一句总收，给所有细节一个落点", 9, BR)
    names = ("饮食", "腥爓", "酒尊", "祝嘏", "合莫", "大祥")
    for i, nm in enumerate(names):
        x = 140 + i * 96
        s.rc(x - 40, 126, 80, 42, LINE, sw=0.9)
        s.t(x, 152, nm, 8, LG)
    s.ln(100, 196, 660, 196, BR, 1.0)
    s.arr(380, 196, 380, 236, BR, 1.0)
    s.rc(280, 240, 200, 46, BR, sw=1.2)
    s.t(380, 270, "大成", 13, BR)
    s.t(380, 306, "不是到此为止，是整体看得见了", 9, LG)
    s.t(380, 348, "断定句要短，才有分量", 9, BR)
    s.t(380, 374, "篇幅分配，就是注意力的分配", 9, LG)
    s.save("lj1009a-ci-li-zhi-da-cheng")


def f1010a():
    s = S()
    s.t(380, 56, "於呼哀哉", 12, INK)
    s.t(380, 84, "叹的不是周亡，是礼亡", 9, BR)
    s.rc(150, 140, 140, 56, OCH, sw=1.0)
    s.t(220, 174, "幽王", 10, OCH)
    s.rc(330, 140, 140, 56, OCH, sw=1.0)
    s.t(400, 174, "厉王", 10, OCH)
    s.ln(140, 200, 620, 200, LINE, 1.0)
    s.t(380, 226, "周道：政乱 → 礼失", 9, LG)
    s.rc(450, 248, 170, 52, INK, sw=1.0)
    s.t(535, 280, "鲁：尚愈", 10)
    s.t(380, 320, "舍鲁何适：无路可走时的最后一选", 9, LG)
    s.t(380, 348, "归因到人，才有责可问", 9, BR)
    s.t(380, 374, "较好是无奈，不是满意", 9, LG)
    s.save("lj1010a-wu-hu-ai-zai")


def f1011a():
    s = S()
    s.t(380, 56, "鲁之郊禘，非礼也", 12, INK)
    s.t(380, 84, "礼亡，先从「不该做的做了」开始", 9, BR)
    s.rc(160, 130, 170, 60, BR, sw=1.0)
    s.t(245, 158, "郊", 11, BR)
    s.t(245, 178, "祭天·天子", 8, LG)
    s.rc(420, 130, 170, 60, BR, sw=1.0)
    s.t(505, 158, "禘", 11, BR)
    s.t(505, 178, "祭始祖·天子", 8, LG)
    s.t(380, 212, "鲁以诸侯行之：越分", 9, OCH)
    s.ln(140, 248, 620, 248, LINE, 1.0)
    for i, nm in enumerate(("牛口伤", "食其角", "四卜不从")):
        s.t(220 + i * 160, 276, nm, 9, OCH)
    s.t(380, 312, "三灾异为证：礼失则天示警", 9, LG)
    s.t(380, 348, "先问分，后问质", 9, BR)
    s.t(380, 374, "特权是更重的责任", 9, LG)
    s.save("lj1011a-lu-zhi-jiao-di")


def f1012a():
    s = S()
    s.t(380, 56, "杞郊禹，宋郊契", 12, INK)
    s.t(380, 84, "同是郊，一为正：分别不在做，在谁配做", 9, BR)
    s.rc(180, 130, 160, 90, INK, sw=1.0)
    s.t(260, 160, "杞", 12)
    s.t(260, 186, "夏后", 8, LG)
    s.t(260, 208, "郊禹", 9, BR)
    s.rc(420, 130, 160, 90, INK, sw=1.0)
    s.t(500, 160, "宋", 12)
    s.t(500, 186, "殷后", 8, LG)
    s.t(500, 208, "郊契", 9, BR)
    s.t(380, 250, "先祖法度，子孙当守", 9, OCH)
    s.t(380, 284, "鲧、冥德薄，故改配禹、契", 9, LG)
    s.t(380, 348, "有些责任，只是不让它消失", 9, BR)
    s.t(380, 374, "权利是拿来用的，责任是拿来守的", 9, LG)
    s.save("lj1012a-qi-song-zhi-jiao")


def f1013a():
    s = S()
    s.t(380, 56, "天子祭天地，诸侯祭社稷", 12, INK)
    s.t(380, 84, "祭的范围，就是权的范围", 9, BR)
    s.ln(120, 190, 640, 190, BR, 1.2)
    s.t(380, 176, "天子：天地", 10, BR)
    s.t(380, 212, "诸侯：社稷", 10, LG)
    s.rc(200, 230, 150, 50, BR, sw=1.0)
    s.t(275, 260, "社·土", 9, BR)
    s.rc(410, 230, 150, 50, INK, sw=1.0)
    s.t(485, 260, "稷·谷", 9)
    s.t(380, 310, "所祭，即所治之职分", 9, LG)
    s.t(380, 348, "象征不可分享，分享即分裂", 9, BR)
    s.t(380, 374, "没有名分的例外，就是僭越", 9, LG)
    s.save("lj1013a-tian-zi-zhu-hou")


def f1014a():
    s = S()
    s.t(380, 56, "祝嘏莫敢易其常古，是谓大假", 12, INK)
    s.t(380, 84, "善的顶点，正是为了说后面的恶", 9, BR)
    s.rc(160, 130, 180, 60, BR, sw=1.0)
    s.t(250, 158, "祝", 11, BR)
    s.t(250, 178, "人告神", 8, LG)
    s.rc(420, 130, 180, 60, BR, sw=1.0)
    s.t(510, 158, "嘏", 11, BR)
    s.t(510, 178, "神告人", 8, LG)
    s.t(380, 208, "莫敢易：不敢，不是不改", 9, OCH)
    s.rc(280, 232, 200, 52, OCH, sw=1.2)
    s.t(380, 264, "大假 = 大之极", 11, OCH)
    s.t(380, 310, "将言今不然", 9, LG)
    s.t(380, 348, "要让人看见坏，先让他看见最好", 9, BR)
    s.t(380, 374, "能守住不改，比改得漂亮更难", 9, LG)
    s.save("lj1014a-zhu-gu-bu-gan-yi")


def f1015a():
    s = S()
    s.t(380, 56, "祝嘏辞说，藏于宗祝巫史", 12, INK)
    s.t(380, 84, "礼辞一入私家，国就看不见自己的礼", 9, BR)
    for i, nm in enumerate(("宗", "祝", "巫", "史")):
        x = 200 + i * 120
        s.rc(x - 34, 140, 68, 46, INK, sw=0.9)
        s.t(x, 168, nm, 10)
    s.ln(150, 200, 610, 200, LINE, 0.9)
    s.t(380, 224, "只有他们知道", 9, LG)
    s.arr(380, 236, 380, 262, OCH, 1.0)
    s.rc(280, 258, 200, 44, OCH, sw=1.1)
    s.t(380, 286, "君不知有", 10, OCH)
    s.t(380, 318, "君与大夫俱不明", 9, LG)
    s.t(380, 352, "礼成私产，就不再是国的礼", 9, BR)
    s.t(380, 376, "知其然不知其所以然，礼只剩动作", 9, LG)
    s.save("lj1015a-zhu-gu-cang-yu-jia")


def f1016a():
    s = S()
    s.t(380, 56, "醆、斝及尸君，是谓僣君", 12, INK)
    s.t(380, 84, "器的年代，就是用的资格", 9, BR)
    s.rc(160, 140, 140, 70, OCH, sw=1.0)
    s.t(230, 170, "醆", 13, OCH)
    s.t(230, 192, "夏爵", 8, LG)
    s.rc(330, 140, 140, 70, OCH, sw=1.0)
    s.t(400, 170, "斝", 13, OCH)
    s.t(400, 192, "殷爵", 8, LG)
    s.rc(500, 140, 140, 70, INK, sw=1.0)
    s.t(570, 170, "爵", 13)
    s.t(570, 192, "周爵", 8, LG)
    s.t(380, 240, "唯鲁与王者之后得用醆斝", 9, LG)
    s.t(380, 274, "其余诸侯，用王爵而已", 9, LG)
    s.ln(140, 302, 620, 302, LINE, 0.9)
    s.t(380, 330, "僣是逾分，不是叛逆", 9, BR)
    s.t(380, 356, "越要紧处，越见分寸", 9, BR)
    s.t(380, 380, "注释的价值，一半在限定", 9, LG)
    s.save("lj1016a-zhan-jia-ji-shi")


def f1017a():
    s = S()
    s.t(380, 56, "冕弁兵革藏于私家，是谓胁君", 12, INK)
    s.t(380, 84, "权=名+力；二者入私，君只剩位子", 9, BR)
    s.rc(200, 130, 160, 90, OCH, sw=1.0)
    s.t(280, 160, "冕、弁", 11, OCH)
    s.t(280, 188, "尊服·名", 8, LG)
    s.rc(400, 130, 160, 90, BR, sw=1.0)
    s.t(480, 160, "兵、革", 11, BR)
    s.t(480, 188, "武卫·力", 8, LG)
    s.t(380, 252, "不必动手，收着就够了", 9, LG)
    s.t(380, 286, "私藏公物，君恒被挟持", 9, OCH)
    s.t(380, 312, "威胁不必实行，在场即成立", 9, BR)
    s.t(380, 348, "常态化的越界，比偶发更难治", 9, BR)
    s.t(380, 374, "读古书要问：这话在说谁", 9, LG)
    s.save("lj1017a-mian-bian-bing-ge")


def f1018a():
    s = S()
    s.t(380, 56, "大夫具官、祭器不假、声乐皆具", 12, INK)
    s.t(380, 84, "三样都「全」，就是一样也不该有", 9, BR)
    for i, nm in enumerate(("具官", "不假", "声乐")):
        x = 200 + i * 180
        s.rc(x - 60, 130, 120, 60, INK, sw=1.0)
        s.t(x, 158, nm, 10)
        s.t(x, 178, ("官职", "器用", "乐舞")[i], 8, LG)
    s.ln(150, 208, 610, 208, LINE, 0.9)
    s.t(380, 236, "与君相敌 → 败乱之国", 9, OCH)
    s.t(380, 270, "管仲官事不摄，焉得俭", 9, LG)
    s.t(380, 312, "逾分的病，常在过足", 9, BR)
    s.t(380, 348, "最张扬的越界，最先被听见", 9, BR)
    s.t(380, 374, "批评的终点，是结构之败", 9, LG)
    s.save("lj1018a-da-fu-ju-guan")


for fn in (f1009a, f1010a, f1011a, f1012a, f1013a, f1014a, f1015a, f1016a, f1017a, f1018a):
    fn()
print("story done")
