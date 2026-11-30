# -*- coding: utf-8 -*-
"""v0.1.120 批（LJ969-LJ978）图一·故事图"""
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


def f969a():
    s = S()
    s.t(380, 56, "与于蜡宾，事毕，出游于观之上", 12, INK)
    s.t(380, 84, "祭完了，人散了，他还站在门阙上", 9, BR)
    s.ln(200, 280, 560, 280, BR, 1.6)
    s.rc(196, 150, 26, 130, INK, sw=1.0)
    s.rc(538, 150, 26, 130, INK, sw=1.0)
    s.ln(190, 140, 232, 140, INK, 1.2)
    s.ln(528, 140, 570, 140, INK, 1.2)
    s.t(209, 268, "阙", 8, LG)
    s.t(551, 268, "阙", 8, LG)
    s.body(380, 150, 280)
    s.t(402, 148, "仲尼", 9, BR, 'start')
    s.pg("M372 96 Q330 110 316 130", OCH, sw=1.2)
    s.pg("M388 96 Q430 110 444 130", OCH, sw=1.2)
    s.t(300, 138, "喟然", 9, OCH, 'end')
    s.t(330, 205, "象魏旧章悬于此", 8, LG, 'end')
    s.t(380, 348, "礼行完了，叹才开始", 9, BR)
    s.t(380, 374, "看得见的是仪节，看不见的是没人再读的旧章", 9, LG)
    s.save("lj969a-la-bin-zhi-tan")


def f970a():
    s = S()
    s.t(380, 56, "仲尼之叹，盖叹鲁也", 12, INK)
    s.t(380, 84, "一个「盖」字，把锋芒收在袖子里", 9, BR)
    s.body(250, 160, 300, (-18, 16), (18, 10))
    s.t(250, 330, "仲尼", 9, BR)
    s.body(520, 160, 300, (-18, 10), (16, 20))
    s.t(520, 330, "言偃", 9, LG)
    s.arr(300, 190, 470, 190, BR, 1.0)
    s.t(385, 176, "君子何叹", 9, BR)
    s.pg("M230 126 Q250 96 270 126", OCH, sw=1.1)
    s.t(250, 92, "叹", 9, OCH)
    s.t(380, 250, "谦辞在前，实指在后", 9, LG)
    s.t(380, 348, "问是客气的，问得准", 9, BR)
    s.t(380, 374, "真学生先给老师留面子，再问要害", 9, LG)
    s.save("lj970a-zi-you-zai-ce")


def f971a():
    s = S()
    s.t(380, 56, "丘未之逮也，而有志焉", 12, INK)
    s.t(380, 84, "人没赶上，字赶上了", 9, BR)
    s.pg("M120 250 Q180 200 240 250 Q300 300 360 250", LINE, sw=1.0, dash="6 4")
    s.t(240, 190, "五帝三代·不可见", 8, LG)
    s.rc(430, 150, 190, 150, BR, sw=1.2)
    for i in range(4):
        s.ln(446, 176 + i * 33, 604, 176 + i * 33, INK, 1.0)
    s.t(525, 138, "志：识古文", 9, BR)
    s.arr(360, 226, 424, 226, BR, 1.1)
    s.t(392, 212, "披览", 8, OCH)
    s.t(380, 348, "看不见人，还可以看见字", 9, BR)
    s.t(380, 374, "先说自己没看见，后面的话才有分量", 9, LG)
    s.save("lj971a-qiu-wei-zhi-dai")


def f972a():
    s = S()
    s.t(380, 56, "天下为公：位不是家产", 12, INK)
    s.t(380, 84, "禅、选、信、睦——四条腿", 9, BR)
    s.ln(240, 130, 520, 130, INK, 1.2)
    s.pg("M380 130 L380 158 M366 158 L394 158", BR, sw=1.2)
    s.rc(340, 158, 80, 46, OCH, sw=1.4, dash="6 4")
    s.t(380, 188, "位", 12, OCH)
    for i, (nm) in enumerate(("禅", "选", "信", "睦")):
        x = 150 + i * 150
        s.ln(380, 204, x, 246, LINE, 0.9)
        s.rc(x - 32, 246, 64, 40, INK, sw=1.0)
        s.t(x, 272, nm, 10, INK)
        s.t(x, 306, ("天位", "国位", "言", "行")[i], 8, LG)
    s.t(380, 348, "公，在中国原是一个产权词", 9, BR)
    s.t(380, 374, "四句一落，一个时代的骨架就有了", 9, LG)
    s.save("lj972a-tian-xia-wei-gong")


def f973a():
    s = S()
    s.t(380, 56, "不独亲其亲，不独子其子", 12, INK)
    s.t(380, 84, "私亲照旧，只是不止于此", 9, BR)
    s.ln(120, 210, 640, 210, LINE, 1.2)
    xs = [150, 250, 350, 450, 550]
    labs = ("老·终", "壮·用", "幼·长", "矜寡孤独", "废疾")
    for i, x in enumerate(xs):
        s.dot(x, 210, 4.0, (BR if i in (0, 1, 2) else OCH))
        s.t(x, 238, labs[i], 8, (BR if i in (0, 1, 2) else OCH))
    s.rc(110, 150, 540, 40, BR, sw=1.0, dash="6 4")
    s.t(380, 176, "皆有所养：不必厚，只要不缺", 9, BR)
    s.t(380, 300, "五者之外，还有「废疾」——身之无告", 9, LG)
    s.t(380, 348, "大同不是口号，是五种人各有去处", 9, BR)
    s.t(380, 374, "养老的钱，出自肯出力的壮者", 9, LG)
    s.save("lj973a-bu-du-qin-qi-qin")


def f974a():
    s = S()
    s.t(380, 56, "男有分，女有归", 12, INK)
    s.t(380, 84, "一个时代安不安，看人有没有位置", 9, BR)
    s.ln(380, 130, 380, 300, LINE, 0.9, "6 4")
    s.body(240, 160, 300, (-30, 8), (14, 12))
    s.t(240, 316, "男", 10, INK)
    s.t(240, 214, "分＝职", 9, BR)
    s.rc(180, 240, 40, 26, BR, sw=0.9)
    s.t(200, 258, "耒", 8, BR)
    s.rc(266, 240, 40, 26, INK, sw=0.9)
    s.t(286, 258, "简", 8, LG)
    s.t(240, 296, "耕者、仕者，各当其职", 8, LG)
    s.rc(470, 190, 90, 80, INK, sw=1.1)
    s.pg("M494 190 L470 168 M536 190 L560 168", INK, sw=1.0)
    s.t(515, 240, "家", 11, BR)
    s.t(515, 296, "归＝嫁·得良奥", 8, LG)
    s.t(515, 316, "女", 10, INK)
    s.t(380, 348, "先给位置，再给好处", 9, BR)
    s.t(380, 374, "平不是平均，是人人有份", 9, LG)
    s.save("lj974a-nan-you-fen-nv-you-gui")


def f975a():
    s = S()
    s.t(380, 56, "货恶其弃于地，力恶其不出于身", 12, INK)
    s.t(380, 84, "所恶的不是藏，是弃；不是为己，是惜力", 9, BR)
    s.rc(150, 180, 120, 70, INK, sw=1.0)
    s.t(210, 220, "货", 11, INK)
    s.t(210, 168, "不藏于己（可）", 8, LG)
    s.arr(210, 250, 210, 288, OCH, 1.0)
    s.t(210, 306, "弃于地（恶）", 9, OCH)
    s.rc(470, 180, 40, 40, BR, sw=1.0)
    s.t(490, 206, "力", 11, BR)
    s.ln(442, 200, 466, 200, LINE, 0.9)
    s.t(490, 168, "为己（可）", 8, LG)
    s.arr(490, 226, 490, 268, OCH, 1.1)
    s.t(490, 292, "不出于身（恶）", 9, OCH)
    s.t(380, 348, "浪费才是罪，私有不是罪", 9, BR)
    s.t(380, 374, "不必，是解缚；不可，是禁令", 9, LG)
    s.save("lj975a-huo-li-liang-wu")


def f976a():
    s = S()
    s.t(380, 56, "谋闭而不兴，外户而不闭", 12, INK)
    s.t(380, 84, "门还在，锁的用处没了", 9, BR)
    s.rc(300, 140, 160, 150, INK, sw=1.2)
    s.ln(380, 140, 380, 290, INK, 1.2)
    s.ln(300, 190, 460, 190, LINE, 0.9)
    s.ring(380, 216, 12, BR, 1.2)
    s.ln(368, 216, 392, 216, BR, 1.2)
    s.t(380, 316, "自外掩上", 8, BR)
    s.t(380, 128, "外户", 9, LG)
    s.t(180, 210, "谋", 10, OCH)
    s.ln(196, 214, 292, 214, LINE, 0.9, "6 4")
    s.t(180, 236, "塞而不起", 8, LG)
    s.t(580, 210, "盗贼", 10, OCH)
    s.ln(560, 214, 468, 214, LINE, 0.9, "6 4")
    s.t(580, 236, "无由发作", 8, LG)
    s.t(380, 348, "治乱先治谋，谋在心里", 9, BR)
    s.t(380, 374, "文明的标志，不是没有门，是门不必锁", 9, LG)
    s.save("lj976a-wai-hu-bu-bi")


def f977a():
    s = S()
    s.t(380, 56, "大道既隐，天下为家", 12, INK)
    s.t(380, 84, "位成了可以传的东西", 9, BR)
    s.rc(200, 150, 360, 130, INK, sw=1.2)
    s.pg("M200 150 L236 126 L524 126 L560 150", INK, sw=1.1)
    s.t(380, 122, "城郭", 8, LG)
    s.t(380, 200, "家", 14, BR)
    s.rc(340, 216, 80, 34, BR, sw=1.0, dash="5 4")
    s.t(380, 240, "位", 9, BR)
    s.arr(380, 256, 380, 286, OCH, 1.0)
    s.t(380, 304, "父 → 子", 9, OCH)
    s.rc(424, 208, 34, 30, OCH, sw=0.9)
    s.t(441, 228, "子", 8, OCH)
    s.t(380, 348, "礼在此不是不好，是应病之药", 9, BR)
    s.t(380, 374, "看一座城的厚度，能读出它主人的怕", 9, LG)
    s.save("lj977a-tian-xia-wei-jia")


def f978a():
    s = S()
    s.t(380, 56, "以礼义为纪：八目", 12, INK)
    s.t(380, 84, "药能治病，也记着病", 9, BR)
    names = ("正君臣", "笃父子", "睦兄弟", "和夫妇")
    for i, nm in enumerate(names):
        s.rc(110 + i * 138, 130, 120, 40, INK, sw=1.0)
        s.t(170 + i * 138, 156, nm, 9)
    names2 = ("设制度", "立田里", "贤勇知", "功为己")
    for i, nm in enumerate(names2):
        s.rc(110 + i * 138, 190, 120, 40, (BR if i == 3 else INK), sw=1.0)
        s.t(170 + i * 138, 216, nm, 9, (BR if i == 3 else LG))
    s.ln(110, 254, 630, 254, LINE, 1.0)
    s.t(380, 276, "谋用是作　兵由此起", 10, OCH)
    s.pg("M250 290 Q380 318 510 290", LINE, sw=1.0, dash="6 4")
    s.t(380, 348, "礼义不错，错在以礼义代大道", 9, BR)
    s.t(380, 374, "制度核心是「多少」；一切之争，归根也是多少", 9, LG)
    s.save("lj978a-ba-yi-zi")


for fn in (f969a, f970a, f971a, f972a, f973a, f974a, f975a, f976a, f977a, f978a):
    fn()
print("story done")
