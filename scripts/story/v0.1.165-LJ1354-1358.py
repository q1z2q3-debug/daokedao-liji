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

def f1354a():
    s=S(); s.t(380,52,"四代粢盛之器：两・四・六・八",15,INK); s.t(380,80,"名四而用一，皆盛黍稷",10,LG)
    xs=[170,330,490,640]
    cnts=[2,4,6,8]
    labs=["虞：两敦","夏：四琏","殷：六瑚","周：八簋"]
    for i,x in enumerate(xs):
        n=cnts[i]
        for k in range(n):
            col=k%4; row=k//4
            cx=x-30+col*20; cy=170+row*22
            s.rc(cx,cy,14,14,LG,0.9)
        s.t(x,262,labs[i],9,BR)
        s.t(x,282,"%d 器"%n,8,LG)
    s.t(380,312,"数由二而八，所盛仍是黍稷",9,BR)
    s.t(380,352,"器增而礼繁，用不改",9,LG)
    s.save("lj1354a-si-gui")

def f1355a():
    s=S(); s.t(380,52,"四代俎：足的变化",15,INK); s.t(380,80,"断木・横距・曲桡・加跗",10,LG)
    xs=[170,330,490,645]
    for i,x in enumerate(xs):
        s.rc(x-46,168,92,26,BR,1.0)
        if i==0:
            for k in range(4):
                dx=-32+ (k%2)*64 + (-4 if k<2 else 4)
                dy=0 if k<2 else 0
                s.ln(x+dx,194,x+dx,238,LG if k>=2 else INK,1.2 if k<2 else 0.8)
        if i==1:
            s.ln(x-34,194,x-34,240,INK,1.3); s.ln(x+34,194,x+34,240,INK,1.3)
            s.ln(x-34,216,x+34,216,BR,1.2)
        if i==2:
            s.path("M %d,194 Q %d,222 %d,240"%(x-34,x-44,x-26),INK,1.2)
            s.path("M %d,194 Q %d,222 %d,240"%(x+34,x+44,x+26),INK,1.2)
        if i==3:
            s.ln(x-30,194,x-26,232,INK,1.2); s.ln(x+30,194,x+26,232,INK,1.2)
            s.rc(x-42,232,84,10,LG,0.9)
            s.ln(x-42,232,x+42,232,BR,1.1)
        s.t(x,272,["虞：梡","夏：嶡","殷：椇","周：房俎"][i],9,BR)
        s.t(x,292,["四足","横距","曲桡","足下跗"][i],8,LG)
    s.t(380,352,"愈后愈有结构",9,LG)
    s.save("lj1355a-si-zu")

def f1356a():
    s=S(); s.t(380,52,"三代之豆：素・玉・刻",15,INK); s.t(380,80,"无异物之饰，则曰楬",10,LG)
    xs=[200,380,560]
    for i,x in enumerate(xs):
        s.path("M %d,170 Q %d,214 %d,170"%(x-40,x,x+40),INK,1.1)
        s.ln(x,214,x,232,INK,1.0); s.ln(x-16,232,x+16,232,BR,1.1)
        if i==0:
            s.t(x,160,"素",8,LG)
        if i==1:
            for k in range(3): s.dot(x-16+k*16,178,2.4,OCH)
        if i==2:
            for k in range(3): s.ln(x-24+k*16,182,x-16+k*16,194,LG,0.7)
        s.t(x,262,["夏：楬豆","殷：玉豆","周：献豆"][i],9,BR)
    s.t(380,300,"无饰・贵饰・文饰：三级",9,BR)
    s.t(380,352,"文而不缛，是文之正",9,LG)
    s.save("lj1356a-san-dou")

def f1357a():
    s=S(); s.t(380,52,"一块蔽膝，四代四象",15,INK); s.t(380,80,"山取仁，火取明，龙取变化",10,LG)
    xs=[180,330,480,630]
    for i,x in enumerate(xs):
        s.path("M %d,164 L %d,164 L %d,262 L %d,262 Z"%(x-30,x+30,x+22,x-22),BR,1.1)
        if i==0:
            s.t(x,216,"素",10,LG)
        if i==1:
            s.path("M %d,236 L %d,206 L %d,236"%(x-18,x,x+18),OCH,1.2)
            s.ln(x-18,236,x+18,236,INK,0.9)
        if i==2:
            s.path("M %d,236 Q %d,196 %d,222 Q %d,236 %d,236"%(x-14,x, x+6, x+16, x+14),OCH,1.2)
            s.ln(x-14,236,x+14,236,INK,0.9)
        if i==3:
            s.path("M %d,232 Q %d,214 %d,222 Q %d,232 %d,232"%(x-16,x-4,x+6,x+16,x+16),BR,1.2)
            s.ln(x-16,234,x+16,234,INK,0.9)
        s.t(x,286,["虞：纯韦","夏：山","殷：火","周：龙"][i],9,BR)
    s.t(380,352,"象由德取，不由形取",9,LG)
    s.save("lj1357a-si-fu")

def f1358a():
    s=S(); s.t(380,52,"四代所祭：首・心・肝・肺",15,INK); s.t(380,80,"气主盛也：祭不在肉",10,LG)
    s.path("M 300,150 Q 380,130 440,168 Q 470,210 440,250 Q 400,282 340,276 Q 290,262 288,214 Q 292,176 300,150",BR,1.1)
    s.dot(380,168,3.4,OCH); s.t(392,164,"心",9,BR,"start")
    s.dot(330,206,3.0,OCH); s.t(318,202,"肝",9,BR,"end")
    s.dot(420,232,3.0,OCH); s.t(432,236,"肺",9,BR,"start")
    s.dot(296,146,3.6,OCH); s.t(282,142,"首",9,BR,"end")
    s.t(380,312,"首为一身之始，肺为一身之末",9,BR)
    s.t(380,352,"四代各取一处，皆取其气盛",9,LG)
    s.save("lj1358a-ji-wu")

for fn in [f1354a,f1355a,f1356a,f1357a,f1358a]: fn()
print("story165 ok")
