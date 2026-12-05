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

def a2343():
    s=S(); head(s,"这不是规矩，是不忍","升自客阶，受吊於宾位")
    s.rc(120,96,200,150,LG,1.2)
    s.ln(220,96,220,246,LINE,0.9,"3,3")
    s.t(170,130,"阼阶（父位）",7.2,OCH); s.t(270,130,"客阶（宾位）",7.2,BR)
    s.t(170,190,"不敢由",7.0,LG); s.t(270,190,"由此升",7.6,BR)
    s.t(220,282,"既葬矣，犹不由阼阶",8.2,INK)
    s.ln(70,300,690,300,LINE,1.0,"5,4")
    s.t(380,326,"不忍即父位也",9.2,BR)
    s.t(380,354,"未没丧，不称君：示民不争",7.8,LG)
    s.t(380,382,"那个位子，我是不是坐得太早了",7.8,BR)
    s.save("lj2343a-ke-jie")

def a2344():
    s=S(); head(s,"不把自己摆成第二个中心","孝以事君，弟以事长，示民不贰")
    for i,(a,b) in enumerate((("不谋仕","不争先"),("不专其身","身统於亲"),("不私其财","财统於亲"),("不专其室","君升阼阶"))):
        x=60+(i%2)*330; y=96+(i//2)*72
        s.rc(x,y,300,56,LG if i<2 else BR,1.0); s.t(x+150,y+24,a,8.0,INK); s.t(x+150,y+44,b,6.8,LG)
    s.ln(70,250,690,250,LINE,1.0,"5,4")
    s.t(380,276,"贰者，并列为二也",8.8,BR)
    s.t(380,304,"一切僭越都从「我也是中心」开始",8.2,LG)
    s.t(380,332,"丧父三年，丧君三年，示民不疑",7.6,INK)
    s.t(380,364,"我有没有把自己摆成第二个中心",8.0,BR)
    s.save("lj2344a-bu-er")

def a2345():
    s=S(); head(s,"先把事做了，再谈所得","礼之先币帛也")
    s.rc(80,100,180,54,LG,1.0); s.t(170,132,"贽（表敬）",8.2,INK)
    s.arr(266,127,306,127,BR,1.0)
    s.rc(310,100,180,54,BR,1.2); s.t(400,132,"币帛（表好）",8.2,BR)
    s.t(400,176,"先事而后禄",8.8,INK)
    s.t(400,200,"次序一倒，教出来的就是只问价的人",7.6,LG)
    s.ln(70,220,690,220,LINE,1.0,"5,4")
    s.t(380,246,"先财后礼则民利，无辞行情则民争",8.2,INK)
    s.t(380,274,"不能亲见，则不视其馈",8.0,LG)
    s.t(380,302,"不耕获，不菑畬，凶",9.0,BR)
    s.t(380,330,"没种就想收，占卜的结论是凶",8.0,LG)
    s.t(380,362,"我是先做事，还是先问价",8.0,BR)
    s.save("lj2345a-xian-shi")

def a2346():
    s=S(); head(s,"留一点在田里，给拣拾的人","君子不尽利，以遗民")
    s.ln(80,206,690,206,INK,1.4)
    for i in range(9):
        x=110+i*66
        s.ln(x,206,x,182,BR,1.0)
        s.ln(x-5,190,x,176,BR,0.9); s.ln(x+5,190,x,176,BR,0.9)
    s.ln(360,206,360,196,BR,1.0); s.ln(392,206,392,196,BR,1.0)
    s.t(200,228,"遗秉（留下的禾把）",7.0,LG)
    s.t(376,228,"不敛穧",6.8,LG)
    s.t(560,228,"伊寡妇之利",8.0,BR)
    s.ln(70,248,690,248,LINE,1.0,"5,4")
    s.t(380,274,"仕则不稼，田则不渔，食时不力珍",8.0,INK)
    s.t(380,302,"采葑采菲，无以下体：取叶不拔根",7.8,LG)
    s.t(380,330,"不尽利，是中国式的节制经济学",8.6,BR)
    s.t(380,362,"我这一行，有没有给别人留一口",8.0,BR)
    s.save("lj2346a-bu-jin-li")

def a2347():
    s=S(); head(s,"把界线画到让人不必猜","男女无媒不交，无币不相见")
    for i,(a,b) in enumerate((("无媒","不交"),("无币","不见"))):
        x=140+i*200
        s.rc(x,100,170,60,LG,1.1,dash="4,3"); s.t(x+85,128,a,8.6,INK); s.t(x+85,150,b,7.4,OCH)
    s.rc(560,100,150,60,BR,1.4); s.t(635,128,"使民无嫌",8.2,BR); s.t(635,150,"去嫌疑",7.0,LG)
    s.ln(70,190,690,190,LINE,1.0,"5,4")
    s.t(380,216,"夫礼，坊民所淫，章民之别，以为民纪",8.2,INK)
    s.t(380,244,"伐柯如之何？匪斧不克",8.6,BR)
    s.t(380,272,"取妻如之何？匪媒不得",8.6,BR)
    s.t(380,300,"艺麻如之何？横从其亩",7.8,LG)
    s.t(380,328,"砍个斧柄都要靠斧子，娶妻怎能不靠媒",7.8,LG)
    s.t(380,360,"我这条界线，画得让人要不要猜",8.0,BR)
    s.save("lj2347a-mei-bi")

def a2348():
    s=S(); head(s,"亲上加亲，别就薄了","取妻不取同姓，以厚别也")
    s.rc(80,100,220,56,LG,1.0); s.t(190,124,"同姓",8.6,INK); s.t(190,144,"不取",7.6,BR)
    s.rc(80,180,220,56,LG,1.0); s.t(190,204,"不知姓",8.6,INK); s.t(190,224,"则卜之",7.6,BR)
    s.rc(360,100,300,136,BR,1.2); s.t(510,126,"《鲁春秋》之讳",8.4,INK)
    s.t(510,152,"去夫人之姓，曰「吴」",7.4,LG)
    s.t(510,176,"其死，曰「孟子卒」",7.4,LG)
    s.t(510,204,"为避一个姓，史书绕过一个大弯",6.8,BR)
    s.ln(70,262,690,262,LINE,1.0,"5,4")
    s.t(380,288,"厚，犹远也：别要厚，就是要拉开距离",8.4,BR)
    s.t(380,316,"同姓不婚的理据是「别」，不是别的",8.0,LG)
    s.t(380,348,"我这一门亲，是不是亲上加亲",8.0,BR)
    s.save("lj2348a-tong-xing")

def a2349():
    s=S(); head(s,"不给嫌疑留位置","非祭，男女不交爵")
    s.rc(70,100,200,56,LG,1.0); s.t(170,124,"非祭",8.6,OCH); s.t(170,144,"不交爵",7.6,BR)
    s.rc(70,180,200,56,LG,1.0); s.t(170,204,"祭时",8.6,INK); s.t(170,224,"可交爵",7.6,BR)
    s.rc(310,100,180,56,BR,1.3); s.t(400,124,"阳侯杀缪侯",7.8,INK); s.t(400,144,"窃其夫人",7.2,BR)
    s.arr(400,160,400,190,BR,0.8)
    s.rc(310,194,180,56,LG,1.0); s.t(400,218,"大飨废夫人之礼",7.4,INK); s.t(400,238,"一次惨案改一条礼",6.6,LG)
    s.rc(530,100,180,150,LG,1.0); s.t(620,126,"交友之防",8.0,INK)
    s.t(620,152,"寡妇之子",7.0,LG); s.t(620,172,"无见不友",7.0,LG)
    s.t(620,198,"主人不在",7.0,LG); s.t(620,218,"非大故不入其门",7.0,LG)
    s.ln(70,272,690,272,LINE,1.0,"5,4")
    s.t(380,298,"界线不是不信人，是不给嫌疑留位置",8.6,BR)
    s.t(380,326,"防嫌的最高技术，是根本不去",8.0,LG)
    s.t(380,358,"这个场合，我该不该到场",8.0,BR)
    s.save("lj2349a-bu-jiao-jue")

def a2350():
    s=S(); head(s,"先远而后亲","远色为民纪，昏礼婿亲迎")
    for i,(a,) in enumerate((("不渔色",),("授受不亲",),("不同席而坐",),("寡妇不夜哭",),("问疾不问疾",))):
        x=60+i*128
        s.rc(x,96,116,46,LG,0.9); s.t(x+58,124,a,6.8,INK)
    s.t(380,166,"远：把距离守住",8.2,BR)
    s.ln(70,184,690,184,LINE,1.0,"5,4")
    s.rc(120,200,200,60,BR,1.3); s.t(220,226,"婿亲迎",8.6,INK); s.t(220,246,"舅姑授女",7.2,LG)
    s.arr(330,230,390,230,BR,1.0)
    s.rc(394,200,246,60,LG,1.1); s.t(517,226,"父戒：夙夜无违命",7.0,INK); s.t(517,246,"母戒：毋违宫事",7.0,INK)
    s.t(380,292,"先远后亲：界线立住，亲才是亲",8.8,BR)
    s.t(380,320,"三十九章始于堤防，终于婚成",8.2,LG)
    s.t(380,348,"民犹有不至者——与首章「民犹逾之」相应",7.4,LG)
    s.t(380,378,"我该近的时候近了吗，该远的时候远了吗",7.8,BR)
    s.save("lj2350a-qin-ying")

for f in (a2343,a2344,a2345,a2346,a2347,a2348,a2349,a2350): f()
print("story done")
