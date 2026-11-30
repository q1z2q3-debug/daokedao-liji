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
    def ring(self,x,y,r=8,c=INK,sw=1.1):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>'%(x,y,r,c,sw))
    def ell(self,cx,cy,rx,ry,c=INK,sw=1.1):
        self.b.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="%s" stroke-width="%s"/>'%(cx,cy,rx,ry,c,sw))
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

def f1304a():
    s=S(); s.t(380,56,"绅长三等",15,INK); s.t(380,84,"以身为尺，不以器为尺",10,LG)
    s.ln(150,120,650,120,INK,1.2); s.t(150,108,"带",8,LG)
    for i,(x,ln_,lab) in enumerate([(300,150,"士・三尺"),(470,125,"有司・二尺五")]):
        s.ln(x,120,x,120+ln_,BR,1.4)
        s.ln(x-8,120+ln_,x+8,120+ln_,LG,0.8)
        s.t(x,120+ln_+20,lab,9,BR)
    s.t(620,190,"大夫大带：广四寸",9,BR)
    s.t(380,310,"绅、韠、结三者同长，故曰三齐",9,LG)
    s.save("lj1304a-shen-chang")

def f1305a():
    s=S(); s.t(380,56,"一块蔽膝，四种削法",15,INK); s.t(380,84,"色从裳，角从位",10,LG)
    for i,(lab,note) in enumerate([("天子・直","四角直"),("公侯・方","杀四角"),("大夫・圜","后挫角"),("士・正","直方之间")]):
        x=150+i*150; x0,x1,y0,y1=x-50,x+50,150,250
        if i==0: d="M %d,%d L %d,%d L %d,%d L %d,%d Z"%(x0,y0,x1,y0,x1,y1,x0,y1)
        elif i==1: c=12; d="M %d,%d L %d,%d L %d,%d L %d,%d L %d,%d L %d,%d L %d,%d L %d,%d Z"%(x0+c,y0,x1-c,y0,x1,y0+c,x1,y1-c,x1-c,y1,x0+c,y1,x0,y1-c,x0,y0+c)
        elif i==2: r=22; d="M %d,%d Q %d,%d %d,%d L %d,%d Q %d,%d %d,%d L %d,%d L %d,%d Z"%(x0,y0+r,x0,y0,x0+r,y0,x1-r,y0,x1,y0,x1,y0+r,x1,y1,x0,y1)
        else: c=6; d="M %d,%d L %d,%d L %d,%d L %d,%d Z"%(x0+c,y0,x1-c,y0,x1,y1,x0,y1)
        s.path(d,INK,1.0)
        s.t(x,140,lab,9,BR); s.t(x,268,note,8,LG)
    s.t(380,300,"下广二尺，上广一尺，长三尺",9,LG)
    s.save("lj1305a-bi-se")

def f1306a():
    s=S(); s.t(380,56,"三命三色",15,INK); s.t(380,84,"缊、赤、赤而葱",10,LG)
    for i,(lab,c1,c2) in enumerate([("一命","缊","幽"),("再命","赤","幽"),("三命","赤","葱")]):
        x=200+i*160
        s.rc(x-40,150,80,80,INK,1.0)
        for k in range(4 if c1=="赤" else 2): s.ln(x-34,166+k*14,x+34,166+k*14,BR if c1=="赤" else OCH,0.8)
        s.t(x,144,lab,10,INK); s.t(x,250,c1+"韨",9,BR)
        s.dot(x,290,6,OCH if c2=="葱" else INK)
        s.t(x,312,c2+"衡",8,LG)
    s.save("lj1306a-fu-se")

def f1307a():
    s=S(); s.t(380,56,"六服：画与刻",15,INK); s.t(380,84,"愈尊愈画，愈下愈刻",10,LG)
    names=["袆衣","揄狄","屈狄","鞠衣","襢衣","褖衣"]
    for i,nm in enumerate(names):
        x=120+i*105
        s.path("M %d,150 L %d,150 L %d,250 L %d,250 Z"%(x-26,x+26,x+34,x-34),INK,1.0)
        for k in range(3 if i<2 else 1):
            s.ln(x-14+ k*12,168,x-6+k*12,186,LG,0.6)
        s.t(x,140,nm,9,BR)
        s.t(x,272,["画","画","刻","素","素","素"][i],8,OCH)
    s.t(380,304,"唯世妇命於奠茧，其他从男子",9,LG)
    s.save("lj1307a-liu-fu")

def f1308a():
    s=S(); s.t(380,56,"侍君之身",15,INK); s.t(380,84,"折、垂、下、上",10,LG)
    s.path("M 330,110 Q 300,190 330,270",INK,1.1)
    s.dot(330,110,4,LG)
    s.ln(330,150,330,250,BR,1.2); s.t(284,210,"绅垂",8,BR,'end')
    s.arr(350,200,420,240,LG,0.9); s.t(400,258,"视下",8,LG)
    s.arr(350,160,420,128,LG,0.9); s.t(412,122,"听上",8,LG)
    s.t(380,306,"下不过带，高不过袷",9,BR)
    s.save("lj1308a-shi-jun")

for f in [f1304a,f1305a,f1306a,f1307a,f1308a]: f()
print("story155 done")
