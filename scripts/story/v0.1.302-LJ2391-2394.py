# -*- coding: utf-8 -*-
import os, sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG, LINE
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
class S:
    def __init__(self):
        self.b=['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>'%(P,BR)]
    def ln(self,x1,y1,x2,y2,c=INK,w=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,x2,y2,c,w,d))
    def rc(self,x,y,w,h,c=INK,sw=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(x,y,w,h,c,sw,d))
    def p(self,d,c=BR,w=1.2,dash=None):
        dd=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(d,c,w,dd))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def dot(self,x,y,r=3,c=BR):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(x,y,r,c))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s,t1,t2): s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2391():
    s=S(); head(s,"人和人真正拉开的地方，是没人看见的那一段","潜虽伏矣，亦孔之昭")
    s.ln(60,120,700,120,INK,1.4)
    s.p("M120,120 q40,64 90,0",BR,1.2); s.dot(165,146,2.6,BR)
    s.p("M260,120 q40,66 90,0",BR,1.2); s.dot(305,148,2.6,BR)
    s.p("M400,120 q40,62 90,0",BR,1.2); s.dot(445,144,2.6,BR)
    s.t(380,196,"鱼伏在水底，也看得分明",7.6,LG)
    s.ln(70,214,690,214,LINE,1.0,"5,4")
    s.t(380,238,"内省不疚，无恶于志",8.6,BR)
    s.t(380,264,"疚，病也：问自己身上那块病，去了没有",7.4,LG)
    s.t(380,292,"君子所不可及者，其唯人之所不见乎",8.2,INK)
    s.t(380,320,"不在人前，在人后",7.6,LG)
    s.t(380,354,"没人看见时，我在做什么",7.8,BR)
    s.save("lj2391a-qian-sui-fu")

def a2392():
    s=S(); head(s,"在那个没人去的角落，也不亏心","相在尔室，尚不愧于屋漏")
    s.rc(170,80,420,146,LG,1.2)
    s.t(380,104,"室",7.6,LG)
    s.ln(170,226,470,226,LG,1.0)
    s.t(320,244,"户：光从此入",6.2,OCH)
    s.dot(500,112,2.8,BR)
    s.t(500,132,"屋漏",8.4,BR)
    s.t(500,150,"室西北隅，无人处",6.0,LG)
    s.t(380,266,"屋漏非有人也，况有人乎",8.8,BR)
    s.ln(70,286,690,286,LINE,1.0,"5,4")
    s.t(380,310,"不动而敬，不言而信",8.6,INK)
    s.t(380,336,"威信不是做出来的，是攒出来的",7.4,LG)
    s.t(380,364,"我的屋漏在哪",7.8,BR)
    s.save("lj2392a-wu-lou")

def a2393():
    s=S(); head(s,"威严到极处，是没有声音的","不赏而民劝，不怒而民威")
    for i,(a,b) in enumerate((("不赏","而民劝"),("不怒","而民威于鈇钺"),("不大声以色","天归之"))):
        x=40+i*240
        s.rc(x,90,220,50,LG if i<2 else BR,1.0 if i<2 else 1.3)
        s.t(x+110,120,a+"  "+b,7.2,BR if i==2 else INK)
    s.ln(70,162,690,162,LINE,1.0,"5,4")
    s.t(380,188,"奏假无言，时靡有争",8.2,INK)
    s.t(380,214,"满堂肃敬，没人说话",7.4,LG)
    s.t(380,244,"不显惟德，百辟其刑之",8.0,INK)
    s.t(380,270,"不显是反语：不显即甚显",7.2,LG)
    s.t(380,300,"笃恭而天下平",9.6,BR)
    s.t(380,328,"五个字，抵得一部政书",7.4,LG)
    s.t(380,362,"我靠给，还是靠吓",7.8,BR)
    s.save("lj2393a-bu-shang")

def a2394():
    s=S(); head(s,"越轻越深，越无声越有力","声色之于以化民，末也")
    s.t(380,100,"声色",9.4,LG); s.t(380,120,"重：末也",6.8,LG)
    s.p("M380,132 L380,158",LG,1.0); s.t(380,152,"",1)
    s.t(380,178,"德",9.4,OCH); s.t(380,198,"輶如毛：轻得可举",6.8,OCH)
    s.p("M380,210 L380,236",LG,1.0)
    s.t(380,258,"毛犹有伦",7.8,INK); s.t(380,276,"轻到有得比，还不够",6.6,LG)
    s.p("M380,288 L380,310",BR,1.4)
    s.t(380,332,"上天之载，无声无臭",9.6,BR)
    s.t(380,358,"至矣：无可比拟",7.6,BR)
    s.save("lj2394a-sheng-se")

for f in (a2391,a2392,a2393,a2394): f()
print("story done")
