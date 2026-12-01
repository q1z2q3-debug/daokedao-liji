# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1448b():
    f=Fig("追王三代","lj1448b-zhui-wang")
    f.t(380,88,"既事而退，先告天、告社、告祖，而后正名",9,LG)
    steps=[("大王亶父",90,300,BR),("王季历",170,240,LG),("文王昌",250,180,BR)]
    for txt,y,w,c in steps:
        f.rect(300,y,w,42,c,P,1.0 if c==BR else 0.9,None if c==BR else "4,3")
        f.t(300+w/2,y+27,txt,9,INK if c==BR else LG)
    f.t(380,368,"不以诸侯之卑号，临天子之尊",9,BR)
    f.line(120,336,640,336,LINE,0.9)
    f.concl("一断：胜后先退，成名在后")
    f.save(OUT)

def f1449b():
    f=Fig("五辞","lj1449b-wu-ci")
    f.t(380,88,"位、疏数、能见与否，一变则辞变",9,LG)
    rows=[("始见君子","某固愿闻名於将命者",BR),("敌者","某固愿见",LG),
          ("罕见","曰闻名（虽敌亦如君子）",LG),("亟见","曰朝夕",LG),("瞽","曰闻名（不问贵贱）",LG)]
    for i,(a,b,c) in enumerate(rows):
        y=112+i*44
        f.rect(100,y,140,32,c,P,1.0 if c==BR else 0.9,None if c==BR else "4,3")
        f.t(170,y+21,a,9,INK if c==BR else LG)
        f.t(260,y+21,b,8,LG,anchor='start')
    f.t(380,352,"一切辞，皆不直指主人",9,BR)
    f.line(120,326,640,326,LINE,0.9)
    f.concl("一断：不得阶主")
    f.save(OUT)

def f1450b():
    f=Fig("三降之辞","lj1450b-san-jiang")
    f.t(380,88,"吉事以辞相见，凶事以力给事",9,LG)
    rows=[("適有丧者","曰比：比方年力以给事",BR),("童子","曰听事：不敢当相见之礼",LG),
          ("適公卿之丧","曰听役於司徒：轻重唯命",BR)]
    for i,(a,b,c) in enumerate(rows):
        y=120+i*70
        f.rect(120,y,260,46,c,P,1.1 if c==BR else 0.9,None if c==BR else "4,3")
        f.t(250,y+20,a,9,INK if c==BR else LG); f.t(250,y+38,b,8,LG)
        f.line(80,y+23,120,y+23,LINE,0.9)
        if i<2: f.t(95,y+55,"↓",11,BR)
    f.t(380,352,"愈尊其丧，愈卑其辞",9,BR)
    f.line(120,330,640,330,LINE,0.9)
    f.concl("一断：凶事以力不以口")
    f.save(OUT)

def f1451b():
    f=Fig("送礼怎么说","lj1451b-si-ci")
    f.t(380,88,"送君则让给有司，送敌则让给从者",9,LG)
    f.rect(100,116,250,42,BR,P,1.0); f.t(225,143,"送君",10,OCH)
    f.rect(410,116,250,42,BR,P,1.0); f.t(535,143,"送敌",10,OCH)
    f.t(225,196,"致马资於有司",9,LG); f.t(225,226,"致废衣於贾人",9,LG)
    f.t(535,196,"赠从者",9,LG); f.t(535,226,"曰襚",9,LG)
    f.rect(100,262,560,50,LG,P,0.9,"4,3")
    f.t(240,284,"亲者兄弟",9,LG); f.t(470,284,"不以襚进，即陈而已",8,LG)
    f.t(380,340,"物是给人的，辞却指向替人管物者",9,BR)
    f.line(120,360,640,360,LINE,0.9)
    f.concl("一断：赠物不赠人")
    f.save(OUT)

def f1452b():
    f=Fig("生死一条界","lj1452b-shou-shou")
    f.t(380,88,"主於死者入庙，主於生人止於门外",9,LG)
    f.rect(90,112,260,62,BR,P,1.1); f.t(220,140,"赗马",10,INK); f.t(220,162,"入庙门：主於死者",8,LG)
    f.rect(410,112,260,62,LG,P,0.9,"4,3"); f.t(540,140,"赙马与币",10,LG); f.t(540,162,"大白兵车：不入庙门",8,LG)
    f.line(120,206,640,206,LINE,1.2); f.t(150,200,"庙门",8,BR)
    f.rect(120,236,520,54,LG,P,0.9,"4,3")
    f.t(210,258,"赙者既致命，坐委之",8,LG); f.t(470,258,"摈者举之，主人无亲受",8,LG)
    f.t(380,316,"受立授立不坐；尊者短则跪",9,BR)
    f.t(380,344,"不以长临之",9,LG)
    f.concl("一断：哀者不亲受")
    f.save(OUT)

f1448b(); f1449b(); f1450b(); f1451b(); f1452b()
print("ok")
