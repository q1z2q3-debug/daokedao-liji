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

def f1412a():
    s=S(); s.t(380,52,"总有一人替丧事守着",15,INK); s.t(380,80,"久而不葬：主丧者不除，旁亲终月数",10,LG)
    s.rc(140,116,190,64,BR,1.1); s.t(235,142,"主丧者",10,OCH); s.t(235,166,"不除，待葬",9,INK)
    s.rc(430,116,190,64,LG,0.9,dash="4 3"); s.t(525,142,"旁亲",10,LG); s.t(525,166,"终月数而除",9,LG)
    s.t(380,216,"四人为主：子为父・妻为夫・臣为君・孙为祖",9,LG)
    s.rc(300,244,160,48,LG,0.9); s.t(380,272,"除后藏之",9,INK)
    s.ln(380,292,380,316,BR,1.0,dash="4 3"); s.t(430,308,"至葬反服",9,BR)
    s.t(380,364,"不葬者丧不变，故仍麻",9,LG)
    s.save("lj1412a-bu-chu")

def f1413a():
    s=S(); s.t(380,52,"一根不换的簪子",15,INK); s.t(380,80,"箭笄终丧三年，有除无变",10,LG)
    s.ln(140,150,620,150,LG,1.2)
    s.dot(200,150,4,BR); s.t(200,138,"始丧",8,LG)
    s.dot(560,150,4,BR); s.t(560,138,"三年毕",8,LG)
    s.t(380,180,"箭笄自始一贯，中途不换",9,BR)
    s.rc(230,214,300,54,BR,1.0); s.t(380,246,"女子在室为父：箭笄",9,INK)
    s.rc(230,284,300,54,LG,0.9,dash="4 3"); s.t(380,316,"为母：恶笄",9,LG)
    s.t(380,364,"器之不改，即心之不迁",9,BR)
    s.save("lj1413a-jian-ji")

def f1414a():
    s=S(); s.t(380,52,"同在一处，正所以别其余",15,INK); s.t(380,80,"齐衰三月与大功同者绳屦",10,LG)
    s.rc(120,116,180,80,BR,1.0); s.t(210,142,"齐衰三月",9,INK); s.t(210,166,"尊而恩轻",8,LG)
    s.rc(460,116,180,80,LG,0.9); s.t(550,142,"大功九月",9,INK); s.t(550,166,"卑而恩稍重",8,LG)
    s.t(380,142,"衰 各 异",9,BR); s.t(380,166,"恩 相 近",9,OCH)
    s.rc(300,230,160,52,BR,1.1); s.t(380,262,"绳屦：同",9,OCH)
    s.ln(210,196,340,230,LG,0.9); s.ln(550,196,460,230,LG,0.9)
    s.t(380,316,"尊卑是纵的，恩情是横的",9,LG)
    s.t(380,364,"同其一处，正所以别其余",9,BR)
    s.save("lj1414a-sheng-ju")

def f1415a():
    s=S(); s.t(380,52,"何时放下拐杖",15,INK); s.t(380,80,"练：告具去杖，事毕复杖",10,LG)
    st=[("筮日・筮尸・视濯",118,BR),("有司告具：去杖",176,OCH),("事毕：复杖，拜送宾",234,BR),("大祥：吉服筮尸",292,LG)]
    for t,y,c in st:
        s.rc(200,y-14,300,30,c,1.0 if c!=LG else 0.9,dash=None if c!=LG else "4 3"); s.t(350,y+4,t,9,INK if c!=LG else LG)
        s.dot(170,y,3.6,c)
    s.ln(170,118,170,292,LG,1.0)
    s.t(140,116,"杖",9,OCH)
    s.t(380,340,"敬神与敬人，两套身姿",9,LG)
    s.t(380,370,"临事去杖，敬也",9,BR)
    s.save("lj1415a-qu-zhang")

def f1416a():
    s=S(); s.t(380,52,"限制必有一处松开",15,INK); s.t(380,80,"庶子在父之室：不禫、不以杖即位",10,LG)
    s.t(200,112,"父在：厌",9,OCH); s.t(560,112,"父不主：伸",9,OCH)
    s.rc(120,126,160,52,LG,0.9,dash="4 3"); s.t(200,158,"为母不禫",9,LG)
    s.rc(120,190,160,52,LG,0.9,dash="4 3"); s.t(200,222,"不以杖即位",9,LG)
    s.rc(480,126,160,52,BR,1.0); s.t(560,158,"孙以杖即位",9,INK)
    s.rc(480,190,160,52,BR,1.0); s.t(560,222,"为妻以杖即位",9,INK)
    s.t(380,266,"上一代的不作为，下一代的伸张",9,LG)
    s.t(380,320,"压抑与放开，总成对出现",9,BR)
    s.t(380,366,"谁受压，就必有一处让他伸",9,BR)
    s.save("lj1416a-yan-yu-shen")

for fn in [f1412a,f1413a,f1414a,f1415a,f1416a]: fn()
print("story177 ok")
