# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1309b():
    f=Fig("缓急两档：件数即刻度","lj1309b-er-yi")
    f.rect(120,110,520,190,stroke=LG,lw=0.8)
    f.line(380,110,380,300,LG,0.8)
    f.t(250,136,"二节",11,INK); f.t(250,160,"急",10,OCH)
    f.t(510,136,"一节",11,INK); f.t(510,160,"缓",10,BR)
    f.line(160,190,340,190,OCH,1.6); f.t(250,208,"走",11,OCH)
    f.line(420,190,600,190,BR,0.9); f.t(510,208,"趋",11,BR)
    f.t(250,246,"屦不及著",9,LG); f.t(510,246,"车不及驾",9,LG)
    f.t(380,330,"近则舍屦，远则舍车",10,BR)
    f.t(380,362,"所舍者，皆是此刻最贴身之物",10,LG)
    f.concl("急缓不是形容词，是可数的档；应命不是态度，是舍下什么")
    f.save(OUT)

def f1310b():
    f=Fig("一拜之线：下者先施","lj1310b-yi-bai")
    f.line(250,120,250,320,LG,1.0)
    f.line(510,120,510,320,LG,1.0)
    f.t(250,106,"士",11,INK); f.t(510,106,"大夫",11,INK)
    f.arr(276,170,484,160,BR,1.1); f.t(380,144,"士先拜・进面",9,BR)
    f.arr(484,215,276,225,LG,1.0); f.t(380,204,"大夫答拜",9,LG)
    f.line(340,264,420,244,OCH,1.2); f.line(420,264,340,244,OCH,1.2)
    f.t(380,282,"士走避，不敢当",9,OCH,'middle')
    f.t(380,336,"不敌则只受一拜，敌则相对而拜",10,BR)
    f.t(380,368,"礼之等差，写在谁先出手、谁可退避",10,LG)
    f.concl("位下者先伸手，位上者只答一次；答得越多，越失其重")
    f.save(OUT)

def f1311b():
    f=Fig("四声配四方：劳逸各归其侧","lj1311b-si-sheng")
    f.rect(120,110,240,150,stroke=LG,lw=0.8)
    f.rect(400,110,240,150,stroke=LG,lw=0.8)
    f.t(240,100,"右：事与民，可劳",10,BR); f.t(520,100,"左：君与物，宜逸",10,BR)
    f.t(200,170,"徵",14,OCH); f.t(290,170,"角",14,OCH)
    f.t(200,220,"事",9,LG); f.t(290,220,"民",9,LG)
    f.t(470,170,"宫",14,BR); f.t(560,170,"羽",14,BR)
    f.t(470,220,"君",9,LG); f.t(560,220,"物",9,LG)
    f.line(380,110,380,260,LG,0.9,"4,3")
    f.t(240,290,"动之方",9,OCH); f.t(520,290,"静之方",9,BR)
    f.ring(240,330,12,INK,1.0) if hasattr(f,'ring') else f.dot(240,330,8,INK)
    f.t(240,368,"周还中规：转要圆",9,BR)
    f.rect(496,318,48,26,stroke=INK,lw=0.9)
    f.t(520,368,"折还中矩：折要方",9,BR)
    f.concl("把「该动」与「该静」分给左右两侧——身体先替人分好了工")
    f.save(OUT)

def f1312b():
    f=Fig("四境一佩：鸣与不鸣","lj1312b-jue-bi")
    cells=[("君在",160,116,"左结右设","不鸣",OCH),("居处",400,116,"设佩","鸣",BR),
           ("朝君",160,262,"结左","不鸣",OCH),("齐戒",400,262,"綪结佩・爵韠","愈不鸣",OCH)]
    for lab,x,y,how,snd,c in cells:
        f.rect(x,y,220,110,stroke=LG,lw=0.8)
        f.t(x+110,y+26,lab,11,INK)
        f.t(x+110,y+56,how,9,LG)
        f.t(x+110,y+88,snd,10,c)
    f.t(380,404,"凡带必有佩玉，唯丧则去",10,BR)
    f.t(380,432,"丧主於哀：去饰是哀的一部分",10,LG)
    f.concl("同一副佩玉，四个场合四种声；礼用「响不响」表态")
    f.save(OUT)

def f1313b():
    f=Fig("五阶之外：孔子象环","lj1313b-xiang-huan")
    steps=[("天子",140,140,"白玉"),("公侯",215,170,"山玄"),("大夫",290,200,"水苍"),("世子",365,230,"瑜玉"),("士",440,260,"瓀玟")]
    for lab,x,top,yu in steps:
        f.line(x,top,x,300,INK,1.2)
        f.line(x-6,top,x+6,top,INK,1.2)
        f.t(x,top-12,lab,10,INK)
        f.t(x,318,yu,8,LG)
    f.line(96,300,700,300,LG,0.8)
    f.t(520,180,"象环五寸",10,OCH)
    f.ring(520,220,26,OCH,1.3) if hasattr(f,'ring') else f.dot(520,220,18,OCH)
    f.arr(560,262,560,296,OCH,0.9)
    f.t(520,282,"綦组绶",9,LG)
    f.t(380,356,"谦不比德，亦不事也",10,BR)
    f.t(380,384,"有资格登顶的人，自己退下一格",10,LG)
    f.concl("等级的顶端，站着一个自愿降等的人——这才是礼的收梢")
    f.save(OUT)

for fn in [f1309b,f1310b,f1311b,f1312b,f1313b]: fn()
print("figs156 done")
