# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG, LINE
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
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
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s,t1,t2): s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2420():
    s=S(); head(s,"帮不上忙，就别问那件事","君子不以辞尽人")
    s.t(190,96,"有道之世",8.4,BR); s.t(190,116,"行有枝叶",7.2,INK)
    s.t(570,96,"无道之世",8.4,LG); s.t(570,116,"辞有枝叶",7.2,INK)
    s.ln(330,82,330,128,OCH,1.2)
    s.ln(70,142,690,142,LINE,1.0,"5,4")
    rows=[("不能赙","不问其所费"),("不能馈","不问其所欲"),("不能馆","不问其所舍")]
    for i,(a,b) in enumerate(rows):
        y=160+i*36
        s.t(230,y+18,a,7.6,LG); s.t(320,y+18,"→",8,LG); s.t(450,y+18,b,7.6,INK)
    s.t(380,282,"问了帮不上，问就是羞辱",7.8,BR)
    s.t(380,308,"君子之接如水，小人之接如醴",7.4,INK)
    s.t(380,334,"水淡而成，醴甜而坏",7.2,LG)
    s.t(380,362,"我上一次问，是能帮还是只想知道",7.0,LG)
    s.save("lj2420a-bu-yi-ci")

def a2421():
    s=S(); head(s,"夸人是要付资源的","君子不以口誉人，则民作忠")
    rows=[("问人之寒","则衣之"),("问人之饥","则食之"),("称人之美","则爵之")]
    for i,(a,b) in enumerate(rows):
        y=88+i*44
        s.rc(120,y,180,34,LG,1.0); s.t(210,y+22,a,7.8,LG)
        s.t(320,y+22,"→",9,LG)
        s.rc(360,y,180,34,BR,1.1); s.t(450,y+22,b,7.8,BR)
    s.ln(70,232,690,232,LINE,1.0,"5,4")
    s.t(380,256,"誉，绳也：称赞要像墨绳，先量过",7.6,INK)
    s.t(380,282,"话一出口，就得跟上东西",7.6,BR)
    s.t(380,308,"上面不空夸，下面才不虚应",7.2,LG)
    s.t(380,344,"我上次夸人，给了什么",7.4,LG)
    s.save("lj2421a-kou-yu")

def a2422():
    s=S(); head(s,"开头拒绝怨小，中途失信怨大","口惠而实不至，怨灾及其身")
    s.rc(110,90,220,52,LG,1.0); s.t(220,112,"诺而不与",8.4,INK); s.t(220,132,"其责大",6.8,LG)
    s.rc(430,90,220,52,BR,1.1); s.t(540,112,"发初不与",8.4,BR); s.t(540,132,"其责小",6.8,LG)
    s.t(380,166,"与其有诺责也，宁有已怨",8.0,BR)
    s.ln(70,184,690,184,LINE,1.0,"5,4")
    s.t(380,208,"言笑晏晏，信誓旦旦",7.8,INK)
    s.t(380,234,"不思其反，反是不思，亦已焉哉",7.6,INK)
    s.t(380,262,"怨恨不是因为没得到，是因为曾经信过",7.6,BR)
    s.t(380,290,"《氓》那个男人，是全篇最好的反面标本",7.0,LG)
    s.t(380,326,"我有没有一句话，许了还没做",7.4,LG)
    s.save("lj2422a-kou-hui")

def a2423():
    s=S(); head(s,"不劝你朴素，只劝你别空","情欲信，辞欲巧")
    s.rc(150,92,180,52,BR,1.2); s.t(240,114,"情",10.4,OCH); s.t(240,134,"欲信",7.8,BR)
    s.rc(430,92,180,52,LG,1.2); s.t(520,114,"辞",10.4,INK); s.t(520,134,"欲巧",7.8,INK)
    s.t(380,128,"＋",9,LG)
    s.ln(70,164,690,164,LINE,1.0,"5,4")
    s.t(380,188,"情疏而貌亲，在小人则穿窬之盗",7.6,INK)
    s.t(380,214,"外貌为好，内怀奸盗",7.2,LG)
    s.t(380,242,"巧谓顺而说，与巧言令色不同",7.4,BR)
    s.t(380,270,"整部《表记》讲仪表，最后没有叫人去掉文饰",7.0,LG)
    s.t(380,296,"里面要真，外面要巧",7.8,OCH)
    s.t(380,330,"我的情，信不信；我的辞，巧不巧",7.4,LG)
    s.save("lj2423a-qing-xin")

for f in (a2420,a2421,a2422,a2423): f()
print("story done")
