# -*- coding: utf-8 -*-
import os, sys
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
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s,t1,t2): s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2401():
    s=S(); head(s,"仁立样子，义下刀，报续往来","仁者天下之表也，义者天下之制也，报者天下之利也")
    items=[("仁","天下 之 表","样子"),("义","天下 之 制","刀"),("报","天下 之 利","往来")]
    for i,(a,b,c) in enumerate(items):
        x=70+i*212
        s.rc(x,92,180,64,LG,1.0)
        s.t(x+90,118,a,10.6,BR); s.t(x+90,140,b,7.2,INK)
        s.t(x+90,176,c,7.4,LG)
    s.ln(70,196,690,196,LINE,1.0,"5,4")
    s.t(380,220,"缺一样都不成",8.0,BR)
    s.t(380,246,"只有仁则滥，只有义则离，无报则人情断",7.2,LG)
    s.t(380,274,"以德报德，民有所劝；以怨报怨，民有所惩",7.2,INK)
    s.t(380,302,"民非后，无能胥以宁；后非民，无以辟四方",7.2,INK)
    s.t(380,332,"君民互相报答，谁也不是单方面的恩主",7.0,LG)
    s.save("lj2401a-ren-biao")

def a2402():
    s=S(); head(s,"知道自己量在哪儿，才知道往哪儿长","仁有数，义有长短小大")
    s.t(190,110,"性　仁",8.8,BR); s.t(190,140,"国祚久远　覆养广多",6.8,LG)
    s.t(570,110,"取　仁",8.8,INK); s.t(570,140,"世位浅促　所施狭近",6.8,LG)
    s.ln(330,92,330,152,OCH,1.4)
    s.ln(36,168,724,168,LINE,1.0,"5,4")
    s.t(380,194,"中心憯怛，爱人之仁也",7.8,BR)
    s.t(380,220,"率法而强之，资仁者也",7.8,INK)
    s.t(380,248,"丰水有芑／诒厥孙谋 —— 数世之仁",7.4,LG)
    s.t(380,276,"我今不阅，皇恤我后 —— 终身之仁",7.4,LG)
    s.t(380,306,"两首《诗》，两个尺寸",7.2,BR)
    s.t(380,340,"我的仁，量到哪儿",7.8,BR)
    s.save("lj2402a-ren-shu")

def a2403():
    s=S(); head(s,"走不到头，但可以不回头","仁之为器重，其为道远")
    s.rc(60,94,120,120,LG,1.0); s.t(120,150,"重",11,BR); s.t(120,176,"莫能胜",6.8,LG)
    s.p("M220,160 L560,160",BR,1.1,"6,4"); s.p("M560,160 L548,152 M560,160 L548,168",BR,1.1)
    s.t(390,150,"道远　莫能致",7.0,LG)
    s.rc(580,94,120,120,LG,1.0); s.t(640,150,"远",11,INK); s.t(640,176,"莫能致",6.8,LG)
    s.ln(36,240,724,240,LINE,1.0,"5,4")
    s.t(380,264,"以义度人，则难为人",7.8,INK)
    s.t(380,290,"以人望人，则贤者可知已矣",7.8,BR)
    s.t(380,316,"乡道而行，中道而废",7.0,LG)
    s.t(380,344,"俛焉日有孳孳，毙而后已",7.4,BR)
    s.save("lj2403a-qi-zhong")

def a2404():
    s=S(); head(s,"站在位上而不像位上的人","仁之难成久矣，惟君子能之")
    for i,(a) in enumerate(["服","容","辞","德","行"]):
        y=82+i*44
        s.rc(120,y,150,32,LG,1.0); s.t(195,y+21,a,8.6,INK)
        if i<4: s.t(300,y+21,"›",9,LG)
    s.t(520,100,"穿得起这身衣",7.4,LG)
    s.t(520,126,"说不出话，耻",7.4,BR)
    s.t(520,152,"心里没货，耻",7.4,BR)
    s.t(520,178,"手不做，耻",7.4,BR)
    s.t(520,214,"一层虚，整条垮",7.6,INK)
    s.ln(36,304,724,304,LINE,1.0,"5,4")
    s.t(380,328,"不以其所能者病人，不以人之所不能者愧人",7.2,INK)
    s.t(380,354,"圣人之制行也，不制以己",7.6,BR)
    s.save("lj2404a-ren-nan-cheng")

def a2405():
    s=S(); head(s,"功劳不是资格","君子之所谓义者，贵贱皆有事于天下")
    s.t(380,96,"天子亲耕 → 粢盛秬鬯以事上帝",7.6,LG)
    s.t(380,120,"诸侯勤以辅事于天子",7.6,LG)
    s.t(380,146,"贵贱皆有事：无事而居位食禄，不义而富且贵",7.2,BR)
    s.ln(36,166,724,166,LINE,1.0,"5,4")
    s.rc(280,182,200,48,LG,1.1); s.t(380,212,"虽有庇民之大德",7.6,INK)
    s.t(380,250,"↓",10,BR)
    s.rc(280,260,200,44,BR,1.2); s.t(380,288,"不敢有君民之心",7.8,BR)
    s.t(160,250,"功劳",7.4,LG); s.t(600,288,"不是资格",7.4,LG)
    s.ln(36,320,724,320,LINE,1.0,"5,4")
    s.t(380,344,"得之自是，不得自是，以听天命",7.6,BR)
    s.save("lj2405a-gui-jian")

def a2406():
    s=S(); head(s,"把过火的那一头，用另一头收住","凯以强教之，弟以说安之")
    rows=[("乐","毋荒"),("有礼","亲"),("威庄","安"),("孝慈","敬")]
    for i,(a,b) in enumerate(rows):
        y=84+i*40
        s.rc(200,y,130,30,LG,1.0); s.t(265,y+20,a,8.0,INK)
        s.t(360,y+20,"而",8.6,OCH)
        s.rc(430,y,130,30,BR,1.0); s.t(495,y+20,b,8.0,BR)
    s.t(380,264,"乐失于荒，礼失于疏，庄失于惧，慈失于轻",7.0,LG)
    s.t(380,292,"使民有父之尊，有母之亲",8.0,BR)
    s.t(380,320,"两样都在，才算父母",7.4,LG)
    s.t(380,352,"我是不是只剩一样",7.8,BR)
    s.save("lj2406a-kai-yi")

def a2407():
    s=S(); head(s,"能亲近的必不庄严","母亲而不尊，父尊而不亲")
    s.t(190,92,"母",9.6,INK); s.t(190,114,"贤则亲，无能则怜",6.8,LG); s.t(190,134,"亲而不尊",8.2,BR)
    s.t(570,92,"父",9.6,INK); s.t(570,114,"亲贤而下无能",6.8,LG); s.t(570,134,"尊而不亲",8.2,BR)
    s.ln(330,80,330,144,OCH,1.4)
    s.ln(36,158,724,158,LINE,1.0,"5,4")
    pairs=[("水","亲而不尊"),("火","尊而不亲"),("土","亲而不尊"),("天","尊而不亲"),("命","亲而不尊"),("鬼","尊而不亲")]
    for i,(a,b) in enumerate(pairs):
        x=40+i*118
        s.rc(x,176,104,44,LG,1.0); s.t(x+52,196,a,8.6,INK); s.t(x+52,212,b,6.4,LG)
    s.t(380,248,"能亲近的必不庄严，能庄严的必不亲近",7.6,BR)
    s.t(380,276,"仪表，就是替「亲」补上「尊」的那一层",7.4,LG)
    s.t(380,308,"父立于义，母以恩爱",7.2,LG)
    s.t(380,344,"我给的，是亲还是尊",7.8,BR)
    s.save("lj2407a-qin-zun")

for f in (a2401,a2402,a2403,a2404,a2405,a2406,a2407): f()
print("story done")
