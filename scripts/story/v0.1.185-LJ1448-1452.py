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

def f1448a():
    s=S(); s.t(380,52,"胜后先退",15,INK); s.t(380,80,"柴天、祈社、奠祖，然后追王",10,LG)
    pts=[(150,"牧野","战罢"),(320,"柴於上帝","告天"),(490,"祈於社","告地"),(650,"奠於牧室","告行主")]
    for x,a,b in pts:
        s.rc(x-60,120,120,46,BR,1.0); s.t(x,146,a,9,INK); s.t(x,160,b,8,LG)
    for i in range(3):
        s.ln(pts[i][0]+60,143,pts[i+1][0]-60,143,LINE,0.9)
    s.t(380,212,"既事而退，不在战场受贺",9,LG)
    s.rc(200,246,360,46,LG,0.9,"4 3"); s.t(380,274,"追王：大王亶父・王季历・文王昌",9,LG)
    s.t(380,316,"文王生为诸侯，没乃追王",9,LG)
    s.t(380,376,"不以卑临尊",9,BR)
    s.save("lj1448a-mu-ye")

def f1449a():
    s=S(); s.t(380,52,"话头交给谁",15,INK); s.t(380,80,"不得阶主",10,LG)
    s.rc(480,120,190,110,BR,1.1); s.t(575,148,"主人之门",9,BR)
    s.rc(380,150,70,60,LG,0.9,"4 3"); s.t(415,178,"将命",8,LG); s.t(415,196,"者",8,LG)
    s.rc(180,150,130,52,LG,0.9,"4 3"); s.t(245,176,"客：愿闻名",9,LG)
    s.ln(310,176,380,176,BR,0.9)
    s.t(345,166,"辞",8,BR)
    
    s.t(380,268,"客不敢越传话人直上主人",9,LG)
    s.t(380,308,"敌者乃可言愿见",9,LG)
    s.t(380,350,"言辞的谦，是给主人留退路",9,BR)
    s.t(380,380,"不得阶主",9,BR)
    s.save("lj1449a-men-qian")

def f1450a():
    s=S(); s.t(380,52,"去丧家，说什么",15,INK); s.t(380,80,"吉事言见，凶事言事",10,LG)
    s.rc(280,100,220,44,BR,1.1); s.t(390,128,"丧家之门",9,BR)
    s.rc(90,180,180,50,LG,0.9,"4 3"); s.t(180,204,"成人：比",9,LG); s.t(180,222,"比方年力",8,LG)
    s.rc(290,180,180,50,LG,0.9,"4 3"); s.t(380,204,"童子：听事",9,LG); s.t(380,222,"不敢当相见",8,LG)
    s.rc(490,180,180,50,BR,1.0); s.t(580,204,"公卿之丧",9,INK); s.t(580,222,"听役於司徒",8,LG)
    s.ln(180,180,300,152,LG,0.9); s.ln(380,180,390,152,LG,0.9); s.ln(580,180,470,152,BR,0.9)
    s.t(380,266,"愈尊其丧，愈卑其辞",9,LG)
    s.t(380,304,"辞不言见而言事，事不言比而言役",9,LG)
    s.t(380,376,"凶事以力不以口",9,BR)
    s.save("lj1450a-wang-sang")

def f1451a():
    s=S(); s.t(380,52,"送物，话落在谁身上",15,INK); s.t(380,80,"物给人，辞给管物的人",10,LG)
    s.rc(300,104,160,44,BR,1.1); s.t(380,132,"金玉货贝／衣",9,INK)
    for x,a,b in [(140,"有司","马资"),(380,"从者","赠"),(620,"贾人","废衣")]:
        s.rc(x-90,206,180,56,LG,0.9,"4 3"); s.t(x,228,a,10,LG); s.t(x,248,b,8,LG)
        s.ln(380,150,x,206,LINE,0.9)
    s.t(380,300,"亲者兄弟，不以襚进",9,BR)
    s.t(380,336,"直陈而已，不烦将命",9,LG)
    s.t(380,376,"赠物不赠人",9,BR)
    s.save("lj1451a-song-wu")

def f1452a():
    s=S(); s.t(380,52,"门里门外",15,INK); s.t(380,80,"主於死者入，主於生人止",10,LG)
    s.rc(110,118,220,58,BR,1.1); s.t(220,146,"赗马",10,INK); s.t(220,166,"入庙门",8,LG)
    s.ln(90,196,670,196,BR,1.4); s.t(650,188,"庙门",8,BR)
    s.rc(430,118,220,58,LG,0.9,"4 3"); s.t(540,146,"赙马与币",10,LG); s.t(540,166,"不入",8,LG)
    s.t(380,232,"主人不亲受：摈者举之",9,BR)
    s.rc(160,262,440,56,LG,0.9,"4 3"); s.t(240,284,"赙者致命",9,LG); s.t(240,302,"坐而委之於地",8,LG)
    s.t(500,284,"摈者举之",9,LG); s.t(500,302,"主人无亲受",8,LG)
    s.t(380,348,"尊者短小，则跪而授受",9,LG)
    s.t(380,378,"哀者不亲受",9,BR)
    s.save("lj1452a-miao-men")

f1448a(); f1449a(); f1450a(); f1451a(); f1452a()
print("ok")
