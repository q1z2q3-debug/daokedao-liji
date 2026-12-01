# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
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
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")







def f1483a():
    s=S(); s.t(380,52,"十六样东西",15,INK); s.t(380,80,"拿法只有一种：左手在上，右手托下",10,LG)
    rows=[["笏","书","脩","苞苴"],["弓","茵","席","枕"],["几","颖","杖","琴"],["瑟","戈椟","筴","籥"]]
    for r,row in enumerate(rows):
        for c,v in enumerate(row):
            x=110+c*118; y=104+r*42
            s.rc(x,y,104,30,LG,0.9,"4 3"); s.t(x+52,y+20,v,9,LG)
    s.rc(170,290,420,44,BR,1.2); s.t(380,318,"左手执上　右手承下",10,INK)
    s.t(380,356,"上为阳，下为阴",9,LG)
    s.t(380,388,"一法贯十六物",9,BR)
    s.save("lj1483a-shi-liu-wu")

def f1484a():
    s=S(); s.t(380,52,"递刀",15,INK); s.t(380,80,"刃朝后，柄递人",10,LG)
    s.rc(160,110,200,90,LG,0.9); s.t(260,140,"刀",14,LG)
    s.ln(200,176,320,176,BR,1.4); s.t(260,166,"刃",8,BR)
    s.t(260,232,"却仰其刃",9,LG)
    s.rc(420,110,200,90,LG,0.9,"4 3"); s.t(520,140,"削",14,LG)
    s.t(520,170,"以把授人",9,LG); s.t(520,192,"拊",8,BR)
    s.t(380,264,"凡有剌刃者，授人则辟刃",9,BR)
    s.rc(160,288,440,48,LG,0.9); s.t(380,310,"不以刃正向人",10,INK); s.t(380,328,"注一句话，说尽了",8,LG)
    s.t(380,368,"递的是把，不是锋",9,BR)
    s.save("lj1484a-shou-ren")

def f1485a():
    s=S(); s.t(380,52,"兵车的方向",15,INK); s.t(380,80,"出向敌，入向己；将左，卒右",10,LG)
    s.rc(120,104,200,56,BR,1.1); s.t(220,128,"出城",10,INK); s.t(220,150,"刃向前",9,LG)
    s.rc(460,104,200,56,LG,0.9,"4 3"); s.t(560,128,"入城",10,LG); s.t(560,150,"刃向后",9,LG)
    s.ln(320,132,460,132,LINE,1.2); s.t(390,122,"去　／　归",8,LG)
    s.rc(120,190,200,60,LG,0.9); s.t(220,214,"军：尚左",10,LG); s.t(220,236,"阳主生",8,LG)
    s.rc(460,190,200,60,BR,1.1); s.t(560,214,"卒：尚右",10,INK); s.t(560,236,"阴主杀",8,LG)
    s.t(380,280,"同一「尚」，一边给生，一边给死",9,BR)
    s.t(380,318,"将以不败为贵，卒以有死志为贵",9,LG)
    s.t(380,358,"礼不是温软的",9,LG)
    s.t(380,390,"连死都安排得庄重",9,BR)
    s.save("lj1485a-bing-che")

def f1486a():
    s=S(); s.t(380,52,"四场四主",15,INK); s.t(380,80,"进一个场合，先问这里主什么",10,LG)
    rows=[("宾客","恭","貌"),("祭祀","敬","心"),("丧事","哀","情"),("会同","诩","辞")]
    for i,(a,b,c) in enumerate(rows):
        y=112+i*52
        s.rc(110,y,120,40,LG if i!=1 else BR,1.0,None if i!=1 else "4 3")
        s.t(170,y+26,a,10,INK if i==1 else LG)
        s.rc(250,y,90,40,BR,1.0); s.t(295,y+26,b,12,INK)
        s.t(380,y+26,c,10,LG,anchor='start')
    s.t(380,344,"恭在貌，敬在心",9,BR)
    s.t(380,376,"主调一立，其余皆为辅",9,LG)
    s.save("lj1486a-si-zhu")

def f1487a():
    s=S(); s.t(380,52,"八个字",15,INK); s.t(380,80,"军旅思险，隐情以虞",10,BR)
    s.rc(100,110,190,66,LG,0.9,"4 3"); s.t(195,136,"思险",11,LG); s.t(195,160,"看地：何处可伏",8,LG)
    s.rc(315,110,190,66,BR,1.1); s.t(410,136,"隐情",11,INK); s.t(410,160,"量己：能不能",8,LG)
    s.rc(530,110,190,66,LG,0.9,"4 3"); s.t(625,136,"以虞",11,LG); s.t(625,160,"度彼：会不会",8,LG)
    s.t(380,214,"先己后彼",10,BR)
    s.t(380,250,"情藏心里量，不挂在嘴上",9,LG)
    s.rc(160,278,440,50,LG,0.9); s.t(380,300,"知彼知己，知己在先",10,INK); s.t(380,318,"礼在军中的用，不是教勇，是教算",8,LG)
    s.t(380,364,"先算自己，再算对方",9,BR)
    s.save("lj1487a-jun-lv")

f1483a(); f1484a(); f1485a(); f1486a(); f1487a()
print("ok")
