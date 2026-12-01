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

def f1359a():
    s=S(); s.t(380,52,"四代官数：五十・百・二百・三百",15,INK); s.t(380,80,"郑以「差」推：当为六十・百二十・二百四十",10,LG)
    xs=[180,320,460,600]; hs=[40,80,120,160]
    for i,x in enumerate(xs):
        s.rc(x-40,270-hs[i],80,hs[i],BR,1.0)
        s.t(x,270-hs[i]-12,["50","100","200","300"][i],10,OCH)
        s.t(x,296,["虞","夏","殷","周"][i],9,INK)
        s.t(x,314,"（%s）"%["60","120","240","360"][i],8,LG)
    s.ln(140,270,650,270,BR,1.0)
    s.t(380,352,"本数与推数，差以六十递进",9,BR)
    s.save("lj1359a-si-guan")

def f1360a():
    s=S(); s.t(380,52,"四代丧葬之饰：绥・绸练・崇牙・璧翣",15,INK); s.t(380,80,"饰弥多者，礼弥备",10,LG)
    xs=[180,330,480,630]
    for i,x in enumerate(xs):
        s.ln(x,150,x,290,BR,1.6); s.dot(x,144,4,OCH)
        if i==0:
            s.ln(x,160,x-10,176,LG,0.9); s.ln(x,160,x+10,176,LG,0.9)
        if i==1:
            s.rc(x+3,166,26,40,LG,0.9)
        if i==2:
            for k in range(3): s.path("M %d,%d L %d,%d L %d,%d Z"%(x+2,170+k*16,x+22,166+k*16,x+2,178+k*16),LG,0.7)
        if i==3:
            s.rc(x+2,164,30,44,BR,1.0); s.dot(x+17,186,3,OCH)
        s.t(x,310,["虞：绥","夏：绸练","殷：崇牙","周：璧翣"][i],9,BR)
    s.t(380,352,"旗与翣，皆丧之饰",9,LG)
    s.save("lj1360a-sang-shi")

def f1361a():
    s=S(); s.t(380,52,"全篇之收：服・器・官",15,INK); s.t(380,80,"鲁兼用之，天下资取焉",10,LG)
    for i,(x,lab,n) in enumerate([(200,"服","四代冕服"),(380,"器","尊勺鼓磬"),(560,"官","五十至三百")]):
        s.rc(x-70,160,140,72,BR,1.1)
        s.t(x,198,lab,13,OCH)
        s.t(x,222,n,8,LG)
    s.ln(270,196,310,196,LG,0.9); s.ln(450,196,490,196,LG,0.9)
    s.t(380,270,"收于三字：服、器、官",9,BR)
    s.t(380,300,"一篇三十八节，尽归于此",9,LG)
    s.t(380,352,"许以王礼，报周公之勋",9,LG)
    s.save("lj1361a-shou-pian")

for fn in [f1359a,f1360a,f1361a]: fn()
print("story166 ok")
