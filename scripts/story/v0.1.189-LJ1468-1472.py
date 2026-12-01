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




def f1468a():
    s=S(); s.t(380,52,"五种样子",15,INK); s.t(380,80,"同一件事，各有它的容",10,LG)
    rows=[("言语","穆穆皇皇","说话要美大"),
          ("朝廷","济济翔翔","朝上要宽舒"),
          ("祭祀","齐齐皇皇","祭时严正而心有所往"),
          ("车马","匪匪翼翼","马行不止而有序"),
          ("鸾和","肃肃雍雍","铃声敬而能和")]
    for i,(a,b,c) in enumerate(rows):
        y=104+i*44
        s.rc(90,y,86,34,BR if i==2 else LG,1.0 if i==2 else 0.9,None if i==2 else "4 3")
        s.t(133,y+22,a,9,INK if i==2 else LG)
        s.rc(196,y,120,34,LG,0.9); s.t(256,y+22,b,10,LG)
        s.t(340,y+22,c,9,LG,anchor='start')
    s.t(380,344,"「美」皆当为「仪」：不是好看，是该有的样子",9,BR)
    s.t(380,378,"礼落在人的气象上",9,BR)
    s.save("lj1468a-wu-rong")

def f1469a():
    s=S(); s.t(380,52,"问孩子的答法",15,INK); s.t(380,80,"长则能，幼则未能——一句不虚",10,LG)
    s.rc(150,104,460,50,BR,1.1); s.t(380,134,"客问：某之子长幼？",9,INK)
    rows=[("国君之子","能从社稷之事","能御／未能御"),
          ("大夫之子","能从乐人之事","能正於乐人／未能"),
          ("士之子","能耕","能负薪／未能负薪")]
    for i,(a,b,c) in enumerate(rows):
        y=176+i*54
        s.rc(100,y,150,42,LG if i else BR,1.0,None if i==0 else "4 3"); s.t(175,y+27,a,9,INK if i==0 else LG)
        s.rc(270,y,190,42,LG,0.9,None); s.t(365,y+27,b,8,LG)
        s.rc(480,y,190,42,LG,0.9,"4 3"); s.t(575,y+27,c,8,LG)
    s.t(380,352,"不问才，只问事；不夸聪，只报能",9,BR)
    s.t(380,384,"如实，是答辞的敬",9,BR)
    s.save("lj1469a-san-shi")

def f1470a():
    s=S(); s.t(380,52,"有五种时候，不跑也不全拜",15,INK); s.t(380,80,"容不是死的，境一改，仪就改",10,LG)
    left=["执玉执龟筴","堂上","城上"]
    right=["武车：不式","介者：只肃拜"]
    s.rc(90,104,250,150,BR,1.1); s.t(215,126,"三不趋",10,INK)
    for i,a in enumerate(left):
        y=140+i*36
        s.t(215,y,"· "+a,9,LG)
    s.rc(420,104,250,150,LG,0.9,"4 3"); s.t(545,126,"二不",10,LG)
    for i,a in enumerate(right):
        y=150+i*44
        s.t(545,y,"· "+a,9,LG)
    s.t(380,290,"重器怕跌　近尊怕慢　狭地怕危",9,LG)
    s.t(380,320,"兵车尚武　甲胄不便",9,LG)
    s.t(380,362,"礼肯为不便让路，不肯为不愿让路",9,BR)
    s.t(380,390,"仪随所执、所处、所服而变",9,BR)
    s.save("lj1470a-bu-qu")

def f1471a():
    s=S(); s.t(380,52,"三处拜",15,INK); s.t(380,80,"肃拜是常，手拜是凶事的变",10,LG)
    s.rc(280,104,200,44,BR,1.1); s.t(380,132,"肃拜：低头",10,INK)
    rows=[("吉事虽有君赐","仍肃拜"),("为祖姑之尸","不手拜，肃拜"),
          ("为丧主（夫与长子）","稽颡"),("其馀轻丧","手拜")]
    for i,(a,b) in enumerate(rows):
        y=176+i*44
        s.rc(100,y,230,34,BR if i<2 else LG,1.0 if i<2 else 0.9,None if i<2 else "4 3")
        s.t(215,y+22,a,8,INK if i<2 else LG)
        s.rc(370,y,180,34,LG,0.9); s.t(460,y+22,b,9,LG)
    s.t(380,376,"赏赐与尊位，皆不改其常拜",9,BR)
    s.save("lj1471a-su-bai")

def f1472a():
    s=S(); s.t(380,52,"六个字",15,INK); s.t(380,80,"葛绖而麻带",10,BR)
    s.rc(150,110,200,64,BR,1.1); s.t(250,138,"首绖：麻→葛",10,INK); s.t(250,160,"变在首",8,LG)
    s.rc(410,110,200,64,LG,0.9,"4 3"); s.t(510,138,"腰　带：麻",10,LG); s.t(510,160,"终始不变",8,LG)
    s.t(380,204,"既虞、卒哭，其时乃变",9,LG)
    s.rc(160,232,440,52,LG,0.9); s.t(380,256,"妇人质，少变",9,LG); s.t(380,276,"有除而无变",10,BR)
    s.t(380,322,"变有其时，守有其处",9,BR)
    s.t(380,362,"身上总要有一处不肯换",9,BR)
    s.save("lj1472a-ge-jing")

f1468a(); f1469a(); f1470a(); f1471a(); f1472a()
print("ok")
