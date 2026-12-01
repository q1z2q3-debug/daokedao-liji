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

def f1367a():
    s=S(); s.t(380,52,"出母：情在而服不在",15,INK); s.t(380,80,"被父所出之母，子犹有期；惟为父後者无服",10,LG)
    s.t(170,120,"父在",10,OCH); s.t(170,144,"子未承重",8,LG)
    s.t(590,120,"父没・適子为後",10,OCH); s.t(590,144,"己承烝尝",8,LG)
    s.ln(170,160,170,188,BR,1.4); s.ln(590,160,590,188,BR,1.4)
    s.rc(120,190,100,52,BR,1.0); s.t(170,222,"为期",10,OCH)
    s.rc(540,190,100,52,LG,0.9,dash="5 3"); s.t(590,222,"无服",10,LG)
    s.t(170,300,"母子之情可尽",8,LG); s.t(590,300,"宗庙之祀不可废",8,LG)
    s.t(380,352,"同一母子，服之有无，只在「後」与「不後」",9,BR)
    s.save("lj1367a-chu-mu")

def f1368a():
    s=S(); s.t(380,52,"三杀：一张族谱上的三个方向",15,INK); s.t(380,80,"上杀・下杀・旁杀，三向递减",10,LG)
    s.t(110,206,"己",11,INK); s.dot(110,214,4,OCH)
    for i,(x,y,lab) in enumerate([(200,206,"父"),(270,206,"祖"),(340,206,"曾祖"),(410,206,"高祖")]):
        s.rc(x-30,y-22,60,44,LG,0.8); s.t(x,y,lab,9,INK)
        s.ln(x-30,y-22,x-36,y-22,LG,0.8)
    s.path("M 110,206 C 150,180 180,184 200,184",BR,1.0)
    for i,(x,y,lab) in enumerate([(200,276,"子"),(270,276,"孙"),(340,276,"曾孙"),(410,276,"玄孙")]):
        s.rc(x-30,y-22,60,44,LG,0.8,dash="3 3"); s.t(x,y,lab,9,LG)
    s.path("M 110,214 C 150,240 180,254 200,254",BR,1.0)
    for i,(x,y,lab) in enumerate([(560,170,"昆弟"),(620,226,"从父"),(650,282,"从祖")]):
        s.rc(x-34,y-18,68,36,LG,0.8); s.t(x,y+5,lab,9,LG)
    s.path("M 120,214 C 380,120 520,150 530,168",BR,1.0)
    s.t(680,320,"族以外无服",8,LG)
    s.t(380,352,"愈远愈轻，减到尽头便是「亲毕」",9,BR)
    s.save("lj1368a-san-sha")

def f1369a():
    s=S(); s.t(380,52,"禘：祭其所自出",15,INK); s.t(380,80,"天神无主则不至，故以始祖配之",10,LG)
    s.t(380,132,"所自出（天帝）",10,OCH); s.rc(280,146,200,44,LG,0.9,dash="5 3")
    s.t(380,174,"感神灵而生",8,LG)
    s.ln(380,190,380,224,BR,1.4)
    s.t(406,210,"配",8,BR,"start")
    s.rc(280,224,200,44,BR,1.0); s.t(380,252,"始祖",10,OCH)
    s.ln(380,268,380,286,LG,1.4)
    s.rc(280,286,200,34,LG,0.8,dash="4 3"); s.t(380,308,"四亲庙（高曾祖祢）",9,LG)
    s.t(380,352,"上有一本，下有四亲，合而为五",9,BR)
    s.save("lj1369a-di-ji-chu")

def f1370a():
    s=S(); s.t(380,52,"别子：一条新起的本",15,INK); s.t(380,80,"庶子不得祢先君，故自立一祖",10,LG)
    s.t(380,120,"先君（嫡系）",9,LG); s.rc(290,132,180,40,LG,0.8,dash="5 3")
    s.ln(380,172,380,184,LG,1.0,dash="3 3")
    s.t(380,206,"别子：别於正適，自立为祖",10,OCH)
    s.rc(270,222,220,48,BR,1.2); s.t(380,252,"继别：世世长嫡为大宗",9,BR)
    s.ln(380,270,380,286,LG,1.2)
    s.rc(270,286,220,34,LG,0.8,dash="4 3"); s.t(380,308,"继祢：小宗，五世则迁",9,LG)
    s.t(380,352,"一「别」字，另起一本；此后百世不迁",9,BR)
    s.save("lj1370a-bie-zi")

def f1371a():
    s=S(); s.t(380,52,"斩之资格：二重与一重",15,INK); s.t(380,80,"为长子斩，斩的是统，不是爱",10,LG)
    s.t(200,130,"適適相传",10,OCH); s.t(560,130,"庶子",10,OCH)
    s.rc(140,146,120,44,LG,0.9); s.t(200,174,"祖一重",9,INK)
    s.rc(140,196,120,44,LG,0.9); s.t(200,224,"祢一重",9,INK)
    s.ln(200,240,200,268,BR,1.4)
    s.rc(140,268,120,40,BR,1.2); s.t(200,292,"为长子斩",9,OCH)
    s.rc(500,146,120,44,LG,0.9,dash="4 3"); s.t(560,174,"不继祖祢",9,LG)
    s.ln(560,190,560,268,LG,1.2,dash="3 3")
    s.rc(500,268,120,40,LG,0.9,dash="5 3"); s.t(560,292,"不为长子斩",9,LG)
    s.t(380,352,"承二重者乃斩；无所承，则服无从加",9,BR)
    s.save("lj1371a-shu-zi")

for fn in [f1367a,f1368a,f1369a,f1370a,f1371a]: fn()
print("story168 ok")
