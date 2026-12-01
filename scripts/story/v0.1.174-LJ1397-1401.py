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

def f1397a():
    s=S(); s.t(380,52,"哪一步可以快",15,INK); s.t(380,80,"急葬者即葬即虞，卒哭仍待三月",10,LG)
    s.t(112,112,"常礼",8,LG,"start")
    s.ln(120,126,640,126,BR,1.6); s.dot(380,126,3.4,BR); s.dot(640,126,3.4,BR)
    s.t(380,116,"三月而葬",8,LG); s.t(640,146,"三月卒哭",8,LG)
    s.t(112,196,"急葬",8,OCH,"start")
    s.ln(120,210,640,210,OCH,1.4,dash="5 4"); s.dot(300,210,3.4,OCH); s.dot(640,210,3.4,OCH)
    s.t(120,230,"死",8,OCH); s.t(300,230,"即葬即虞",8,OCH); s.t(640,230,"仍待三月",8,OCH)
    s.rc(220,254,160,50,BR,1.0); s.t(300,284,"虞：安神，宜速",9,INK)
    s.rc(420,254,220,50,LG,0.9,dash="4 3"); s.t(530,278,"卒哭：夺哀",9,LG); s.t(530,296,"须待人缓",8,LG)
    s.t(380,340,"礼可为困境让步，不替哀情作主",9,BR)
    s.save("lj1397a-bao-zang")

def f1398a():
    s=S(); s.t(380,52,"三套秩序各自成立",15,INK); s.t(380,80,"父母之丧偕：葬先轻，祭先重，服从重",10,LG)
    s.t(150,116,"葬",10,OCH); s.t(380,116,"虞祔",10,OCH); s.t(610,116,"服",10,OCH)
    s.rc(90,132,130,60,BR,1.0); s.t(155,156,"母先葬",9,INK); s.t(155,178,"轻在前",8,LG)
    s.rc(90,200,130,60,LG,0.9,dash="4 3"); s.t(155,224,"父后葬",9,LG); s.t(155,246,"重在后",8,LG)
    s.rc(320,150,130,60,BR,1.0); s.t(385,174,"先虞父",9,INK); s.t(385,196,"重在前",8,LG)
    s.rc(320,218,130,60,LG,0.9,dash="4 3"); s.t(385,242,"后虞母",9,LG); s.t(385,264,"轻在后",8,LG)
    s.rc(550,150,130,60,BR,1.1); s.t(615,174,"斩衰不变",9,INK); s.t(615,196,"葬母亦斩",8,LG)
    s.t(615,242,"卒事反重",9,LG)
    s.t(380,300,"先葬者不虞祔，待后事",9,LG)
    s.save("lj1398a-san-xu")

def f1399a():
    s=S(); s.t(380,52,"尊的两条边",15,INK); s.t(380,80,"降止於子，不及於孙；尊不得主卑之丧",10,LG)
    s.rc(140,124,150,56,BR,1.0); s.t(215,150,"大夫",9,INK); s.t(215,170,"降其庶子大功",9,LG)
    s.ln(215,180,215,206,BR,1.2); s.t(240,196,"降",8,OCH)
    s.rc(140,206,150,56,LG,0.9); s.t(215,232,"庶子",9,LG); s.t(215,252,"大功",9,LG)
    s.ln(215,262,215,288,BR,1.2,dash="4 3"); s.t(240,278,"不降",8,OCH)
    s.rc(140,288,150,56,BR,1.0); s.t(215,314,"庶子之子",9,INK); s.t(215,334,"为父三年",9,LG)
    s.rc(500,124,180,70,LG,0.9,dash="4 3"); s.t(590,150,"士之丧无主",9,LG); s.t(590,174,"大夫不敢摄主",9,LG)
    s.t(380,360,"权力有位，亦有界",9,BR)
    s.save("lj1399a-bu-yan-sun")

def f1400a():
    s=S(); s.t(380,52,"名可授，恩不可推",15,INK); s.t(380,80,"为慈母之父母无服",10,LG)
    s.rc(290,110,180,50,BR,1.0); s.t(380,140,"父命为母子",9,INK)
    s.ln(380,160,380,186,BR,1.2)
    s.rc(250,186,260,56,BR,1.1); s.t(380,212,"慈母：服如母",9,OCH); s.t(380,232,"恩止於其身",8,LG)
    s.ln(380,242,380,268,LG,1.1,dash="4 3")
    s.rc(270,268,220,56,LG,0.9,dash="4 3"); s.t(380,294,"慈母之父母：无服",9,LG); s.t(380,314,"恩不能及",8,LG)
    s.t(380,360,"借来之亲，服亦有借有还",9,BR)
    s.save("lj1400a-en-bu-ji")

def f1401a():
    s=S(); s.t(380,52,"不贰隆：一身不能两满",15,INK); s.t(380,80,"夫为人后者，其妻为舅姑大功",10,LG)
    s.t(200,116,"所后之家",9,OCH); s.t(560,116,"本生之家",9,OCH)
    s.rc(120,132,160,70,BR,1.0); s.t(200,158,"夫：服如常",9,INK); s.t(200,180,"妻：服如常",9,LG)
    s.rc(480,132,160,70,LG,0.9); s.t(560,158,"夫：期",9,INK); s.t(560,180,"妻：大功",9,OCH)
    s.ln(280,168,480,168,BR,1.0,dash="4 3"); s.t(380,158,"分",8,LG)
    s.t(380,240,"夫降一等，妻亦降一等",9,BR)
    s.t(380,268,"不论识前舅姑与否",9,LG)
    s.t(380,360,"所从者一，则服亦一",9,BR)
    s.save("lj1401a-bu-er")

for fn in [f1397a,f1398a,f1399a,f1400a,f1401a]: fn()
print("story174 ok")
