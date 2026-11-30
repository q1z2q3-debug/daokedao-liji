# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, INK, OCH, BR, LG, LINE, P
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1299b():
    f=Fig("五裘五裼：色必相称","lj1299b-wu-qiu")
    items=[("狐白","锦衣",0),("狐青","玄绡",2),("麛","绞衣",3),("羔","缁衣",4),("狐","黄衣",1)]
    for i,(qiu,ti,n) in enumerate(items):
        x=120+i*128
        f.rect(x-42,150,84,110,stroke=INK,lw=0.9)
        for k in range(n): f.line(x-34,172+k*24,x+34,172+k*24,LG,0.6)
        f.t(x,138,qiu,10,BR)
        f.line(x,260,x,282,LG,0.7)
        f.t(x,296,ti,9,OCH)
    f.t(380,340,"士不衣狐白・犬羊之裘不裼",10,BR)
    f.t(380,372,"纯者在上，饰者在中，素者在下",10,LG)
    f.concl("配得相称才算礼：色不逢则不成服")
    f.save(OUT)

def f1300b():
    f=Fig("见美与充美：藏露有主","lj1300b-jian-cang")
    f.rect(120,110,220,140,stroke=INK,lw=0.9)
    f.rect(150,136,80,54,stroke=BR,lw=1.0)
    f.t(190,182,"内",9,BR)
    f.t(230,104,"裼：露",11,INK)
    f.t(230,270,"享・君在・无事",9,OCH)
    f.rect(420,110,220,140,stroke=INK,lw=0.9)
    f.rect(420,110,220,46,stroke=BR,lw=1.0)
    f.t(530,140,"覆",9,BR)
    f.t(530,104,"袭：藏",11,INK)
    f.t(530,270,"聘・吊・尸・执玉",9,OCH)
    f.arr(348,180,412,180,BR,0.9)
    f.t(380,168,"转",9,LG)
    f.t(380,318,"敬在君则以文，敬在父则以质",10,BR)
    f.t(380,348,"藏是暂的，事毕即还其常",10,LG)
    f.concl("露与藏不看心情，看所敬是谁")
    f.save(OUT)

def f1301b():
    f=Fig("笏之五等：纯与饰","lj1301b-hu-wu-deng")
    rows=[(110,"天子","球玉","纯"),(160,"诸侯","象","纯"),(210,"大夫","鱼须文竹","饰"),(260,"士","竹本象","饰")]
    for y,who,cai,kind in rows:
        f.rect(110,y,90,30,stroke=INK,lw=0.9)
        f.t(155,y+21,who,10,INK)
        f.line(206,y+15,300,y+15,BR,1.2 if kind=="纯" else 0.9,"4,3" if kind=="饰" else None)
        f.t(320,y+20,cai,10,BR,'start')
        f.t(560,y+20,kind,10,OCH,'start')
    f.line(548,100,548,300,LG,0.8)
    f.t(380,332,"纯玉・纯象在上，饰竹在下",10,BR)
    f.t(380,364,"『可也』是许其饰，不许其僭",10,LG)
    f.concl("材之纯杂，就是位之高低")
    f.save(OUT)

def f1302b():
    f=Fig("笏：能用然后有形","lj1302b-hu-yong")
    f.rect(150,104,40,240,stroke=INK,lw=0.9)
    f.rect(150,214,40,20,stroke=BR,lw=1.0)
    f.line(120,104,120,344,LG,0.8)
    f.t(108,230,"二尺六寸",9,BR,'end')
    f.line(196,214,236,214,LG,0.8)
    f.t(246,220,"中博三寸",9,OCH,'start')
    for y,lab in [(140,"指画"),(210,"书命"),(286,"尽记")]:
        f.rect(330,y-24,190,40,stroke=INK,lw=0.9)
        f.t(425,y+3,lab,10,INK)
        f.line(212,y-4,322,y-4,LG,0.7)
    f.t(380,372,"饰从用生：先能记，后论等",10,BR)
    f.concl("先看器物能不能用，再谈规格")
    f.save(OUT)

def f1303b():
    f=Fig("五等之带：料与饰","lj1303b-dai-wu-deng")
    rows=[(104,"天子","素・朱里","1.00"),(160,"诸侯","素","1.00"),(216,"大夫","素","0.52"),(272,"士","练","0.18"),(328,"居士・弟子","锦・缟","0.00")]
    x0,x1=250,620
    for y,who,liao,fr in rows:
        f.rect(x0,y,x1-x0,28,stroke=INK,lw=0.9)
        f.t(240,y+20,who,10,INK,'end')
        f.t(660,y+20,liao,9,BR,'start')
        w=(x1-x0)*float(fr)
        if w>0:
            f.line(x0,y+24,x0+w,y+24,BR,1.6)
        else:
            f.line(x0,y+24,x0+80,y+24,LG,1.2,"4,3")
    f.line(250,92,250,364,LG,0.6,'')
    f.t(380,392,"四等用料各异，一处以组同之",10,BR)
    f.concl("等差减在看不见的地方，同一处相同礼才立得住")
    f.save(OUT)

for fn in [f1299b,f1300b,f1301b,f1302b,f1303b]: fn()
print("figs154 done")
