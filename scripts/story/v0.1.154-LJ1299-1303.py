# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
class S:
    def __init__(self):
        self.b = ['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>' % (P, BR),
                  '<line x1="40" y1="330" x2="720" y2="330" stroke="%s" stroke-width="1.1"/>' % BR]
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
        self.ln(x2,y2,x2-ux*k-uy*k*0.5,y2-uy*k+ux*k*0.5,c,w)
    def save(self,key):
        svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n"
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(svg)

def f1299a():
    s=S(); s.t(380,56,"五裘五裼",15,INK); s.t(380,84,"配得其色，才算礼",10,LG)
    items=[("狐白","锦衣",0),("狐青","玄绡",2),("麛","绞衣",3),("羔","缁衣",4),("狐","黄衣",1)]
    for i,(qiu,ti,n) in enumerate(items):
        x=120+i*130
        s.rc(x-40,170,80,80,INK,1.0)
        for k in range(n): s.ln(x-34,186+k*16,x+34,186+k*16,LG,0.6)
        s.t(x,158,qiu,9,BR); s.t(x,272,ti,9,OCH)
    s.t(380,310,"君狐白锦衣・士不衣狐白・犬羊之裘不裼",9,LG)
    s.save("lj1299a-qiu-se")

def f1300a():
    s=S(); s.t(380,56,"裼与袭：一开一覆",15,INK); s.t(380,84,"同裘之上，看事而定",10,LG)
    s.rc(140,150,140,120,INK,1.0); s.rc(160,170,60,40,BR,1.0); s.t(190,196,"内",8,BR)
    s.t(210,130,"裼：见美",9,OCH)
    s.arr(292,210,340,210,BR,0.9)
    s.rc(480,150,140,120,INK,1.0); s.rc(480,150,140,44,BR,1.0); s.t(550,178,"覆",8,BR)
    s.t(550,130,"袭：充美",9,OCH)
    s.t(380,300,"聘则袭・享则裼・吊则袭・君在则裼",9,LG)
    s.save("lj1300a-xi-xi")

def f1301a():
    s=S(); s.t(380,56,"一板五材",15,INK); s.t(380,84,"纯者在上下，饰者在中",10,LG)
    items=[("球玉",110,0),("象",90,0),("鱼须文竹",72,2),("竹本象",54,1)]
    for i,(lab,h,n) in enumerate(items):
        x=180+i*110
        s.rc(x-14,290-h,28,h,INK,1.0)
        for k in range(n): s.ln(x-10,290-h+14+k*18,x+10,290-h+14+k*18,LG,0.6)
        s.t(x,290-h-10,lab,8,BR)
    s.t(380,300,"天子球玉・诸侯象・大夫鱼须・士竹本象",9,LG)
    s.save("lj1301a-hu-cai")

def f1302a():
    s=S(); s.t(380,56,"笏之度",15,INK); s.t(380,84,"长二尺六寸，中博三寸",10,LG)
    s.rc(360,110,34,190,INK,1.0)
    s.rc(360,196,34,18,BR,1.0)
    s.ln(330,110,330,300,LG,0.8); s.ln(326,110,334,110,LG,0.8); s.ln(326,300,334,300,LG,0.8)
    s.t(312,208,"二尺六寸",9,BR)
    s.ln(400,196,430,196,LG,0.7); s.ln(400,214,430,214,LG,0.7)
    s.t(470,208,"中博三寸",9,OCH)
    s.t(380,308,"上首・下首各二寸半，杀六分而去一",9,LG)
    s.save("lj1302a-hu-du")

def f1303a():
    s=S(); s.t(380,56,"饰到哪一段",15,INK); s.t(380,84,"终辟・辟垂・下辟",10,LG)
    rows=[(150,"终辟",1.0),(210,"辟垂",0.55),(270,"下辟",0.18)]
    x0,x1=180,580
    for y,lab,frac in rows:
        s.rc(x0,y,x1-x0,26,INK,1.0)
        s.ln(x0,y+22,x0+(x1-x0)*frac,y+22,BR,1.6)
        s.t(x0-46,y+18,lab,9,BR)
    s.t(380,314,"诸侯终辟・大夫辟垂・士下辟",9,LG)
    s.save("lj1303a-dai")

for f in [f1299a,f1300a,f1301a,f1302a,f1303a]: f()
print("story154 done")
