# -*- coding: utf-8 -*-
# LJ1106–LJ1115 图二·义理图
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LINE, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"


def f1106b():
    f = Fig("还不清", "lj1106b-shen-du")
    f.t(120, 132, "所受：德", size=9, color=LG, anchor="start")
    f.rect(120, 140, 480, 24, stroke=INK, lw=1.1)
    f.t(120, 194, "所偿：报", size=9, color=LG, anchor="start")
    f.rect(120, 202, 200, 24, stroke=INK, lw=1.1)
    f.rect(320, 202, 280, 24, stroke=OCH, lw=1.0, dash="4 4")
    f.t(460, 248, "差不可补", size=9, color=OCH)
    f.t(380, 296, "德产之致也精微，观天下之物无可以称其德者", size=9, color=BR)
    f.t(380, 330, "慎独：物少处尤不敢苟且", size=9, color=LG)
    f.concl("无可以称其德：用他给的还他，永远还不清")
    return f


def f1107b():
    f = Fig("四轴一称", "lj1107b-si-zhou")
    f.line(120, 252, 640, 252, color=LINE, lw=1.0)
    f.line(380, 112, 380, 392, color=LINE, lw=1.0)
    f.t(150, 242, "内之为尊", size=10, color=INK)
    f.t(612, 242, "外之为乐", size=10, color=INK)
    f.t(380, 130, "多之为美", size=10, color=INK)
    f.t(380, 384, "少之为贵", size=10, color=INK)
    f.arr(250, 252, 338, 252, color=BR, lw=1.0)
    f.arr(510, 252, 422, 252, color=BR, lw=1.0)
    f.arr(380, 320, 380, 288, color=BR, lw=1.0)
    f.arr(380, 184, 380, 216, color=BR, lw=1.0)
    f.ring(380, 252, 34, BR)
    f.t(380, 258, "称", size=14, color=OCH)
    f.t(380, 412, "不可多也，不可寡也", size=9, color=BR)
    f.concl("多则僣，寡则隘，唯其称也")
    return f


def f1108b():
    f = Fig("分与攘", "lj1108b-rang")
    f.line(90, 232, 670, 232, color=BR, lw=1.1)
    f.t(380, 216, "大牢之界", size=9, color=LG)
    f.rect(180, 140, 70, 60, stroke=INK, lw=1.1)
    f.t(215, 178, "大夫", size=10)
    f.rect(480, 140, 70, 60, stroke=INK, lw=1.1)
    f.t(515, 178, "匹士", size=10)
    f.arr(215, 206, 215, 226, color=BR, lw=1.0)
    f.arr(515, 206, 515, 300, color=OCH, lw=1.2)
    f.xmark(515, 322, 9, BR)
    f.t(215, 250, "谓之礼", size=9, color=LG)
    f.t(562, 300, "谓之攘", size=9, color=BR)
    f.t(380, 400, "常祭少牢，遣奠卒哭祔用大牢", size=9, color=LG)
    f.concl("越分而用，形同窃取")
    return f


def f1109b():
    f = Fig("无此一层", "lj1109b-san-chu-yue")
    for i, (y, w, lab) in enumerate(((168, 340, "天子"), (214, 280, "诸侯"), (260, 220, "大夫"), (306, 160, "士"))):
        f.rect(120, y, w, 30, stroke=INK, lw=1.0)
        f.t(112, y + 20, lab, size=9, color=LG, anchor="end")
        f.t(500, y + 20, "", size=9, color=LG, anchor="start")
    f.rect(160, 118, 360, 22, stroke=OCH, lw=1.0, dash="4 3")
    f.t(380, 112, "管仲所服之饰", size=9, color=OCH)
    f.t(380, 380, "无画山藻之礼：不是不该，是没有这一层", size=9, color=BR)
    f.concl("越界者的错，在于把不存在的位置当成存在")
    return f


def f1110b():
    f = Fig("经纬", "lj1110b-zhong-zhi-ji")
    for x in range(150, 591, 80):
        f.line(x, 120, x, 330, color=BR, lw=0.9)
    f.line(150, 160, 700 - 150, 160, color=INK, lw=1.0)
    f.line(150, 250, 400, 250, color=OCH, lw=1.2)
    f.line(420, 250, 550, 250, color=OCH, lw=1.2)
    f.line(150, 300, 550, 300, color=INK, lw=1.0)
    f.t(406, 238, "纪散", size=9, color=OCH)
    f.t(380, 362, "纪，丝缕之数：一根乱，整匹乱", size=9, color=BR)
    f.concl("礼是众人的经纬，断一根，整匹乱")
    return f


def f1111b():
    f = Fig("不多不少", "lj1111b-de-dao")
    f.ring(380, 216, 105, LINE, 1.0)
    f.ring(380, 216, 62, BR, 1.1)
    f.arr(210, 216, 262, 216, color=BR, lw=1.0)
    f.arr(550, 216, 498, 216, color=BR, lw=1.0)
    f.dot(380, 216, 6, OCH)
    f.t(380, 112, "过之则僣", size=9, color=LG)
    f.t(380, 352, "不及则隘", size=9, color=LG)
    f.t(380, 300, "随而称当", size=11, color=OCH)
    f.t(380, 396, "得其道者，战则克，祭则受福", size=9, color=BR)
    f.concl("得道不是玄妙，是恰好")
    return f


def f1112b():
    f = Fig("五断", "lj1112b-wu-bu")
    for y, lab in ((132, "不祈"), (180, "不麾蚤"), (228, "不乐葆大"), (276, "不善嘉事"), (324, "不美多品")):
        f.rect(170, y, 360, 20, stroke=INK, lw=1.0)
        f.gap(178, y + 10, 212, y + 10, half=10)
        f.t(548, y + 14, lab, size=9, color=BR, anchor="start")
    f.t(380, 392, "祭为感霜露而思亲，不为就亲求福", size=9, color=LG)
    f.concl("祭为不忘，不为求得")
    return f


def f1113b():
    f = Fig("器卑祭重", "lj1113b-pen-ping")
    f.line(120, 344, 640, 344, color=BR, lw=1.0)
    f.rect(180, 314, 50, 30, stroke=INK, lw=1.0)
    f.rect(300, 314, 50, 30, stroke=INK, lw=1.0)
    f.rect(460, 194, 80, 150, stroke=INK, lw=1.1)
    for i in range(3):
        f.line(482 + i * 20, 200, 482 + i * 20, 338, color=BR, lw=0.9)
    f.line(170, 194, 640, 194, color=OCH, lw=0.9, dash="4 4")
    f.t(620, 186, "柴顶", size=9, color=OCH, anchor="end")
    f.t(205, 366, "盆", size=9, color=LG)
    f.t(325, 366, "瓶", size=9, color=LG)
    f.t(500, 366, "燔柴", size=9, color=LG)
    f.t(380, 404, "盛於盆，尊於瓶：祭先炊之礼甚卑", size=9, color=BR)
    f.concl("以大祭小，礼不相称")
    return f


def f1114b():
    f = Fig("只此一门", "lj1114b-you-hu")
    f.rect(200, 130, 280, 250, stroke=INK, lw=1.2)
    f.rect(330, 244, 80, 136, stroke=OCH, lw=1.3)
    f.t(300, 118, "室：礼", size=9, color=LG)
    f.t(370, 232, "户：诚", size=9, color=OCH)
    f.rect(560, 272, 50, 60, stroke=INK, lw=1.0)
    f.t(585, 308, "人", size=9, color=LG)
    f.arr(552, 302, 416, 302, color=BR, lw=1.0)
    f.t(340, 396, "《经礼》三百，《曲礼》三千，其致一也", size=9, color=BR)
    f.concl("三千三百，只由一道门：诚")
    return f


def f1115b():
    f = Fig("一诚两形", "lj1115b-yi-cheng-liang-xing")
    f.ring(380, 180, 18, BR, 1.1)
    f.dot(380, 180, 4, OCH)
    f.t(380, 216, "诚顺", size=10, color=OCH)
    f.arr(362, 172, 250, 140, color=BR, lw=1.0)
    f.arr(398, 172, 510, 140, color=BR, lw=1.0)
    f.rect(120, 112, 130, 42, stroke=INK, lw=1.0)
    f.t(185, 138, "少小下素", size=9)
    f.rect(510, 112, 160, 42, stroke=INK, lw=1.0)
    f.t(590, 138, "多大高文", size=9)
    f.t(380, 300, "内行诚顺求诸内，外行诚顺显之外", size=9, color=BR)
    f.t(380, 340, "竭情尽慎 / 美而文", size=9, color=LG)
    f.concl("取少取多，由诚所向定，不由物多寡定")
    return f


for fn in (f1106b, f1107b, f1108b, f1109b, f1110b, f1111b, f1112b, f1113b, f1114b, f1115b):
    fn().save(OUT)
print("ok")
