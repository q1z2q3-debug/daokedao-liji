# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1377b():
    f=Fig("不降与不伸：一厚一抑","lj1377b-bu-shen")
    f.t(180,120,"对妻党",10,OCH); f.t(580,120,"对己身",10,OCH)
    f.rect(90,140,180,70,stroke=BR,lw=1.2)
    f.t(180,168,"不降",10,BR); f.t(180,192,"为妻故亲之",9,LG)
    f.rect(490,140,180,70,stroke=LG,lw=0.9,dash="5 3")
    f.t(580,168,"不伸",10,LG); f.t(580,192,"君为之主",9,LG)
    f.line(270,175,330,175,color=BR,lw=1.0)
    f.t(380,168,"同一位",9,BR); f.t(380,190,"两股力",9,LG)
    f.line(430,175,490,175,color=LG,lw=1.0,dash="4 3")
    f.t(380,260,"不降者厚其外，不伸者抑其内",9,BR)
    f.t(380,290,"礼之厚薄，从不一条线拉到底",9,LG)
    f.t(380,330,"结果落在：与大夫之適子同",9,BR)
    f.t(380,384,"齐衰不杖：一词兼载两义",9,LG)
    f.concl("两力相抵，落在一个恰好的点上：这就是礼的算法")
    f.save(OUT)

def f1378b():
    f=Fig("祭与尸：两个方向的从","lj1378b-shi-cong-fu")
    f.t(200,120,"祭",11,OCH); f.t(560,120,"尸",11,OCH)
    f.t(200,146,"向上：从当今之位",9,LG); f.t(560,146,"向下：从亡者之爵",9,LG)
    f.line(200,160,200,240,color=BR,lw=1.4)
    f.line(560,160,560,240,color=LG,lw=1.4,dash="4 3")
    f.rect(120,240,160,50,stroke=BR,lw=1.2); f.t(200,270,"天子诸侯之礼",10,OCH)
    f.rect(480,240,160,50,stroke=LG,lw=1.0,dash="5 3"); f.t(560,270,"仍服士服",10,LG)
    f.t(380,200,"祭由子而隆",9,BR); f.t(380,226,"尸由父而止",9,LG)
    f.t(380,320,"子不敢以己爵加之：过厚亦是不敬",9,BR)
    f.t(380,352,"父贵子卑（罪诛）：祭与尸皆如士",9,LG)
    f.t(380,384,"纪念先人，最要紧是不替他僭越",9,LG)
    f.concl("祭从子、尸从父：加爵於父，反似以父为卑")
    f.save(OUT)

def f1379b():
    f=Fig("出与反：四刻度定一服","lj1379b-si-jie")
    f.t(190,110,"未练",10,OCH); f.t(560,110,"既练",10,OCH)
    f.line(120,120,660,120,color=LG,lw=0.8)
    f.t(380,108,"父母之丧：以练为界",8,LG)
    f.rect(120,140,170,56,stroke=BR,lw=1.1); f.t(205,166,"出",10,BR); f.t(205,186,"三年",9,OCH)
    f.rect(470,140,190,56,stroke=LG,lw=0.9,dash="4 3"); f.t(565,166,"出",10,LG); f.t(565,186,"已（止）",9,LG)
    f.rect(120,206,170,56,stroke=BR,lw=1.1); f.t(205,232,"反",10,BR); f.t(205,252,"期",9,OCH)
    f.rect(470,206,190,56,stroke=LG,lw=0.9,dash="4 3"); f.t(565,232,"反",10,LG); f.t(565,252,"遂（终三年）",9,LG)
    f.t(380,290,"四格交错，只在两个开关：出、反",9,BR)
    f.t(380,320,"当舅姑丧而出者，出即除之",9,LG)
    f.t(380,352,"礼不让一人同时受两族之牵",9,BR)
    f.t(380,384,"服是关系的影子：关系一去，影亦不留",9,LG)
    f.concl("出与反是两个开关，练前练后是两个刻度：四者交错，生四种服")
    f.save(OUT)

def f1380b():
    f=Fig("以时量丧：一把尺子","lj1380b-yi-shi-wei-chi")
    labels=[("再期",3),("期",2),("九月・七月",3),("五月",2),("三月",1)]
    unit={"再期":"年","期":"年","九月・七月":"时","五月":"时","三月":"时"}
    for i,(lab,n) in enumerate(labels):
        y=140+i*38
        f.t(200,y+4,lab,9,INK,"end")
        for k in range(n):
            f.rect(240+k*46,y-10,40,20,stroke=BR if unit[lab]=="年" else LG,lw=0.9 if unit[lab]=="年" else 0.7)
        f.t(240+n*46+10,y+4,unit[lab],9,LG,"start")
    f.t(380,352,"年、时两把尺，量尽五服之节",9,BR)
    f.t(380,384,"数取象不取实：约而整，故可行",9,LG)
    f.concl("丧期不与日历对齐，而与节气对齐")
    f.save(OUT)

def f1381b():
    f=Fig("恩之射程：不责其所不能","lj1381b-bu-ze")
    f.rect(120,150,200,120,stroke=LG,lw=0.9,dash="4 3")
    f.t(220,178,"生不及者",10,OCH)
    f.t(220,204,"子生於外",9,LG)
    f.t(220,228,"未及归见",9,LG)
    f.t(220,252,"父税而己否",9,BR)
    f.rect(440,150,200,120,stroke=LG,lw=0.9,dash="4 3")
    f.t(540,178,"臣於君",10,OCH)
    f.t(540,204,"出聘久留",9,LG)
    f.t(540,228,"君已除而闻",9,LG)
    f.t(540,252,"不税",9,BR)
    f.line(120,296,660,296,color=LG,lw=0.8)
    f.t(380,322,"当期闻丧，则服：限量而不废情",9,BR)
    f.t(380,352,"礼不向人索取其所不能给的",9,BR)
    f.t(380,384,"这不是宽容，是精确：恩情自有射程",9,LG)
    f.concl("不责非时之恩：礼知道恩情有它的射程")
    f.save(OUT)

for fn in [f1377b,f1378b,f1379b,f1380b,f1381b]: fn()
print("fig170 ok")
