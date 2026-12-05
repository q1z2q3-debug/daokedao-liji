# -*- coding: utf-8 -*-
"""v0.1.331 射义 图二·义理图 13 幅（760×540）。"""
import sys
S = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, S)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def row(f, items, y=190, h=90, w=170):
    n = len(items)
    for i, (a, c) in enumerate(items):
        x = 380 if n == 1 else (130 + i * (500 // (n - 1)))
        f.rect(x - w // 2, y, w, h, stroke=(OCH if i == n - 1 else BR), fill=P, lw=1.0)
        f.t(x, y + 30, a, 10, INK)
        f.t(x, y + 54, c, 8, LG)

f = Fig("先喝一场，再射", "lj2606b-she-qian-liang-li")
row(f, [("燕礼", "明君臣之义"), ("乡饮酒", "明长幼之序")])
f.t(380, 318, "别尊卑老稚，然后射", 10, BR)
f.t(380, 348, "先定序，后比艺", 10, INK)
f.concl("射是礼的最后一节，不是礼外的竞技")
f.save(FIG)

f = Fig("四步一链", "lj2607b-nei-wai-san-xiang")
for i, (a, c) in enumerate([("外形", "进退周还中礼"), ("内", "志正"), ("外", "体直"), ("手", "持弓审固"), ("果", "可以言中")]):
    y = 140 + i * 54
    f.rect(140, y, 300, 42, stroke=(OCH if i == 4 else BR), fill=P, lw=0.9)
    f.t(170, y + 27, a, 8.5, LG)
    f.t(300, y + 27, c, 9, INK)
    if i < 4:
        f.line(290, y + 42, 290, y + 54, OCH, 0.9)
f.t(620, 190, "正取正", 9, OCH)
f.t(620, 214, "鹄取直", 9, OCH)
f.t(620, 244, "靶名即要求", 8, LG)
f.concl("把看不见的心，变成看得见的中")
f.save(FIG)

f = Fig("四诗四节", "lj2608b-si-shi-si-jie")
row(f, [("天子", "驺虞 · 官备"), ("诸侯", "貍首 · 会时"), ("卿大夫", "采蘋 · 循法"), ("士", "采蘩 · 不失职")], h=86)
f.t(380, 312, "明乎其节之志，以不失其事", 9.5, BR)
f.t(380, 340, "诗里绑着本分：听懂诗，就守住事", 9, LG)
f.concl("一支箭上绑着一首诗")
f.save(FIG)

f = Fig("选 · 饰 · 数", "lj2609b-xuan-yu-shi")
row(f, [("选", "先考德行，后决於射"), ("饰", "容体比礼，节比乐"), ("数", "可反复为之")])
f.t(380, 318, "非凭射起家：诸侯继世，卿大夫有功乃升", 8.8, LG)
f.t(380, 346, "反复做，才能反复校正自己", 10, BR)
f.concl("射是男子之事，礼乐把它饰成德")
f.save(FIG)

f = Fig("射的是士，赏罚的是君", "lj2610b-gong-shi-shang-fa")
f.rect(90, 170, 210, 96, stroke=BR, fill=P, lw=1.0)
f.t(195, 202, "士　射", 10, INK)
f.t(195, 228, "容体 · 节 · 中", 8, LG)
f.arr(320, 218, 400, 218, OCH, 1.0)
f.t(360, 202, "得失", 7.6, OCH)
f.rect(420, 170, 250, 96, stroke=OCH, fill=P, lw=1.0)
f.t(545, 202, "君　庆 / 让", 10, INK)
f.t(545, 228, "益地 / 削地", 8, LG)
f.t(380, 310, "射者，射为诸侯也", 10, OCH)
f.t(380, 340, "制度之力：让上级为下级的表现负责", 9, LG)
f.concl("习礼乐而流亡者，未之有也")
f.save(FIG)

f = Fig("不打仗的养法", "lj2611b-shi-zheng-er-yong")
row(f, [("四正具举", "四献毕而后射"), ("小大莫处", "无人不来"), ("则燕则誉", "安且有名")])
f.t(380, 318, "让他在靶上分高下，就不必在战场上分", 9, LG)
f.t(380, 346, "天子养诸侯而兵不用", 10, BR)
f.concl("给竞争一个礼的容器")
f.save(FIG)

f = Fig("门口那三句话", "lj2612b-san-bu-ru")
for i, (a, c) in enumerate([("贲军之将", "无勇"), ("亡国之大夫", "不忠无智"), ("与为人后", "贪财")]):
    y = 160 + i * 58
    f.rect(100, y, 200, 44, stroke=BR, fill=P, lw=0.9)
    f.t(200, y + 28, a, 8.6, INK)
    f.t(330, y + 28, "不入 · " + c, 8.6, LG)
f.line(470, 160, 470, 300, LINE, 0.8)
f.t(560, 210, "去者半", 10, OCH)
f.t(560, 236, "入者半", 10, OCH)
f.t(380, 356, "不点名，不驱逐，只把标准念一遍", 9, LG)
f.concl("只把门框立在那里")
f.save(FIG)

f = Fig("两遍「者不」：一面镜子", "lj2613b-liang-ju-zhi")
f.rect(70, 160, 300, 100, stroke=BR, fill=P, lw=0.9)
f.t(220, 186, "第一遍", 8.6, OCH)
f.t(220, 210, "幼壮孝弟 · 耆耋好礼", 8, INK)
f.t(220, 232, "不从流俗 · 修身以俟死", 8, INK)
f.t(220, 252, "去者半，处者半", 8.6, OCH)
f.rect(390, 160, 300, 100, stroke=OCH, fill=P, lw=0.9)
f.t(540, 186, "第二遍（弥精）", 8.6, OCH)
f.t(540, 210, "好学不倦 · 好礼不变", 8, INK)
f.t(540, 232, "旄期称道不乱", 8, INK)
f.t(540, 252, "盖有存者", 8.6, OCH)
f.t(380, 306, "人不减于驱逐，而减于自问", 9.5, LG)
f.concl("它不判你，它让你自己照")
f.save(FIG)

f = Fig("靶是公的，鹄是私的", "lj2614b-yi-yu-she")
f.ring(380, 195, 52, BR, 1.0)
f.ring(380, 195, 26, OCH, 1.0)
f.dot(380, 195, 5, OCH)
for i, lab in enumerate(["父鹄", "子鹄", "君鹄", "臣鹄"]):
    x = 140 + i * 160
    f.t(x, 290, lab, 9, INK)
    f.line(x, 300, 380, 248, LINE, 0.7)
f.t(380, 340, "中之则成人，不中之则不成人", 9.5, OCH)
f.concl("同一支箭，赌的是各人的身份")
f.save(FIG)

f = Fig("泽与射宫：两处场地，两道关", "lj2615b-ze-yu-she-gong")
f.rect(110, 175, 220, 86, stroke=BR, fill=P, lw=0.9)
f.t(220, 208, "泽宫", 10, INK)
f.t(220, 234, "试武 · 择士", 8, LG)
f.arr(340, 218, 420, 218, OCH, 1.0)
f.rect(430, 175, 220, 86, stroke=BR, fill=P, lw=0.9)
f.t(540, 208, "射宫", 10, INK)
f.t(540, 234, "比礼乐 · 课中否", 8, LG)
f.t(380, 306, "有庆者先进爵，有让者先削地", 9.5, OCH)
f.t(380, 336, "赏先赏轻的，罚先罚轻的", 9.5, INK)
f.concl("给人留余地，也给自己留余地")
f.save(FIG)

f = Fig("先射六箭，再喂奶", "lj2616b-liu-shi-yong-gu")
f.dot(230, 200, 9, INK)
f.line(230, 210, 230, 268, INK, 1.2)
import math
for dx, dy in [(-1, -0.7), (1, -0.7), (-1, 0.7), (1, 0.7), (0, -1), (0, 1)]:
    f.line(230, 198, 230 + dx * 150, 198 + dy * 96, OCH, 0.8)
    f.dot(230 + dx * 150, 198 + dy * 96, 3.2, OCH)
f.t(600, 190, "天地四方", 10, INK)
f.t(600, 216, "男子之所有事", 8.4, LG)
f.t(600, 252, "先有志", 9, OCH)
f.t(600, 274, "然后用穀", 9, OCH)
f.t(380, 356, "桑弧蓬矢，取其质", 9, LG)
f.concl("志要立得大，器要守得朴")
f.save(FIG)

f = Fig("输了，只能怪自己", "lj2617b-fan-qiu-zhu-ji")
row(f, [("己正", "而后发"), ("发而不中", "不怨胜己")])
f.t(380, 318, "反求诸己而已矣", 11, OCH)
f.t(380, 348, "目标同一个，距离一样，弓自备", 9, LG)
f.concl("争而不失礼，斯为君子之争")
f.save(FIG)

f = Fig("耳 · 手 · 眼：三件事同时", "lj2618b-xun-sheng-ci-yang")
row(f, [("耳", "听乐节"), ("手", "循声而发"), ("眼", "不失正鹄")])
f.t(380, 318, "求中以辞爵者，辞养也", 10, OCH)
f.t(380, 346, "我不老不病，无功不敢受养", 9, LG)
f.concl("能中而不受其报")
f.save(FIG)

print("figs ok")
