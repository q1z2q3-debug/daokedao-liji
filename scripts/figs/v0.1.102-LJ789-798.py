# -*- coding: utf-8 -*-
import sys, os
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

# ---------- 789b 一级一级地还 ----------
f = Fig("丧祭之初　一级一级地还", "lj789b-yi-ji-yi-ji-di-huan")
rows = [("奠", 0, "无尸"), ("虞", 1, "不致爵"), ("小祥", 2, "不旅酬"),
        ("大祥", 3, "无无筭爵"), ("弥吉", 4, "纯吉")]
y = 100
for name, n, note in rows:
    f.t(148, y + 20, name, size=12, anchor='end')
    for i in range(4):
        x = 172 + i * 52
        if i < n:
            f.rect(x, y, 44, 30, stroke=BR, lw=1)
        else:
            f.rect(x, y, 44, 30, stroke=LG, lw=0.8, dash="5 4")
    f.t(396, y + 20, note, size=10, color=LG, anchor='start')
    y += 64
# 赭：第四样（弥吉所还最后一样）
f.rect(172 + 3 * 52, 100 + 4 * 64, 44, 30, stroke=OCH, lw=1.4)
f.t(660, 108, "实框＝已还", size=9, color=LG, anchor='start')
f.t(660, 128, "虚框＝未还", size=9, color=LG, anchor='start')
f.concl("丧中不是不做，是一级一级地还。")
f.save(OUT)

# ---------- 790b 服与所服相值 ----------
f = Fig("执事者　服与所服相值", "lj790b-fu-yu-suo-fu")
d = [("天子诸侯", 300, 92, "斩衰"), ("大夫", 240, 70, "齐衰"), ("士", 180, 50, "朋友")]
y = 116
for name, w, h, fu in d:
    f.rect(86, y, w, 22, stroke=BR, lw=1)
    f.t(96, y + 15, name, size=11, anchor='start')
    by = y + 11 - h / 2
    f.rect(420, by, 62, h, stroke=INK, lw=1)
    f.t(451, by + h / 2 + 4, fu, size=11)
    f.line(86 + w, y + 11, 420, y + 11, color=OCH, lw=1.2)
    y += 96
f.t(253, 400, "主人不奠：最痛的那一位，专去痛。", size=10, color=BR)
f.concl("礼的「可以」，要服与所服是同一个人。")
f.save(OUT)

# ---------- 791b 祭比奠严 ----------
f = Fig("奠用人　祭用干净的人", "lj791b-ji-bi-dian-yan")
for idx, (lab, note) in enumerate([("奠", "斩衰以下皆可"), ("祭", "不斩衰者不与")]):
    top = 108 + idx * 150
    f.rect(90, top, 560, 116, stroke=BR, lw=1)
    f.t(108, top + 26, lab, size=13, anchor='start')
    f.t(600, top + 26, note, size=10, color=LG, anchor='end')
    for i, (nm, hide) in enumerate([("斩衰", 0), ("齐衰", 1 if idx else 0), ("大功以下", 1 if idx else 0)]):
        cx = 210 + i * 130
        if hide:
            f.ring(cx, top + 70, 9, color=LG, lw=0.6)
        else:
            f.dot(cx, top + 70, 7)
        f.t(cx, top + 98, nm, size=9, color=LG)
f.t(370, 392, "祭近神，故不容杂。", size=10, color=BR)
f.concl("祭比奠严一级：能执奠，未必能与祭。")
f.save(OUT)

# ---------- 792b 禁令有刻度 ----------
f = Fig("禁令有刻度　重事不可，轻事可", "lj792b-jin-ling-you-ke-du")
f.rect(90, 200, 560, 28, stroke=BR, lw=1)
for x in (160, 220, 280):
    f.line(x, 206, x, 222, color=LG, lw=0.8)
f.line(380, 192, 380, 250, color=OCH, lw=1.6)
f.t(240, 172, "执奠 · 近神", size=11, anchor='middle')
f.t(520, 172, "摈相 · 近人", size=11, anchor='middle')
f.t(240, 262, "说衰与奠，非礼也", size=10, color=OCH)
f.t(520, 262, "以摈相可也", size=10, color=BR)
f.t(380, 330, "禁的不是动作，是转场太快。", size=10, color=BR)
f.concl("同一场丧事，站的位置不同，允许与否就不同。")
f.save(OUT)

# ---------- 793b 各以其敌 ----------
f = Fig("吊辞　各以其敌", "lj793b-ge-yi-qi-di")
rows = [(120, "彼家父死", "称父"), (190, "彼家母死", "称母")]
for y, a, b in rows:
    f.rect(110, y, 120, 44, stroke=BR, lw=1)
    f.t(170, y + 28, a, size=11)
    f.rect(440, y, 110, 44, stroke=INK, lw=1)
    f.t(495, y + 28, b, size=11)
    f.line(230, y + 22, 440, y + 22, color=BR, lw=1)
y = 288
f.rect(110, y, 120, 40, stroke=LG, lw=0.8, dash="5 4")
f.t(170, y + 26, "父母不在", size=11, color=BR)
f.rect(440, y, 110, 40, stroke=LG, lw=0.8, dash="5 4")
f.t(495, y + 26, "伯父世母", size=11, color=BR)
f.line(230, y + 20, 440, y + 20, color=OCH, lw=1.4, dash="6 5")
f.t(370, 368, "谁死，就由地位相当的那一位出名。", size=10, color=BR)
f.concl("吊辞里的称谓，就是凭据。")
f.save(OUT)

# ---------- 794b 一句锁三年 ----------
f = Fig("一句致命的辞　把三年说清楚", "lj794b-yi-ju-hua-suo-san-nian")
f.rect(90, 214, 200, 26, stroke=BR, lw=1)
f.rect(350, 214, 310, 26, stroke=BR, lw=1)
for x in (400, 480, 560):
    f.line(x, 208, x, 246, color=INK, lw=1)
f.t(190, 202, "吉日已定", size=10, color=BR)
f.t(505, 202, "三年", size=10, color=BR)
f.t(320, 172, "不得嗣为兄弟", size=13, color=OCH)
f.t(320, 322, "女氏许诺，而弗敢嫁。", size=10, color=BR)
f.t(320, 150, "葬后致命：话要等能说的时候说。", size=10, color=LG)
f.concl("一句辞把两家锁住：许诺就是把自己锁住。")
f.save(OUT)

# ---------- 795b 主动权交回 ----------
f = Fig("三年之后　把选择还给对方", "lj795b-zhu-dong-quan-jiao-hui")
f.rect(110, 150, 110, 70, stroke=BR, lw=1)
f.t(165, 192, "女家", size=12)
f.rect(540, 150, 110, 70, stroke=BR, lw=1)
f.t(595, 192, "婿家", size=12)
f.arr(540, 164, 224, 164, color=INK, lw=1.2)
f.t(382, 140, "致命", size=10, anchor='middle')
f.arr(220, 210, 536, 210, color=OCH, lw=1.4)
f.t(382, 236, "请 · 还愿", size=10, color=OCH)
f.t(360, 300, "婿弗取，而后嫁之。", size=11, color=BR)
f.t(360, 334, "女之父母死，婿亦如之。", size=11, color=BR)
f.concl("先开口的那一家，是把机会还给对方的那一家。")
f.save(OUT)

# ---------- 796b 未成服之服 ----------
f = Fig("在涂闻丧　先给一件临时的衣", "lj796b-wei-cheng-fu-zhi-fu")
f.rect(90, 212, 180, 26, stroke=BR, lw=1)
f.rect(270, 212, 200, 26, stroke=OCH, lw=1.4, dash="8 5")
f.rect(470, 212, 190, 26, stroke=BR, lw=1)
f.line(270, 204, 270, 246, color=BR, lw=0.8)
f.line(470, 204, 470, 246, color=BR, lw=0.8)
f.t(180, 200, "嫁服", size=10, color=BR)
f.t(370, 200, "布深衣 · 缟总", size=10, color=OCH)
f.t(565, 200, "成服", size=10, color=BR)
f.t(370, 320, "正式的丧服还没做出来，先穿一件像丧服的。", size=10, color=BR)
f.t(370, 150, "车还在路上，衣已经换了。", size=11, color=LG)
f.concl("形式可减，那一件不可无。")
f.save(OUT)

# ---------- 797b 过时不补 ----------
f = Fig("祭过时不祭　又何反于初", "lj797b-guo-shi-bu-bu")
f.rect(90, 210, 410, 24, stroke=BR, lw=1)
f.rect(500, 210, 160, 24, stroke=LG, lw=0.8, dash="6 5")
f.line(500, 186, 500, 258, color=OCH, lw=1.6)
f.t(290, 196, "祭有其时", size=10, color=BR)
f.t(580, 196, "过时", size=10, color=LG)
f.t(90, 296, "常祭：过时不祭，不补。", size=11, anchor='start')
f.t(90, 336, "禘祫：虽过时，犹追而祭之。", size=11, color=BR, anchor='start')
f.t(500, 396, "重的事过了都不补，轻的还补什么？", size=10, color=LG, anchor='end')
f.concl("有些事错过了就是错过了，不必强补。")
f.save(OUT)

# ---------- 798b 一离一变 ----------
f = Fig("喜事里安一段悲　一边是离，一边是变", "lj798b-yi-li-yi-bian")
f.rect(90, 118, 250, 224, stroke=BR, lw=1)
f.rect(420, 118, 250, 224, stroke=BR, lw=1)
f.t(215, 148, "三夜不息烛", size=12)
f.t(545, 148, "三日不举乐", size=12)
for i in range(3):
    f.dot(215, 196 + i * 50, 8)
for i in range(3):
    f.rect(455, 186 + i * 50, 180, 12, stroke=LG, lw=0.8, dash="5 4")
f.t(215, 328, "离", size=13)
f.t(545, 328, "变", size=13)
f.t(90, 396, "嫁女之家思相离，取妇之家思嗣亲：给「换代」留一段哀。", size=10, color=BR, anchor='start')
f.concl("喜事里也要给悲留一个位置。")
f.save(OUT)
