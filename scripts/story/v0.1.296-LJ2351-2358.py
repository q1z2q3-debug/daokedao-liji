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

def a2351():
    s=S(); head(s,"循着性走成一条路","天命之谓性，率性之谓道，修道之谓教")
    for i,(a,b) in enumerate((("天","命"),("性","禀"),("道","行"),("教","修"))):
        x=80+i*160
        s.rc(x,96,130,54,BR if i in (1,2) else LG,1.1); s.t(x+65,120,a,9.0,INK); s.t(x+65,140,b,6.8,LG)
        if i<3: s.arr(x+134,123,x+156,123,BR,0.9)
    s.t(380,180,"天本无体，人感自然而生",7.6,LG)
    s.ln(70,198,690,198,LINE,1.0,"5,4")
    s.t(380,224,"木神则仁，金神则义",8.4,INK)
    s.t(380,250,"火神则礼，水神则信，土神则知",8.4,INK)
    s.t(380,278,"性之与情，犹波之与水：静时是水，动则是波",7.6,BR)
    s.t(380,306,"天给、人走、君修；缺一段则道不成路",7.8,LG)
    s.t(380,340,"我这条道，是循性还是逆性",8.0,BR)
    s.save("lj2351a-xing-dao-jiao")

def a2352():
    s=S(); head(s,"没人看见的地方，恰恰最显眼","道也者，不可须臾离也")
    s.ln(80,190,690,190,INK,1.4)
    s.p("M80,190 C260,120 500,120 690,190",BR,1.2)
    s.arr(690,190,672,182,BR,0.9)
    s.t(380,132,"道：脚下这条路",8.2,BR)
    s.rc(150,208,180,50,LG,0.9); s.t(240,228,"戒慎乎不睹",7.2,INK); s.t(240,246,"恐惧乎不闻",7.2,INK)
    s.rc(360,208,150,50,BR,1.3); s.t(435,232,"慎其独",8.2,BR)
    s.rc(540,208,150,50,LG,0.9); s.t(615,228,"莫见乎隐",7.2,INK); s.t(615,246,"莫显乎微",7.2,INK)
    s.t(380,286,"未发谓之中，发而中节谓之和",8.4,INK)
    s.t(380,314,"中也者天下之大本，和也者天下之达道",7.8,LG)
    s.t(380,342,"致中和，天地位焉，万物育焉",8.2,BR)
    s.t(380,372,"没人看见的时候，我在做什么",7.8,BR)
    s.save("lj2352a-shen-du")

def a2353():
    s=S(); head(s,"聪明人最容易把道走斜","知者过之，愚者不及也")
    s.ln(110,200,650,200,INK,1.3); s.ln(380,120,380,260,LINE,0.9,"3,3")
    s.rc(340,186,80,28,BR,1.2); s.t(380,205,"中",8.6,BR)
    s.t(200,150,"过",9.0,OCH); s.t(560,150,"不及",9.0,OCH)
    s.t(200,172,"知者·贤者",6.8,LG); s.t(560,172,"愚者·不肖",6.8,LG)
    s.ln(70,278,690,278,LINE,1.0,"5,4")
    s.t(380,302,"人莫不饮食也，鲜能知味也",8.6,BR)
    s.t(380,330,"天天在吃，却不知味；天天在行，却不知中",7.8,LG)
    s.t(380,362,"我是过之，还是不及",8.0,BR)
    s.save("lj2353a-guo-bu-ji")

def a2354():
    s=S(); head(s,"把两头都量过，才知道中在哪","执其两端，用其中于民")
    s.rc(90,96,560,90,LG,1.0)
    s.ln(120,141,620,141,INK,1.2)
    s.dot(140,141,4,OCH); s.dot(600,141,4,OCH); s.dot(370,141,5,BR)
    s.t(140,124,"过",7.4,OCH); s.t(600,124,"不及",7.4,OCH); s.t(370,164,"中",8.6,BR)
    s.t(370,176,"执两端而取中",6.8,LG)
    s.ln(70,206,690,206,LINE,1.0,"5,4")
    s.t(380,232,"好问，好察迩言",8.4,INK)
    s.t(380,260,"隐恶而扬善",8.4,INK)
    s.t(380,288,"大智的入口是肯问，且肯听近处的话",7.8,LG)
    s.t(380,316,"其斯以为舜乎：舜之言充，道德充满",7.6,BR)
    s.t(380,350,"我握住了两端，还是只握住自己那一端",7.8,BR)
    s.save("lj2354a-zhi-liang-duan")

def a2355():
    s=S(); head(s,"夸口只需一刻，守中要满一个月","人皆曰予知")
    s.rc(80,96,240,60,LG,1.0); s.t(200,120,"人皆曰予知",8.2,INK); s.t(200,140,"自谓有知",6.8,LG)
    s.p("M330,126 L400,126",BR,1.0); s.arr(400,126,412,126,BR,1.0)
    s.rc(416,96,120,60,BR,1.4); s.t(476,124,"罟擭",7.6,INK); s.t(476,142,"陷阱",7.0,BR)
    s.t(600,120,"不知辟",8.0,OCH); s.t(600,142,"为欲所驱",6.6,LG)
    s.ln(70,180,690,180,LINE,1.0,"5,4")
    s.rc(80,200,240,60,LG,1.0); s.t(200,224,"择乎中庸",8.2,INK); s.t(200,244,"自以为择",6.8,LG)
    s.rc(416,200,160,60,BR,1.4); s.t(496,228,"期月之守",8.4,BR); s.t(496,248,"满一月",6.8,LG)
    s.t(380,296,"知易，守难：一个月是检验的最低刻度",8.2,BR)
    s.t(380,324,"聪明人最常跌的地方，不是不懂，是守不住",7.8,LG)
    s.t(380,358,"我上一次守满一个月是什么时候",7.8,BR)
    s.save("lj2355a-qi-yue")

def a2356():
    s=S(); head(s,"一次握住一善，然后不撒手","回之为人也，择乎中庸")
    s.rc(80,96,220,70,BR,1.3); s.t(190,124,"得一善",8.6,INK); s.t(190,146,"一善，不是全道",6.6,LG)
    s.arr(308,131,352,131,BR,1.0)
    s.rc(356,96,220,70,LG,1.1); s.t(466,124,"拳拳服膺",8.6,INK); s.t(466,146,"捧在胸口",6.6,LG)
    s.t(610,124,"弗失",8.4,OCH); s.t(610,146,"不撒手",6.4,LG)
    s.ln(70,190,690,190,LINE,1.0,"5,4")
    for i,(a,) in enumerate((("均天下",),("辞爵禄",),("蹈白刃",))):
        x=90+i*170
        s.rc(x,208,150,44,LG,0.9); s.t(x+75,234,a,7.6,INK)
    s.rc(600,208,110,44,BR,1.4); s.t(655,234,"中庸",7.8,BR)
    s.t(380,282,"前三件要勇气，后一件要恒常",8.2,LG)
    s.t(380,310,"恒常比勇气难：难在天天不走偏",8.6,BR)
    s.t(380,348,"我这一善，握住了没有",8.0,BR)
    s.save("lj2356a-fu-ying")

def a2357():
    s=S(); head(s,"强在和而不流，不在硬","子路问强")
    s.rc(70,96,180,70,LG,1.0); s.t(160,120,"南方之强",8.0,INK); s.t(160,140,"宽柔以教",6.8,LG); s.t(160,156,"太软",6.4,OCH)
    s.rc(290,96,180,70,LG,1.0); s.t(380,120,"北方之强",8.0,INK); s.t(380,140,"衽金革",6.8,LG); s.t(380,156,"太硬",6.4,OCH)
    s.rc(510,96,180,70,BR,1.4); s.t(600,120,"君子之强",8.2,BR); s.t(600,140,"和而不流",6.8,LG); s.t(600,156,"有守",6.4,BR)
    s.ln(70,186,690,186,LINE,1.0,"5,4")
    for i,t in enumerate(("和而不流","中立不倚","有道不变塞","无道至死不变")):
        x=60+i*160
        s.t(x+70,214,t,7.0,INK)
        s.t(x+70,240,"强哉矫",9.0,BR)
    s.t(380,282,"一句一顿，如四记鼓",7.6,LG)
    s.t(380,310,"真正的强不是硬，是和而不同流",8.6,BR)
    s.t(380,348,"我的强，是硬，是软，还是有守",7.8,BR)
    s.save("lj2357a-qiang-zai-jiao")

def a2358():
    s=S(); head(s,"大到载不住，小到破不开","君子之道，费而隐")
    s.p("M80,150 L680,150",INK,1.4)
    s.t(380,132,"费：语大，天下莫能载",8.0,BR)
    s.p("M380,168 L380,230",BR,1.2); s.arr(380,230,380,238,BR,1.0)
    s.t(380,256,"隐：语小，天下莫能破",8.0,BR)
    s.ln(70,272,690,272,LINE,1.0,"5,4")
    s.t(380,296,"鸢飞戾天，鱼跃于渊：上下昭著",8.2,INK)
    s.t(380,324,"造端乎夫妇，及其至也，察乎天地",8.6,BR)
    s.t(380,352,"如此广大的道，起点在夫妻日常",7.8,LG)
    s.t(380,380,"我肯从夫妻日常这一点做起吗",7.8,BR)
    s.save("lj2358a-fei-er-yin")

for f in (a2351,a2352,a2353,a2354,a2355,a2356,a2357,a2358): f()
print("story done")
