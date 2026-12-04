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
    def ci(self,cx,cy,r,c=LG,sw=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(cx,cy,r,c,sw,d))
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

def a2319():
    s=S(); head(s,"民之父母的标准","必达於礼乐之原")
    s.rc(70,96,150,46,LG,1.0); s.t(145,124,"子夏侍",8.2,INK)
    s.rc(296,96,168,46,LG,1.0); s.t(380,124,"凯弟君子，民之父母",7.6,INK)
    s.rc(540,96,150,46,BR,1.2); s.t(615,124,"何如斯可谓",7.6,BR)
    s.t(380,168,"必达於礼乐之原",9.6,INK)
    s.t(380,192,"致五至　行三无　以横於天下",8.4,BR)
    s.ln(70,212,690,212,LINE,1.0,"5,4")
    s.t(380,238,"礼乐有原：源头不在钟鼓玉帛，在人心之感",8.0,LG)
    s.t(380,266,"四方有败，必先知之",8.8,INK)
    s.t(380,294,"不是算命，是通微",8.0,BR)
    s.t(380,326,"摸到源头的人，才通得到民间的兆头",7.8,LG)
    s.t(380,362,"我做的事，摸到它的源头没有",8.0,BR)
    s.save("lj2319a-min-fu-mu")

def a2320():
    s=S(); head(s,"五至：一条链","志→诗→礼→乐→哀")
    for i,(a,b) in enumerate((("志","恩意"),("诗","好恶"),("礼","节文"),("乐","共乐"),("哀","共忧"))):
        x=64+i*130
        s.ci(x+52,150,40,LG if i<4 else BR,1.3)
        s.t(x+52,146,a,11,INK); s.t(x+52,166,b,7.0,LG)
        if i<4: s.arr(x+96,150,x+124,150,BR,0.9)
    s.t(690,146,"哀乐",6.6,BR,anchor='start'); s.t(690,162,"相生",6.6,BR,anchor='start')
    s.ln(70,208,690,208,LINE,1.0,"5,4")
    s.t(380,234,"凡言「至」者，至於民也",8.8,INK)
    s.t(380,262,"五至不是五个台阶，是五重到民",8.0,BR)
    s.t(380,290,"正明目视之不见，倾耳听之不闻",7.8,LG)
    s.t(380,318,"志气塞乎天地",9.2,INK)
    s.t(380,352,"我这一路推下去，最后推到人的难处没有",7.8,BR)
    s.save("lj2320a-wu-zhi")

def a2321():
    s=S(); head(s,"三无","无声之乐、无体之礼、无服之丧")
    for i,(a,b,c) in enumerate((("乐","钟鼓","夙夜基命宥密"),("礼","升降","威仪逮逮"),("丧","衰绖","匍匐救之"))):
        y=92+i*58
        s.rc(64,y,120,42,BR,1.2); s.t(124,y+26,a,9.2,INK)
        s.t(196,y+26,b,7.4,LG); s.ln(208,y+21,236,y+21,LINE,0.9); s.t(262,y+26,"不靠",7.2,OCH)
        s.rc(300,y,240,42,LG,1.0); s.t(420,y+26,c,7.8,INK)
        s.t(432,y+22,"",7)
    s.t(620,112,"无其形",7.8,BR); s.t(620,146,"无其体",7.8,BR); s.t(620,180,"无其服",7.8,BR)
    s.ln(70,272,690,272,LINE,1.0,"5,4")
    s.t(380,298,"行之在心，外无形状",9.0,INK)
    s.t(380,326,"不是没有，是不靠那个形",8.2,BR)
    s.t(380,354,"我做的这件事，离了那套形式还成不成",7.8,LG)
    s.save("lj2321a-san-wu")

def a2322():
    s=S(); head(s,"五起：三无的五重奏","由身而国而天下而久而后")
    rows=[("气志不违","威仪迟迟","内恕孔悲","身"),
          ("气志既得","威仪翼翼","施及四国","国"),
          ("气志既从","上下和同","以畜万邦","天下"),
          ("日闻四方","日就月将","纯德孔明","久"),
          ("气志既起","施及四海","施于孙子","后")]
    s.t(196,88,"乐",8.0,BR); s.t(376,88,"礼",8.0,BR); s.t(556,88,"丧",8.0,BR)
    for i,(a,b,c,d) in enumerate(rows):
        y=98+i*44
        s.rc(96,y,200,32,LG,0.9); s.t(196,y+21,a,7.6,INK)
        s.rc(276,y,200,32,LG,0.9); s.t(376,y+21,b,7.6,INK)
        s.rc(456,y,200,32,LG if i<4 else BR,1.1 if i==4 else 0.9); s.t(556,y+21,c,7.6,INK)
        s.t(690,y+21,d,7.4,BR,anchor='end')
    s.t(380,336,"每一重三句，五重十五句；主题始终是「无」",7.8,LG)
    s.t(380,364,"我这点修养，推到第几层就断了",8.2,BR)
    s.save("lj2322a-wu-qi")

def a2323():
    s=S(); head(s,"三无私","天无私覆，地无私载，日月无私照")
    for i,(a,b) in enumerate((("天","无私覆"),("地","无私载"),("日月","无私照"))):
        x=70+i*212
        s.rc(x,100,188,52,LG,1.1); s.t(x+94,124,a,9.0,INK); s.t(x+94,142,b,7.8,BR)
    s.t(380,176,"奉斯三者，以劳天下",8.6,INK)
    s.ln(70,194,690,194,LINE,1.0,"5,4")
    s.t(380,220,"不择而覆，不择而载，不择而照",9.4,BR)
    s.t(380,250,"天的资格不是高，是不挑",8.2,LG)
    s.t(380,278,"三王与天地并立为三，靠的也是这个",7.8,LG)
    s.t(380,308,"引《长发》证汤：帝命不违，至于汤齐",7.8,INK)
    s.t(380,336,"汤以征伐取天下，最易被疑有私，故特举之",7.2,LG)
    s.t(380,368,"我待人的时候，有没有在挑",8.0,BR)
    s.save("lj2323a-san-wu-si")

def a2324():
    s=S(); head(s,"天地这样运行，就是教材","无非教也")
    s.rc(60,96,300,120,LG,1.2); s.t(210,122,"天有四时",8.6,INK)
    s.t(210,148,"春秋冬夏",7.4,LG); s.t(210,170,"风雨霜露",7.4,LG)
    s.t(210,198,"无非教也",8.8,BR)
    s.rc(400,96,300,120,LG,1.2); s.t(550,122,"地载神气",8.6,INK)
    s.t(550,148,"神气风霆　风霆流形",7.2,LG); s.t(550,170,"庶物露生",7.4,LG)
    s.t(550,198,"无非教也",8.8,BR)
    s.t(380,240,"此非有所私也",8.6,OCH)
    s.ln(70,260,690,260,LINE,1.0,"5,4")
    s.t(380,286,"有私的施与是恩，无私的常行才是教",8.6,BR)
    s.t(380,314,"人君则之，学的就是这份不挑",8.0,LG)
    s.t(380,342,"儒家的教不全在经典，也在四时",7.8,LG)
    s.t(380,372,"我每天按点做的那些事，算不算教",7.8,BR)
    s.save("lj2324a-wu-fei-jiao")

def a2325():
    s=S(); head(s,"有开必先","云先出，然后雨落")
    s.t(150,98,"清明在躬　气志如神",8.2,INK)
    s.rc(90,112,120,84,LG,1.1,dash="4,3"); s.t(150,160,"圣人之身",7.4,LG)
    s.arr(216,154,268,154,BR,1.0)
    s.rc(272,100,180,132,LG,1.1); s.t(362,126,"有开必先",8.8,INK)
    s.t(362,152,"天将降时雨",7.2,LG); s.t(362,172,"山川先出云",7.4,BR)
    s.t(362,196,"王业将至",7.2,LG); s.t(362,216,"贤佐先生",7.4,BR)
    s.arr(456,154,508,154,BR,1.0)
    s.rc(512,100,180,132,LG,1.1); s.t(602,126,"嵩高惟岳",8.0,INK)
    s.t(602,152,"降神生甫及申",7.2,LG); s.t(602,176,"为周之翰",7.4,BR)
    s.t(602,200,"四方于宣",7.2,LG)
    s.t(380,254,"清明是内，出云是外；内外一理",8.0,LG)
    s.ln(70,272,690,272,LINE,1.0,"5,4")
    s.t(380,298,"识兆比成事更早一步",8.8,BR)
    s.t(380,326,"诗不必属其人，取其义可也——孔门引诗之法",7.8,LG)
    s.t(380,358,"我做成这件事之前，先来的是谁",8.0,BR)
    s.save("lj2325a-you-kai")

def a2326():
    s=S(); head(s,"三代之王，必先令闻","名在业前")
    s.rc(80,100,180,50,LG,1.1); s.t(170,132,"明明天子",8.4,INK)
    s.rc(300,100,180,50,LG,1.1); s.t(390,132,"令闻不已",8.4,INK)
    s.rc(520,100,170,50,BR,1.3); s.t(605,132,"弛其文德",8.4,BR)
    s.t(170,172,"三代之德",7.6,LG); s.t(390,172,"名在先",7.6,LG); s.t(605,172,"大王之德",7.6,BR)
    s.ln(70,196,690,196,LINE,1.0,"5,4")
    s.t(380,222,"大王居邠，狄人侵之，不忍斗其民，乃徙居岐山",8.0,INK)
    s.t(380,250,"协此四国",8.8,BR)
    s.t(380,278,"周家的王业，起点不是打赢，是不打",8.6,BR)
    s.ln(70,300,690,300,LINE,1.0,"5,4")
    s.t(380,326,"子夏蹶然而起，负墙而立：弟子敢不承乎",8.0,INK)
    s.t(380,354,"学生听到此处坐不住了",7.8,LG)
    s.t(380,382,"我这一行的起点，是打赢还是不打",7.8,BR)
    s.save("lj2326a-ling-wen")

for f in (a2319,a2320,a2321,a2322,a2323,a2324,a2325,a2326): f()
print("story done")
