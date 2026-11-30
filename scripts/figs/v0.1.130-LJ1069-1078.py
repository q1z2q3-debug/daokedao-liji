# -*- coding: utf-8 -*-
# v0.1.130 LJ1069–LJ1078 图二·义理图
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1069b():
    f = Fig("五动作·四有", "lj1069b-wu-bu")
    xs = [100, 205, 310, 415, 520]
    names = ["问", "列", "埋", "宣", "设"]
    notes = ["卜筮", "祭祀之位", "瘗缯", "祝嘏辞说", "制度"]
    for i, x in enumerate(xs):
        f.rect(x, 108, 92, 92)
        f.t(x + 46, 142, names[i], size=15)
        f.t(x + 46, 172, notes[i], size=9, color=LG)
        if i < 4:
            f.arr(x + 92, 154, xs[i + 1], 154, color=LG, lw=0.8)
    f.line(100, 300, 660, 300, color=BR, lw=1.0)
    pts = [(120, "国有礼"), (270, "官有御"), (430, "事有职"), (600, "礼有序")]
    for x, s in pts:
        f.dot(x, 300, r=3)
        f.t(x, 328, s, size=10)
    f.dot(660, 300, r=4, color=OCH)
    f.t(660, 350, "制度", size=11, color=OCH)
    f.t(380, 250, "四「有」递进，制度居末不居首", size=10, color=LG)
    f.concl("五步由问至设，制度最后才立起来")
    return f

def f1070b():
    f = Fig("上礼下民", "lj1070b-shang-xia-zhi-ge")
    f.rect(190, 104, 380, 46)
    f.t(380, 133, "礼在上", size=13)
    f.line(380, 150, 380, 330, color=BR, lw=1.0, dash=[6, 5])
    f.gap(380, 200, 380, 264, half=9)
    f.t(400, 240, "不信则不达", size=11, color=OCH, anchor="start")
    f.rect(190, 330, 380, 46)
    f.t(380, 359, "民在下", size=13)
    f.concl("礼最大的危险不是被反对，是被架空")
    return f

def f1071b():
    f = Fig("五祭之用", "lj1071b-wu-ji-zhi-yong")
    f.t(380, 100, "天子至尊，犹行臣礼以事天", size=10, color=BR)
    xs = [62, 192, 322, 452, 582]
    top = ["郊", "社", "庙", "川", "祀"]
    low = ["祭帝", "祀社", "祖庙", "山川", "五祀"]
    res = ["定天位", "列地利", "本仁", "傧鬼神", "本事"]
    for i, x in enumerate(xs):
        kol = OCH if i == 4 else BR
        f.rect(x, 124, 110, 108, stroke=kol)
        f.t(x + 55, 168, top[i], size=20, color=INK)
        f.t(x + 55, 204, low[i], size=9, color=LG)
        f.t(x + 55, 262, res[i], size=11)
    f.line(62, 292, 692, 292, color=OCH, lw=1.0, dash=[7, 5])
    f.t(380, 316, "达于下", size=10, color=OCH)
    f.concl("至尊者先低头，下面的人才肯抬头看礼")
    return f

def f1072b():
    f = Fig("王中心无为", "lj1072b-zhong-xin-wu-wei")
    f.rect(320, 230, 120, 84, stroke=OCH, lw=1.4)
    f.t(380, 268, "王", size=16)
    f.t(380, 294, "中心无为", size=9, color=LG)
    boxes = [(105, 110, "庙", "宗祝"), (530, 110, "朝", "三公"),
             (105, 330, "学", "三老"), (530, 330, "左右", "巫史·卜筮·瞽侑")]
    for x, y, a, b in boxes:
        f.rect(x, y, 125, 62)
        f.t(x + 62, y + 26, a, size=13)
        f.t(x + 62, y + 46, b, size=9, color=LG)
    f.arr(320, 250, 230, 200, color=LG, lw=0.8)
    f.arr(440, 250, 530, 200, color=LG, lw=0.8)
    f.arr(320, 288, 230, 330, color=LG, lw=0.8)
    f.arr(440, 288, 530, 330, color=LG, lw=0.8)
    f.t(380, 380, "委于人，故中心无为；守至正，故不可妄动", size=10, color=BR)
    f.concl("无为不是不管事，是每件事都交给了对的人")
    return f

def f1073b():
    f = Fig("四行四应", "lj1073b-si-ying")
    f.line(100, 108, 100, 400, color=BR, lw=1.2)
    rows = [(136, "行于郊", "百神受职"), (216, "行于社", "百货可极"),
            (296, "行于祖庙", "孝慈服"), (376, "行于五祀", "正法则")]
    for i, (y, a, b) in enumerate(rows):
        f.line(100, y, 600, y, color=BR, lw=1.0)
        f.t(118, y - 8, a, size=11, anchor="start")
        f.dot(600, y, r=4, color=OCH if i == 3 else INK)
        f.t(618, y + 4, b, size=11, anchor="start", color=OCH if i == 3 else INK)
    f.t(100, 422, "天守序·地用尽·人服行·法得正", size=10, color=LG, anchor="start")
    f.concl("礼不走空路，它每走一步都有回音")
    return f

def f1074b():
    f = Fig("礼之藏若城郭", "lj1074b-cheng-guo")
    f.rect(96, 112, 350, 292)
    f.rect(132, 146, 314, 258)
    f.rect(176, 188, 270, 208)
    f.t(280, 300, "人", size=20)
    f.t(280, 340, "居其中", size=9, color=LG)
    f.t(474, 146, "义之脩", size=12, anchor="start")
    f.t(474, 168, "脩犹节：裁掉过与不及", size=9, color=LG, anchor="start")
    f.t(474, 244, "礼之藏", size=12, anchor="start")
    f.t(474, 266, "藏若城郭：人在其中", size=9, color=LG, anchor="start")
    f.t(474, 340, "义修于外", size=12, anchor="start")
    f.t(474, 362, "礼藏于内", size=9, color=LG, anchor="start")
    f.concl("义在外面立节，礼在里面存底")
    return f

def f1075b():
    f = Fig("大一四步", "lj1075b-si-bu")
    f.ring(380, 128, 26, color=OCH, lw=1.4)
    f.t(380, 132, "大一", size=10, color=OCH)
    f.t(380, 218, "极大曰大，未分曰一", size=9, color=LG)
    xs = [90, 265, 440, 615]
    names = ["天地", "阴阳", "四时", "鬼神"]
    acts = ["分", "转", "变", "列"]
    notes = ["立尊卑", "贵左贵右", "四面之坐", "列鬼神之功"]
    for i, x in enumerate(xs):
        f.line(380, 154, x + 55, 246, color=BR, lw=0.9)
        f.rect(x, 246, 110, 66)
        f.t(x + 55, 272, names[i], size=13)
        f.t(x + 55, 292, notes[i], size=9, color=LG)
        f.t(x + 55, 226, acts[i], size=12, color=OCH)
    f.t(380, 388, "其降曰命　其官于天也（官犹法）", size=10, color=BR)
    f.concl("礼所效法的不只是结果，是这一整套生成方式")
    return f

def f1076b():
    f = Fig("令与义", "lj1076b-jiao-ling-yu-yi")
    f.line(380, 96, 380, 404, color=BR, lw=1.0, dash=[5, 5])
    f.rect(90, 112, 240, 42)
    f.t(210, 139, "下之则为教令", size=12)
    f.arr(210, 154, 210, 214, color=BR, lw=1.0)
    f.rect(130, 214, 180, 56)
    f.t(220, 246, "民", size=15)
    f.t(210, 300, "在外是令", size=10, color=LG)
    f.rect(452, 112, 150, 292)
    f.t(527, 148, "身", size=13)
    f.rect(492, 196, 70, 70, stroke=OCH, lw=1.3)
    f.t(527, 226, "义", size=18, color=OCH)
    f.t(527, 286, "居人身为义", size=9, color=LG)
    f.t(527, 312, "义由人出", size=9, color=LG)
    f.t(210, 356, "本于天·动而之地·列而之事", size=9, color=LG)
    f.t(210, 378, "变而从时·协于分艺", size=9, color=LG)
    f.concl("同一条礼：在外是教令，在内是人身的义")
    return f

def f1077b():
    f = Fig("大窦", "lj1077b-da-dou")
    f.t(380, 108, "礼义者，达天道顺人情之大窦", size=11, color=BR)
    f.rect(100, 148, 460, 236, stroke=BR, lw=2.6)
    f.rect(272, 268, 96, 66, stroke=OCH, lw=1.4)
    f.arr(64, 300, 704, 300, color=INK, lw=1.2)
    f.t(320, 352, "窦，孔穴也", size=10, color=OCH)
    f.t(120, 176, "肌肤之会、筋骸之束", size=9, color=LG, anchor="start")
    f.t(140, 316, "天道", size=10, color=LG)
    f.t(596, 316, "人情", size=10, color=LG, anchor="start")
    f.concl("礼不是一堵挡住人的墙，是一个让气流过去的孔")
    return f

def f1078b():
    f = Fig("先去其礼", "lj1078b-xian-qu-qi-li")
    f.line(100, 290, 680, 290, color=BR, lw=1.2)
    f.xmark(120, 290, s=7)
    f.t(120, 256, "去其礼", size=12, color=OCH)
    f.t(120, 320, "最早期", size=9, color=LG)
    f.dot(640, 290, r=4, color=INK)
    f.t(640, 250, "坏国·丧家·亡人", size=11)
    f.t(640, 320, "后事", size=9, color=LG)
    f.t(380, 262, "犹未出事", size=10, color=LG)
    f.arr(380, 300, 420, 300, color=LG, lw=0.8)
    f.t(380, 200, "圣人知其不可以已　愚者反圣人", size=10, color=BR)
    f.t(380, 380, "礼不可中断：一停，就全变", size=10, color=LG)
    f.concl("倒下的次序里，礼总是第一个被去掉")
    return f

for fn in (f1069b, f1070b, f1071b, f1072b, f1073b, f1074b, f1075b, f1076b, f1077b, f1078b):
    fn().save(OUT)
print("ok")
