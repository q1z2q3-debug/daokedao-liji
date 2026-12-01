# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1407b():
    f=Fig("尊向上，不向内","lj1407b-zun-fang-xiang")
    f.t(380,88,"所压者去，则所伸者来",9,LG)
    f.t(170,124,"父在",9,LG); f.t(570,124,"父没母在",9,OCH)
    f.rect(90,140,160,68,LG,P,0.9,"4,3"); f.t(170,168,"不杖",9,LG); f.t(170,192,"亦不禫",9,LG)
    f.rect(490,140,160,68,BR,P,1.1); f.t(570,168,"得杖",9,INK); f.t(570,192,"又得禫",9,OCH)
    f.line(250,174,490,174,LINE,1.0,"4,3"); f.t(380,164,"父没",8,LG)
    f.t(380,250,"宗子之妻，与宗子同尊",9,BR)
    f.t(380,278,"母之尊只对媳妇，不对儿子的妻",9,LG)
    f.concl("一断：尊是向上的，不是向内的")
    f.save(OUT)

def f1408b():
    f=Fig("礼许推类，必带条件","lj1408b-you-zi")
    f.t(380,88,"慈母一例既立，庶母、祖庶母皆可依之",9,LG)
    rows=[("慈母后",112,"父命乳养，服三年"),("庶母后",162,"妾有子而子死"),("祖庶母后",212,"父之妾，子死今无")]
    for a,y,b in rows:
        f.rect(150,y-18,180,36,BR if a=="慈母后" else LG,P,1.0 if a=="慈母后" else 0.9)
        f.t(240,y+4,a,9,INK); f.t(345,y+4,b,8,LG,'start')
    f.t(120,258,"条件",9,OCH)
    f.rect(150,272,360,50,BR,P,1.0); f.t(330,302,"必尝有子而子死；无子不得立后",9,INK)
    f.t(380,346,"条件随结论一起走",9,LG)
    f.concl("一断：推类之力在理同，不在辈同")
    f.save(OUT)

def f1409b():
    f=Fig("列举不是清单","lj1409b-ji-wen-bu-ju")
    f.t(380,88,"记文举四目，而服三年者皆得禫",9,LG)
    f.t(380,118,"记文所举",9,OCH)
    for i,tt in enumerate(["父","母","妻","长子"]):
        f.rect(120+i*140,132,110,50,BR,P,1.0); f.t(175+i*140,163,tt,10,INK)
    f.t(380,208,"记文不具（疏所补）",9,LG)
    for i,tt in enumerate(["妻为夫","慈母","余三年之服"]):
        f.rect(130+i*170,222,150,44,LG,P,0.9,"4,3"); f.t(205+i*170,250,tt,8,LG)
    f.t(380,296,"服三年者，皆得禫",9,BR)
    f.concl("一断：列举者示其例，非尽其人")
    f.save(OUT)

def f1410b():
    f=Fig("祭有止处","lj1410b-ji-zhi-zhi")
    f.t(380,88,"非正者，子祭而孙止",9,LG)
    f.rect(180,120,150,56,BR,P,1.0); f.t(255,154,"子：祭",9,OCH)
    f.rect(430,120,150,56,LG,P,0.9,"4,3"); f.t(505,154,"孙：止",9,LG)
    f.line(330,148,430,148,LINE,1.0,"4,3"); f.t(380,138,"一世",8,BR)
    f.rect(180,204,400,52,LG,P,0.9,"4,3"); f.t(380,236,"正嫡则世世祭",9,LG)
    f.t(380,292,"恩止於身受之人，祭亦止之",9,BR)
    f.t(380,320,"宁可让它止，不让它假",9,LG)
    f.concl("一断：於子祭，於孙止")
    f.save(OUT)

def f1411b():
    f=Fig("承其位，不承其亲","lj1411b-cheng-wei-bu-cheng-qin")
    f.t(380,88,"宗不可绝，而殇不可为父",9,LG)
    f.rect(90,116,150,56,LG,P,0.9); f.t(165,148,"男子：冠",9,INK)
    f.rect(520,116,150,56,LG,P,0.9); f.t(595,148,"妇人：笄",9,INK)
    f.t(380,150,"成人，不为殇",9,OCH)
    f.rect(110,206,230,58,BR,P,1.0); f.t(225,238,"殇者：无为人父之道",9,INK)
    f.rect(420,206,230,58,BR,P,1.1); f.t(535,238,"为殇后者：承其宗",9,INK)
    f.line(340,235,420,235,LINE,1.0,"4,3")
    f.t(380,300,"以本亲之服服之，事事如子",9,LG)
    f.t(380,330,"所服者亲，所承者宗",9,BR)
    f.concl("一断：位可以承，亲不可以借")
    f.save(OUT)

for fn in [f1407b,f1408b,f1409b,f1410b,f1411b]: fn()
print("figs176 ok")
