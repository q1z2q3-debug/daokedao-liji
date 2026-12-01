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

def f1387a():
    s=S(); s.t(380,52,"身从与礼从：两种近",15,INK); s.t(380,80,"近臣即服，余臣限内服、限外不税",10,LG)
    s.t(220,116,"近臣（阍寺之属）",9,OCH)
    s.ln(220,130,220,190,BR,1.4)
    s.rc(140,190,160,54,BR,1.1); s.t(220,214,"君服斯服",10,OCH); s.t(220,234,"不问期限",8,LG)
    s.t(560,116,"余臣（介・行人・宰・史）",9,OCH)
    s.ln(560,130,560,190,LG,1.2)
    s.rc(470,190,180,54,LG,0.9); s.t(560,214,"限内：从而服",9,BR); s.t(560,234,"限外：不从而税",9,LG)
    s.t(380,282,"近者以身相从，远者以礼相从",9,BR)
    s.t(380,352,"两种近，两套规矩",9,BR)
    s.save("lj1387a-jin-chen")

def f1388a():
    s=S(); s.t(380,52,"不待君知：制度自运行",15,INK); s.t(380,80,"君在外未知丧，在国之臣已依限而服",10,LG)
    s.rc(120,130,160,56,LG,0.9,dash="5 3"); s.t(200,156,"君",11,INK); s.t(200,178,"出外，未知丧",8,LG)
    s.rc(480,130,160,56,BR,1.1); s.t(560,156,"在国之臣",10,OCH); s.t(560,178,"已服",9,BR)
    s.ln(280,158,480,158,BR,1.0,dash="4 3")
    s.t(380,150,"待",8,LG)
    s.t(380,216,"不必请示，不必等知",9,BR)
    s.rc(280,240,200,50,LG,0.9); s.t(380,270,"依限著服，自若寻常",9,OCH)
    s.t(380,352,"凡从服者，悉然也",9,BR)
    s.save("lj1388a-bu-dai-jun")

def f1389a():
    s=S(); s.t(380,52,"哀之台阶：杖的退场",15,INK); s.t(380,80,"愈祭愈远，杖愈退",10,LG)
    s.t(200,120,"虞（寝）",10,OCH); s.t(540,120,"祔（祖庙）",10,OCH)
    s.rc(120,136,180,100,LG,0.9); s.t(210,172,"寝",10,INK)
    s.ln(210,192,210,222,BR,2.2)
    s.t(210,252,"杖止於门外",8,BR)
    s.rc(470,136,180,100,LG,0.9,dash="4 3"); s.t(560,172,"庙堂",10,LG)
    s.t(560,210,"杖不升堂",9,BR)
    s.t(560,252,"愈尊愈敛",8,LG)
    s.t(380,300,"两个「不」字，写的是哀的退潮",9,BR)
    s.t(380,352,"礼不催人止哀，只给哀安排台阶",9,BR)
    s.save("lj1389a-yu-bu-ru")

def f1390a():
    s=S(); s.t(380,52,"因缺得位：借来的服",15,INK); s.t(380,80,"无適立庶，庶子为君母后；所从亡则已",10,LG)
    s.t(380,116,"无適子",9,LG)
    s.rc(290,130,180,44,LG,0.9,dash="5 3"); s.t(380,158,"庶子为后",10,INK)
    s.ln(380,174,380,196,BR,1.2)
    s.rc(290,196,180,44,BR,1.1); s.t(380,224,"为君母服",9,OCH)
    s.ln(380,240,380,262,LG,1.2,dash="3 3")
    s.rc(290,262,180,44,LG,0.9,dash="4 3"); s.t(380,290,"君母卒：不复服其党",9,LG)
    s.t(380,352,"位可以补，义不能借",9,BR)
    s.save("lj1390a-tu-cong")

def f1391a():
    s=S(); s.t(380,52,"尺寸即礼：义的可量处",15,INK); s.t(380,80,"首绖大搹，要绖去五分一，杖如要绖",10,LG)
    s.t(140,140,"首绖",9,OCH); s.rc(160,148,90,40,BR,2.6)
    s.t(300,168,"大搹（一握）",8,LG,"start")
    s.t(140,220,"要绖",9,OCH); s.rc(160,228,72,40,BR,2.1)
    s.t(300,248,"去五分一",8,LG,"start")
    s.t(140,292,"杖",9,OCH); s.rc(160,300,72,26,BR,2.1)
    s.t(300,316,"大如要绖",8,LG,"start")
    s.t(380,352,"首尊要卑，故粗细则然；同在下者，同一等",9,BR)
    s.save("lj1391a-wu-fen")

for fn in [f1387a,f1388a,f1389a,f1390a,f1391a]: fn()
print("story172 ok")
