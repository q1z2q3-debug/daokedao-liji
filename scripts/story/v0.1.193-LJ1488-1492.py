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








def f1488a():
    s=S(); s.t(380,52,"一顿闲饭",15,INK); s.t(380,80,"先动筷是尝，后放筷是劝",10,LG)
    s.rc(150,112,190,110,LG,0.9,"4 3"); s.t(245,142,"先饭",12,LG); s.t(245,170,"先君子之饭",8,LG); s.t(245,196,"若尝食然",8,BR)
    s.rc(420,112,190,110,BR,1.1); s.t(515,142,"后巳",12,INK); s.t(515,170,"君子罢方罢",8,LG); s.t(515,196,"若劝食然",8,LG)
    s.t(380,258,"一尝一劝：头尾都有人",9,BR)
    s.rc(170,282,420,46,LG,0.9); s.t(380,304,"所以劝也",10,INK); s.t(380,322,"注只四字",8,LG)
    s.t(380,362,"燕是闲食，越闲处越见分寸",9,LG)
    s.save("lj1488a-shi-shi")

def f1489a():
    s=S(); s.t(380,52,"吃的样子",15,INK); s.t(380,80,"两毋是收，一亟是机敏",10,LG)
    s.rc(110,106,170,70,LG,0.9,"4 3"); s.t(195,134,"毋放饭",10,LG); s.t(195,160,"饭不散落",8,LG)
    s.rc(295,106,170,70,LG,0.9,"4 3"); s.t(380,134,"毋流歠",10,LG); s.t(380,160,"汁不出口",8,LG)
    s.rc(480,106,170,70,BR,1.1); s.t(565,134,"小饭亟咽",10,INK); s.t(565,160,"小口快下",8,LG)
    s.t(380,204,"小口为防噎，快咽为备问",9,BR)
    s.rc(120,228,240,80,LG,0.9); s.t(240,254,"备哕噎",10,LG); s.t(240,280,"不让自己噎着",8,LG)
    s.rc(400,228,240,80,LG,0.9); s.t(520,254,"备见问",10,LG); s.t(520,280,"不让长者等着",8,LG)
    s.t(380,344,"底子不是拘束，是体谅",9,BR)
    s.t(380,380,"收外备内",9,LG)
    s.save("lj1489a-shi-rong")

def f1490a():
    s=S(); s.t(380,52,"八个字",15,INK); s.t(380,80,"数噍，毋为口容",10,LG)
    s.rc(110,110,240,80,BR,1.1); s.t(230,140,"数噍",13,INK); s.t(230,168,"频频咀嚼",9,LG)
    s.rc(430,110,240,80,LG,0.9,"4 3"); s.t(550,140,"毋为口容",12,LG); s.t(550,168,"弄口作态",9,LG)
    s.t(380,226,"注：口容，弄口",9,BR)
    s.rc(160,250,440,52,LG,0.9); s.t(380,272,"多嚼是实，弄口是态",10,INK); s.t(380,292,"礼禁态，不禁实",8,LG)
    s.t(380,340,"吃相即人相",9,LG)
    s.t(380,378,"一饭见性",9,BR)
    s.save("lj1490a-shu-jiao")

def f1491a():
    s=S(); s.t(380,52,"一场小推让",15,INK); s.t(380,80,"客自彻，辞焉则止",10,LG)
    s.rc(120,110,170,70,LG,0.9,"4 3"); s.t(205,138,"客自彻",10,LG); s.t(205,164,"不坐着等人伺候",8,LG)
    s.rc(310,110,170,70,LG,0.9,"4 3"); s.t(395,138,"主人辞",10,LG); s.t(395,164,"不让客劳",8,LG)
    s.rc(500,110,170,70,BR,1.1); s.t(585,138,"则止",11,INK); s.t(585,164,"一让即停",8,LG)
    s.ln(290,145,310,145,LINE,1.0); s.ln(480,145,500,145,LINE,1.0)
    s.t(380,210,"示勤、示敬、知止",9,BR)
    s.rc(160,234,440,54,LG,0.9); s.t(380,256,"再让，就是拂主人之意",8,LG); s.t(380,276,"礼不是做，是停",8,LG)
    s.t(380,330,"七字成礼",9,LG)
    s.t(380,370,"一让一止",9,BR)
    s.save("lj1491a-che-zu")

def f1492a():
    s=S(); s.t(380,52,"两只爵",15,INK); s.t(380,80,"客爵居左，其饮居右",10,LG)
    s.rc(120,104,220,120,LG,0.9,"4 3"); s.t(230,132,"客爵居左",12,LG); s.t(230,160,"主人酬宾之爵",8,LG)
    s.t(230,186,"以优宾：宾不举",8,BR); s.t(230,210,"受了，不占",8,LG)
    s.rc(400,104,220,120,BR,1.1); s.t(510,132,"其饮居右",12,INK); s.t(510,160,"旅酬自饮之爵",8,LG)
    s.t(510,186,"右为饮",8,LG); s.t(510,210,"自己喝",8,LG)
    s.t(380,254,"同一只爵，摆左敬人，摆右自饮",9,BR)
    s.rc(160,278,440,48,LG,0.9); s.t(380,300,"位置即身份",10,INK); s.t(380,318,"礼不靠言语，靠摆放说话",8,LG)
    s.t(380,368,"左右之分，礼出焉",9,BR)
    s.save("lj1492a-jue-wei")

f1488a(); f1489a(); f1490a(); f1491a(); f1492a()
print("ok")
