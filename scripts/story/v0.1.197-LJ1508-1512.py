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












def f1508a():
    s=S(); s.t(380,52,"一个牲头",15,INK); s.t(380,80,"口朝尊者，祭先取耳",10,LG)
    s.rc(110,106,240,84,LG,0.9,"4 3"); s.t(230,134,"进喙",12,LG); s.t(230,160,"口向尊者",9,LG); s.t(230,184,"不以背向人",8,BR)
    s.rc(410,106,240,84,BR,1.1); s.t(530,134,"祭耳",12,INK); s.t(530,160,"先取耳",9,LG); s.t(530,184,"耳出见也",8,LG)
    s.t(380,222,"口向人则敬，背向人则慢",9,BR)
    s.rc(160,246,440,48,LG,0.9); s.t(380,268,"不是贵耳，是取之便",8,LG); s.t(380,286,"向人、顺物",8,LG)
    s.t(380,330,"向着人",9,LG)
    s.t(380,364,"顺着物",9,BR)
    s.t(380,394,"礼在极细处仍守此二者",9,LG)
    s.save("lj1508a-jin-hui")

def f1509a():
    s=S(); s.t(380,52,"一尊酒摆哪里",15,INK); s.t(380,80,"以酌者之左为上尊",10,LG)
    s.rc(560,104,140,34,LG,0.9); s.t(630,127,"设尊者",8,LG)
    s.rc(60,104,140,34,LG,0.9,"4 3"); s.t(130,127,"酌者",8,LG)
    s.rc(250,150,70,44,BR,1.1); s.t(285,170,"南",10,INK); s.t(285,188,"上尊",8,LG)
    s.rc(440,150,70,44,LG,0.9,"4 3"); s.t(475,170,"北",10,LG); s.t(475,188,"下",8,LG)
    s.t(380,222,"两人所尚之左右相反",9,BR)
    s.t(380,252,"而同以南为上",9,LG)
    s.rc(160,276,440,46,LG,0.9); s.t(380,298,"我之左，正是彼之右",8,LG); s.t(380,316,"摆东西，先站到对面想",8,LG)
    s.t(380,358,"位不从自己出发",9,LG)
    s.t(380,390,"从用者出发",9,BR)
    s.save("lj1509a-shang-zun")

def f1510a():
    s=S(); s.t(380,52,"壶也有脸",15,INK); s.t(380,80,"尊壶者面其鼻",10,LG)
    s.rc(150,106,200,90,LG,0.9,"4 3"); s.t(250,132,"壶",14,LG); s.t(250,158,"鼻即壶嘴",8,LG); s.t(250,184,"面中则向人",8,BR)
    s.rc(430,106,180,90,LG,0.9,"4 3"); s.t(520,132,"饮者",12,LG); s.t(520,158,"受其向",8,LG)
    s.ln(350,150,430,150,BR,1.2); s.t(390,140,"向",8,BR)
    s.t(380,228,"鼻在面中，言乡人也",9,BR)
    s.rc(160,252,440,48,LG,0.9); s.t(380,274,"壶嘴朝谁，酒就为谁",8,LG); s.t(380,292,"朝向即心意：器亦有礼",8,LG)
    s.t(380,334,"今日茶礼：壶嘴不朝客",9,LG)
    s.t(380,368,"这一节的余脉",9,BR)
    s.t(380,394,"器有向，向有礼",9,LG)
    s.save("lj1510a-mian-bi")

def f1511a():
    s=S(); s.t(380,52,"站着还是坐着",15,INK); s.t(380,80,"有折俎，不坐",10,LG)
    rows=["饮酒者","禨者（沐后饮）","醮者（冠时酌）"]
    for i,v in enumerate(rows):
        y=104+i*36
        s.rc(100,y,190,28,LG,0.9,"4 3"); s.t(195,y+19,v,8,LG)
    s.rc(320,100,300,106,BR,1.1); s.t(470,132,"有折俎：不坐",11,INK); s.t(470,158,"折俎尊",9,LG); s.t(470,184,"身不敢安",8,LG)
    s.t(380,232,"彻之乃坐",9,BR)
    s.rc(160,256,440,48,LG,0.9); s.t(380,278,"尊物在侧，坐着就是失礼",8,LG); s.t(380,296,"敬要用整个站姿去说",8,LG)
    s.t(380,338,"不只敬在心",9,LG)
    s.t(380,372,"还要敬在身",9,BR)
    s.save("lj1511a-bu-zuo")

def f1512a():
    s=S(); s.t(380,52,"六个字收一段",15,INK); s.t(380,80,"末步爵，不尝羞",10,LG)
    s.rc(120,106,220,70,LG,0.9,"4 3"); s.t(230,132,"步爵",11,LG); s.t(230,156,"行酒一轮轮",8,LG)
    s.rc(420,106,220,70,BR,1.1); s.t(530,132,"末",11,INK); s.t(530,156,"到了尽头",8,LG)
    s.t(380,208,"饮至末，羞止",9,BR)
    s.rc(110,232,240,64,LG,0.9,"4 3"); s.t(230,256,"开头",10,LG); s.t(230,282,"先饭而后己",8,LG)
    s.rc(410,232,240,64,LG,0.9,"4 3"); s.t(530,256,"结尾",10,LG); s.t(530,282,"末步爵",8,LG)
    s.t(380,320,"一头一尾都有人",9,LG)
    s.rc(160,340,440,42,LG,0.9); s.t(380,362,"礼之难，常在首尾两处",8,LG)
    s.t(380,392,"开头要让人，结尾要收得住",9,BR)
    s.save("lj1512a-mo-jue")

f1508a(); f1509a(); f1510a(); f1511a(); f1512a()
print("ok")
