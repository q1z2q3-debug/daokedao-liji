# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
class S:
    def __init__(self):
        self.b=['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>'%(P,BR),
                '<line x1="40" y1="330" x2="720" y2="330" stroke="%s" stroke-width="1.1"/>'%BR]
    def ln(self,x1,y1,x2,y2,c=INK,w=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,x2,y2,c,w,d))
    def rc(self,x,y,w,h,c=INK,sw=1.1,dash=None,fill="none"):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>'%(x,y,w,h,fill,c,sw,d))
    def dot(self,x,y,r=3.0,c=INK):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(x,y,r,c))
    def path(self,d,c=INK,sw=1.1,fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>'%(d,fill,c,sw))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")

def f1382a():
    s=S(); s.t(380,52,"同日两事：各有所为",15,INK); s.t(380,80,"祭为存亲，除为天道；不相为因",10,LG)
    s.t(230,112,"期（十三月）",9,OCH)
    s.ln(120,126,660,126,BR,0.9)
    s.rc(160,140,180,70,LG,0.9); s.t(250,168,"练祭",10,OCH); s.t(250,192,"为存亲",9,BR)
    s.rc(430,140,180,70,LG,0.9,dash="4 3"); s.t(520,168,"除丧",10,LG); s.t(520,192,"为天道",9,LG)
    s.t(390,162,"非因",9,BR)
    s.t(390,184,"非果",9,LG)
    s.t(380,244,"男子除首绖，女子除要带",9,BR)
    s.t(380,270,"同其日而不相为：祭不为除丧也",9,LG)
    s.t(380,352,"防一种滑落：把纪念降成手续",9,BR)
    s.save("lj1382a-ji-yu-chu")

def f1383a():
    s=S(); s.t(380,52,"补节：迟而不省，并而不可",15,INK); s.t(380,80,"三年而后葬：练、祥各占一月，祥毕即除",10,LG)
    s.ln(80,180,680,180,LG,0.9)
    for i,(x,lab,sub) in enumerate([(180,"葬","三年而后"),(360,"祔","既祔"),(500,"练","明月"),(620,"祥","又明月")]):
        s.dot(x,180,4,BR if i>1 else INK); s.t(x,160,lab,10,BR); s.t(x,204,sub,8,LG)
    s.rc(470,224,190,60,BR,1.1); s.t(565,250,"练、祥异月",9,OCH); s.t(565,272,"祥毕即除，不禫",9,BR)
    s.t(380,352,"时间错位，则重排而非硬套",9,BR)
    s.save("lj1383a-zai-ji")

def f1384a():
    s=S(); s.t(380,52,"代办之界：随关系递减",15,INK); s.t(380,80,"摄主之责，视死者身后有谁",10,LG)
    rows=[("大功之亲主丧","有三年之亲 → 再祭（练・祥）",140,BR),("小功・緦麻","练祭可也",206,LG),("朋友","虞・祔而已",272,LG)]
    for a,b,y,c in rows:
        s.t(180,y,a,9,INK,"end")
        s.t(210,y,"→" if False else "｜",10,LG)
        s.t(230,y,b,9,c,"start")
    s.ln(380,300,380,300,LG,0.1)
    s.t(380,352,"代行不代情，然礼不可废",9,BR)
    s.save("lj1384a-she-zhu")

def f1385a():
    s=S(); s.t(380,52,"一丝之服：为后而设",15,INK); s.t(380,80,"士之於妾本无服，唯有子者緦三月",10,LG)
    s.rc(140,130,180,70,LG,0.9); s.t(230,156,"士",11,INK); s.t(230,180,"卑：礼简",9,LG)
    s.ln(320,165,400,165,BR,1.1)
    s.rc(400,120,300,90,BR,1.0,dash="5 3")
    s.t(550,146,"妾",10,OCH)
    s.t(550,172,"有子 → 緦三月",9,BR)
    s.t(550,196,"无子 → 已",9,LG)
    s.t(380,254,"不别贵贱：只问有子无子",9,BR)
    s.t(380,352,"低到三个月的緦，也有明文",9,BR)
    s.save("lj1385a-you-zi")

def f1386a():
    s=S(); s.t(380,52,"两把尺子：追与不追",15,INK); s.t(380,80,"从君者看君，本亲者看己",10,LG)
    s.t(220,116,"从君而服",10,OCH)
    s.rc(120,132,200,64,LG,0.9,dash="5 3"); s.t(220,158,"君在服中 → 服",9,LG); s.t(220,182,"君已除 → 不税",9,BR)
    s.ln(220,196,220,240,LG,1.0,dash="3 3")
    s.rc(120,240,200,52,BR,1.1); s.t(220,272,"主体既毕，附从亦毕",9,OCH)
    s.t(560,116,"本有正亲而降服",10,OCH)
    s.rc(460,132,220,64,LG,0.9,dash="5 3"); s.t(570,158,"正亲在齐衰大功",9,LG); s.t(570,182,"降在緦小功",9,LG)
    s.ln(570,196,570,240,LG,1.0,dash="3 3")
    s.rc(460,240,220,52,BR,1.1); s.t(570,272,"则税之：追己之正亲",9,OCH)
    s.t(380,352,"同一闻丧，判据不同，结论即异",9,BR)
    s.save("lj1386a-jun-chu")

for fn in [f1382a,f1383a,f1384a,f1385a,f1386a]: fn()
print("story171 ok")
