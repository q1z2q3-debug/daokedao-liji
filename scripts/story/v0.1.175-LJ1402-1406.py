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

def f1402a():
    s=S(); s.t(380,52,"规格对谁",15,INK); s.t(380,80,"士祔於大夫，则易牲",10,LG)
    s.rc(290,110,180,52,LG,0.9); s.t(380,140,"祖：大夫",9,INK)
    s.ln(380,162,380,190,BR,1.2)
    s.rc(250,190,260,56,BR,1.1); s.t(380,216,"祭用少牢",9,OCH); s.t(380,236,"羊豕，大夫之牲",8,LG)
    s.t(180,216,"士之牲：特牲",9,LG); s.t(180,240,"一豕，太卑",8,LG)
    s.ln(230,246,250,246,BR,0.9,dash="4 3")
    s.t(380,300,"祭之隆杀，看受祭者",9,BR)
    s.t(380,352,"牲不是排场，是敬的具",9,BR)
    s.save("lj1402a-yi-sheng")

def f1403a():
    s=S(); s.t(380,52,"同居之实在事不在屋",15,INK); s.t(380,80,"继父之服，以尝同居共财共祭为断",10,LG)
    for i,(t,y) in enumerate([("皆无主后",112),("同财",152),("共祭祖祢",192)]):
        s.rc(260,y-18,200,34,LG,0.9); s.t(360,y+4,t,9,INK)
    s.t(232,152,"三事",9,BR)
    s.ln(360,210,360,240,BR,1.4)
    s.rc(250,240,220,56,BR,1.1); s.t(360,266,"同居：齐衰期",9,OCH); s.t(360,286,"恩深服深",8,LG)
    s.rc(520,240,180,56,LG,0.9,dash="4 3"); s.t(610,266,"异居：三月",9,LG); s.t(610,286,"一有不然",8,LG)
    s.t(380,330,"三者俱备，方是同居",9,BR)
    s.save("lj1403a-tong-ju")

def f1404a():
    s=S(); s.t(380,52,"站位与省事",15,INK); s.t(380,80,"哭朋友於门外之右，祔葬不筮宅",10,LG)
    s.rc(120,120,240,140,LG,0.9); s.t(240,146,"寝",10,INK)
    s.ln(120,200,360,200,LG,0.8,dash="3 3"); s.t(240,188,"门",8,LG)
    s.t(240,226,"亲者哭於内",9,LG)
    s.t(430,164,"朋友：门外之右",9,OCH); s.t(430,188,"南面，为主位",8,LG); s.t(430,212,"可对答吊宾",8,LG)
    s.dot(400,180,3.2,OCH)
    s.rc(120,276,240,62,BR,1.0); s.t(240,302,"先人已筮其宅",9,INK); s.t(240,324,"祔者不重筮",9,OCH)
    s.t(380,368,"重复卜问，反为不信",9,BR)
    s.save("lj1404a-ku-you")

def f1405a():
    s=S(); s.t(380,52,"人莫敢卑其祖",15,INK); s.t(380,80,"下不得上祔，上可以下祔",10,LG)
    s.t(200,112,"诸侯之祖",9,OCH); s.t(560,112,"士、大夫之孙",9,OCH)
    s.rc(120,126,160,54,LG,0.9,dash="4 3"); s.t(200,158,"诸侯",10,LG)
    s.rc(480,126,160,54,LG,0.9); s.t(560,158,"士・大夫",10,INK)
    s.ln(280,152,480,152,LG,1.0,dash="3 3"); s.t(380,144,"不得祔",8,OCH)
    s.rc(200,206,160,50,BR,1.0); s.t(280,236,"诸祖父",9,INK)
    s.ln(560,180,560,206,LG,1.0); s.ln(360,206,360,200,BR,0.8)
    s.t(280,278,"祔於同列",9,BR)
    s.t(560,236,"可祔於士",9,LG)
    s.t(380,330,"尊者许自抑，不许卑者自升",9,LG)
    s.t(380,368,"下不能上祔，上可以下祔",9,BR)
    s.save("lj1405a-bu-shang-fu")

def f1406a():
    s=S(); s.t(380,52,"借来的服，随借主存亡",15,INK); s.t(380,80,"为母之君母，母卒则不服",10,LG)
    s.t(380,116,"外祖之適妻（母之君母）",9,LG)
    s.rc(290,130,180,52,LG,0.9); s.t(380,160,"母",10,INK)
    s.ln(380,182,380,206,BR,1.3); s.t(404,198,"所从",8,BR)
    s.rc(290,206,180,52,BR,1.1); s.t(380,236,"己：为之服",9,OCH)
    s.t(380,286,"母在则服，母卒则止",9,BR)
    s.rc(290,306,180,44,LG,0.9,dash="4 3"); s.t(380,334,"徒从：根不在己",9,LG)
    s.t(380,368,"中间人一去，链条即断",9,BR)
    s.save("lj1406a-tu-cong")

for fn in [f1402a,f1403a,f1404a,f1405a,f1406a]: fn()
print("story175 ok")
