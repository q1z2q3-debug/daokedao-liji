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

def a2305():
    s=S(); head(s,"礼要周流","使女以礼周流，无不遍也")
    s.t(120,96,"仲尼（燕居）",8.6,BR)
    s.rc(60,110,120,120,LG,1.2); s.t(120,176,"孔子",9,INK)
    for i,t in enumerate(["子张","子贡","言游"]):
        y=96+i*52
        s.rc(250,y,110,40,LG,1.0); s.t(305,y+25,t,8,INK)
        s.arr(240,y+20,252,y+20,LINE,0.9)
    cx,cy=560,180
    for a,t in ((0,"居处"),(90,"闺门"),(180,"朝廷"),(270,"军旅")):
        s.t(cx+int(84*math.cos(math.radians(a))),cy-int(84*math.sin(math.radians(a)))+4,t,7.6,LG)
    s.p("M %d %d A 56 56 0 1 1 %d %d"%(cx-56,cy,cx+55,cy),BR,1.2)
    s.t(cx,cy+4,"以礼周流",8.6,BR)
    s.ln(70,262,690,262,LINE,1.0,"5,4")
    s.t(380,288,"礼不是条款，是要转起来的东西",8.8,INK)
    s.t(380,316,"转到居处、闺门、朝廷、田猎、军旅，处处皆遍",8.0,LG)
    s.t(380,344,"「居」是特许：与尊者言，更端则起",7.8,LG)
    s.t(380,372,"我学的那套东西，能不能转到生活各处",8.0,BR)
    s.save("lj2305a-yan-ju")

def a2306():
    s=S(); head(s,"好品质不合礼，会走成病","敬而不中礼谓之野，恭而不中礼谓之给，勇而不中礼谓之逆")
    for i,(a,b,c) in enumerate((("敬","不合礼","野（粗）"),("恭","不合礼","给（巧）"),("勇","不合礼","逆（乱）"))):
        y=96+i*66
        s.rc(70,y,120,44,LG,1.1); s.t(130,y+28,a,10,INK)
        s.t(212,y+28,"+ 不中礼",7.4,OCH)
        s.arr(268,y+22,320,y+22,OCH,1.0)
        s.rc(328,y,160,44,BR,1.3); s.t(408,y+28,c,9.4,INK)
    s.rc(530,110,180,110,OCH,1.2); s.t(620,140,"给夺慈仁",9,BR)
    s.t(620,166,"巧言足恭似慈仁",7.0,LG); s.t(620,186,"而实鲜仁",7.0,LG)
    s.t(620,206,"夺者：占了真仁之位",6.8,OCH)
    s.ln(70,308,690,308,LINE,1.0,"5,4")
    s.t(380,334,"三子都不缺这三样，缺的是「中」",8.6,BR)
    s.t(380,362,"郑注：特言是者，感子贡也",7.8,LG)
    s.t(380,388,"我最得意的那个优点，不合节时会变成什么",7.8,BR)
    s.save("lj2306a-san-shi")

def a2307():
    s=S(); head(s,"过与不及，同是不中","师也过，商也不及")
    s.ln(60,220,700,220,LG,1.4)
    s.ln(380,170,380,270,BR,2.0); s.t(380,160,"中",9,BR)
    s.t(120,200,"不及",7.8,LG); s.t(640,200,"过",7.8,OCH)
    s.dot(230,220,4,LG); s.t(230,242,"商（子夏）",7.6,INK)
    s.dot(540,220,4,OCH); s.t(540,242,"师（子张）",7.6,INK)
    s.rc(70,282,270,80,LG,1.0); s.t(205,306,"不及：迟钝而不足",7.6,INK); s.t(205,330,"谨守而规模不广",7.0,LG)
    s.rc(400,282,270,80,LG,1.0); s.t(535,306,"过：敏疾而越节",7.6,INK); s.t(535,330,"才高而不知止",7.0,LG)
    s.t(380,376,"子产：能食之，不能教也（惠而不知为政）",8.0,BR)
    s.save("lj2307a-guo-bu-ji")

def a2308():
    s=S(); head(s,"礼是制中的量具","夫礼所以制中也")
    s.rc(300,96,160,44,LG,1.2); s.t(380,124,"礼",10,INK)
    s.arr(380,144,380,176,BR,1.0)
    s.ln(90,200,670,200,LG,1.4)
    s.ln(380,170,380,236,BR,2.2); s.t(380,258,"中",9,BR)
    s.t(96,190,"过",7.4,OCH,anchor='start'); s.t(664,190,"不及",7.4,OCH,anchor='end')
    s.rc(300,276,160,44,BR,1.4); s.t(380,304,"制：裁节",8.6,INK)
    s.ln(70,338,690,338,LINE,1.0,"5,4")
    s.t(380,362,"中不能凭感觉，只能凭器",8.8,BR)
    s.t(380,388,"我的分寸，是凭感觉还是有个准",8.0,LG)
    s.save("lj2308a-zhi-zhong")

def a2309():
    s=S(); head(s,"五礼各有一「存」","领恶而全好者与？——然")
    rows=[("郊社","仁鬼神","存天"),("尝禘","仁昭穆","存祖"),("馈奠","仁死丧","存死"),
          ("射乡","仁乡党","存乡"),("食飨","仁宾客","存宾")]
    for i,(a,b,c) in enumerate(rows):
        x=60+i*136
        s.rc(x,116,120,44,LG,1.0); s.t(x+60,144,a,8.6,INK)
        s.arr(x+60,164,x+60,186,BR,0.8)
        s.rc(x,186,120,44,BR if i<3 else OCH,1.1); s.t(x+60,214,b,7.4,INK)
        s.t(x+60,252,c,7.4,(BR if i<3 else OCH))
    s.t(230,290,"三存死",7.6,BR); s.t(530,290,"二存生",7.6,OCH)
    s.ln(70,306,690,306,LINE,1.0,"5,4")
    s.t(380,332,"郑注：仁，犹存也——礼的第一功用是不让关系散掉",8.0,BR)
    s.t(380,360,"领恶是全好的底线，全好才是领恶的目的",8.0,LG)
    s.t(380,388,"我做的这些礼数，究竟在存住什么关系",7.8,BR)
    s.save("lj2309a-ling-e")

def a2310():
    s=S(); head(s,"十四「得其」","凡言得者，得法于礼也")
    items=["宫室得其度","量鼎得其象","味得其时","乐得其节","车得其式","鬼神得其飨","丧纪得其哀","辨说得其党","官得其体","政事得其施"]
    for i,t in enumerate(items):
        x=60+(i%5)*136; y=96+(i//5)*46
        s.rc(x,y,124,34,LG,0.9); s.t(x+62,y+22,t,6.8,INK)
    s.rc(60,196,672,34,BR,1.3); s.t(396,218,"加於身而错於前：凡众之动得其宜",8.0,INK)
    s.ln(70,250,690,250,LINE,1.0,"5,4")
    s.t(380,276,"礼不是管住人，是让每样东西回到它该有的度",8.6,BR)
    s.t(380,304,"明乎郊社尝禘，治国如指诸掌",8.2,LG)
    s.t(380,332,"下一节立刻反写十七「失其」：得字少，失字多",7.8,LG)
    s.t(380,362,"我经手的东西，有没有回到它该有的样子",8.0,BR)
    s.save("lj2310a-de-qi-du")

def a2311():
    s=S(); head(s,"礼即事之治","治国而无礼，譬犹瞽之无相与")
    s.rc(70,100,290,150,LG,1.1); s.t(215,124,"瞽之无相",8.8,BR)
    s.b.append('<circle cx="140" cy="146" r="9" fill="none" stroke="%s" stroke-width="1.4"/>'%INK)
    s.ln(140,155,140,206,INK,1.6); s.ln(140,170,120,190,INK,1.1); s.ln(140,170,164,186,INK,1.1)
    s.ln(140,206,126,240,INK,1.4); s.ln(140,206,154,240,INK,1.4)
    s.ln(164,186,182,246,BR,1.4)
    s.t(216,166,"相（导者）不在",7.2,BR,anchor='start')
    s.p("M 196 176 C 236 196, 246 216, 226 244",LINE,1.0,dash="4,3")
    s.t(240,240,"伥伥乎其何之",7.0,LG,anchor='start')
    s.rc(400,100,290,150,BR,1.2); s.t(545,124,"终夜求於幽室",8.8,BR)
    s.rc(470,146,150,84,LG,1.0); s.t(545,196,"无烛，何见",7.8,INK)
    s.t(545,228,"暗室里找东西，只能靠摸",7.4,LG)
    s.ln(70,272,690,272,LINE,1.0,"5,4")
    s.t(380,298,"礼者何也？即事之治也",9.6,INK)
    s.t(380,326,"无礼：手足无所错，耳目无所加，进退无所制",8.0,BR)
    s.t(380,354,"失礼先从身体开始，最后无以祖洽于众",8.0,LG)
    s.t(380,382,"我这件事办不成，是不是缺了那套礼",7.8,BR)
    s.save("lj2311a-ji-shi")

for f in (a2305,a2306,a2307,a2308,a2309,a2310,a2311): f()
print("story done")
