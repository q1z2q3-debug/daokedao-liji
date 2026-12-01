# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1359b():
    f=Fig("本数与推数：双轨之差","lj1359b-guan-shu-zhi-chai")
    f.line(120,300,640,300,color=BR,lw=1.0)
    xs=[170,320,470,620]
    bens=[50,100,200,300]
    tuis=[60,120,240,360]
    for i,x in enumerate(xs):
        hb=bens[i]*0.5; ht=tuis[i]*0.5
        f.line(x,300,x,300-hb,color=BR,lw=2.0)
        f.dot(x,300-hb,4,color=BR)
        f.t(x,300-hb-10,"%d"%bens[i],8,BR)
        f.line(x+20,300,x+20,300-ht,color=LG,lw=1.0,dash="3 3")
        f.dot(x+20,300-ht,3,color=LG)
        f.t(x+20,300-ht-10,"%d"%tuis[i],8,LG)
    f.t(120,326,"实线＝记文本数　虚线＝郑推之数（半比例示意）",8,LG,"start")
    f.t(380,360,"差以六十为节：60・120・240・360",9,BR)
    f.t(380,392,"郑以算术正记，是注家的一种责任",9,LG)
    f.concl("数字对不上时，注家有两种做法：改数，或者说明数是怎么来的")
    f.save(OUT)

def f1360b():
    f=Fig("八・六・四・二：丧亦不敢僭","lj1360b-ba-liu-si-er")
    rows=[("天子",8,130),("诸侯",6,190),("大夫",4,250),("士",2,310)]
    for a,n,y in rows:
        f.t(150,y+6,a,10,INK,"end")
        for k in range(n):
            x=180+k*54
            f.rect(x,y-16,34,30,stroke=LG,lw=0.8)
            f.line(x+17,y-16,x+17,y-26,color=LG,lw=0.6)
            f.t(x+17,y+6,"翣",8,BR)
        f.t(180+n*54+8,y+6,"%d"%n,9,OCH,"start")
    f.t(400,96,"天子八，诸侯六，大夫四，士二：等差四层",9,LG)
    f.t(380,352,"饰可多，数不可逾：丧礼最不肯含糊",9,BR)
    f.t(380,384,"一翣之差，即一等之差",9,LG)
    f.concl("越是终事，越讲规格：八六四二，一级都僭不得")
    f.save(OUT)

def f1361b():
    f=Fig("美辞与反证：近诬","lj1361b-jin-wu")
    f.rect(70,120,280,180,stroke=LG,lw=0.8)
    f.rect(410,120,280,180,stroke=LG,lw=0.8)
    f.t(210,148,"经之美辞",10,OCH); f.t(550,148,"郑之反证",10,OCH)
    left=[("君臣未尝相弑",180),("礼乐未尝相变",212),("天下以为有道之国",244)]
    for a,y in left:
        f.t(210,y,a,9,INK)
    right=[("春秋时鲁三君弑",180),("士之有诔，由庄公始",212),("妇人髽而吊，始於台骀",244)]
    for a,y in right:
        f.t(550,y,a,9,INK)
    f.xmark(380,210,8,color=OCH,lw=1.5)
    f.t(380,190,"近诬",10,OCH)
    f.t(380,330,"郑：此盖盛周公之德耳",9,BR)
    f.t(380,360,"经言其盛，注言其诬：两说并置，读者自择",9,LG)
    f.concl("凡「未尝」之辞，都该找一份反证：不使颂辞冒充史实")
    f.save(OUT)

for fn in [f1359b,f1360b,f1361b]: fn()
print("fig166 ok")
