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

def s1703a():
    s=S(); s.t(380,44,"周公治天下六年",14,INK); s.t(380,68,"朝诸侯於明堂，然后制礼作乐",10,LG)
    s.ln(230,140,380,96,BR,1.2); s.ln(380,96,530,140,BR,1.2); s.ln(230,140,530,140,BR,1.2)
    s.ln(250,150,250,220,LINE,1.0); s.ln(510,150,510,220,LINE,1.0)
    s.ln(380,150,380,220,LINE,1.0)
    s.rc(240,220,280,10,BR,0.9); s.t(380,246,"明堂",8.5,LG)
    for x in (300, 380, 460):
        s.ln(x,264,x,296,INK,1.2); s.rc(x-14,272,28,24,LINE,0.8)
    s.t(380,318,"六年，不是六个月",9,BR)
    s.rc(170,332,420,40,LINE,0.9,"4 3"); s.t(380,356,"先有事可歌、有位可辨，礼乐才落得下去",8.5,LG)
    s.t(380,386,"事业未成先摆仪式，乐成空响，礼成空文",8.5,BR)
    s.save("lj1703a-gong-cheng")

def s1704a():
    s=S(); s.t(380,44,"功治有大小，礼乐应之广狭",14,INK); s.t(380,68,"备与具，量的是德，不是器物",10,LG)
    s.rc(70,96,180,150,BR,1.0); s.t(160,120,"武王",9,INK); s.t(160,146,"功治尚小",8,LG)
    s.rc(100,168,110,52,LINE,0.9); s.t(155,190,"干戚之舞",7.5,LG); s.t(155,210,"孰亨而祀",7.5,LG)
    s.rc(300,84,170,182,BR,1.2); s.t(385,110,"周公",9.5,INK); s.t(385,136,"功大治遍",8,LG)
    s.rc(320,156,150,84,LINE,0.9); s.t(395,182,"文德备具",8,LG); s.t(395,204,"血腥而祭",8,LG); s.t(395,226,"礼乐乃备",8,OCH)
    s.t(560,150,"以异代言",9,LG)
    s.ln(510,168,660,168,LINE,0.8)
    s.t(560,186,"尧舜功大：乐备礼具",8,BR)
    s.t(560,206,"汤武比之：不得不狭",8,LG)
    s.t(380,306,"排场变大，不等于德变厚",9,BR)
    s.rc(170,322,420,40,LINE,0.9,"4 3"); s.t(380,346,"器愈盛而德愈薄，愈见其不备",8.5,LG)
    s.t(380,380,"今日办会办展，最易犯这一条",8.5,BR)
    s.save("lj1704a-gong-bei")

def s1705a():
    s=S(); s.t(380,44,"干戚之舞，非备乐也",14,INK); s.t(380,68,"尽美未尽善，差在能不能化",10,LG)
    s.rc(90,104,240,140,BR,1.0); s.t(210,128,"《武》：干戚",9,INK)
    s.ln(150,152,150,200,BR,2.4); s.ln(142,152,164,152,BR,1.6); s.t(150,226,"戚",8,LG)
    s.rc(190,150,64,62,BR,0.9); s.ln(222,158,222,204,LINE,0.9)
    s.t(222,232,"干",8,LG)
    s.t(210,266,"尽美",8.5,LG)
    s.rc(430,104,240,140,BR,1.0); s.t(550,128,"《韶》：文德",9,INK)
    for i in range(4):
        s.ln(500+i*26,150,500+i*26,206,LINE,0.9)
    s.t(550,230,"杂舞干羽，文多於武",8,LG)
    s.t(550,266,"尽美又尽善",8.5,BR)
    s.t(380,300,"舜也有干羽，不是不用武",9,BR)
    s.rc(170,314,420,42,LINE,0.9,"4 3"); s.t(380,340,"可废者，是把武当成极则",8.5,LG)
    s.t(380,376,"打下来的天下，要化得住才算备",8.5,BR)
    s.save("lj1705a-gan-qi")

def s1706a():
    s=S(); s.t(380,44,"至敬不飨味，而贵气臭",14,INK); s.t(380,68,"祭愈重，味愈薄",10,LG)
    for i,(lab,hh) in enumerate([("郊　血",120),("大飨　腥",96),("三献　爓",72),("一献　孰",46)]):
        x=100+i*140
        s.rc(x,300-hh,60,hh,BR,1.0)
        s.t(x+30,320,lab,8.5,INK)
    s.ln(70,300,690,300,BR,1.2)
    s.t(380,340,"腥、爓、孰，文愈烦而德愈薄",9,BR)
    s.rc(160,354,440,38,LINE,0.9,"4 3"); s.t(380,378,"敬到，一献也达；敬不到，九献也不达",8.5,LG)
    s.save("lj1706a-shu-heng")

def s1707a():
    s=S(); s.t(380,44,"情同而迹异",14,INK); s.t(380,68,"沿是因之而改，袭是照旧承用",10,LG)
    s.ln(100,180,660,180,BR,1.2)
    for x,lab in [(160,"五帝一"),(320,"五帝二"),(480,"三王一"),(620,"三王二")]:
        s.ln(x,164,x,196,INK,1.1); s.t(x,148,lab,8.5,LG)
        s.rc(x-20,204,40,30,LINE,0.8)
    s.t(240,250,"不相沿乐",8.5,OCH)
    s.t(520,250,"不相袭礼",8.5,OCH)
    s.t(380,292,"同者情，改者迹：各就其时之功德而损益",9,BR)
    s.rc(160,308,440,40,LINE,0.9,"4 3"); s.t(380,332,"守迹而忘情，仪式照跑，精神已走",8.5,LG)
    s.t(380,372,"五帝殊时，三王异世：非弃前人，是不照抄",8.5,BR)
    s.save("lj1707a-yan-xi")

def s1708a():
    s=S(); s.t(380,44,"乐极则忧，礼粗则偏",14,INK); s.t(380,68,"一头是过，一头是不及",10,LG)
    s.rc(80,100,220,120,BR,1.0); s.t(190,124,"乐：人之所好",8.5,INK)
    s.t(190,152,"好而不止，害在淫侉",8,LG)
    s.t(190,176,"欢极生哀",8,OCH)
    s.rc(460,100,220,120,BR,1.0); s.t(570,124,"礼：人之所勤",8.5,INK)
    s.t(570,152,"勤而生倦，害在倦略",8,LG)
    s.t(570,176,"缺处即偏",8,OCH)
    s.t(380,214,"两端虽反，同归於失中",9,BR)
    s.rc(150,238,460,40,LINE,0.9,"4 3"); s.t(380,262,"气氛推到极处，散场之后更空",8.5,LG)
    s.t(380,300,"仪节排得太密，人便敷衍，处处缺一角",9,BR)
    s.rc(150,318,460,40,LINE,0.9,"4 3"); s.t(380,342,"古人不言多少，只言极与粗两个陷阱",8.5,LG)
    s.t(380,382,"各在各的一头，谁也替不了谁",8.5,BR)
    s.save("lj1708a-ji-cu")

def s1709a():
    s=S(); s.t(380,44,"敦乐而无忧，礼备而不偏",14,INK); s.t(380,68,"厚而知道止，备而行不累",10,LG)
    s.rc(80,96,280,150,BR,1.0); s.t(210,120,"敦：厚重於乐",9,INK)
    s.rc(110,140,200,26,LINE,0.9); s.rc(110,140,168,26,BR,1.2)
    s.ln(278,132,278,176,OCH,1.6); s.t(278,196,"止",8.5,OCH)
    s.t(210,228,"知足则止，不至忧蹙",8.5,BR)
    s.rc(440,96,240,150,BR,1.0); s.t(560,120,"备：行礼安静",9,INK)
    for i in range(3):
        for j in range(3):
            s.rc(500+j*48,140+i*30,40,22,LINE,0.8)
    s.t(560,228,"委曲皆到，不致倦略",8.5,BR)
    s.t(380,278,"四个字合看：厚而不淫，备而不倦",9,BR)
    s.rc(170,294,420,40,LINE,0.9,"4 3"); s.t(380,318,"此非勉强可至，非德至者不能",8.5,LG)
    s.t(380,356,"礼之失在不及，乐之失在过，",8.5,BR)
    s.t(380,380,"救之者只一「止」一「静」",8.5,BR)
    s.save("lj1709a-dun-le")

for fn in [s1703a,s1704a,s1705a,s1706a,s1707a,s1708a,s1709a]:
    fn()
print("ok")
