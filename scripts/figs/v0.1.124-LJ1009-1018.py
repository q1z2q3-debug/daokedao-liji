# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 1009b 四段
f = Fig("四段　一理", "lj1009b-si-duan-zhi-shu")
segs = (("一", "发叹"), ("二", "礼之急"), ("三", "礼之所起"), ("四", "正叹意"))
for i, (a, b) in enumerate(segs):
    x = 150 + i * 148
    f.rect(x - 62, 140, 124, 56, stroke=(BR if i == 2 else INK), lw=(1.3 if i == 2 else 1.0))
    f.t(x, 168, a, size=11, color=(BR if i == 2 else LG))
    f.t(x, 188, b, size=8, color=LG)
f.path("M88 226 Q380 262 672 226", stroke=BR, lw=1.1)
f.t(380, 276, "叹 → 急 → 起 → 叹：首尾相呼", size=9, color=BR)
f.t(380, 312, "壳是叹，核是理", size=9, color=LG)
f.t(380, 348, "说得最细处，即最想让人懂处", size=9, color=BR)
f.concl("读懂结构，才知哪句是壳。")
f.save(OUT)

# 1010b 舍鲁何适
f = Fig("周　与　鲁", "lj1010b-she-lu-he-shi")
f.rect(180, 120, 170, 70, stroke=INK, lw=1.0, dash="6 4")
f.t(265, 148, "周道", size=11)
f.t(265, 172, "幽、厉伤之", size=9, color=LG)
f.rect(420, 120, 170, 70, stroke=BR, lw=1.2)
f.t(505, 148, "鲁", size=12, color=BR)
f.t(505, 172, "尚愈（胜于他国）", size=9, color=BR)
f.t(380, 218, "舍此何适：无路可走的最后一选", size=9, color=LG)
f.line(120, 250, 640, 250, color=LINE, lw=0.9)
f.t(380, 280, "归因到人，才有责可问", size=9, color=BR)
f.t(380, 312, "「较好」是无奈之词", size=9, color=LG)
f.t(380, 348, "礼不长在空中，它长在政上", size=9, color=OCH)
f.concl("叹的不是周亡，是礼亡。")
f.save(OUT)

# 1011b 郊禘
f = Fig("郊　禘　非礼", "lj1011b-zhou-gong-qi-shuai")
f.rect(150, 110, 150, 60, stroke=INK, lw=1.0)
f.t(225, 136, "郊", size=12)
f.t(225, 158, "祭天", size=8, color=LG)
f.rect(320, 110, 150, 60, stroke=INK, lw=1.0)
f.t(395, 136, "禘", size=12)
f.t(395, 158, "祭始祖", size=8, color=LG)
del_target = None
f.t(380, 196, "本天子之礼，鲁以诸侯行之", size=9, color=OCH)
for i, nm in enumerate(("牛口伤", "鼠食角", "四卜不从")):
    x = 210 + i * 170
    f.dot(x - 52, 238, 2.6, OCH)
    f.t(x, 242, nm, size=9, color=LG)
f.t(380, 340, "失礼则天示警：当时的证据学", size=9, color=BR)
f.concl("礼之亡，先从「不该做的做了」开始。")
f.save(OUT)

# 1012b 三郊
f = Fig("三个郊　三条据", "lj1012b-san-jiao-zhi-bie")
rows = (("杞郊禹", "血统·夏后", "正"), ("宋郊契", "血统·殷后", "正"), ("鲁郊", "特许·周公", "失分"))
for i, (a, b, c) in enumerate(rows):
    y = 120 + i * 62
    f.rect(150, y, 200, 46, stroke=(BR if i == 2 else INK), lw=(1.2 if i == 2 else 1.0))
    f.t(250, y + 28, a, size=10, color=(BR if i == 2 else INK))
    f.t(370, y + 28, b, size=8, color=LG, anchor='start')
    f.t(560, y + 28, c, size=10, color=(OCH if i == 2 else BR))
f.t(380, 316, "鲧、冥德薄 → 改配禹、契", size=9, color=LG)
f.t(380, 348, "配享之选，终以德为准", size=9, color=BR)
f.concl("同样行为，不同资格，不同评价。")
f.save(OUT)

# 1013b 祭与权
f = Fig("所祭　即所治", "lj1013b-ji-yu-quan")
f.line(110, 180, 650, 180, color=BR, lw=1.2)
f.t(380, 164, "天子 — 天地", size=10, color=BR)
f.t(380, 202, "诸侯 — 社稷", size=10, color=LG)
f.rect(240, 230, 120, 50, stroke=BR, lw=1.0)
f.t(300, 260, "社·土", size=9, color=BR)
f.rect(400, 230, 120, 50, stroke=INK, lw=1.0)
f.t(460, 260, "稷·谷", size=9)
f.t(380, 306, "统辖广狭，即祭祀大小", size=9, color=LG)
f.t(380, 340, "象征不可分享", size=9, color=BR)
f.t(380, 372, "无名分之例外，即是僭", size=9, color=OCH)
f.concl("祭祀的规模，是权力的度量。")
f.save(OUT)

# 1014b 大假
f = Fig("善尽　恶来", "lj1014b-da-jia-zhi-ji")
chain = ("承天之祜", "合莫", "大祥", "大假")
for i, nm in enumerate(chain):
    x = 150 + i * 148
    f.rect(x - 60, 120, 120, 44, stroke=(BR if i == 3 else INK), lw=(1.3 if i == 3 else 1.0))
    f.t(x, 148, nm, size=9, color=(BR if i == 3 else INK))
    if i < 3:
        f.arr(x + 64, 142, x + 80, 142, color=LINE, lw=0.8)
f.path("M150 200 L250 200 L250 236 L560 236 L560 200 L630 200", stroke=LINE, lw=1.0)
f.t(380, 258, "善写到极点，是为让恶跌得更狠", size=9, color=BR)
f.t(380, 294, "注：将言今不然", size=9, color=LG)
f.t(380, 330, "要让人看见坏，先让他看见最好", size=9, color=OCH)
f.concl("注家读文，读的是转折处。")
f.save(OUT)

# 1015b 幽国
f = Fig("公器　私家", "lj1015b-you-guo")
f.rect(150, 120, 170, 80, stroke=BR, lw=1.1)
f.t(235, 150, "祝嘏辞说", size=10, color=BR)
f.t(235, 172, "当用于国", size=8, color=LG)
f.rect(420, 120, 170, 80, stroke=INK, lw=1.0)
f.t(505, 150, "宗祝巫史", size=10)
f.t(505, 172, "藏于其家", size=8, color=LG)
f.arr(322, 160, 414, 160, color=OCH, lw=1.0)
f.t(380, 216, "君不知有 → 幽（暗）", size=9, color=OCH)
f.t(380, 248, "今辞在，古说亡", size=9, color=LG)
f.t(380, 280, "君与大夫俱不明，是为国暗", size=9, color=BR)
f.t(380, 340, "礼成专家私产，即非国之礼", size=9, color=BR)
f.concl("判断礼之得失，先看它归谁。")
f.save(OUT)

# 1016b 器有年代
f = Fig("器之年代　用之资格", "lj1016b-qi-you-nian-dai")
for i, (nm, era) in enumerate((("醆", "夏"), ("斝", "殷"), ("爵", "周"))):
    x = 220 + i * 130
    f.ring(x, 150, 26, (BR if i < 2 else INK), 1.2)
    f.t(x, 156, nm, size=13, color=(BR if i < 2 else INK))
    f.t(x, 194, era, size=8, color=LG)
f.t(380, 232, "唯鲁与王者之后得用醆、斝", size=9, color=LG)
f.t(380, 262, "其余诸侯，用时王之器", size=9, color=LG)
f.line(130, 292, 630, 292, color=LINE, lw=0.9)
f.t(380, 320, "僣是逾分，不是叛逆", size=9, color=BR)
f.t(380, 350, "越要紧处，越见分寸", size=9, color=OCH)
f.concl("注释的价值，一半在限定。")
f.save(OUT)

# 1017b 名与力
f = Fig("名　与　力", "lj1017b-ming-yu-li")
f.rect(180, 130, 160, 100, stroke=BR, lw=1.2)
f.t(260, 160, "冕、弁", size=11, color=BR)
f.t(260, 186, "尊服", size=8, color=LG)
f.t(260, 210, "名", size=11, color=BR)
f.rect(420, 130, 160, 100, stroke=INK, lw=1.0)
f.t(500, 160, "兵、革", size=11)
f.t(500, 186, "武卫", size=8, color=LG)
f.t(500, 210, "力", size=11)
f.t(380, 262, "二者入私，君只剩位子", size=9, color=BR)
f.t(380, 296, "不必动手，收着就够了", size=9, color=LG)
f.t(380, 330, "威胁不必实行，在场即成立", size=9, color=OCH)
f.t(380, 366, "常态化的越界，比偶发更难治", size=9, color=BR)
f.concl("权 = 名 + 力。")
f.save(OUT)

# 1018b 四恶
f = Fig("四恶　由知及制", "lj1018b-si-e-zhi-zhong")
rows = (("幽国", "知·不明"), ("僣君", "名·逾分"), ("胁君", "力·被挟"), ("乱国", "制·俱败"))
for i, (a, b) in enumerate(rows):
    y = 112 + i * 58
    f.rect(170, y, 150, 42, stroke=(BR if i == 3 else INK), lw=(1.2 if i == 3 else 0.9))
    f.t(245, y + 28, a, size=10, color=(BR if i == 3 else INK))
    f.t(350, y + 28, b, size=8, color=LG, anchor='start')
f.arr(560, 120, 560, 330, color=BR, lw=1.0)
f.t(590, 220, "逐层加重", size=8, color=OCH, anchor='start')
f.t(380, 366, "批评的终点，不是某人之罪，是结构之败", size=9, color=BR)
f.concl("终之以乱国：四恶至此尽。")
f.save(OUT)

print("done")
