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

def a2373():
    s=S(); head(s,"方法人人知，力气少人有","博学之，审问之，慎思之，明辨之，笃行之")
    steps=["博学","审问","慎思","明辨","笃行"]
    for i,t in enumerate(steps):
        x=40+i*140
        s.rc(x,92,120,54,LG,1.0); s.t(x+60,124,t,8.2,INK)
        if i<4: s.t(x+128,124,"›",10,LG)
    s.t(380,176,"五步一环，缺一环则学问不成",7.8,LG)
    s.ln(70,192,690,192,LINE,1.0,"5,4")
    for i,ch in enumerate(["学","问","思","辨","行"]):
        x=76+i*152
        s.t(x,216,ch+"之弗能",7.2,INK); s.t(x,238,"弗措也",7.6,BR)
    s.t(380,272,"措，置也：不搁置、不罢休",7.4,LG)
    s.t(380,300,"人一能之，己百之；人十能之，己千之",8.2,INK)
    s.t(380,330,"虽愚必明，虽柔必强",9.0,BR)
    s.save("lj2373a-bo-xue")

def a2374():
    s=S(); head(s,"两条路，一个终点","自诚明谓之性，自明诚谓之教")
    s.rc(70,96,220,66,BR,1.3); s.t(180,120,"自诚明",9.0,BR); s.t(180,142,"谓之性：圣人",6.6,LG)
    s.rc(470,96,220,66,LG,1.1); s.t(580,120,"自明诚",9.0,INK); s.t(580,142,"谓之教：贤人",6.6,LG)
    s.p("M290,130 L470,130",LG,1.0,"4,5")
    s.t(380,120,"同一件事",7.0,OCH)
    s.ln(70,186,690,186,LINE,1.0,"5,4")
    s.t(380,210,"诚则明矣，明则诚矣",9.2,BR)
    s.t(380,238,"有诚必有明，有明必能诚",7.6,LG)
    s.t(380,266,"不是两件事，是一件事的两头",7.6,LG)
    s.t(380,298,"优劣虽异，二者皆通有至诚",7.8,INK)
    s.t(380,336,"我是从哪一头进来的",7.8,BR)
    s.save("lj2374a-cheng-ming")

def a2375():
    s=S(); head(s,"尽不是扩张，是各安其位","唯天下至诚，为能尽其性")
    layers=["己之性","人之性","物之性","赞化育","与天地参"]
    w=[200,260,320,380,440]
    for i,(t,ww) in enumerate(zip(layers,w)):
        y=82+i*38; x=380-ww/2
        s.rc(x,y,ww,32,LG if i<4 else BR,1.0 if i<4 else 1.3)
        s.t(380,y+22,t,7.6,INK if i<4 else BR)
    s.t(380,296,"顺理而使之不失其所",8.2,OCH)
    s.t(380,324,"起点只有一个：自己的性",7.4,LG)
    s.t(380,356,"我这一份性，尽了没有",7.8,BR)
    s.save("lj2375a-jin-xing")

def a2376():
    s=S(); head(s,"不能一举尽性，就从一件事上诚起来","其次致曲，曲能有诚")
    seq=["形","着","明","动","变","化"]
    for i,t in enumerate(seq):
        x=46+i*112
        s.rc(x,96,88,50,BR if i==5 else LG,1.3 if i==5 else 1.0)
        s.t(x+44,127,t,10.0,BR if i==5 else INK)
        if i<5: s.t(x+96,127,"›",9,LG)
    s.t(380,176,"人见其功 → 大而显著 → 显而动人 → 人心渐变 → 旧体尽去",7.0,LG)
    s.ln(70,192,690,192,LINE,1.0,"5,4")
    s.t(380,216,"初渐谓之变，变尽旧体而有新体，谓之为化",7.8,INK)
    s.t(380,244,"如鸠化为鹰：成鹰之时，非复鸠也",7.6,LG)
    s.t(380,272,"能形能著者不少，能化者极少",8.2,BR)
    s.t(380,302,"唯天下至诚为能化",8.8,OCH)
    s.t(380,340,"我从哪一件小事诚起",7.8,BR)
    s.save("lj2376a-zhi-qu")

def a2377():
    s=S(); head(s,"不是他能算，是天瞒不住他","至诚之道，可以前知")
    s.rc(70,92,270,56,BR,1.2); s.t(205,116,"祯祥",9.0,BR); s.t(205,136,"本有今异曰祯，本无今有曰祥",6.2,LG)
    s.rc(420,92,270,56,LG,1.0); s.t(555,116,"妖孽",9.0,INK); s.t(555,136,"凶恶之萌兆",6.2,LG)
    s.t(380,172,"见乎蓍龟，动乎四体",7.8,INK)
    s.t(380,196,"四体，龟之四足：春秋冬夏各占一足",7.0,LG)
    s.ln(70,214,690,214,LINE,1.0,"5,4")
    s.t(380,238,"天不欺至诚",8.6,BR)
    s.t(380,264,"祸福将至，善必先知，不善必先知",7.8,INK)
    s.t(380,292,"故至诚如神：像神，不是神",8.2,OCH)
    s.t(380,330,"我是不知，还是不肯看",7.8,BR)
    s.save("lj2377a-qian-zhi")

def a2378():
    s=S(); head(s,"诚不从外来，道也不从外来","诚者自成也，而道自道也")
    s.t(220,112,"诚",13,BR); s.t(220,136,"自成：不假外求",6.6,LG)
    s.t(540,112,"道",13,BR); s.t(540,136,"自道：路自己走",6.6,LG)
    s.ln(70,158,690,158,LINE,1.0,"5,4")
    s.t(380,182,"不诚无物",9.4,BR)
    s.t(380,208,"大人无诚，万物不生；小人无诚，则事不成",7.4,INK)
    s.ln(70,226,690,226,LINE,1.0,"5,4")
    s.t(260,252,"成己，仁也",8.4,INK); s.t(500,252,"成物，知也",8.4,INK)
    s.t(380,278,"非自成己而已也，所以成物也",7.6,LG)
    s.t(380,306,"性之德，合外内之道",7.8,OCH)
    s.t(380,336,"时措之宜：放什么时候都合宜",7.6,LG)
    s.t(380,368,"我成的只是自己吗",7.8,BR)
    s.save("lj2378a-zi-cheng")

for f in (a2373,a2374,a2375,a2376,a2377,a2378): f()
print("story done")
