# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
class S:
    def __init__(self):
        self.b=['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>'%(P,BR)]
    def ln(self,x1,y1,x2,y2,c=INK,w=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,x2,y2,c,w,d))
    def rc(self,x,y,w,h,c=INK,sw=1.1,dash=None,fill="none"):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>'%(x,y,w,h,fill,c,sw,d))
    def dot(self,x,y,r=3.0,c=INK):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(x,y,r,c))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")

def f1427a():
    s=S(); s.t(380,52,"一场祔祭，两套账",15,INK); s.t(380,80,"牲随今位，不随昔位",10,LG)
    s.t(210,116,"妻卒时贵，今已失位",9,OCH); s.t(560,116,"妻卒时贱，今已得位",9,OCH)
    s.rc(90,132,240,56,BR,1.0); s.t(210,156,"昔：夫为大夫",9,INK); s.t(210,176,"今：夫为士",8,LG)
    s.rc(80,208,280,44,LG,0.9,"4 3"); s.t(220,236,"不易牲：不用大夫牲",9,BR)
    s.rc(430,132,240,56,LG,0.9,"4 3"); s.t(550,156,"昔：夫为士",9,LG); s.t(550,176,"今：夫为大夫",8,INK)
    s.rc(430,208,240,44,BR,1.0); s.t(550,236,"以大夫牲",9,INK)
    s.t(380,288,"位降则牲不高，位升则牲从之",9,BR)
    s.t(380,330,"不拿过去的排场撑今天的场面",9,LG)
    s.t(380,370,"禄位只认当下",9,BR)
    s.save("lj1427a-sheng-cong-jin")

def f1428a():
    s=S(); s.t(380,52,"两件事不能同时",15,INK); s.t(380,80,"为父后者，为出母无服",10,LG)
    s.rc(120,112,200,56,BR,1.0); s.t(220,136,"为父后",9,OCH); s.t(220,158,"承重主祭",8,LG)
    s.rc(440,112,200,56,BR,1.0); s.t(540,136,"出母",9,INK); s.t(540,158,"义断於父",8,LG)
    s.t(380,192,"二者不可兼",9,LG)
    s.rc(160,214,440,48,LG,0.9); s.t(380,242,"丧者不祭：身有丧，不入庙",9,INK)
    s.t(380,288,"不服，不是不认这个母亲",9,LG)
    s.t(380,326,"是不能站在庙里主祭",9,BR)
    s.t(380,368,"位在先，情在后",9,BR)
    s.save("lj1428a-bu-fu")

def f1429a():
    s=S(); s.t(380,52,"本来不该拿杖的人",15,INK); s.t(380,80,"不为主而杖者三例",10,LG)
    rows=[("姑在：为夫杖","婆婆主丧，不压媳妇",132),("母为长子：削杖","杖形矮一头，母子不颠倒",200),("无男：长女一人杖","摄主不杖，长女代之",268)]
    for a,b,y in rows:
        s.rc(120,y,520,52,LG,0.9); s.t(380,y+20,a,9,INK); s.t(380,y+38,b,8,LG)
    s.t(380,340,"通则是妇人，例外仍是妇人",9,BR)
    s.t(380,380,"礼给具体的人留一条站住的路",9,BR)
    s.save("lj1429a-san-zhang")

def f1430a():
    s=S(); s.t(380,52,"除服那天穿什么",15,INK); s.t(380,80,"殇用玄，成人用缟冠朝服",10,LG)
    s.rc(110,120,240,62,BR,1.0); s.t(230,146,"殇：玄冠玄端",9,INK); s.t(230,168,"一步到，不必过渡",8,LG)
    s.rc(410,120,240,62,BR,1.0); s.t(530,146,"成人：朝服缟冠",9,INK); s.t(530,168,"吉而未纯",8,LG)
    s.t(380,216,"皆未纯吉",9,OCH)
    s.t(380,256,"殇没走过虞、卒哭、练的台阶",9,LG)
    s.t(380,294,"成人一路走上来，最后也不许骤纯",9,LG)
    s.t(380,340,"繁简随走过的台阶",9,BR)
    s.t(380,378,"礼从不一刀切",9,LG)
    s.save("lj1430a-xuan-yu-gao")

def f1431a():
    s=S(); s.t(380,52,"赶回来的人",15,INK); s.t(380,80,"奔父丧：堂上括发，降踊袭绖",10,LG)
    st=[("堂上：括发",120,BR),("袒・降・踊",176,OCH),("东方：袭绖",232,BR),("即位・成踊・出门哭止",288,LG)]
    for txt,y,c in st:
        s.rc(200,y-15,330,30,c,1.0 if c!=LG else 0.9,"4 3" if c==LG else None)
        s.t(365,y+4,txt,9,INK if c!=LG else LG)
        s.dot(176,y,3.4,c)
    s.ln(176,120,176,288,BR,1.0)
    s.t(120,126,"节",8,OCH)
    s.rc(560,140,100,90,LG,0.9,"4 3"); s.t(610,164,"三日",9,LG); s.t(610,188,"五哭",9,BR); s.t(610,210,"三袒",9,BR)
    s.t(380,330,"父加绖，母加免：差一个贬字",9,BR)
    s.t(380,370,"迟到者亦有入门处",9,BR)
    s.save("lj1431a-kuo-fa")

f1427a(); f1428a(); f1429a(); f1430a(); f1431a()
print("ok")
