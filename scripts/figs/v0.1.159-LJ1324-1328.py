# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1324b():
    f=Fig("明堂之制：九筵七筵，五室","lj1324b-ming-tang")
    f.rect(150,130,460,240,stroke=LG,lw=1.0)
    f.t(380,118,"东西九筵・南北七筵",9,LG)
    for i in range(2):
        f.line(210+i*310,150,210+i*310,350,BR,1.0,"5,4")
    f.rect(240,166,120,80,stroke=INK,lw=1.0); f.t(300,212,"室",10,INK)
    f.rect(400,166,120,80,stroke=INK,lw=1.0); f.t(460,212,"室",10,INK)
    f.rect(240,266,120,60,stroke=INK,lw=1.0); f.t(300,300,"室",10,INK)
    f.rect(400,266,120,60,stroke=INK,lw=1.0); f.t(460,300,"室",10,INK)
    f.t(380,396,"凡室二筵，堂崇一筵",10,BR)
    f.t(380,424,"上圆下方，外有辟雍",10,LG)
    f.concl("明堂之制，先有尺寸再有仪节——位次是画在尺度上的")
    f.save(OUT)

def f1325b():
    f=Fig("中庭之位：五等各就其向","lj1325b-dong-xi")
    f.line(380,110,380,320,LG,1.0,"4,3")
    f.t(380,100,"主位（南）",9,INK)
    pos=[("三公",380,150,OCH),("诸侯",300,196,BR),("诸伯",462,196,BR),("诸子",300,258,LG),("诸男",462,258,LG)]
    for lab,x,y,c in pos:
        f.dot(x,y,6,c)
        f.t(x+26,y+5,lab,9,c,"start")
    f.t(150,220,"阼阶之东\n西面北上".replace("\n","　"),8,LG,"start")
    f.t(612,220,"西阶之西　东面北上",8,LG,"end")
    f.t(380,360,"三公面北，居最正",10,BR)
    f.t(380,392,"每一个朝向，都各有一个「上」",10,LG)
    f.concl("位次不是一堆点，是五组「朝哪边、谁在上」的答案")
    f.save(OUT)

def f1326b():
    f=Fig("四门：九・八・六・五","lj1326b-si-men")
    f.rect(240,160,280,180,stroke=LG,lw=1.0)
    f.t(380,254,"明堂",10,INK)
    f.t(380,144,"东：九夷（西面北上）",9,OCH)
    f.t(380,364,"南：八蛮（北面东上）",9,BR)
    f.t(226,254,"西：六戎（东面南上）",9,LG,"end")
    f.t(534,254,"北：五狄（南面东上）",9,LG,"start")
    f.t(380,406,"各就其方，各面中庭",10,BR)
    f.t(380,436,"数递减，位渐卑",10,LG)
    f.concl("把远方排成方位表——分类不靠好恶，靠东南西北")
    f.save(OUT)

def f1327b():
    f=Fig("六服之期：一岁至世一见","lj1327b-liu-fu")
    rows=[("侯服",1),("甸服",2),("男服",3),("采服",4),("卫服",5),("要服",6)]
    for i,(lab,n) in enumerate(rows):
        y=120+i*44
        f.t(180,y+6,lab,9,INK,"end")
        for k in range(n):
            f.rect(210+k*54,y-6,34,18,stroke=INK,lw=0.7)
        f.t(210+n*54+8,y+6,"%d 岁"%n,8,BR,"start")
    f.t(180,392,"蕃国",9,INK,"end")
    f.t(214,392,"世一见：新君即位乃朝",9,OCH,"start")
    f.t(380,430,"愈远愈疏：亲疏不是感情，是日程",10,BR)
    f.concl("礼对最远者只要求一次——密度的递减，本身就是秩序")
    f.save(OUT)

def f1328b():
    f=Fig("六年之政：礼・乐・度量","lj1328b-liu-nian")
    for i,(lab,x) in enumerate([("制礼",180),("作乐",300),("颁度量",430),("朝诸侯",560)]):
        f.rect(x-60,160,120,64,stroke=LG,lw=0.8)
        f.t(x,200,lab,11,INK)
    f.line(120,250,640,250,LG,0.9)
    f.t(380,278,"三者并举，天下大服",10,BR)
    f.t(380,312,"七年：致政於成王",10,OCH)
    f.t(380,360,"秩序不止于仪，还在于尺与斗",10,BR)
    f.t(380,392,"代职者的成绩单是制度，不是权位",10,LG)
    f.concl("礼、乐、度量同时立，才算把天下重新量过一遍")
    f.save(OUT)

for fn in [f1324b,f1325b,f1326b,f1327b,f1328b]: fn()
print("figs159 done")
