# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# 999b 镬鼎俎
f = Fig("煮　盛　载", "lj999b-ding-zu-zhi-xu")
for i, (nm, sub) in enumerate((("镬", "煮牲"), ("鼎", "盛牲"), ("俎", "载牲"))):
    x = 190 + i * 190
    f.rect(x - 70, 150, 140, 70, stroke=(BR if i == 1 else INK), lw=(1.2 if i == 1 else 1.0))
    f.t(x, 178, nm, size=13, color=(BR if i == 1 else INK))
    f.t(x, 202, sub, size=8, color=LG)
    if i < 2:
        f.arr(x + 74, 185, x + 116, 185, color=LINE, lw=0.9)
f.t(380, 254, "一条工序链：煮 → 盛 → 载 → 进", size=9, color=BR)
f.t(380, 288, "陈在外，备其位；一件不可少", size=9, color=LG)
f.t(380, 336, "能把制度细到牲头朝向，才叫礼", size=9, color=OCH)
f.t(380, 366, "把关在前，成礼在后", size=9, color=BR)
f.concl("礼的庄重，从摆整齐开始。")
f.save(OUT)

# 1000b 上下之乐
f = Fig("堂上　堂下", "lj1000b-shang-xia-zhi-yue")
f.line(110, 200, 650, 200, color=BR, lw=1.3)
f.t(380, 186, "堂上", size=9, color=BR)
f.t(380, 222, "堂下", size=9, color=LG)
f.rect(240, 120, 90, 60, stroke=BR, lw=1.0)
f.t(285, 156, "琴", size=12, color=BR)
f.rect(430, 120, 90, 60, stroke=BR, lw=1.0)
f.t(475, 156, "瑟", size=12, color=BR)
for i, nm in enumerate(("管", "磬", "钟", "鼓")):
    x = 210 + i * 110
    f.rect(x - 42, 240, 84, 56, stroke=INK, lw=0.9)
    f.t(x, 274, nm, size=10)
f.t(380, 316, "人声在上，器声在下", size=9, color=OCH)
f.concl("分组看位置，不看门类。")
f.save(OUT)

# 1001b 一来一往
f = Fig("祝　与　嘏", "lj1001b-yi-wang-yi-lai")
f.rect(280, 100, 200, 46, stroke=BR, lw=1.2)
f.t(380, 130, "上神·先祖", size=10, color=BR)
f.arr(336, 214, 336, 154, color=BR, lw=1.0)
f.arr(424, 152, 424, 212, color=OCH, lw=1.0)
f.t(320, 196, "祝", size=10, color=BR, anchor='end')
f.t(440, 196, "嘏", size=10, color=OCH, anchor='start')
f.rect(230, 218, 300, 60, stroke=INK, lw=1.0)
f.t(380, 244, "主人 · 尸", size=10)
f.t(380, 266, "一来一往，缺一不成", size=8, color=LG)
f.t(380, 312, "降者：人以辞请神", size=9, color=LG)
f.t(380, 344, "有来有往，才成活礼", size=9, color=BR)
f.concl("一字兼二义处，最易读错。")
f.save(OUT)

# 1002b 四字四伦
f = Fig("四字　四伦", "lj1002b-si-zi-si-lun")
rows = (("正", "君臣", "位"), ("笃", "父子", "情"), ("睦", "兄弟", "亲"), ("齐", "上下", "等"))
for i, (a, b, c) in enumerate(rows):
    y = 116 + i * 58
    f.rect(150, y, 44, 36, stroke=BR, lw=0.9)
    f.t(172, y + 26, a, size=11, color=BR)
    f.t(230, y + 26, b, size=10, color=INK, anchor='start')
    f.t(330, y + 26, c, size=9, color=LG, anchor='start')
    f.line(140, y + 44, 420, y + 44, color=LINE, lw=0.8)
f.line(460, 110, 460, 340, color=LINE, lw=0.9)
f.t(530, 140, "门外：疑于君", size=9, color=LG)
f.t(530, 176, "门内：全于臣", size=9, color=OCH)
f.t(530, 212, "父北面事尸", size=9, color=LG)
f.t(530, 248, "昭昭穆穆各齿", size=9, color=LG)
f.t(530, 284, "五献卿，七献大夫", size=9, color=LG)
f.concl("和睦常是秩序的结果。")
f.save(OUT)

# 1003b 承天之祜
f = Fig("福者　备也", "lj1003b-cheng-tian-zhi-hu")
f.rect(240, 110, 280, 56, stroke=BR, lw=1.2)
f.t(380, 144, "祜 = 福 = 备", size=11, color=BR)
f.t(380, 196, "该有的都有，该在的都在", size=9)
f.t(380, 226, "缺一件，福便不全", size=9, color=OCH)
f.line(120, 258, 640, 258, color=LINE, lw=0.9)
f.t(380, 286, "君在阼，夫人在房：位各有所", size=9, color=LG)
f.t(380, 316, "交相致爵：有来有往", size=9, color=LG)
f.t(380, 356, "承者，受也：人尽礼，天降福", size=9, color=BR)
f.concl("福不是求来的，是做齐后落下的。")
f.save(OUT)

# 1004b 六号
f = Fig("六号　尊神显物", "lj1004b-liu-hao")
f.t(250, 130, "尊神", size=11, color=BR)
f.t(520, 130, "显物", size=11, color=OCH)
for i, nm in enumerate(("神号", "鬼号", "祇号")):
    f.rect(180, 152 + i * 52, 140, 34, stroke=BR, lw=0.9)
    f.t(250, 175 + i * 52, nm, size=9, color=BR)
for i, nm in enumerate(("牲号", "齍号", "币号")):
    f.rect(450, 152 + i * 52, 140, 34, stroke=OCH, lw=0.9)
    f.t(520, 175 + i * 52, nm, size=9, color=OCH)
f.t(380, 300, "牛不叫牛，叫一元大武", size=9, color=LG)
f.t(380, 332, "称呼一改，物的身份就改", size=9, color=BR)
f.concl("礼的语言，先给万物一个尊称。")
f.save(OUT)

# 1005b 爓之中
f = Fig("腥 — 爓 — 孰", "lj1005b-yan-zhi-zhong")
for i, (nm, sub) in enumerate((("腥", "生"), ("爓", "半熟"), ("孰", "全熟"))):
    x = 200 + i * 180
    f.rect(x - 58, 150, 116, 60, stroke=(BR if i == 1 else INK), lw=(1.2 if i == 1 else 1.0))
    f.t(x, 178, nm, size=12, color=(BR if i == 1 else INK))
    f.t(x, 198, sub, size=8, color=LG)
f.line(150, 236, 610, 236, color=OCH, lw=1.0)
f.t(380, 258, "爓居其中，故能接上古、开今世", size=9, color=BR)
f.t(380, 292, "越席、疏布、澣帛：皆取古朴", size=9, color=LG)
f.t(380, 326, "此非周制，是杂陈夏殷", size=9, color=LG)
f.concl("中间状态，是礼最爱的状态。")
f.save(OUT)

# 1006b 合莫
f = Fig("合　莫", "lj1006b-he-mo")
f.ring(380, 200, 78, LINE, 1.0, )
f.t(380, 198, "虚无", size=12, color=LG)
f.t(380, 220, "寂寞", size=9, color=LG)
f.arr(230, 290, 320, 258, color=BR, lw=1.0)
f.arr(530, 290, 440, 258, color=BR, lw=1.0)
f.t(200, 308, "生者", size=9, color=BR)
f.t(560, 308, "嘉善之心", size=9, color=BR)
f.t(380, 348, "空不会来就你，你得去就空", size=9, color=OCH)
f.concl("礼所对的，常常是缺席。")
f.save(OUT)

# 1007b 体骨分肉
f = Fig("正俎　众俎", "lj1007b-ti-gu-fen-rou")
f.rect(200, 112, 160, 90, stroke=BR, lw=1.2)
f.t(280, 142, "正俎", size=11, color=BR)
f.t(280, 168, "右体", size=9)
f.t(280, 188, "献尸", size=8, color=LG)
f.rect(400, 112, 160, 90, stroke=INK, lw=1.0)
f.t(480, 142, "众俎", size=11)
f.t(480, 168, "左体与余", size=9)
f.t(480, 188, "宾、兄弟", size=8, color=LG)
f.t(380, 232, "别骨之贵贱：分肉即分礼", size=9, color=BR)
f.t(380, 270, "簠簋：黍稷　笾豆：果脯醢酱", size=9, color=LG)
f.t(380, 300, "鉶：和羹　一桌完整的饭菜", size=9, color=LG)
f.t(380, 344, "不浪费，也不将就", size=9, color=BR)
f.concl("分配的技术，就是秩序的技術。")
f.save(OUT)

# 1008b 孝慈相对
f = Fig("孝　与　慈", "lj1008b-xiao-ci-zhi-dui")
f.rect(180, 140, 170, 90, stroke=BR, lw=1.2)
f.t(265, 172, "祝", size=12, color=BR)
f.t(265, 198, "孝 → 神", size=9, color=LG)
f.rect(410, 140, 170, 90, stroke=OCH, lw=1.2)
f.t(495, 172, "嘏", size=12, color=OCH)
f.t(495, 198, "慈 → 人", size=9, color=LG)
f.arr(356, 185, 404, 185, color=LINE, lw=0.9)
f.t(380, 262, "各首其义：首者，本也", size=9, color=LG)
f.t(380, 296, "祥，善也：于人道为大善", size=9, color=BR)
f.t(380, 330, "合莫安死者，大祥安生者", size=9, color=OCH)
f.concl("单向的伦理，走不远。")
f.save(OUT)

print("done")
