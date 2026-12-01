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

def f1523a():
    s=S(); s.t(380,52,"一块祭肉，三个说法",15,INK); s.t(380,80,"福、膳、告，一句比一句低",10,LG)
    rows=[("为人祭","致福","替人主祭，福归於人"),("为己祭","膳","自家祭了，只说味好"),("祔、练","告","只告一声，已行此祭")]
    for i,(a,b,c) in enumerate(rows):
        y=104+i*52
        s.rc(110,y,150,38,LG,0.9,"4 3"); s.t(185,y+25,a,10,LG)
        s.rc(280,y,110,38,BR if i==0 else LG,1.0); s.t(335,y+25,b,12,INK)
        s.t(500,y+25,c,8,LG,anchor='middle')
    s.ln(120,270,640,270,LINE,0.9)
    s.t(380,300,"话随其分而降",9,BR)
    s.t(380,330,"不是客套，是知道这块肉是谁的",9,LG)
    s.t(380,362,"汗出来的同一个锅",9,LG)
    s.t(380,390,"说法却一层比一层轻",9,BR)
    s.save("lj1523a-yi-rou")

def f1524a():
    s=S(); s.t(380,52,"送出去，再收回来",15,INK); s.t(380,80,"一往一返，两拜",10,LG)
    s.rc(110,104,240,100,LG,0.9,"4 3"); s.t(230,130,"去",12,LG); s.t(230,156,"主人展之",10,BR); s.t(230,180,"授於阼阶之南",8,LG)
    s.ln(350,154,410,154,LINE,1.2)
    s.rc(410,104,240,100,BR,1.1); s.t(530,130,"反",12,INK); s.t(530,156,"使者反命",10,BR); s.t(530,180,"主人又再拜稽首",8,LG)
    s.t(380,224,"两拜之间，是同一份敬",9,BR)
    s.rc(160,248,440,52,LG,0.9); s.t(380,270,"去时拜送，回时受命",8,LG); s.t(380,290,"对受者敬，对跑腿者也敬",8,LG)
    s.t(380,326,"展：省具也",9,LG)
    s.t(380,356,"敬不在贵重，在你先看过",9,BR)
    s.t(380,388,"礼不隔人",9,LG)
    s.save("lj1524a-zhan-er-song")

def f1525a():
    s=S(); s.t(380,52,"一头牛的左边",15,INK); s.t(380,80,"右以祭，左以献",10,LG)
    s.t(200,122,"肩",10,LG); s.t(200,152,"臂",10,LG); s.t(200,182,"臑",10,LG); s.t(200,212,"蹄",10,LG)
    for i in range(4):
        s.rc(170,106+i*30,60,24,LG if i else BR,1.0 if i==0 else 0.9,"4 3" if i else None)
    s.ln(245,150,300,150,LINE,0.9)
    s.rc(300,110,180,120,BR,1.1); s.t(390,132,"折九个",12,INK)
    for i in range(3):
        s.ln(315,150+i*24,465,150+i*24,LINE,0.8); s.t(390,166+i*24,"九",9,LG)
    s.t(560,132,"左",11,INK); s.t(560,158,"以献人",8,LG); s.t(560,182,"右边已祭",8,BR)
    s.t(380,252,"自上断折至蹄，九段",9,BR)
    s.rc(160,276,440,50,LG,0.9); s.t(380,298,"周人牲体尚右，所尚者祭",8,LG); s.t(380,318,"所献者余，故用左",8,BR)
    s.t(380,354,"贵在肩，不在多",9,LG)
    s.t(380,386,"分在先：神人、左右、贵贱",9,LG)
    s.save("lj1525a-zuo-jian")

def f1526a():
    s=S(); s.t(380,52,"九、七、五",15,INK); s.t(380,80,"数随牲而降",10,LG)
    cols=[("大牢","牛","九","左肩·臂·臑",120),("少牢","羊","七","左肩",290),("特豕","豕","五","左肩",460)]
    for a,b,c,d,x in cols:
        s.rc(x,104,150,100,LG if a!="大牢" else BR,0.9 if a!="大牢" else 1.1,"4 3")
        s.t(x+75,130,a,10,LG); s.t(x+75,158,b,12,INK); s.t(x+75,186,"折 "+c+" 段",10,BR)
    s.t(380,232,"唯用上牲，不并备馔",9,BR)
    s.rc(160,256,440,52,LG,0.9); s.t(380,278,"大牢唯牛，少牢唯羊",8,LG); s.t(380,298,"礼降，数亦降",8,BR)
    s.t(380,334,"九七五，不是约数",9,LG)
    s.t(380,364,"取的都是左肩",9,BR)
    s.t(380,392,"贵处不变，只多少变",9,LG)
    s.save("lj1526a-jiu-qi-wu")

def f1527a():
    s=S(); s.t(380,52,"国敝五减",15,INK); s.t(380,80,"减的全是饰，不是用",10,LG)
    items=[("车","不雕几","仍可乘"),("甲","不组縢","仍可御"),("食器","不刻镂","仍可盛"),("丝屦","不履","仍可走"),("马","不常秣","仍可骑")]
    for i,(a,b,c) in enumerate(items):
        y=100+i*44
        s.rc(90,y,110,32,LG,0.9,"4 3"); s.t(145,y+21,a,10,LG)
        s.t(250,y+21,b,9,BR)
        s.t(420,y+21,c,9,LG)
        s.ln(110,y+37,650,y+37,LINE,0.5) if i<4 else None
    s.t(380,336,"靡敝之由在赋税亟，敝自上起",9,BR)
    s.rc(160,356,440,30,LG,0.9); s.t(380,376,"先减饰，后及养，节用有次第",9,INK)
    s.save("lj1527a-wu-bu")

f1523a(); f1524a(); f1525a(); f1526a(); f1527a()
print("ok")
