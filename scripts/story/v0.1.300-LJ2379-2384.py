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

def a2379():
    s=S(); head(s,"不是强度，是持续","故至诚无息：不息则久，久则徵")
    steps=["无息","久","徵","悠远","博厚","高明"]
    for i,t in enumerate(steps):
        x=40+i*122
        s.rc(x,92,100,48,BR if i==0 else LG,1.3 if i==0 else 1.0)
        s.t(x+50,122,t,8.4,BR if i==0 else INK)
        if i<5: s.t(x+108,122,"›",9,LG)
    s.t(380,168,"博厚所以载物，高明所以覆物，悠久所以成物",7.2,LG)
    s.t(380,192,"配地　配天　无疆",8.0,OCH)
    s.ln(70,210,690,210,LINE,1.0,"5,4")
    s.t(380,234,"不见而章，不动而变，无为而成",8.4,BR)
    s.t(380,260,"真正不息的人，外面看不出他在用力",7.4,LG)
    s.t(380,288,"其为物不贰，则其生物不测",7.8,INK)
    s.t(380,316,"只此一件不肯分心，所以生出无数",7.2,LG)
    s.t(380,352,"我这件事，停过没有",7.8,BR)
    s.save("lj2379a-zhi-cheng-wu-xi")

def a2380():
    s=S(); head(s,"所有的大，都是从一点点攒起来的","今夫天，斯昭昭之多")
    pairs=[("天","昭昭之多","及其无穷","日月星辰系焉"),("地","一撮土之多","及其广厚","载华岳而不重"),("山","一拳石之多","及其广大","草木生，宝藏兴"),("水","一勺之多","及其不测","蛟龙鱼鳖生焉")]
    for i,(a,b,m,c) in enumerate(pairs):
        y=84+i*58
        s.t(80,y+20,a,9.4,BR)
        s.rc(120,y,116,30,LG,1.0); s.t(178,y+20,b,7.2,INK)
        s.t(272,y+20,m,7.4,OCH)
        s.t(316,y+20,"›",9,LG)
        s.t(420,y+20,c,7.6,INK)
    s.ln(70,330,690,330,LINE,1.0,"5,4")
    s.t(380,352,"纯亦不已：纯就是不停",8.2,BR)
    s.save("lj2380a-zhao-zhao")

def a2381():
    s=S(); head(s,"礼条条俱在，可它自己不会走","大哉圣人之道")
    s.t(380,104,"洋洋乎发育万物",9.0,BR); s.t(380,128,"峻极于天",8.0,INK)
    s.t(380,156,"优优大哉：礼仪三百，威仪三千",8.0,INK)
    s.ln(70,176,690,176,LINE,1.0,"5,4")
    s.rc(250,196,260,44,BR,1.3); s.t(380,224,"待其人然后行",9.2,BR)
    s.t(380,266,"苟不至德，至道不凝焉",9.0,OCH)
    s.t(380,292,"凝，成也：散着不为无，聚起来才成",7.4,LG)
    s.t(380,320,"德不到，道就像水气散着，聚不成一滴",7.2,LG)
    s.t(380,356,"我凝得住吗",7.8,BR)
    s.save("lj2381a-da-zai")

def a2382():
    s=S(); head(s,"高处要站得住，低处要扎得深","尊德性而道问学")
    pairs=[("尊德性","道问学"),("致广大","尽精微"),("极高明","道中庸"),("温故","知新"),("敦厚","崇礼")]
    for i,(a,b) in enumerate(pairs):
        y=86+i*50
        s.rc(96,y,220,34,BR,1.0); s.t(206,y+22,a,7.8,INK)
        s.t(380,y+22,"而",7.6,OCH)
        s.rc(444,y,220,34,LG,1.0); s.t(554,y+22,b,7.8,INK)
    s.ln(70,336,690,336,LINE,1.0,"5,4")
    s.t(380,358,"五副担子，两头都要挑",8.0,BR)
    s.save("lj2382a-zun-de-xing")

def a2383():
    s=S(); head(s,"能说时把话说足，不能说时把嘴闭住","是故居上不骄，为下不倍")
    s.t(190,112,"国有道",8.4,INK); s.t(190,136,"其言足以兴",9.0,BR)
    s.t(570,112,"国无道",8.4,INK); s.t(570,136,"其默足以容",9.0,BR)
    s.ln(70,158,690,158,LINE,1.0,"5,4")
    s.t(380,184,"同一副本事，两种用法",7.8,LG)
    s.t(380,212,"居上不骄，为下不倍",8.2,INK)
    s.t(380,242,"既明且哲，以保其身",9.0,OCH)
    s.t(380,270,"明哲保身，原意不是滑头",7.4,LG)
    s.t(380,298,"看得清事理，才谈得上保全",7.2,LG)
    s.t(380,336,"这时候该说，还是该默",7.8,BR)
    s.save("lj2383a-ju-shang")

def a2384():
    s=S(); head(s,"两句话，把天下的妄人全挡住了","非天子不议礼，不制度，不考文")
    s.rc(60,88,290,58,BR,1.2); s.t(205,110,"虽有其位",8.6,BR); s.t(205,132,"苟无其德：不敢作",7.0,LG)
    s.rc(410,88,290,58,LG,1.1); s.t(555,110,"虽有其德",8.6,BR); s.t(555,132,"苟无其位：亦不敢作",7.0,LG)
    s.t(380,170,"作礼乐者，必圣人在天子之位",7.8,OCH)
    s.ln(70,188,690,188,LINE,1.0,"5,4")
    s.t(380,212,"愚而好自用，贱而好自专",7.8,INK)
    s.t(380,238,"晓一孔之人：通一个孔，以为通了全部",7.2,LG)
    s.t(380,266,"车同轨，书同文，行同伦",7.8,INK)
    s.t(380,294,"孔子自己，正是有德无位的那一个",7.4,BR)
    s.t(380,332,"我有没有位，有没有德",7.8,BR)
    s.save("lj2384a-yu-er")

for f in (a2379,a2380,a2381,a2382,a2383,a2384): f()
print("story done")
