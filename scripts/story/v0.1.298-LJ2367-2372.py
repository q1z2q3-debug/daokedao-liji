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
    def arr(self,x1,y1,x2,y2,c=BR,w=1.0):
        self.ln(x1,y1,x2,y2,c,w); ang=math.atan2(y2-y1,x2-x1)
        for k in (0.42,-0.42): self.ln(x2,y2,x2-9*math.cos(ang-k),y2-9*math.sin(ang-k),c,w)
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s,t1,t2): s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2367():
    s=S(); head(s,"不说即是，只说近乎","好学近乎知，力行近乎仁，知耻近乎勇")
    for i,(a,b) in enumerate((("好学","近乎知"),("力行","近乎仁"),("知耻","近乎勇"))):
        x=70+i*210
        s.rc(x,96,180,64,LG if i<2 else BR,1.1 if i<2 else 1.3)
        s.t(x+90,122,a,8.6,INK); s.t(x+90,146,b,7.2,BR)
    s.t(300,186,"→",11,LG); s.t(380,190,"身 → 人 → 天下国家",8.4,BR)
    s.ln(70,206,690,206,LINE,1.0,"5,4")
    s.t(380,232,"学不是智，行不是仁，耻不是勇",8.2,LG)
    s.t(380,258,"但都是通向它们的最近的路",8.6,BR)
    s.t(380,286,"此三句正对学知、利行、困知",7.6,INK)
    s.t(380,314,"生而知之者，不必再说",7.4,LG)
    s.t(380,348,"我缺的是学、是行，还是耻",8.0,BR)
    s.save("lj2367a-san-jin")

def a2368():
    s=S(); head(s,"治国的地图，是一个人往外推的同心圆","凡为天下国家有九经")
    labels=["身","贤","亲","大臣","群臣","民","工","远人","诸侯"]
    for i,t in enumerate(labels):
        x=26+i*80
        s.rc(x,96,70,70,BR if i==0 else LG,1.2 if i==0 else 1.0)
        s.t(x+35,136,t,7.4,INK if i==0 else LG)
    s.t(380,192,"修身·尊贤·亲亲·敬大臣·体群臣·子庶民·来百工·柔远人·怀诸侯",7.2,LG)
    s.ln(70,208,690,208,LINE,1.0,"5,4")
    s.t(380,232,"道立　不惑　不怨　不眩　报礼重　劝　足　归　畏",7.8,BR)
    s.t(380,258,"九个字，九种政治成效",7.6,LG)
    s.t(380,288,"一条不许跳过：跳一层，上面就空",8.4,BR)
    s.t(380,316,"体者，接纳而与之同体",7.6,INK)
    s.t(380,350,"我这九条，断在哪一条",7.8,BR)
    s.save("lj2368a-jiu-jing")

def a2369():
    s=S(); head(s,"给得厚，取得薄","九经之法：厚往而薄来")
    s.rc(70,96,270,60,LG,1.0); s.t(205,120,"厚往",8.6,BR); s.t(205,142,"诸侯还国，报之以厚重",6.6,LG)
    s.rc(420,96,270,60,LG,1.0); s.t(555,120,"薄来",8.6,BR); s.t(555,142,"诸侯来贡，使之轻薄",6.6,LG)
    s.t(380,180,"厚往而薄来，所以怀诸侯",9.0,OCH)
    s.ln(70,238,690,238,LINE,1.0,"5,4")
    s.t(380,262,"修身：齐明盛服，非礼不动",8.0,INK)
    s.t(380,288,"劝贤：去谗远色，贱货而贵德",7.8,INK)
    s.t(380,314,"劝亲亲：尊位重禄，同其好恶",7.6,LG)
    s.t(380,340,"劝百姓：时使薄敛；劝百工：饩廪称事",7.4,LG)
    s.t(380,368,"我这九条，哪一条只是口号",7.6,BR)
    s.save("lj2369a-jiu-jing-zhi-fa")

def a2370():
    s=S(); head(s,"九条路，只有一个走法","凡事豫则立，不豫则废")
    s.rc(300,92,160,52,BR,1.4); s.t(380,116,"一",13,BR); s.t(380,134,"豫也",7.4,LG)
    s.ln(70,166,690,166,LINE,1.0,"5,4")
    for i,t in enumerate(("言前定则不跲","事前定则不困","行前定则不疚","道前定则不穷")):
        y=190+i*42
        s.t(150,y,t,8.0,INK,anchor='start')
        s.ln(400,y-4,560,y-4,LG,1.0,dash="3,4")
    s.t(620,190,"一句话",6.8,OCH); s.t(620,232,"一件事",6.8,OCH)
    s.t(620,274,"一条行",6.8,OCH); s.t(620,316,"一条道",6.8,BR)
    s.t(380,352,"从一句话到一条路，一层比一层大",7.8,BR)
    s.t(380,378,"这件事，我豫了没有",7.6,BR)
    s.save("lj2370a-yu-ze-li")

def a2371():
    s=S(); head(s,"一切往上追，追到明善","在下位不获乎上")
    chain=["明善","诚身","顺亲","信友","获上","治民"]
    for i,t in enumerate(chain):
        x=44+i*116
        s.rc(x,110,100,52,BR if i==0 else (LG if i<5 else BR),1.3 if i==0 else 1.0)
        s.t(x+50,142,t,7.8,INK if i==0 else LG)
        if i<5: s.arr(x+104,136,x+112,136,BR,0.7)
    s.t(380,190,"← 空心箭头：由果推因，一路折回自身",7.2,LG)
    s.ln(70,206,690,206,LINE,1.0,"5,4")
    s.t(380,230,"看起来最远的事，根子在最内的一念",8.6,BR)
    s.t(380,258,"反诸身不诚，则不顺乎亲",7.8,INK)
    s.t(380,284,"不明乎善，则不诚乎身",7.8,INK)
    s.t(380,312,"不问外面为什么不成，只问里面哪一环断了",7.4,LG)
    s.t(380,348,"这一环断了，断在哪一层",7.8,BR)
    s.save("lj2371a-bu-huo")

def a2372():
    s=S(); head(s,"多一个之字，就从天落到人","诚者，天之道也；诚之者，人之道也")
    s.rc(80,96,240,72,BR,1.3); s.t(200,124,"诚",11,BR); s.t(200,148,"天之道：本然",6.8,LG)
    s.rc(440,96,240,72,LG,1.1); s.t(560,124,"诚之",11,INK); s.t(560,148,"人之道：功夫",6.8,LG)
    s.t(380,190,"一个名词，一个动词",8.2,OCH)
    s.ln(70,208,690,208,LINE,1.0,"5,4")
    s.t(380,232,"圣人不勉而中，不思而得，从容中道",7.8,INK)
    s.t(380,258,"贤人择善而固执之：抓住不放",7.8,INK)
    s.t(380,286,"圣人不必择，贤人必须择",8.4,BR)
    s.t(380,314,"圣人不必执，贤人必须执",8.4,BR)
    s.t(380,348,"我是诚，还是诚之",7.8,BR)
    s.save("lj2372a-cheng-zhi")

for f in (a2367,a2368,a2369,a2370,a2371,a2372): f()
print("story done")
