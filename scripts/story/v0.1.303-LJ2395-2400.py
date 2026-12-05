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
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s,t1,t2): s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2395():
    s=S(); head(s,"四样都没用力，四样都成了","子言之：归乎，君子隐而显")
    pairs=[("身隐","而德显"),("不矜","而庄"),("不厉","而威"),("不言","而信")]
    for i,(a,b) in enumerate(pairs):
        x=40+i*180
        s.rc(x,96,160,52,LG,1.0)
        s.t(x+80,118,a,8.0,LG); s.t(x+80,138,b,8.6,INK)
    s.ln(70,168,690,168,LINE,1.0,"5,4")
    s.t(380,192,"前一半是「没做什么」，后一半是「却成了」",7.6,LG)
    s.t(380,220,"仪表不是做出来的，是德积在里面透出来的",7.6,BR)
    s.t(380,248,"「归乎」：走遍天下，没人用他",7.4,INK)
    s.t(380,276,"此孔子应聘诸侯，莫能用己，心厌倦之辞",7.0,LG)
    s.t(380,304,"他一生不矜不厉不言，诸侯就是不用他",7.2,LG)
    s.t(380,340,"我这四样，哪一样是在用力",7.8,BR)
    s.save("lj2395a-gui-hu")

def a2396():
    s=S(); head(s,"不是让人怕你，是让人不敢轻慢你","君子不失足于人，不失色于人，不失口于人")
    rows=[("足","足容重","貌足畏"),("色","色容庄","色足惮"),("口","口容止","言足信")]
    for i,(a,b,c) in enumerate(rows):
        y=90+i*54
        s.rc(70,y,90,42,LG,1.0); s.t(115,y+27,a,9.4,INK)
        s.t(230,y+27,b,8.4,BR)
        s.t(400,y+27,"›",9,LG)
        s.t(520,y+27,c,8.4,INK)
    s.ln(70,262,690,262,LINE,1.0,"5,4")
    s.t(380,286,"重、庄、止：三个字都是「收」",7.8,LG)
    s.t(380,312,"不作夸毗进退、籧篨戚施、谄私曲媚",7.0,LG)
    s.t(380,340,"敬忌：外敬而心戒，则无可择之言",7.4,BR)
    s.save("lj2396a-san-bu-shi")

def a2397():
    s=S(); head(s,"敬到极处，最易松","裼袭之不相因也，欲民之毋相渎也")
    s.rc(120,92,180,50,BR,1.2); s.t(210,114,"裼",9.4,BR); s.t(210,132,"礼不盛：露裼衣",6.4,LG)
    s.rc(460,92,180,50,LG,1.1); s.t(550,114,"袭",9.4,INK); s.t(550,132,"礼盛：重掩上服",6.4,LG)
    s.t(380,168,"不相因：一场典礼里要换好几次",7.6,LG)
    s.ln(70,186,690,186,LINE,1.0,"5,4")
    s.t(380,210,"若始终恒裼袭，是相因也",7.6,INK)
    s.t(380,236,"一直一个样子，人就疲了、轻慢了",7.6,BR)
    s.t(380,264,"祭极敬，不继之以乐",7.8,INK)
    s.t(380,290,"朝极辨，不继之以倦",7.8,INK)
    s.t(380,318,"敬到极处最易松，所以要在极处设防",7.2,LG)
    s.t(380,352,"我这一套，是不是一直一个样",7.8,BR)
    s.save("lj2397a-ti-xi")

def a2398():
    s=S(); head(s,"祸不是打退的，是躲开时它追不上你","君子慎以辟祸，笃以不掩，恭以远耻")
    for i,(a,b) in enumerate((("慎","辟祸"),("笃","不掩"),("恭","远耻"))):
        x=56+i*222
        s.rc(x,94,190,56,LG,1.0)
        s.t(x+95,116,a,10.4,BR); s.t(x+95,138,b,7.6,INK)
    s.ln(70,174,690,174,LINE,1.0,"5,4")
    s.t(380,198,"三个「以」是三把伞，不是三把刀",7.8,LG)
    s.t(380,226,"祸从动出，故以慎",7.4,INK)
    s.t(380,252,"困迫多因根基薄，故以厚",7.4,INK)
    s.t(380,278,"耻多从慢人而来，故以恭",7.4,INK)
    s.t(380,306,"三样都不是聪明，都是笨功夫",7.6,BR)
    s.t(380,342,"我这三把伞，撑开哪一把",7.8,BR)
    s.save("lj2398a-shen-yi")

def a2399():
    s=S(); head(s,"强与偷，都是一天一天来的","君子庄敬日强，安肆日偷")
    s.p("M180,110 L180,300",BR,1.2); s.p("M180,110 L172,126 M180,110 L188,126",BR,1.2)
    s.t(180,322,"庄敬",8.6,BR); s.t(180,90,"日强",8.4,BR)
    s.p("M580,300 L580,110",LG,1.2); s.p("M580,300 L572,284 M580,300 L588,284",LG,1.2)
    s.t(580,90,"安肆",8.6,INK); s.t(580,322,"日偷",8.4,INK)
    s.t(380,150,"一个「日」字",9.4,OCH)
    s.t(380,176,"是机关",8.0,LG)
    s.ln(70,196,690,196,LINE,1.0,"5,4")
    s.t(380,220,"不以一日使其躬儳焉如不终日",8.0,INK)
    s.t(380,246,"不许自己有一天活得像条贱命",7.4,LG)
    s.t(380,274,"齐戒事鬼神，择日月见君，恐民之不敬",7.2,LG)
    s.t(380,302,"狎侮，死焉而不畏也",7.8,BR)
    s.t(380,338,"我今天是在强，还是在偷",7.8,BR)
    s.save("lj2399a-zhuang-jing")

def a2400():
    s=S(); head(s,"不设门槛，关系就贱了","无辞不相接也，无礼不相见也")
    s.rc(70,94,200,50,LG,1.0); s.t(170,116,"无辞",8.6,LG); s.t(170,134,"不相接",7.4,INK)
    s.rc(300,94,200,50,LG,1.0); s.t(400,116,"无礼",8.6,LG); s.t(400,134,"不相见",7.4,INK)
    s.rc(530,94,160,50,BR,1.2); s.t(610,122,"毋相亵",8.4,BR)
    s.t(380,170,"辞与礼是两道门槛：不让关系变贱",7.6,LG)
    s.ln(70,188,690,188,LINE,1.0,"5,4")
    s.t(380,212,"初筮告",8.6,BR)
    s.t(380,238,"再三渎，渎则不告",8.6,BR)
    s.t(380,264,"童蒙初来问师，师告之；一遍遍来问，就不说了",7.2,LG)
    s.t(380,292,"敬的背面：不轻慢地反复索取",7.6,INK)
    s.t(380,320,"连问问题都有分寸",7.4,LG)
    s.t(380,356,"我是不是把什么都问得太随便了",7.6,BR)
    s.save("lj2400a-wu-ci")

for f in (a2395,a2396,a2397,a2398,a2399,a2400): f()
print("story done")
