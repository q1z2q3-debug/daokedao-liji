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

def s1710a():
    s=S(); s.t(380,44,"天高地下，万物散殊",14,INK); s.t(380,68,"先有差别，礼才有得可别",10,LG)
    s.ln(90,120,670,120,LINE,1.0,"4 3"); s.t(380,104,"天",9,LG)
    s.ln(70,300,690,300,BR,1.3)
    for i,(x,h,k) in enumerate([(150,64,"树"),(250,40,"石"),(350,86,"屋"),(450,36,"草"),(550,58,"人"),(630,30,"器")]):
        if k=="树":
            s.ln(x,300,x,300-h+18,BR,1.2)
            s.b.append('<path d="M%d,%d L%d,%d L%d,%d Z" fill="none" stroke="%s" stroke-width="1.0"/>'%(x-20,300-h+26,x,300-h,x+20,300-h+26,BR))
            s.b.append('<path d="M%d,%d L%d,%d L%d,%d Z" fill="none" stroke="%s" stroke-width="1.0"/>'%(x-14,300-h+44,x,300-h+22,x+14,300-h+44,LINE))
        elif k=="屋": s.rc(x-32,300-h,64,h-8,BR,1.0); s.ln(x-40,300-h,x+40,300-h,BR,1.1)
        elif k=="人":
            s.b.append('<circle cx="%d" cy="%d" r="7" fill="none" stroke="%s" stroke-width="1.0"/>'%(x,300-h+8,BR))
            s.b.append('<path d="M%d,%d L%d,%d L%d,%d" fill="none" stroke="%s" stroke-width="1.0"/>'%(x,300-h+16,x-11,300,x+11,300,BR))
        elif k=="器": s.rc(x-16,300-h,32,h-10,BR,1.0)
        else: s.ln(x,300,x,300-h,BR,0.9)
        s.t(x,318,k,7.5,LG)
    s.t(380,340,"高下不同、品类各异，本是天地之实",9,BR)
    s.rc(160,354,440,38,LINE,0.9,"4 3"); s.t(380,378,"礼只是顺着已有的差别，立起节度",8.5,LG)
    s.save("lj1710a-san-shu")

def s1711a():
    s=S(); s.t(380,44,"流而不息，合同而化",14,INK); s.t(380,68,"让东西流动起来，和才生得出来",10,LG)
    s.ln(90,140,300,140,BR,1.1); s.t(120,128,"一流",8,LG)
    s.ln(90,180,300,180,BR,1.1); s.t(120,168,"二流",8,LG)
    s.ln(90,220,300,220,BR,1.1); s.t(120,208,"三流",8,LG)
    s.ln(300,140,420,190,LINE,0.9); s.ln(300,180,420,190,LINE,0.9); s.ln(300,220,420,190,LINE,0.9)
    s.rc(420,160,220,60,BR,1.0); s.t(530,186,"会合齐同",9,INK); s.t(530,208,"化成新态",8,LG)
    s.t(380,258,"流：一刻不停；不息：无有歇时",9,BR)
    s.rc(160,272,440,38,LINE,0.9,"4 3"); s.t(380,296,"同中有异、异而能化，才叫和",8.5,LG)
    s.t(380,332,"把差异磨平的，是齐，不是和",9,BR)
    s.t(380,360,"一潭不流的水，再齐也是死水",8.5,LG)
    s.save("lj1711a-liu-he")

def s1712a():
    s=S(); s.t(380,44,"春作夏长，秋敛冬藏",14,INK); s.t(380,68,"一年两半：一半往外放，一半往里收",10,LG)
    for i,(x,lab,kind) in enumerate([(150,"春",0),(300,"夏",1),(450,"秋",2),(600,"冬",3)]):
        s.ln(x,300,x,290,BR,1.0)
        if kind==0:
            s.ln(x,290,x,240,BR,1.0)
            s.b.append('<path d="M%d,262 Q%d,240 %d,248" fill="none" stroke="%s" stroke-width="1.0"/>'%(x,x-20,x-8,LINE))
            s.b.append('<path d="M%d,272 Q%d,250 %d,258" fill="none" stroke="%s" stroke-width="1.0"/>'%(x,x+20,x+8,LINE))
        elif kind==1: s.ln(x-26,290,x-26,246,BR,1.0); s.ln(x+26,290,x+26,246,BR,1.0); s.ln(x-26,230,x,214,LINE,0.9); s.ln(x+26,230,x,214,LINE,0.9)
        elif kind==2: s.ln(x-24,290,x-24,250,BR,1.0); s.ln(x+24,290,x+24,250,BR,1.0); s.ln(x-24,262,x+24,262,LINE,0.9)
        else: s.ln(x,290,x,254,BR,1.1); s.ln(x-16,276,x+16,276,LINE,0.9)
        s.t(x,318,lab,9.5,INK)
    s.ln(70,300,690,300,BR,1.3)
    s.t(225,342,"仁：生养而不伤",8.5,BR); s.t(525,342,"义：断割而合宜",8.5,BR)
    s.ln(150,300,375,300,LINE,0.9); s.ln(450,300,675,300,LINE,0.9)
    s.rc(160,356,440,38,LINE,0.9,"4 3"); s.t(380,380,"只会生发不肯收敛，气散无归；只会收敛从不生发，气竭无源",8,LG)
    s.save("lj1712a-si-shi")

def s1713a():
    s=S(); s.t(380,44,"仁近於乐，义近於礼",14,INK); s.t(380,68,"相近，不是相等",10,LG)
    s.rc(90,96,250,140,BR,1.0); s.t(215,124,"仁",11,INK); s.t(215,152,"主爱育",8.5,LG)
    s.t(215,182,"留心上的暖",8,LG)
    s.rc(90,252,250,66,BR,1.0); s.t(215,278,"乐",10,INK); s.t(215,302,"主和同：把暖发成声",8,LG)
    s.ln(215,236,215,252,BR,1.0)
    s.rc(430,96,250,140,BR,1.0); s.t(555,124,"义",11,INK); s.t(555,152,"主断割",8.5,LG)
    s.t(555,182,"看事上的宜",8,LG)
    s.rc(430,252,250,66,BR,1.0); s.t(555,278,"礼",10,INK); s.t(555,302,"主节限：把宜立成度",8,LG)
    s.ln(555,236,555,252,BR,1.0)
    s.t(380,200,"近",11,OCH)
    s.t(380,342,"仁不尽于乐，义不尽于礼",9,BR)
    s.rc(160,356,440,38,LINE,0.9,"4 3"); s.t(380,380,"礼乐根在仁义，仁义见于礼乐",8.5,LG)
    s.save("lj1713a-ren-yi")

def s1714a():
    s=S(); s.t(380,44,"乐者敦和，率神而从天",14,INK); s.t(380,68,"率者循也：顺着气走，不硬拽",10,LG)
    import math
    d=[]
    for i in range(0,421,4):
        d.append("%.0f,%.0f"%(170+i,300-96*math.sin(i/420.0*math.pi/2)))
    s.b.append('<path d="M%s" fill="none" stroke="%s" stroke-width="1.3"/>'%(" L".join(d),BR))
    for i in range(5):
        x=200+i*84; y=300-96*math.sin((x-170)/420.0*math.pi/2); s.rc(x-3,y-3,6,6,LINE,0.8)
    s.t(170,322,"气",9,LG); s.t(596,196,"天",9.5,BR)
    s.t(380,132,"神气顺了，神自己跟上来",9,BR)
    s.rc(160,340,440,38,LINE,0.9,"4 3"); s.t(380,364,"不用音量节奏硬推情绪：一时有效，过后更乱",8.5,LG)
    s.t(380,392,"先厚其和同，气才顺",8.5,BR)
    s.save("lj1714a-shuai-shen")

def s1715a():
    s=S(); s.t(380,44,"礼者别宜，居鬼而从地",14,INK); s.t(380,68,"居者依而处之，守住分内",10,LG)
    s.rc(120,110,520,150,BR,1.0)
    s.ln(200,110,200,260,LINE,0.9); s.ln(380,110,380,260,LINE,0.9); s.ln(560,110,560,260,LINE,0.9)
    for i,lab in enumerate(["尊","中","卑"]):
        s.t(160+i*180,150,lab,9.5,INK); s.t(160+i*180,180,"各守其位",8,LG)
    s.ln(70,300,690,300,BR,1.3)
    s.t(380,324,"从地：下顺于阴",8.5,LG)
    s.rc(160,340,440,38,LINE,0.9,"4 3"); s.t(380,364,"越位而居，就不叫礼",8.5,BR)
    s.t(380,388,"知道自己站在哪儿，也只站在那儿",9,LG)
    s.save("lj1715a-ju-gui")

def s1716a():
    s=S(); s.t(380,44,"作乐以应天，制礼以配地",14,INK); s.t(380,68,"应者答也，配者合也",10,LG)
    s.ln(90,130,330,130,BR,1.2); s.t(210,116,"天",9.5,BR)
    s.rc(150,150,120,70,BR,1.0); s.t(210,176,"乐",10,INK); s.t(210,200,"如响应声",8,LG)
    s.ln(210,130,210,150,BR,1.0)
    s.rc(430,110,120,70,BR,1.0); s.t(490,136,"礼",10,INK); s.t(490,160,"如形合位",8,LG)
    s.ln(490,180,490,200,BR,1.0)
    s.ln(430,200,670,200,BR,1.2); s.t(550,216,"地",9.5,BR)
    s.t(380,258,"不另立天地，只是接上去",9.5,BR)
    s.rc(160,274,440,38,LINE,0.9,"4 3"); s.t(380,298,"标准不在多新多全，在应不应、配不配",8.5,LG)
    s.t(380,336,"不应不配，再精巧也是空的",9,BR)
    s.t(380,364,"礼乐不是罩住现实，是接住现实",8.5,LG)
    s.save("lj1716a-ying-pei")

def s1717a():
    s=S(); s.t(380,44,"礼乐明备，天地官矣",14,INK); s.t(380,68,"官者事也：各得其职",10,LG)
    for i,lab in enumerate(["君","臣","民","事"]):
        x=140+i*160
        s.ln(x,220,x,300,BR,1.4)
        s.rc(x-34,172,68,48,BR,1.0); s.t(x,202,lab,9.5,INK)
        s.ln(x-34,172,x-34,146,LINE,0.9); s.ln(x+34,172,x+34,146,LINE,0.9)
    s.ln(90,300,670,300,BR,1.3)
    s.t(380,324,"明而不暗，备而不缺",8.5,LG)
    s.rc(160,340,440,38,LINE,0.9,"4 3"); s.t(380,364,"位置不清，事便互相推",8.5,BR)
    s.t(380,394,"明与备不是好看，是让每件事找得到位置",9,LG)
    s.save("lj1717a-tian-di-guan")

def s1718a():
    s=S(); s.t(380,44,"天尊地卑，君臣定矣",14,INK); s.t(380,68,"取象，不是拟天为君",10,LG)
    s.ln(80,120,680,120,BR,1.2); s.t(380,106,"天　尊",9.5,LG)
    s.rc(300,140,160,70,BR,1.0); s.t(380,166,"君",10.5,INK); s.t(380,190,"位在上",8,LG)
    s.rc(300,236,160,70,BR,1.0); s.t(380,262,"臣",10.5,INK); s.t(380,286,"位在下",8,LG)
    s.ln(80,320,680,320,BR,1.2); s.t(380,338,"地　卑",9.5,LG)
    s.rc(160,352,440,36,LINE,0.9,"4 3"); s.t(380,375,"位定而后事行：位常变，理再正也落不下去",8.5,LG)
    s.save("lj1718a-zun-bei")

for fn in [s1710a,s1711a,s1712a,s1713a,s1714a,s1715a,s1716a,s1717a,s1718a]:
    fn()
print("ok")
