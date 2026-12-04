# -*- coding: utf-8 -*-
import os, sys, math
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
    def p(self,d,c=BR,w=1.2,dash=None):
        dd=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(d,c,w,dd))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def dot(self,x,y,r=3,c=BR):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(x,y,r,c))
    def arr(self,x1,y1,x2,y2,c=BR,w=1.0):
        self.ln(x1,y1,x2,y2,c,w); ang=math.atan2(y2-y1,x2-x1)
        for k in (0.42,-0.42): self.ln(x2,y2,x2-9*math.cos(ang-k),y2-9*math.sin(ang-k),c,w)
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s,t1,t2): s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2285():
    s=S(); head(s,"六经各带一味副作用","其为人也……则深於某者也")
    rows=[("《诗》","温柔敦厚","失愚"),("《书》","疏通知远","失诬"),("《乐》","广博易良","失奢"),
          ("《易》","絜静精微","失贼"),("《礼》","恭俭庄敬","失烦"),("《春秋》","属辞比事","失乱")]
    s.t(150,90,"教者之德",7.4,LG); s.t(470,90,"其失",7.4,BR); s.t(620,90,"深则不失",7.2,LG)
    for i,(a,b,c) in enumerate(rows):
        y=100+i*44
        s.rc(60,y,110,32,LG,0.9); s.t(115,y+21,a,8.6,INK)
        s.rc(180,y,230,32,BR if i%2 else LG,0.9); s.t(295,y+21,b,8.2,INK)
        s.t(470,y+21,c,8.2,BR)
        s.t(620,y+21,"而不"+c[1],7.4,LG)
    s.ln(70,368,690,368,LINE,1.0,"5,4")
    s.t(380,388,"我最信的那一套，它的副作用是什么",8.6,BR)
    s.save("lj2285a-liu-jiao")

def a2286():
    s=S(); head(s,"心意要做成器","义与信、和与仁，霸王之器也")
    s.rc(270,88,220,76,LG,1.2); s.t(380,112,"天子",9.4,INK)
    s.t(380,132,"环佩节步　鸾和节车",7.2,LG); s.t(380,150,"雅颂节心",7.2,LG)
    s.ln(70,178,690,178,LINE,1.0,"5,4")
    for i,(a,b) in enumerate((("和","发号而民悦"),("仁","上下相亲"),("信","不求而得"),("义","除天地之害"))):
        x=76+i*160
        s.rc(x,194,140,52,BR,1.1); s.t(x+70,216,a,10,INK); s.t(x+70,236,b,6.6,LG)
    s.arr(380,250,380,272,BR,1.0)
    s.rc(250,272,260,40,BR,1.4); s.t(380,297,"霸王之器（皆存乎礼）",8.6,INK)
    s.t(380,334,"有治民之意而无其器，则不成",8.8,BR)
    s.t(380,362,"我的好意，有没有做成器",8.6,LG)
    s.save("lj2286a-ba-wang")

def a2287():
    s=S(); head(s,"器诚才量得准","衡诚县、绳墨诚陈、规矩诚设")
    # 衡
    s.ln(150,104,150,150,INK,1.6); s.ln(104,104,196,104,INK,1.6)
    s.dot(150,104,4,BR)
    s.ln(104,104,104,124,INK,1.0); s.ln(196,104,196,124,INK,1.0)
    s.p("M 92 124 L 116 124 L 110 142 L 98 142 Z",INK,1.1)
    s.p("M 184 124 L 208 124 L 202 142 L 190 142 Z",INK,1.1)
    s.t(150,178,"衡：轻重",8,BR)
    # 绳墨
    s.ln(280,120,400,120,INK,1.4); s.ln(280,120,280,140,INK,1.0); s.ln(400,120,400,140,INK,1.0)
    s.p("M 280 158 C 320 148, 360 168, 400 158",LG,1.1)
    s.t(340,178,"绳墨：曲直",8,BR)
    # 规矩
    s.ln(540,112,540,150,INK,1.4); s.ln(540,150,600,150,INK,1.4)
    s.p("M 500 150 A 42 42 0 0 1 540 108",INK,1.2)
    s.t(556,178,"规矩：方圜",8,BR)
    s.t(380,200,"三「诚」：器不诚，量即伪",8.4,LG)
    s.ln(70,216,690,216,LINE,1.0,"5,4")
    s.rc(230,230,300,38,BR,1.3); s.t(380,254,"君子审礼，不可诬以奸诈",8.6,INK)
    s.t(380,292,"隆礼由礼：有方之士　｜　不隆不由：无方之民",7.8,LG)
    s.t(380,320,"以奉宗庙则敬　入朝廷则有位　处室家则亲　处乡里则有序",7.2,LG)
    s.t(380,350,"我这把尺，是不是诚的",8.8,BR)
    s.save("lj2287a-heng")

def a2288():
    s=S(); head(s,"挡的是来路","礼，禁乱之所由生，犹坊止水之所自来也")
    s.p("M 60 150 C 120 150, 140 190, 200 190 C 260 190, 280 210, 340 210",LG,1.4)
    s.p("M 340 210 C 400 210, 420 240, 480 240",LG,1.4)
    s.ln(210,120,210,240,BR,3.0)
    s.t(210,110,"坊（旧礼）",8.2,BR)
    s.t(120,140,"水",8,LG); s.t(330,196,"乱",8,OCH)
    s.p("M 60 150 C 90 150, 100 160, 110 168",LG,1.0)
    s.t(470,262,"水退则坊闲，乱止则礼若无用",7.6,LG)
    s.ln(70,286,690,286,LINE,1.0,"5,4")
    s.t(380,310,"以旧坊为无用而坏之者，必有水败",8.4,BR)
    s.t(380,336,"以旧礼为无用而去之者，必有乱患",8.4,BR)
    s.t(380,364,"我要拆的那道堤，挡的是什么",8.8,LG)
    s.save("lj2288a-fang")

def a2289():
    s=S(); head(s,"乱的起点是冷","礼废则夫妇之道苦——苦者，不至不答也")
    for i,(a,b,c) in enumerate((("昏姻废","夫妇道苦","淫辟之罪多"),("乡饮废","长幼序失","争斗之狱繁"),
                              ("丧祭废","臣子恩薄","倍死忘生者众"),("聘觐废","君臣位失","倍畔侵陵起"))):
        x=76+i*160
        s.rc(x,96,140,44,LG,1.0); s.t(x+70,118,a,8.4,INK); s.t(x+70,134,"礼废",6.8,LG)
        s.arr(x+70,142,x+70,166,OCH,0.9)
        s.rc(x,166,140,56,OCH,1.1); s.t(x+70,188,b,7.4,INK); s.t(x+70,208,c,6.6,OCH)
    s.ln(70,240,690,240,LINE,1.0,"5,4")
    s.t(380,266,"「苦」不是痛，是冷淡：礼不至，往也不答",8.4,BR)
    s.t(380,294,"关系的崩坏，多从失礼之细处起",8.6,LG)
    s.t(380,322,"家先坏，国随之后",9,INK)
    s.t(380,352,"我这一段关系，从哪一次「不至不答」开始冷",8.4,LG)
    s.save("lj2289a-fei-li")

def a2290():
    s=S(); head(s,"最厉害的管教是不出声","礼之教化也微，其止邪也于未形")
    s.ln(80,150,680,150,LINE,1.2)
    s.t(80,138,"未形",7.6,BR,'start'); s.t(680,138,"已形",7.6,LG,'end')
    s.dot(210,150,5,BR); s.t(210,176,"礼在此处拦",7.6,BR)
    s.dot(430,150,4,LG); s.t(430,176,"刑在此处断",7.6,LG)
    s.p("M 210 150 C 300 126, 520 196, 664 236",OCH,1.2,dash="5,3")
    s.t(556,214,"差若豪氂，缪以千里",7.4,OCH)
    s.ln(70,272,690,272,LINE,1.0,"5,4")
    s.t(380,296,"使人日徙善远罪而不自知",8.6,BR)
    s.t(380,322,"最好的教化，是让人不觉得被教",8.8,INK)
    s.t(380,350,"我最早那次没在意的小差，后来长成了什么",8.4,LG)
    s.save("lj2290a-shen-shi")

for f in (a2285,a2286,a2287,a2288,a2289,a2290): f()
print("story done")
