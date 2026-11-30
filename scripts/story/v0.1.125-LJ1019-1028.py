# -*- coding: utf-8 -*-
"""v0.1.125 批（LJ1019-LJ1028）图一·故事图"""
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








def f1019a():
    s = S()
    s.t(380, 56, "曰臣　曰仆", 12, INK)
    s.t(380, 84, "开口第一个字，就把位置定了", 9, BR)
    s.rc(230, 122, 150, 52, INK, sw=1.0)
    s.t(305, 148, "诸侯之国", 10)
    s.t(305, 168, "公", 9, LG)
    s.arr(305, 180, 305, 210, BR, 1.0)
    s.t(305, 226, "自称臣", 10, BR)
    s.rc(430, 122, 150, 52, INK, sw=1.0)
    s.t(505, 148, "卿大夫之家", 10)
    s.t(505, 168, "家", 9, LG)
    s.arr(505, 180, 505, 210, BR, 1.0)
    s.t(505, 226, "自称仆", 10, BR)
    s.ln(120, 254, 640, 254, LINE, 0.9)
    s.t(380, 282, "臣已是贱称，仆又贱于臣", 9, LG)
    s.t(380, 312, "自贬，即尊所事", 9, BR)
    s.t(380, 348, "自称一错，位置就乱", 9, BR)
    s.t(380, 374, "礼的第一动作，常是自降", 9, LG)
    s.save("lj1019a-chen-pu-zhi-bie")


def f1020a():
    s = S()
    s.t(380, 56, "期不使", 12, INK)
    s.t(380, 84, "国家在这一年里，不动这个人", 9, BR)
    s.rc(200, 128, 170, 64, BR, sw=1.1)
    s.t(285, 154, "三年之丧", 10, BR)
    s.t(285, 176, "送亡", 8, LG)
    s.rc(390, 128, 170, 64, INK, sw=1.0)
    s.t(475, 154, "新有昏", 10)
    s.t(475, 176, "迎新", 8, LG)
    s.ln(150, 216, 610, 216, LINE, 0.9)
    s.t(380, 244, "一年之内，不复使役", 9, LG)
    s.t(380, 276, "给一个人最需要的一段", 9, BR)
    s.t(380, 312, "不使，是国收手", 9, OCH)
    s.t(380, 348, "能不动人，才算有制度", 9, BR)
    s.t(380, 374, "公平是各得其分", 9, LG)
    s.save("lj1020a-qi-bu-shi")


def f1021a():
    s = S()
    s.t(380, 56, "以衰裳入朝", 12, INK)
    s.t(380, 84, "服是私的衣，朝是公的场", 9, BR)
    s.rc(200, 130, 160, 70, OCH, sw=1.0)
    s.t(280, 158, "衰裳", 11, OCH)
    s.t(280, 180, "丧服·家", 8, LG)
    s.arr(368, 165, 402, 165, BR, 1.0)
    s.rc(420, 130, 160, 70, INK, sw=1.0)
    s.t(500, 158, "朝堂", 11)
    s.t(500, 180, "公场", 8, LG)
    s.t(380, 226, "错配：私服进了公场", 9, OCH)
    s.t(380, 258, "与家仆杂居齐齿：同列无别", 9, LG)
    s.t(380, 300, "罪不在居，在同齿", 9, BR)
    s.t(380, 348, "场合的纯粹，是秩序的防线", 9, BR)
    s.t(380, 374, "恩典被误用，就成了越界", 9, LG)
    s.save("lj1021a-shuai-shang-ru-chao")


def f1022a():
    s = S()
    s.t(380, 56, "君与臣同国", 12, INK)
    s.t(380, 84, "不是共治，是界线没了", 9, BR)
    s.ln(170, 176, 590, 176, INK, 1.2)
    s.ln(380, 120, 380, 232, INK, 1.2)
    s.t(200, 158, "横：君臣同处", 8, LG)
    s.t(560, 158, "", 8, LG)
    s.t(404, 130, "纵：上下同列", 8, LG)
    s.t(404, 226, "", 8, LG)
    s.t(380, 262, "两向皆断，才叫同国", 9, BR)
    s.t(380, 292, "一国之礼，靠界线维持", 9, LG)
    s.t(380, 322, "混比争更难治", 9, OCH)
    s.t(380, 348, "最重的批评，常用最平的字", 9, BR)
    s.t(380, 374, "说「同国」，正因已不成其为国", 9, LG)
    s.save("lj1022a-jun-chen-tong-guo")


def f1023a():
    s = S()
    s.t(380, 56, "田　国　采", 12, INK)
    s.t(380, 84, "三级各有其资源，为的是安置人", 9, BR)
    for i, (a, b) in enumerate((("天子", "畿内之田"), ("诸侯", "一国"), ("大夫", "采地之禄"))):
        x = 200 + i * 180
        s.rc(x - 62, 128, 124, 62, INK, sw=1.0)
        s.t(x, 152, a, 10)
        s.t(x, 174, b, 8, LG)
    s.ln(140, 210, 620, 210, LINE, 0.9)
    s.t(380, 238, "「处」者，安置也，非赐也", 9, LG)
    s.t(380, 270, "大夫能养，不能分", 9, BR)
    s.t(380, 302, "有功者得位，无功者得食", 9, LG)
    s.t(380, 348, "给人一处可居，比给一笔可拿长久", 9, BR)
    s.t(380, 374, "制度要经得起三代人的时间", 9, LG)
    s.save("lj1023a-san-ji-chu-zi-sun")


def f1024a():
    s = S()
    s.t(380, 56, "是谓制度", 12, INK)
    s.t(380, 84, "三个字起个名，一句注翻个面", 9, BR)
    s.rc(280, 130, 200, 56, INK, sw=1.1)
    s.t(380, 162, "制度", 13)
    s.arr(380, 190, 380, 222, OCH, 1.0)
    s.rc(280, 226, 200, 48, OCH, sw=1.1)
    s.t(380, 254, "言今不然也", 10, OCH)
    s.ln(140, 292, 620, 292, LINE, 0.9)
    s.t(380, 320, "制是裁，度是量：制度是一把尺", 9, LG)
    s.t(380, 348, "凡说古制，多为说今不然", 9, BR)
    s.t(380, 374, "命名即评判", 9, BR)
    s.save("lj1024a-shi-wei-zhi-du")


def f1025a():
    s = S()
    s.t(380, 56, "天子适诸侯，舍其祖庙", 12, INK)
    s.t(380, 84, "最尊的人，住最不敢放肆的地方", 9, BR)
    s.rc(280, 120, 200, 60, BR, sw=1.2)
    s.t(380, 146, "祖庙", 12, BR)
    s.t(380, 168, "始封君之庙", 8, LG)
    s.t(380, 202, "天子止宿于此", 9, LG)
    s.arr(380, 214, 380, 246, BR, 1.0)
    s.t(380, 264, "必：无例外", 10, OCH)
    s.t(380, 298, "自拱敕：手先收起来", 9, LG)
    s.ln(140, 322, 620, 322, LINE, 0.9)
    s.t(380, 348, "住在哪里，等于承认什么", 9, BR)
    s.t(380, 374, "没有必须，尊就变成任意", 9, LG)
    s.save("lj1025a-tian-zi-she-zu-miao")


def f1026a():
    s = S()
    s.t(380, 56, "不以礼籍入", 12, INK)
    s.t(380, 84, "不持册而入，等于不先学、不先问", 9, BR)
    s.rc(230, 130, 150, 60, INK, sw=1.0)
    s.t(305, 156, "礼籍", 11)
    s.t(305, 176, "简记·讳恶", 8, LG)
    s.arr(390, 160, 430, 160, BR, 1.0)
    s.rc(440, 130, 150, 60, INK, sw=1.0)
    s.t(515, 156, "祖庙", 11)
    s.t(515, 176, "入门", 8, LG)
    s.ln(140, 214, 620, 214, LINE, 0.9)
    s.t(380, 242, "太史执简，约束在纸上", 9, LG)
    s.t(380, 274, "坏法 = 失度；乱纪 = 失序", 9, OCH)
    s.t(380, 308, "法之坏，常从最上面先松一手", 9, BR)
    s.t(380, 348, "规矩要写下来，才拦得住权力", 9, BR)
    s.t(380, 374, "真敬不怕被检验", 9, LG)
    s.save("lj1026a-li-ji-ru-miao")


def f1027a():
    s = S()
    s.t(380, 56, "非问疾吊丧", 12, INK)
    s.t(380, 84, "入臣之家，只许两个理由", 9, BR)
    s.rc(230, 128, 150, 64, BR, sw=1.1)
    s.t(305, 154, "问疾", 11, BR)
    s.t(305, 176, "对方有病", 8, LG)
    s.rc(400, 128, 150, 64, INK, sw=1.0)
    s.t(475, 154, "吊丧", 11)
    s.t(475, 176, "对方有丧", 8, LG)
    s.ln(140, 212, 620, 212, LINE, 0.9)
    s.t(380, 240, "其余，皆是无故而相之", 9, LG)
    s.t(380, 272, "无故而来，就是献谑", 9, OCH)
    s.t(380, 306, "君入臣家，家即成朝", 9, LG)
    s.t(380, 348, "礼允许人走近，是在人有难时", 9, BR)
    s.t(380, 374, "有些门，开了就关不上", 9, LG)
    s.save("lj1027a-fei-wen-ji-diao-sang")


def f1028a():
    s = S()
    s.t(380, 56, "君臣为谑", 12, INK)
    s.t(380, 84, "玩笑终以最不玩笑的方式收场", 9, BR)
    s.rc(180, 126, 150, 56, OCH, sw=1.0)
    s.t(255, 150, "公曰：似女", 9, OCH)
    s.rc(360, 126, 150, 56, OCH, sw=1.0)
    s.t(435, 150, "对曰：似君", 9, OCH)
    s.rc(540, 126, 100, 56, INK, sw=1.0)
    s.t(590, 150, "病之", 9)
    s.ln(150, 200, 620, 200, LINE, 0.9)
    s.t(380, 228, "长期互加的戏，停不下来", 9, LG)
    s.t(380, 260, "自其厩射而杀之", 9, BR)
    s.t(380, 296, "乱从内起，裂缝在被笑话者心里", 9, OCH)
    s.t(380, 348, "关系一降格，双方都不再受保护", 9, BR)
    s.t(380, 374, "小失不按小失的价码收账", 9, LG)
    s.save("lj1028a-jun-chen-wei-xue")


for fn in (f1019a, f1020a, f1021a, f1022a, f1023a, f1024a, f1025a, f1026a, f1027a, f1028a):
    fn()
print("story done")
