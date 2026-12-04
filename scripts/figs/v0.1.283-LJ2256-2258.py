# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
FIG = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"
def R(f,x,y,w,h,c=BR,lw=1.0,dash=None): f.rect(x,y,w,h,stroke=c,fill=P,lw=lw,dash=dash)
def a2256():
    f = Fig("天子面北", "lj2256b-yi-bao-gui")
    R(f,120,104,150,56,BR,1.2); f.t(195,126,"易（大卜）",8.5,INK); f.t(195,148,"抱龟 · 南面",8,BR)
    R(f,490,104,150,56,BR,1.2); f.t(565,126,"天子",8.5,INK); f.t(565,148,"衮冕 · 北面",8,BR)
    f.line(275,132,485,132,BR,1.0); f.t(380,120,"进断其志",7.5,BR)
    f.t(380,188,"虽有明知之心，必进龟前令其断决",8,LG)
    f.line(70,206,690,206,LINE,1.0,"5,4")
    f.t(380,230,"示不敢专，以尊天也",9,BR)
    f.t(380,258,"善则称人，过则称己",8.5,LG)
    f.t(380,284,"教不伐以尊贤",8,LG)
    f.t(380,314,"一个占卜的官面南，天子面北",9,INK)
    f.concl("我最后一次让别人拍板")
    f.save(FIG)
def a2257():
    f = Fig("等一个不会来的回答", "lj2257b-ji-rong")
    for i,a in enumerate(("齐庄之心","虑事具物","修室治百事")):
        x = 120+i*170; R(f,x,96,150,44,LG,1.0); f.t(x+75,123,a,7.8,INK)
    f.line(70,158,690,158,LINE,1.0,"5,4")
    for i,a in enumerate(("如惧不及爱","如语而未之然","如将弗见","如将复入")):
        x = 96+i*146; R(f,x,178,130,44,BR if i==1 else LG,1.0); f.t(x+65,205,a,7.2,INK)
    f.t(380,242,"祭日 → 设奠 → 宾出 → 祭后",8,LG)
    f.t(380,270,"悫善不违身　耳目不违心　思虑不违亲",7.6,LG)
    f.t(380,298,"结诸心，形诸色，术省之",8.5,BR)
    f.t(380,330,"礼把「没有回应」也写成规定的容",9,INK)
    f.concl("我对谁说过一句等不到回答的话")
    f.save(FIG)
def a2258():
    f = Fig("礼的终点是一个坐标", "lj2258b-shen-wei")
    R(f,230,110,300,120,LG,1.2); f.t(380,96,"庙堂",7.5,LG)
    f.t(300,142,"左：宗庙",9,BR); f.t(300,164,"尚亲亲",7.5,LG)
    f.t(462,142,"右：社稷",9,BR); f.t(462,164,"上尊尊",7.5,LG)
    f.line(380,124,380,222,LG,0.8,"3,3")
    f.line(70,254,690,254,LINE,1.0,"5,4")
    f.t(380,278,"周尚左也（注只三字）",8.5,BR)
    f.t(380,302,"质家右宗庙　文家右社稷（何休说）",7.6,LG)
    f.t(380,332,"一个方位，就是一套排序",9.5,INK)
    f.concl("我的价值排序，落在哪一个方位上")
    f.save(FIG)
for fn in (a2256,a2257,a2258): fn()
print("fig done")
