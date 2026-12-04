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

def a2259():
    s=S(); head(s,"一路收窄到一点","治人之道 → 礼 → 五经 → 祭")
    for i,(w,lab) in enumerate(((560,"治人之道"),(420,"礼"),(300,"五经"),(170,"祭"))):
        y=100+i*48
        s.rc(380-w//2,y,w,36,BR if i==3 else LG,1.0)
        s.t(380,y+24,lab,9,INK if i==3 else LG)
    s.t(380,300,"五经：吉 · 凶 · 宾 · 军 · 嘉（三十六别）",7.8,LG)
    s.t(380,326,"莫急　莫重　两个「莫」",8.5,BR)
    s.t(380,352,"不是并列，是一路收窄",9,INK)
    s.t(380,380,"我这一套方法，最后收到哪一点",9,BR)
    s.save("lj2259a-wu-jing")

def a2260():
    s=S(); head(s,"心里动了没有","非物自外至者也，自中出生于心也")
    s.rc(110,100,150,50,LG,1.0); s.t(185,130,"外物",8.5,LG)
    s.t(268,132,"≠",12,LG)
    s.rc(300,96,170,58,BR,1.2); s.t(385,120,"心中",9,INK); s.t(385,140,"怵：感念亲",7.5,BR)
    s.arr(385,156,385,182,BR,1.0)
    s.rc(300,184,170,44,LG,1.0); s.t(385,211,"奉之以礼",8.5,INK)
    s.ln(70,246,690,246,LINE,1.0,"5,4")
    s.t(380,270,"怵，感念亲之貌（注）",8,BR)
    s.t(380,296,"不是恐惧，是思念到心里发紧",8.5,LG)
    s.t(380,324,"唯贤者能尽祭之义",9,INK)
    s.t(380,352,"礼谁都能做，义只有动了心的人做得尽",8.2,LG)
    s.t(380,380,"我做这件事，心里动了吗",9,BR)
    s.save("lj2260a-zi-zhong")

def a2261():
    s=S(); head(s,"两个「福」方向相反","福者备也，备者百顺之名也")
    s.rc(90,96,240,58,LG,1.0); s.t(210,118,"世俗之福",8.5,LG); s.t(210,140,"多给我：寿考吉祥",7.2,LG)
    s.rc(430,96,240,58,BR,1.2); s.t(550,118,"贤者之福",8.5,INK); s.t(550,140,"无一不顺：百顺",7.2,BR)
    s.t(380,132,"← →",10,BR)
    s.ln(70,172,690,172,LINE,1.0,"5,4")
    s.t(380,196,"内尽于己　外顺于道",8.5,LG)
    s.t(380,220,"上顺鬼神　外顺君长　内孝于亲",7.8,LG)
    s.t(380,248,"奉物 · 道礼 · 安乐 · 参时",7.8,BR)
    s.t(380,274,"明荐之而已，不求其为",8.5,INK)
    s.t(380,302,"祭者，所以追养继孝也",8,LG)
    s.t(380,332,"两个福字，方向相反",9,INK)
    s.t(380,362,"我求的是哪一种福",9,BR)
    s.save("lj2261a-fu-bei")

def a2262():
    s=S(); head(s,"敬与时要两头都对","生则养，没则丧，丧毕则祭")
    s.ln(90,150,670,150,BR,1.2)
    for i,(a,b,c) in enumerate((("生","养","观其顺"),("没","丧","观其哀"),("丧毕","祭","观其敬而时"))):
        x=150+i*190
        s.dot(x,150,4,BR); s.t(x,136,a,8,LG); s.t(x,172,b,9,INK); s.t(x,192,c,7.5,BR)
    s.ln(70,220,690,220,LINE,1.0,"5,4")
    s.t(380,244,"养不是孝的全部，祭也不是",8,LG)
    s.t(380,272,"孝不是自称的，是被「观」出来的",9,INK)
    s.t(380,300,"祭在三道之末：养与丧的延长线",8.2,LG)
    s.t(380,332,"敬是心，时是节",9,BR)
    s.t(380,362,"我这三道，哪一道断了",9,BR)
    s.save("lj2262a-san-dao")

def a2263():
    s=S(); head(s,"婚辞里先写了祭","必夫妇亲之，以备外内之官")
    s.rc(120,96,200,48,LG,1.0); s.t(220,124,"内自尽",8.5,LG)
    s.rc(440,96,200,48,BR,1.2); s.t(540,124,"外求助：昏礼",8.5,INK)
    s.t(380,124,"＋",10,BR)
    s.t(380,168,"「与寡人共有敝邑，事宗庙社稷」",8.5,BR)
    s.ln(70,186,690,186,LINE,1.0,"5,4")
    s.rc(120,204,150,40,LG,1.0); s.t(195,229,"小物：菹醢",7.6,INK)
    s.rc(305,204,150,40,LG,1.0); s.t(380,229,"美物：三牲八簋",7.6,INK)
    s.rc(490,204,150,40,LG,1.0); s.t(565,229,"阴阳之物：虫草",7.2,INK)
    s.t(380,268,"官备则具备",8.5,BR)
    s.t(380,296,"「官」不是官职，是职守：外官与内官",8,LG)
    s.t(380,328,"婚不是两个人的事",9,INK)
    s.t(380,360,"这件事，我是不是想一个人扛",9,BR)
    s.save("lj2263a-fu-fu")

def a2264():
    s=S(); head(s,"不缺也要自己下田","天子亲耕南郊，王后蚕北郊")
    s.rc(290,110,180,130,LG,1.2)
    s.t(380,132,"庙",9,LG)
    s.t(380,90,"南：天子亲耕",8,BR); s.t(380,262,"北：后与夫人蚕",8,BR)
    s.t(150,180,"东：诸侯耕",8,BR); s.t(612,180,"西：（夫人不蚕）",7.2,LG)
    s.ln(70,284,690,284,LINE,1.0,"5,4")
    s.t(380,306,"非莫耕也，非莫蚕也——其有以也",8,BR)
    s.t(380,330,"诚信 → 尽 → 敬 → 事神明",8.5,INK)
    s.t(380,356,"我有没有为一件该亲自做的事找了代办",8.4,LG)
    s.save("lj2264a-jin-wu")

def a2265():
    s=S(); head(s,"承认自己不齐","散齐七日以定之，致齐三日以齐之")
    s.rc(110,96,200,50,BR,1.2); s.t(210,126,"散齐：七日·在外·定志",7.4,INK)
    s.arr(315,121,395,121,BR,0.9)
    s.rc(400,96,200,50,BR,1.2); s.t(500,126,"致齐：三日·居内·极",7.4,INK)
    s.t(380,166,"→ 精明之至 → 交于神明",8.5,BR)
    s.ln(70,184,690,184,LINE,1.0,"5,4")
    s.t(380,208,"防其邪物　讫其嗜欲　耳不听乐",8,LG)
    s.t(380,232,"心不苟虑必依于道　手足不苟动必依于礼",7.6,LG)
    s.t(380,258,"齐不齐以致齐：先承认自己散",8.5,INK)
    s.t(380,286,"不齐则于物无防，嗜欲无止",8,LG)
    s.t(380,318,"宫宰肃夫人：两人同齐",8,LG)
    s.t(380,350,"我上一次真正静下来，是几天前",9,BR)
    s.save("lj2265a-qi-jie")

def a2266():
    s=S(); head(s,"各执一半才叫亲","君纯冕立于阼，夫人副袆立于东房")
    left=("纯冕立阼","执圭瓒祼尸","执纼迎牲","执鸾刀羞哜")
    right=("副袆东房","执璋瓒亚祼","执盎荐涚水","荐豆")
    for i,a in enumerate(left):
        y=96+i*42; s.rc(90,y,220,34,LG,1.0); s.t(200,y+22,a,7.6,INK)
    for i,a in enumerate(right):
        y=96+i*42; s.rc(450,y,220,34,BR,1.0 if i else 1.2); s.t(560,y+22,a,7.6,INK)
    s.t(380,120,"君",8,BR); s.t(380,162,"大宗摄",7,LG)
    s.t(380,336,"夫妇亲之：分成两半才算全",9,INK)
    s.t(380,364,"我和他，是各做一半，还是我一人全做",8.6,BR)
    s.save("lj2266a-miao-zhong")

def a2267():
    s=S(); head(s,"站进队里","君为东上，冕而总干，率其群臣以乐皇尸")
    s.rc(300,96,160,40,BR,1.2); s.t(380,121,"皇尸（尊如君）",7.6,INK)
    s.rc(110,170,140,40,BR,1.0); s.t(180,195,"君：东上",8,INK)
    for i in range(4):
        s.rc(280+i*80,170,64,40,LG,0.9); s.t(312+i*80,195,"群臣",7,LG)
    s.arr(250,190,278,190,BR,0.8)
    s.t(380,232,"冕（最尊之服）＋ 干（最粗之器）",7.8,BR)
    s.ln(70,250,690,250,LINE,1.0,"5,4")
    s.t(380,274,"天子之祭，与天下乐之",8.5,LG)
    s.t(380,298,"诸侯之祭，与竟内乐之",8.5,LG)
    s.t(380,326,"「与」是站进队里换来的",9,INK)
    s.t(380,358,"我是站在旁边看，还是站进队里",9,BR)
    s.save("lj2267a-le-shi")

def a2268():
    s=S(); head(s,"礼器压不住轻的心","献莫重於祼，声莫重於升歌，舞莫重於武宿夜")
    for i,(a,b) in enumerate((("祼","郁鬯"),("升歌","声音"),("武宿夜","干戚"))):
        x=130+i*170
        s.rc(x,96,140,54,LG,1.0); s.t(x+70,120,a,9,INK); s.t(x+70,140,"假於"+b,7,LG)
    s.ln(70,168,690,168,LINE,1.0,"5,4")
    s.rc(280,186,200,44,BR,1.2); s.t(380,214,"志",11,INK)
    s.arr(380,182,380,168,BR,0.9)
    s.t(380,250,"与志进退：志轻则亦轻，志重则亦重",8,BR)
    s.t(380,276,"轻其志而求外之重，虽圣人弗能得也",7.8,LG)
    s.t(380,308,"必身自尽也，所以明重也",9,INK)
    s.t(380,338,"重的根在志，不在物",9,BR)
    s.t(380,368,"我是不是在靠器物撑一件事的分量",8.6,LG)
    s.save("lj2268a-san-zhong")
for f in (a2259,a2260,a2261,a2262,a2263,a2264,a2265,a2266,a2267,a2268): f()
print("story done")
