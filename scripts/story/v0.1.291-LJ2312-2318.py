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

def a2312():
    s=S(); head(s,"大飨有四","两君相见，入门而县兴")
    s.ln(70,240,700,240,LINE,1.2)
    s.rc(90,180,120,60,LG,1.2); s.t(150,206,"两君",8.6,INK); s.t(150,224,"入门",7.0,LG)
    for i,(a,b) in enumerate((("县兴","金奏作"),("升堂","乐阕"),("下管","象、武"),("陈俎","备百官"))):
        x=250+i*112
        s.rc(x,150,96,90,LG if i<2 else BR,1.1)
        s.t(x+48,182,a,8.4,INK); s.t(x+48,204,b,6.6,LG)
        s.arr(x-4,196,x-12,196,LINE,0.8)
    s.t(380,272,"四节跑完，君子知仁焉",8.8,BR)
    s.ln(70,290,690,290,LINE,1.0,"5,4")
    s.t(380,316,"虽在畎亩之中，事之，圣人已",9.2,INK)
    s.t(380,344,"礼是资格的来源，不是资格的结果",8.2,LG)
    s.t(380,372,"我这一套流程跑完，人心里长出的是什么",7.8,BR)
    s.save("lj2312a-da-xiang")

def a2313():
    s=S(); head(s,"无物而不在礼","行中规，还中矩，和鸾中《采齐》")
    s.b.append('<circle cx="170" cy="150" r="46" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="4,3"/>'%LG)
    s.b.append('<rect x="146" y="126" width="48" height="48" fill="none" stroke="%s" stroke-width="1.2"/>'%LG)
    s.t(170,220,"行中规　还中矩",7.8,BR)
    s.rc(300,110,150,80,LG,1.1); s.t(375,140,"车：和鸾",8.2,INK); s.t(375,162,"中《采齐》",7.6,LG)
    s.rc(490,110,150,80,LG,1.1); s.t(565,140,"客出奏《雍》",8.0,INK); s.t(565,162,"彻奏《振羽》",7.6,LG)
    s.ln(70,244,690,244,LINE,1.0,"5,4")
    for i,(a,b) in enumerate((("走","规"),("转","矩"),("车声","采齐"),("送客","雍"),("撤馔","振羽"))):
        x=80+i*128
        s.rc(x,258,110,40,LG,0.9); s.t(x+55,276,a,7.8,INK); s.t(x+55,292,b,6.6,BR)
    s.t(380,326,"礼不是场合里的规定动作，是每个动作本身就是节",8.0,BR)
    s.t(380,354,"礼学到这一层，不是知识，是节奏感",8.2,LG)
    s.t(380,382,"我走进一个场合，别人看得出我有节吗",7.8,BR)
    s.save("lj2313a-wu-wu")

def a2314():
    s=S(); head(s,"礼乐不说一句话","示情、示德、示事")
    for i,(a,b,c) in enumerate((("入门而金作","示情","金性内明，象人情"),("升歌《清庙》","示德","颂文王之德"),("下而管《象》","示事","武王之大事"))):
        y=96+i*58
        s.rc(70,y,180,42,LG,1.0); s.t(160,y+26,a,7.8,INK)
        s.arr(254,y+21,300,y+21,BR,0.9)
        s.rc(304,y,120,42,BR if i<2 else OCH,1.2); s.t(364,y+26,b,8.6,INK)
        s.t(440,y+26,c,7.0,LG,anchor='start')
    s.ln(70,282,690,282,LINE,1.0,"5,4")
    s.t(380,308,"不必亲相与言也，以礼乐相示而已",9.2,INK)
    s.t(380,336,"言是告知，示是让人自己看见",8.2,BR)
    s.t(380,364,"我不说，对方能不能从我做的这些里看懂",7.8,LG)
    s.save("lj2314a-shi-qing")

def a2315():
    s=S(); head(s,"礼的三个支点","礼者理也，乐者节也")
    s.t(150,104,"理：为什么这样",7.8,BR); s.t(380,104,"节：到什么分寸",7.8,BR); s.t(610,104,"德：谁在做",7.8,BR)
    for i,x in enumerate((110,340,570)):
        s.rc(x,114,140,50,LG,1.2)
    s.t(180,144,"条理",8.4,INK); s.t(410,144,"节奏",8.4,INK); s.t(640,144,"根本",8.4,INK)
    s.ln(70,186,690,186,LINE,1.0,"5,4")
    for i,(a,b) in enumerate((("不能《诗》","缪：不知其意"),("不能乐","素：质而无文"),("薄於德","虚：形式空存"))):
        x=64+i*216
        s.rc(x,200,190,56,BR,1.2)
        s.t(x+95,222,a,8.2,INK); s.t(x+95,242,b,7.2,BR)
    s.t(380,282,"由技术而文采而根本，一层比一层深",8.2,LG)
    s.t(380,310,"缪可改，素可饰，虚则无药",8.8,INK)
    s.t(380,338,"不是形式太多，是德太薄",8.4,BR)
    s.t(380,366,"我做的这套，是缪、是素，还是虚",7.8,LG)
    s.save("lj2315a-li-san-bing")

def a2316():
    s=S(); head(s,"礼的最后一环是人","制度在礼，文为在礼，行之在人")
    s.rc(80,110,150,54,LG,1.2); s.t(155,142,"制度",8.8,INK)
    s.rc(305,110,150,54,LG,1.2); s.t(380,142,"文为",8.8,INK)
    s.rc(530,110,150,54,BR,1.4); s.t(605,142,"人",10,BR)
    s.ln(120,164,120,196,LINE,0.9,"3,3"); s.ln(380,164,380,196,LINE,0.9,"3,3")
    s.rc(200,196,360,36,BR,1.2); s.t(380,219,"皆在礼：礼书备矣",8.2,INK)
    s.arr(430,236,600,168,BR,1.0)
    s.t(540,250,"最后一环",7.6,BR)
    s.ln(70,272,690,272,LINE,1.0,"5,4")
    s.t(380,298,"夔达於乐而不达於礼——谓之偏，不谓之穷",8.4,INK)
    s.t(380,326,"偏是有所不备，穷是一无所有",8.6,BR)
    s.t(380,354,"我这一门，是偏，还是穷",8.2,LG)
    s.save("lj2316a-xing-zhi")

def a2317():
    s=S(); head(s,"言而履之，礼也","行而乐之，乐也")
    s.rc(70,110,270,70,LG,1.0,dash="4,3"); s.t(205,136,"几筵　升降　酌献酬酢",7.2,LG); s.t(205,158,"这些不是礼",7.4,OCH)
    s.rc(70,196,270,70,BR,1.4); s.t(205,224,"说出来，做得到",8.8,INK); s.t(205,246,"这才是礼",7.6,BR)
    s.rc(420,110,270,70,LG,1.0,dash="4,3"); s.t(555,136,"缀兆　羽籥　钟鼓",7.2,LG); s.t(555,158,"这些不是乐",7.4,OCH)
    s.rc(420,196,270,70,BR,1.4); s.t(555,224,"做起来，人安乐",8.8,INK); s.t(555,246,"这才是乐",7.6,BR)
    s.ln(70,290,690,290,LINE,1.0,"5,4")
    s.t(380,316,"礼之所兴，众之所治也；礼之所废，众之所乱也",8.2,INK)
    s.t(380,344,"礼的门槛不在场面，在履",8.6,BR)
    s.t(380,372,"我说过的那件事，履了没有",8.2,LG)
    s.save("lj2317a-lu-zhi")

def a2318():
    s=S(); head(s,"连随手盖的屋子也有宾主之位","目巧之室，则有奥阼")
    s.rc(120,120,200,150,LG,1.5)
    s.line if False else None
    s.ln(120,150,320,150,LINE,0.9,"3,3"); s.ln(230,120,230,270,LINE,0.9,"3,3")
    s.t(200,142,"奥（西南隅：尊者）",7.0,BR)
    s.t(140,176,"阼（东阶：主人）",7.0,BR,anchor='start')
    s.rc(360,110,320,60,LG,1.0); s.t(520,134,"席有上下　车有左右",8.0,INK)
    s.rc(360,182,320,60,LG,1.0); s.t(520,206,"行有随　立有序",8.0,INK)
    s.t(520,258,"古之义也",7.6,BR)
    s.ln(70,286,690,286,LINE,1.0,"5,4")
    s.t(380,312,"五者无礼则五处皆乱",8.6,BR)
    s.t(380,340,"辨贵贱、长幼、远近、男女、外内，莫敢相逾越",7.8,INK)
    s.t(380,368,"我这间屋子、这张桌子，位子有没有排对",7.8,LG)
    s.save("lj2318a-ao-zuo")

for f in (a2312,a2313,a2314,a2315,a2316,a2317,a2318): f()
print("story done")
