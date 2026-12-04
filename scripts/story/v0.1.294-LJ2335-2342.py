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

def a2335():
    s=S(); head(s,"让利只是分东西，让名是分「是谁做的」","善则称人，过则称己")
    for i,(a,b) in enumerate((("凡人","民不争"),("臣於君","民让善"),("子於亲","民作孝"))):
        x=60+i*224
        s.rc(x,96,200,56,LG,1.0); s.t(x+100,120,"善则称"+a,8.0,INK); s.t(x+100,140,b,7.2,BR)
    s.t(380,178,"同一句话，三种关系里试三遍",8.0,LG)
    s.ln(70,196,690,196,LINE,1.0,"5,4")
    s.t(380,222,"尔卜尔筮，履无咎言",8.6,INK)
    s.t(380,248,"过先认下，对方的过就变浅",8.0,BR)
    s.t(380,276,"考卜惟王，度是镐京：臣归美於君",7.8,INK)
    s.t(380,304,"让利易，让名难",8.8,BR)
    s.t(380,336,"这件事成了，我先说谁的名字",8.0,LG)
    s.save("lj2335a-rang-ming")

def a2336():
    s=S(); head(s,"胜了不是我的，败了是我的","善则称君，善则称亲")
    s.rc(64,94,300,110,LG,1.1); s.t(214,118,"《君陈》：臣",8.2,INK)
    s.t(214,142,"入告于内，顺之于外",7.2,LG); s.t(214,164,"「此谋此猷，惟我君之德」",7.0,BR)
    s.t(214,190,"好主意先私下说，公开归君",6.8,LG)
    s.rc(396,94,300,110,BR,1.2); s.t(546,118,"《大誓》：子",8.2,INK)
    s.t(546,142,"克纣非予武，惟文考无罪",7.0,LG); s.t(546,164,"纣克予，惟予小子无良",7.0,BR)
    s.t(546,190,"胜归父德，败归己身",6.8,LG)
    s.ln(70,222,690,222,LINE,1.0,"5,4")
    s.t(380,248,"同一动作：善往上推，过往下揽",9.0,BR)
    s.t(380,276,"这不是谦虚，是把一国的荣辱结构立住",8.2,LG)
    s.t(380,304,"《坊记》以两篇《尚书》立伦理之骨",7.6,LG)
    s.t(380,338,"这件事败了，我的第一句话是什么",8.0,BR)
    s.save("lj2336a-cheng-jun")

def a2337():
    s=S(); head(s,"不是不知，是不记","弛其亲之过，而敬其美")
    s.rc(70,100,240,60,LG,1.0); s.t(190,128,"亲之过",8.2,INK); s.t(190,148,"弛：弃忘",7.2,BR)
    s.rc(70,180,240,60,BR,1.2); s.t(190,208,"亲之美",8.2,INK); s.t(190,228,"敬：不没",7.2,BR)
    s.arr(316,130,370,130,BR,1.0); s.arr(316,210,370,210,BR,1.0)
    s.rc(374,100,316,140,LG,1.1); s.t(532,126,"孝的两不",9.0,INK)
    s.t(532,152,"不记：不藏识父母之过",7.4,LG)
    s.t(532,176,"不倦：微谏不倦，劳而不怨",7.4,LG)
    s.t(532,202,"谏若不入，起敬起孝，悦则复谏",7.0,BR)
    s.t(532,226,"声音要低，次数要多",7.2,BR)
    s.ln(70,262,690,262,LINE,1.0,"5,4")
    s.t(380,288,"从命不忿，微谏不倦，劳而不怨",8.6,INK)
    s.t(380,316,"三年无改於父之道，非以己善驳亲",7.8,LG)
    s.t(380,344,"孝子不匮：无乏止之时",8.0,BR)
    s.t(380,374,"父母的过失，我是记着还是忘掉",7.8,LG)
    s.save("lj2337a-chi-guo")

def a2338():
    s=S(); head(s,"养可以外包，敬不能","君子不敬，何以辨")
    for i,(a,b) in enumerate((("睦於父母之党","合族"),("於父之执","乘车不衣衣"),("父子不同位","厚敬"))):
        x=56+i*222
        s.rc(x,96,198,62,LG,1.0); s.t(x+99,124,a,7.6,INK); s.t(x+99,146,b,7.0,BR)
    s.ln(70,180,690,180,LINE,1.0,"5,4")
    s.t(380,206,"小人皆能养其亲",8.6,INK)
    s.t(380,234,"君子不敬，何以辨",9.2,BR)
    s.t(380,262,"养而不敬，与犬马之养无异",8.2,LG)
    s.t(380,290,"敬是唯一不能由别人代劳的东西",8.4,BR)
    s.t(380,318,"厥辟不辟，忝厥祖",7.6,LG)
    s.t(380,348,"我给的那一份，是养还是敬",8.0,INK)
    s.save("lj2338a-jing-yang")

def a2339():
    s=S(); head(s,"话头朝上，家风才立得住","家、朝、庙，三个尺度")
    s.rc(64,92,620,66,LG,1.0); s.t(374,116,"家：父母在不称老　言孝不言慈　闺门戏而不叹",7.6,INK)
    s.rc(64,174,620,52,LG,1.0); s.t(374,206,"朝：朝廷敬老，则民作孝",7.8,INK)
    s.rc(64,242,620,52,LG,1.0); s.t(374,274,"庙：祭祀有尸，宗庙有主，教民追孝",7.8,INK)
    s.t(380,318,"三处一体：同一件事的三个尺度",8.2,BR)
    s.t(380,346,"言孝不言慈：不让家庭重心下坠",8.6,BR)
    s.t(380,374,"我在家里，话头朝上还是朝下",8.0,LG)
    s.save("lj2339a-yan-xiao")

def a2340():
    s=S(); head(s,"丰盛不等于敬","不以菲废礼，不以美没礼")
    s.rc(90,100,180,60,LG,1.0,dash="4,3"); s.t(180,128,"太薄",8.4,OCH); s.t(180,148,"废礼",7.4,LG)
    s.rc(500,100,180,60,LG,1.0,dash="4,3"); s.t(590,128,"太厚",8.4,OCH); s.t(590,148,"没礼",7.4,LG)
    s.rc(292,96,176,68,BR,1.5); s.t(380,126,"敬",11,BR); s.t(380,150,"礼之秤",7.2,LG)
    s.ln(70,184,690,184,LINE,1.0,"5,4")
    s.t(380,210,"主人亲馈则客祭，不亲馈则客不祭",8.2,INK)
    s.t(380,238,"敬不在菜，在谁递、递不递",8.0,LG)
    s.t(380,266,"东邻杀牛，不如西邻之禴祭",8.8,BR)
    s.t(380,294,"既醉以酒，既饱以德：终点是德，不是饱",7.8,LG)
    s.t(380,326,"无礼之食，虽美不食",8.6,INK)
    s.t(380,358,"我这一桌，是敬还是丰",8.0,BR)
    s.save("lj2340a-jing-qi")

def a2341():
    s=S(); head(s,"用摆放的位置教人不要贪厚味","醴酒在室，澄酒在下")
    for i,(a,b,c) in enumerate((("醴酒","在室（上）","最薄"),("醍酒","在堂（中）","次厚"),("澄酒","在下（下）","最厚"))):
        y=96+i*52
        s.rc(80,y,180,40,BR if i==0 else LG,1.2 if i==0 else 0.9); s.t(170,y+25,a,8.2,INK)
        s.t(300,y+25,b,7.4,LG); s.t(470,y+25,c,7.0,BR)
    s.t(170,86,"三酒之序",7.0,BR)
    s.t(640,140,"示不淫",8.4,BR); s.t(640,166,"（不贪）",6.6,LG)
    s.ln(70,266,690,266,LINE,1.0,"5,4")
    s.t(380,292,"七日戒，三日齐，过尸者趋走：教敬",8.2,INK)
    s.t(380,320,"尸饮三，众宾饮一：示有上下",8.0,INK)
    s.t(380,348,"堂上观乎室，堂下观乎上：相观而化",8.0,BR)
    s.t(380,376,"我这个场子，靠什么教人",8.0,LG)
    s.save("lj2341a-ji-jing")

def a2342():
    s=S(); head(s,"七步送出门，一步远一步","丧礼每加以远")
    for i,t in enumerate(("中霤","牖下","户内","阼","客位","庭","墓")):
        x=56+i*96
        s.rc(x,110,80,44,LG if i<6 else BR,1.2 if i==6 else 0.9)
        s.t(x+40,137,t,7.6,INK)
        if i<6: s.t(x+88,137,"›",10,OCH)
    s.t(380,180,"由内而外：空间即时间",8.2,LG)
    s.ln(70,198,690,198,LINE,1.0,"5,4")
    s.t(380,224,"远之所以崇敬也",9.4,BR)
    s.t(380,252,"不是赶他走，是让敬越来越深",8.2,LG)
    s.t(380,280,"宾礼每进以让，丧礼每加以远",8.4,INK)
    s.t(380,308,"殷人吊於圹，周人吊於家：吾从周",7.8,INK)
    s.t(380,336,"孔子选的是更麻烦的那一个",7.8,LG)
    s.t(380,368,"我送别的方式，是省事还是尽礼",8.0,BR)
    s.save("lj2342a-song-si")

for f in (a2335,a2336,a2337,a2338,a2339,a2340,a2341,a2342): f()
print("story done")
