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
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s,t1,t2): s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2408():
    s=S(); head(s,"一种政教的长处，往往就是它衰败时的病","夏道尊命：亲而不尊")
    s.rc(70,90,240,54,LG,1.0); s.t(190,112,"尊命",9.0,BR); s.t(190,132,"重四时政令",6.8,LG)
    s.rc(450,90,240,54,LG,1.0); s.t(570,112,"远之",9.0,INK); s.t(570,132,"宗庙在外，人在门里",6.8,LG)
    s.t(380,170,"先禄后威，先赏后罚 → 亲而不尊",7.8,BR)
    s.ln(70,188,690,188,LINE,1.0,"5,4")
    s.t(380,212,"其民之敝",8.0,INK)
    s.t(380,240,"蠢而愚　不知避刑",7.4,LG)
    s.t(380,266,"乔而野　骄纵粗朴",7.4,LG)
    s.t(380,292,"朴而不文　没有文饰",7.4,LG)
    s.t(380,322,"三样都不是恶，是长处的余温",7.2,BR)
    s.t(380,352,"我这套宽，衰了会变成什么",7.4,LG)
    s.save("lj2408a-xia-dao")

def a2409():
    s=S(); head(s,"一个不知躲，一个只会躲","殷人尊神：尊而不亲")
    s.rc(80,92,200,52,LG,1.0); s.t(180,114,"内宗庙",8.4,INK); s.t(180,132,"鬼神请进堂上",6.6,LG)
    s.rc(480,92,200,52,LG,1.0); s.t(580,114,"外朝廷",8.4,INK); s.t(580,132,"礼让出门外",6.6,LG)
    s.t(380,168,"先罚而后赏 → 尊而不亲",7.8,BR)
    s.ln(70,186,690,186,LINE,1.0,"5,4")
    s.t(380,210,"荡而不静　心无所定",7.4,LG)
    s.t(380,240,"胜而无耻",8.6,OCH)
    s.t(380,266,"人从小在刑罚里长大，学的是怎么赢过那条线",7.0,LG)
    s.t(380,292,"赢惯了，就再没有耻",7.4,BR)
    s.t(380,320,"对照夏道：一个不知躲，一个只会躲",7.2,INK)
    s.t(380,352,"我这里，罚是不是走在赏前面",7.4,LG)
    s.save("lj2409a-yin-ren")

def a2410():
    s=S(); head(s,"礼多到烦，人就只会说话","周人尊礼尚施：亲而不尊")
    s.rc(70,90,240,52,LG,1.0); s.t(190,112,"尊礼尚施",8.8,BR); s.t(190,130,"重往来，重施惠",6.6,LG)
    s.rc(450,90,240,52,LG,1.0); s.t(570,112,"赏罚用爵列",8.8,INK); s.t(570,130,"不排先后，排位次",6.6,LG)
    s.ln(70,160,690,160,LINE,1.0,"5,4")
    s.t(380,184,"其民之敝",7.8,INK)
    s.t(380,210,"利而巧　往来生计算",7.4,LG)
    s.t(380,236,"文而不惭　话说得漂亮，心里不愧",7.4,LG)
    s.t(380,262,"贼而蔽　相害到困死",7.4,LG)
    s.t(380,292,"礼失于烦，故致然也",7.6,BR)
    s.t(380,320,"三教循环：忠 → 敬 → 文 → 忠",7.2,OCH)
    s.t(380,352,"我这套礼，是不是只剩形式",7.4,LG)
    s.save("lj2410a-zhou-ren")

def a2411():
    s=S(); head(s,"每代守住一样，下一代就滥掉","未渎辞、未渎礼、未渎神")
    rows=[("夏","未渎辞","不求备、不大望"),("殷","未渎礼","求备于民"),("周","未渎神","赏爵刑罚穷")]
    for i,(a,b,c) in enumerate(rows):
        y=88+i*46
        s.t(90,y+18,a,9.6,BR)
        s.rc(160,y,180,34,LG,1.0); s.t(250,y+22,b,8.2,INK)
        s.t(420,y+22,c,7.2,LG)
    s.ln(70,232,690,232,LINE,1.0,"5,4")
    s.t(380,256,"寡怨于民　不是无怨",8.0,BR)
    s.t(380,282,"天地之大，犹有所憾",7.6,INK)
    s.t(380,308,"冬寒夏雨，人也要怨两句",7.0,LG)
    s.t(380,336,"殷周之道，不胜其敝",7.4,LG)
    s.t(380,362,"我手里哪一样，已经用滥了",7.2,LG)
    s.save("lj2411a-wei-du")

def a2412():
    s=S(); head(s,"把互斥的东西，并在一处","虞帝弗可及也已矣")
    pairs=[("亲","尊"),("安","敬"),("威","爱"),("富","礼"),("惠","散")]
    for i,(a,b) in enumerate(pairs):
        x=60+i*140
        s.t(x+55,106,a,9.0,BR); s.t(x+55,130,"而",8.4,OCH); s.t(x+55,156,b,9.0,INK)
        s.rc(x,80,110,88,LG,0.9)
    s.ln(70,172,690,172,LINE,1.0,"5,4")
    s.t(380,196,"生无私，死不厚其子",7.8,BR)
    s.t(380,222,"臣：尊仁畏义　耻费轻实　忠而不犯",7.2,LG)
    s.t(380,248,"义而顺　文而静　宽而有辨",7.2,LG)
    s.t(380,278,"上一课说亲与尊互斥，这里五对全兼",7.4,INK)
    s.t(380,306,"德威惟威，德明惟明",7.6,BR)
    s.t(380,340,"我这五对，并得起来几对",7.4,LG)
    s.save("lj2412a-yu-di")

def a2413():
    s=S(); head(s,"先想清楚再开口，开了口就归你","事君先资其言，拜自献其身")
    s.rc(80,92,180,48,LG,1.0); s.t(170,112,"先资其言",8.4,BR); s.t(170,130,"谋定再说",6.6,LG)
    s.t(300,120,"›",10,LG)
    s.rc(330,92,180,48,LG,1.0); s.t(420,112,"献其身",8.4,INK); s.t(420,130,"把自己递上去",6.6,LG)
    s.t(560,120,"›",10,LG)
    s.rc(580,92,140,48,BR,1.2); s.t(650,120,"成其信",8.0,BR)
    s.ln(70,162,690,162,LINE,1.0,"5,4")
    s.t(380,186,"君有责于其臣",7.8,INK)
    s.t(380,212,"臣有死于其言",8.6,OCH)
    s.t(380,240,"命押在这句话上",7.4,BR)
    s.t(380,268,"受禄不诬　俸禄对着话拿",7.4,LG)
    s.t(380,294,"受罪益寡　该说的说了，该做的做了",7.2,LG)
    s.t(380,328,"我上一句承诺，还在吗",7.4,LG)
    s.save("lj2413a-xian-zi")

for f in (a2408,a2409,a2410,a2411,a2412,a2413): f()
print("story done")
