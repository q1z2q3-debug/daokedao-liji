# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1339b():
    f=Fig("四路与质文：一格一代","lj1339b-che-zhi-pu-xi")
    rows=[("虞","鸾车・有鸾和","最质"),("夏","钩车・曲舆","渐文"),
          ("殷","大路・木素","反质"),("周","乘路・玉","最文")]
    for i,(a,b,c) in enumerate(rows):
        y=150+i*62
        f.t(180,y+6,a,10,OCH,"end")
        f.rect(200,y-14,300,34,stroke=LG,lw=0.7)
        f.t(350,y+6,b,9,INK)
        f.t(540,y+6,c,9,BR)
    f.t(380,420,"祭天却用殷之大路：最重的礼取最素的器",10,BR)
    f.concl("质文不是一直往前：礼会在最紧要处回头")
    f.save(OUT)

def f1340b():
    f=Fig("四旗四用：场合的语言","lj1340b-qi-zhi-si-yong")
    cells=[("宾","大旂",180,160),("朝","大赤",400,160),("即戎","大白",180,270),("田","大麾",400,270)]
    for lab,q,x,y in cells:
        f.rect(x-90,y-42,180,80,stroke=LG,lw=0.7)
        f.t(x,y-16,lab,11,INK)
        f.t(x,y+12,q,10,BR)
    f.t(380,352,"同一面旗，场不同则旗不同",10,BR)
    f.t(380,388,"标识的规矩，就是说话的语法",10,LG)
    f.concl("有几种标识不重要，重要的是哪一种用于哪一场")
    f.save(OUT)

def f1341b():
    f=Fig("顺正色：三代的鬣与牲","lj1341b-se-zhi-zheng")
    for i,(c,lab) in enumerate([(INK,"黑"),(P,"白"),(OCH,"赤")]):
        x=170+i*140
        f.rect(x-18,180,36,36,stroke=BR if c==P else c,lw=1.2,fill=c)
        f.t(x,242,lab,11,c)
    f.t(380,150,"五方正色：青・赤・黄・白・黑",9,LG)
    f.line(140,286,660,286,LG,0.9)
    f.t(380,318,"夏尚黑（骆之黑鬣）　殷尚白（白身黑首）　周尚赤（黄马赤鬣）",9,BR)
    f.t(380,352,"纯白似凶，故破以黑首",9,LG)
    f.t(380,404,"一切取色，皆顺正色之序",10,BR)
    f.concl("配色是宇宙论的落地：色有正，礼有次")
    f.save(OUT)

def f1342b():
    f=Fig("足与饰：四尊的两轴","lj1342b-zu-yu-shi")
    f.line(180,360,640,360,LG,1.0); f.line(200,140,200,380,LG,1.0)
    f.t(410,392,"饰之繁 →",9,LG)
    f.t(180,130,"足之数 ↑",9,LG)
    pts=[(240,300,"泰（瓦・无饰）",0), (330,330,"著（无足）",1), (480,220,"山罍（画山云）",2), (580,190,"牺象（羽骨）",3)]
    for x,y,lab,_ in pts:
        f.dot(x,y,7,OCH)
        f.t(x+10,y-10,lab,9,BR,"start")
    f.t(380,420,"或用三代，或用四代：随其礼存者用之",10,BR)
    f.concl("一个器物的足与饰，就是它站在哪一代的坐标")
    f.save(OUT)

def f1343b():
    f=Fig("同形异名：盏・斝・爵","lj1343b-ming-ji-li-chang")
    xs=[220,380,540]
    labs=[("盏","玉饰仍雕"),("斝","画禾稼"),("爵","形而不画")]
    for i,(x,(a,b)) in enumerate(zip(xs,labs)):
        f.rect(x-30,180,60,52,stroke=INK,lw=0.9)
        f.t(x,214,a,12,INK)
        f.t(x,258,b,9,BR)
    f.line(160,290,620,290,LG,0.9)
    f.t(380,320,"形同：一爵之形，三足有流",9,LG)
    f.t(380,352,"名异：材质・来源・形制，各取一端",9,BR)
    f.t(380,404,"命名即立场",10,BR)
    f.concl("同一功能，几代几个名字——名字里藏着每代要强调的那一点")
    f.save(OUT)

for fn in [f1339b,f1340b,f1341b,f1342b,f1343b]: fn()
print("figs162 done")
