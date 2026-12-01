# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1443b():
    f=Fig("公子的三种宗","lj1443b-san-bian")
    f.t(380,88,"上不得宗君，下未为后世之宗",9,LG)
    cols=[(70,"有小宗","无大宗","君无適昆弟，庶者为宗","LG"),
          (280,"有大宗","无小宗","君有適昆弟，一宗而已","BR"),
          (490,"无宗","亦莫之宗","公子唯一，两头皆空","LG")]
    for x,a,b,note,c in cols:
        cc=BR if c=="BR" else LG
        f.rect(x,116,200,150,cc,P,1.0 if cc==BR else 0.9,None if cc==BR else "4,3")
        f.t(x+100,146,a,10,INK if cc==BR else LG); f.t(x+100,170,b,10,INK if cc==BR else LG)
        f.t(x+100,206,note,8,LG)
    f.t(380,300,"上不得宗君，下未为祖：故其宗有三",9,BR)
    f.line(120,326,640,326,LINE,0.9)
    f.t(380,352,"位在缝里，礼为之单设一格",9,BR)
    f.concl("一断：过渡之身，不可套常格")
    f.save(OUT)

def f1444b():
    f=Fig("两个「如」字","lj1444b-ru-zi")
    f.t(380,88,"所宗者適则如大宗，所宗者庶则如小宗",9,LG)
    f.rect(250,116,260,46,BR,P,1.2); f.t(380,146,"如",14,INK)
    f.t(380,186,"比照其礼，不冒其名",9,BR)
    f.rect(70,214,270,90,LG,P,1.0); f.t(205,242,"如大宗",10,INK)
    f.t(205,266,"齐衰九月",9,BR); f.t(205,288,"母为小君，妻齐衰三月",8,LG)
    f.rect(420,214,270,90,LG,P,1.0,"4,3"); f.t(555,242,"如小宗",10,LG)
    f.t(555,266,"大功九月",9,LG); f.t(555,288,"母妻无服",8,LG)
    f.t(380,330,"宗由君命，服因厌降",9,BR)
    f.line(120,352,640,352,LINE,0.9)
    f.concl("一断：名与实之间，留一条缝")
    f.save(OUT)

def f1445b():
    f=Fig("服有下界","lj1445b-wu-yi")
    f.t(380,88,"绝族无移服，亲者属也",9,LG)
    ys=[("高祖",100),("曾祖",146),("祖",192),("父",238),("己",284)]
    for a,y in ys:
        f.rect(300,y,160,34,LG,P,0.9,"4,3"); f.t(380,y+22,a,9,LG)
        if y<284: f.line(380,y+34,380,y+46,LINE,0.9)
    f.line(380,318,380,340,BR,1.0)
    f.t(380,362,"族兄弟之子：无移服",9,BR)
    f.t(560,340,"不再旁推",8,LG)
    f.line(120,378,640,378,LINE,0.9)
    f.t(150,200,"亲未尽者，各以其属",8,LG)
    f.concl("一断：亲尽则止，不止则乱")
    f.save(OUT)

def f1446b():
    f=Fig("小情长成大序","lj1446b-xiao-qi-da")
    f.t(380,88,"六个「故」：一环推一环",9,LG)
    steps=[("亲亲",96,292,BR),("尊祖",186,258,LG),("敬宗",276,224,BR),
           ("收族",366,190,LG),("宗庙严",456,156,BR),("重社稷",546,122,LG)]
    for i,(txt,x,y,c) in enumerate(steps):
        f.rect(x,y,96,34,c,P,1.0 if c==BR else 0.9,None if c==BR else "4,3")
        f.t(x+48,y+22,txt,8,INK if c==BR else LG)
        if i<len(steps)-1:
            f.line(x+48,y,x+48,y-12,LINE,0.9)
    f.t(380,344,"起于父母一点之情，终于国本之重",9,LG)
    f.line(120,364,640,364,LINE,0.9)
    f.t(380,386,"大制度，小起点",9,BR)
    f.concl("一断：环断则上者空转")
    f.save(OUT)

def f1447b():
    f=Fig("终点是不被讨厌","lj1447b-wu-yan")
    f.t(380,88,"重社稷而下八环，收于「乐」",9,LG)
    names=["爱百姓","刑罚中","庶民安","财用足","百志成","礼俗刑","然后乐"]
    for i,a in enumerate(names):
        x=70+i*92
        c=BR if i==len(names)-1 else LG
        f.rect(x,120,84,44,c,P,1.2 if i==len(names)-1 else 0.9,None if i==len(names)-1 else "4,3")
        f.t(x+42,147,a,8,INK if c==BR else LG)
        if i<len(names)-1: f.line(x+84,142,x+92,142,LINE,0.9)
    f.t(380,196,"乐者，人乐之无厌也",9,BR)
    f.t(380,226,"财足俗成皆过程，不厌乃成",9,LG)
    f.line(120,258,640,258,LINE,0.9)
    f.t(380,286,"《诗》云：不显不承，无斁於人斯",9,LG)
    f.t(380,322,"德不见而人不忘",9,BR)
    f.concl("一断：礼成之验，在人不厌")
    f.save(OUT)

f1443b(); f1444b(); f1445b(); f1446b(); f1447b()
