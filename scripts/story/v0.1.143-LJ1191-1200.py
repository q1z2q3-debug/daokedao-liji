# -*- coding: utf-8 -*-
"""v0.1.143 批（LJ1191-LJ1200）图一·故事图"""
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


def f1191a():
    s = S()
    s.t(380, 56, "后王命冢宰，降德于众兆民", 15, INK)
    s.t(380, 84, "家里的规矩，从上面一路降下来", 10, LG)
    s.rc(250, 112, 260, 44, INK, "none", 1.1)
    s.t(380, 140, "后王（君・天子）", 10, INK)
    s.arr(380, 160, 380, 196, BR, 1.1)
    s.rc(280, 200, 200, 40, BR, "none", 1.0)
    s.t(380, 226, "冢宰・司徒", 10, BR)
    s.arr(330, 244, 190, 276, LG, 0.9)
    s.arr(430, 244, 570, 276, LG, 0.9)
    s.t(190, 296, "教令", 10, LG)
    s.t(570, 296, "饮食", 10, LG)
    for i in range(9):
        s.dot(300 + i * 20, 272, 2.2, LG)
    s.t(380, 316, "万亿曰兆：天子曰兆民，诸侯曰万民", 9, BR)
    s.save("lj1191a-jiang-de")


def f1192a():
    s = S()
    s.t(380, 56, "子事父母：鸡初鸣，咸盥、漱", 15, INK)
    s.t(380, 84, "把自己收拾到可以见人的样子", 10, LG)
    rows = [("盥・漱", "净口手"), ("栉・縰", "梳与韬发"), ("笄・总", "固髻束发"), ("髦・冠・緌・缨", "加冠结缨"), ("端・韡・绅・搢笏", "正服束带插笏")]
    for i, (a, b) in enumerate(rows):
        y = 116 + i * 38
        s.rc(120, y, 40, 28, OCH if i >= 3 else INK, "none", 1.0)
        s.t(140, y + 19, str(i + 1), 10, OCH if i >= 3 else INK)
        s.t(178, y + 19, a, 10, INK, 'start')
        s.t(430, y + 19, b, 9, LG, 'start')
    s.t(380, 316, "栉讫加縰，縰讫加笄，笄讫加总，然后加髦著冠", 9, BR)
    s.save("lj1192a-chen-xing")


def f1193a():
    s = S()
    s.t(380, 56, "左右佩用：左小右大", 15, INK)
    s.t(380, 84, "佩不是好看，是随时待命", 10, LG)
    s.ln(380, 110, 380, 300, LINE, 1.0)
    s.t(220, 130, "左", 11, INK)
    s.t(540, 130, "右", 11, INK)
    left = ["纷帨", "刀", "砺", "小觿", "金燧"]
    right = ["玦", "捍", "管", "遰", "大觿", "木燧"]
    for i, w in enumerate(left):
        s.rc(160, 150 + i * 28, 120, 20, INK, "none", 0.9)
        s.t(220, 164 + i * 28, w, 9, INK)
    for i, w in enumerate(right):
        s.rc(480, 142 + i * 24, 120, 18, INK, "none", 0.9)
        s.t(540, 155 + i * 24, w, 9, INK)
    s.t(220, 300, "用力不便，故佩小物", 8, LG)
    s.t(540, 300, "用力为便，故佩大物", 8, LG)
    s.t(380, 316, "必佩者，备尊者使令也", 9, OCH)
    s.save("lj1193a-pei-yong")


def f1194a():
    s = S()
    s.t(380, 56, "妇事舅姑，如事父母", 15, INK)
    s.t(380, 84, "同一份晨昏之敬，换一套衣佩", 10, LG)
    s.rc(130, 120, 220, 170, INK, "none", 1.1)
    s.t(240, 148, "子", 11, INK)
    for i, w in enumerate(("冠・緌・缨", "端・韡・绅", "搢笏")):
        s.t(240, 180 + i * 28, w, 9, LG)
    s.rc(410, 120, 220, 170, OCH, "none", 1.1)
    s.t(520, 148, "妇", 11, OCH)
    for i, w in enumerate(("衣绅", "箴・管・线・纊", "衿缨・綦屦")):
        s.t(520, 180 + i * 28, w, 9, LG)
    s.ln(370, 150, 370, 260, LINE, 1.0, "5 4")
    s.t(380, 310, "敬的起点相同：盥、漱、栉、縰、笄、总", 9, LG)
    s.save("lj1194a-fu-shi")


def f1195a():
    s = S()
    s.t(380, 56, "以适父母舅姑之所", 15, INK)
    s.t(380, 84, "先降自己，再看对方", 10, LG)
    s.rc(120, 116, 130, 46, INK, "none", 1.0)
    s.t(185, 146, "下气怡声", 10, INK)
    s.arr(250, 139, 296, 139, BR, 0.9)
    s.rc(300, 116, 170, 46, BR, "none", 1.0)
    s.t(385, 146, "问衣燠寒", 10, BR)
    s.arr(470, 139, 516, 139, BR, 0.9)
    s.rc(520, 116, 130, 46, OCH, "none", 1.0)
    s.t(585, 146, "敬抑搔之", 10, OCH)
    s.rc(160, 186, 180, 40, INK, "none", 0.9)
    s.t(250, 212, "出入或先或后", 9, LG)
    s.rc(420, 186, 180, 40, INK, "none", 0.9)
    s.t(510, 212, "少者盘・长者水", 9, LG)
    s.rc(290, 246, 180, 40, OCH, "none", 0.9)
    s.t(380, 272, "柔色以温之", 9, OCH)
    s.t(380, 316, "问的不是安否，是冷暖；管的不是大事，是痒", 9, BR)
    s.save("lj1195a-xia-qi")


def f1196a():
    s = S()
    s.t(380, 56, "枣栗饴蜜以甘之", 15, INK)
    s.t(380, 84, "让牙口不好的人也能吃得香", 10, LG)
    s.rc(200, 112, 360, 94, INK, "none", 1.1)
    s.t(380, 138, "唯所欲", 11, INK)
    s.t(380, 164, "饘・酏・酒・醴・芼羹", 9, LG)
    s.t(380, 186, "菽・麦・蕡・稻・黍・粱・秫", 9, LG)
    for i, (w, sub, x) in enumerate([("甘", "枣栗饴蜜", 220), ("滑", "堇荁枌榆・免薧", 380), ("香", "脂・膏", 540)]):
        s.arr(x, 214, x, 244, BR if i < 2 else OCH, 0.9)
        s.rc(x - 60, 250, 120, 34, BR if i < 2 else OCH, "none", 0.9)
        s.t(x, 262, w, 11, BR if i < 2 else OCH)
        s.t(x, 276, sub, 7, LG)
    s.t(380, 316, "父母舅姑必尝之而后退", 9, BR)
    s.save("lj1196a-gan-zhi")


def f1197a():
    s = S()
    s.t(380, 56, "男女未冠笄者", 15, INK)
    s.t(380, 84, "礼不减，只改形", 10, LG)
    s.rc(240, 112, 280, 56, INK, "none", 1.1)
    s.t(380, 138, "总角・衿缨・容臭", 10, INK)
    s.t(380, 158, "未成人者的三件记号", 8, LG)
    s.ln(380, 168, 380, 200, LINE, 1.0)
    s.t(260, 214, "成人：天明而朝", 9, LG)
    s.t(520, 214, "童子：昧爽而朝", 9, OCH)
    s.ln(380, 230, 620, 230, OCH, 1.0)
    s.ln(380, 230, 140, 230, LG, 1.0)
    s.rc(180, 248, 400, 44, OCH, "none", 0.9)
    s.t(380, 268, "问「何食饮矣」", 10, OCH)
    s.t(380, 284, "已食则退　未食则佐长者视具", 8, LG)
    s.t(380, 316, "香囊不是自饰，是为靠近尊者时不带异味", 9, BR)
    s.save("lj1197a-tong-zi")


def f1198a():
    s = S()
    s.t(380, 56, "凡内外，鸡初鸣", 15, INK)
    s.t(380, 84, "最卑的人也在同一套作息里", 10, LG)
    for i, w in enumerate(("盥・漱・衣服", "敛枕簟", "洒扫室堂庭", "布席")):
        x = 120 + i * 140
        s.rc(x, 116, 120, 48, INK, "none", 0.9)
        s.t(x + 60, 138, w, 9, INK)
        s.t(x + 60, 154, "第" + "一二三四"[i], 8, LG)
    s.arr(180, 168, 660, 168, LINE, 0.8)
    for i in range(6):
        s.dot(200 + i * 72, 196, 3, LG)
    s.t(380, 222, "各从其事：共时而不同事", 10, BR)
    s.rc(230, 244, 300, 52, OCH, "none", 0.9)
    s.t(380, 266, "孺子：蚤寝晏起", 10, OCH)
    s.t(380, 284, "唯所欲，食无时", 9, LG)
    s.t(380, 316, "一条礼，对最小的孩子让路", 9, BR)
    s.save("lj1198a-nei-wai")


def f1199a():
    s = S()
    s.t(380, 56, "由命士以上，父子皆异宫", 15, INK)
    s.t(380, 84, "隔开，也是一种敬", 10, LG)
    s.rc(140, 120, 180, 120, INK, "none", 1.1)
    s.t(230, 148, "父之宫", 10, INK)
    s.rc(440, 120, 180, 120, OCH, "none", 1.1)
    s.t(530, 148, "子之宫", 10, OCH)
    s.ln(320, 180, 440, 180, LINE, 1.1, "6 4")
    s.t(380, 168, "异宫", 8, LG)
    s.arr(230, 240, 290, 272, BR, 0.9)
    s.arr(530, 240, 470, 272, BR, 0.9)
    s.t(380, 288, "昧爽而朝　日入而夕", 10, BR)
    s.t(380, 306, "日出而退，各从其事", 9, LG)
    s.t(380, 316, "", 8, LG)
    s.save("lj1199a-yi-gong")


def f1200a():
    s = S()
    s.t(380, 56, "将坐奉席，请何乡", 15, INK)
    s.t(380, 84, "先问，再动手", 10, LG)
    s.rc(300, 112, 160, 46, INK, "none", 1.1)
    s.t(380, 140, "父母舅姑", 10, INK)
    s.arr(340, 158, 220, 196, BR, 0.9)
    s.arr(420, 158, 540, 196, BR, 0.9)
    s.t(200, 216, "将坐：请何乡", 9, BR)
    s.t(560, 216, "将衽：请何趾", 9, BR)
    s.rc(150, 240, 140, 34, LG, "none", 0.9)
    s.t(220, 262, "长者奉席", 8, LG)
    s.rc(470, 240, 140, 34, LG, "none", 0.9)
    s.t(540, 262, "少者执床", 8, LG)
    s.rc(290, 292, 180, 26, OCH, "none", 0.9)
    s.t(380, 310, "举几・县衾・箧枕・襡簟", 8, OCH)
    s.save("lj1200a-feng-xi")


for fn in (f1191a, f1192a, f1193a, f1194a, f1195a,
           f1196a, f1197a, f1198a, f1199a, f1200a):
    fn()
print("done 10 story 143")
