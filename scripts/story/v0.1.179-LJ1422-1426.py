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

def f1422a():
    s=S(); s.t(380,52,"先到哪里",15,INK); s.t(380,80,"兄弟先墓，所知先宫",10,LG)
    s.t(200,116,"兄弟之丧",9,OCH); s.t(560,116,"所知之丧",9,LG)
    s.rc(70,132,260,52,BR,1.0); s.t(200,154,"一 先之墓",9,INK); s.t(200,174,"见坟即哭",8,LG)
    s.rc(70,200,260,52,BR,1.0); s.t(200,222,"二 后之家",9,INK); s.t(200,242,"为位而哭",8,LG)
    s.rc(430,132,260,52,LG,0.9,"4 3"); s.t(560,154,"一 哭於宫",9,LG); s.t(560,174,"殡宫先哭",8,LG)
    s.rc(430,200,260,52,LG,0.9,"4 3"); s.t(560,222,"二 后之墓",9,LG); s.t(560,242,"而后至墓",8,LG)
    s.t(200,272,"骨肉至亲，不由主人",8,LG); s.t(560,272,"相知之情，由主人接引",8,LG)
    s.t(380,312,"骨肉不由主人，相知由主人",9,BR)
    s.t(380,364,"亲者直入，知者循礼",9,BR)
    s.save("lj1422a-ben-xian-mu")

def f1423a():
    s=S(); s.t(380,52,"搬不搬出去",15,INK); s.t(380,80,"为长子则有次，为众子则否",10,LG)
    s.rc(120,116,200,62,BR,1.0); s.t(220,142,"寝",9,INK); s.t(220,164,"父之常居",8,LG)
    s.ln(320,147,360,147,BR,1.0); s.t(340,136,"门",8,LG)
    s.rc(360,116,140,62,LG,0.9,"4 3"); s.t(430,142,"中门外次",9,LG); s.t(430,164,"父出居之",8,LG)
    s.t(530,142,"为长子",8,OCH); s.t(530,164,"三年之重",8,LG)
    s.rc(120,196,380,54,LG,0.9,"4 3"); s.t(310,218,"为众子：不设次",9,LG); s.t(310,240,"父仍居寝",8,LG)
    s.t(380,278,"略者，减其仪，非减其情",9,BR)
    s.t(380,318,"哀有分量，分量落在处所",9,LG)
    s.t(380,356,"礼以差分，不以平等",9,BR)
    s.t(380,386,"同一父，两处不同",8,LG)
    s.save("lj1423a-bu-wei-ci")

def f1424a():
    s=S(); s.t(380,52,"兄弟，还是臣",15,INK); s.t(380,80,"与诸侯为兄弟者服斩",10,LG)
    s.rc(90,120,180,58,LG,0.9,"4 3"); s.t(180,146,"私亲：兄弟",9,LG); s.t(180,168,"齐衰期",8,LG)
    s.ln(270,149,330,149,BR,0.9); s.t(300,138,"改",8,BR)
    s.rc(330,120,180,58,BR,1.1); s.t(420,146,"君臣：为君",9,OCH); s.t(420,168,"斩衰三年",8,INK)
    s.t(380,206,"与尊为亲，不敢以轻服服之",9,LG)
    s.rc(140,228,480,44,LG,0.9); s.t(380,256,"虽在异国，犹来为三年",9,BR)
    s.t(380,300,"服随其所属，不随其所在",9,BR)
    s.t(380,340,"凡居公职者，公私之服不并行",8,LG)
    s.t(380,374,"尊压其亲",9,BR)
    s.save("lj1424a-fu-zhan")

def f1425a():
    s=S(); s.t(380,52,"一半断，一半留",15,INK); s.t(380,80,"下殇小功：带澡麻不绝",10,LG)
    s.rc(80,116,120,46,LG,0.9,"4 3"); s.t(140,144,"首绖",9,LG)
    s.rc(220,116,260,46,LG,0.9); s.t(350,144,"断其本，示降",9,INK)
    s.ln(500,139,545,139,BR,1.4); s.ln(565,139,640,139,BR,1.4); s.t(555,124,"断",8,BR)
    s.rc(80,192,120,46,BR,1.0); s.t(140,220,"要带",9,OCH)
    s.rc(220,192,260,46,BR,1.0); s.t(350,220,"不绝其本，示重",9,INK)
    s.ln(566,246,566,208,BR,1.4); s.ln(566,208,500,208,BR,1.4); s.dot(500,208,3.4,BR)
    s.t(512,232,"屈而上",8,BR); s.t(566,266,"合而纠之",8,BR)
    s.t(350,266,"凡殇散带垂，独此不散",8,LG)
    s.t(380,306,"一根带子，一半断、一半留",9,BR)
    s.t(380,344,"礼不许它降得干干净净",9,LG)
    s.t(380,378,"降等时，总留一个记号",9,BR)
    s.save("lj1425a-dai-bu-jue")

def f1426a():
    s=S(); s.t(380,52,"三个祖姑，祔谁",15,INK); s.t(380,80,"祖姑有三人，则祔於亲者",10,LG)
    for x,lab,sub,c,d in [(130,"適母","舅之生母",BR,False),(380,"继母一","",LG,True),(630,"继母二","",LG,True)]:
        s.rc(x-80,120,160,68,c,1.0 if c==BR else 0.9,None if not d else "4 3")
        s.t(x,144,lab,9,INK if c==BR else LG); s.t(x,166,sub,8,LG)
    s.rc(300,222,160,44,LG,0.9); s.t(380,250,"妇祔于此",9,OCH)
    s.ln(130,188,340,222,BR,1.0); s.ln(380,188,380,222,BR,0.8,"4 3"); s.ln(630,188,420,222,BR,0.8,"4 3")
    s.t(380,296,"先定其列，再择其亲",9,BR)
    s.t(380,336,"同位之中，仍以生为亲",9,LG)
    s.t(380,374,"位置里常站着好几个人",9,BR)
    s.save("lj1426a-san-zu-gu")

f1423a()
print("ok")
