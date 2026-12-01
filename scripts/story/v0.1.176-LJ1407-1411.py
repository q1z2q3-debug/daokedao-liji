# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
class S:
    def __init__(self):
        self.b=['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>'%(P,BR)]
    def ln(self,x1,y1,x2,y2,c=INK,w=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,x2,y2,c,w,d))
    def rc(self,x,y,w,h,c=INK,sw=1.1,dash=None,fill="none"):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>'%(x,y,w,h,fill,c,sw,d))
    def dot(self,x,y,r=3.0,c=INK):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(x,y,r,c))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")

def f1407a():
    s=S(); s.t(380,52,"尊向上，不向内",15,INK); s.t(380,80,"宗子母在为妻禫",10,LG)
    s.t(200,112,"父在",9,LG); s.t(560,112,"父没母在",9,OCH)
    s.rc(120,126,160,60,LG,0.9,dash="4 3"); s.t(200,152,"不杖",9,LG); s.t(200,174,"亦不禫",9,LG)
    s.rc(480,126,160,60,BR,1.1); s.t(560,152,"得杖",9,INK); s.t(560,174,"又得禫",9,OCH)
    s.ln(280,156,480,156,LG,0.9,dash="4 3"); s.t(380,148,"父没",8,LG)
    s.t(380,240,"宗子之妻，与宗子同尊",9,BR)
    s.t(380,270,"母亲之尊只对媳妇，不对儿子的妻",9,LG)
    s.t(380,352,"所压者去，则所伸者来",9,BR)
    s.save("lj1407a-qi-zhun")

def f1408a():
    s=S(); s.t(380,52,"礼许推类，必带条件",15,INK); s.t(380,80,"为慈母后者，为庶母、祖庶母可也",10,LG)
    rows=[("慈母后",118,"父命乳养，服三年"),("庶母后",168,"妾有子而子死"),("祖庶母后",218,"父之妾，子死今无")]
    for a,y,b in rows:
        s.rc(180,y-18,180,36,BR if a=="慈母后" else LG,1.0 if a=="慈母后" else 0.9); s.t(270,y+4,a,9,INK)
        s.t(380,y+4,b,8,LG,"start")
    s.t(180,262,"条件",9,OCH); s.rc(180,276,300,50,BR,1.0); s.t(330,306,"必尝有子而子死；无子则不得立后",9,INK)
    s.t(380,360,"带条件推，才不滥",9,BR)
    s.save("lj1408a-tui-lei")

def f1409a():
    s=S(); s.t(380,52,"列举不是清单",15,INK); s.t(380,80,"为父、母、妻、长子禫",10,LG)
    s.t(380,112,"记文所举四目",9,OCH)
    for i,(t) in enumerate(["父","母","妻","长子"]):
        s.rc(140+i*120,126,100,50,BR,1.0); s.t(190+i*120,156,t,10,INK)
    s.t(380,206,"记文不具者",9,LG)
    for i,(t) in enumerate(["妻为夫","慈母","（余三年之服）"]):
        s.rc(160+i*150,220,130,44,LG,0.9,dash="4 3"); s.t(225+i*150,248,t,8,LG)
    s.t(380,300,"服三年者，皆得禫",9,BR)
    s.t(380,352,"把列举当清单，就把活礼读成死条文",9,BR)
    s.save("lj1409a-si-mu")

def f1410a():
    s=S(); s.t(380,52,"祭有止处",15,INK); s.t(380,80,"慈母与妾母，不世祭也",10,LG)
    s.rc(200,116,150,54,BR,1.0); s.t(275,148,"子：祭",9,OCH)
    s.rc(410,116,150,54,LG,0.9,dash="4 3"); s.t(485,148,"孙：止",9,LG)
    s.ln(350,143,410,143,BR,1.0,dash="4 3"); s.t(380,134,"一世",8,BR)
    s.rc(200,196,360,50,LG,0.9,dash="4 3"); s.t(380,226,"正嫡则世世祭",9,LG)
    s.t(380,286,"恩止於身受之人，祭亦止之",9,BR)
    s.t(380,320,"宁可让它止，不让它假",9,LG)
    s.t(380,360,"於子祭，於孙止",9,BR)
    s.save("lj1410a-bu-shi-ji")

def f1411a():
    s=S(); s.t(380,52,"承其位，不承其亲",15,INK); s.t(380,80,"冠不为殇，笄不为殇；为殇后者以本亲之服",10,LG)
    s.rc(120,116,150,54,LG,0.9); s.t(195,148,"男子：冠",9,INK)
    s.rc(490,116,150,54,LG,0.9); s.t(565,148,"妇人：笄",9,INK)
    s.t(380,148,"成人，不为殇",9,OCH)
    s.rc(140,204,220,54,BR,1.0); s.t(250,236,"殇者：无为人父之道",9,INK)
    s.rc(420,204,220,54,BR,1.1); s.t(530,236,"为殇后者：承其宗",9,INK)
    s.ln(360,231,420,231,BR,1.0,dash="4 3")
    s.t(380,290,"宗不可绝，而殇不可为父",9,LG)
    s.t(380,320,"以兄弟之服服之，事事如子",9,LG)
    s.t(380,360,"所服者亲，所承者宗，两不相混",9,BR)
    s.save("lj1411a-guan-ji")

for fn in [f1407a,f1408a,f1409a,f1410a,f1411a]: fn()
print("story176 ok")
