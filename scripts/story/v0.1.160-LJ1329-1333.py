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

def f1329a():
    s=S(); s.t(380,54,"封于曲阜，地方七百里",15,INK); s.t(380,82,"本封五百里，加附庸二十四同",10,LG)
    s.rc(250,110,180,180,OCH,1.4); s.t(340,206,"本封 五百里",10,OCH)
    for i in range(5):
        for j in range(5):
            s.rc(444+j*13,206+i*13,11,11,LG,0.6)
    s.t(490,180,"附庸二十四同・四等",9,LG,'start')
    s.t(340,318,"五五二十五同 + 二十四同 = 四十九同",9,BR)
    s.t(340,344,"开方七乘七，得地方七百里",9,BR)
    s.t(380,376,"封土与兵赋相配：千乘为成国",9,LG)
    s.save("lj1329a-feng-lu")

def f1330a():
    s=S(); s.t(380,54,"世世祀周公，以天子之礼乐",15,INK); s.t(380,82,"一时之赐可辞，世世之赐成制",10,LG)
    xs=[240+ i*120 for i in range(4)]
    for i,x in enumerate(xs):
        s.dot(x,140,5,OCH); s.t(x,124,"%s"%(['成王命','伯禽','鲁公世世','群公?'][i]),9,BR if i<2 else LG)
        if i<3: s.arr(x+8,144,x+112,144,LG,0.9)
    s.rc(220,168,520,54,LG,0.8)
    s.t(480,200,"天子之礼乐：郊・禘・八佾・四代服器",9,OCH)
    s.t(200,200,"所授",9,LG,'end')
    s.t(380,258,"限：只祀周公一人，不及群庙",9,BR)
    s.t(380,290,"僭自此始：后世以之祀群公",9,LG)
    s.t(380,352,"授权越久，边界越模糊",9,LG)
    s.save("lj1330a-shi-shi")

def f1331a():
    s=S(); s.t(380,54,"孟春郊祀苍帝，配以后稷",15,INK); s.t(380,82,"车旗皆天子之制，所祭只到苍帝",10,LG)
    s.ln(420,120,420,286,BR,3.0)
    for i in range(12):
        y=126+i*12
        s.ln(420,y,470,y,LG,0.7)
        s.path("M 470,%d L 484,%d L 470,%d Z"%(y-4,y+4,y+10),LG,0.6)
    s.t(400,150,"十二旒",9,LG,'end')
    s.dot(420,110,7,OCH); s.t(420,98,"日月之章",9,OCH)
    s.t(420,306,"大路（殷之祭天车）",8,BR)
    s.t(300,200,"配：后稷",10,BR,"end")
    s.t(380,352,"器可借，所祭不可尽借",9,LG)
    s.save("lj1331a-jiao-tian")

def f1332a():
    s=S(); s.t(380,54,"牲用白牡",15,INK); s.t(380,82,"尊周公，故用殷牲，不用周之骍",10,LG)
    s.path("M 300,190 Q 300,140 350,135 Q 400,132 400,190 Z",INK,1.2)
    s.ln(350,135,330,112,INK,1.0); s.ln(330,112,320,120,INK,1.0)
    s.ln(350,135,372,110,INK,1.0); s.ln(372,110,382,118,INK,1.0)
    s.t(350,208,"白牡（殷牲）",10,OCH)
    s.path("M 500,190 Q 500,140 550,135 Q 600,132 600,190 Z",LG,1.0)
    s.ln(500,150,600,186,LG,1.0); s.ln(600,150,500,186,LG,1.0)
    s.t(550,208,"骍（周牲）",10,LG)
    s.t(380,262,"周人尚赤，而祀周公独用白",10,BR)
    s.t(380,352,"尊其人，则从其本来",9,LG)
    s.save("lj1332a-bai-mu")

def f1333a():
    s=S(); s.t(380,54,"升歌《清庙》，下管《象》",15,INK); s.t(380,82,"人声在上，管声在下",10,LG)
    s.rc(180,116,400,60,LG,0.8,dash='6,4')
    s.t(380,152,"堂上・升歌《清庙》",11,OCH)
    s.rc(180,196,400,60,LG,0.8)
    s.t(380,232,"堂下・下管《象》",11,BR)
    s.rc(180,276,400,24,LG,0.8,dash='2,3')
    s.t(380,293,"舞：大武（朱干玉戚）・大夏（皮弁素积）",9,LG)
    s.t(380,352,"同一场乐，位置即等级",9,LG)
    s.save("lj1333a-sheng-ge")

for fn in [f1329a,f1330a,f1331a,f1332a,f1333a]: fn()
print("story160 done")
