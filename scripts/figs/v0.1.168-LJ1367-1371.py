# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1367b():
    f=Fig("後与不後：一条服的界线","lj1367b-hou-bu-hou")
    f.line(150,120,610,120,color=BR,lw=1.2)
    f.t(380,108,"母犯七出，为父所遣",9,LG)
    f.t(230,170,"父在",9,INK); f.t(230,196,"未承重",8,LG)
    f.t(540,170,"父没・为父後",9,INK); f.t(540,196,"已承烝尝",8,LG)
    f.line(230,210,230,270,color=BR,lw=1.2)
    f.line(540,210,540,270,color=LG,lw=1.0,dash="4 3")
    f.rect(160,270,140,46,stroke=BR,lw=1.0); f.t(230,298,"为出母期",10,OCH)
    f.rect(470,270,140,46,stroke=LG,lw=0.8,dash="5 3"); f.t(540,298,"无服",10,LG)
    f.t(380,330,"母子之情，一样深；制度只问一句：你承不承重",9,BR)
    f.t(380,382,"服之有无，落在位上，不落在情上",9,LG)
    f.concl("礼让的不是感情，是位置：承重者不得以私废公")
    f.save(OUT)

def f1368b():
    f=Fig("九族：一个中心的三向递减","lj1368b-jiu-huan")
    cx,cy=300,250
    sp=32
    for i,(n,lab) in enumerate([("父",""),("祖",""),("曾祖",""),("高祖","")]):
        y=cy-24-sp*i
        f.rect(cx-28,y-13,56,26,stroke=LG,lw=0.7)
        f.t(cx,y+4,n,8,INK)
    for i,n in enumerate(["子","孙","曾孙","玄孙"]):
        y=cy+24+sp*i
        f.rect(cx-28,y-13,56,26,stroke=LG,lw=0.7,dash="3 3")
        f.t(cx,y+4,n,8,LG)
    f.dot(cx,cy,4,BR); f.t(cx,cy+20,"己",10,OCH)
    for i,n in enumerate(["昆弟","从父","从祖"]):
        x=cx+80+i*72
        f.rect(x-30,cy-13,60,26,stroke=LG,lw=0.7)
        f.t(x,cy+4,n,8,LG)
    f.t(cx,112,"上杀：服渐轻",9,BR)
    f.t(cx,400,"下杀：服渐轻",9,LG)
    f.t(660,220,"旁杀",9,BR)
    f.t(380,426,"九族只是三条线：上、下、旁，各走几步就减几等",9,BR)
    f.concl("亲等不是名单，是距离：距己几步，服即几等")
    f.save(OUT)

def f1369b():
    f=Fig("五庙：一本与四亲","lj1369b-wu-miao")
    f.rect(300,132,160,46,stroke=BR,lw=1.2); f.t(380,160,"始祖（配天）",10,OCH)
    ys=[200,238,276,314]
    names=["高祖","曾祖","祖","祢"]
    for i,y in enumerate(ys):
        f.rect(300,y,160,30,stroke=LG,lw=0.8); f.t(380,y+20,names[i],9,INK)
    f.line(380,178,380,200,color=LG,lw=1.0)
    f.t(200,250,"四亲庙",9,BR,"end")
    f.t(200,272,"各一庙",8,LG,"end")
    f.t(560,160,"配天者一",9,BR,"start")
    f.t(560,182,"立庙者四",8,LG,"start")
    f.t(380,364,"庶子为王，亦用此制：位同，则礼同",9,BR)
    f.t(380,392,"庙数有节，追远有所止",9,LG)
    f.concl("上有一本、下有四亲，五庙之数才闭合")
    f.save(OUT)

def f1370b():
    f=Fig("一轴与四环：宗法的动静","lj1370b-bu-qian-yu-qian")
    f.line(240,110,240,330,color=BR,lw=1.6)
    f.t(240,96,"大宗：百世不迁",10,OCH)
    for i,y in enumerate([130,180,230,280]):
        f.rect(216,y-14,48,28,stroke=BR,lw=0.9)
        f.t(240,y+4,["别","继","继","继"][i],8,BR)
    f.t(130,246,"一轴常立",9,BR,"end")
    for i,lab in enumerate(["继祢","继祖","继曾祖","继高祖"]):
        y=132+i*54
        f.line(264,y,380,y,color=LG,lw=0.8,dash="4 3")
        f.rect(380,y-22,180,44,stroke=LG,lw=0.7)
        f.t(470,y-2,lab,9,LG)
        f.t(470,y+14,"五世则迁",8,LG)
    f.t(380,352,"环动而轴不动：迁者在下，立者在上",9,BR)
    f.t(380,384,"敬宗所以尊祖祢：宗是祖祢的替身",9,LG)
    f.concl("一族要有一根不动的轴，才容得下四环的代谢")
    f.save(OUT)

def f1371b():
    f=Fig("恩与义：两轴定一服","lj1371b-en-yi-liang-zhou")
    f.t(180,130,"恩轴",10,OCH); f.t(560,130,"义轴",10,OCH)
    f.line(180,146,180,300,color=BR,lw=1.4)
    f.t(180,170,"重祢",9,BR); f.t(180,196,"父子之情",8,LG)
    f.line(560,146,560,300,color=LG,lw=1.4,dash="4 3")
    f.t(560,170,"重祖",9,LG); f.t(560,196,"承统之义",8,LG)
    f.rect(280,232,220,58,stroke=BR,lw=1.0)
    f.t(380,258,"二重俱承",10,OCH); f.t(380,280,"乃为长子斩",9,BR)
    f.t(180,320,"庶子只承一重",9,LG); f.t(560,320,"故服不加",9,LG)
    f.t(380,352,"礼的计算，从来不止一轴",9,BR)
    f.concl("重服所报的是统：爱不能加，无所承则无所加")
    f.save(OUT)

for fn in [f1367b,f1368b,f1369b,f1370b,f1371b]: fn()
print("fig168 ok")
