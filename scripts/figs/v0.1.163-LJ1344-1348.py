# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1344b():
    f=Fig("灌之三步：先下而后上","lj1344b-san-zun-san-shao")
    steps=[("取尊","酌於彝",210),("以勺","挹而出",380),("灌地","降神",550)]
    for i,(a,b,x) in enumerate(steps):
        f.rect(x-70,150,140,84,stroke=BR,lw=0.9)
        f.t(x,186,a,12,INK); f.t(x,212,b,9,LG)
        if i<2: f.arr(x+74,192,x+126,192)
    f.t(380,300,"尊以盛，勺以挹，地以受",10,BR)
    f.t(380,330,"三器各司一步，一步不可省",9,LG)
    f.concl("礼之始，先下而后上：不先降神，不敢献人")
    f.save(OUT)

def f1345b():
    f=Fig("质文两端：源在最朴","lj1345b-san-wu-zhi-zhi")
    f.line(120,250,640,250,color=BR,lw=1.0)
    f.line(120,250,120,238,color=BR); f.line(640,250,640,238,color=BR)
    f.t(120,224,"上古：土鼓・块桴・苇籥",9,OCH,"start")
    f.t(640,224,"四代：玉磬・琴瑟・拊搏",9,BR,"end")
    xs=[200,300,400,500,600]
    for x in xs:
        f.dot(x,250,4,LG)
    f.t(380,300,"由土而玉，由苇而丝：渐文",10,INK)
    f.t(380,330,"然文愈盛，愈须记其源",9,LG)
    f.concl("礼有源流：能上溯到土与草，才不算断了根")
    f.save(OUT)

def f1346b():
    f=Fig("一乐之始终：柷起敔止","lj1346b-jie-yu-sheng")
    f.line(120,210,640,210,color=BR,lw=0.8)
    f.t(120,190,"柷：起",9,OCH,"start"); f.t(640,190,"敔：止",9,OCH,"end")
    f.rect(150,150,40,60,stroke=OCH,lw=1.0)
    f.rect(570,150,40,60,stroke=OCH,lw=1.0)
    for i,x in enumerate([250,340,430,510]):
        f.dot(x,210,3.6,LG)
        f.t(x,240,["拊搏","玉磬","大琴","大瑟"][i],8,LG)
    f.t(380,296,"中段诸器只负责声，两端二器负责界",10,INK)
    f.t(380,326,"无界之乐，声愈盛而愈散",9,LG)
    f.concl("乐不可无始无终：谁起谁止，比奏什么更要紧")
    f.save(OUT)

def f1347b():
    f=Fig("毁与不毁：留两座","lj1347b-bu-hui-zhi-miao")
    cols=[130,240,350,460,570]
    labs=["庙一","庙二","文世室","武世室","庙五"]
    for i,x in enumerate(cols):
        if labs[i] in ("文世室","武世室"):
            f.rect(x-40,150,80,110,stroke=BR,lw=1.4)
        else:
            f.rect(x-40,150,80,110,stroke=LG,lw=0.7,dash="4 3")
        f.t(x,200,labs[i],9,INK if labs[i] in ("文世室","武世室") else LG)
        f.t(x,226,"不毁" if labs[i] in ("文世室","武世室") else "可迁",8,BR if labs[i] in ("文世室","武世室") else LG)
    f.t(350,300,"虚者为昭穆之常，实者为国之本",10,BR)
    f.t(350,330,"二者并存，庙制乃立",9,LG)
    f.concl("一国之庙，总要有两座不拆：一记其文，一记其武")
    f.save(OUT)

def f1348b():
    f=Fig("四名四职：一一相当","lj1348b-si-ming-si-zhi")
    rows=[("虞・米廪","详：考礼详事",OCH),("夏・序","序：次序王事",INK),("殷・瞽宗","宗：祭乐祖",INK),("周・泮宫","班：班政教",INK)]
    for i,(a,b,c) in enumerate(rows):
        y=150+i*58
        f.rect(150,y-16,200,38,stroke=LG,lw=0.8)
        f.t(250,y+8,a,10,c)
        f.line(360,y+2,410,y+2,color=LG,lw=0.8)
        f.t(420,y+8,b,9,BR,"start")
    f.t(380,410,"四学并立，非四选一，是四职俱备",10,BR)
    f.concl("名即其职：改一个名字，就是改一份职责")
    f.save(OUT)

for fn in [f1344b,f1345b,f1346b,f1347b,f1348b]: fn()
print("fig163 ok")
