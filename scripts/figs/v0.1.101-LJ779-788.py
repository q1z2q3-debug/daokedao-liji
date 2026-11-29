# -*- coding: utf-8 -*-
"""v0.1.101 批（LJ779-LJ788）图二·义理图"""
import os, sys
SK = "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts"
sys.path.insert(0, SK)
from figkit import Fig, P, INK, OCH, BR, LINE, LG

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "fig")


def f779b():
    f = Fig("举一端，含两端", "lj779b-hu-wen-liang-duan")
    f.rect(110, 150, 150, 80, stroke=INK, lw=1.1)
    f.t(185, 196, "祖", 12, INK)
    f.rect(420, 150, 150, 80, stroke=INK, lw=1.1)
    f.t(495, 196, "祢", 12, INK)
    f.t(36, 152, "告", 11, INK, "start")
    f.t(36, 250, "奠", 11, INK, "start")
    f.rect(110, 250, 460, 22, stroke=LINE, lw=1.0)
    f.rect(110, 250, 150, 22, stroke=INK, lw=1.1)
    f.rect(420, 250, 150, 22, stroke=INK, lw=1.1)
    f.arr(260, 196, 410, 196, INK, 1.2)
    f.arr(410, 262, 260, 262, INK, 1.2)
    f.line(260, 200, 410, 258, color=LINE, lw=1.0, dash="5 4")
    f.line(410, 200, 260, 258, color=LINE, lw=1.0, dash="5 4")
    f.t(380, 318, "明处写一端，暗处含另一端", 10, LG)
    f.t(120, 396, "省文不是省事：无据则为缺，有据才为互文", 10, LG, "start")
    f.concl("互文者，举一而两见")
    f.save(OUT)


def f780b():
    f = Fig("同一件告，两个时点", "lj780b-gao-liang-bian")
    f.line(120, 300, 700, 300, color=LINE, lw=1.0)
    for x, n in ((180, "命"), (400, "临行"), (620, "出")):
        f.line(x, 288, x, 312, color=INK, lw=1.1)
        f.t(x, 332, n, 9, BR)
    f.rect(140, 170, 180, 20, stroke=INK, lw=1.1)
    f.t(230, 162, "常告：备案", 9, LG)
    f.rect(360, 220, 180, 20, stroke=OCH, lw=1.4)
    f.t(450, 212, "临行告：辞行", 9, OCH)
    f.arr(400, 292, 400, 244, LG, 1.0)
    f.t(120, 396, "一为定期之行文，一为起身前的话别", 10, LG, "start")
    f.concl("两遍不是重复，是辞行")
    f.save(OUT)


def f781b():
    f = Fig("过是非礼", "lj781b-guo-shi-fei-li")
    f.line(120, 240, 660, 240, color=INK, lw=1.1)
    for i in range(5):
        x = 160 + i * 60
        f.line(x, 232, x, 248, color=INK, lw=1.1)
        f.t(x, 272, "第%d日" % (i + 1), 8, LG)
    f.line(412, 210, 412, 270, color=OCH, lw=1.8)
    f.t(412, 200, "限", 10, OCH)
    f.line(424, 240, 700, 240, color=LINE, lw=1.0, dash="4 4")
    f.t(440, 300, "过此非礼", 10, OCH, "start")
    f.t(120, 396, "走后久留，等于违命：迁主已载，君言不宿于家", 10, LG, "start")
    f.concl("告完即走，是礼")
    f.save(OUT)


def f782b():
    f = Fig("三处齐降，人才看得出", "lj782b-san-chu-jiang-deng")
    f.rect(140, 150, 420, 20, stroke=INK, lw=1.1)
    f.rect(140, 210, 300, 20, stroke=INK, lw=1.1)
    f.rect(140, 270, 300, 20, stroke=INK, lw=1.1)
    f.t(36, 164, "服", 11, INK, "start")
    f.t(36, 224, "告", 11, INK, "start")
    f.t(36, 284, "范围", 11, INK, "start")
    f.t(576, 164, "冕", 9, BR, "start")
    f.t(456, 224, "朝服", 9, BR, "start")
    f.t(456, 284, "所过", 9, BR, "start")
    f.t(120, 396, "服降一等，告减一处，范围缩一圈：三样对齐才叫等差", 10, LG, "start")
    f.concl("等差要成套地降")
    f.save(OUT)


def f783b():
    f = Fig("一并丧，两个方向", "lj783b-liang-ge-fang-xiang")
    f.line(380, 130, 380, 320, color=LINE, lw=1.0, dash="6 4")
    f.t(380, 120, "并有丧", 10, BR)
    f.rect(240, 150, 60, 24, stroke=INK, lw=1.1)
    f.t(270, 167, "轻", 10, INK)
    f.rect(420, 150, 60, 24, stroke=INK, lw=1.1)
    f.t(450, 167, "重", 10, INK)
    f.arr(302, 162, 412, 162, OCH, 1.3)
    f.t(360, 148, "葬先轻", 9, OCH)
    f.rect(240, 260, 60, 24, stroke=INK, lw=1.1)
    f.t(270, 277, "重", 10, INK)
    f.rect(420, 260, 60, 24, stroke=INK, lw=1.1)
    f.t(450, 277, "轻", 10, INK)
    f.arr(412, 272, 302, 272, OCH, 1.3)
    f.t(360, 296, "奠先重", 9, OCH)
    f.t(120, 396, "葬是夺情故快，奠是奉养故重：同一批事，各有其向", 10, LG, "start")
    f.concl("送者先行，供者先食")
    f.save(OUT)


def f784b():
    f = Fig("哀也有预算", "lj784b-ai-you-yu-suan")
    f.rect(120, 190, 450, 24, stroke=INK, lw=1.1)
    f.t(345, 182, "在殡之父：全额", 9, BR)
    f.rect(120, 260, 160, 24, stroke=INK, lw=1.1)
    f.rect(300, 260, 220, 24, stroke=LINE, lw=1.0, dash="5 4")
    f.line(300, 252, 300, 282, color=OCH, lw=1.6)
    f.t(200, 252, "将葬之母", 9, BR)
    f.t(436, 252, "此处不伸哀", 9, OCH)
    f.t(120, 396, "连该停该哭的次处也不停：恐轻于在殡者", 10, LG, "start")
    f.concl("哀的额度，先给更重的")
    f.save(OUT)


def f785b():
    f = Fig("两套秩序，一条并丧", "lj785b-liang-tiao-xian")
    f.t(36, 172, "送", 11, INK, "start")
    f.line(130, 166, 660, 166, color=INK, lw=1.1)
    f.arr(600, 166, 660, 166, OCH, 1.2)
    f.t(160, 154, "轻", 9, BR, "start")
    f.t(620, 154, "重", 9, BR, "start")
    f.t(36, 272, "安", 11, INK, "start")
    f.line(660, 266, 130, 266, color=INK, lw=1.1)
    f.arr(190, 266, 130, 266, OCH, 1.2)
    f.t(620, 288, "重", 9, BR, "start")
    f.t(160, 288, "轻", 9, BR, "start")
    f.t(120, 350, "同一条并丧，葬逆行、虞顺行：各归其类", 10, LG, "start")
    f.concl("礼在两段之间换了方向")
    f.save(OUT)


def f786b():
    f = Fig("职分压人情", "lj786b-zhi-fen-ya-ren-qing")
    f.rect(120, 240, 400, 20, stroke=INK, lw=1.1)
    f.t(36, 254, "人情", 11, INK, "start")
    f.t(300, 274, "六十不复娶", 9, BR)
    f.rect(470, 150, 90, 70, stroke=OCH, lw=1.4)
    f.t(515, 190, "职分", 10, OCH)
    f.arr(515, 224, 515, 240, OCH, 1.3)
    f.t(560, 236, "七十犹娶", 9, OCH, "start")
    f.t(120, 396, "其妻不为夫妻，为纲纪：族人之妇不可无纪", 10, LG, "start")
    f.concl("职分压人情")
    f.save(OUT)


def f787b():
    f = Fig("门是一个界", "lj787b-men-shi-yi-ge-jie")
    f.line(300, 140, 300, 330, color=INK, lw=1.2)
    f.line(460, 140, 460, 330, color=INK, lw=1.2)
    f.line(292, 140, 468, 140, color=INK, lw=1.2)
    f.line(300, 228, 460, 228, color=OCH, lw=1.8)
    f.t(380, 206, "同门之内", 9, OCH)
    f.t(150, 210, "废", 13, INK)
    f.t(160, 236, "吉凶不可同处", 9, LG)
    f.t(560, 210, "冠而不醴", 11, INK)
    f.t(560, 236, "三加照行，醴撤", 9, LG)
    f.t(120, 396, "门内废，门外减：判据是空间，不是亲疏", 10, LG, "start")
    f.concl("吉凶不同处")
    f.save(OUT)


def f788b():
    f = Fig("一冠定终身", "lj788b-yi-guan-ding-zhong-shen")
    f.dot(200, 230, 5.0, INK)
    f.t(200, 212, "冠", 11, INK)
    f.line(200, 230, 620, 230, color=INK, lw=1.1)
    f.arr(600, 230, 620, 230, INK, 1.1)
    f.line(430, 214, 430, 246, color=OCH, lw=2.0)
    f.t(430, 200, "不改", 10, OCH)
    f.line(180, 280, 190, 246, color=LINE, lw=1.0)
    f.line(240, 280, 210, 246, color=LINE, lw=1.0)
    f.t(210, 300, "吉冠／丧冠，皆由此入", 9, LG)
    f.t(120, 396, "衣可换，成不可废；身分一经确立，不能再立一次", 10, LG, "start")
    f.concl("冠是身分，不是仪式")
    f.save(OUT)


if __name__ == "__main__":
    for fn in (f779b, f780b, f781b, f782b, f783b, f784b, f785b, f786b, f787b, f788b):
        fn()
    print("done")
