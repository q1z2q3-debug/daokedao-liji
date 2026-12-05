# -*- coding: utf-8 -*-
"""v0.1.328 冠义 图二·义理图 8 幅（760×540）。"""
import sys
S = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, S)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 1 人—礼义—三始
f = Fig("人之所以为人，在礼义", "lj2574b-ren-zhi-wei-ren")
f.ring(380, 190, 46, OCH, 1.2)
f.t(380, 198, "人", 17, OCH)
f.t(380, 130, "人禽之辨：不在才智，在礼义", 10, BR)
for i, lab in enumerate(["正容体", "齐颜色", "顺辞令"]):
    x = 170 + i * 210
    f.line(x, 300, 360 + i * 20, 236, LG, 0.9)
    f.ring(x, 300, 4, LG)
    f.t(x, 322, lab, 10, INK)
f.t(380, 356, "三件最日常的事，没有一件需要天赋", 9, LG)
f.t(380, 382, "都由日日自律而来", 9, BR)
f.concl("人先站正，才谈得上成才")
f.save(FIG)

# 2 三始生三行
f = Fig("一身之仪，长出三重人伦", "lj2575b-san-shi-sheng-san-xing")
f.rect(80, 120, 200, 90, stroke=BR, fill=P, lw=1.0)
f.t(180, 152, "三始", 12, BR)
f.t(180, 178, "容体 · 颜色 · 辞令", 8.5, LG)
f.rect(480, 120, 200, 90, stroke=OCH, fill=P, lw=1.0)
f.t(580, 152, "三行", 12, OCH)
f.t(580, 178, "正 · 亲 · 和", 8.5, LG)
f.arr(288, 165, 472, 165, BR, 1.2)
f.t(380, 150, "以正君臣", 8, LG)
f.t(380, 182, "亲父子 · 和长幼", 8, LG)
f.t(380, 250, "礼义备 → 礼义立", 10, INK)
f.t(380, 280, "备在己身，立在关系", 9, LG)
f.t(380, 320, "正靠仪，亲靠情，和靠辞", 9, BR)
f.concl("人伦不是制度定的，是面对面接出来的")
f.save(FIG)

# 3 冠→服→三始
f = Fig("冠而后服备，服备而后三始", "lj2576b-fu-bei-er-hou-san-shi")
for i, (a, c) in enumerate([("冠", "礼之始"), ("服备", "礼服周备"), ("三始", "正齐顺")]):
    x = 140 + i * 240
    f.rect(x - 70, 160, 140, 84, stroke=(OCH if i == 0 else BR), fill=P, lw=1.0)
    f.t(x, 194, a, 13, (OCH if i == 0 else INK))
    f.t(x, 220, c, 8.5, LG)
    if i < 2:
        f.arr(x + 76, 202, x + 158, 202, BR, 1.0)
f.t(380, 280, "童子之服：采衣、总角——未可求以三始", 9, LG)
f.t(380, 316, "不是先有心再有仪，是先有仪，心才跟上来", 10, INK)
f.t(380, 344, "时位未到，教也接不住", 9, BR)
f.concl("先有仪，心才跟上来")
f.save(FIG)

# 4 敬→重→本
f = Fig("敬冠事 → 重礼 → 为国本", "lj2577b-shi-ri-shi-bin")
for i, (a, c) in enumerate([("筮日筮宾", "以蓍问之"), ("敬冠事", "把小事当大事"), ("重礼", "礼因敬而重"), ("为国本", "国以礼为本")]):
    x = 110 + i * 190
    f.rect(x - 78, 190, 156, 86, stroke=(OCH if i == 3 else BR), fill=P, lw=1.0)
    f.t(x, 226, a, 11, (OCH if i == 3 else INK))
    f.t(x, 252, c, 8, LG)
    if i < 3:
        f.arr(x + 84, 233, x + 104, 233, BR, 0.9)
f.t(380, 150, "明明是自家的事，偏去问蓍草", 9, BR)
f.t(380, 310, "连日子和客人都要问——给这件事定分量", 9, LG)
f.t(380, 340, "反向看：把成人礼当儿戏的地方，礼就是空的", 9, LG)
f.concl("用最郑重的办法，办最小的事")
f.save(FIG)

# 5 阼与客位
f = Fig("适子冠于阼，庶子冠于房户外", "lj2578b-zuo-yu-zuo")
f.line(70, 330, 690, 330, BR, 1.0)
f.rect(70, 280, 180, 50, stroke=BR, fill=P, lw=1.0)
f.t(160, 310, "阼：主人接宾之阶", 8.5, LG)
f.rect(250, 232, 180, 50, stroke=OCH, fill=P, lw=1.0)
f.t(340, 262, "适子冠于此", 10, OCH)
f.rect(470, 280, 200, 50, stroke=LG, fill=P, lw=1.0)
f.t(570, 310, "房户外：庶子", 8.5, LG)
f.t(340, 210, "著代：著者显明，代者代父", 9, BR)
f.t(380, 370, "礼不说谁尊谁卑，只安排你站哪儿", 10, INK)
f.t(380, 396, "站上去，名分自己就出来了", 9, LG)
f.concl("名分不是宣布的，是站出来的")
f.save(FIG)

# 6 三加
f = Fig("三加弥尊：一顶比一顶尊", "lj2579b-san-jia-mi-zun")
for i, (a, c) in enumerate([("缁布冠", "不忘本"), ("皮弁", "能任事"), ("爵弁", "通神明")]):
    x = 150 + i * 200
    y = 300 - i * 56
    f.rect(x - 76, y, 152, 56, stroke=BR, fill=P, lw=1.0)
    f.t(x, y + 24, a, 11, INK)
    f.t(x, y + 44, c, 8.5, OCH)
    f.t(x, y - 12, ["初加", "次加", "三加"][i], 8, LG)
f.line(70, 380, 690, 380, LG, 0.8)
f.t(380, 404, "爵弁以上，诸侯四加玄冕，天子五加衮冕", 9, LG)
f.concl("加的不是帽子，是分量")
f.save(FIG)

# 7 名与字
f = Fig("已冠而字之：名字一换，分寸全变", "lj2580b-zi-yu-jian")
f.rect(90, 150, 160, 90, stroke=LG, fill=P, lw=1.0)
f.t(170, 184, "未冠称名", 10, LG)
f.t(170, 208, "名，父母所命", 8, LG)
f.rect(510, 150, 160, 90, stroke=OCH, fill=P, lw=1.0)
f.t(590, 184, "既冠称字", 10, OCH)
f.t(590, 208, "字，所以相尊", 8, LG)
f.arr(258, 195, 502, 195, BR, 1.2)
for i, lab in enumerate(["见母，母拜", "兄弟拜之", "奠挚于君", "见乡先生"]):
    x = 130 + i * 170
    f.t(x, 290, lab, 8.0, INK)
f.t(380, 330, "拜的不是儿子，是那个成人", 10, BR)
f.t(380, 356, "礼越重，手越收——见君奠挚不亲授", 9, LG)
f.concl("拜的不是儿子，是那个成人")
f.save(FIG)

# 8 四责与庙
f = Fig("成人是一张账单", "lj2581b-cheng-ren-zhi-ze")
for i, lab in enumerate(["为人子", "为人弟", "为人臣", "为人少者"]):
    x = 120 + i * 160
    f.rect(x - 60, 150, 120, 64, stroke=BR, fill=P, lw=1.0)
    f.t(x, 188, lab, 9.5, INK)
f.t(380, 132, "将责成人礼焉：名分一到，账就来", 9.5, OCH)
f.t(380, 250, "孝 · 弟 · 忠 · 顺 之行立", 10, INK)
f.t(380, 280, "而后可以为人 → 而后可以治人", 10, BR)
f.t(380, 330, "行之于庙：不敢擅重事，自卑而尊先祖", 9, LG)
f.concl("成人不是礼物，是账单")
f.save(FIG)

print("figs ok")
