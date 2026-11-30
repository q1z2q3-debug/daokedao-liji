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

def f1309a():
    s=S(); s.t(380,54,"一与二",15,INK); s.t(380,82,"急缓写在件数上",10,LG)
    s.rc(150,150,54,92,INK,1.2); s.t(177,272,"一节",9,BR)
    s.rc(248,150,54,92,INK,1.2); s.rc(318,150,54,92,OCH,1.2); s.t(310,272,"二节",9,BR)
    for x in (177,275,345):
        s.ln(x,150,x,150-12,INK,1.0)
    s.t(420,168,"君命",9,INK)
    s.arr(380,196,470,196,BR,1.4); s.t(520,186,"二节：走",9,BR,'start')
    s.arr(380,232,450,232,LG,1.0); s.t(500,244,"一节：趋",9,LG,'start')
    s.t(380,306,"件数是可以数的，故不必争「谁更急」",9,LG)
    s.save("lj1309a-san-jie")

def f1310a():
    s=S(); s.t(380,54,"一迎一送",15,INK); s.t(380,82,"开端让一步，收尾补一分",10,LG)
    s.ln(300,130,300,300,LG,1.4); s.t(300,120,"门",9,LG)
    s.arr(160,190,286,190,LG,1.2); s.t(170,178,"客至",8,LG,'start')
    s.ln(266,206,286,226,BR,1.2); s.ln(286,206,266,226,BR,1.2); s.t(312,222,"不敢拜迎",9,BR,'start')
    s.arr(440,250,320,250,LG,1.2); s.t(452,240,"送",8,LG,'start')
    s.dot(330,266,4,BR); s.t(352,272,"拜",9,BR,'start')
    s.t(380,304,"不敌者：只受一拜，不与之对拜",9,LG)
    s.save("lj1310a-bai-ying")

def f1311a():
    s=S(); s.t(380,54,"佩玉之声",15,INK); s.t(380,82,"走得对不对，听声音便知",10,LG)
    s.path("M 380,110 C 362,150 362,240 380,292",INK,1.3)
    s.dot(380,104,4,INK)
    s.ln(362,190,362,190,INK,0.0,'')
    s.t(336,176,"左",9,BR,'end'); s.t(424,176,"右",9,BR,'start')
    s.ring(300,200,10,OCH,1.1); s.ring(300,244,10,OCH,1.1)
    s.t(270,204,"宫",8,LG,'end'); s.t(270,248,"羽",8,LG,'end')
    s.ring(460,200,10,BR,1.1); s.ring(460,244,10,BR,1.1)
    s.t(490,204,"徵",8,LG,'start'); s.t(490,248,"角",8,LG,'start')
    s.t(380,306,"左＝君与物（宜逸）；右＝事与民（可劳）",9,LG)
    s.save("lj1311a-pei-yu")

def f1312a():
    s=S(); s.t(380,54,"结与设",15,INK); s.t(380,82,"同一件佩，两样表态",10,LG)
    s.ln(250,120,250,120,INK,0.0,'')
    s.rc(190,118,120,10,INK,1.0); s.t(250,108,"带",8,LG)
    s.ln(250,128,250,196,INK,1.0)
    s.ring(250,214,15,OCH,1.2); s.t(250,222,"结",8,OCH)
    s.ln(440,128,440,238,LG,1.0); s.dot(440,250,5,BR); s.t(466,254,"冲牙",9,BR,'start')
    s.t(250,268,"左：德佩收声",9,BR); s.t(440,282,"右：事佩仍鸣",9,LG)
    s.t(380,306,"在尊者之前，先收起「我是有德之人」",9,LG)
    s.save("lj1312a-jie-pei")

def f1313a():
    s=S(); s.t(380,54,"五等佩玉",15,INK); s.t(380,82,"玉以色分，绶以色配",10,LG)
    rows=[("天子","白玉",0,"缁"),("公侯","山玄",2,"朱"),("大夫","水苍",3,"缁"),("世子","瑜玉",1,"綦"),("士","瓀玟",0,"缊")]
    for i,(r,yu,n,shou) in enumerate(rows):
        y=120+i*38
        s.ring(210,y,12,INK,1.1)
        for k in range(n):
            s.ln(202,y-6+k*6,218,y-6+k*6,LG,0.7)
        s.t(232,y+4,r+"・"+yu,9,INK,'start')
        s.ln(390,y,470,y,BR if shou=="朱" else LG,3.0 if shou=="缁" else 1.2)
        s.t(486,y+4,shou+"组绶",8,LG,'start')
    s.t(380,312,"色之深浅、纹之有无，即是位之高低",9,LG)
    s.save("lj1313a-wu-deng-yu")

for fn in [f1309a,f1310a,f1311a,f1312a,f1313a]: fn()
print("story156 done")
