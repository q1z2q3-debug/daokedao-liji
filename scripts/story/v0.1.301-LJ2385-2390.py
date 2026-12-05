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
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def arr(self,x1,y1,x2,y2,c=BR,w=1.0):
        self.ln(x1,y1,x2,y2,c,w); ang=math.atan2(y2-y1,x2-x1)
        for k in (0.42,-0.42): self.ln(x2,y2,x2-9*math.cos(ang-k),y2-9*math.sin(ang-k),c,w)
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s,t1,t2): s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2385():
    s=S(); head(s,"取那个还在用的","吾说夏礼，杞不足徵也")
    rows=[("夏礼","杞","不足以印证"),("殷礼","宋","存而不足徵"),("周礼","今用之","吾从周")]
    for i,(a,b,c) in enumerate(rows):
        y=86+i*54
        s.rc(70,y,110,38,BR if i==2 else LG,1.3 if i==2 else 1.0); s.t(125,y+24,a,8.4,INK)
        s.t(230,y+24,b,7.8,LG)
        s.t(330,y+24,"›",9,LG)
        s.t(430,y+24,c,8.0,BR if i==2 else INK)
    s.ln(70,262,690,262,LINE,1.0,"5,4")
    s.t(380,286,"礼不是文献，要有人能印证、能行出来",7.8,LG)
    s.t(380,314,"王天下有三重焉，其寡过矣乎",8.2,INK)
    s.t(380,342,"善若没人能验，等于无善",7.6,BR)
    s.save("lj2385a-wu-shuo-xia-li")

def a2386():
    s=S(); head(s,"善若没人能验，等于无善","故君子之道，本诸身，徵诸庶民")
    steps=["本诸身","徵诸庶民","考诸三王","建诸天地","质诸鬼神","百世俟圣人"]
    for i,t in enumerate(steps):
        x=36+i*122
        s.rc(x,92,104,46,BR if i==0 else LG,1.3 if i==0 else 1.0)
        s.t(x+52,120,t,6.6,BR if i==0 else INK)
    s.t(380,166,"一层比一层远：从自己验到百世之后",7.6,LG)
    s.ln(70,184,690,184,LINE,1.0,"5,4")
    s.t(380,208,"上焉者虽善无徵，民弗从",7.8,INK)
    s.t(380,234,"下焉者虽善不尊，民弗从",7.8,INK)
    s.t(380,262,"晋文公定襄王示尊上，伐原示信",7.2,LG)
    s.t(380,290,"动而世为天下道，行为法，言为则",7.6,BR)
    s.t(380,318,"远之则有望，近之则不厌",7.4,LG)
    s.t(380,352,"我这一条，经得起几层验",7.8,BR)
    s.save("lj2386a-ben-zhu-shen")

def a2387():
    s=S(); head(s,"能容得下别人也成","仲尼祖述尧舜，宪章文武")
    s.t(190,104,"祖述尧舜",8.0,INK,anchor='start'); s.t(190,128,"上律天时",8.0,INK,anchor='start')
    s.t(470,104,"宪章文武",8.0,INK,anchor='start'); s.t(470,128,"下袭水土",8.0,INK,anchor='start')
    s.t(380,152,"远、近、上、下，一个人全接住了",7.4,LG)
    s.ln(70,170,690,170,LINE,1.0,"5,4")
    s.t(380,196,"万物并育而不相害，道并行而不相悖",9.0,BR)
    s.t(380,224,"不是齐一，是并育；不是一条路，是道并行",7.2,LG)
    s.t(380,252,"小德川流，大德敦化",8.2,OCH)
    s.t(380,280,"此天地之所以为大也",8.0,INK)
    s.t(380,310,"细处如川水不断，大处厚德化人",7.2,LG)
    s.t(380,352,"我容得下别人也成吗",7.8,BR)
    s.save("lj2387a-zu-shu")

def a2388():
    s=S(); head(s,"五德俱足，却无其位","唯天下至圣，为能聪明睿知")
    rows=[("聪明睿知","足以有临"),("宽裕温柔","足以有容"),("发强刚毅","足以有执"),("齐庄中正","足以有敬"),("文理密察","足以有别")]
    for i,(a,b) in enumerate(rows):
        y=78+i*46
        s.t(200,y+24,a,8.2,INK,anchor='end')
        s.t(380,y+24,"›",9,LG)
        s.t(430,y+24,b,8.2,BR if i==4 else INK,anchor='start')
    s.ln(70,318,690,318,LINE,1.0,"5,4")
    s.t(380,342,"前四副是量，末一副是眼",7.6,LG)
    s.t(380,370,"盖伤孔子有其德而无其命",7.8,BR)
    s.save("lj2388a-zhi-sheng")

def a2389():
    s=S(); head(s,"人人做事都要有所倚，他没有","唯天下至诚，为能经纶天下之大经")
    s.t(200,102,"经纶天下之大经",7.8,INK,anchor='start'); s.t(200,124,"《春秋》",6.8,LG,anchor='start')
    s.t(200,152,"立天下之大本",7.8,INK,anchor='start'); s.t(200,174,"《孝经》",6.8,LG,anchor='start')
    s.t(200,202,"知天地之化育",7.8,INK,anchor='start'); s.t(200,224,"知化",6.8,LG,anchor='start')
    s.rc(430,90,250,150,LG,1.0)
    s.t(555,124,"夫焉有所倚",9.4,BR)
    s.t(555,156,"肫肫其仁",7.6,INK); s.t(555,180,"渊渊其渊",7.6,INK); s.t(555,204,"浩浩其天",7.6,INK); s.t(555,226,"恳切 › 深 › 大",6.4,LG)
    s.ln(70,268,690,268,LINE,1.0,"5,4")
    s.t(380,292,"不倚势、不倚名、不倚人",7.6,LG)
    s.t(380,320,"苟不固聪明圣知达天德者，其孰能知之",7.8,BR)
    s.t(380,350,"一句里藏着孔子一生的寂寞",7.2,LG)
    s.save("lj2389a-jing-lun")

def a2390():
    s=S(); head(s,"不是不亮，是不急着亮","衣锦尚絅，恶其文之着也")
    s.rc(120,92,180,56,LG,1.0); s.t(210,116,"衣锦",9.0,INK); s.t(210,136,"花纹在里面",6.4,LG)
    s.rc(460,92,180,56,BR,1.3); s.t(550,116,"尚絅",9.0,BR); s.t(550,136,"外面罩一件单衣",6.4,LG)
    s.t(380,172,"恶其文之着也：怕太露，看着像小人",7.6,LG)
    s.ln(70,190,690,190,LINE,1.0,"5,4")
    s.t(210,216,"君子：闇然而日章",8.4,BR); s.t(560,216,"小人：的然而日亡",8.4,INK)
    s.t(380,244,"一个越藏越亮，一个越显越亡",7.6,LG)
    s.t(380,272,"淡而不厌，简而文，温而理",7.8,INK)
    s.t(380,300,"知远之近，知风之自，知微之显",8.0,OCH)
    s.t(380,328,"都是从末梢倒推根本",7.2,LG)
    s.t(380,362,"我是在日章，还是在日亡",7.8,BR)
    s.save("lj2390a-yi-jin")

for f in (a2385,a2386,a2387,a2388,a2389,a2390): f()
print("story done")
