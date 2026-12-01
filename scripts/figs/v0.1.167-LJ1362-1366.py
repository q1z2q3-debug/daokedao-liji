# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1362b():
    f=Fig("麻与布：一路两等","lj1362b-nan-nv-zhi-bie")
    f.t(180,140,"为父",10,OCH); f.t(180,168,"括发以麻",9,INK)
    f.t(560,140,"为母",10,OCH); f.t(560,168,"括发以麻",9,INK)
    f.line(180,190,180,300,color=BR,lw=1.6)
    f.line(560,190,560,300,color=BR,lw=1.6)
    f.t(180,318,"至成服，仍麻",9,BR)
    f.rect(520,206,80,40,stroke=LG,lw=0.9,dash="4 3")
    f.t(560,230,"免而以布",10,OCH)
    f.t(380,220,"同一「括发」：起手相同",9,LG)
    f.t(380,352,"布代麻，只代一程：母服轻於父",9,BR)
    f.t(380,384,"差不在起手，在转折处",9,LG)
    f.concl("礼之分等，常不在开端，而在中途换手的那一步")
    f.save(OUT)

def f1363b():
    f=Fig("竹贞桐凋：一材一等","lj1363b-zhu-tong")
    f.t(220,120,"竹：四时不改",10,OCH); f.t(540,120,"桐：随时凋落",10,OCH)
    xs=[170,214,258,302]
    for i,x in enumerate(xs):
        f.rect(x-16,150,32,20,stroke=LG,lw=0.8)
        f.t(x,188,["春","夏","秋","冬"][i],8,LG)
    f.line(150,146,322,146,color=BR,lw=1.4)
    f.t(236,214,"四格俱在：贞",9,BR)
    ys=[150,180,210,240]
    for i,x in enumerate([500,540,580,620]):
        f.rect(x-16,ys[i],32,20,stroke=LG,lw=0.8)
        f.t(x,ys[i]-6,["春","夏","秋","冬"][i],8,LG)
    f.t(560,278,"逐格下坠：凋",9,BR)
    f.t(380,320,"竹以贞喻终身，桐以凋喻有除",9,BR)
    f.t(380,352,"取物之性，不必取其贵",9,LG)
    f.concl("材质的差别，是礼分等最省话的一招")
    f.save(OUT)

def f1364b():
    f=Fig("祖父在否：期与三年","lj1364b-san-nian-zhi-you")
    f.rect(190,150,180,50,stroke=BR,lw=1.0)
    f.t(280,180,"祖父卒",10,INK)
    f.rect(390,150,180,50,stroke=LG,lw=0.8,dash="4 3")
    f.t(480,180,"祖父在",10,LG)
    f.line(280,200,280,260,color=BR,lw=1.0)
    f.line(480,200,480,260,color=LG,lw=0.8,dash="3 3")
    f.rect(180,260,200,56,stroke=BR,lw=1.2)
    f.t(280,286,"孙为祖母三年",10,OCH)
    f.t(280,306,"承其重",8,LG)
    f.rect(390,260,200,56,stroke=LG,lw=0.8,dash="4 3")
    f.t(490,286,"如父在为母：期",10,LG)
    f.t(490,306,"不越其尊",8,LG)
    f.t(380,352,"「而后」二字，是承重之门",9,BR)
    f.t(380,382,"加重有时，不在情而在序",9,LG)
    f.concl("承重是有条件的代位：上一代在，下一代只能降等")
    f.save(OUT)

def f1365b():
    f=Fig("先后之序：轻重之序","lj1365b-xian-hou-zhi-xu")
    rows=[("重服（父母・长子）",["稽颡","拜"],150),("轻服（期以下）",["拜","稽颡"],206),
          ("大夫来吊（虽緦）",["稽颡","拜"],262)]
    for a,steps,y in rows:
        f.t(140,y+8,a,9,INK,"end")
        for i,s2 in enumerate(steps):
            x=200+i*140
            f.rect(x,y-16,110,36,stroke=BR if i==0 else LG,lw=1.0 if i==0 else 0.7,dash=None if i==0 else "3 3")
            f.t(x+55,y+8,s2,10,INK)
        f.t(470,y+8,"→",10,BR)
    f.t(380,318,"同是稽颡与拜，先后一换，等即一换",9,BR)
    f.t(380,352,"大夫之吊：亲轻而位尊，故破例",9,LG)
    f.concl("次序不是形式：谁先受礼，谁就在上位")
    f.save(OUT)

def f1366b():
    f=Fig("主丧之界：同姓与异姓","lj1366b-tong-xing-yi-xing")
    f.rect(140,130,480,190,stroke=BR,lw=1.0,dash="5 3")
    f.t(380,118,"丧家之宗",9,LG)
    f.t(230,180,"同姓之男",10,OCH); f.t(230,204,"可摄男主",9,INK)
    f.rect(430,150,150,70,stroke=LG,lw=0.9)
    f.t(505,180,"同宗之妇",10,OCH); f.t(505,204,"于夫家为异姓",9,LG)
    f.t(505,244,"可摄妇主",9,BR)
    f.line(420,185,404,185,color=LG,lw=1.0,dash="3 3")
    f.t(180,286,"接男宾",9,BR); f.t(600,286,"接女宾",9,BR)
    f.t(380,352,"妇人外成：嫁则成他族，故不得自为主",9,BR)
    f.concl("一个「异」字，说的正是她从哪里来")
    f.save(OUT)

for fn in [f1362b,f1363b,f1364b,f1365b,f1366b]: fn()
print("fig167 ok")
