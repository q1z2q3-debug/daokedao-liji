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

def f1528a():
    s=S(); s.t(380,52,"一个人，一盏灯",15,INK); s.t(380,80,"照得亮自己，照不亮一屋子人",10,LG)
    s.rc(230,100,300,110,LG,0.9,"4 3")
    s.t(380,128,"发虑宪",10,LG); s.t(380,152,"求善良",10,LG); s.t(380,176,"足以謏闻",11,BR)
    s.ln(120,222,640,222,LINE,0.9)
    s.t(200,246,"一小善",10,LG); s.t(380,246,"一人之名",10,LG); s.t(560,246,"众不随",10,BR)
    s.t(380,290,"疏：此是人身上小善",9,LG)
    s.t(380,316,"故小有声闻",9,BR)
    s.rc(160,336,440,40,LG,0.9); s.t(380,360,"恩未被物，则动不了人",9,INK)
    s.save("lj1528a-xiao-shan")

def f1529a():
    s=S(); s.t(380,52,"屈身，与亲手",15,INK); s.t(380,80,"就贤体远，恩乃及物",10,LG)
    s.rc(110,102,230,84,LG,0.9,"4 3"); s.t(225,128,"就贤",11,LG); s.t(225,152,"躬下之",9,BR); s.t(225,174,"把身段放低",8,LG)
    s.rc(420,102,230,84,LG,0.9,"4 3"); s.t(535,128,"体远",11,LG); s.t(535,152,"犹亲也",9,BR); s.t(535,174,"把心量放宽",8,LG)
    s.t(380,222,"恩被於外，人肯跟着走",9,BR)
    s.ln(120,246,640,246,LINE,0.9)
    s.t(380,272,"动众：随人而动",10,LG)
    s.t(380,298,"化民：由人自成",10,BR)
    s.rc(160,318,440,44,LG,0.9); s.t(380,340,"识见犹浅，仁义未备",8,LG); s.t(380,358,"故止於动，未至於化",9,BR)
    s.save("lj1529a-jiu-xian")

def f1530a():
    s=S(); s.t(380,52,"三级台阶",15,INK); s.t(380,80,"一级比一级难，一级比一级深",10,LG)
    steps=[("謏闻","名止於身",0),("动众","恩被於外",1),("化民成俗","必由学",2)]
    for i,(a,b,k) in enumerate(steps):
        x=90+i*210; y=210-i*40
        s.rc(x,y,180,66,BR if i==2 else LG,1.1 if i==2 else 0.9,"4 3" if i<2 else None)
        s.t(x+90,y+28,a,12,INK if i==2 else LG); s.t(x+90,y+52,b,8,LG)
    s.t(380,300,"两级皆差一口气",9,LG)
    s.t(380,328,"到此只剩一条路",9,BR)
    s.rc(160,346,440,36,BR,1.1); s.t(380,370,"其必由学乎",11,INK)
    s.save("lj1530a-san-ji")

def f1531a():
    s=S(); s.t(380,52,"一块玉，一个人",15,INK); s.t(380,80,"美质不治，终不成器",10,LG)
    s.rc(150,106,150,86,LG,0.9,"4 3"); s.t(225,132,"玉",12,LG); s.t(225,158,"不琢",11,BR); s.t(225,182,"不成器",9,LG)
    s.rc(460,106,150,86,LG,0.9,"4 3"); s.t(535,132,"人",12,LG); s.t(535,158,"不学",11,BR); s.t(535,182,"不知道",9,LG)
    s.t(380,140,"同一「不」，同一治")
    s.t(380,222,"玉本美，人本可教",9,LG)
    s.t(380,248,"而皆待外治",9,BR)
    s.rc(140,272,480,50,BR,1.1); s.t(380,294,"古之王者建国君民",9,LG); s.t(380,314,"教学为先",11,INK)
    s.t(380,352,"内设师保，外设庠序",9,LG)
    s.t(380,380,"先学后治，次序不可倒",9,BR)
    s.save("lj1531a-yu-yu-ren")

def f1532a():
    s=S(); s.t(380,52,"一条线，不是一段",15,INK); s.t(380,80,"念终始典于学",10,LG)
    s.ln(120,200,640,200,LINE,1.2)
    s.t(120,188,"始",9,LG); s.t(640,188,"终",9,LG)
    for i,x in enumerate([180,300,420,540]):
        s.ln(x,186,x,214,INK,1.0); s.t(x,232,"念",9,LG)
    s.t(380,168,"从始至终，习经典於学")
    s.t(380,262,"不舍业",11,BR)
    s.rc(160,284,440,50,LG,0.9); s.t(380,306,"学不是开个头",8,LG); s.t(380,326,"是从头到尾不空",8,BR)
    s.t(380,362,"注：兑当作说",9,LG)
    s.t(380,388,"《说命》即傅说之书",9,LG)
    s.save("lj1532a-nian-zhong-shi")

f1528a(); f1529a(); f1530a(); f1531a(); f1532a()
print("ok")
