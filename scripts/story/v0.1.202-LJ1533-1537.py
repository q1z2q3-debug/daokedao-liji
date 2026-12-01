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

def f1533a():
    s=S(); s.t(380,52,"摆在面前，不等于吃到",15,INK); s.t(380,80,"两个「弗」，同一缺",10,LG)
    s.rc(120,104,240,110,LG,0.9,"4 3"); s.t(240,130,"嘉肴",11,LG); s.t(240,156,"弗食",11,BR); s.t(240,182,"不知其旨",9,LG); s.t(240,204,"舌未动",8,LG)
    s.rc(400,104,240,110,LG,0.9,"4 3"); s.t(520,130,"至道",11,LG); s.t(520,156,"弗学",11,BR); s.t(520,182,"不知其善",9,LG); s.t(520,204,"心未动",8,LG)
    s.t(380,248,"物已在，理已在",9,LG)
    s.t(380,276,"所缺的是你那一步",9,BR)
    s.rc(160,296,440,44,LG,0.9); s.t(380,318,"学不在「有」，在「取」",9,INK)
    s.t(380,362,"收藏不等于读过",9,LG)
    s.save("lj1533a-jia-yao")

def f1534a():
    s=S(); s.t(380,52,"两面镜子",15,INK); s.t(380,80,"学照短处，教照不通",10,LG)
    s.rc(110,102,220,96,LG,0.9,"4 3"); s.t(220,128,"学",12,LG); s.t(220,154,"知不足",10,BR); s.t(220,178,"睹己行之短",8,LG)
    s.rc(430,102,220,96,LG,0.9,"4 3"); s.t(540,128,"教",12,LG); s.t(540,154,"知困",10,BR); s.t(540,178,"见己道未达",8,LG)
    s.t(380,222,"不足是缺，困是塞",9,BR)
    s.rc(140,246,220,48,LG,0.9,"4 3"); s.t(250,268,"自反",10,INK); s.t(250,288,"求诸己",8,LG)
    s.rc(400,246,220,48,LG,0.9,"4 3"); s.t(510,268,"自强",10,INK); s.t(510,288,"修业不倦",8,LG)
    s.t(380,322,"最险的不是不会",9,LG)
    s.t(380,350,"是不知道自己不会",9,BR)
    s.t(380,382,"学照见短，人乃有向上的由头",9,LG)
    s.save("lj1534a-liang-jing")

def f1535a():
    s=S(); s.t(380,52,"教与学，都在长",15,INK); s.t(380,80,"不是一个给，一个收",10,LG)
    s.rc(140,104,180,90,LG,0.9,"4 3"); s.t(230,132,"教",12,LG); s.t(230,158,"知己困而强之",9,BR); s.t(230,182,"教能长学",8,LG)
    s.rc(440,104,180,90,LG,0.9,"4 3"); s.t(530,132,"学",12,LG); s.t(530,158,"道业成就",9,BR); s.t(530,182,"学能长教",8,LG)
    s.ln(320,150,440,150,LINE,1.0); s.t(380,142,"相")
    s.t(380,222,"上「学」为教，下「学」为学",9,LG)
    s.rc(160,246,440,50,BR,1.1); s.t(380,268,"学学半：教人益己之学半",10,INK); s.t(380,288,"不是分出，是翻一番",8,LG)
    s.t(380,330,"教不是存货的支出",9,LG)
    s.t(380,360,"是存货的收入",9,BR)
    s.t(380,390,"两边都长，才叫「相」",9,LG)
    s.save("lj1535a-xiang-zhang")

def f1536a():
    s=S(); s.t(380,52,"一张从门口铺到国都的网",15,INK); s.t(380,80,"塾、庠、序、学，一字一级",10,LG)
    items=[("塾","家·门侧之堂"),("庠","党·五百家"),("序","遂·万二千五百家"),("学","国·俊选所升")]
    ys=[206,172,138,104]
    xs=[80,240,400,570]
    ws=[150,150,160,170]
    for i,(a,b) in enumerate(items):
        s.rc(xs[i],ys[i],ws[i],54,BR if i==3 else LG,1.1 if i==3 else 0.9,"4 3" if i<3 else None)
        s.t(xs[i]+ws[i]/2,ys[i]+22,a,12,INK if i==3 else LG)
        s.t(xs[i]+ws[i]/2,ys[i]+42,b,8,LG)
    s.t(380,290,"二十五家共一巷，巷首有门，门边有塾",9,LG)
    s.t(380,316,"仕而退者，归教闾里，朝夕坐於门",9,BR)
    s.rc(160,336,440,44,LG,0.9); s.t(380,358,"每一级都「教所升者」：学有梯",9,INK)
    s.save("lj1536a-si-ji")

def f1537a():
    s=S(); s.t(380,52,"入不能断，考不能密",15,INK); s.t(380,80,"比年入学，中年考校",10,LG)
    s.ln(110,180,650,180,LINE,1.2)
    for x in [150,260,370,480,590]:
        s.ln(x,166,x,194,INK,1.0); s.t(x,212,"入",8,LG)
    s.t(110,158,"每岁"); s.t(650,158,"每岁")
    s.ln(110,254,650,254,LINE,0.8,"5 4")
    for x in [205,425,645]:
        s.ln(x,240,x,268,LG,0.9); s.t(x,286,"考",8,BR)
    s.t(380,318,"入者常，考者节",9,BR)
    s.rc(140,336,480,44,LG,0.9); s.t(380,358,"所考者：德行道艺，整个的人",9,INK)
    s.t(380,392,"小考间岁，大比三年",9,LG)
    s.save("lj1537a-bi-nian")

f1533a(); f1534a(); f1535a(); f1536a(); f1537a()
print("ok")
