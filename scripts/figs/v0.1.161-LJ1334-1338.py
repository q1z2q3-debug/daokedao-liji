# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1334b():
    f=Fig("各扬其职：四佐一罚","lj1334b-ge-yang-qi-zhi")
    cells=[("君","卷冕・阼阶・迎牲",170,150),("夫人","副袆・房中・荐豆笾",400,150),
           ("卿大夫","赞君",170,240),("命妇","赞夫人",400,240)]
    for lab,det,x,y in cells:
        f.rect(x-110,y-34,220,64,stroke=LG,lw=0.8)
        f.t(x,y-12,lab,11,INK)
        f.t(x,y+14,det,8,LG)
    f.line(120,318,660,318,BR,1.0)
    f.t(380,346,"百官废职：服大刑",10,OCH)
    f.t(380,378,"严整之极，乃有天下大服",10,BR)
    f.concl("四佐各归其位，一条底线兜住——秩序才立得住")
    f.save(OUT)

def f1335b():
    f=Fig("岁祭之目：六有而一阙","lj1335b-sui-ji")
    rows=[("夏礿","常祭",OCH),("秋尝","常祭",OCH),("冬烝","常祭",OCH),
          ("春社","春田所祭",BR),("秋狝","秋田祀祊",BR),("大蜡","岁十二月",BR),("春祠","阙（朝与巡守）",LG)]
    for i,(lab,det,c) in enumerate(rows):
        r,col=divmod(i,4)
        x=210+col*160; y=170+r*100
        if lab=="春祠":
            f.rect(x-58,y-26,116,50,stroke=LG,lw=0.8)
        f.t(x,y-8,lab,11,c)
        f.t(x,y+16,det,8,LG)
    f.t(380,352,"六有其目，一格空着",10,BR)
    f.t(380,386,"阙不是漏，是让位于朝与巡守",10,LG)
    f.t(380,424,"数得出缺项，才数得清身分",10,BR)
    f.concl("年度节奏里空出的那一格，往往不是疏忽，是角色")
    f.save(OUT)

def f1336b():
    f=Fig("似而不问：三对三不","lj1336b-si-er-bu-tong")
    f.t(200,110,"鲁",10,INK); f.t(560,110,"天子",10,INK)
    pairs=[("大庙","明堂",160),("库门","皋门",230),("雉门","应门",300)]
    for a,b,y in pairs:
        f.t(200,y,a,10,OCH)
        f.t(560,y,b,10,LG)
        f.arrow= None
        f.line(240,y,520,y,LG,0.9,"4,3")
        f.t(380,y-8,"似",9,BR)
    f.line(120,352,660,352,BR,1.0)
    f.t(380,380,"门数：五 vs 三　｜　不祭圆丘　｜　不服大裘",10,LG)
    f.t(380,412,"「像」不等于「是」",10,BR)
    f.concl("相似止于形制，相同止于名分——差的那一寸才要紧")
    f.save(OUT)

def f1337b():
    f=Fig("一铎之声，散于百官","lj1337b-duo-yu-zheng")
    f.rect(310,150,90,96,stroke=OCH,lw=1.2)
    f.t(355,204,"铎",11,OCH)
    f.line(355,150,355,132,OCH,1.0); f.t(355,124,"柄",8,LG)
    f.line(355,246,355,258,BR,0.9); f.t(355,272,"木舌",8,LG)
    for x,y,lab in [(180,180,"官一"),(180,252,"官二"),(540,180,"官三"),(540,252,"官四")]:
        f.line(400 if x>355 else 310, 190 if y<215 else 216, x, y, LG,0.7)
        f.dot(x,y,4,BR); f.t(x,y-12,lab,8,LG)
    f.t(380,320,"一声先出，众乃聚",10,BR)
    f.t(380,352,"木舌告文事，金舌告武事",9,LG)
    f.t(380,404,"预告本身，就是一种秩序",10,BR)
    f.concl("政令的分量，先看它有没有一次郑重的预告")
    f.save(OUT)

def f1338b():
    f=Fig("庙饰九目：一庙之细","lj1338b-jiu-mu")
    items=[("山节","斗拱刻山"),("藻棁","短柱画藻"),("复庙","上下重屋"),
           ("重檐","再安板檐"),("刮楹","密石摩柱"),("达乡","户牖相对"),
           ("反坫","反爵之坫"),("崇坫","高台举圭"),("疏屏","屏刻云气")]
    for i,(a,b) in enumerate(items):
        r,c=divmod(i,3)
        x=200+c*160; y=150+r*72
        f.rect(x-64,y-24,128,52,stroke=LG,lw=0.7)
        f.t(x,y-2,a,10,INK)
        f.t(x,y+18,b,8,LG)
    f.t(380,392,"自山节以下，皆天子之庙饰",10,BR)
    f.t(380,424,"数得清，就瞒不过",10,BR)
    f.concl("等级刻在木石上：看得见的等，才守得住")
    f.save(OUT)

for fn in [f1334b,f1335b,f1336b,f1337b,f1338b]: fn()
print("figs161 done")
