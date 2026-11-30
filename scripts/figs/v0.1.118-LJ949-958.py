# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 949b 先看后献
f = Fig("省在其先　献在其后", "lj949b-xian-kan-hou-shou")
for i, (nm, sub) in enumerate((("省醴", "亲视"), ("省具", "亲视"), ("献醴", "亲献"))):
    x = 130 + i * 180
    f.rect(x, 160, 140, 92, stroke=(BR if i == 2 else INK), lw=(1.2 if i == 2 else 1.0))
    f.t(x + 70, 188, nm, size=11, color=(BR if i == 2 else INK))
    f.t(x + 70, 216, sub, size=9, color=LG)
    if i < 2:
        f.arr(x + 148, 206, x + 172, 206, color=BR, lw=1.0)
f.t(130, 292, "中间不经他人之手", size=9, color=OCH, anchor='start')
f.t(130, 318, "礼的链条因此闭合", size=9, color=LG, anchor='start')
f.concl("亲手验过的，才配亲手献上。")
f.save(OUT)

# 950b 声先于人
f = Fig("声在人前", "lj950b-yi-yue-na-zhi")
f.ring(300, 210, 14, BR, 1.3)
f.t(300, 186, "人", size=10, color=BR)
for i in range(4):
    f.path(f"M340 {210 - 26 - i * 4} Q{380 + i * 6} {210 - 40 - i * 8} {412 + i * 10} {210 - 30 - i * 6}", stroke=OCH, lw=1.0)
    f.path(f"M340 {210 + 26 + i * 4} Q{380 + i * 6} {210 + 40 + i * 8} {412 + i * 10} {210 + 30 + i * 6}", stroke=OCH, lw=1.0)
f.t(470, 124, "乐在前", size=9, color=OCH)
f.arr(430, 210, 520, 210, color=BR, lw=1.2)
f.rect(530, 180, 120, 60, stroke=LINE, lw=1.0)
f.t(590, 216, "入门", size=10)
f.t(130, 150, "纳：引导，不是推", size=9, color=LG, anchor='start')
f.t(130, 300, "客人未到，声音先到", size=9, color=OCH, anchor='start')
f.concl("最好的引领，被引领的人不觉得被牵引。")
f.save(OUT)

# 951b 退一步
f = Fig("退一步", "lj951b-xian-li-er-tui")
f.line(110, 160, 420, 160, color=INK, lw=1.3)
f.t(130, 148, "上位：待", size=9, color=LG, anchor='start')
f.line(110, 250, 420, 250, color=BR, lw=1.3)
f.t(130, 238, "酌位：做", size=9, color=BR, anchor='start')
f.arr(300, 168, 300, 242, color=BR, lw=1.2)
f.t(340, 208, "退", size=11, color=BR)
f.rect(470, 176, 150, 60, stroke=LINE, lw=1.0)
f.t(545, 212, "受献者", size=10)
f.arr(430, 206, 464, 206, color=BR, lw=1.0)
f.t(130, 292, "让出正位，去做该做的事", size=9, color=OCH, anchor='start')
f.t(130, 318, "尊卑不在站处，在肯往哪走", size=9, color=LG, anchor='start')
f.concl("尊者退一步，礼才进一层。")
f.save(OUT)

# 952b 声上人下
f = Fig("声上　人下", "lj952b-sheng-shang-cheng-xia")
f.rect(150, 120, 460, 70, stroke=INK, lw=1.0)
f.t(380, 146, "堂上：工登歌", size=10)
f.t(380, 170, "《清庙》·祀文王", size=9, color=OCH)
f.rect(230, 246, 300, 70, stroke=BR, lw=1.2)
f.t(380, 272, "阶下：三老五更就席", size=10, color=BR)
f.t(380, 296, "坐而听，不必起身", size=9, color=LG)
f.t(140, 230, "歌者上、听者下：体谅朝被敬者那边让", size=9, color=LG, anchor='start')
f.concl("对老者最大的款待，是让这件事显得郑重。")
f.save(OUT)

# 953b 语以成之
f = Fig("三柱一梁", "lj953b-yu-cheng-qi-yi")
f.line(120, 170, 640, 170, color=BR, lw=1.8)
f.t(380, 148, "成", size=11, color=BR)
for i, lab in enumerate(("父子", "君臣", "长幼")):
    x = 180 + i * 170
    f.line(x, 178, x, 300, color=INK, lw=1.2)
    f.t(x, 322, lab, size=10)
f.t(120, 132, "歌（声）→ 语（义）", size=9, color=LG, anchor='start')
f.t(120, 348 - 6, "旅酬之时说话，话才落得进去", size=9, color=OCH, anchor='start')
f.concl("把关系说清，一场礼才算成。")
f.save(OUT)

# 954b 达神兴德
f = Fig("上达　下兴", "lj954b-you-shen-you-de")
f.t(380, 128, "天：授命有神", size=10, color=BR)
f.line(150, 140, 610, 140, color=LINE, lw=1.0)
f.rect(260, 186, 240, 74, stroke=INK, lw=1.1)
f.t(380, 212, "乐舞", size=11)
f.t(380, 238, "《象》《大武》", size=9, color=OCH)
f.line(150, 300, 610, 300, color=LINE, lw=1.0)
f.t(380, 326, "人：兴起有德", size=10, color=BR)
f.arr(380, 176, 380, 146, color=BR, lw=1.1)
f.arr(380, 266, 380, 296, color=OCH, lw=1.1)
f.t(410, 166, "达", size=9, color=BR, anchor='start')
f.t(410, 288, "兴", size=9, color=OCH, anchor='start')
f.concl("讲道理到不了的地方，乐舞到得了。")
f.save(OUT)

# 955b 上下之义行
f = Fig("义自上而下行", "lj955b-shang-xia-zhi-yi")
f.line(380, 130, 380, 250, color=BR, lw=1.6)
f.t(380, 112, "君（上）", size=10, color=BR)
for i in range(5):
    f.dot(380 - 26 + i * 13, 268, 3.4, INK)
    f.dot(380 - 26 + i * 13, 296, 3.4, INK)
f.line(330, 282, 430, 282, color=LINE, lw=0.8, dash="4 4")
f.t(380, 320, "众（下）", size=10, color=LG)
f.arr(380, 250, 380, 262, color=BR, lw=1.0)
f.t(470, 200, "位定", size=9, color=BR, anchor='start')
f.t(470, 226, "等明", size=9, color=OCH, anchor='start')
f.t(470, 252, "义行", size=9, color=INK, anchor='start')
f.concl("礼成不成，看义有没有走起来。")
f.save(OUT)

# 956b 阕而不骤
f = Fig("疏而后止", "lj956b-que-er-bu-zhu")
f.line(110, 250, 650, 250, color=INK, lw=1.2)
xs = (150, 210, 270, 350, 450, 560)
for i, x in enumerate(xs):
    f.line(x, 200 + i * 6, x, 250, color=(BR if i == 0 else LINE), lw=(1.8 if i == 0 else 1.2))
f.t(150, 186, "有节之乐", size=9, color=BR)
f.t(560, 194, "无筭·渐疏", size=9, color=LG)
f.ring(620, 250, 8, OCH, 1.2)
f.t(620, 276, "告", size=10, color=OCH)
f.t(110, 306, "不设限处，须有一个喊停的人", size=9, color=OCH, anchor='start')
f.t(110, 330, "享者不监，监者不享", size=9, color=LG, anchor='start')
f.concl("把「放开」也排进程序，才叫礼。")
f.save(OUT)

# 957b 反国照做
f = Fig("一处示范　多处复制", "lj957b-fan-guo-yang-lao")
f.rect(300, 160, 160, 80, stroke=BR, lw=1.3)
f.t(380, 188, "东序", size=11, color=BR)
f.t(380, 214, "样板", size=9, color=LG)
for i, (x, y) in enumerate(((140, 130), (600, 130), (150, 290), (600, 290))):
    f.rect(x - 26, y - 22, 56, 44, stroke=INK, lw=1.0)
    f.t(x, y + 6, "国", size=10)
    f.arr(380, 200, x, y, color=LINE, lw=0.8)
f.t(380, 320, "诸侯归国，群吏归乡", size=9, color=LG)
f.concl("一句口，礼走遍天下。")
f.save(OUT)

# 958b 仁为礼之收
f = Fig("礼一点　仁一线", "lj958b-ren-xin-ke-zhong")
f.path("M130 300 Q300 120 500 190", stroke=LINE, lw=1.0)
f.dot(130, 300, 6, OCH)
f.t(130, 322, "礼：一日", size=9, color=OCH)
f.dot(500, 190, 6, BR)
f.t(500, 172, "仁：常年", size=9, color=BR)
f.arr(500, 196, 640, 214, color=BR, lw=1.0)
f.t(600, 238, "推及诸侯州里", size=9, color=BR)
f.line(130, 348, 650, 348, color=LINE, lw=0.8, dash="4 4")
f.concl("仁不到别人身上，不算完成。")
f.save(OUT)

print("done")
