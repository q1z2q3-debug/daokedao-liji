# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1463b():
    f=Fig("许事之前先算账","lj1463b-xian-liang")
    f.t(380,88,"量者，量其事意合成否——不问君肯不肯",9,LG)
    f.rect(110,114,240,46,LG,P,0.9,"4,3"); f.t(230,144,"先见君",9,LG)
    f.rect(410,114,240,46,BR,P,1.1); f.t(530,144,"先量事",9,INK)
    f.t(230,184,"而后量",8,LG); f.t(530,184,"而后入",8,BR)
    f.t(230,214,"先应承，后发愁",8,LG); f.t(530,214,"先算账，后开口",8,LG)
    f.t(380,252,"乞假亦然　从事亦然",9,LG)
    f.rect(160,276,440,50,LG,P,0.9,"4,3"); f.t(380,298,"上无怨：怨从轻许生",8,LG); f.t(380,316,"下远罪：罪从妄任生",8,LG)
    f.line(120,346,640,346,LINE,0.9)
    f.concl("一断：不能先许人，再去想")
    f.save(OUT)

def f1464b():
    f=Fig("不越那三寸","lj1464b-shou-bian")
    f.t(380,88,"四不皆往前多探一步：探、贴、揭、弄",9,LG)
    f.rect(300,104,160,40,LG,P,0.9); f.t(380,130,"同　列",9,LG)
    rows=[("窥密","探人之私","生疑"),("旁狎","贴人之身","生争"),
          ("道旧故","揭人之短","损友"),("戏色","弄人之面","失敬")]
    for i,(a,b,c) in enumerate(rows):
        y=160+i*44
        f.rect(100,y,140,34,BR,P,1.0); f.t(170,y+22,a,9,INK)
        f.t(260,y+22,b,8,LG,anchor='start')
        f.t(370,y+22,"则",8,LG); f.t(400,y+22,c,8,BR,anchor='start')
    f.t(380,346,"不越一步，则久",9,BR)
    f.line(120,320,640,320,LINE,0.9)
    f.concl("一断：守边即是自持")
    f.save(OUT)

def f1465b():
    f=Fig("忠可以到更政，不可以到谤君","lj1465b-yi-xian")
    f.t(380,88,"六句皆「有……而无……」：同为一句，只差方向",9,LG)
    pairs=[("谏","讪"),("亡","疾"),("颂","讇"),("谏","骄")]
    for i,(a,b) in enumerate(pairs):
        x=62+i*150
        f.rect(x,110,62,40,BR,P,1.0); f.t(x+31,136,a,11,INK)
        f.rect(x+72,110,62,40,LG,P,0.9,"4,3"); f.t(x+103,136,b,11,LG)
    f.t(380,180,"当面说　／　背后说；走开　／　心里骂",9,BR)
    f.rect(110,204,240,58,LG,P,0.9,"4,3"); f.t(230,226,"怠则张而相之",9,LG); f.t(230,248,"替他张起来，不坐看其堕",8,LG)
    f.rect(410,204,240,58,LG,P,0.9,"4,3"); f.t(530,226,"废则扫而更之",9,LG); f.t(530,248,"荡涤更立，不止补",8,LG)
    f.t(380,296,"谓之社稷之役",10,BR)
    f.line(120,320,640,320,LINE,0.9)
    f.concl("一断：臣之名，以事成")
    f.save(OUT)

def f1466b():
    f=Fig("快慢亲疏皆有度","lj1466b-jie-zou")
    f.t(380,88,"五毋：两戒速，三戒越",9,LG)
    rows=[("毋拔来","来须有渐","速",LG),("毋报往","往须有渐","速",LG),
          ("毋渎神","数近则慢","越",BR),("毋循枉","旧邪不可顺下来自伸","越",BR),
          ("毋测未至","不预度未来","越",BR)]
    for i,(a,b,c,col) in enumerate(rows):
        y=112+i*42
        f.rect(110,y,150,34,col,P,1.0 if col==BR else 0.9,None if col==BR else "4,3")
        f.t(185,y+22,a,9,INK if col==BR else LG)
        f.t(275,y+22,b,8,LG,anchor='start')
        f.t(640,y+22,c,8,BR if c=="越" else LG,anchor='end')
    f.t(380,340,"过犹不及，过即失礼",9,BR)
    f.line(120,320,640,320,LINE,0.9)
    f.concl("一断：快慢亲疏改过知止，皆有度")
    f.save(OUT)

def f1467b():
    f=Fig("先有根，才有游","lj1467b-gen-yu-yu")
    f.t(380,88,"一「依」一「游」：依者根，游者余",9,LG)
    f.rect(140,110,220,70,BR,P,1.2); f.t(250,136,"士",12,INK); f.t(250,158,"依於德：至德敏德孝德",8,LG)
    f.rect(400,110,220,70,BR,P,1.2); f.t(510,136,"工",12,INK); f.t(510,158,"依於法：规矩尺寸",8,LG)
    f.rect(140,196,220,56,LG,P,0.9,"4,3"); f.t(250,218,"游於艺：礼乐射御书数",8,LG); f.t(250,238,"余可博，不可代本",8,LG)
    f.rect(400,196,220,56,LG,P,0.9,"4,3"); f.t(510,218,"游於说：鸿杀所宜",8,LG); f.t(510,238,"知其所以然",8,LG)
    f.t(380,276,"毋訾衣服成器：羡则伤守",9,BR)
    f.t(380,304,"毋身质言语：以身断疑，误在己",9,BR)
    f.line(120,326,640,326,LINE,0.9)
    f.concl("一断：根立得稳，余才可游")
    f.save(OUT)

f1463b(); f1464b(); f1465b(); f1466b(); f1467b()
print("ok")
