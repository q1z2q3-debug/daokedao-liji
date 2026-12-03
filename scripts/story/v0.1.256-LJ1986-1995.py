# -*- coding: utf-8 -*-
import os, sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG, LINE
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"

class S:
    def __init__(self):
        self.b = ['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>' % (P, BR)]
    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, c, w, d))
    def rc(self, x, y, w, h, c=INK, sw=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (x, y, w, h, c, sw, d))
    def cir(self, x, y, r, c=BR, w=1.0):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, r, c, w))
    def p(self, d, c=BR, w=1.2, fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (d, fill, c, w))
    def pt(self, x, y, r=2.5, c=BR):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, c))
    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x, y, size, c, anchor, FONT, s))
    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1, y1, x2, y2, c, w)
        ang = math.atan2(y2 - y1, x2 - x1)
        for k in (0.42, -0.42):
            self.ln(x2, y2, x2 - 9 * math.cos(ang - k), y2 - 9 * math.sin(ang - k), c, w)
    def save(self, key):
        open(os.path.join(OUT, key + ".html"), "w", encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n' + "\n".join(self.b) + "\n</svg>\n")

def a1986():
    s = S()
    s.t(380, 44, "杖在手，位在阶下", 15, INK)
    s.t(380, 66, "得杖是哀，不即位是尊", 9.5, LG)
    # 阼阶：自右向左下降的四级
    for i in range(4):
        x0 = 470 + i * 26
        s.ln(x0, 300 - (3 - i) * 24, x0 + 26, 300 - (3 - i) * 24, INK, 1.0)
        s.ln(x0, 300 - (3 - i) * 24, x0, 300 - (2 - i) * 24, INK, 1.0)
    s.t(548, 316, "阼阶", 9, LG)
    # 尊者在阶上
    s.pt(566, 206, 3, BR); s.ln(566, 210, 566, 240, BR, 1.0)
    s.t(596, 210, "祖", 9, BR)
    # 孙立于阶下，杖横置
    s.pt(430, 246, 3, INK); s.ln(430, 250, 430, 292, INK, 1.0)
    s.t(404, 248, "孙", 9, INK)
    s.ln(392, 300, 462, 300, OCH, 1.6)
    s.t(392, 318, "杖·得", 8.5, OCH, "end")
    s.ln(430, 292, 430, 302, INK, 1.0)
    s.t(380, 356, "父亲为长子执杖，孙亦得杖；同处则不持杖就位", 9, LG)
    s.t(380, 378, "得　不等于　用", 11, BR)
    s.save("lj1986a-zhang-wei")

def a1987():
    s = S()
    s.t(380, 44, "不是妻轻，是尊者在", 15, INK)
    s.t(380, 66, "父为丧主，杖不在子手", 9.5, LG)
    # 上：父母二位
    s.cir(250, 140, 15, BR, 1.0); s.cir(320, 140, 15, BR, 1.0)
    s.t(250, 176, "父", 9, BR); s.t(320, 176, "母", 9, BR)
    s.ln(215, 200, 355, 200, LINE, 0.8, "5,4")
    s.t(285, 214, "尊者在", 8.5, LG)
    # 下：子与妻柩
    s.pt(250, 262, 3, INK); s.ln(250, 266, 250, 316, INK, 1.0)
    s.t(226, 264, "適子", 9, INK)
    s.rc(330, 262, 96, 54, LG, 1.0)
    s.t(378, 296, "妻柩", 9, LG)
    # 杖画虚、加斜线
    s.ln(206, 292, 206, 340, OCH, 1.2, "3,4")
    s.ln(196, 330, 216, 352, BR, 1.4)
    s.t(206, 366, "不杖", 8.5, BR)
    s.t(380, 356, "哀可以满，礼要让：尊者在上，私丧不尽", 9, LG)
    s.t(380, 378, "杖在父手，不在子手", 11, BR)
    s.save("lj1987a-bu-zhang")

def a1988():
    s = S()
    s.t(380, 44, "寻常守常，谢赠尽情", 15, INK)
    s.t(380, 66, "礼留一处开口，为让重恩可还", 9.5, LG)
    s.t(380, 104, "父没母在　为妻之丧", 9.5, LG)
    # 左：寻常拜宾 浅躬
    s.pt(190, 190, 3, INK); s.ln(190, 194, 190, 240, INK, 1.0)
    s.ln(190, 240, 210, 300, INK, 1.0)
    s.t(150, 230, "寻常拜宾", 9, INK)
    s.rc(140, 306, 110, 26, LG, 0.9)
    s.t(195, 324, "常礼", 8.5, LG)
    s.t(190, 356, "不稽颡", 11, BR)
    # 右：谢赠 深拜
    s.pt(560, 190, 3, OCH); s.p("M560,194 L560,240 L588,296", OCH, 1.1)
    s.p("M588,296 L520,300", OCH, 1.1)
    s.t(616, 230, "谢赠", 9, OCH)
    s.rc(500, 250, 34, 22, BR, 1.0)
    s.t(517, 266, "帛", 8, BR)
    s.arr(540, 258, 578, 288, BR, 0.8)
    s.t(560, 324, "赠物恩重", 8.5, OCH)
    s.t(560, 356, "得稽颡", 11, BR)
    s.ln(380, 130, 380, 340, LINE, 0.8, "6,5")
    s.t(380, 386, "礼不是一刀切，是知道哪一处该让", 9, LG)
    s.save("lj1988a-zeng-bai")

def a1989():
    s = S()
    s.t(380, 44, "一升一降，服都断", 15, INK)
    s.t(380, 66, "服随位立，位易则服断", 9.5, LG)
    # 上栏：诸侯 → 大夫（自尊适卑）
    s.rc(70, 100, 120, 50, BR, 1.0); s.t(130, 130, "旧·诸侯", 9, BR)
    s.rc(320, 100, 120, 50, OCH, 1.0); s.t(380, 130, "新·大夫", 9, OCH)
    s.arr(196, 126, 314, 126, LG, 0.9)
    s.ln(240, 106, 264, 146, BR, 1.3); s.ln(264, 106, 240, 146, BR, 1.3)
    s.t(252, 90, "不反服", 9, BR)
    s.t(470, 130, "自尊适卑　断", 10, LG, "start")
    s.ln(60, 172, 420, 172, LINE, 0.8, "6,5")
    # 下栏：大夫 → 诸侯（自卑适尊）
    s.rc(70, 250, 120, 50, BR, 1.0); s.t(130, 280, "旧·大夫", 9, BR)
    s.rc(320, 250, 120, 50, OCH, 1.0); s.t(380, 280, "新·诸侯", 9, OCH)
    s.arr(196, 276, 314, 276, LG, 0.9)
    s.ln(240, 256, 264, 296, BR, 1.3); s.ln(264, 256, 240, 296, BR, 1.3)
    s.t(252, 318, "不反服", 9, BR)
    s.t(470, 280, "自卑适尊　断", 10, LG, "start")
    s.t(380, 356, "自尊适卑断，自卑适尊亦断；同尊卑乃得为旧君服", 9, LG)
    s.t(380, 378, "一身不许兼两君之服", 11, BR)
    s.save("lj1989a-bu-fan")

def a1990():
    s = S()
    s.t(380, 44, "一条材就分吉凶", 15, INK)
    s.t(380, 66, "丧事从简，简处见别", 9.5, LG)
    # 左：吉冠 缨武异材
    s.p("M120,190 Q200,120 280,190", INK, 1.2)
    s.ln(120, 190, 280, 190, BR, 1.4)
    s.ln(124, 191, 124, 236, OCH, 1.2)
    s.ln(276, 191, 276, 236, OCH, 1.2)
    s.t(108, 246, "缨", 8.5, OCH, "end"); s.t(292, 246, "缨", 8.5, OCH, "start")
    s.t(292, 180, "武", 8.5, BR, "start")
    s.t(200, 258, "两材", 9, LG)
    s.t(200, 300, "吉冠", 12, INK)
    s.t(200, 326, "缨·武各别", 9, LG)
    s.ln(380, 120, 380, 330, LINE, 0.8, "6,5")
    # 右：丧冠 条属一材
    s.p("M480,190 Q560,120 640,190", INK, 1.2)
    s.p("M478,190 Q560,182 642,190", BR, 1.4)
    s.ln(482, 191, 482, 244, OCH, 1.2)
    s.ln(638, 191, 638, 244, OCH, 1.2)
    s.t(462, 246, "缨", 8.5, OCH, "end"); s.t(658, 246, "缨", 8.5, OCH, "start")
    s.t(560, 258, "一材·通屈为武，垂下为缨", 8.5, OCH)
    s.t(560, 300, "丧冠", 12, INK)
    s.t(560, 326, "条属·右缝", 9, LG)
    s.t(380, 356, "吉冠缨武异材，丧冠缨武共材；三年练冠亦条属，缝皆向右", 9, LG)
    s.t(380, 378, "差别做在最省的地方", 11, BR)
    s.save("lj1990a-tiao-shu")

def a1991():
    s = S()
    s.t(380, 44, "散着，是不肯当天定形", 15, INK)
    s.t(380, 66, "同一条带：重的慢，轻的快", 9.5, LG)
    # 左：大功以上 散带垂
    s.ln(120, 130, 300, 130, BR, 1.3)
    s.t(150, 116, "大功以上", 9, BR, "start")
    for i, x in enumerate((160, 200, 240)):
        s.ln(x, 130, x - 12, 300 + i * 4, OCH, 1.0, "4,3")
    s.t(200, 332, "散带·垂至成服", 9, OCH)
    s.ln(380, 120, 380, 330, LINE, 0.8, "6,5")
    # 右：小功缌 初而绞之
    s.ln(480, 130, 660, 130, BR, 1.3)
    s.t(510, 116, "小功·缌", 9, BR, "start")
    for i, x in enumerate((520, 560, 600)):
        s.p("M%d,130 C%d,170 %d,200 %d,250" % (x, x - 10, x + 10, x - 6), INK, 0.9)
        for y in (160, 190, 220):
            s.ln(x - 8, y, x + 8, y, LG, 0.8)
    s.t(580, 332, "初而绞之·当即束", 9, LG)
    s.t(380, 356, "重丧散其带，不忍即成；轻丧初而绞之，不必待", 9, LG)
    s.t(380, 378, "礼肯为「不忍」留一段未定形的时间", 11, BR)
    s.save("lj1991a-san-dai")

def a1992():
    s = S()
    s.t(380, 44, "减法做缌，加法做锡", 15, INK)
    s.t(380, 66, "轻重不是玄谈，是可数的工序", 9.5, LG)
    # 三段布样，缕线渐疏
    xs = (110, 300, 500)
    dens = (10, 6, 6)
    for i, (x, dn) in enumerate(zip(xs, dens)):
        s.rc(x, 140, 150, 130, BR if i < 2 else OCH, 1.1)
        for k in range(dn):
            s.ln(x + 8 + k * (134 / max(dn - 1, 1)), 148, x + 8 + k * (134 / max(dn - 1, 1)), 232, LINE, 0.8)
    s.t(185, 300, "朝服　十五升", 10, INK)
    s.t(375, 300, "去其半　七升半", 10, INK)
    s.t(575, 300, "加灰治之", 10, OCH)
    s.t(185, 322, "全用细布", 9, LG)
    s.t(375, 322, "缌·疏而轻", 9, LG)
    s.t(575, 322, "锡·滑易", 9, OCH)
    s.arr(262, 205, 296, 205, BR, 0.9)
    s.t(279, 196, "减", 8.5, BR)
    s.arr(452, 205, 486, 205, BR, 0.9)
    s.t(469, 196, "加", 8.5, BR)
    s.t(380, 356, "朝服十五升，去其半而缌，加灰则锡：一减一加，各有其物", 9, LG)
    s.t(380, 378, "同一块布，两条路", 11, BR)
    s.save("lj1992a-qu-ban")

def a1993():
    s = S()
    s.t(380, 44, "己之正者不出门", 15, INK)
    s.t(380, 66, "给次，礼才在对方那里立得住", 9.5, LG)
    # 车二乘：后路（次）给，先路（正）不给
    def cart(x, y, c, dash=None):
        s.rc(x, y, 130, 54, c, 1.1, dash)
        s.cir(x + 34, y + 78, 16, c, 1.0)
        s.cir(x + 96, y + 78, 16, c, 1.0)
    cart(120, 150, OCH)
    s.t(185, 272, "后路·次路", 10, OCH)
    s.t(185, 292, "可襚", 10, BR)
    cart(440, 150, INK, "5,4")
    s.ln(446, 156, 564, 198, BR, 1.4)
    s.ln(564, 156, 446, 198, BR, 1.4)
    s.t(505, 272, "先路·正车", 10, LG)
    s.t(505, 292, "不以襚", 10, BR)
    s.t(185, 132, "冕服·次冕", 8.5, OCH)
    s.t(380, 340, "襚以次路、次冕；先路与褒衣不与，非吝，彼不以之为正", 9, LG)
    s.t(380, 372, "能给的多，该给的少", 11, BR)
    s.save("lj1993a-hou-lu")

def a1994():
    s = S()
    s.t(380, 44, "车数交给牢数", 15, INK)
    s.t(380, 66, "一个为一具，一具载一车", 9.5, LG)
    # 上：苞（三个捆）
    for i, x in enumerate((200, 300, 400)):
        s.p("M%d,150 Q%d,120 %d,150 Q%d,180 %d,150" % (x, x + 20, x + 40, x + 20, x), BR, 1.0)
        s.ln(x + 20, 128, x + 20, 168, OCH, 0.9)
        s.t(x + 20, 196, "一具", 8.5, LG)
    s.t(300, 108, "遣奠所包牲体", 9, LG)
    # 下：三车
    for i, x in enumerate((170, 320, 470)):
        s.rc(x, 250, 120, 40, INK, 1.0)
        s.cir(x + 30, 306, 14, INK, 0.9)
        s.cir(x + 90, 306, 14, INK, 0.9)
        s.t(x + 60, 276, "遣车", 9, LG)
    for i, x in enumerate((220, 370, 520)):
        s.arr(x, 212, x, 244, BR, 0.8)
    s.t(380, 340, "天子包九、诸侯七、大夫五、士三；大夫以上乃有遣车", 9, LG)
    s.t(380, 372, "数以物定，不以意定", 11, BR)
    s.save("lj1994a-che-shu")

def a1995():
    s = S()
    s.t(380, 44, "遮尽，放稳", 15, INK)
    s.t(380, 66, "敬死者之物，先不使暴露", 9.5, LG)
    # 车：疏布輤 + 四面章
    s.rc(250, 150, 200, 70, INK, 1.1)
    s.p("M240,150 Q350,106 460,150", OCH, 1.3)
    s.t(350, 100, "疏布輤·盖", 9, OCH)
    for x in (258, 428):
        for k in range(3):
            s.ln(x, 158 + k * 22, x + 18, 158 + k * 22, BR, 0.9)
    s.t(240, 200, "章", 8.5, BR, "end")
    s.t(460, 200, "章", 8.5, BR, "start")
    s.t(350, 258, "四面有章，以隐翳牢肉", 9, LG)
    # 下：椁四隅
    s.rc(540, 140, 150, 150, LINE, 1.0, "6,4")
    for x, y in ((540, 140), (690, 140), (540, 290), (690, 290)):
        s.pt(x, y, 4.5, BR)
    s.t(615, 316, "椁之四隅", 9, LG)
    s.arr(480, 200, 528, 210, BR, 0.8)
    s.t(380, 356, "疏布为盖，四面障蔽，入圹置椁之四隅：遮尽、放稳", 9, LG)
    s.t(380, 378, "礼于死者之物，连遮覆与摆放都不马虎", 11, BR)
    s.save("lj1995a-si-yu")

for f in (a1986, a1987, a1988, a1989, a1990, a1991, a1992, a1993, a1994, a1995):
    f()
print("ok")
