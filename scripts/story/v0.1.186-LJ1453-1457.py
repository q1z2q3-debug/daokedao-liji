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

def f1453a():
    s=S(); s.t(380,52,"问一句，留一半",15,INK); s.t(380,80,"不斥人，疑而称乎",10,LG)
    s.rc(120,110,220,52,BR,1.0); s.t(230,134,"主人",9,OCH); s.t(230,154,"宾主相问",8,LG)
    s.rc(470,110,220,52,LG,0.9,"4 3"); s.t(580,134,"客",9,LG); s.t(580,154,"不敢直问",8,LG)
    s.ln(340,136,470,136,LINE,0.9)
    s.t(405,126,"问",9,BR)
    s.rc(140,196,480,50,LG,0.9); s.t(380,218,"子亟食於某乎？子习於某乎？",9,LG)
    s.t(380,262,"问其数食，不问尝否",9,LG)
    s.t(380,298,"道难称习，艺易称善",9,LG)
    s.t(380,340,"一个「乎」，把断语收回",9,BR)
    s.t(380,378,"知而不判，是让",9,BR)
    s.save("lj1453a-wen-wei")

def f1454a():
    s=S(); s.t(380,52,"进门四戒",15,INK); s.t(380,80,"见人之有，不动己心",10,LG)
    s.rc(230,104,300,56,BR,1.1); s.t(380,130,"入 富 盛 之 家",9,INK)
    for i,a in enumerate(["不疑在躬","不度民械","不愿於大家","不訾重器"]):
        x=80+i*172
        s.rc(x,196,152,50,LG,0.9,"4 3"); s.t(x+76,226,a,8,LG)
        s.ln(380,160,x+76,196,LINE,0.9)
    s.t(380,280,"一念之动，礼先治之",9,BR)
    s.t(380,316,"羡则乱，玩则怨",9,LG)
    s.t(380,356,"还没伸手，先收心",9,LG)
    s.t(380,388,"先禁念，后禁手",9,BR)
    s.save("lj1454a-si-bu")

def f1455a():
    s=S(); s.t(380,52,"扫多少",15,INK); s.t(380,80,"远宾广扫，近宾只扫席前",10,LG)
    s.rc(90,104,300,190,LG,0.9,"4 3"); s.t(105,124,"内外俱扫：扫",8,LG)
    s.rc(140,160,200,110,BR,1.1); s.t(240,200,"席",12,INK); s.t(240,226,"扫席前：拚",8,LG)
    s.rc(430,104,280,150,LG,0.9,"4 3"); s.t(570,140,"帚分净秽",9,LG); s.t(570,168,"席上不用扫地帚",8,LG)
    s.rc(430,266,280,60,BR,1.0); s.t(570,292,"执箕膺擖",9,INK); s.t(570,314,"箕舌向己",8,LG)
    s.t(380,356,"事有大小，器有专用，执有定向",9,LG)
    s.t(380,388,"礼从扫地起",9,BR)
    s.save("lj1455a-sao-pin")

def f1456a():
    s=S(); s.t(380,52,"问卜之前",15,INK); s.t(380,80,"先问自己：为公还是为私",10,LG)
    s.rc(280,102,200,44,BR,1.1); s.t(380,130,"将问卜筮",9,INK)
    s.rc(140,186,220,66,LG,1.0); s.t(250,212,"义与",10,LG); s.t(250,236,"正事：为卜",8,LG)
    s.rc(400,186,220,66,LG,0.9,"4 3"); s.t(510,212,"志与",10,LG); s.t(510,236,"私意：不卜",8,LG)
    s.ln(340,146,250,186,BR,0.9); s.ln(420,146,510,186,LG,0.9)
    s.t(380,278,"不贰问：一问而定",9,BR)
    s.t(380,312,"心贰则龟妄",9,LG)
    s.t(380,356,"不诚之占，是自欺",9,BR)
    s.t(380,388,"诚在问者，不在龟",9,BR)
    s.save("lj1456a-bu-er-wen")

def f1457a():
    s=S(); s.t(380,52,"路上遇见尊者",15,INK); s.t(380,80,"见则面，不见则隐",10,LG)
    s.rc(300,100,160,50,BR,1.1); s.t(380,128,"尊长",10,INK)
    s.rc(120,182,180,50,LG,0.9,"4 3"); s.t(210,206,"见己：面",9,LG); s.t(210,224,"上前",8,LG)
    s.rc(480,182,180,50,LG,0.9,"4 3"); s.t(570,206,"不见己：隐",9,LG); s.t(570,224,"避开",8,LG)
    s.ln(340,150,210,182,LG,0.9); s.ln(420,150,570,182,LG,0.9)
    s.t(380,264,"不问其年，不请所之",9,BR)
    s.t(380,300,"燕见不将命，丧俟事不犆吊",9,LG)
    s.t(380,340,"不硬要人认你",9,LG)
    s.t(380,380,"敬在不问",9,BR)
    s.save("lj1457a-wu-bu")

f1453a(); f1454a(); f1455a(); f1456a(); f1457a()
print("ok")
