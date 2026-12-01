# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1349b():
    f=Fig("器随国迁：四源一流","lj1349b-tian-zi-zhi-qi")
    src=[("崇鼎",150),("贯鼎",280),("大璜",410),("封父龟",560)]
    for a,x in src:
        f.rect(x-52,136,104,46,stroke=LG,lw=0.8,dash="4 3")
        f.t(x,164,a,10,INK)
        f.line(x,184,x,238,color=LG,lw=0.8,dash="3 3")
    f.rect(268,246,164,58,stroke=BR,lw=1.2)
    f.t(350,272,"鲁之所藏",11,OCH); f.t(350,292,"天子之器",9,LG)
    f.t(350,340,"四国之物，一国之器库",10,BR)
    f.t(350,368,"器迁则国移，器存则统不绝",9,LG)
    f.concl("重器不是宝，是凭证：谁拿着，谁就接得住那段正统")
    f.save(OUT)

def f1350b():
    f=Fig("文武两备：器亦分职","lj1350b-wen-wu-liang-bei")
    f.rect(70,120,290,190,stroke=LG,lw=0.8)
    f.rect(400,120,290,190,stroke=LG,lw=0.8)
    f.line(380,150,380,340,color=BR,lw=0.9,dash="4 3")
    f.t(215,148,"文器",11,OCH); f.t(215,180,"崇鼎・贯鼎",10,INK); f.t(215,206,"大璜・封父龟",10,INK)
    f.t(215,246,"所以交神",9,LG)
    f.t(545,148,"戎器",11,OCH); f.t(545,180,"越棘（戟）",10,INK); f.t(545,206,"大弓",10,INK)
    f.t(545,246,"所以御患",9,LG)
    f.t(380,376,"一国之器库，文不废武，武不僭文",10,BR)
    f.concl("文器立其名，戎器保其名：名与力，缺一不可")
    f.save(OUT)

def f1351b():
    f=Fig("立地与离地：承重之变","lj1351b-li-di-yu-li-jia")
    xs=[180,390,600]
    for x in xs:
        f.rect(x-80,176,160,150,stroke=LG,lw=0.7)
        f.line(x-64,306,x+64,306,color=BR,lw=1.0)
    # 夏：四足立地
    x=xs[0]
    f.rect(x-46,214,92,44,stroke=BR,lw=1.1)
    f.line(x-32,258,x-42,306,color=INK,lw=1.2)
    f.line(x+32,258,x+42,306,color=INK,lw=1.2)
    f.line(x-18,258,x-14,306,color=LG,lw=0.9)
    f.line(x+18,258,x+14,306,color=LG,lw=0.9)
    f.t(x,346,"夏：鼓足（四足立地）",9,BR)
    # 殷：柱贯中上出
    x=xs[1]
    f.line(x,206,x,306,color=INK,lw=2.2)
    f.rect(x-44,226,88,42,stroke=BR,lw=1.1)
    f.dot(x,206,3.2,color=OCH)
    f.t(x,346,"殷：楹鼓（柱贯中）",9,BR)
    # 周：悬于簨虡
    x=xs[2]
    f.rect(x-72,196,144,8,stroke=BR,lw=1.2)
    f.line(x-72,204,x-72,306,color=INK,lw=1.1)
    f.line(x+72,204,x+72,306,color=INK,lw=1.1)
    f.line(x-34,204,x-34,250,color=LG,lw=1.0,dash="3 3")
    f.line(x+34,204,x+34,250,color=LG,lw=1.0,dash="3 3")
    f.rect(x-46,250,92,44,stroke=BR,lw=1.1)
    f.t(x,346,"周：县鼓（悬于簨虡）",9,BR)
    f.t(390,386,"立地者质，贯柱者中，悬空者文",10,BR)
    f.concl("礼之进步，常在承重之法：离地一寸，即进一文")
    f.save(OUT)

def f1352b():
    f=Fig("器存人亡：名与器","lj1352b-ming-bu-chuan")
    cells=[("垂","和钟",220,False),("叔","离磬",380,True),("女娲","笙簧",540,False)]
    for a,q,x,dark in cells:
        f.rect(x-58,140,116,44,stroke=BR if not dark else LG,lw=1.0,dash=None if not dark else "4 3")
        f.t(x,166,a,11,INK if not dark else LG)
        f.line(x,184,x,226,color=LG,lw=0.8,dash="3 3")
        f.rect(x-58,226,116,44,stroke=BR,lw=1.0)
        f.t(x,252,q,10,OCH)
    f.t(380,300,"叔：其名未闻，一说即无句",9,BR)
    f.t(380,340,"作器者可以佚名，器不会佚",10,BR)
    f.t(380,368,"注家遇不知则书「未闻」，不凿",9,LG)
    f.concl("能记的记下，不能记的留白：这是注的诚实")
    f.save(OUT)

def f1353b():
    f=Fig("骨与饰：先立后文","lj1353b-gu-yu-shi")
    f.line(150,300,610,300,color=BR,lw=2.2)
    f.rect(150,282,460,8,stroke=BR,lw=0.8)
    f.line(150,282,150,170,color=BR,lw=2.0)
    f.line(610,282,610,170,color=BR,lw=2.0)
    f.t(380,158,"骨只一层：簨横・虡植・业在其上",9,LG)
    f.t(380,330,"饰一：夏龙",9,OCH)
    f.t(380,356,"饰二：殷崇牙（挂纮）",9,OCH)
    f.t(380,382,"饰三：周璧翣（画缯戴璧垂羽）",9,OCH)
    f.concl("饰弥多者，去质弥远：加饰之前，先问撑不撑得住")
    f.save(OUT)

for fn in [f1349b,f1350b,f1351b,f1352b,f1353b]: fn()
print("fig164 ok")
