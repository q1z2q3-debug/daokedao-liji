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

def a2327():
    s=S(); head(s,"君子之道，辟则坊与","堤防的是民所不足")
    s.ln(60,236,700,236,INK,1.6)
    s.p("M110,236 L142,150 L184,150 L216,236 Z",BR,1.3)
    s.p("M420,236 L452,110 L494,110 L526,236 Z",BR,1.3)
    s.ln(60,190,110,190,BR,1.0,"5,3"); s.ln(216,190,420,190,BR,1.0,"5,3"); s.ln(526,190,700,190,BR,1.0,"5,3")
    s.t(80,182,"水位",7.0,BR,anchor='start'); s.t(300,182,"水",8.2,LG); s.t(640,182,"水",8.2,LG)
    s.t(160,206,"小坊",6.8,LG); s.t(473,166,"大坊",6.8,OCH)
    s.t(380,258,"坊民之所不足（仁义）",7.8,BR)
    s.ln(60,276,700,276,LINE,1.0,"5,4")
    s.t(380,300,"民犹逾之",9.6,BR)
    s.t(380,326,"礼以坊德　刑以坊淫　命以坊欲",8.6,INK)
    s.t(380,352,"禁令严尚且不能止，何况不设禁",7.8,LG)
    s.t(380,380,"我设的这条规矩，是在筑墙还是在筑堤",7.8,BR)
    s.save("lj2327a-fang-yu")

def a2328():
    s=S(); head(s,"给富与贵各设一个刻度","因人之情而为之节文")
    s.rc(70,96,170,44,LG,1.0); s.t(155,124,"贫 → 约 → 盗",8.4,INK)
    s.rc(270,96,170,44,LG,1.0); s.t(355,124,"富 → 骄 → 乱",8.4,INK)
    s.t(220,158,"两端皆失道",7.6,BR)
    s.ln(70,176,690,176,LINE,1.0,"5,4")
    for i,(a,b) in enumerate((("富不足以骄","给富设限"),("贫不至约","给贫兜底"),("贵不慊於上","给贵定级"))):
        x=64+i*216
        s.rc(x,192,190,52,BR,1.2); s.t(x+95,214,a,8.2,INK); s.t(x+95,234,b,7.0,LG)
    s.t(380,272,"不是均贫富，是给两端各一个「不至于」",8.2,BR)
    s.t(380,300,"居室、丈尺、俎豆、衣服，皆有法度",7.6,LG)
    s.t(380,330,"制富贵，兼制贫贱",8.6,INK)
    s.t(380,362,"我这条线，划在「不至于」上，还是「不许」上",7.6,BR)
    s.save("lj2328a-zhi-fu-gui")

def a2329():
    s=S(); head(s,"天下其几矣","三件逆着人性的难事")
    for i,(a,b) in enumerate((("贫而好乐","能乐人"),("富而好礼","不骄"),("众而以宁","族众不乱"))):
        x=64+i*216
        s.rc(x,96,190,64,LG,1.1); s.t(x+95,126,a,8.6,INK); s.t(x+95,148,b,7.2,LG)
    s.t(380,184,"天下能有几个",8.6,OCH)
    s.ln(70,200,690,200,LINE,1.0,"5,4")
    for i,(a,b) in enumerate((("制国不过千乘","诸侯"),("都成不过百雉","都城"),("家富不过百乘","卿大夫"))):
        x=64+i*216
        s.rc(x,214,190,50,LG,0.9); s.t(x+95,236,a,7.8,INK); s.t(x+95,254,b,6.8,BR)
    s.t(380,286,"三个数字，把上限钉住",8.4,BR)
    s.t(380,314,"制度的功用：让稀少的事不至于绝迹",8.2,LG)
    s.t(380,342,"以此坊民，诸侯犹有畔者",8.0,INK)
    s.t(380,370,"我这边最容易崩的是贫、是富，还是人多",7.8,BR)
    s.save("lj2329a-san-nan")

def a2330():
    s=S(); head(s,"章疑、别微","把说不清的地方说清")
    s.rc(60,94,200,50,BR,1.2); s.t(160,124,"章疑：是非不决",7.8,INK)
    s.rc(280,94,200,50,BR,1.2); s.t(380,124,"别微：幽隐不著",7.8,INK)
    s.rc(500,94,200,50,LG,1.0); s.t(600,124,"为民之坊",7.8,LG)
    s.t(380,166,"贵贱有等　衣服有别　朝廷有位",8.2,INK)
    s.ln(70,186,690,186,LINE,1.0,"5,4")
    for i,(a,b) in enumerate((("天","无二日"),("土","无二王"),("家","无二主"),("尊","无二上"))):
        x=64+i*162
        s.rc(x,200,148,44,LG,0.9); s.t(x+74,228,a+b,8.2,INK)
    s.t(380,268,"示民有君臣之别",8.6,BR)
    s.t(380,296,"《春秋》不称楚、越之王丧：一字之防",7.8,INK)
    s.t(380,324,"君不称天，大夫不称君，恐民之惑",7.6,LG)
    s.t(380,356,"我这一摊，谁是那个「二」",8.0,BR)
    s.save("lj2330a-zhang-yi")

def a2331():
    s=S(); head(s,"避嫌与辞让","同姓不同车，辞贵不辞贱")
    s.rc(64,96,290,74,LG,1.1); s.t(209,120,"君不与同姓同车",7.8,INK)
    s.t(209,142,"与异姓同车不同服",7.4,LG); s.t(209,162,"示民不嫌",7.2,BR)
    s.rc(406,96,290,74,BR,1.2); s.t(551,120,"君子辞贵不辞贱",7.8,INK)
    s.t(551,142,"辞富不辞贫",7.4,LG); s.t(551,162,"则乱益亡",7.2,BR)
    s.t(380,196,"避：替对方省去猜测",8.0,LG)
    s.ln(70,214,690,214,LINE,1.0,"5,4")
    s.t(380,240,"与其使食浮於人，宁使人浮於食",9.2,INK)
    s.t(380,268,"禄胜己则近贪，己胜禄则近廉",8.2,BR)
    s.t(380,296,"宁可吃亏，不可多吃",8.8,BR)
    s.t(380,326,"民犹得同姓以弑其君",7.6,LG)
    s.t(380,358,"我这位置，比我的本事高，还是低",7.8,BR)
    s.save("lj2331a-ci-rang")

def a2332():
    s=S(); head(s,"让是主动拿那份差的","觞酒豆肉，让而受恶")
    for i,(a,b) in enumerate((("觞酒豆肉","受恶（薄的）"),("衽席之上","坐下（卑的）"),("朝廷之位","就贱（低的）"))):
        y=92+i*54
        s.rc(64,y,220,42,LG,1.0); s.t(174,y+26,a,8.2,INK)
        s.arr(290,y+21,330,y+21,BR,0.9)
        s.rc(334,y,180,42,BR,1.2); s.t(424,y+26,b,7.6,BR)
        s.t(540,y+26,"民犹犯之",7.4,OCH,anchor='start')
    s.ln(70,258,690,258,LINE,1.0,"5,4")
    s.t(380,284,"贵人而贱己，先人而后己",9.0,INK)
    s.t(380,312,"称人之君曰君，自称其君曰寡君",7.8,LG)
    s.t(380,340,"让进入语言，才算进入骨子",8.4,BR)
    s.t(380,368,"这一杯，我拿的是厚的还是薄的",8.0,BR)
    s.save("lj2332a-shou-e")

def a2333():
    s=S(); head(s,"分东西时先想到不在的人","利禄先死者而后生者")
    s.rc(70,96,120,50,LG,1.0); s.t(130,126,"死者",8.2,INK)
    s.rc(70,164,120,50,LG,1.0); s.t(130,194,"生者",8.2,INK)
    s.arr(196,121,240,121,BR,1.0); s.arr(196,189,240,189,LINE,0.9)
    s.t(214,110,"先",7.0,BR); s.t(214,208,"后",7.0,LG)
    s.rc(244,110,180,96,LG,1.1); s.t(334,140,"不偝",8.6,INK)
    s.t(334,164,"可以托",8.6,INK); s.t(334,188,"对死者不苟且，对生者才有信",7.0,LG)
    s.rc(456,110,240,96,LG,1.1); s.t(576,140,"先君之思",8.0,INK)
    s.t(576,164,"以畜寡人（定姜之诗）",7.2,LG)
    s.t(576,188,"被亏待者仍教人思先君",7.0,BR)
    s.ln(70,228,690,228,LINE,1.0,"5,4")
    s.t(380,254,"分东西的次序，就是一国的良心次序",8.8,BR)
    s.t(380,282,"民犹偝死而号无告",8.0,INK)
    s.t(380,310,"坊到极处，仍有不告之冤",7.8,LG)
    s.t(380,344,"分东西的时候，我先想到谁",8.0,BR)
    s.save("lj2333a-bu-bei")

def a2334():
    s=S(); head(s,"把什么排第一","贵人而贱禄，上酌民言")
    s.rc(64,96,290,64,LG,1.1); s.t(209,122,"贵人而贱禄",8.2,INK)
    s.t(209,144,"尚技而贱车",8.2,INK)
    s.rc(406,96,290,64,BR,1.2); s.t(551,122,"上酌民言",8.2,INK)
    s.t(551,144,"则下天上施",7.6,BR)
    s.t(209,184,"民兴让、兴艺",7.4,LG); s.t(551,184,"民报礼重",7.4,LG)
    s.ln(70,202,690,202,LINE,1.0,"5,4")
    s.t(380,228,"上不酌民言则犯，下不天上施则乱",8.4,INK)
    s.t(380,256,"君子约言，小人先言",8.2,LG)
    s.t(380,284,"先民有言，询于刍荛",9.0,BR)
    s.t(380,312,"连割草打柴的人都要问",7.8,LG)
    s.t(380,344,"贵禄则民争，贵德则民让",8.2,BR)
    s.t(380,372,"我把什么排在第一，队伍就往哪儿长",7.8,BR)
    s.save("lj2334a-gui-ren")

for f in (a2327,a2328,a2329,a2330,a2331,a2332,a2333,a2334): f()
print("story done")
