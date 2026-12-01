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













def f1513a():
    s=S(); s.t(380,52,"切脍",15,INK); s.t(380,80,"先薄如叶，再细成脍",10,LG)
    s.rc(110,106,180,66,LG,0.9,"4 3"); s.t(200,132,"第一刀",10,LG); s.t(200,154,"薄如藿叶",8,BR)
    s.rc(320,106,180,66,BR,1.1); s.t(410,132,"第二刀",10,INK); s.t(410,154,"复报细切",8,LG)
    s.rc(530,106,180,66,LG,0.9,"4 3"); s.t(620,132,"成脍",10,LG); s.t(620,154,"细而不断",8,LG)
    s.ln(290,139,320,139,LINE,1.0); s.ln(500,139,530,139,LINE,1.0)
    s.t(380,204,"工序不能省，次第不可倒",9,BR)
    s.rc(160,228,440,48,LG,0.9); s.t(380,250,"少一刀则散",8,LG); s.t(380,268,"多一刀则烂",8,LG)
    s.t(380,312,"一刀不成",9,LG)
    s.t(380,346,"两刀才成",9,BR)
    s.t(380,382,"两遍之间，正是礼的讲究",9,LG)
    s.save("lj1513a-kuai")

def f1514a():
    s=S(); s.t(380,52,"一种肉，一种刀",15,INK); s.t(380,80,"皆聂而不切",10,LG)
    s.rc(110,106,220,80,LG,0.9,"4 3"); s.t(220,132,"麋鹿",11,LG); s.t(220,156,"为菹：腌以存",8,LG); s.t(220,178,"聂而止",8,BR)
    s.rc(410,106,220,80,BR,1.1); s.t(520,132,"野豕",11,INK); s.t(520,156,"为轩：大切之",8,LG); s.t(520,178,"聂而止",8,LG)
    s.t(380,220,"上一节脍要两切，此节一遍即够",9,BR)
    s.rc(160,244,440,48,LG,0.9); s.t(380,266,"切太细则失形",8,LG); s.t(380,284,"失味",8,LG)
    s.t(380,328,"细到某处，就该住手",9,LG)
    s.t(380,362,"一刀法",9,LG)
    s.t(380,392,"一止处",9,BR)
    s.save("lj1514a-jian-bu-qie")

def f1515a():
    s=S(); s.t(380,52,"三种刀法",15,INK); s.t(380,80,"同刀三止，看这东西要做成什么",10,LG)
    rows=[("脍","牛羊鱼","切两遍","细"),("菹、轩","麋鹿野豕","聂一遍","存形"),("辟鸡、宛脾","麕、兔","聂而复切","介于二者")]
    for i,(a,b,c,d) in enumerate(rows):
        y=106+i*46
        s.rc(90,y,130,34,LG,0.9,"4 3"); s.t(155,y+22,a,9,LG)
        s.t(280,y+22,b,8,LG); s.t(420,y+22,c,8,BR if i==2 else LG); s.t(560,y+22,d,8,LG)
    s.t(380,254,"辟鸡、宛脾：名字本身就带形状与做法",9,BR)
    s.rc(160,278,440,46,LG,0.9); s.t(380,300,"名不虚立",8,LG); s.t(380,318,"礼的精细，一半在名字里",8,LG)
    s.t(380,358,"同一把刀",9,LG)
    s.t(380,390,"礼不一律",9,BR)
    s.save("lj1515a-pi-ji")

def f1516a():
    s=S(); s.t(380,52,"腌肉",15,INK); s.t(380,80,"切葱若薤实之，醯以柔之",10,LG)
    s.rc(110,106,220,80,BR,1.1); s.t(220,132,"荤菜：由内",11,INK); s.t(220,156,"葱薤实於肉中",8,LG); s.t(220,178,"杀其腥气",8,LG)
    s.rc(410,106,220,80,LG,0.9,"4 3"); s.t(520,132,"醯：由外",11,LG); s.t(520,156,"以醋淹之",8,LG); s.t(520,178,"柔其质地",8,LG)
    s.t(380,220,"两法并用，肉乃成菹",9,BR)
    s.rc(160,244,440,48,LG,0.9); s.t(380,266,"葱姜料酒腌肉，仍是此节",8,LG); s.t(380,284,"礼一半在堂上，一半在灶下",8,LG)
    s.t(380,326,"内外兼治",9,BR)
    s.t(380,358,"气味与质地，两头都要治",9,LG)
    s.t(380,390,"灶下亦有礼",9,BR)
    s.save("lj1516a-rou-zhi")

def f1517a():
    s=S(); s.t(380,52,"取、祭、反",15,INK); s.t(380,80,"有折俎者，三个动作，全程立着",10,LG)
    s.rc(80,110,170,44,LG,0.9,"4 3"); s.t(165,137,"取肺",10,LG)
    s.rc(290,110,170,44,BR,1.1); s.t(375,137,"祭",10,INK)
    s.rc(500,110,170,44,LG,0.9,"4 3"); s.t(585,137,"反之於俎",10,LG)
    s.ln(250,132,290,132,LINE,1.0); s.ln(460,132,500,132,LINE,1.0)
    s.t(380,190,"寻常礼多坐，唯折俎之尊，取与反皆立",9,BR)
    s.rc(160,214,440,48,LG,0.9); s.t(380,236,"《乡射》：兴取肺、坐绝祭、兴加於俎",8,LG); s.t(380,254,"起与坐之间，见尊卑",8,LG)
    s.t(380,298,"敬不在嘴上",9,LG)
    s.t(380,332,"在你为它改了坐姿",9,BR)
    s.t(380,368,"折俎尊，身不敢安",9,LG)
    s.t(380,396,"取与反，动作成环",9,LG)
    s.save("lj1517a-qu-fan")

f1513a(); f1514a(); f1515a(); f1516a(); f1517a()
print("ok")
