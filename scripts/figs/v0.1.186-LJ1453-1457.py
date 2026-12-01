# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1453b():
    f=Fig("把断语收成一个乎","lj1453b-yi-hu")
    f.t(380,88,"不斥人：虽已知之，犹疑而称乎",9,LG)
    f.rect(90,116,250,46,BR,P,1.0); f.t(215,146,"问品味",9,INK)
    f.rect(420,116,250,46,BR,P,1.0); f.t(545,146,"问道艺",9,INK)
    f.t(215,196,"子亟食於某乎",9,LG); f.t(215,222,"问其数食，不问尝否",8,LG)
    f.t(545,196,"子习於某乎",9,LG); f.t(545,222,"道难故称习",8,LG)
    f.t(545,248,"子善於某乎",9,LG); f.t(545,272,"艺易故称善",8,LG)
    f.t(215,262,"「乎」者，谦退之辞",8,BR)
    f.t(380,320,"知而问，问而不定",9,BR)
    f.line(120,344,640,344,LINE,0.9)
    f.concl("一断：不斥人")
    f.save(OUT)

def f1454b():
    f=Fig("四个不，一个念","lj1454b-nian-zhi-dong")
    f.t(380,88,"戒皆在心：一念之动，礼先治之",9,LG)
    rows=[("不疑在躬","不明之事不留在身",BR),("不度民械","不盘算人家器物",LG),
          ("不愿於大家","不羡富贵，非分而愿必有乱心",LG),("不訾重器","不思玩珍宝，玩则怨己贫",LG)]
    for i,(a,b,c) in enumerate(rows):
        y=112+i*46
        f.rect(110,y,150,34,c,P,1.0 if c==BR else 0.9,None if c==BR else "4,3")
        f.t(185,y+22,a,9,INK if c==BR else LG)
        f.t(280,y+22,b,8,LG,anchor='start')
    f.t(380,336,"禁手之前，先禁念",9,BR)
    f.line(120,310,640,310,LINE,0.9)
    f.concl("一断：见人之有，不动己心")
    f.save(OUT)

def f1455b():
    f=Fig("扫与拚","lj1455b-qi-fen")
    f.t(380,88,"远宾广扫曰扫，近宾扫席前曰拚",9,LG)
    f.rect(90,116,270,74,BR,P,1.1); f.t(225,142,"扫",11,INK); f.t(225,164,"外内俱扫：涤荡",8,LG); f.t(225,182,"远路大宾",8,LG)
    f.rect(400,116,270,74,LG,P,0.9,"4,3"); f.t(535,142,"拚",11,LG); f.t(535,164,"止扫席前：除秽",8,LG); f.t(535,182,"近路小宾",8,LG)
    f.t(380,224,"名不同，功亦不同",9,BR)
    f.rect(120,250,240,50,LG,P,0.9,"4,3"); f.t(240,272,"拚席不以鬛",9,LG); f.t(240,290,"扫地之帚不洁",8,LG)
    f.rect(400,250,240,50,BR,P,1.0); f.t(520,272,"执箕膺擖",9,INK); f.t(520,290,"箕舌自向胸前",8,LG)
    f.t(380,330,"秽器不向尊者",9,BR)
    f.line(120,352,640,352,LINE,0.9)
    f.concl("一断：小事亦有分寸")
    f.save(OUT)

def f1456b():
    f=Fig("先问心，再问龟","lj1456b-yi-yu-zhi")
    f.t(380,88,"不贰问；大卜先问义与志与",9,LG)
    f.rect(280,110,200,46,BR,P,1.2); f.t(380,140,"问卜筮",10,INK)
    f.rect(130,196,200,64,LG,P,1.0); f.t(230,220,"义与",10,LG); f.t(230,244,"正事：可问",8,LG)
    f.rect(430,196,200,64,LG,P,0.9,"4,3"); f.t(530,220,"志与",10,LG); f.t(530,244,"私意：否",8,LG)
    f.line(340,156,230,196,BR,0.9); f.line(420,156,530,196,LG,0.9)
    f.t(380,296,"心贰则龟妄：不诚之占是自欺",9,BR)
    f.t(380,328,"一问而定，不再三",9,LG)
    f.line(120,352,640,352,LINE,0.9)
    f.concl("一断：诚在问者，不在龟")
    f.save(OUT)

def f1457b():
    f=Fig("敬在不问","lj1457b-jing-zai-bu-rao")
    f.t(380,88,"五条皆「不」：少问一句，多敬一分",9,LG)
    names=["不问年","不将命","见则面","不请所之","丧俟事"]
    for i,a in enumerate(names):
        x=70+i*128
        c=BR if i in (0,3) else LG
        f.rect(x,112,110,52,c,P,1.0 if c==BR else 0.9,None if c==BR else "4,3")
        f.t(x+55,142,a,8,INK if c==BR else LG)
    f.t(380,196,"不见则隐，不犆吊",9,BR)
    f.t(380,232,"皆「不敢烦动」",9,LG)
    f.line(120,262,640,262,LINE,0.9)
    f.t(380,288,"尊者或有不便言之处",9,LG)
    f.t(380,322,"敬表现为不打扰",9,BR)
    f.concl("一断：不多一句")
    f.save(OUT)

f1453b(); f1454b(); f1455b(); f1456b(); f1457b()
print("ok")
