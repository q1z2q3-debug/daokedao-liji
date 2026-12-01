# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1354b():
    f=Fig("数之阶：二四六八","lj1354b-er-zhi-ba")
    f.line(120,340,640,340,color=BR,lw=1.0)
    xs=[180,320,460,600]
    hs=[40,80,120,160]
    labs=["虞 两敦","夏 四琏","殷 六瑚","周 八簋"]
    for i,x in enumerate(xs):
        f.rect(x-44,340-hs[i],88,hs[i],stroke=BR,lw=0.9)
        f.t(x,340-hs[i]-12,["2","4","6","8"][i],10,OCH)
        f.t(x,362,labs[i],9,BR)
    f.line(180,132,600,132,color=LG,lw=0.6,dash="4 3")
    f.t(390,122,"数增，而所盛未变",9,LG)
    f.t(390,392,"礼之繁，先繁在数上",9,BR)
    f.concl("名四代四，用只一个：数增不等于事变")
    f.save(OUT)

def f1355b():
    f=Fig("足之四变：由断木到堂房","lj1355b-zu-zu-zhi-bian")
    f.line(130,250,650,250,color=BR,lw=1.0)
    stages=[("梡","四足断木",170),("嶡","中足横距",330),("椇","曲桡",490),("房","足下跗",620)]
    for i,(a,b,x) in enumerate(stages):
        f.dot(x,250,4,LG)
        f.line(x,250,x,196,color=LG,lw=0.7,dash="3 3")
        f.rect(x-40,166,80,24,stroke=BR,lw=0.9)
        f.t(x,158,a,11,INK)
        f.t(x,282,b,9,BR)
    f.t(380,318,"四足→横距→曲桡→加跗：结构一层层加",9,LG)
    f.t(380,350,"质者四足而已，文者下必有跗",9,BR)
    f.concl("看一件器的腿，就知道它在礼里的第几层")
    f.save(OUT)

def f1356b():
    f=Fig("素・贵・文：三级之饰","lj1356b-wu-shi-yu-yi-shi")
    ys=[160,240,320]
    for i,(a,b,y) in enumerate([("素：楬豆","无饰，不加一物",160),("贵：玉豆","以玉为饰，不刻",240),("文：献豆","疏刻其文，取娑义",320)]):
        f.rect(150,y-22,300,44,stroke=BR if i<2 else BR,lw=0.9)
        f.t(300,y+6,a,11,INK)
        f.t(560,y+6,b,9,LG)
    f.line(470,140,470,344,color=LG,lw=0.6,dash="4 3")
    f.t(380,382,"素者不加，贵者不繁，文者不缛",9,BR)
    f.concl("三级不是三代的高低，是三种自我定位")
    f.save(OUT)

def f1357b():
    f=Fig("饰随等降：一纹一等","lj1357b-shi-zhi-si-deng")
    rows=[("天子","四者备",380),("诸侯","火",330),("卿大夫","山",280),("士","韎韦",230)]
    for i,(a,b,w) in enumerate(rows):
        y=150+i*56
        f.rect(380-w/2,y-20,w,40,stroke=BR,lw=1.0)
        f.t(380,y+6,a,10,INK)
        f.t(380+w/2+12,y+6,b,9,OCH,"start")
    f.line(150,146,150,368,color=LG,lw=0.6,dash="4 3")
    f.t(150,132,"尊者饰多",9,LG)
    f.t(380,392,"士只素韦：最低一等，无饰可言",9,BR)
    f.concl("饰之多少，就是等之高低：加一纹，即加一等")
    f.save(OUT)

def f1358b():
    f=Fig("尚与非尚：一经自纠","lj1358b-shang-zhi-fei")
    f.t(220,120,"四代所祭",10,OCH); f.t(560,120,"四代所尚",10,OCH)
    left=[("首","虞",150),("心","夏",194),("肝","殷",238),("肺","周",282)]
    for a,b,y in left:
        f.rect(150,y-18,140,36,stroke=LG,lw=0.8)
        f.t(220,y+6,"%s：%s"%(b,a),9,INK)
    right=[("明水","夏",150),("醴","殷",194),("酒","周",238)]
    for a,b,y in right:
        f.rect(490,y-18,140,36,stroke=LG,lw=0.8)
        f.t(560,y+6,"%s：%s"%(b,a),9,INK)
    f.xmark(650,240,6,color=OCH,lw=1.3)
    f.t(380,336,"郑：此皆其时之用耳，言「尚」非",9,BR)
    f.t(380,362,"疏引《仪礼》尚玄酒、《礼运》澄酒在下为证",8,LG)
    f.t(380,392,"注不护经：经自言之，注自纠之",9,BR)
    f.concl("读经最要紧的一步：分清哪些是经的话，哪些是注的判")
    f.save(OUT)

for fn in [f1354b,f1355b,f1356b,f1357b,f1358b]: fn()
print("fig165 ok")
