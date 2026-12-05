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

def a2359():
    s=S(); head(s,"标准就在你手里那把斧柄上","道不远人：执柯以伐柯")
    s.rc(300,96,150,44,BR,1.4); s.t(375,122,"柯（斧柄）",8.0,BR)
    s.ln(470,118,560,118,INK,1.2)
    s.p("M560,118 l18,-14",INK,2.2)
    s.t(600,112,"其则不远",8.2,OCH); s.t(600,132,"尺寸就在柄上",6.6,LG)
    s.ln(70,158,690,158,LINE,1.0,"5,4")
    s.t(380,182,"以人治人，改而止",8.4,INK)
    s.t(380,208,"忠恕违道不远：施诸己而不愿，亦勿施于人",8.0,BR)
    s.t(380,236,"君子之道四，丘未能一焉",8.2,INK)
    s.t(380,264,"事父·事君·事兄·先施于友",7.0,LG)
    s.t(380,292,"庸德之行，庸言之谨；言顾行，行顾言",7.6,LG)
    s.t(380,322,"连孔子都说未能，你我还急什么",7.8,BR)
    s.t(380,354,"这事落在我身上，我愿不愿",7.8,BR)
    s.save("lj2359a-qi-ze")

def a2360():
    s=S(); head(s,"就着眼前这个位子把道行出来","君子素其位而行，不愿乎其外")
    for i,(a,b) in enumerate((("富贵","不骄不淫"),("贫贱","不谄不慑"),("夷狄","守道不改"),("患难","临危不倾"))):
        x=60+(i%2)*330; y=92+(i//2)*70
        s.rc(x,y,300,56,BR if i<2 else LG,1.0); s.t(x+150,y+24,a,8.4,INK); s.t(x+150,y+44,b,6.8,LG)
    s.t(380,246,"君子无入而不自得焉",8.4,BR)
    s.ln(70,264,690,264,LINE,1.0,"5,4")
    s.t(380,288,"在上位不陵下，在下位不援上",8.0,INK)
    s.t(380,314,"正己而不求于人，上不怨天，下不尤人",7.8,LG)
    s.t(380,340,"君子居易以俟命，小人行险以徼幸",8.4,BR)
    s.t(380,370,"一个在平地上等，一个在悬崖上赌",7.6,LG)
    s.save("lj2360a-su-wei")

def a2361():
    s=S(); head(s,"失手时不找靶子的错","射有似乎君子，反求诸其身")
    for r in (66,48,30):
        s.b.append('<circle cx="180" cy="152" r="%d" fill="none" stroke="%s" stroke-width="1.0"/>'%(r,LG))
    s.dot(180,152,4,BR)
    s.t(180,236,"正鹄",7.6,OCH)
    s.arr(300,120,214,138,BR,1.0)
    s.t(320,112,"失诸正鹄",7.8,OCH)
    s.t(320,134,"不责靶",7.2,LG)
    s.rc(430,108,210,120,BR,1.3)
    s.t(535,136,"反求诸其身",8.6,BR)
    s.t(535,164,"行远必自迩",7.0,LG)
    s.t(535,186,"登高必自卑",7.0,LG)
    s.t(535,212,"妻子好合，如鼓瑟琴",7.0,INK)
    s.ln(70,266,690,266,LINE,1.0,"5,4")
    s.t(380,292,"先和室家，乃能和顺于外",8.4,BR)
    s.t(380,320,"父母其顺矣乎：教令行于家",8.0,INK)
    s.t(380,352,"这一失，我怪的是靶还是自己",7.8,BR)
    s.save("lj2361a-fan-qiu")

def a2362():
    s=S(); head(s,"看不见的东西，一样都没漏掉","鬼神之为德，体物而不可遗")
    for i in range(6):
        x=90+i*116
        s.p("M%d,136 L%d,196"%((x,x)),LG,1.0,dash="2,5")
    s.t(380,222,"视之弗见，听之弗闻",8.2,INK)
    s.t(380,248,"体物而不可遗：万物皆以鬼神之气生",8.0,BR)
    s.ln(70,268,690,268,LINE,1.0,"5,4")
    s.t(380,292,"齐明盛服，以承祭祀",8.0,INK)
    s.t(380,318,"洋洋乎如在其上，如在其左右",8.2,LG)
    s.t(380,346,"夫微之显，诚之不可掩，如此夫",8.8,BR)
    s.save("lj2362a-ti-wu")

def a2363():
    s=S(); head(s,"天道只是把你的本加厚一层","大德必得其位，因其材而笃")
    for i,(a,) in enumerate((("位",),("禄",),("名",),("寿",))):
        x=70+i*150
        s.rc(x,94,120,46,BR,1.2); s.t(x+60,122,a,10.0,BR)
    s.t(380,166,"大德必得此四者",7.8,LG)
    s.ln(70,184,690,184,LINE,1.0,"5,4")
    s.p("M240,300 L240,208",BR,1.6); s.arr(240,208,240,198,BR,1.0)
    s.p("M240,300 L240,344",LG,1.6); s.arr(240,344,240,352,LG,1.0)
    s.ln(210,300,270,300,INK,1.2)
    s.t(150,204,"栽者培之",7.4,BR); s.t(150,224,"善者厚其福",6.8,LG)
    s.t(150,344,"倾者覆之",7.4,LG); s.t(150,364,"恶者厚其毒",6.8,LG)
    s.t(500,246,"天生物，必因其材而笃焉",8.2,INK)
    s.t(500,276,"不平均地给，各因其质性而加厚",7.4,BR)
    s.t(500,306,"天道只是把你自己的本加厚一层",7.4,LG)
    s.t(500,340,"我在培自己的材，还是等天掉下来",7.4,BR)
    s.save("lj2363a-yin-cai")

def a2364():
    s=S(); head(s,"上一代做出来，下一代接住","无忧者其唯文王乎")
    for i,(a,b) in enumerate((("王季","父·作之"),("文王","述而兼作"),("武王","子·述之"))):
        x=90+i*200
        s.rc(x,100,160,70,BR if i==1 else LG,1.2 if i==1 else 1.0)
        s.t(x+80,128,a,8.6,INK); s.t(x+80,150,b,6.6,LG)
        if i<2: s.arr(x+164,135,x+192,135,BR,0.9)
    s.t(380,196,"父子相成，唯有文王",7.8,BR)
    s.ln(70,214,690,214,LINE,1.0,"5,4")
    s.t(380,238,"葬以死者之爵，祭以生者之禄",8.4,INK)
    s.t(380,264,"父为大夫子为士：葬以大夫，祭以士",7.2,LG)
    s.t(380,288,"父为士子为大夫：葬以士，祭以大夫",7.2,LG)
    s.t(380,314,"让每一代都能用自己的俸禄祭自己的先人",7.6,BR)
    s.t(380,342,"父母之丧，无贵贱一也",8.2,BR)
    s.t(380,370,"上一代作的，我接住了吗",7.6,BR)
    s.save("lj2364a-fu-zuo")

def a2365():
    s=S(); head(s,"事是照着做，志是接着想","武王周公其达孝矣")
    s.rc(70,92,190,64,BR,1.3); s.t(165,116,"继人之志",8.2,INK); s.t(165,138,"接着想",6.6,BR)
    s.rc(280,92,190,64,LG,1.0); s.t(375,116,"述人之事",8.2,INK); s.t(375,138,"照着做",6.6,LG)
    s.rc(490,92,200,64,LG,1.0); s.t(590,116,"达孝",9.0,OCH); s.t(590,138,"孝之至也",6.6,LG)
    s.ln(70,176,690,176,LINE,1.0,"5,4")
    for i,t in enumerate(("序昭穆","序爵","序事","旅酬","燕毛")):
        x=50+i*136
        s.rc(x,194,120,40,LG,0.8); s.t(x+60,218,t,7.0,INK)
    s.t(380,254,"分父子·分贵贱·分贤能·恩逮贱·年有序",7.4,LG)
    s.t(380,282,"事死如事生，事亡如事存",8.2,BR)
    s.t(380,310,"明乎郊社之礼、禘尝之义",7.8,INK)
    s.t(380,338,"治国其如示诸掌乎",8.6,BR)
    s.t(380,368,"我要继的是哪一条志",7.6,BR)
    s.save("lj2365a-da-xiao")

def a2366():
    s=S(); head(s,"制度不会自己跑，得有人跑起来","哀公问政：为政在人")
    s.t(380,110,"为政在人",9.2,BR)
    s.arr(380,122,380,144,BR,1.0)
    s.t(380,164,"取人以身",8.4,INK)
    s.arr(380,176,380,198,BR,1.0)
    s.t(380,218,"修身以道",8.4,INK)
    s.arr(380,230,380,252,BR,1.0)
    s.t(380,272,"修道以仁",8.8,BR)
    s.ln(70,290,690,290,LINE,1.0,"5,4")
    s.t(380,314,"达道五：君臣·父子·夫妇·昆弟·朋友",7.6,INK)
    s.t(380,340,"达德三：知·仁·勇；行之者一",7.8,INK)
    s.t(380,366,"生知学知困知，及其知之一也",7.4,LG)
    s.save("lj2366a-wei-zheng")

for f in (a2359,a2360,a2361,a2362,a2363,a2364,a2365,a2366): f()
print("story done")
