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
    def p(self,d,c=BR,w=1.2):
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"/>'%(d,c,w))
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

def a2269():
    s=S(); head(s,"善终者如始","馂者祭之末也；每变以众，惠自上起")
    rows=[("君与卿　四人",180),("大夫　六人",250),("士　八人",320),("百官　馂讫而彻",390)]
    for i,(lab,w) in enumerate(rows):
        y=88+i*36
        s.rc(120,y,w,26,BR if i==0 else LG,1.0 if i else 1.3)
        s.t(126,y+18,lab,8.4,INK if i==0 else LG,'start')
    s.t(120,236,"贵者先而少　贱者后而多",8.6,BR,'start')
    s.ln(70,250,690,250,LINE,1.0,"5,4")
    s.t(380,274,"四簋之黍，见其脩於庙中",8.6,LG)
    s.t(380,300,"庙中者，竟内之象也",9,INK)
    s.t(380,326,"上有大泽，则惠必及下",8.4,LG)
    s.t(380,354,"这一场的最后一段，我还肯认真收吗",9,BR)
    s.save("lj2269a-jiu-xun")

def a2270():
    s=S(); head(s,"教不在言，在身","顺以备者也，其教之本与")
    s.rc(90,86,180,44,BR,1.3); s.t(180,113,"祭：顺 · 备",9.4,INK)
    s.arr(276,108,330,108,BR,1.0)
    s.rc(336,86,150,44,LG,1.0); s.t(411,113,"教之本",9,INK)
    s.ln(411,130,411,140,LG,0.9); s.ln(153,140,611,140,LG,0.9)
    s.ln(153,140,153,166,LG,0.9); s.ln(611,140,611,166,LG,0.9)
    s.arr(153,150,153,164,LG,0.8); s.arr(611,150,611,164,LG,0.8)
    s.rc(78,166,150,40,LG,1.0); s.t(153,191,"外：尊君长",8.4,INK)
    s.rc(536,166,150,40,LG,1.0); s.t(611,191,"内：孝于亲",8.4,INK)
    s.ln(70,220,690,220,LINE,1.0,"5,4")
    s.rc(230,234,300,42,BR,1.3); s.t(380,261,"必身行之（注：恕己乃行之）",8.6,INK)
    s.t(380,300,"所不安於上，不以使下　｜　所恶於下，不以事上",7.8,LG)
    s.t(380,326,"非诸人，行诸己 —— 非教之道也",8.4,BR)
    s.t(380,356,"我要求别人的，我自己做到了几分",9,BR)
    s.save("lj2270a-jiao-ben")

def a2271():
    s=S(); head(s,"一祭十伦","十种关系，在同一场祭里被看见")
    items=["事鬼神","君臣","父子","贵贱","亲疏","爵赏","夫妇","政事","长幼","上下"]
    for i,a in enumerate(items):
        x=78+(i%5)*126; y=92+(i//5)*62
        s.rc(x,y,110,42,BR if i<3 else LG,1.2 if i==9 else 1.0)
        s.t(x+55,y+18,a,9,INK)
        s.t(x+55,y+33,"第%s伦"%("一二三四五六七八九十"[i]),6.8,LG)
    s.arr(78,196,78,168,LG,0.9)
    s.t(120,214,"神 → 君 → 父 → …… → 至贱",8.4,BR,'start')
    s.ln(70,238,690,238,LINE,1.0,"5,4")
    s.t(380,262,"「见」：不是写在墙上的十条，是看得见的现场",8.2,LG)
    s.t(380,290,"伦，犹义也（注）",9,INK)
    s.t(380,318,"一祭之中，十义同演，无以相掩",8.4,LG)
    s.t(380,350,"我在一场活动里，能看见几种关系",9,BR)
    s.save("lj2271a-shi-lun")

def a2272():
    s=S(); head(s,"两处求神","铺筵设同几，诏祝于室而出于祊")
    s.rc(150,84,460,200,LG,1.2); s.t(380,104,"庙",8.6,LG)
    s.rc(250,120,180,120,BR,1.4); s.t(340,146,"室",9.4,INK)
    s.t(340,172,"铺筵设同几",8.4,BR); s.t(340,194,"诏祝告事于尸",8.4,BR)
    s.rc(628,150,60,120,LG,1.1,dash="4,3"); s.t(658,214,"祊",9,LG)
    s.arr(200,186,244,186,BR,1.0)
    s.ln(436,186,608,198,BR,1.0,"4,3"); s.arr(596,197,620,200,BR,1.0)
    s.t(518,176,"明日绎祭",7.4,BR)
    s.ln(70,306,690,306,LINE,1.0,"5,4")
    s.t(380,330,"同之言詷：生别几，死共几",8.4,LG)
    s.t(380,356,"神明难测，不可一处求之",9,BR)
    s.save("lj2272a-tong-ji")

def a2273():
    s=S(); head(s,"门槛内外两种身份","君迎牲而不迎尸，别嫌也")
    s.ln(380,84,380,300,BR,1.6)
    s.rc(352,80,56,14,P,0); s.t(380,74,"庙 门",8.2,BR)
    s.t(200,108,"门外",9,LG); s.t(560,108,"门内",9,BR)
    s.rc(96,124,196,56,LG,1.0); s.t(194,148,"尸",9.4,INK); s.t(194,168,"疑於臣（尊未伸）",7.4,LG)
    s.rc(468,124,196,56,BR,1.3); s.t(566,148,"尸",9.4,INK); s.t(566,168,"全於君（君父道全）",7.4,BR)
    s.rc(96,200,196,56,LG,1.0); s.t(194,224,"君",9.4,INK); s.t(194,244,"疑於君（犹是君）",7.4,LG)
    s.rc(468,200,196,56,BR,1.3); s.t(566,224,"君",9.4,INK); s.t(566,244,"全於臣、全於子",7.4,BR)
    s.p("M 292 228 L 340 228",LG,1.0); s.t(316,220,"×",9,BR)
    s.ln(70,278,690,278,LINE,1.0,"5,4")
    s.t(380,302,"不出者，明君臣之义也",8.8,INK)
    s.t(380,328,"至尊而受屈庙中以臣子自处",8.2,LG)
    s.t(380,356,"我进了这个门，该换哪一重身份",9,BR)
    s.save("lj2273a-men-kan")

def a2274():
    s=S(); head(s,"父北面而事子","孙为王父尸，所使为尸者於祭者子行也")
    s.rc(270,84,220,44,LG,1.1); s.t(380,112,"王父（祖父）",9,INK)
    s.arr(380,132,380,152,BR,0.9)
    s.rc(270,152,220,52,BR,1.4); s.t(380,176,"尸",10,INK); s.t(380,194,"同姓之適孙 · 子行",7.4,BR)
    s.arr(380,210,380,236,BR,1.0)
    s.t(400,230,"北面而事之",8.2,BR,'start')
    s.rc(270,236,220,48,LG,1.1); s.t(380,258,"父（祭者之身）",9,INK); s.t(380,274,"面北，居下位",7.4,LG)
    s.ln(70,300,690,300,LINE,1.0,"5,4")
    s.t(380,324,"父尚肯屈，子岂得不屈",8.6,BR)
    s.t(380,350,"我为教一件事，肯不肯先把自己放低",9,BR)
    s.save("lj2274a-bei-mian")

def a2275():
    s=S(); head(s,"爵三等，齿一条","尸饮五而献卿，七而献大夫，九而献士")
    cols=[("玉爵","卿","尸饮五",BR),("瑶爵","大夫","尸饮七",OCH),("散爵","士·群有司","尸饮九",LG)]
    for i,(a,b,c,col) in enumerate(cols):
        x=100+i*200
        s.rc(x,88,160,54,col,1.3 if i==0 else 1.0)
        s.t(x+80,110,a,9.6,INK); s.t(x+80,130,c,7.4,col)
        s.arr(x+80,146,x+80,176,col,1.0)
        s.rc(x,176,160,44,LG,1.0); s.t(x+80,204,b,9,INK)
    s.ln(70,240,690,240,LINE,1.0,"5,4")
    s.rc(180,254,400,38,BR,1.3); s.t(380,279,"皆以齿：同爵之内，长者先",9,INK)
    s.t(380,316,"等，是玉·瑶·散；和，是齿",8.6,LG)
    s.t(380,344,"只有等没有齿，礼就死了",9,BR)
    s.save("lj2275a-yu-jue")

def a2276():
    s=S(); head(s,"一排位置理清亲疏","昭穆者，别父子、远近、长幼、亲疏之序而无乱")
    s.ln(380,84,380,268,LINE,1.4,"6,4")
    s.t(300,80,"昭",8.6,BR); s.t(460,80,"穆",8.6,BR)
    gen=["始祖","一世","二世","三世"]
    for i,g in enumerate(gen):
        y=92+i*44
        col = LG if i==0 else (BR if i%2 else INK)
        s.rc(150,y,200,32,col,1.0); s.t(250,y+21,g+"（昭）",8.4,INK)
        s.rc(410,y,200,32,col,1.0); s.t(510,y+21,g+"（穆）",8.4,INK)
    s.p("M 150 216 L 120 216",LG,0.9); s.t(112,220,"亲",7.6,LG,'end')
    s.p("M 610 216 L 640 216",LG,0.9); s.t(648,220,"疏",7.6,LG,'start')
    s.ln(70,282,690,282,LINE,1.0,"5,4")
    s.t(380,306,"父南面，子北面；亲者近，疏者远",8.4,LG)
    s.t(380,332,"杀，渐也：一层层减，减得有规矩",8.6,BR)
    s.t(380,358,"我这一屋子人，位置排得清吗",9,BR)
    s.save("lj2276a-zhao-mu")

def a2277():
    s=S(); head(s,"赏不自专","必赐爵禄于大庙，示不敢专也")
    s.rc(110,84,540,140,LG,1.2); s.t(380,104,"大 庙",9,LG)
    s.rc(150,124,150,44,BR,1.3); s.t(225,152,"君：降立阼阶之南",7.6,INK)
    s.rc(460,124,150,44,BR,1.3); s.t(535,152,"所命：北面",7.6,INK)
    s.rc(305,180,150,32,LG,1.0); s.t(380,201,"史由君右，执策命之",7.2,LG)
    s.p("M 300 168 L 300 180",BR,0.9); s.p("M 460 168 L 460 180",BR,0.9)
    s.p("M 240 196 L 300 196",LG,0.9); s.p("M 460 196 L 520 196",LG,0.9)
    s.arr(380,216,380,246,BR,1.0)
    s.rc(250,246,260,42,BR,1.3); s.t(380,272,"受书以归 → 释奠于家庙",8.4,INK)
    s.ln(70,304,690,304,LINE,1.0,"5,4")
    s.t(380,328,"一命两告：公与私都得记上",8.6,LG)
    s.t(380,356,"我给人的东西，经得起放在明处说吗",9,BR)
    s.save("lj2277a-ce-ming")

def a2278():
    s=S(); head(s,"接手之处见分寸","夫妇相授受，不相袭处；酢必易爵")
    # 豆
    s.p("M 200 108 L 200 150",INK,1.6); s.p("M 160 108 L 240 108",INK,1.6)
    s.p("M 200 150 L 200 186",INK,1.6); s.p("M 168 186 L 232 186",INK,1.6)
    s.t(200,102,"豆",8.6,BR)
    s.dot(200,130,4,BR); s.t(248,132,"校（夫人执）",7.6,BR,'start')
    s.dot(200,178,4,OCH); s.t(248,180,"镫（授者执）",7.6,OCH,'start')
    # 爵
    s.p("M 470 120 L 560 120 L 545 168 L 485 168 Z",INK,1.4)
    s.p("M 560 128 L 600 134",INK,1.4); s.p("M 470 144 L 440 152",INK,1.4)
    s.t(515,110,"爵",8.6,BR)
    s.dot(590,133,4,BR); s.t(600,120,"柄（尸执）",7.6,BR,'start')
    s.dot(444,151,4,OCH); s.t(430,172,"足（夫人执）",7.6,OCH,'end')
    s.ln(70,214,690,214,LINE,1.0,"5,4")
    s.t(380,238,"两手不落同一处，分寸就在几寸之间",8.6,BR)
    s.t(380,264,"酢必易爵：男子不承妇人爵（注）",8.2,LG)
    s.t(380,290,"别不是说出来的，是做出来的",9,INK)
    s.t(380,318,"最亲的人之间，还留不留分寸",9,BR)
    s.save("lj2278a-zhi-xiao")

for f in (a2269,a2270,a2271,a2272,a2273,a2274,a2275,a2276,a2277,a2278): f()
print("story done")
