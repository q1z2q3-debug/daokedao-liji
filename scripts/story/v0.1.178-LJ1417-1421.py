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

def f1417a():
    s=S(); s.t(380,52,"位不能空着",15,INK); s.t(380,80,"邻君来吊，本国君代子为主",10,LG)
    s.rc(70,120,170,60,BR,1.1); s.t(155,146,"邻国之君",9,OCH); s.t(155,168,"来吊",8,LG)
    s.rc(295,120,170,60,BR,1.1); s.t(380,146,"本国之君",9,OCH); s.t(380,168,"为主・拜宾",8,LG)
    s.rc(520,120,170,60,LG,0.9,dash="4 3"); s.t(605,146,"丧子",9,LG); s.t(605,168,"北面哭・不拜",8,LG)
    s.ln(240,150,295,150,BR,0.9); s.ln(465,150,520,150,LG,0.9)
    s.t(380,214,"吊者有两位：一位受，一位哭",9,LG)
    s.rc(155,244,450,48,LG,0.9); s.t(380,272,"吊服随主人之节：未成服则不锡衰",9,INK)
    s.t(380,320,"已葬而必免：尊者一动，卑者易容",9,BR)
    s.t(380,364,"服不能过其位",9,BR)
    s.save("lj1417a-jun-dai-zhu")

def f1418a():
    s=S(); s.t(380,52,"先把孝服脱下来",15,INK); s.t(380,80,"养有疾者不丧服，死则如素无服",10,LG)
    st=[("有丧在身",110,LG),("养疾：脱服",290,BR),("既死：为主",470,BR),("服如素无",650,BR)]
    for txt,x,c in st:
        s.rc(x-70,124,140,56,c,1.0 if c==BR else 0.9,dash=None if c==BR else "4 3")
        s.t(x,152,txt,9,INK if c==BR else LG)
    for i in range(3):
        s.ln(st[i][1]+70,152,st[i+1][1]-70,152,BR,0.9)
    s.t(380,212,"去凶衣，为病人留一点生气",9,LG)
    s.rc(150,242,460,44,LG,0.9,"4 3"); s.t(380,270,"非养者来主：不必换下自己的孝服",9,LG)
    s.t(380,320,"养尊者必易服，养卑者不必",9,BR)
    s.t(380,364,"同过事的人，才共有变",9,BR)
    s.save("lj1418a-yang-bu-fu")

def f1419a():
    s=S(); s.t(380,52,"没有位置时，降一格",15,INK); s.t(380,80,"妾无妾祖姑，易牲而祔於女君",10,LG)
    s.rc(240,116,280,52,LG,0.9,dash="4 3"); s.t(380,138,"妾死，当祔妾祖姑",9,LG); s.t(380,158,"而此家从无妾祖姑",8,BR)
    s.ln(380,168,380,196,BR,0.9)
    s.rc(240,196,280,52,BR,1.0); s.t(380,218,"易其牲，降一等",9,OCH); s.t(380,238,"祔於女君（適祖姑）",8,INK)
    s.t(380,278,"位尽则降，降不废祭",9,BR)
    s.rc(180,300,180,44,LG,0.9); s.t(270,326,"女君少牢／妾特牲",8,LG)
    s.rc(400,300,180,44,LG,0.9); s.t(490,326,"女君特牲／妾特豚",8,LG)
    s.t(380,372,"礼不许把无位者一脚踢开",9,BR)
    s.save("lj1419a-yi-sheng")

def f1420a():
    s=S(); s.t(380,52,"一场丧事，两处做主",15,INK); s.t(380,80,"虞卒哭在寝，祔在庙",10,LG)
    s.rc(90,110,250,62,BR,1.0); s.t(215,136,"寝：虞・卒哭",9,OCH); s.t(215,158,"夫若子主之",8,LG)
    s.rc(420,110,250,62,BR,1.0); s.t(545,136,"庙：祔",9,OCH); s.t(545,158,"舅主之",8,LG)
    s.ln(380,126,380,166,BR,1.0,"5 4")
    s.t(380,198,"所祔者，正是舅之母",9,LG)
    s.rc(150,228,460,42,LG,0.9,"4 3"); s.t(380,254,"谁与被祭者最近，谁做主",9,BR)
    s.t(380,300,"士不摄大夫　唯宗子可摄大夫",8,LG)
    s.t(380,330,"兄弟自远归，主人不免而为主",8,LG)
    s.t(380,368,"位置有人站着，赶回来的人不顶替",9,BR)
    s.save("lj1420a-zhu-zhi-fen")

def f1421a():
    s=S(); s.t(380,52,"一半给活人看",15,INK); s.t(380,80,"陈器之道：多陈省纳，省陈尽纳",10,LG)
    s.rc(110,116,220,64,LG,0.9); s.t(220,142,"陈（壙外）",9,OCH); s.t(220,164,"给人看",8,LG)
    s.rc(430,116,220,64,LG,0.9); s.t(540,142,"纳（壙中）",9,OCH); s.t(540,164,"给死者留",8,LG)
    s.ln(330,148,430,148,BR,0.9); s.t(380,138,"两件事",8,BR)
    s.rc(110,214,220,56,BR,1.0); s.t(220,238,"宾客之器：多陈",9,INK); s.t(220,258,"以多为荣",8,LG)
    s.rc(430,214,220,56,BR,1.0); s.t(540,238,"而省纳",9,INK); s.t(540,258,"壙有常数",8,LG)
    s.rc(110,286,220,50,LG,0.9,"4 3"); s.t(220,308,"主人之器：省陈",9,LG); s.t(220,328,"以节为礼",8,LG)
    s.rc(430,286,220,50,LG,0.9,"4 3"); s.t(540,308,"而尽纳",9,LG); s.t(540,328,"不损于礼",8,LG)
    s.t(380,372,"外可以多，内必须有数",9,BR)
    s.save("lj1421a-chen-na")

f1418a()
print("ok")
