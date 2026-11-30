# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 989b 礼与饮食
f = Fig("礼之所起　起于饮食", "lj989b-li-yu-yin-shi")
f.rect(300, 100, 160, 50, stroke=BR, lw=1.2)
f.t(380, 132, "礼", size=14, color=BR)
f.arr(380, 152, 380, 196, color=BR, lw=1.0)
f.rect(290, 200, 180, 56, stroke=INK, lw=1.0)
f.t(380, 226, "饮食", size=11)
f.t(380, 246, "祭祀之荐献", size=8, color=LG)
f.line(120, 292, 640, 292, color=LINE, lw=0.9)
f.t(250, 316, "人情之礼：起则远矣", size=9, color=LG)
f.t(520, 316, "祭祀之礼：始诸饮食", size=9, color=OCH)
f.t(380, 352, "敬须有物可落", size=9, color=BR)
f.t(380, 380, "先有物，后有敬", size=9, color=LG)
f.concl("谈文明，先从一顿饭谈起。")
f.save(OUT)

# 990b 质与敬
f = Fig("物质　心齐", "lj990b-zhi-er-you-jing")
f.rect(140, 120, 200, 240, stroke=OCH, lw=1.2, dash="6 4")
f.t(240, 152, "质略", size=11, color=OCH)
for i, nm in enumerate(("燔黍", "污尊", "抔饮", "蕢桴", "土鼓")):
    f.t(240, 186 + i * 30, nm, size=9, color=LG)
f.rect(420, 120, 200, 240, stroke=BR, lw=1.2)
f.t(520, 152, "齐敬", size=11, color=BR)
f.t(520, 190, "斋庄之心", size=9)
f.t(520, 222, "鬼神飨德", size=9, color=BR)
f.t(520, 254, "不飨味", size=9, color=BR)
f.t(520, 300, "犹若可以致其敬", size=8, color=OCH)
f.arr(360, 240, 412, 240, color=LINE, lw=0.9)
f.t(380, 396, "判准在心不在器", size=9, color=BR)
f.concl("礼的资格，从来不是器物给的。")
f.save(OUT)

# 991b 复而不复
f = Fig("复　与　不复", "lj991b-fu-bu-fu")
f.rect(150, 120, 180, 60, stroke=BR, lw=1.0)
f.t(240, 148, "升屋而号", size=9, color=BR)
f.t(240, 168, "皋某复", size=9, color=BR)
f.arr(240, 182, 240, 226, color=BR, lw=1.0)
f.rect(150, 230, 180, 56, stroke=INK, lw=1.0)
f.t(240, 254, "复魄", size=10)
f.t(240, 274, "招之使返", size=8, color=LG)
f.line(360, 258, 420, 258, color=LINE, lw=0.9)
f.rect(430, 230, 180, 56, stroke=LG, lw=1.0)
f.t(520, 254, "复而不复", size=10, color=LG)
f.t(520, 274, "然后浴含", size=8, color=LG)
f.t(380, 320, "尽力 → 认命：次序不可倒", size=9, color=BR)
f.t(380, 352, "礼在最后一刻，仍然先做尽", size=9, color=LG)
f.concl("先做尽，再放手。")
f.save(OUT)

# 992b 生熟并陈
f = Fig("腥　与　孰", "lj992b-sheng-shu-bing-chen")
f.rect(150, 130, 180, 90, stroke=INK, lw=1.0)
f.t(240, 162, "饭腥", size=11)
f.t(240, 188, "生稻之米", size=8, color=LG)
f.t(240, 208, "上古未有火化", size=8, color=LG)
f.rect(430, 130, 180, 90, stroke=OCH, lw=1.0)
f.t(520, 162, "苴孰", size=11, color=OCH)
f.t(520, 188, "苞裹熟肉", size=8)
f.t(520, 208, "法中古火化", size=8, color=LG)
f.arr(336, 175, 424, 175, color=LINE, lw=0.9)
f.t(380, 160, "并", size=8, color=LG)
f.t(380, 260, "含在前，遣奠在后", size=9, color=BR)
f.t(380, 292, "一口未竟，一口已知", size=9, color=LG)
f.t(380, 352, "文明在丧礼里露出两端", size=9, color=BR)
f.concl("未竟之事，最动人。")
f.save(OUT)

# 993b 降与上
f = Fig("体魄降　知气上", "lj993b-po-jiang-zhi-zai")
f.t(380, 108, "天", size=11, color=LG)
f.arr(380, 190, 380, 122, color=BR, lw=1.1)
f.line(100, 200, 660, 200, color=INK, lw=1.2)
f.t(106, 218, "地", size=10, color=LG, anchor='start')
f.arr(380, 208, 380, 276, color=BR, lw=1.1)
f.t(404, 160, "知气在上 → 天望招魂", size=9, color=BR, anchor='start')
f.t(404, 250, "体魄则降 → 地藏葬尸", size=9, color=BR, anchor='start')
f.t(380, 312, "分两处，故做两事", size=9, color=OCH)
f.concl("仪式是信念的执行。")
f.save(OUT)

# 994b 从初
f = Fig("皆从其初", "lj994b-cong-qi-chu")
cols = (("死者", "北首", "阴"), ("生者", "南乡", "阳"))
for i, (a, b, c) in enumerate(cols):
    x = 240 + i * 280
    f.rect(x - 80, 120, 160, 100, stroke=INK, lw=1.0)
    f.t(x, 148, a, size=10)
    f.t(x, 174, b, size=11, color=(LG if i == 0 else OCH))
    f.t(x, 200, c, size=8, color=LG)
f.t(380, 250, "↓ 取法于上古中古", size=9, color=LG)
f.rect(250, 262, 260, 56, stroke=BR, lw=1.2)
f.t(380, 288, "非今时始为此事", size=10, color=BR)
f.t(380, 336, "初者，今所本也", size=9, color=OCH)
f.t(380, 366, "认祖，不是复古", size=9, color=LG)
f.concl("一个礼的证明，是它还在被做。")
f.save(OUT)

# 995b 三未有
f = Fig("三个「未有」", "lj995b-wei-you-huo-hua")
rows = (("未有宫室", "营窟、橧巢"), ("未有火化", "食腥、茹毛"), ("未有麻丝", "衣其羽皮"))
for i, (a, b) in enumerate(rows):
    y = 120 + i * 62
    f.t(150, y + 20, a, size=10, color=OCH, anchor='start')
    f.t(400, y + 20, b, size=9, color=LG, anchor='start')
    f.line(140, y + 34, 640, y + 34, color=LINE, lw=0.9)
f.t(380, 320, "住 → 食 → 衣：由外而内", size=9, color=BR)
f.t(380, 350, "写到最低，功才见最高", size=9, color=LG)
f.concl("衬托不是修辞，是论证。")
f.save(OUT)

# 996b 作与修
f = Fig("作者起　修者益", "lj996b-fan-jin-he-tu")
f.rc_ = None
f.rect(140, 120, 130, 56, stroke=INK, lw=1.0)
f.t(205, 154, "作（起）", size=10)
f.rect(310, 120, 130, 56, stroke=BR, lw=1.2)
f.t(375, 154, "修（益）", size=10, color=BR)
f.arr(272, 148, 306, 148, color=BR, lw=0.9)
f.t(380, 200, "火利已有，神农益之使多", size=9, color=LG)
f.line(120, 232, 640, 232, color=LINE, lw=0.9)
for i, nm in enumerate(("金", "土", "室", "牖")):
    f.dot(200 + i * 120, 268, 4, BR)
    f.t(200 + i * 120, 294, nm, size=9, color=BR)
for i, nm in enumerate(("炮", "燔", "亨", "炙")):
    f.t(200 + i * 120, 336, nm, size=9, color=OCH)
f.t(380, 372, "材 → 形 → 火法：制作的实序", size=9, color=LG)
f.concl("进步的尺度，常在广度而不在有无。")
f.save(OUT)

# 997b 一物三用
f = Fig("一物　三界", "lj997b-cong-qi-shuo")
f.rect(280, 110, 200, 46, stroke=BR, lw=1.2)
f.t(380, 140, "布帛", size=12, color=BR)
for i, nm in enumerate(("养生", "送死", "事鬼神上帝")):
    x = 170 + i * 210
    f.arr(380, 164, x, 224, color=LINE, lw=0.9)
    f.rect(x - 70, 228, 140, 44, stroke=INK, lw=0.9)
    f.t(x, 256, nm, size=9)
f.t(380, 300, "同一物，不同用", size=9, color=LG)
f.t(380, 336, "称谓一升，覆盖面就升", size=9, color=BR)
f.concl("节俭，也是文明的智慧。")
f.save(OUT)

# 998b 重古略近
f = Fig("重古　略近", "lj998b-zhong-gu-lue-jin")
rows = (("室", "玄酒（水）"), ("户", "醴、醆"), ("堂", "粢、醍"), ("下", "澄酒"))
for i, (a, b) in enumerate(rows):
    y = 120 + i * 46
    f.rect(200, y, 320, 34, stroke=(BR if i == 0 else INK), lw=(1.2 if i == 0 else 0.9))
    f.t(216, y + 22, a, size=9, color=LG, anchor='start')
    f.t(400, y + 22, b, size=10, color=(BR if i == 0 else INK))
f.arr(180, 128, 180, 268, color=LINE, lw=0.9)
f.t(166, 200, "尊", size=8, color=LG, anchor='end')
f.t(560, 142, "古", size=8, color=OCH, anchor='start')
f.t(560, 282, "今", size=8, color=LG, anchor='start')
f.t(380, 312, "重古略近：尊重落在位置上", size=9, color=OCH)
f.t(380, 344, "看重视什么，看它放在哪里", size=9, color=BR)
f.concl("空间的排列，可以是时间的排列。")
f.save(OUT)

print("done")
