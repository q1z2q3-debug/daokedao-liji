# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"
def R(f,x,y,w,h,c=BR,lw=1.0,dash=None): f.rect(x,y,w,h,stroke=c,fill=P,lw=lw,dash=dash)

def a2391():
    f = Fig("人和人真正拉开的地方，是没人看见的那一段", "lj2391b-qian-sui-fu")
    f.line(60,96,700,96,INK,1.4)
    for i,(x0) in enumerate((120,270,420,570)):
        f.path("M%d,96 q45,58 90,0"%x0,stroke=BR,lw=1.2)
        f.dot(x0+45,96+22,2.4,BR)
    f.t(380,178,"鱼伏在水底，也看得分明",7.6,LG)
    f.line(70,196,690,196,LINE,1.0,"5,4")
    f.t(380,220,"内省不疚，无恶于志",8.6,BR)
    f.t(380,246,"疚，病也：问自己身上那块病，去了没有",7.4,LG)
    f.t(380,274,"君子所不可及者，其唯人之所不见乎",8.2,INK)
    f.t(380,302,"不在人前，在人后",7.6,LG)
    f.t(380,330,"守志弥坚：虽不遇世，无损于志",7.2,LG)
    f.concl("没人看见时，我在做什么")
    f.save(FIG)

def a2392():
    f = Fig("在那个没人去的角落，也不亏心", "lj2392b-wu-lou")
    R(f,170,72,420,140,LG,1.2)
    f.t(380,94,"室",7.4,LG)
    f.line(170,212,470,212,LG,1.0)
    f.t(320,230,"户：光从此入",6.2,OCH)
    f.dot(500,102,2.6,BR)
    f.t(500,120,"屋漏",8.4,BR); f.t(500,136,"室西北隅，无人处",6.0,LG)
    f.t(380,256,"屋漏非有人也，况有人乎",8.8,BR)
    f.line(70,274,690,274,LINE,1.0,"5,4")
    f.t(380,298,"不动而敬，不言而信",8.6,INK)
    f.t(380,324,"威信不是做出来的，是攒出来的",7.4,LG)
    f.t(380,350,"连那个角落都不亏心，有人处还用说",7.2,LG)
    f.concl("我的屋漏在哪")
    f.save(FIG)

def a2393():
    f = Fig("威严到极处，是没有声音的", "lj2393b-bu-shang")
    for i,(a,b) in enumerate((("不赏","而民劝"),("不怒","而民威于鈇钺"),("不大声以色","天归之"))):
        x=36+i*242
        R(f,x,72,218,46,LG if i<2 else BR,1.0 if i<2 else 1.3)
        f.t(x+109,100,a+"　"+b,7.0,BR if i==2 else INK)
    f.line(70,136,690,136,LINE,1.0,"5,4")
    f.t(380,160,"奏假无言，时靡有争",8.2,INK)
    f.t(380,186,"满堂肃敬，没人说话",7.4,LG)
    f.t(380,214,"不显惟德，百辟其刑之",8.0,INK)
    f.t(380,240,"不显是反语：不显即甚显",7.2,LG)
    f.t(380,274,"笃恭而天下平",9.6,BR)
    f.t(380,300,"五个字，抵得一部政书",7.4,LG)
    f.t(380,328,"赏与罚是两把刀，君子都不用",7.2,LG)
    f.concl("我靠给，还是靠吓")
    f.save(FIG)

def a2394():
    f = Fig("越轻越深，越无声越有力", "lj2394b-sheng-se")
    f.t(380,86,"声色",9.4,LG); f.t(380,106,"重：末也",6.6,LG)
    f.line(380,116,380,142,LG,1.0)
    f.t(380,164,"德",9.4,OCH); f.t(380,184,"輶如毛：轻得可举",6.6,OCH)
    f.line(380,194,380,220,LG,1.0)
    f.t(380,242,"毛犹有伦",7.8,INK); f.t(380,260,"轻到有得比，还不够",6.6,LG)
    f.line(380,272,380,300,BR,1.4)
    f.t(380,324,"上天之载，无声无臭",9.6,BR)
    f.t(380,350,"至矣：无可比拟",7.6,BR)
    f.concl("我化人，靠声色还是靠德")
    f.save(FIG)

for fn in (a2391,a2392,a2393,a2394): fn()
print("fig done")
