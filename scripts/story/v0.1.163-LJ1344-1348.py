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

def f1344a():
    s=S(); s.t(380,52,"灌尊三器，勺亦三形",15,INK); s.t(380,80,"夷读为彝：器有名，名有法",10,LG)
    xs=[200,380,560]; labs=["夏：鸡彝","殷：斝","周：黄目"]
    for i,x in enumerate(xs):
        s.rc(x-40,140,80,70,BR,1.1)
        s.rc(x-40,140,80,12,LG,0.8)
        if i==0:
            s.path("M %d,180 L %d,168 L %d,180 L %d,192 Z"%(x-14,x,x+14,x),LG,0.9)
            s.dot(x+10,172,2,OCH)
        if i==1:
            for k in range(3): s.ln(x-16+k*8,200,x-16+k*8,164,LG,0.9)
        if i==2:
            s.dot(x-8,190,3.4,OCH); s.dot(x+10,190,3.4,OCH)
        s.t(x,232,labs[i],9,BR)
    s.t(380,258,"勺：龙・疏・蒲",9,LG)
    for i,x in enumerate([240,380,520]):
        s.path("M %d,278 Q %d,300 %d,278"%(x-24,x,x+24),INK,1.1)
        s.ln(x-24,278,x-38,270,INK,1.0)
        s.t(x,318,["龙头","通刻","蒲头"][i],8,LG)
    s.t(380,352,"刻什么象，就用什么义",9,LG)
    s.save("lj1344a-guan-zun")

def f1345a():
    s=S(); s.t(380,52,"土鼓・块桴・苇籥",15,INK); s.t(380,80,"三物皆取于土与草",10,LG)
    s.rc(130,160,90,80,BR,1.1); s.ln(130,190,220,190,BR,0.9)
    s.t(175,262,"筑土为鼓",9,BR)
    s.ln(300,170,300,250,INK,3.0); s.rc(288,164,24,30,OCH,1.0)
    s.t(300,262,"块桴",9,BR)
    s.rc(420,168,26,72,LG,1.2)
    for k in range(3): s.dot(433,190+k*22,3.0,OCH)
    s.t(433,262,"苇籥（三孔）",9,BR)
    s.t(560,200,"伊耆氏",10,BR); s.t(560,224,"之乐",10,BR)
    s.t(380,300,"同取于土，同成于手",9,LG)
    s.t(380,352,"最贱之材，最古之乐",9,LG)
    s.save("lj1345a-tu-gu")

def f1346a():
    s=S(); s.t(380,52,"七器：三节，一玉，四琴瑟",15,INK); s.t(380,80,"节定起止，声定高下",10,LG)
    top=[("拊搏",150),("玉磬",300),("揩击",450)]
    for lab,x in top:
        s.rc(x-48,150,96,54,BR,1.0); s.t(x,182,lab,10,INK); s.t(x,226,"节",8,OCH)
    bot=[("大琴",210),("大瑟",330),("中琴",450),("小瑟",570)]
    for lab,x in bot:
        s.rc(x-42,250,84,48,LG,1.0); s.t(x,280,lab,9,INK); s.t(x,318,"声",8,LG)
    s.t(380,352,"一乐之成，半在声，半在节",9,LG)
    s.save("lj1346a-fu-bo")

def f1347a():
    s=S(); s.t(380,52,"二世室：一记其文，一记其武",15,INK); s.t(380,80,"世室者，不毁之名",10,LG)
    for i,(x,lab,sub) in enumerate([(250,"文世室","鲁公伯禽"),(510,"武世室","武公敖")]):
        s.rc(x-80,150,160,110,BR,1.4)
        s.t(x,190,lab,12,INK); s.t(x,218,sub,9,LG)
        s.t(x,244,"不毁",9,OCH)
    s.t(380,290,"象周之文王、武王二祧",9,LG)
    s.t(380,352,"国之所本，留两座不拆",9,LG)
    s.save("lj1347a-shi-shi")

def f1348a():
    s=S(); s.t(380,52,"四代之学，四名四职",15,INK); s.t(380,80,"名不是标签，是职能",10,LG)
    rows=[("虞","米廪（庠）","考礼详事"),("夏","序","次序王事"),("殷","瞽宗","祭乐祖"),("周","泮宫","班政教")]
    for i,(a,b,c) in enumerate(rows):
        y=140+i*44
        s.t(150,y+6,a,10,OCH,"end")
        s.rc(170,y-12,150,32,LG,0.9); s.t(245,y+6,b,9,INK)
        s.ln(330,y+4,370,y+4,LG,0.9)
        s.t(384,y+6,c,9,BR,"start")
    s.t(380,352,"一国之内，四学并立",9,LG)
    s.save("lj1348a-si-xue")

for fn in [f1344a,f1345a,f1346a,f1347a,f1348a]: fn()
print("story163 ok")
