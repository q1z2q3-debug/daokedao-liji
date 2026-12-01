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

def f1377a():
    s=S(); s.t(380,52,"不降与不伸：两力相抵",15,INK); s.t(380,80,"对妻党要厚，对己身要抑",10,LG)
    s.rc(100,140,180,56,BR,1.2); s.t(190,166,"世子",10,OCH); s.t(190,186,"与君连体",8,BR)
    s.rc(500,132,180,74,LG,0.9,dash="5 3"); s.t(590,158,"妻之父母",10,INK)
    s.t(590,182,"不降",9,OCH)
    s.ln(280,168,500,168,BR,1.2)
    s.t(390,158,"为妻故亲之",8,LG)
    s.rc(500,236,180,64,LG,0.9); s.t(590,262,"为妻：齐衰不杖",9,INK)
    s.t(590,284,"君为之主，子不得伸",8,LG)
    s.ln(190,196,190,260,BR,1.0); s.ln(190,260,500,268,LG,1.0,dash="3 3")
    s.t(380,352,"一「不降」厚其外，一「不伸」抑其内",9,BR)
    s.save("lj1377a-bu-jiang")

def f1378a():
    s=S(); s.t(380,52,"祭与尸：两个方向的从",15,INK); s.t(380,80,"祭从子之位，尸从父之爵",10,LG)
    s.t(380,116,"父为士・子为天子诸侯",9,LG)
    s.rc(120,140,180,56,BR,1.1); s.t(210,164,"祭：天子诸侯之礼",9,OCH); s.t(210,184,"从子之位",8,BR)
    s.rc(460,140,180,56,LG,0.9,dash="4 3"); s.t(550,164,"尸：仍服士服",9,LG); s.t(550,184,"从父之爵",8,LG)
    s.ln(210,196,210,236,BR,1.0); s.ln(550,196,550,236,LG,1.0,dash="3 3")
    s.t(380,222,"子不敢以己爵加之",9,BR)
    s.rc(230,252,300,50,BR,1.2); s.t(380,282,"祭隆而尸不加：两不相蒙",9,OCH)
    s.t(380,352,"父贵子卑者，祭与尸皆如士：罪没其位",9,BR)
    s.save("lj1378a-ji-cong-zi")

def f1379a():
    s=S(); s.t(380,52,"出与反：四格定一服",15,INK); s.t(380,80,"父母之丧，以练为界；出则绝族，反则复归",10,LG)
    s.t(270,112,"未练（十三月内）",9,OCH); s.t(540,112,"既练（已过小祥）",9,OCH)
    cells=[(140,118,328,198,"出","三年","情更隆於父母"),(452,118,640,198,"出","已（止）","期服已除"),
           (140,206,328,286,"反","期","至小祥而除"),(452,206,640,286,"反","遂","终三年乃除")]
    for x1,y1,x2,y2,t1,t2,t3 in cells:
        s.rc(x1,y1,x2-x1,y2-y1,LG,0.9)
        s.t(x1+14,y1+20,t1,9,BR,"start")
        s.t((x1+x2)/2,y1+46,t2,11,OCH)
        s.t((x1+x2)/2,y1+64,t3,8,LG)
    s.t(390,150,"当舅姑丧",9,BR)
    s.t(390,172,"而出即除之",9,BR)
    s.t(380,310,"练前练后，服之终始全变",9,LG)
    s.t(380,352,"两个开关、两个刻度，交错即四种服",9,BR)
    s.save("lj1379a-chu-er-chu")

def f1380a():
    s=S(); s.t(380,52,"以时量丧：一把尺子",15,INK); s.t(380,80,"月数不齐，时数则齐",10,LG)
    rows=[("再期","三年",150),("期","二年",188),("九月・七月","三时",226),("五月","二时",264),("三月","一时",302)]
    for a,b,y in rows:
        s.t(200,y,a,9,INK,"end")
        s.t(290,y,"→" if False else "＝",10,BR)
        s.rc(330,y-16,120,32,LG,0.8); s.t(390,y+4,b,9,OCH)
    s.ln(470,140,470,310,LG,0.8,dash="4 3")
    for y,lab in [(150,"三月"),(188,"六月"),(226,"九月"),(264,"十二月"),(302,"十五月")]:
        pass
    s.t(560,180,"一节 = 一气",9,BR)
    s.t(560,206,"以时计，不以月计",9,LG)
    s.t(380,352,"约而整，故可行；哀情遂有节律",9,BR)
    s.save("lj1380a-wu-jie")

def f1381a():
    s=S(); s.t(380,52,"恩之射程：不责其所不能",15,INK); s.t(380,80,"未见其人则不责其哀，恩轻者不追",10,LG)
    s.t(220,120,"生不及者",10,OCH)
    s.rc(140,136,160,60,LG,0.9,dash="5 3"); s.t(220,162,"子生於外",9,LG); s.t(220,184,"未及归见",8,LG)
    s.ln(220,196,220,240,LG,1.0,dash="3 3")
    s.rc(140,240,160,56,LG,0.9); s.t(220,264,"父税而己否",9,BR); s.t(220,284,"不责非时之恩",8,LG)
    s.t(570,120,"君已除而后闻",10,OCH)
    s.rc(490,136,160,60,LG,0.9,dash="5 3"); s.t(570,162,"臣出聘久留",9,LG); s.t(570,184,"恩轻",8,LG)
    s.ln(570,196,570,240,LG,1.0,dash="3 3")
    s.rc(490,240,160,56,BR,1.1); s.t(570,264,"不税",9,BR); s.t(570,284,"当期则服",8,LG)
    s.t(380,352,"礼不向人索取其所不能给的",9,BR)
    s.save("lj1381a-bu-ji")

for fn in [f1377a,f1378a,f1379a,f1380a,f1381a]: fn()
print("story170 ok")
