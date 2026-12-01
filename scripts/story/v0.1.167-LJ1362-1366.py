# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
class S:
    def __init__(self):
        self.b=['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>'%(P,BR),
                '<line x1="40" y1="330" x2="720" y2="330" stroke="%s" stroke-width="1.1"/>'%BR]
    def ln(self,x1,y1,x2,y2,c=INK,w=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,x2,y2,c,w,d))
    def rc(self,x,y,w,h,c=INK,sw=1.1,dash=None,fill="none"):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>'%(x,y,w,h,fill,c,sw,d))
    def dot(self,x,y,r=3.0,c=INK):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(x,y,r,c))
    def path(self,d,c=INK,sw=1.1,fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>'%(d,fill,c,sw))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")

def f1362a():
    s=S(); s.t(380,52,"斩衰之始：括发・免・髽",15,INK); s.t(380,80,"父全用麻，母则麻而转布",10,LG)
    # 男子：免
    x=210
    s.path("M %d,150 Q %d,124 %d,150 Q %d,180 %d,150"%(x-26,x,x+26,x,x-26),BR,1.1)
    s.rc(x-30,146,60,10,BR,1.3)
    s.ln(x+30,150,x+46,164,BR,1.0)
    s.t(x,226,"男子：免",9,BR); s.t(x,248,"以布裹发",8,LG)
    # 妇人：髽
    x=530
    s.path("M %d,150 Q %d,124 %d,150 Q %d,180 %d,150"%(x-26,x,x+26,x,x-26),BR,1.1)
    s.dot(x,132,9,OCH)
    s.ln(x-3,142,x-8,120,INK,1.0); s.ln(x+3,142,x+8,120,INK,1.0)
    s.t(x,226,"妇人：髽",9,BR); s.t(x,248,"去纚露紒",8,LG)
    s.t(370,180,"麻",10,OCH); s.t(370,204,"括发",8,LG)
    s.ln(352,192,330,192,LG,0.8,dash="3 3"); s.ln(388,192,410,192,LG,0.8,dash="3 3")
    s.t(380,300,"同一束发，两名：为男子则免，为妇人则髽",9,BR)
    s.t(380,352,"一字之别，即身分之别",9,LG)
    s.save("lj1362a-kuo-fa")

def f1363a():
    s=S(); s.t(380,52,"二杖：苴杖竹，削杖桐",15,INK); s.t(380,80,"一竹一桐，分父与母",10,LG)
    s.ln(230,150,230,300,INK,3.0)
    for k in range(5):
        y=170+k*26
        s.ln(230,y,254,y-10,BR,1.0)
        s.ln(254,y-10,264,y-16,BR,0.9)
    s.t(230,320,"苴杖（竹）・为父",9,BR)
    s.ln(500,150,500,300,BR,2.4); s.ln(494,150,506,150,BR,1.2)
    s.t(500,320,"削杖（桐）・为母",9,BR)
    s.t(365,200,"体圆性贞",8,LG); s.t(365,222,"四时不改",8,LG)
    s.t(365,352,"竹喻终身之痛，桐喻服有时除",9,LG)
    s.save("lj1363a-er-zhang")

def f1364a():
    s=S(); s.t(380,52,"承重之链：祖・父・孙",15,INK); s.t(380,80,"父不在，孙乃代其重",10,LG)
    s.rc(300,104,160,48,LG,0.9); s.t(380,132,"祖",11,INK)
    s.rc(300,178,160,48,LG,0.9,dash="4 3"); s.t(380,206,"父（先亡）",10,LG)
    s.rc(300,252,160,48,BR,1.2); s.t(380,280,"適孙：为祖母三年",10,OCH)
    s.ln(380,152,380,178,BR,1.2); s.ln(380,226,380,252,BR,1.2)
    s.t(404,170,"卒",8,LG,"start"); s.t(404,244,"承重",8,LG,"start")
    s.t(380,316,"祖父在，则孙降为期",9,BR)
    s.t(380,356,"代位有条件：上一代在，下一代降等",9,LG)
    s.save("lj1364a-sun-cheng-zhong")

def f1365a():
    s=S(); s.t(380,52,"稽颡与拜：额触地者为至痛",15,INK); s.t(380,80,"重服先稽颡，轻服先拜",10,LG)
    # 稽颡：伏地，头低
    x=220
    s.ln(x,300,x,220,INK,3.2); s.dot(x,206,8,INK)
    s.ln(x,300,x+30,300,BR,2.0); s.ln(x,300,x-30,300,BR,2.0)
    s.t(x,320,"稽颡",10,BR); s.t(x,342,"屈膝额触地",8,LG)
    # 拜：立而俯
    x=540
    s.ln(x,300,x,180,INK,3.2); s.dot(x,166,8,INK)
    s.ln(x,232,x+26,218,BR,1.8)
    s.ln(x,300,x+26,300,BR,1.6)
    s.t(x,320,"拜",10,BR); s.t(x,342,"拜手至地",8,LG)
    s.t(380,258,"颡者额也，拜者手也",9,BR)
    s.t(380,352,"先做哪一步，见恩之轻重",9,LG)
    s.save("lj1365a-ji-sang")

def f1366a():
    s=S(); s.t(380,52,"主丧之界：男必同姓，妇必异姓",15,INK); s.t(380,80,"妇人外成，故不得自为同宗主",10,LG)
    s.ln(380,120,380,300,LG,0.8,dash="4 3")
    s.t(200,150,"男主",11,OCH); s.t(200,180,"同姓之男",10,INK)
    s.t(200,210,"接男宾",8,LG)
    s.t(560,150,"妇主",11,OCH); s.t(560,180,"异姓之妇",10,INK)
    s.t(560,210,"（同宗之妇）",8,LG)
    s.t(380,258,"摄主：为无主后者设",9,BR)
    s.t(380,352,"代表资格，取「归属」不取「至亲」",9,LG)
    s.save("lj1366a-zhu-sang")

for fn in [f1362a,f1363a,f1364a,f1365a,f1366a]: fn()
print("story167 ok")
