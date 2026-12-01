# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1468b():
    f=Fig("美皆为仪","lj1468b-yi-wei-yi")
    f.t(380,88,"五个「美」，郑玄皆读为「仪」：不是好看，是该有的样子",9,LG)
    rows=[("言语","穆穆皇皇","美大"),("朝廷","济济翔翔","宽舒"),
          ("祭祀","齐齐皇皇","严正而心有所往"),("车马","匪匪翼翼","动中有序"),
          ("鸾和","肃肃雍雍","敬而和")]
    for i,(a,b,c) in enumerate(rows):
        y=108+i*38
        f.rect(90,y,120,30,BR if i==2 else LG,P,1.0 if i==2 else 0.9,None if i==2 else "4,3")
        f.t(150,y+21,a,9,INK if i==2 else LG)
        f.t(250,y+21,b,10,LG,anchor='start')
        f.t(470,y+21,c,8,LG,anchor='start')
    f.t(380,318,"五容皆「仪」：礼落在气象上",9,BR)
    f.line(120,296,640,296,LINE,0.9)
    f.concl("一断：样子对了，事才成")
    f.save(OUT)

def f1469b():
    f=Fig("只报能，不加一辞","lj1469b-shi-bao")
    f.t(380,88,"问其子长幼，答其能否：三世三业，一句不虚",9,LG)
    rows=[("国君之子","社稷之事","能御／未能御",BR),
          ("大夫之子","乐人之事","能正於乐人／未能",LG),
          ("士之子","耕","能负薪／未能负薪",LG)]
    for i,(a,b,c,col) in enumerate(rows):
        y=112+i*54
        f.rect(90,y,150,40,col,P,1.1 if col==BR else 0.9,None if col==BR else "4,3")
        f.t(165,y+26,a,9,INK if col==BR else LG)
        f.t(310,y+26,b,9,LG,anchor='start')
        f.t(455,y+26,c,8,LG,anchor='start')
    f.t(380,300,"长则「能」，幼则「能」或「未能」",9,BR)
    f.t(380,326,"不问才，只问事",9,LG)
    f.line(120,344,640,344,LINE,0.9)
    f.concl("一断：如实报其能，胜过夸其聪")
    f.save(OUT)

def f1470b():
    f=Fig("仪随所执所处所服而变","lj1470b-sui-jing")
    f.t(380,88,"三不趋、二不：境一改，仪即改",9,LG)
    rows=[("执玉执龟筴","於重器","恐倾跌",BR),("堂　上","於近尊","趋则失敬",LG),
          ("城　上","於迫狭","趋则危",LG),("武　车","不以容礼下人","兵车尚武",BR),
          ("介　者","军中之拜肃拜","甲胄不便",BR)]
    for i,(a,b,c,col) in enumerate(rows):
        y=110+i*38
        f.rect(90,y,150,30,col,P,1.0 if col==BR else 0.9,None if col==BR else "4,3")
        f.t(165,y+21,a,9,INK if col==BR else LG)
        f.t(265,y+21,b,8,LG,anchor='start')
        f.t(470,y+21,c,8,LG,anchor='start')
    f.t(380,318,"礼肯为不便让路，不肯为不愿让路",9,BR)
    f.line(120,296,640,296,LINE,0.9)
    f.concl("一断：礼有候，无死格")
    f.save(OUT)

def f1471b():
    f=Fig("常礼不因隆重而膨胀","lj1471b-chang-bian")
    f.t(380,88,"妇人以肃拜为正：赏赐与尊位皆不改其常",9,LG)
    f.rect(280,104,200,44,BR,P,1.2); f.t(380,132,"肃拜为正",11,INK)
    f.rect(100,180,250,58,BR,P,1.0); f.t(225,204,"吉事虽有君赐",9,INK); f.t(225,226,"仍肃拜",8,LG)
    f.rect(410,180,250,58,BR,P,1.0); f.t(535,204,"为祖姑之尸",9,INK); f.t(535,226,"不手拜，肃拜",8,LG)
    f.rect(180,258,400,52,LG,P,0.9,"4,3"); f.t(380,280,"为丧主：为夫与长子，则稽颡",9,LG); f.t(380,300,"其馀轻丧，仍手拜",8,LG)
    f.t(380,336,"手拜是凶事之变，非敬之加",9,BR)
    f.line(120,358,640,358,LINE,0.9)
    f.concl("一断：礼不靠加，靠守常")
    f.save(OUT)

def f1472b():
    f=Fig("变在首，守在腰","lj1472b-shou-yi")
    f.t(380,88,"既虞、卒哭：妇人葛绖而麻带——有除而无变",9,LG)
    f.rect(150,112,200,60,BR,P,1.1); f.t(250,138,"葛　绖",12,INK); f.t(250,160,"以葛易麻：变",8,LG)
    f.rect(410,112,200,60,LG,P,0.9,"4,3"); f.t(510,138,"麻　带",12,LG); f.t(510,160,"终始是麻：不变",8,LG)
    f.t(380,204,"妇人质，少变　所贵在要",9,LG)
    f.rect(160,232,440,48,LG,P,0.9,"4,3"); f.t(380,254,"有除而无变",11,INK); f.t(380,272,"可减不可换",8,LG)
    f.t(380,318,"变有其时，守有其处",9,BR)
    f.line(120,296,640,296,LINE,0.9)
    f.concl("一断：身上总要有一处不肯换")
    f.save(OUT)

f1468b(); f1469b(); f1470b(); f1471b(); f1472b()
print("ok")
