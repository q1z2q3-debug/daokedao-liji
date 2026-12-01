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



def f1463a():
    s=S(); s.t(380,52,"开口之前",15,INK); s.t(380,80,"先掂量这件事自己办不办得成",10,LG)
    s.rc(120,104,240,60,LG,0.9,"4 3"); s.t(240,128,"先见君",9,LG); s.t(240,150,"先拍胸",8,LG)
    s.rc(420,104,240,60,BR,1.1); s.t(540,128,"先量事",9,INK); s.t(540,150,"人力　时限　成算",8,LG)
    s.t(380,196,"量者：事意合成否　不问君肯不肯",9,BR)
    s.rc(120,222,240,56,LG,0.9); s.t(240,246,"乞假於人",9,LG); s.t(240,266,"开口之前先量",8,LG)
    s.rc(420,222,240,56,LG,0.9); s.t(540,246,"为人从事",9,LG); s.t(540,266,"受托之前先量",8,LG)
    s.t(380,306,"上无怨：怨从轻许生",9,LG)
    s.t(380,336,"下远罪：罪从妄任生",9,LG)
    s.t(380,378,"不能先许人，再去想",9,BR)
    s.save("lj1463a-liang-hou")

def f1464a():
    s=S(); s.t(380,52,"那三寸",15,INK); s.t(380,80,"探、贴、揭、弄：都在往前多走",10,LG)
    s.ln(380,250,380,110,LINE,1.2); s.t(395,124,"旁人之界",8,LG,anchor='start')
    rows=["窥密：探人之私","旁狎：贴人之身","道旧故：揭人之短","戏色：弄人之面"]
    for i,a in enumerate(rows):
        y=112+i*46
        s.rc(90,y,240,34,LG if i%2 else BR,1.0,None if i%2==0 else "4 3")
        s.t(210,y+22,a,9,INK if i%2==0 else LG)
    s.t(380,300,"越一寸，关系从此难回",9,BR)
    s.t(380,334,"不越，则久",9,BR)
    s.t(380,378,"守边即是自持",9,BR)
    s.save("lj1464a-si-bu-bian")

def f1465a():
    s=S(); s.t(380,52,"同一句，两个方向",15,INK); s.t(380,80,"嘴里往哪边转，就是忠与谤的分界",10,LG)
    s.rc(280,104,200,50,BR,1.1); s.t(380,124,"君有不是",10,INK); s.t(380,144,"怎么办",8,LG)
    s.rc(120,190,220,58,LG,0.9); s.t(230,213,"当面说",10,LG); s.t(230,235,"谏",11,BR)
    s.rc(420,190,220,58,BR,1.0); s.t(530,213,"背后说",10,INK); s.t(530,235,"讪",11,BR)
    s.ln(320,154,230,190,BR,0.9); s.ln(440,154,530,190,LG,0.9)
    s.rc(120,266,240,50,LG,0.9,"4 3"); s.t(240,288,"怠：替他张起来",9,LG); s.t(240,306,"不坐看其堕",8,LG)
    s.rc(420,266,240,50,LG,0.9,"4 3"); s.t(540,288,"废：荡涤更立",9,LG); s.t(540,306,"不止补，须重立",8,LG)
    s.t(380,346,"谓之社稷之役",9,BR)
    s.t(380,384,"忠可以到更政，不可以到谤君",9,BR)
    s.save("lj1465a-liu-ju")

def f1466a():
    s=S(); s.t(380,52,"太快与太满",15,INK); s.t(380,80,"五毋：两戒速，三戒越",10,LG)
    rows=[("毋拔来　毋报往","来去须有渐　急则失序","速"),
          ("毋渎神","数近则慢　敬而远之","越"),
          ("毋循枉","旧错不可顺下来自伸　改须断","越"),
          ("毋测未至","不预度未来　料早伤知","越")]
    for i,(a,b,c) in enumerate(rows):
        y=104+i*62
        s.rc(80,y,600,50,LG if i else BR,1.0,None if i==0 else "4 3")
        s.t(380,y+24,a,10,INK if i==0 else LG)
        s.t(380,y+44,b,8,LG)
    s.t(380,368,"过犹不及，过即失礼",9,BR)
    s.save("lj1466a-wu-wu")

def f1467a():
    s=S(); s.t(380,52,"根与余",15,INK); s.t(380,80,"依者是根，游者是余力",10,LG)
    s.rc(160,104,200,72,BR,1.2); s.t(260,130,"士",13,INK); s.t(260,156,"依於德",10,LG)
    s.rc(440,104,200,72,BR,1.2); s.t(540,130,"工",13,INK); s.t(540,156,"依於法",10,LG)
    s.rc(160,190,200,58,LG,0.9,"4 3"); s.t(260,214,"游於艺",9,LG); s.t(260,236,"礼乐射御书数",8,LG)
    s.rc(440,190,200,58,LG,0.9,"4 3"); s.t(540,214,"游於说",9,LG); s.t(540,236,"知其所以然",8,LG)
    s.t(380,272,"余可博，不可代本",9,BR)
    s.rc(140,296,520,44,LG,0.9); s.t(380,324,"毋訾衣服成器（戒羡物）　毋身质言语（戒妄断）",9,LG)
    s.t(380,370,"先有根，才有游",9,BR)
    s.save("lj1467a-yi-you")

f1463a(); f1464a(); f1465a(); f1466a(); f1467a()
print("ok")
