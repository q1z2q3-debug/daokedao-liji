# -*- coding: utf-8 -*-
"""v0.1.115 批（LJ919-LJ928）图一·故事图"""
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




















def f919a():
    s = S()
    s.t(380, 56, "追赦无及", 12, INK)
    s.body(180, 170, 300, arm_l=(-26, 6), arm_r=(18, 22))
    s.t(180, 146, "追者", 9, BR)
    s.rc(320, 190, 150, 60, LINE, sw=1.0)
    s.t(395, 214, "已刑", 10, LG)
    s.t(395, 238, "不可追", 8, LG)
    s.arr(206, 220, 314, 218, BR, 1.0)
    s.ln(252, 219, 288, 219, P, 3.2)
    s.t(260, 196, "追之不及", 9, OCH)
    s.rc(520, 160, 130, 50, OCH, sw=1.0)
    s.t(585, 190, "君命：必赦之", 9, OCH)
    s.ln(520, 185, 476, 210, LINE, 0.9)
    s.t(380, 280, "君命在后，事实在前", 9, LG)
    s.t(380, 348, "礼给后悔留了一步", 9, BR)
    s.t(380, 374, "不给翻案留第二步", 9, LG)
    s.save("lj919a-zhui-she-wu-ji")


def f920a():
    s = S()
    s.t(380, 56, "反命于公", 12, INK)
    s.body(220, 190, 300)
    s.t(220, 166, "行刑者", 9, BR)
    s.rc(420, 170, 130, 60, LINE, sw=1.0)
    s.t(485, 194, "已刑杀", 9, LG)
    s.t(485, 216, "一句话", 8, LG)
    s.arr(256, 230, 414, 208, BR, 0.9)
    s.t(340, 200, "反", 9, OCH)
    s.t(380, 288, "公不遣刑，刑仍归公", 9, LG)
    s.t(380, 348, "最后一环，只要一句实话", 9, BR)
    s.t(380, 374, "事毕，文才收得住", 9, LG)
    s.save("lj920a-fan-ming-yu-gong")


def f921a():
    s = S()
    s.t(380, 56, "素服不举", 12, INK)
    s.body(250, 170, 300)
    s.t(250, 146, "素服守君", 9, LG)
    s.t(250, 320, "衣裳皆素", 8, LG)
    s.rc(400, 170, 130, 56, BR, sw=1.0)
    s.t(465, 194, "不举馔食", 9, BR)
    s.t(465, 218, "饮食亦停", 8, LG)
    s.ln(320, 240, 390, 220, LINE, 0.9)
    s.t(380, 272, "不是丧服，是中间那一种", 9, OCH)
    s.t(380, 348, "心里服丧，身上不服", 9, BR)
    s.t(380, 374, "哀要有一处不给人看", 9, LG)
    s.save("lj921a-su-fu-bu-ju")


def f922a():
    s = S()
    s.t(380, 56, "亲哭之：为位而哭", 12, INK)
    s.rc(150, 150, 90, 130, LINE, dash="5,4")
    s.t(195, 138, "位", 9, LG)
    s.body(430, 160, 300, arm_l=(-22, 26), arm_r=(22, 26))
    s.t(430, 136, "君", 9, BR)
    s.t(430, 322, "异姓之庙", 8, LG)
    s.arr(246, 210, 402, 196, BR, 0.8)
    s.t(330, 186, "哭向位", 9, OCH)
    s.t(380, 280, "不往吊，而设位", 9, LG)
    s.t(380, 348, "礼不取消哀，只换一个地方", 9, BR)
    s.t(380, 374, "亲与遣人，差一个字", 9, LG)
    s.save("lj922a-qin-ku-zhi")


def f923a():
    s = S()
    s.t(380, 56, "公族朝于内朝：内亲也", 12, INK)
    s.rc(110, 140, 250, 150, BR, sw=1.0)
    s.t(235, 166, "内朝", 9, BR)
    for i in range(3):
        s.dot(190 + i * 45, 220, 6, BR)
    s.t(235, 244, "皆同姓", 8, LG)
    s.t(235, 268, "亲者置于内", 8, BR)
    s.rc(410, 140, 250, 150, LINE, sw=1.0)
    s.t(535, 166, "外朝", 9, LG)
    for i in range(3):
        s.dot(470 + i * 45, 220, 6, BR if i == 1 else LG)
    s.t(535, 244, "同姓与异姓杂", 8, LG)
    s.t(535, 268, "以官相连结", 8, LG)
    s.t(380, 314, "两朝两种关系", 9, LG)
    s.t(380, 348, "把谁放在里面，是安排出来的", 9, BR)
    s.t(380, 374, "位置即在说话", 9, LG)
    s.save("lj923a-nei-chao-nei-qin")


def f924a():
    s = S()
    s.t(380, 56, "虽贵者以齿：明父子", 12, INK)
    for i, (x, la) in enumerate(((200, "贵"), (290, "贱"), (380, "贵"), (470, "贱"))):
        s.rc(x - 30, 150, 60, 100, (BR if i % 2 == 0 else LINE), sw=1.0)
        s.t(x, 138, la, 8, (BR if i % 2 == 0 else LG))
        s.t(x, 176, "齿" + str(i + 1), 7, LG)
    s.ln(150, 250, 520, 250, LINE, 1.0)
    for i, x in enumerate((200, 290, 380, 470)):
        s.t(x, 272, str(i + 1), 9, LG)
    s.t(380, 296, "以年齿为序，不以爵", 9, OCH)
    s.t(380, 348, "座次即是家谱", 9, BR)
    s.t(380, 374, "昭穆一乱，亲就断", 9, LG)
    s.save("lj924a-yi-chi-ming-fu-zi")


def f925a():
    s = S()
    s.t(380, 56, "外朝以官：体异姓", 12, INK)
    s.ln(120, 270, 640, 270, LINE, 1.0)
    for i in range(6):
        s.dot(160 + i * 80, 270, 6, BR if i % 2 == 0 else LG)
    s.t(160, 300, "同姓", 8, BR, anchor='middle')
    s.t(600, 300, "异姓", 8, LG, anchor='middle')
    s.t(380, 240, "不另立一格，方成一列", 9, BR)
    s.t(380, 316, "两拨人，一条位次", 9, LG)
    s.t(380, 348, "要合，先不给自家人留格外的位", 9, BR)
    s.t(380, 374, "生来的体与造出的体", 9, LG)
    s.save("lj925a-wai-chao-ti-yi-xing")


def f926a():
    s = S()
    s.t(380, 56, "庙中以爵：崇德", 12, INK)
    s.ln(120, 290, 640, 290, BR, 1.2)
    for i, (x, h) in enumerate(((200, 150), (330, 110), (460, 80), (590, 55))):
        s.rc(x - 45, 290 - h, 90, h, INK, sw=1.0)
        s.t(x, 290 - h + 22, "爵", 9)
    s.t(380, 126, "高者在上", 9, LG)
    s.t(380, 320, "爵以德序", 9, OCH)
    s.t(380, 348, "在祖宗面前，私恩没有位置", 9, BR)
    s.t(380, 374, "把有德者抬到上面", 9, LG)
    s.save("lj926a-miao-zhong-yi-jue")


def f927a():
    s = S()
    s.t(380, 56, "授事以官：尊贤", 12, INK)
    s.body(200, 180, 300, arm_l=(-30, 18), arm_r=(20, 40))
    s.t(200, 156, "宗人", 9, BR)
    s.rc(300, 180, 150, 56, OCH, sw=1.1)
    s.t(375, 204, "一件事", 10, OCH)
    s.t(375, 226, "他做得了", 8, LG)
    s.arr(240, 240, 294, 216, BR, 0.9)
    s.t(520, 200, "官各有能", 9, LG)
    s.t(520, 228, "给他事，即是尊他", 9, LG)
    s.t(380, 300, "位是一种尊，事是另一种", 9, BR)
    s.t(380, 348, "尊贤不靠表彰，靠交事", 9, BR)
    s.t(380, 374, "给一件他做得了的事", 9, LG)
    s.save("lj927a-shou-shi-zun-xian")


def f928a():
    s = S()
    s.t(380, 56, "登馂受爵以上嗣：尊祖之道", 12, INK)
    s.rc(300, 100, 100, 44, BR, sw=1.0)
    s.t(350, 128, "祖", 10, BR)
    s.ln(350, 146, 350, 214, BR, 1.4)
    s.rc(300, 214, 100, 44, OCH, sw=1.1)
    s.t(350, 242, "適子", 10, OCH)
    s.t(350, 286, "祖之正统", 9, LG)
    s.t(470, 176, "先祖之正体", 9, OCH)
    s.t(380, 348, "尊祖要有一条可走的路径", 9, BR)
    s.t(380, 374, "敬，必须落到人身上", 9, LG)
    s.save("lj928a-deng-jun-zun-zu")


if __name__ == "__main__":
    for fn in (f919a, f920a, f921a, f922a, f923a, f924a, f925a, f926a, f927a, f928a):
        fn()
    print("done")
