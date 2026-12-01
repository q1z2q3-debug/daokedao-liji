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
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")

def f1433a():
    s=S(); s.t(380,52,"谁能追多远",15,INK); s.t(380,80,"不王不禘：追远的资格",10,LG)
    rows=[("王","禘所自出，以祖配之",110,560,BR),("诸侯","及大祖",160,460,LG),("大夫・士","空祫及高祖",210,360,BR)]
    for a,b,y,w,c in rows:
        s.rc(380-w/2,y,w,44,c,1.0 if c==BR else 0.9,"4 3" if c==LG else None)
        s.t(380,y+20,a,9,INK if c==BR else LG); s.t(380,y+36,b,8,LG)
    s.t(380,272,"坛墠空祫：无庙者，祭之於坛",9,LG)
    s.t(380,312,"位降一等，所追便近一代",9,BR)
    s.t(380,352,"追远先问资格，不问孝心",9,BR)
    s.save("lj1433a-si-jie")

def f1434a():
    s=S(); s.t(380,52,"一族往三个方向",15,INK); s.t(380,80,"上尊尊，下亲亲，旁合族",10,LG)
    s.rc(300,104,160,42,BR,1.0); s.t(380,130,"祖祢",9,INK)
    s.rc(300,180,160,42,BR,1.0); s.t(380,206,"己身",9,OCH)
    s.rc(300,256,160,42,LG,0.9,"4 3"); s.t(380,282,"子孙",9,LG)
    s.ln(380,146,380,180,BR,0.9); s.t(430,168,"尊尊",9,OCH)
    s.ln(380,222,380,256,BR,0.9); s.t(430,244,"亲亲",9,OCH)
    s.rc(80,180,150,50,LG,0.9,"4 3"); s.t(155,202,"昆弟",9,LG); s.t(155,220,"合族以食",8,LG)
    s.rc(530,180,150,50,LG,0.9,"4 3"); s.t(605,202,"昆弟",9,LG); s.t(605,220,"序以昭穆",8,LG)
    s.ln(230,205,300,205,BR,0.9); s.ln(460,205,530,205,BR,0.9)
    s.t(380,330,"三向俱治，别以礼义，人道乃尽",9,BR)
    s.t(380,370,"一族三轴，缺一则不至",9,BR)
    s.save("lj1434a-san-xiang")

def f1435a():
    s=S(); s.t(380,52,"先做五件事",15,INK); s.t(380,80,"治亲・报功・举贤・使能・存爱",10,LG)
    s.rc(120,112,520,46,LG,0.9); s.t(380,140,"治亲　报功　举贤　使能　存爱",9,INK)
    s.t(380,186,"由近及远，由显及隐",9,LG)
    s.rc(140,212,480,44,BR,1.0); s.t(380,240,"五者一得，民无不足",9,INK)
    s.rc(140,268,480,44,LG,0.9,"4 3"); s.t(380,296,"一物纰缪，民莫得其死",9,LG)
    s.t(380,336,"不是五件好事，是五根柱子",9,BR)
    s.t(380,376,"政之难，在不可偏",9,BR)
    s.save("lj1435a-wu-xian")

def f1436a():
    s=S(); s.t(380,52,"合与别，两件事",15,INK); s.t(380,80,"同姓从宗，异姓主名",10,LG)
    s.rc(110,112,240,56,BR,1.0); s.t(230,136,"同姓：从宗",9,OCH); s.t(230,158,"合族属",8,LG)
    s.rc(410,112,240,56,BR,1.0); s.t(530,136,"异姓：主名",9,OCH); s.t(530,158,"治际会",8,LG)
    s.t(380,196,"一以宗合，一以名别",9,LG)
    s.rc(150,222,460,44,LG,0.9); s.t(380,250,"名著而男女有别",9,INK)
    s.t(380,292,"名乱则人伦乱：卫宣・楚平",8,LG)
    s.t(380,330,"合不是混，先排好再合",9,BR)
    s.t(380,370,"关系先正名，后论情",9,BR)
    s.save("lj1436a-cong-zong")

def f1437a():
    s=S(); s.t(380,52,"六条算法",15,INK); s.t(380,80,"服术有六：一切服制由此推出",10,LG)
    rows=[("亲亲","父母为首",106,BR),("尊尊","君为首",156,BR),("名","世母叔母之属",206,LG),
          ("出入","嫁者与在室",256,LG),("长幼","成人与殇",306,LG),("从服","从其所从",356,LG)]
    for a,b,y,c in rows:
        s.rc(230,y-14,300,28,c,1.0 if c==BR else 0.9,"4 3" if c==LG else None)
        s.t(330,y+4,a,9,INK if c==BR else LG); s.t(516,y+4,b,8,LG,anchor='end')

    s.save("lj1437a-liu-shu")

f1433a(); f1434a(); f1435a(); f1436a(); f1437a()
print("ok")
