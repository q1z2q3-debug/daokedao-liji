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

def f1349a():
    s=S(); s.t(380,52,"四器，四个被灭的国",15,INK); s.t(380,80,"伐国迁重器，以分同姓",10,LG)
    xs=[180,330,480,630]
    labs=["崇鼎","贯鼎","大璜","封父龟"]
    for i,x in enumerate(xs):
        if i<2:
            s.rc(x-34,168,68,40,LG,1.0)
            s.ln(x-38,168,x+38,168,BR,1.4)
            s.ln(x-24,168,x-24,180,LG,0.8); s.ln(x+24,168,x+24,180,LG,0.8)
            s.ln(x-26,208,x-30,224,INK,1.1); s.ln(x+26,208,x+30,224,INK,1.1)
            s.ln(x,208,x,224,INK,1.1)
        elif i==2:
            s.path("M %d,186 Q %d,148 %d,186 L %d,196 Q %d,160 %d,196 Z"%(x-28,x,x+28,x+28,x,x-28),BR,1.0)
        else:
            s.path("M %d,166 Q %d,150 %d,166 L %d,206 Q %d,222 %d,206 Z"%(x-30,x,x+30,x+30,x,x-30),INK,1.0)
            s.ln(x-30,166,x-34,178,LG,0.9); s.ln(x+30,166,x+34,178,LG,0.9)
        s.t(x,240,labs[i],9,BR)
    s.t(380,268,"崇・贯・封父：国名；璜：夏后氏之宝",8,LG)
    s.t(380,352,"器上有国名，器即国格",9,LG)
    s.save("lj1349a-si-qi")

def f1350a():
    s=S(); s.t(380,52,"越棘与大弓：鲁所藏的兵器",15,INK); s.t(380,80,"棘是戟，不是荆棘",10,LG)
    s.ln(200,290,200,150,INK,2.4)
    s.t(200,132,"棘（戟）",9,OCH)
    for k in range(3): s.ln(186,168+k*18,214,162+k*18,BR,1.0)
    s.path("M 186,150 L 200,140 L 214,150 Z",BR,1.0)
    s.path("M 300,160 Q 420,150 470,190 Q 400,206 300,200",BR,1.4)
    s.ln(300,186,470,186,LG,0.7)
    s.ln(300,160,300,200,INK,1.0); s.ln(470,190,470,200,INK,1.0)
    s.t(390,232,"大弓",9,OCH)
    s.t(380,300,"一近一远：戟以刺，弓以射",9,BR)
    s.t(380,352,"文器之外，另有武备",9,LG)
    s.save("lj1350a-rong-qi")

def f1351a():
    s=S(); s.t(380,52,"三鼓：足・楹・县",15,INK); s.t(380,80,"同一面鼓，三种立身之法",10,LG)
    for i,x in enumerate([180,380,580]):
        s.rc(x-42,150,84,50,BR,1.0)
        s.ln(x-42,160,x+42,160,LG,0.7)
        if i==0:
            s.ln(x-30,200,x-30,232,INK,1.3); s.ln(x+30,200,x+30,232,INK,1.3)
            s.t(x,252,"四足立地",8,LG)
        if i==1:
            s.ln(x,200,x,248,INK,2.0); s.dot(x,246,3,OCH)
            s.t(x,266,"柱贯中上出",8,LG)
        if i==2:
            s.ln(x-56,124,x+56,124,BR,1.6)
            s.ln(x-42,150,x-42,124,INK,1.0); s.ln(x+42,150,x+42,124,INK,1.0)
            s.t(x,112,"县于簨虡",8,LG)
    s.t(380,300,"立地→贯柱→悬空",9,BR)
    s.t(380,352,"离地一寸，即进一文",9,LG)
    s.save("lj1351a-san-gu")

def f1352a():
    s=S(); s.t(380,52,"三器，三个始作之名",15,INK); s.t(380,80,"和与离，皆言其次序",10,LG)
    for i,x in enumerate([220,380,540]):
        y=196
        if i==0:
            s.path("M %d,%d L %d,%d L %d,%d L %d,%d Z"%(x-26,y-24,x+26,y-24,x+20,y+24,x-20,y+24),BR,1.0)
            s.t(x,y+42,"和钟",9,OCH)
        if i==1:
            for k in range(3):
                yy=y-24+k*18
                s.path("M %d,%d L %d,%d L %d,%d L %d,%d"%(x-30,yy,x+30,yy,x+26,yy+8,x-26,yy+8),LG,0.9)
                s.ln(x,yy,x,yy-10,LG,0.6)
            s.t(x,y+46,"离磬",9,OCH)
        if i==2:
            s.rc(x-40,y-10,80,34,BR,1.0)
            for k in range(4): s.ln(x-28+k*16,y-18,x-28+k*16,y-4,INK,1.0)
            s.t(x,y+46,"笙簧",9,OCH)
        s.t(x,y-52,["垂","叔","女娲"][i],10,INK)
    s.t(380,300,"作器者有名，器乃有始",9,BR)
    s.t(380,352,"器存而人可佚，人佚而器不亡",9,LG)
    s.save("lj1352a-san-zuo")

def f1353a():
    s=S(); s.t(380,52,"一具悬架：横曰簨，植曰虡",15,INK); s.t(380,80,"三代之饰，愈后愈多",10,LG)
    s.ln(180,150,600,150,BR,2.2); s.ln(180,150,180,268,BR,2.0); s.ln(600,150,600,268,BR,2.0)
    s.t(390,140,"簨（横）",9,OCH); s.t(168,214,"虡",9,OCH,"end")
    for i,x in enumerate([240,320,400,480]):
        s.ln(x,150,x,176,LG,0.9); s.path("M %d,176 L %d,188 L %d,176 Z"%(x-12,x,x+12),LG,0.8)
    s.t(380,300,"夏饰以龙，殷刻重牙，周加璧翣",9,BR)
    s.t(380,352,"有骨而后有饰",9,LG)
    s.save("lj1353a-san-shi")

for fn in [f1349a,f1350a,f1351a,f1352a,f1353a]: fn()
print("story164 ok")
