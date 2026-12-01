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

def f1438a():
    s=S(); s.t(380,52,"跟着谁，就服谁",15,INK); s.t(380,80,"六条径，皆从一人起",10,LG)
    s.rc(330,108,100,42,BR,1.0); s.t(380,134,"我",11,OCH)
    pts=[(150,190,"属从","有亲而及党"),(380,190,"徒从","无亲而空服"),(610,190,"有服无服","我被厌"),
         (150,280,"无服有服","我犹服"),(380,280,"重而轻","从我降"),(610,280,"轻而重","从我升")]
    for x,y,_,_ in pts:
        s.ln(380,150,x,y,LG,0.9)
    for x,y,a,b in pts:
        c=BR if a in("属从","重而轻") else LG
        s.rc(x-80,y,160,50,c,1.0 if c==BR else 0.9,None if c==BR else "4 3")
        s.t(x,y+22,a,9,INK if c==BR else LG); s.t(x,y+40,b,8,LG)
    s.t(380,352,"六等所服，皆非己亲",9,BR)
    s.t(380,376,"从人者不依己身",9,BR)
    s.save("lj1438a-liu-deng")

def f1439a():
    s=S(); s.t(380,52,"两股绳，一条线",15,INK); s.t(380,80,"仁向上，义向下",10,LG)
    s.ln(380,300,380,104,P,0)
    for y,a in [(122,"祖"),(196,"父"),(270,"身")]:
        s.rc(330,y-16,100,32,LG,0.9,"4 3"); s.t(380,y+5,a,9,LG)
    s.ln(250,284,250,110,BR,1.0); s.t(250,100,"↑",12,BR); s.t(190,150,"仁",10,BR); s.t(190,168,"上而轻",8,LG)
    s.ln(510,110,510,284,BR,1.0); s.t(510,300,"↓",12,BR); s.t(570,190,"义",10,BR); s.t(570,208,"下而重",8,LG)
    s.t(250,232,"恩重：三年",8,BR); s.t(510,232,"义重：齐衰",8,BR)
    s.t(380,340,"父—祖—远祖",9,LG)
    s.t(380,376,"两把尺子，量一条线",9,BR)
    s.save("lj1439a-liang-suo")

def f1440a():
    s=S(); s.t(380,52,"同席不同列",15,INK); s.t(380,80,"合族有恩，齿列有位",10,LG)
    s.rc(200,104,360,34,LG,0.9); s.t(380,126,"族食燕饮：合族",9,LG)
    s.rc(280,150,200,44,BR,1.0); s.t(380,178,"君",12,OCH)
    s.rc(150,214,150,36,LG,0.9,"4 3"); s.t(225,237,"族人甲",8,LG)
    s.rc(330,214,100,36,LG,0.9,"4 3"); s.t(380,237,"族人乙",8,LG)
    s.rc(460,214,150,36,LG,0.9,"4 3"); s.t(535,237,"族人丙",8,LG)
    s.ln(120,268,640,268,LINE,1.0); s.t(380,286,"位：齿列也，非情也",9,BR)
    s.t(380,322,"叔父是臣，兄是臣",9,LG)
    s.t(380,376,"亲可叙，位不可借",9,BR)
    s.save("lj1440a-tong-shi")

def f1441a():
    s=S(); s.t(380,52,"谁站在祭前",15,INK); s.t(380,80,"一统，故一处",10,LG)
    s.rc(120,110,220,120,BR,1.0); s.t(230,140,"宗子",11,OCH); s.t(230,164,"主祭",9,LG); s.t(230,188,"承祖",9,LG); s.t(230,212,"服斩",9,LG)
    s.rc(430,110,220,120,LG,0.9,"4 3"); s.t(540,140,"庶子",11,LG); s.t(540,164,"不祭",9,LG); s.t(540,188,"不斩",9,LG); s.t(540,212,"避宗",9,LG)
    s.ln(340,170,430,170,BR,1.0); s.t(385,158,"让",10,BR); s.t(385,190,"一步",8,LG)
    s.t(380,268,"祭权归一，宗乃可辨",9,LG)
    s.t(380,304,"上避君，下避宗",9,BR)
    s.t(380,376,"让出即是尊",9,BR)
    s.save("lj1441a-rang-chu")

def f1442a():
    s=S(); s.t(380,52,"一身属五宗",15,INK); s.t(380,80,"一条不动，四条随代",10,LG)
    s.ln(300,300,180,300,LG,0.9)
    s.ln(430,300,500,250,LG,0.9); s.ln(430,300,530,204,LG,0.9)
    s.ln(430,300,560,158,LG,0.9); s.ln(430,300,590,112,LG,0.9)
    s.rc(300,280,110,44,BR,1.2); s.t(355,306,"己身",10,OCH)
    s.rc(60,278,140,44,BR,1.0); s.t(130,300,"大宗",9,BR); s.t(130,316,"百世不迁",8,LG)
    for y,a,x in [(228,"祢",480),(182,"祖",510),(136,"曾祖",540),(90,"高祖",570)]:
        s.rc(x,y-16,100,32,LG,0.9,"4 3"); s.t(x+50,y+5,a,8,LG)
    s.t(470,332,"小宗四：五世则迁",8,BR)
    s.t(380,352,"宗在线上，不在人上",9,BR)
    s.t(380,380,"尊祖故敬宗",9,BR)
    s.save("lj1442a-yi-shen-wu-zong")

f1438a(); f1439a(); f1440a(); f1441a(); f1442a()
print("ok")
