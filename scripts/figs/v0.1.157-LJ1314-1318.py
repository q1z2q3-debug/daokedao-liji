# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1314b():
    f=Fig("童子之减：六事皆不全","lj1314b-bu-qiu")
    items=[("裘","不裘","温则伤壮气"),("帛","不帛","温则伤壮气"),("絇","不屦絇","不尽其饰"),("緦","无緦服","不当室者"),("麻","听事不麻","但往给役"),("独礼","从人而入","不能独行礼")]
    for i,(lab,x,why) in enumerate(items):
        col=i%3; row=i//3
        x0=130+col*200; y0=112+row*102
        f.rect(x0,y0,150,78,stroke=LG,lw=0.8,dash="5,4")
        f.t(x0+75,y0+28,lab,12,INK)
        f.t(x0+75,y0+52,x,9,OCH)
        f.t(x0+75,y0+72,why,8,LG)
    f.t(380,340,"减的是名分，留的是差使",10,BR)
    f.t(380,370,"礼对幼者，先减去一半，再交给他一件事",10,LG)
    f.concl("把「不能」写成「不必」——这才是对未成人的体恤")
    f.save(OUT)

def f1315b():
    f=Fig("彻馔之分：谁收尾","lj1315b-yi-ren-che")
    f.t(380,104,"四种饭局，四种收尾",11,INK)
    rows=[("宾主","各彻其馔","各收各的",120),("一室同处","少者一人彻","最年少的收",170),("壹食聚会","推一人彻","公推一个",220),("燕食","妇人不彻","不备礼",270)]
    for lab,how,note,y in rows:
        f.rect(140,y,180,38,stroke=LG,lw=0.8)
        f.t(230,y+25,lab,9,INK)
        f.arr(330,y+19,410,y+19,BR,0.9)
        f.t(420,y+24,how,9,BR,'start')
        f.t(640,y+24,note,8,LG,'end')
    f.t(380,336,"不人人动手，总要有一人担名",10,BR)
    f.t(380,366,"众事之中，无主则乱",10,LG)
    f.concl("礼不问「谁该做」，只问「谁被指了名」")
    f.save(OUT)

def f1316b():
    f=Fig("果与火：先后相反","lj1316b-hou-xian")
    f.line(380,120,380,320,LG,0.9,"4,3")
    f.t(230,116,"自然之物",11,INK); f.t(530,116,"人为之物",11,INK)
    f.ring(230,190,32,INK,1.0)
    f.t(230,236,"果实",10,BR)
    f.t(230,266,"后君子",10,OCH)
    f.t(230,300,"阴阳所成，非人事",8,LG)
    f.rect(480,158,100,64,stroke=INK,lw=1.0)
    f.line(492,206,568,186,BR,1.2); f.line(492,186,568,206,BR,1.2)
    f.t(530,252,"火熟",10,BR)
    f.t(530,282,"先君子",10,OCH)
    f.t(530,312,"恐和齐不备",8,LG)
    f.t(380,352,"不由你造的，你没有先吃的资格",10,BR)
    f.t(380,382,"由你造的，你要先担它的风险",10,LG)
    f.concl("先后不是辈分，是责任——谁该担风险，谁就先动口")
    f.save(OUT)

def f1317b():
    f=Fig("四步礼食，三步全废","lj1317b-bu-ci")
    steps=[("胾",160),("殽",280),("肩",400),("飧",520)]
    for lab,x in steps:
        f.line(x,152,x,300,INK,1.0); f.dot(x,152,4,INK)
        f.t(x,336,lab,11,INK)
    f.line(130,300,680,300,LG,0.8)
    for x in (160,280,400):
        f.line(x-34,168,x+34,232,OCH,1.2); f.line(x+34,168,x-34,232,OCH,1.2)
    f.t(290,120,"不食肉：三步皆废",10,OCH)
    f.t(520,124,"径飧",10,BR)
    f.t(380,372,"不吃完，是一种评价",10,BR)
    f.t(380,402,"礼之是非，常从「吃不吃得下」显出",10,LG)
    f.concl("最重的批评，是动作的缺席——不是说什么，是不做什么")
    f.save(OUT)

def f1318b():
    f=Fig("一拜与再拜：按轻重配力气","lj1318b-zai-bai")
    f.t(380,110,"赐至则拜　→　明日更拜",10,LG)
    f.rect(150,140,240,120,stroke=LG,lw=0.8)
    f.t(270,170,"重赐：车马衣服",10,INK)
    f.t(270,204,"拜受，又拜於其室",9,BR)
    f.t(270,236,"两次",9,OCH)
    f.rect(430,140,180,120,stroke=LG,lw=0.8)
    f.t(520,170,"酒肉",10,INK)
    f.t(520,204,"初赐一拜",9,BR)
    f.t(520,236,"一次",9,OCH)
    f.line(380,150,380,250,LG,0.8,"4,3")
    f.t(270,296,"重",9,LG); f.t(520,296,"轻",9,LG)
    f.t(380,344,"礼不平均用力，它按轻重配力气",10,BR)
    f.t(380,374,"同一套动作，分量不同则次数不同",10,LG)
    f.concl("礼的节省不是偷懒，是把力气留给重的那个")
    f.save(OUT)

for fn in [f1314b,f1315b,f1316b,f1317b,f1318b]: fn()
print("figs157 done")
