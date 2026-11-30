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

def f1334a():
    s=S(); s.t(380,54,"君阼，夫人房",15,INK); s.t(380,82,"一东一西，一外一内",10,LG)
    s.rc(200,120,360,180,LG,1.0)
    s.ln(200,196,560,196,LG,0.8,'4,3')
    s.dot(260,240,6,OCH); s.t(260,264,"君・卷冕・阼",10,OCH)
    s.dot(500,152,6,BR); s.t(500,132,"夫人・副袆・房",10,BR)
    s.t(380,196,"堂",9,LG)
    s.t(380,318,"肉袒迎牲于门 ／ 荐豆笾于户",9,BR)
    s.t(380,352,"位置定则事定",9,LG)
    s.save("lj1334a-jun-fu")

def f1335a():
    s=S(); s.t(380,54,"一岁之祭，春祠独阙",15,INK); s.t(380,82,"有者四时常祭，阙者一格空着",10,LG)
    xs=[240,380,520]; labs=["夏礿","秋尝","冬烝"]
    for i,x in enumerate(xs):
        s.dot(x,150,7,OCH); s.t(x,128,labs[i],11,BR)
    s.dot(240,222,7,LG); s.t(240,246,"春社（田）",9,LG)
    s.dot(380,222,7,LG); s.t(380,246,"秋狝（田）",9,LG)
    s.dot(520,222,7,LG); s.t(520,246,"大蜡（十二月）",9,LG)
    s.rc(140,236,54,40,LG,0.8,dash='3,3'); s.t(167,262,"春祠阙",8,LG)
    s.t(380,300,"阙不是漏，是让位于朝与巡守",9,BR)
    s.t(380,352,"数得出缺项，才数得清身分",9,LG)
    s.save("lj1335a-si-shi")

def f1336a():
    s=S(); s.t(380,54,"大庙似明堂",15,INK); s.t(380,82,"三句皆无「如」字，注家以「似」解之",10,LG)
    s.rc(240,120,280,180,OCH,1.2); s.t(380,214,"大庙",11,INK)
    s.rc(216,96,328,228,LG,1.0,dash='6,4'); s.t(566,110,"明堂之制（虚）",9,LG,'start')
    s.t(380,318,"库门似皋门　雉门似应门",9,BR)
    s.t(380,352,"相似是外观，相同是名分",9,LG)
    s.save("lj1336a-wu-men")

def f1337a():
    s=S(); s.t(380,54,"振木铎於朝",15,INK); s.t(380,82,"一声先出，众乃聚",10,LG)
    s.rc(340,120,80,90,OCH,1.3)
    s.ln(380,120,380,96,OCH,1.2); s.t(380,88,"柄",8,LG)
    s.dot(380,190,5,BR); s.ln(380,200,380,214,BR,1.0); s.t(380,230,"木舌",8,LG)
    for i in range(5):
        a=-40+i*20
        s.ln(424,140+i*12,470,128+i*10,LG,0.8); s.ln(424,168+i*12,470,176+i*10,LG,0.8)
    s.t(500,158,"警众",9,BR,'start')
    s.t(380,318,"文事木铎，武事金铎",9,BR)
    s.t(380,352,"政自声始",9,LG)
    s.save("lj1337a-mu-duo")

def f1338a():
    s=S(); s.t(380,54,"九目皆天子之庙饰",15,INK); s.t(380,82,"饰不是装饰，是刻在木石上的身分",10,LG)
    s.rc(280,130,200,150,LG,1.0)
    s.t(380,210,"大庙",11,INK)
    s.t(250,120,"山节（斗拱）",8,BR,'end'); s.t(250,150,"藻棁（短柱）",8,BR,'end')
    s.t(250,180,"复庙（重屋）",8,BR,'end'); s.t(250,210,"重檐",8,LG,'end')
    s.t(250,240,"刮楹",8,LG,'end'); s.t(250,270,"达乡",8,LG,'end')
    s.t(510,120,"反坫出尊",8,BR,'start'); s.t(510,150,"崇坫康圭",8,BR,'start')
    s.t(510,180,"疏屏",8,BR,'start')
    s.t(380,310,"九目可数，等级便瞒不过",9,BR)
    s.t(380,352,"看得见的等，才守得住",9,LG)
    s.save("lj1338a-miao-shi")

for fn in [f1334a,f1335a,f1336a,f1337a,f1338a]: fn()
print("story161 done")
