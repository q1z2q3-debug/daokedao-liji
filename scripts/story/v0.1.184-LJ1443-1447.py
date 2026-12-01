# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
class S:
    def __init__(self):
        self.b=['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>'%(P,BR)]
    def ln(self,x1,y1,x2,y2,c=INK,w=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,x2,y2,c,w,d))
    def rc(self,x,y,w,h,c=INK,sw=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(x,y,w,h,c,sw,d))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")

def f1443a():
    s=S(); s.t(380,52,"站在缝里",15,INK); s.t(380,80,"上是君，下是族",10,LG)
    s.rc(280,100,200,40,BR,1.1); s.t(380,126,"君",11,OCH)
    s.rc(240,164,280,52,LG,0.9,"4 3"); s.t(380,186,"公子",10,LG); s.t(380,204,"上不得宗君",8,LG)
    s.rc(120,238,520,44,LG,0.9,"4 3"); s.t(380,266,"族（须有人领）",9,LG)
    s.t(380,310,"无人领，则房无主",9,LG)
    s.t(380,344,"三变：或小宗摄，或大宗统，或皆无",9,BR)
    s.t(380,376,"过渡之身，礼为之单设一格",9,BR)
    s.save("lj1443a-jia-feng")

def f1444a():
    s=S(); s.t(380,52,"君命一人为宗",15,INK); s.t(380,80,"宗不自立，由命而生",10,LG)
    s.rc(300,100,160,42,BR,1.1); s.t(380,127,"君",11,OCH)
    s.ln(380,142,380,196,BR,1.0)
    s.rc(300,196,160,46,LG,0.9); s.t(380,224,"適昆弟",9,LG)
    s.t(380,166,"命",9,BR)
    s.rc(120,262,160,42,LG,0.9,"4 3"); s.t(200,288,"诸公子",9,LG)
    s.rc(480,262,160,42,LG,0.9,"4 3"); s.t(560,288,"诸公子",9,LG)
    s.ln(300,232,200,262,LG,0.9); s.ln(460,232,560,262,LG,0.9)
    s.t(380,330,"所宗者適，如大宗；所宗者庶，如小宗",9,BR)
    s.t(380,370,"比照其礼，不冒其名",9,BR)
    s.save("lj1444a-jun-ming")

def f1445a():
    s=S(); s.t(380,52,"线到尽头",15,INK); s.t(380,80,"绝族无移服",10,LG)
    ys=[100,144,188,232,276]
    for i,(a,y) in enumerate(zip(["高祖","曾祖","祖","父","己"],ys)):
        s.rc(300,y,160,32,LG,0.9,"4 3"); s.t(380,y+20,a,9,LG)
        if i: s.ln(380,y-12,380,y,LINE,0.9)
    s.ln(380,308,380,332,BR,1.0)
    s.t(380,354,"族兄弟之子",9,BR); s.t(380,376,"不相为服",9,BR)
    s.t(560,330,"此处止",8,LG)
    s.save("lj1445a-zhi-chu")

def f1446a():
    s=S(); s.t(380,52,"一环扣一环",15,INK); s.t(380,80,"亲亲故尊祖，尊祖故敬宗",10,LG)
    names=["亲亲","尊祖","敬宗","收族","宗庙严","重社稷"]
    for i,a in enumerate(names):
        x=70+i*110; c=BR if i%2==0 else LG
        s.rc(x,180,86,46,c,1.0 if c==BR else 0.9,None if c==BR else "4 3")
        s.t(x+43,208,a,8,INK if c==BR else LG)
        if i<len(names)-1:
            s.ln(x+86,203,x+110,203,LINE,0.9)
    s.t(380,270,"起于父母，六环而上",9,LG)
    s.t(380,318,"哪一环断，上面几环都空转",9,BR)
    s.t(380,376,"大制度，小起点",9,BR)
    s.save("lj1446a-liu-huan")

def f1447a():
    s=S(); s.t(380,52,"最后一声",15,INK); s.t(380,80,"礼俗成，然后乐",10,LG)
    names=["爱百姓","刑罚中","庶民安","财用足","百志成","礼俗刑"]
    for i,a in enumerate(names):
        y=104+i*32
        s.rc(70,y,280,26,LG,0.9,"4 3"); s.t(210,y+18,a,8,LG)
        if i<len(names)-1: s.ln(100,y+26,100,y+32,LINE,0.9)
    s.ln(350,244,430,244,BR,0.9)
    s.rc(430,210,180,70,BR,1.2); s.t(520,240,"乐",14,OCH); s.t(520,264,"人乐之无厌",9,LG)
    s.t(380,330,"财足俗成，皆过程",9,LG)
    s.t(380,368,"德不见而人不忘，斯为成",9,BR)
    s.save("lj1447a-ba-huan")

f1443a(); f1444a(); f1445a(); f1446a(); f1447a()
print("ok")
