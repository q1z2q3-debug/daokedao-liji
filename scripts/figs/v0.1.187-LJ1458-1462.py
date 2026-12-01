# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1458b():
    f=Fig("敬是收住身子","lj1458b-duan-que")
    f.t(380,88,"侍尊者坐：弗使，则一切不为",9,LG)
    items=["不执琴瑟","不画地","手无容","不翣"]
    for i,a in enumerate(items):
        x=95+i*140
        f.rect(x,114,120,46,BR,P,1.0); f.t(x+60,144,a,9,INK)
    f.t(380,190,"皆因「不是他让你做」",8,LG)
    f.rect(160,214,440,52,LG,P,0.9,"4,3")
    f.t(380,236,"四者归一：端　悫",11,INK)
    f.t(380,258,"端则身不斜，悫则心不浮",8,LG)
    f.t(380,300,"尊者卧：跪而将命，不敢立",9,BR)
    f.line(120,326,640,326,LINE,0.9)
    f.concl("一断：敬不是多做，是少动")
    f.save(OUT)

def f1459b():
    f=Fig("可以赢，不可以占","lj1459b-sheng-er-bu-zhan")
    f.t(380,88,"侍射、侍投、得胜：皆不许占先占地",9,LG)
    f.rect(90,112,270,58,BR,P,1.1); f.t(225,138,"约矢",10,INK); f.t(225,160,"并取四矢：不与你争先后",8,LG)
    f.rect(400,112,270,58,BR,P,1.1); f.t(535,138,"拥矢",10,INK); f.t(535,160,"抱矢不释地：不占地",8,LG)
    f.rect(90,188,270,58,LG,P,0.9,"4,3"); f.t(225,214,"不角",10,LG); f.t(225,236,"不以罚爵加人",8,LG)
    f.rect(400,188,270,58,LG,P,0.9,"4,3"); f.t(535,214,"不擢马",10,LG); f.t(535,236,"不彻尊者之马足己胜",8,LG)
    f.t(380,272,"胜则洗爵而请；客亦如之",9,BR)
    f.t(380,304,"赢也要按礼走一遍",9,LG)
    f.line(120,328,640,328,LINE,0.9)
    f.concl("一断：胜要自己赢，不靠挪")
    f.save(OUT)

def f1460b():
    f=Fig("一寸之便让与君","lj1460b-san-rang")
    f.t(380,88,"御君之车：剑、绥、步，三处皆让",9,LG)
    f.rect(300,104,160,36,BR,P,1.2); f.t(380,128,"君　在　左",10,INK)
    f.rect(300,150,160,36,LG,P,0.9,"4,3"); f.t(380,174,"御者居中",9,LG)
    f.t(380,210,"剑常法左带，御者改右带：不妨君",9,BR)
    f.rect(120,236,240,50,LG,P,0.9,"4,3"); f.t(240,258,"良绥（君绥）",9,LG); f.t(240,276,"左肩绕背入右腋，申至前幦",8,LG)
    f.rect(400,236,240,50,BR,P,1.0); f.t(520,258,"散绥（副绥）",9,INK); f.t(520,276,"御者自执而升",8,LG)
    f.t(380,310,"升车执辔，行五步而立待君",9,BR)
    f.line(120,332,640,332,LINE,0.9)
    f.concl("一断：位在哪，剑就带在哪")
    f.save(OUT)

def f1461b():
    f=Fig("去留之权在尊者","lj1461b-san-ci")
    f.t(380,88,"来可请，去不可请：去止不敢自由",9,LG)
    f.rect(240,110,280,44,BR,P,1.2); f.t(380,138,"请见　／　不请退",10,INK)
    rows=[("朝廷","退","远君之称，近君为进"),
          ("燕游","归","礼亵，主於家"),
          ("师役","罢","罢劳：疲而休")]
    for i,(a,b,c) in enumerate(rows):
        y=180+i*54
        f.rect(120,y,130,42,LG,P,0.9,"4,3"); f.t(185,y+27,a,10,LG)
        f.rect(280,y,80,42,BR,P,1.0); f.t(320,y+27,b,11,INK)
        f.t(380,y+27,c,8,LG,anchor='start')
    f.t(380,352,"一字见位：退、归、罢",9,BR)
    f.line(120,330,640,330,LINE,0.9)
    f.concl("一断：位定辞，辞定位")
    f.save(OUT)

def f1462b():
    f=Fig("见倦色即当辞","lj1462b-jian-juan")
    f.t(380,88,"常不许请退，唯见倦色则许：虽请退可也",9,LG)
    rows=["欠伸：志倦则欠，体疲则伸","运笏：手无事事，则摇动之",
          "泽剑首：玩弄金器，易以汙泽","还屦：自转其屦，身已不安",
          "问日之蚤莫：一问时，则意已尽"]
    for i,a in enumerate(rows):
        y=112+i*40
        c=BR if i==4 else LG
        f.rect(110,y,540,32,c,P,1.0 if c==BR else 0.9,None if c==BR else "4,3")
        f.t(380,y+22,a,9,INK if c==BR else LG)
    f.t(380,322,"礼要求的是看出来，不是说出来",9,BR)
    f.line(120,338,640,338,LINE,0.9)
    f.concl("一断：身先於言，倦色即辞")
    f.save(OUT)

f1458b(); f1459b(); f1460b(); f1461b(); f1462b()
print("ok")
