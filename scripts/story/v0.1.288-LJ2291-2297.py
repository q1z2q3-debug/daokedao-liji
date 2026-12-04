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

def a2291():
    s=S(); head(s,"非礼无以","民之所由生，礼为大")
    s.rc(60,320,640,34,BR,1.4); s.t(380,343,"礼：民之所由生（会节）",9,INK)
    for i,(a,b) in enumerate((("非礼无以","节事天地之神"),("非礼无以","辨君臣上下长幼之位"),("非礼无以","别男女父子兄弟昏姻之交"))):
        x=76+i*216
        s.rc(x,110,180,150,LG,1.1)
        s.t(x+90,150,a,7.6,LG); s.t(x+90,178,b[:8],8.6,INK)
        if len(b)>8: s.t(x+90,198,b[8:],8.6,INK)
        s.arr(x+90,262,x+90,316,BR,1.0)
    s.ln(70,366,690,366,LINE,1.0,"5,4")
    s.t(380,388,"我这一生，有没有哪一段是可以不按时的",8.4,BR)
    s.save("lj2291a-san-wu")

def a2292():
    s=S(); head(s,"先有事后有文","有成事，然后治其雕镂文章黼黻")
    s.rc(90,110,220,120,LG,1.1); s.t(200,134,"素坯",8.4,LG)
    s.ln(110,150,290,150,LINE,1.0); s.ln(110,172,290,172,LINE,1.0); s.ln(110,194,290,194,LINE,1.0)
    s.t(200,214,"事未成",7.6,LG)
    s.arr(324,170,396,170,BR,1.2)
    s.t(360,158,"成",8.4,BR)
    s.rc(400,110,270,120,BR,1.3)
    for i in range(3): s.ln(420,140+i*24,650,140+i*24,BR,0.9)
    s.t(535,214,"有纹：尊卑之差",7.8,BR)
    s.p("M 90 258 L 670 258",LINE,1.0,dash="5,4")
    for i,(a,b) in enumerate((("卑宫室","居"),("车不雕几","行"),("器不刻镂","用"),("食不贰味","食"))):
        x=110+i*160
        s.rc(x,274,136,38,LG,1.0); s.t(x+68,290,a,8,INK); s.t(x+68,305,b,6.8,LG)
    s.t(380,338,"君自减，才叫「与民同利」",8.8,BR)
    s.t(380,368,"我先要好看，还是先做成事",8.4,LG)
    s.save("lj2292a-wen-shi")

def a2293():
    s=S(); head(s,"由前与由后","昔之用民者由前，今之用民者由后")
    s.rc(80,96,270,230,BR,1.3); s.t(215,120,"由前：以礼化民",8.8,BR)
    for i,t in enumerate(["尊礼而学之","以其所能教百姓","不废其会节","有成事而后文饰","君自减，与民同利"]):
        s.t(215,152+i*32,t,7.8,INK)
    s.rc(410,96,270,230,OCH,1.3); s.t(545,120,"由后：以欲夺民",8.8,OCH)
    for i,t in enumerate(["好实无厌","淫德不倦","荒怠敖慢","固民是尽","午众以伐有道","求欲不以其道"]):
        s.t(545,150+i*28,t,7.6,OCH)
    s.arr(215,330,300,356,BR,0.9); s.arr(545,330,460,356,OCH,0.9)
    s.rc(300,356,160,30,BR,1.4); s.t(380,377,"民（同一民）",8.4,INK)
    s.save("lj2293a-jin-jun")

def a2294():
    s=S(); head(s,"政者正也","君之所为，百姓之所从也")
    s.rc(90,110,180,84,LG,1.4); s.t(180,142,"君",11,INK); s.t(180,166,"自正",8.4,BR)
    s.arr(276,152,356,152,BR,1.4); s.t(316,140,"从",7.6,BR)
    s.rc(360,110,180,84,LG,1.4); s.t(450,142,"百姓",10,INK); s.t(450,166,"从政",8.4,LG)
    s.rc(90,216,450,52,BR,1.2); s.t(315,238,"君之所为，百姓之所从",8.4,INK); s.t(315,257,"君所不为，百姓何从",8.4,INK)
    s.ln(70,292,690,292,LINE,1.0,"5,4")
    s.t(380,318,"夫妇别　父子亲　君臣严",9,BR)
    s.t(380,344,"三者正，则庶物从之",8.6,INK)
    s.t(380,372,"不是发令，是做给人看",8.4,LG)
    s.save("lj2294a-zheng")

def a2295():
    s=S(); head(s,"四级台阶","爱人为大 → 礼为大 → 敬为大 → 大昏为大")
    hs=[56,92,128,164]
    for i,(a,b) in enumerate((("爱人","政之本"),("礼","治爱人之器"),("敬","治礼之质"),("大昏","敬之至"))):
        x=64+i*160; h=hs[i]; y=300-h
        s.rc(x,y,144,h,LG if i<3 else BR,1.2)
        s.t(x+72,y+24,a,9,(LG if i<3 else INK))
        s.t(x+72,y+46,b,6.8,LG)
    s.arr(208,300,208,246,BR,0.9); s.arr(368,300,368,214,BR,0.9); s.arr(528,300,528,182,BR,0.9)
    s.rc(64,300,624,26,BR,1.4); s.t(376,318,"冕而亲迎：君尊而自卑",8.2,INK)
    s.t(380,352,"兴敬为亲；舍敬是遗亲",8.8,BR)
    s.t(380,380,"我最近的亲近，是不是把敬丢了",8.2,LG)
    s.save("lj2295a-ai-jing")

def a2296():
    s=S(); head(s,"冕而亲迎","合二姓之好，以继先圣之后")
    s.ln(60,296,700,296,LINE,1.4)
    s.rc(120,236,56,60,BR,1.3); s.p("M 108 230 L 188 230 L 188 222 L 108 222 Z",BR,1.4); s.p("M 116 222 L 180 222 L 176 212 L 120 212 Z",BR,1.0)
    s.t(148,210,"冕服",7.4,BR); s.t(148,314,"国君",7.6,LG)
    s.arr(184,266,392,266,BR,1.2); s.t(288,254,"亲往迎",8,BR)
    s.rc(400,206,90,90,LG,1.2); s.t(445,258,"妇",9,INK); s.t(445,314,"二姓之好",7.2,LG)
    for i,t in enumerate(["继先圣之后（周公）","为天地宗庙社稷之主","大昏：万世之嗣"]):
        s.t(560,120+i*26,t,7.4,LG,anchor='start')
    s.t(116,120,"所承者重",8.6,BR,anchor='start')
    s.t(116,142,"故礼不觉其重",7.8,LG,anchor='start')
    s.ln(70,346,690,346,LINE,1.0,"5,4")
    s.t(380,370,"天地不合，万物不生",8.4,LG)
    s.t(380,392,"我嫌麻烦的那件事，承的是什么",8.2,BR)
    s.save("lj2296a-qin-ying")

def a2297():
    s=S(); head(s,"内外两面","内以治宗庙，出以治直言")
    s.rc(70,100,290,150,LG,1.2); s.t(215,122,"内：宗庙之礼",8.8,BR)
    s.t(215,152,"君祼献　夫人亚献",7.4,LG); s.t(215,178,"夫配日　妇配月",7.4,LG)
    s.t(215,212,"足以配天地之神明",8,INK)
    s.rc(400,100,290,150,LG,1.2); s.t(545,122,"出：直言之礼",8.8,BR)
    s.t(545,152,"政教号令，正而不阿",7.4,LG); s.t(545,178,"外内和顺，国家理治",7.4,LG)
    s.t(545,212,"足以立上下之敬",8,INK)
    s.arr(360,175,394,175,BR,1.0); s.arr(394,195,360,195,BR,1.0)
    s.ln(70,272,690,272,LINE,1.0,"5,4")
    s.t(380,296,"物耻足以振之　｜　国耻足以兴之",8.6,BR)
    s.t(380,324,"礼不只是防乱，也是雪耻复国的本钱",8.6,INK)
    s.t(380,354,"我家里那一摊，与我在外面的样子，是不是两回事",8.2,LG)
    s.save("lj2297a-wan-shi")

for f in (a2291,a2292,a2293,a2294,a2295,a2296,a2297): f()
print("story done")
