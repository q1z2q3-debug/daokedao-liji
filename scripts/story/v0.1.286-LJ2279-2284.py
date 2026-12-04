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
    def p(self,d,c=BR,w=1.2):
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"/>'%(d,c,w))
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

def a2279():
    s=S(); head(s,"不均之均","贵者不重，贱者不虚，示均也")
    s.rc(120,92,520,40,LG,1.0); s.t(380,117,"俎：以骨为主",9,INK)
    s.arr(380,132,380,152,BR,0.9)
    s.rc(120,152,240,40,BR,1.3); s.t(240,177,"贵者取贵骨",8.6,INK)
    s.rc(400,152,240,40,LG,1.2); s.t(520,177,"贱者取贱骨",8.6,INK)
    s.t(240,208,"不重：不使过厚",7.6,BR); s.t(520,208,"不虚：不使空无",7.6,BR)
    s.ln(70,226,690,226,LINE,1.0,"5,4")
    s.rc(150,240,150,34,LG,0.9); s.t(225,262,"惠均",8.4,INK)
    s.rc(310,240,140,34,LG,0.9); s.t(380,262,"政行",8.4,INK)
    s.rc(460,240,140,34,LG,0.9); s.t(530,262,"事成",8.4,INK)
    s.t(620,262,"→ 功立",8.4,BR,'start')
    s.t(380,304,"殷贵髀（厚）　周贵肩（显）　凡前贵於后",7.8,LG)
    s.t(380,332,"分肉不是后勤，是政务",9,BR)
    s.t(380,360,"我分东西时，上头的够不够克制",8.6,LG)
    s.save("lj2279a-zu-gu")

def a2280():
    s=S(); head(s,"先分列，后论年","昭为一，穆为一；昭与昭齿，穆与穆齿")
    s.rc(110,92,240,120,BR,1.2); s.t(230,114,"昭",9.4,INK)
    s.rc(410,92,240,120,LG,1.2); s.t(530,114,"穆",9.4,INK)
    for i in range(3):
        s.rc(140,128+i*26,180,20,LG,0.8); s.t(230,142+i*26,"昭 · %s"%("长　次　少"[3*i:3*i+1]) if False else "昭 · "+("长","次","少")[i],7.2,LG)
        s.rc(440,128+i*26,180,20,LG,0.8); s.t(530,142+i*26,"穆 · "+("长","次","少")[i],7.2,LG)
    s.t(380,166,"横：分辈",7.6,BR)
    s.ln(70,230,690,230,LINE,1.0,"5,4")
    s.t(380,254,"献按位次　酬按昭穆与年齿",8.4,LG)
    s.t(380,282,"赐爵在旅酬之时，不在初献",8.2,BR)
    s.t(380,310,"两套秩序叠起来，才不打架",9,INK)
    s.t(380,340,"我排座次，是先分辈还是先分年",8.6,LG)
    s.save("lj2280a-ci-jue")

def a2281():
    s=S(); head(s,"最看不见的那个人","畀煇、胞、翟、阍者，惠下之道也")
    s.rc(90,90,560,52,BR,1.3); s.t(370,112,"尸（至尊）",9.4,INK); s.t(370,130,"祭末不尽享，以其余畀下",7.4,BR)
    s.ln(370,146,370,160,BR,1.0)
    s.ln(152,160,588,160,BR,1.0)
    for xx in (152,294,436,578): s.arr(xx,160,xx,172,BR,0.9)
    for i,(a,b) in enumerate((("煇","治皮革"),("胞","掌肉"),("翟","教舞"),("阍","守门"))):
        x=90+i*142
        s.rc(x,172,124,54,LG,1.0); s.t(x+62,194,a,9.4,INK); s.t(x+62,214,b,7,LG)
    s.t(370,246,"此四守者，吏之至贱者也",8.2,BR)
    s.ln(70,262,690,262,LINE,1.0,"5,4")
    s.t(380,286,"明足以见之（先看见）　仁足以与之（肯给）",8.2,LG)
    s.t(380,314,"明君在上，则竟内之民无冻馁者",9,INK)
    s.t(380,342,"际是接缝，不是界线",8.8,BR)
    s.t(380,370,"我的分配里，有没有那个最看不见的人",8.6,LG)
    s.save("lj2281a-shang-xia")

def a2282():
    s=S(); head(s,"义归君，事归臣","禘尝之义大矣，治国之本也")
    for i,(a,b) in enumerate((("春　礿","阳"),("夏　禘","阳之盛"),("秋　尝","阴之盛"),("冬　烝","阴"))):
        x=80+i*152
        s.rc(x,92,132,44,BR if i in (1,2) else LG,1.3 if i in (1,2) else 1.0)
        s.t(x+66,112,a,8.6,INK); s.t(x+66,128,b,7,BR if i in (1,2) else LG)
    s.t(380,158,"禘：发爵赐服（赏）　　尝：出田邑·发秋政（刑）",8,LG)
    s.ln(70,174,690,174,LINE,1.0,"5,4")
    s.rc(140,188,200,40,BR,1.2); s.t(240,213,"君：明其义",8.6,INK)
    s.rc(420,188,200,40,LG,1.2); s.t(520,213,"臣：能其事",8.6,INK)
    s.t(380,250,"义者，所以济志也，诸德之发也",8.2,LG)
    s.t(380,276,"德盛 → 志厚 → 义章 → 祭敬 → 国人莫敢不敬",7.8,BR)
    s.t(380,304,"必身亲莅；有故则使人，不失其义",7.8,LG)
    s.t(380,332,"祭而不敬，何以为民父母",9,BR)
    s.t(380,362,"我做的事，义在哪一层，事在哪一层",8.6,LG)
    s.save("lj2282a-si-shi")

def a2283():
    s=S(); head(s,"铭是刻给后世的","称美而不称恶，此孝子孝孙之心也")
    s.rc(280,88,200,88,INK,1.6); s.t(380,112,"鼎",9.4,INK)
    s.t(380,134,"先祖之美",8.2,BR); s.t(380,152,"己名于下",8.2,LG); s.t(380,168,"明著后世",8.2,LG)
    s.t(380,196,"称美　不称恶",9,BR)
    s.ln(70,212,690,212,LINE,1.0,"5,4")
    for i,(a,b) in enumerate((("崇孝","对先祖"),("顺","对自己"),("教","对后世"))):
        x=110+i*186
        s.rc(x,226,160,44,LG,1.0); s.t(x+80,246,a,9,INK); s.t(x+80,262,b,7,LG)
    s.t(380,290,"壹称而上下皆得",8.6,BR)
    s.t(380,316,"明足以见之　仁足以与之　知足以利之　贤而勿伐",7.6,LG)
    s.t(380,344,"诬 · 不明 · 不仁，三者为耻",8.4,INK)
    s.t(380,372,"我为前人写的那几句，是称美还是记账",8.4,LG)
    s.save("lj2283a-ding-ming")

def a2284():
    s=S(); head(s,"礼因功假","康周公，故以赐鲁也")
    s.rc(270,88,220,40,BR,1.3); s.t(380,113,"周公：勋劳于天下",8.8,INK)
    s.arr(380,128,380,148,BR,0.9)
    s.t(380,168,"成王·康王追念而尊鲁 → 赐以重祭",8.4,BR)
    s.ln(70,182,690,182,LINE,1.0,"5,4")
    for i,(a,b) in enumerate((("外祭","郊 · 社"),("内祭","大尝 · 大禘"))):
        x=140+i*280
        s.rc(x,196,220,42,LG,1.0); s.t(x+110,215,a,8.4,LG); s.t(x+110,231,b,7.6,INK)
    for i,(a,b) in enumerate((("升歌《清庙》","堂上"),("下管《象》","堂下"),("朱干玉戚《大武》","武舞"),("八佾《大夏》","文舞"))):
        x=78+i*156
        s.rc(x,258,140,40,LG,1.0); s.t(x+70,276,a,7.2,INK); s.t(x+70,292,b,6.6,LG)
    s.t(380,320,"此天子之乐也",8.6,BR)
    s.t(380,348,"赐则可，取则僭：合法性在「赐」字",8.4,INK)
    s.t(380,374,"我承的那份光，是别人给的还是自己拿的",8.2,LG)
    s.save("lj2284a-zhou-gong")

for f in (a2279,a2280,a2281,a2282,a2283,a2284): f()
print("story done")
