# -*- coding: utf-8 -*-
"""v0.1.332 燕义 图二·义理图 6 幅（760×540）。"""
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

f = Fig("庶子官：四件事", "lj2619b-guan-yu-cui")
row(f, [("戒令", "掌其戒法政令"), ("教治", "教学与治身"), ("别其等", "贵贱之等"), ("正其位", "朝位")], h=86)
f.t(380, 312, "庶子者，众子也，非妾生之子", 9.5, BR)
f.t(380, 340, "適子众多，故众谓之庶", 8.5, LG)
f.concl("先得有人管住最年轻的那几位")
f.save(FIG)

f = Fig("三种情形，三种办法", "lj2620b-zhi-yu-tai-zi")
items = [("大事", "率国子致於大子，唯所用之", BR), ("甲兵", "授车甲，合卒伍，以军法治，司马弗正", BR), ("常政", "国子存游卒，不干其事", OCH)]
for i, (a, c, col) in enumerate(items):
    y = 140 + i * 62
    f.rect(90, y, 420, 48, stroke=col, fill=P, lw=0.9)
    f.t(130, y + 30, a, 9, INK)
    f.t(320, y + 30, c, 8.2, LG)
f.t(620, 170, "春合诸学", 9, INK)
f.t(620, 196, "秋合诸射", 9, INK)
f.t(620, 226, "考其艺而进退之", 8, LG)
f.t(380, 348, "不役之，而后能用之", 10, OCH)
f.concl("不役之，而后能用之")
f.save(FIG)

f = Fig("排位先于敬酒", "lj2621b-ding-wei-yu-te-li")
f.rect(120, 170, 320, 46, stroke=BR, fill=P, lw=0.9)
f.t(280, 200, "君　南乡特立", 10, INK)
f.t(280, 250, "尔卿 → 卿西面北上", 8.6, LG)
f.t(280, 276, "尔大夫 → 大夫少进", 8.6, LG)
f.t(280, 304, "定位也", 9, OCH)
f.line(480, 165, 480, 320, LINE, 0.8)
f.t(590, 220, "莫敢適", 10, OCH)
f.t(590, 244, "无人并肩", 8, LG)
f.concl("先把上下变成看得见的一件事")
f.save(FIG)

f = Fig("两个不敢，一级台阶", "lj2622b-xian-zhu-yu-yuan-xian")
f.rect(70, 165, 250, 90, stroke=BR, fill=P, lw=0.9)
f.t(195, 196, "臣不敢亢礼", 8.8, INK)
f.t(195, 222, "宰夫为献主", 8.2, LG)
f.rect(440, 165, 260, 90, stroke=BR, fill=P, lw=0.9)
f.t(570, 196, "君不以公卿为宾", 8.8, INK)
f.t(570, 222, "以大夫为宾，远嫌", 8.2, LG)
f.t(380, 300, "宾入中庭，君降一等而揖之", 9.5, OCH)
f.t(380, 328, "君仍在上，却愿意下来一级", 9.5, INK)
f.concl("礼的公平，往往就在这一等里")
f.save(FIG)

f = Fig("礼无不答：上位者不白拿", "lj2623b-da-bai-yu-shi-yi")
f.rect(90, 170, 200, 86, stroke=BR, fill=P, lw=0.9)
f.t(190, 202, "臣", 10, INK)
f.t(190, 228, "竭力立功", 8, LG)
f.arr(300, 212, 400, 212, OCH, 1.0)
f.t(350, 196, "报", 7.6, OCH)
f.rect(410, 170, 260, 86, stroke=OCH, fill=P, lw=0.9)
f.t(540, 202, "君", 10, INK)
f.t(540, 228, "爵禄 · 明正道 · 取什一", 7.6, LG)
f.t(380, 300, "上用足而下不匮，上下和亲而不相怨", 8.4, LG)
f.t(380, 330, "和宁，礼之用也", 10, OCH)
f.concl("一场酒的道理，变成一国的税法")
f.save(FIG)

f = Fig("席 · 献 · 俎豆", "lj2624b-xi-xian-zu-dou")
row(f, [("席", "以次而坐"), ("献", "以序而进"), ("俎豆", "皆有等差")], h=86)
f.t(380, 312, "上卿 → 小卿 → 大夫 → 士 → 庶子", 9, INK)
f.t(380, 340, "礼从不宣布等级，只安排座位与盘数", 8.6, LG)
f.concl("把最低的一档，郑重写进首尾")
f.save(FIG)

print("figs ok")
