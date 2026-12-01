# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
class S:
    def __init__(self):
        self.b=['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>'%(P,BR),
                '<line x1="40" y1="330" x2="720" y2="330" stroke="%s" stroke-width="1.1"/>'%BR]
    def ln(self,x1,y1,x2,y2,c=INK,w=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,x2,y2,c,w,d))
    def rc(self,x,y,w,h,c=INK,sw=1.1,dash=None,fill="none"):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>'%(x,y,w,h,fill,c,sw,d))
    def dot(self,x,y,r=3.0,c=INK):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(x,y,r,c))
    def path(self,d,c=INK,sw=1.1,fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>'%(d,fill,c,sw))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")

def f1372a():
    s=S(); s.t(380,52,"殇与无后：不祭者归于何处",15,INK); s.t(380,80,"庶子不祭，从祖祔食，宗子主之",10,LG)
    s.rc(290,120,180,44,LG,0.9,dash="5 3"); s.t(380,148,"祖庙",11,INK)
    s.ln(380,164,380,188,BR,1.2)
    s.t(380,210,"祔食：附於祖而受祭",9,OCH)
    s.rc(150,240,150,52,LG,0.8); s.t(225,262,"殇",10,INK); s.t(225,282,"未成人",8,LG)
    s.rc(430,240,150,52,LG,0.8,dash="4 3"); s.t(505,262,"无后",10,LG); s.t(505,282,"成人无子",8,LG)
    s.ln(260,240,340,196,LG,1.0,dash="3 3"); s.ln(470,240,420,196,LG,1.0,dash="3 3")
    s.t(380,352,"祭在祖庙，礼在宗子：物共而主不共",9,BR)
    s.save("lj1372a-shan-yu-wu-hou")

def f1373a():
    s=S(); s.t(380,52,"不祭：一种归属的标记",15,INK); s.t(380,80,"有爵乃立庙，无庙则不祭",10,LG)
    s.t(560,138,"爵定庙数",9,LG)
    s.rc(290,120,180,40,LG,0.9,dash="5 3"); s.t(380,146,"下士：得一庙",10,INK)
    s.ln(380,160,380,180,LG,1.0)
    s.rc(150,180,180,52,BR,1.2); s.t(240,204,"宗子",10,OCH); s.t(240,222,"立祢庙，主祭",8,BR)
    s.rc(430,180,180,52,LG,0.9,dash="4 3"); s.t(520,204,"庶子",10,LG); s.t(520,222,"不立庙，共牲",8,LG)
    s.ln(380,160,240,180,LG,1.0); s.ln(380,160,520,180,LG,1.0)
    s.t(380,268,"「明其宗也」：不祭即是一种宣示",9,BR)
    s.t(380,352,"庙随宗子，不随庶子；族有一庙，房无二主",9,BR)
    s.save("lj1373a-miao-sui-jue")

def f1374a():
    s=S(); s.t(380,52,"四轴：一切服的四个方向",15,INK); s.t(380,80,"亲亲・尊尊・长长・男女有别",10,LG)
    cx,cy=380,210
    for i,(dx,dy,lab,sub) in enumerate([(-170,-60,"亲亲","父母"),(170,-60,"尊尊","祖以上"),(-170,80,"长长","兄与旁"),(170,80,"有别","男女")]):
        x,y=cx+dx,cy+dy
        s.rc(x-70,y-30,140,60,LG,0.8)
        s.t(x,y-4,lab,11,OCH); s.t(x,y+18,sub,8,LG)
        s.ln(cx+ (dx*0.42), cy+(dy*0.42), x+(-dx*0.29), y+(-dy*0.29), BR,1.0)
    s.dot(cx,cy,4,BR); s.t(cx,cy+22,"服",10,BR)
    s.t(380,352,"二百余条服制，皆自此四轴生出",9,BR)
    s.save("lj1374a-si-zhou")

def f1375a():
    s=S(); s.t(380,52,"借来的服：随主体存亡",15,INK); s.t(380,80,"徒从者人亡则止，属从者人没犹服",10,LG)
    s.t(200,120,"徒从",11,OCH); s.t(560,120,"属从",11,OCH)
    s.rc(200-70,136,140,44,LG,0.8,dash="4 3"); s.t(200,160,"所从之人",9,LG)
    s.rc(560-70,136,140,44,BR,1.0); s.t(560,160,"己之母党",9,BR)
    s.ln(200,180,200,244,LG,1.0,dash="3 3"); s.ln(560,180,560,244,BR,1.2)
    s.rc(200-70,244,140,50,LG,0.8,dash="5 3"); s.t(200,268,"亡则已",10,LG)
    s.rc(560-70,244,140,50,BR,1.0); s.t(560,268,"没犹服",10,OCH)
    s.t(380,318,"一以人为据，一以亲为据",9,BR)
    s.t(380,352,"依附而得的服，有失效之限；本自有亲的服，人亡而义存",9,LG)
    s.save("lj1375a-tu-cong")

def f1376a():
    s=S(); s.t(380,52,"不王不禘：六个字的铁律",15,INK); s.t(380,80,"最高的祭，只属于最高的位",10,LG)
    s.rc(290,120,180,60,BR,1.3); s.t(380,148,"天子",11,OCH); s.t(380,168,"得禘（郊天）",9,BR)
    s.ln(380,186,380,210,BR,1.2)
    s.t(380,230,"诸侯以下：不得",10,LG)
    s.ln(300,250,460,250,LG,0.7,dash="3 3")
    s.rc(150,270,150,44,LG,0.8,dash="4 3"); s.t(225,296,"诸侯",9,LG)
    s.rc(430,270,150,44,LG,0.8,dash="4 3"); s.t(505,296,"卿大夫士",9,LG)
    s.t(380,352,"非财力之限，是名分之限",9,BR)
    s.save("lj1376a-bu-wang-bu-di")

for fn in [f1372a,f1373a,f1374a,f1375a,f1376a]: fn()
print("story169 ok")
