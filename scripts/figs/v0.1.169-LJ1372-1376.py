# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1372b():
    f=Fig("共牲不主体：一祭两分","lj1372b-gong-xing")
    f.rect(120,150,190,110,stroke=LG,lw=0.9)
    f.t(215,180,"庶子",10,OCH)
    f.t(215,208,"共其牲物",9,BR)
    f.t(215,236,"出物而不行礼",8,LG)
    f.rect(470,150,190,110,stroke=BR,lw=1.2)
    f.t(565,180,"宗子",10,OCH)
    f.t(565,208,"主其体",9,BR)
    f.t(565,236,"行礼而不出物",8,LG)
    f.line(320,205,470,205,color=BR,lw=1.0,dash="5 3")
    f.t(395,196,"一祭",9,BR)
    f.t(380,318,"资与礼分人：一族之事，从来不是一人做完",9,BR)
    f.t(380,352,"分得清，才不至于一族数祭",9,LG)
    f.concl("共而不主：出资的不行礼，行礼的不出资")
    f.save(OUT)

def f1373b():
    f=Fig("不祭：一种归属的标记","lj1373b-bu-ji-shi-shu")
    f.t(380,120,"一族只有一条向上的线",9,LG)
    f.line(380,140,380,300,color=BR,lw=1.4)
    for y,lab in [(168,"祢（父）"),(220,"祖"),(272,"曾祖")]:
        f.rect(300,y-18,160,36,stroke=LG,lw=0.8)
        f.t(380,y+2,lab,9,INK)
    f.rect(120,152,150,50,stroke=BR,lw=1.0)
    f.t(195,176,"宗子立庙",9,OCH); f.t(195,194,"在此行礼",8,LG)
    f.line(270,177,300,172,color=BR,lw=1.0)
    f.rect(120,236,150,50,stroke=LG,lw=0.8,dash="4 3")
    f.t(195,260,"庶子共牲",9,LG); f.t(195,278,"不自立庙",8,LG)
    f.line(270,261,300,228,color=LG,lw=0.8,dash="3 3")
    f.t(600,196,"无庙者不祭",9,LG)
    f.t(600,220,"非无权，是归属",9,BR)
    f.t(380,352,"「不」字处，正见「属」字",9,BR)
    f.concl("礼以「不祭」表明归属：一庙只容一主")
    f.save(OUT)

def f1374b():
    f=Fig("四轴：繁文背后的算式","lj1374b-fan-jian-si")
    axes=[("亲亲","父母・子：服最重",120),("尊尊","祖以上：尊而服轻",220),("长长","兄与旁亲：以年为序",320),("有别","男女：同亲而异服",420)]
    for lab,note,x in axes:
        f.line(x,120,x,300,color=BR,lw=1.2)
        f.t(x,106,lab,10,OCH)
        f.t(x,322,note,8,LG)
    f.t(580,160,"二百余条",10,INK)
    f.t(580,182,"皆由此四轴",9,LG)
    f.line(120,260,420,260,color=LG,lw=0.8,dash="4 3")
    f.t(380,352,"任何一条服，先问：属哪一轴",9,BR)
    f.t(380,382,"两轴相冲，则问谁让：此为隆杀之算",9,LG)
    f.concl("繁者，四轴之交：看懂四轴，服制即成算式")
    f.save(OUT)

def f1375b():
    f=Fig("义绝则无所施服","lj1375b-yi-jue")
    f.rect(280,130,200,56,stroke=BR,lw=1.2)
    f.t(380,158,"妾从女君",10,OCH); f.t(380,178,"服女君之党",9,BR)
    f.line(380,186,380,220,color=BR,lw=1.0)
    f.rect(280,220,200,50,stroke=LG,lw=0.9,dash="4 3")
    f.t(380,246,"俱出（义绝）",10,LG)
    f.line(380,270,380,290,color=LG,lw=1.0,dash="3 3")
    f.rect(180,290,150,40,stroke=BR,lw=0.9); f.t(255,316,"女君犹为子期",9,OCH)
    f.rect(410,290,150,40,stroke=LG,lw=0.9,dash="5 3"); f.t(485,316,"妾无施服",9,LG)
    f.line(380,290,330,290,color=LG,lw=0.8); f.line(380,290,410,290,color=LG,lw=0.8)
    f.t(380,352,"同一件事，两人两服：义在则服，义绝则无",9,BR)
    f.t(380,384,"关系一断，附带之服全消",9,LG)
    f.concl("凡借来的关系，都带失效条款：礼在这里很清醒")
    f.save(OUT)

def f1376b():
    f=Fig("名与位：最高祭的资格","lj1376b-ming-yu-wei")
    f.rect(300,120,160,56,stroke=BR,lw=1.4)
    f.t(380,148,"王位",11,OCH); f.t(380,170,"天子",9,BR)
    f.line(380,176,380,210,color=BR,lw=1.2)
    f.rect(300,210,160,56,stroke=BR,lw=1.2)
    f.t(380,238,"禘（郊天）",10,OCH); f.t(380,258,"祭其所自出",9,LG)
    f.t(200,238,"名",10,OCH); f.t(200,262,"随位而立",9,LG)
    f.t(600,238,"无位",10,LG); f.t(600,262,"则名虚",9,LG)
    f.t(380,318,"诸侯再富，不得郊天",9,BR)
    f.t(380,352,"不是财力问题，是名分问题",9,LG)
    f.t(380,384,"最高规格，与最高身份绑定",9,LG)
    f.concl("不王不禘：六个字，写尽了礼的名分铁律")
    f.save(OUT)

for fn in [f1372b,f1373b,f1374b,f1375b,f1376b]: fn()
print("fig169 ok")
