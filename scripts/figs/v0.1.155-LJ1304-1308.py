# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, INK, OCH, BR, LG, LINE, P
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1304b():
    f=Fig("三齐：一条线收住三物","lj1304b-san-qi")
    f.line(140,100,640,100,LG,1.0)
    f.t(380,88,"带",10,LG)
    for i,(x,lab,n) in enumerate([(240,"绅",3),(380,"韠",3),(520,"结",3)]):
        f.line(x,100,x,300,INK if i<2 else OCH,1.2)
        for k in range(n):
            f.line(x-14,180+k*24,x+14,180+k*24,LG,0.7)
        f.t(x,320,lab,11,BR)
    f.line(140,300,640,300,OCH,1.4)
    f.t(380,344,"三尺：以身为尺",10,BR)
    f.t(380,376,"尊卑之差，不在长短之多少，而在有无",10,LG)
    f.concl("几件东西同时在一条线上收住，才叫齐")
    f.save(OUT)

def f1305b():
    f=Fig("四形：直・方・圜・正","lj1305b-bi-si-xing")
    for i,(lab,note) in enumerate([("天子","直"),("公侯","方"),("大夫","圜"),("士","正")]):
        x=150+i*150; x0,x1,y0,y1=x-50,x+50,140,300
        if i==0: d="M %d,%d L %d,%d L %d,%d L %d,%d Z"%(x0,y0,x1,y0,x1,y1,x0,y1)
        elif i==1: c=16; d="M %d,%d L %d,%d L %d,%d L %d,%d L %d,%d L %d,%d L %d,%d L %d,%d Z"%(x0+c,y0,x1-c,y0,x1,y0+c,x1,y1-c,x1-c,y1,x0+c,y1,x0,y1-c,x0,y0+c)
        elif i==2: r=26; d="M %d,%d Q %d,%d %d,%d L %d,%d Q %d,%d %d,%d L %d,%d L %d,%d Z"%(x0,y0+r,x0,y0,x0+r,y0,x1-r,y0,x1,y0,x1,y0+r,x1,y1,x0,y1)
        else: c=7; d="M %d,%d L %d,%d L %d,%d L %d,%d L %d,%d L %d,%d L %d,%d L %d,%d Z"%(x0+c,y0,x1-c,y0,x1,y0+c,x1,y1-c,x1-c,y1,x0+c,y1,x0,y1-c,x0,y0+c)
        f.path(d,stroke=INK,lw=0.9)
        f.t(x,128,lab,10,BR)
        f.t(x,324,note,9,OCH)
    f.t(380,352,"下广二尺，上广一尺，长三尺",10,BR)
    f.t(380,382,"削角多少，就是降等多少",10,LG)
    f.concl("一块蔽膝，四种削法——等级写在角上")
    f.save(OUT)

def f1306b():
    f=Fig("韨与衡：名随礼变","lj1306b-san-ming")
    rows=[(120,"一命","缊",2,INK,"黝"),(196,"再命","赤",4,BR,"黝"),(272,"三命","赤",4,BR,"葱")]
    for y,ming,se,n,cc,heng in rows:
        f.rect(260,y,110,40,stroke=INK,lw=0.9)
        for k in range(n):
            yy=y+8+(30.0/(n-1))*k
            f.line(266,yy,364,yy,cc,0.7)
        f.t(384,y+26,se+"韨",9,INK,"start")
        f.t(240,y+28,ming,10,BR,'end')
        f.dot(470,y+20,6,OCH if heng=="葱" else INK)
        f.t(444,y+26,heng+"衡",9,BR,'start')
    f.t(380,330,"常服称韠，祭服称韨",10,BR)
    f.t(380,362,"深浅即高下，绳色亦随命",10,LG)
    f.concl("同一块蔽膝，一入祭服便改名；名一变，数就跟着变")
    f.save(OUT)

def f1307b():
    f=Fig("六服与从男子","lj1307b-cong-nan")
    f.rect(96,104,300,236,stroke=INK,lw=0.9)
    f.rect(424,104,240,236,stroke=BR,lw=0.9)
    f.t(246,92,"自命：后・夫人",10,INK)
    f.t(544,92,"从夫：命妇",10,BR)
    for i,(nm,mark) in enumerate([("袆衣","画"),("揄狄","画"),("屈狄","刻")]):
        y=140+i*56
        f.rect(140,y,90,26,stroke=INK,lw=0.8)
        f.t(185,y+19,nm,9,INK)
        f.t(246,y+19,mark,9,OCH)
    for i,(nm,mark) in enumerate([("鞠衣","再命"),("襢衣","一命"),("褖衣","士妻")]):
        y=140+i*56
        f.rect(470,y,90,26,stroke=INK,lw=0.8)
        f.t(515,y+19,nm,9,INK)
        f.t(580,y+19,mark,9,BR)
    f.line(396,120,396,320,LG,0.8,"4,3")
    f.t(380,352,"位由所系：夫尊於朝，妻荣於室",10,BR)
    f.t(380,382,"唯世妇须献茧而后受命",10,LG)
    f.concl("六服之下有一句『从男子』：位由所系，不由自取")
    f.save(OUT)

def f1308b():
    f=Fig("磬折：以带验身","lj1308b-shen-zhe")
    f.path("M 300,100 Q 264,200 300,304",stroke=INK,lw=1.2)
    f.line(300,148,300,266,BR,1.3)
    f.t(288,214,"绅垂",9,BR,'end')
    f.line(300,240,470,240,LG,0.9,"4,3")
    f.t(430,232,"界：带与袷之间",9,LG,'start')
    f.arr(360,196,470,262,LG,0.9); f.t(480,268,"视下",9,BR,'start')
    f.arr(360,150,470,110,LG,0.9); f.t(480,106,"听上",9,BR,'start')
    f.t(380,344,"目下视而耳上听：一俯一仰，才是敬",10,BR)
    f.t(380,376,"礼连『看哪里』都给了界线",10,LG)
    f.concl("一具身体被礼写成量具：折、垂、下、上各有其度")
    f.save(OUT)

for fn in [f1304b,f1305b,f1306b,f1307b,f1308b]: fn()
print("figs155 done")
