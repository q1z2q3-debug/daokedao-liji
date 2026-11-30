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

def f1319a():
    s=S(); s.t(380,54,"大裘不裼",15,INK); s.t(380,82,"最重的场合，反而不装饰",10,LG)
    s.rc(230,120,140,170,INK,1.2)
    s.t(300,210,"大裘",12,INK)
    s.rc(370,120,140,170,LG,1.0,dash="5,4")
    s.t(440,210,"裼衣",12,LG); s.t(440,240,"不用",9,OCH)
    s.t(300,312,"祭天所服",9,BR)
    s.t(380,356,"美藏于内，不见其表",9,LG)
    s.save("lj1319a-da-qiu")

def f1320a():
    s=S(); s.t(380,54,"父命呼：三样东西先放下",15,INK); s.t(380,82,"至亲一呼，礼为之让路",10,LG)
    s.rc(140,140,120,90,LG,1.0); s.t(200,180,"手执业",10,INK); s.t(200,208,"投之",9,OCH)
    s.rc(300,140,120,90,LG,1.0); s.t(360,180,"食在口",10,INK); s.t(360,208,"吐之",9,OCH)
    s.rc(460,140,120,90,LG,1.0); s.t(520,180,"徐趋之节",10,INK); s.t(520,208,"不用",9,OCH)
    s.arr(200,250,200,272,LG,0.8); s.arr(360,250,360,272,LG,0.8); s.arr(520,250,520,272,LG,0.8)
    s.rc(180,280,380,28,INK,1.1)
    s.t(380,299,"唯而不诺・走而不趋",11,BR)
    s.t(380,350,"一字之差，即急缓之别",9,LG)
    s.save("lj1320a-tou-ye")

def f1321a():
    s=S(); s.t(380,54,"一道门，四道位",15,INK); s.t(380,82,"离中门愈近，位愈高",10,LG)
    s.ln(180,140,180,300,BR,3.0); s.t(180,128,"枨（西）",8,BR)
    s.ln(380,150,380,290,BR,3.0); s.t(380,276,"闑",8,BR)
    s.ln(580,140,580,300,BR,3.0); s.t(580,128,"枨（东）",8,BR)
    s.ln(180,300,580,300,LG,1.4); s.t(380,318,"阈（门限）",8,LG)
    s.t(230,210,"士介",9,LG); s.t(380,128,"君（中门）",9,BR); s.t(300,246,"上介",9,BR); s.t(452,246,"大夫之介",9,LG)
    s.t(380,352,"同行而不重叠，各守其位",9,LG)
    s.save("lj1321a-san-men")

def f1322a():
    s=S(); s.t(380,54,"三等步幅",15,INK); s.t(380,82,"愈尊愈密，愈卑愈宽",10,LG)
    for i,(lab,step) in enumerate([("君与尸",18),("大夫",34),("士",54)]):
        y=150+i*78
        s.t(150,y,"",8,LG,'end')
        n=6
        for k in range(n):
            s.dot(230+k*step,y,4,OCH if i==0 else (BR if i==1 else LG))
        s.t(180,y+4,lab,9,INK,'end')
        s.ln(230,y-16,230+(n-1)*step,y-16,LG,0.8,'3,3')
    s.t(560,170,"接武：蹈半迹",8,BR,'start')
    s.t(560,248,"继武：迹相及",8,BR,'start')
    s.t(560,326,"中武：间容迹",8,BR,'start')
    s.t(380,366,"尊者的步子更密——慢是位置的特权",9,LG)
    s.save("lj1322a-san-wu")

def f1323a():
    s=S(); s.t(380,54,"齐如流",15,INK); s.t(380,82,"足不举，裳边曳地如水",10,LG)
    s.ln(160,268,620,268,LG,1.2)
    for k in range(16):
        s.ell(180+k*27,262,10,4,LG,0.7)
    s.path("M 170,200 Q 300,236 380,214 Q 470,192 600,208",INK,1.1)
    s.t(380,186,"裳下之齐（缉边）",9,BR)
    s.t(240,300,"不举足：曳踵循地，足迹密而相叠",9,LG,'start')
    s.t(380,316,"席上亦然：狭处更须慢",9,LG)
    s.t(380,352,"最慢的走法，走出的是一条线",9,LG)
    s.save("lj1323a-quan-tun")

for fn in [f1319a,f1320a,f1321a,f1322a,f1323a]: fn()
print("story158 done")
