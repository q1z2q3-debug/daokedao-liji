# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1319b():
    f=Fig("盛礼不崇曲敬：力气有去处","lj1319b-sheng-li")
    f.rect(120,120,230,130,stroke=LG,lw=0.8)
    f.t(235,152,"礼盛",11,INK)
    f.t(235,186,"大裘・路车",9,LG)
    f.t(235,218,"充美于内",9,BR)
    f.rect(430,120,210,130,stroke=LG,lw=0.8)
    f.t(535,152,"礼不盛",11,INK)
    f.t(535,186,"裼・式",9,LG)
    f.t(535,218,"见美于外",9,BR)
    f.t(380,290,"大事不崇曲敬",10,BR)
    f.t(380,320,"省的是装饰，不是本分",10,LG)
    f.t(380,368,"敬的力气有限，须用得其所",9,OCH)
    f.concl("礼愈大，末节愈省——不是不敬，是敬有它该去的地方")
    f.save(OUT)

def f1320b():
    f=Fig("手泽与口泽：器物成了遗物","lj1320b-shou-ze")
    f.rect(110,120,220,190,stroke=LG,lw=0.8)
    f.rect(468,120,220,130,stroke=LG,lw=0.8)
    f.line(130,160,230,160,LG,0.9); f.line(130,182,230,182,LG,0.9); f.line(130,204,210,204,LG,0.9)
    f.t(220,252,"父之书",10,INK)
    f.t(220,282,"手泽存：不忍读",9,OCH)
    f.path("M 490,146 Q 560,180 490,214",stroke=INK,lw=1.0,fill="none")
    f.path("M 620,146 Q 560,180 620,214",stroke=INK,lw=1.0,fill="none")
    f.line(490,214,620,214,INK,1.0)
    f.t(556,258,"母之杯圈",10,INK)
    f.t(556,286,"口泽存：不忍饮",9,OCH)
    f.t(380,344,"不能，不是不许，是心里过不去",10,BR)
    f.t(380,374,"物之所以为遗物，不在贵贱，在有痕",10,LG)
    f.concl("礼到极处，落在一样沾过手、沾过口的东西上")
    f.save(OUT)

def f1321b():
    f=Fig("公事闑西，私事闑东","lj1321b-nie-cheng")
    f.line(380,120,380,320,BR,3.0); f.t(380,108,"闑",10,INK)
    f.line(160,180,600,180,LG,1.0); f.t(380,168,"",8,LG)
    f.arr(420,200,470,250,BR,1.0); f.t(500,214,"公事：自闑西",9,BR,'start')
    f.t(500,244,"聘、享（宾礼）",8,LG,'start')
    f.arr(340,200,290,250,LG,1.0); f.t(270,214,"私事：自闑东",9,BR,'end')
    f.t(270,244,"觌、面（臣礼）",8,LG,'end')
    f.t(150,300,"宾入不中门，不履阈",9,OCH,"start")
    f.t(380,356,"同一人，视事之公私而两入",10,BR)
    f.t(380,386,"身分之变，先变在门槛上",10,LG)
    f.concl("门槛是一道可以读的书：你从哪边进，就说明了你是谁")
    f.save(OUT)

def f1322b():
    f=Fig("徐趋与疾趋","lj1322b-xu-ji")
    f.t(380,110,"徐趋：迹有定节",10,BR)
    for k in range(5):
        f.dot(180+k*40,150,4,INK)
    f.t(380,178,"接武・继武・中武",9,LG)
    f.t(380,220,"疾趋：疏数自若",10,BR)
    for x in (170,230,270,330,420,500):
        f.dot(x,254,4,OCH)
    f.t(380,282,"屦头常起，手足毋移",9,LG)
    f.line(140,310,620,310,LG,0.8,"4,3")
    f.t(380,340,"速度可以变，身形不可以散",10,BR)
    f.t(380,372,"贵贱同然：快时也须直且正",10,LG)
    f.concl("礼不禁止快，只要求快的时候仍然直")
    f.save(OUT)

def f1323b():
    f=Fig("步态四形","lj1323b-si-xing")
    cells=[("圈豚行",160,120,"转足循地"),("齐如流",400,120,"裳边曳地"),
           ("端行・颐霤如矢",160,264,"直身如箭"),("弁行・剡剡起屦",400,264,"急行屦起")]
    for lab,x,y,note in cells:
        f.rect(x,y,220,104,stroke=LG,lw=0.8)
        f.t(x+110,y+34,lab,11,INK)
        f.t(x+110,y+72,note,9,LG)
    f.t(380,400,"席上亦然：狭处更须慢",9,OCH)
    f.t(380,428,"执龟玉：举前曳踵，蹜蹜如也",10,BR)
    f.concl("礼不只规定快慢，还规定脚怎么落地")
    f.save(OUT)

for fn in [f1319b,f1320b,f1321b,f1322b,f1323b]: fn()
print("figs158 done")
