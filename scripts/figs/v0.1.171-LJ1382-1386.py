# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1382b():
    f=Fig("同日两事：各有所为","lj1382b-bu-xiang-wei")
    f.line(120,140,660,140,color=BR,lw=0.9)
    f.t(390,126,"期之日：同一日",9,LG)
    f.rect(160,160,190,90,stroke=BR,lw=1.2)
    f.t(255,186,"练祭",10,OCH); f.t(255,212,"为存亲：不忘",9,BR); f.t(255,236,"礼也",9,LG)
    f.rect(410,160,190,90,stroke=LG,lw=0.9,dash="5 3")
    f.t(505,186,"除丧",10,LG); f.t(505,212,"为天道：哀减",9,LG); f.t(505,236,"道也",9,LG)
    f.line(390,168,390,244,color=LG,lw=0.8,dash="3 3")
    f.t(390,186,"两事",8,BR)
    f.t(390,204,"不相为",8,LG)
    f.t(380,300,"祭不为除丧而设：两事同时而不相为",9,BR)
    f.t(380,330,"男子除首绖，女子除要带",9,LG)
    f.t(380,382,"防的是一种滑落：把纪念降成手续",9,BR)
    f.concl("同一日并行，而各守其故：祭是给逝者的，除是给天道的")
    f.save(OUT)

def f1382b_placeholder():
    pass

def f1383b():
    f=Fig("补节：迟而不省","lj1383b-bu-zhun")
    f.t(150,120,"常",10,OCH); f.t(560,120,"三年而后葬",10,OCH)
    for i,(x,y,lab) in enumerate([(180,150,"期：练"),(180,200,"再期：祥"),(180,250,"禫")]):
        f.rect(x-46,y-16,92,32,stroke=LG,lw=0.8)
        f.t(x,y+4,lab,9,LG)
    for i,(x,y,lab) in enumerate([(560,150,"祔后明月：练"),(560,200,"又明月：祥")]):
        f.rect(x-70,y-16,140,32,stroke=BR,lw=1.0)
        f.t(x,y+4,lab,9,BR)
    f.rect(500,234,120,32,stroke=LG,lw=0.8,dash="4 3"); f.t(560,254,"不禫",9,LG)
    f.t(380,300,"两祭必异月，祥毕即除",9,BR)
    f.t(380,330,"补不是赶：按原来的步子补",9,LG)
    f.t(380,382,"时间错位，则重排而非硬套",9,BR)
    f.concl("礼对延误者的态度：补上，但按原步补")
    f.save(OUT)

def f1384b():
    f=Fig("代办之界：随关系递减","lj1384b-san-deng-zhi")
    rows=[("大功之亲主丧",2,"练・祥二祭"),("小功・緦麻主",1,"练祭可也"),("朋友",1,"虞・祔而已")]
    for i,(a,n,b) in enumerate(rows):
        y=140+i*70
        f.t(180,y+5,a,9,INK,"end")
        for k in range(n):
            f.rect(210+k*40,y-12,32,24,stroke=BR if i==0 else LG,lw=0.9 if i==0 else 0.7)
        f.t(380,y+5,b,9,BR if i==0 else LG,"start")
    f.t(380,352,"代行不代情，然礼不可废",9,BR)
    f.t(380,382,"不是不肯多办，是不许逾分",9,LG)
    f.concl("代办办到哪里为止：礼把深度精确系在关系上")
    f.save(OUT)

def f1385b():
    f=Fig("一丝之服：为后而设","lj1385b-bu-bie")
    f.rect(300,130,160,60,stroke=BR,lw=1.2)
    f.t(380,156,"士",11,OCH); f.t(380,180,"卑：於妾本无服",9,LG)
    f.line(380,190,300,240,color=BR,lw=1.0)
    f.line(380,190,460,240,color=LG,lw=1.0,dash="3 3")
    f.rect(200,240,160,56,stroke=BR,lw=1.0); f.t(280,266,"有子",10,OCH); f.t(280,288,"緦三月",9,BR)
    f.rect(400,240,160,56,stroke=LG,lw=0.9,dash="5 3"); f.t(480,266,"无子",10,LG); f.t(480,288,"已（不服）",9,LG)
    f.t(380,330,"不别贵贱：只问有子无子",9,BR)
    f.t(380,382,"低到三个月的緦，也有明文",9,BR)
    f.concl("五服末梢也认真规定：制度的完整，在它的最低一格")
    f.save(OUT)

def f1386b():
    f=Fig("两把尺子：追与不追","lj1386b-jiang-er-shui")
    f.t(190,120,"从君而服",10,OCH); f.t(560,120,"本有正亲",10,OCH)
    f.line(190,136,190,290,color=LG,lw=1.2,dash="4 3")
    f.line(560,136,560,290,color=BR,lw=1.2)
    f.t(176,166,"君在服中：服",9,LG,"end")
    f.t(176,196,"君已除：不税",9,BR,"end")
    f.t(176,246,"主体既毕",9,LG,"end")
    f.t(176,268,"附从亦毕",9,LG,"end")
    f.t(574,166,"本有正亲",9,BR,"start")
    f.t(574,196,"降在緦小功",9,BR,"start")
    f.t(574,246,"则税之",9,OCH,"start")
    f.t(574,268,"追己之正亲",9,LG,"start")
    f.t(380,320,"判据不同，结论即异",9,BR)
    f.t(380,352,"礼不肯用一把尺子量所有情形",9,LG)
    f.t(380,384,"细密处，正是公道处",9,LG)
    f.concl("同一闻丧，两把尺子：各以所从为断")
    f.save(OUT)

for fn in [f1382b,f1383b,f1384b,f1385b,f1386b]: fn()
print("fig171 ok")
