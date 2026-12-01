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
    def rc(self,x,y,w,h,c=INK,sw=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(x,y,w,h,c,sw,d))
    def dot(self,x,y,r=3.0,c=INK):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(x,y,r,c))
    def path(self,d,c=INK,sw=1.1,fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>'%(d,fill,c,sw))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def arr(self,x1,y1,x2,y2,c=BR,w=1.0):
        self.ln(x1,y1,x2,y2,c,w)
        dx,dy=x2-x1,y2-y1; L=(dx*dx+dy*dy)**0.5; ux,uy=dx/L,dy/L; k=7
        self.ln(x2,y2,x2-ux*k+uy*k*0.5,y2-uy*k-ux*k*0.5,c,w)
        self.ln(x2,y2,x2-ux*k+uy*k*0.5,y2-uy*k+ux*k*0.5,c,w)
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")

def f1339a():
    s=S(); s.t(380,54,"四代之路，一车一名",15,INK); s.t(380,82,"由素而饰，由木而玉",10,LG)
    for i,(lab,x) in enumerate([("虞・鸾车",180),("夏・钩车",320),("殷・大路",460),("周・乘路",600)]):
        s.rc(x-46,150,92,44,LG,1.0)
        s.dot(x-30,206,7,INK); s.dot(x+30,206,7,INK)
        s.t(x,246,lab,9,BR)
    s.t(180,274,"铃",8,LG); s.t(320,274,"曲舆",8,LG); s.t(460,274,"素木",8,LG); s.t(600,274,"玉饰",8,LG)
    s.t(380,306,"祭天用大路：最重的礼配最素的器",9,BR)
    s.t(380,352,"说得清来历，才叫礼",9,LG)
    s.save("lj1339a-si-lu")

def f1340a():
    s=S(); s.t(380,54,"四代旌旗，各随代色",15,INK); s.t(380,82,"虞但注旄，夏始加旒",10,LG)
    for i,(x,lab,n) in enumerate([(200,"虞：緌",1),(320,"夏：旂",4),(460,"殷：大白",0),(600,"周：大赤",0)]):
        s.ln(x,160,x,280,BR,2.2)
        s.dot(x,152,6,OCH)
        if n:
            for k in range(n):
                s.ln(x+4,170+k*22,x+32,170+k*22,LG,0.9)
                s.path("M %d,%d L %d,%d L %d,%d Z"%(x+32,166+k*22,x+44,170+k*22,x+32,174+k*22),LG,0.7)
        else:
            if lab.startswith("殷"):
                s.rc(x+4,168,34,46,LG,1.0)
            else:
                s.rc(x+4,168,34,46,OCH,1.2)
        s.t(x,300,lab,9,BR)
    s.t(460,300,"殷：大白",9,BR); s.t(600,300,"周：大赤",9,BR)
    s.t(380,352,"色即是文，无需再画",9,LG)
    s.save("lj1340a-si-qi")

def f1341a():
    s=S(); s.t(380,54,"三代之马，皆以鬣为尚",15,INK); s.t(380,82,"顺正色：青赤黄白黑",10,LG)
    data=[(220,P,INK,"夏：骆（白身黑鬣）"),(380,P,INK,"殷：白马黑首"),(540,P,OCH,"周：黄马赤鬣")]
    for i,(x,body,mane,lab) in enumerate(data):
        s.rc(x-52,178,96,32,INK,1.0)
        for k in range(6):
            s.ln(x-46+k*8,178,x-46+k*8,158,mane,1.6)
        s.ln(x+44,188,x+62,176,INK,1.2); s.ln(x+62,176,x+72,180,INK,1.0)
        s.ln(x-36,210,x-36,236,INK,1.3); s.ln(x+34,210,x+34,236,INK,1.3)
        s.t(x,258,lab,9,BR)
    s.t(380,300,"周尚赤而用黄：不敢尽，就近",9,BR)
    s.t(380,352,"颜色是写给天看的简历",9,LG)
    s.save("lj1341a-san-ma")

def f1342a():
    s=S(); s.t(380,54,"四代尊：看足与饰",15,INK); s.t(380,82,"瓦 一 山云 一 无足 一 羽骨",10,LG)
    xs=[200,320,450,580]
    labs=["虞：泰（瓦）","夏：山罍（画山云）","殷：著（无足）","周：牺象（饰）"]
    for i,x in enumerate(xs):
        s.rc(x-34,150,68,64,LG,1.0)
        if i==1:
            s.ln(x-24,160,x-8,160,LG,0.9); s.ln(x-8,160,x+2,176,LG,0.9); s.ln(x+2,176,x+16,176,LG,0.9)
        if i==3:
            for k in range(3):
                s.ln(x-18+k*16,180,x-12+k*16,196,LG,0.8)
        if i==2:
            s.t(x,226,"无足",8,BR)
        else:
            s.ln(x-20,214,x-20,226,LG,1.2); s.ln(x+20,214,x+20,226,LG,1.2)
        s.t(x,248,labs[i],8,BR)
    s.t(380,282,"或用三代，或用四代：随其存者",9,BR)
    s.t(380,352,"质文之序，在足与饰之间",9,LG)
    s.save("lj1342a-si-zun")

def f1343a():
    s=S(); s.t(380,54,"三代之爵，同形异名",15,INK); s.t(380,82,"盏・斝・爵：形同而饰义不同",10,LG)
    for i,(x,lab) in enumerate([(240,"夏：盏（玉饰仍雕）"),(380,"殷：斝（画禾稼）"),(520,"周：爵")]):
        s.path("M %d,170 L %d,170 L %d,214 Q %d,236 %d,214 Z"%(x-44,x+44,x+44,x,x-44),INK,1.1)
        s.ln(x-44,214,x-44,232,INK,1.1); s.ln(x,232,x,218,INK,1.0); s.ln(x+44,214,x+44,232,INK,1.1)
        s.t(x,258,lab,9,BR)
    s.dot(380,196,3,OCH)
    s.t(380,300,"名变而形不变：名是附加在形上的立场",9,BR)
    s.t(380,352,"名亦载义",9,LG)
    s.save("lj1343a-san-jue")

for fn in [f1339a,f1340a,f1341a,f1342a,f1343a]: fn()
print("story162 done")
