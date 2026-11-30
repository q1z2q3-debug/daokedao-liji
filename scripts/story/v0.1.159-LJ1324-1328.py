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

def f1324a():
    s=S(); s.t(380,54,"负斧依，南乡而立",15,INK); s.t(380,82,"背后有凭，面前有向",10,LG)
    s.rc(240,110,240,180,OCH,1.4)
    for k in range(3):
        for j in range(3):
            x=280+j*80; y=140+k*52
            s.path("M %d,%d L %d,%d L %d,%d Z"%(x-10,y+10,x,y-12,x+10,y+10),INK,0.8)
            s.ln(x,y+10,x,y+22,INK,0.8)
    s.t(360,278,"斧依（画斧之屏）",8,BR)
    s.dot(360,306,5,INK); s.ln(360,300,360,318,LG,0.8)
    s.t(520,150,"负：背倚此屏",9,BR,'start')
    s.t(520,186,"南乡：面南而立",9,BR,'start')
    s.t(360,350,"此「天子」乃周公摄位",9,LG)
    s.save("lj1324a-fu-yi")

def f1325a():
    s=S(); s.t(380,54,"三公在中阶之前",15,INK); s.t(380,82,"最尊之位不在两旁，而在正面",10,LG)
    s.ln(230,150,230,290,BR,2.6); s.ln(380,170,380,290,BR,2.0); s.ln(530,150,530,290,BR,2.6)
    s.t(230,140,"阼阶",8,BR); s.t(380,160,"中阶",8,BR); s.t(530,140,"西阶",8,BR)
    s.dot(380,204,5,OCH); s.t(404,210,"三公",10,OCH,"start")
    s.dot(300,240,4,LG); s.t(300,258,"诸侯",8,LG)
    s.dot(462,240,4,LG); s.t(462,258,"诸伯",8,LG)
    s.dot(270,282,4,LG); s.t(270,300,"诸子",8,LG)
    s.dot(490,282,4,LG); s.t(490,300,"诸男",8,LG)
    s.t(380,352,"近主者尊，位次即距离",9,LG)
    s.save("lj1325a-wu-deng")

def f1326a():
    s=S(); s.t(380,54,"四门之外，各就其方",15,INK); s.t(380,82,"外人向内，礼让出朝向",10,LG)
    s.rc(240,120,280,180,LG,1.0)
    s.t(380,214,"明堂",10,INK)
    s.t(380,112,"九夷（东门・西面）",9,BR)
    s.t(380,318,"五狄（北门・南面）",9,BR)
    s.t(140,214,"六戎\n西门",9,BR,'start') if False else s.t(226,250,"六戎（西门・东面）",9,BR,'end')
    s.t(534,250,"八蛮（南门・北面）",9,BR,'start')
    s.arr(380,128,380,150,LG,0.9); s.arr(380,292,380,272,LG,0.9)
    s.t(380,346,"门之外，不及庭：给位置，不给席位",9,LG)
    s.save("lj1326a-si-yi")

def f1327a():
    s=S(); s.t(380,54,"九采在应门之外",15,INK); s.t(380,82,"诸侯入内，牧留外而察",10,LG)
    for i,(lab,y) in enumerate([("皋门",130),("库门",164),("雉门",198),("应门",232),("路门",266)]):
        s.ln(240,y,520,y,BR if lab=="应门" else LG,1.6 if lab=="应门" else 0.9)
        s.t(200,y+4,lab,8,BR if lab=="应门" else LG,'end')
    s.dot(380,300,4,OCH); s.t(380,318,"九采（北面东上）",9,OCH)
    s.ln(240,232,240,290,LG,0.8,'4,3'); s.ln(520,232,520,290,LG,0.8,'4,3')
    s.t(380,352,"五门之内是诸侯，门外是牧",9,LG)
    s.save("lj1327a-ying-men")

def f1328a():
    s=S(); s.t(380,54,"六年与七年",15,INK); s.t(380,82,"摄而能治，治成而退",10,LG)
    s.ln(120,210,640,210,LG,1.2)
    for i,(x,lab) in enumerate([(180,"相武王"),(300,"践位"),(440,"六年朝诸侯"),(580,"七年致政")]):
        s.dot(x,210,5,OCH if i<3 else BR)
        s.t(x,190,lab,9,BR if i<3 else OCH)
        s.t(x,232,["伐纣","治天下","制礼作乐・颁度量","归政成王"][i],8,LG)
    s.t(380,290,"勋劳在制度，不在权位",10,BR)
    s.t(380,352,"最高的功，是功成而退",9,LG)
    s.save("lj1328a-jian-zuo")

for fn in [f1324a,f1325a,f1326a,f1327a,f1328a]: fn()
print("story159 done")
