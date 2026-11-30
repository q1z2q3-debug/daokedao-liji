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
    def rc(self,x,y,w,h,c=INK,sw=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(x,y,w,h,c,sw,d))
    def dot(self,x,y,r=3.0,c=INK):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(x,y,r,c))
    def ring(self,x,y,r=8,c=INK,sw=1.1):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>'%(x,y,r,c,sw))
    def ell(self,cx,cy,rx,ry,c=INK,sw=1.1):
        self.b.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="none" stroke="%s" stroke-width="%s"/>'%(cx,cy,rx,ry,c,sw))
    def path(self,d,c=INK,sw=1.1,fill="none"):
        self.b.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>'%(d,fill,c,sw))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def arr(self,x1,y1,x2,y2,c=BR,w=1.0):
        self.ln(x1,y1,x2,y2,c,w)
        dx,dy=x2-x1,y2-y1; L=(dx*dx+dy*dy)**0.5; ux,uy=dx/L,dy/L; k=7
        self.ln(x2,y2,x2-ux*k+uy*k*0.5,y2-uy*k-ux*k*0.5,c,w)
        self.ln(x2,y2,x2-ux*k+uy*k*0.5,y2-uy*k+ux*k*0.5,c,w)
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")

def f1314a():
    s=S(); s.t(380,54,"童子：质在内，华在边",15,INK); s.t(380,82,"黑布为身，朱锦为缘",10,LG)
    s.rc(240,130,200,150,INK,1.2)
    for seg in [(240,130,240,280),(240,130,440,130),(440,130,440,280)]:
        s.ln(*seg,BR,2.2)
    s.t(340,208,"缁布",12,INK)
    s.t(470,150,"朱锦缘",9,BR,'start')
    s.t(380,306,"锦绅・并纽・锦束发，皆朱锦",9,BR)
    s.t(380,342,"质在内者朴，见人者文",9,LG)
    s.save("lj1314a-tong-zi")

def f1315a():
    s=S(); s.t(380,54,"后祭先饭",15,INK); s.t(380,82,"敬食的次序，让给人",10,LG)
    s.rc(120,120,240,190,LG,1.0); s.rc(400,120,240,190,LG,1.0)
    s.t(240,150,"饭",12,INK); s.t(240,190,"先：为尊者尝",9,BR)
    s.t(240,240,"祭",12,INK); s.t(240,280,"后：敬在其后",9,BR)
    s.t(520,150,"客祭",12,INK); s.t(520,190,"主人曰：不足祭",9,LG)
    s.t(520,240,"客飧",12,INK); s.t(520,280,"主人辞以疏",9,LG)
    s.ln(120,320,680,320,LG,0.8,'4,3')
    s.t(380,346,"先后颠倒一格，谦意便现",9,LG)
    s.save("lj1315a-hou-ji")

def f1316a():
    s=S(); s.t(380,54,"一瓜三段",15,INK); s.t(380,82,"祭其上，食其中，弃其操",10,LG)
    s.ell(380,210,120,86,OCH,1.2)
    s.ln(380,124,380,296,LG,0.9,'4,3')
    s.t(380,112,"上环：祭",10,BR)
    s.t(556,206,"中：食",10,INK,'start')
    s.t(204,206,"所操：弃",9,LG,'end')
    s.ring(380,210,10,INK,1.0)
    s.t(380,352,"疐在上，脱华在下，弃其两头",9,LG)
    s.save("lj1316a-gua-ji")

def f1317a():
    s=S(); s.t(380,54,"一顿饭说的话",15,INK); s.t(380,82,"不辞，不食肉，径飧",10,LG)
    s.rc(200,140,360,140,LG,1.0)
    s.t(380,180,"礼食：胾→殽→肩→飧",11,INK)
    s.t(380,214,"孔子：不辞・不食肉・径飧",11,BR)
    s.arr(380,244,380,268,OCH,1.0)
    s.t(380,290,"示：待己与馔皆非礼",9,OCH)
    s.t(380,344,"不说一句，只改吃法",9,LG)
    s.save("lj1317a-kong-zi")

def f1318a():
    s=S(); s.t(380,54,"受赐两步",15,INK); s.t(380,82,"物已归你，权未归你",10,LG)
    s.rc(150,150,180,110,INK,1.1); s.rc(430,150,180,110,LG,1.0)
    s.t(240,180,"受赐",12,INK); s.t(240,220,"赐至则拜",9,LG)
    s.t(520,180,"用之",12,INK); s.t(520,220,"君有命乃乘服",9,BR)
    s.arr(340,205,420,205,OCH,1.2); s.t(380,190,"命",9,OCH)
    s.rc(230,300,300,20,LG,0.9)
    s.t(380,314,"稽首・据掌・致诸地",10,BR)
    s.t(380,350,"重赐再拜，酒肉一拜",9,LG)
    s.save("lj1318a-che-ma")

for fn in [f1314a,f1315a,f1316a,f1317a,f1318a]: fn()
print("story157 done")
