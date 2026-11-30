# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1329b():
    f=Fig("七百里之算：四十九同开方","lj1329b-qi-bai-li")
    x0,y0=180,120
    for i in range(7):
        for j in range(7):
            x=x0+j*54; y=y0+i*32
            fu = not (j<5 and i<5)
            f.rect(x,y,50,28,stroke=LG if fu else OCH,lw=0.8)
    f.t(380,388,"赭：本封二十五同　墨：附庸二十四同　合四十九同",10,BR)
    f.t(380,418,"开方七乘七，故曰地方七百里",10,LG)
    f.concl("礼数不是形容词：五百里加附庸，算得七百里")
    f.save(OUT)

def f1330b():
    f=Fig("世世之限：一环之内","lj1330b-shi-shi-zhi-xian")
    f.ring(380,246,120,LG); f.ring(380,246,74,OCH)
    f.t(380,250,"祀周公",11,OCH)
    f.t(380,182,"鲁公世世",9,BR)
    f.t(380,384,"群公・常祭：不许",9,LG)
    f.line(300,246,236,246,LG,0.9)
    f.t(200,250,"郊：只苍帝",9,LG,"end")
    f.t(380,430,"授权画了圈，圈外的部分才是秩序",10,BR)
    f.concl("所授越大，越要提前画好那一圈「不许」")
    f.save(OUT)

def f1331b():
    f=Fig("苍帝可祭，昊天不祭","lj1331b-cang-di")
    f.line(380,110,380,300,LG,1.0,"4,3")
    f.rect(260,140,240,70,stroke=LG,lw=0.8)
    f.line(300,148,460,202,LG,1.2); f.line(460,148,300,202,LG,1.2)
    f.t(530,180,"圜丘・昊天上帝（不祭）",9,LG,"start")
    f.rect(260,240,240,70,stroke=OCH,lw=1.0)
    f.t(380,280,"郊・苍帝灵威仰",11,OCH)
    f.t(380,336,"配：后稷（鲁之始祖）",9,BR)
    f.t(380,368,"天子之礼，到此为止",10,BR)
    f.concl("借来的礼，靠那一道「不祭」立住")
    f.save(OUT)

def f1332b():
    f=Fig("器物即等级：一祭六件","lj1332b-qi-jian")
    items=[("牲","白牡",180),("尊","牺・象・山罍",280),("郁尊","黄目",380),("灌","玉瓒大圭",470),("荐","玉豆雕篹",550),("爵","玉盏仍雕",630)]
    for i,(lab,det,x) in enumerate(items):
        f.dot(x,196,6,OCH)
        f.t(x,176,lab,10,INK)
        f.t(x,250,det,8,LG)
        f.line(x,206,x,240,LG,0.7)
    f.line(140,282,680,282,LG,0.9)
    f.t(380,306,"俎：梡（四足）・嶡（横距）",9,BR)
    f.t(380,336,"每一件都在回答：这是第几等的祭",10,BR)
    f.concl("等级写在清单上：几件、几寸、几层，逐条可数")
    f.save(OUT)

def f1333b():
    f=Fig("歌上管下，并纳夷蛮","lj1333b-si-yi-zhi-yue")
    f.line(140,160,620,160,LG,1.0); f.t(140,148,"堂上：升歌《清庙》",9,OCH,"start")
    f.line(140,220,620,220,LG,1.0); f.t(140,208,"堂下：下管《象》",9,BR,"start")
    f.line(140,280,620,280,LG,1.0); f.t(140,268,"庙中：舞大武・大夏",9,INK,"start")
    f.rect(140,320,180,52,stroke=OCH,lw=0.9); f.t(230,343,"东夷《昧》",9,OCH); f.t(230,362,"南蛮《任》",9,OCH)
    f.arr(330,346,470,346,BR,1.0); f.t(500,350,"纳于大庙",9,BR,"start")
    f.t(380,412,"能把谁请进正殿，就是气度所在",10,BR)
    f.concl("一个中心的分量，看它敢把多少边缘放进正殿")
    f.save(OUT)

for fn in [f1329b,f1330b,f1331b,f1332b,f1333b]: fn()
print("figs160 done")
