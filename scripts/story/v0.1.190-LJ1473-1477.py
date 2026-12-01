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





def f1473a():
    s=S(); s.t(380,52,"六字一节",15,INK); s.t(380,80,"取俎、进俎，站着做",10,LG)
    s.rc(230,110,120,40,BR,1.1); s.t(290,136,"俎",13,INK)
    s.t(290,178,"有足，故高",9,LG); s.ln(290,190,290,230,LINE,1.0)
    s.rc(150,238,280,44,LG,0.9,"4 3"); s.t(290,264,"坐取不便，亦不稳",9,LG)
    s.t(290,318,"不是不敬，是不能",9,BR)
    s.rc(470,110,220,110,LG,0.9); s.t(580,136,"身改一姿",10,LG); s.t(580,164,"跪　→　立",11,BR)
    s.t(580,192,"器高一寸，身起一尺",8,LG)
    s.t(380,362,"仪节常由器形推出",9,BR)
    s.t(380,390,"手上有物，身须起",9,BR)
    s.save("lj1473a-qu-zu")

def f1474a():
    s=S(); s.t(380,52,"空的时候",15,INK); s.t(380,80,"没有人看见，才见真章",10,LG)
    s.rc(120,104,240,80,LG,0.9,"4 3"); s.t(240,130,"执空器",11,LG); s.t(240,158,"像端着满的",9,LG)
    s.rc(420,104,240,80,LG,0.9,"4 3"); s.t(540,130,"入空室",11,LG); s.t(540,158,"像有人在",9,LG)
    s.t(380,206,"两个「如」：心里自己设一个人",9,BR)
    s.rc(160,232,440,52,LG,0.9); s.t(380,256,"注只二字：重　慎",12,INK); s.t(380,276,"厚重而谨慎",8,LG)
    s.t(380,322,"礼若只在人前成立，就是表演",9,LG)
    s.t(380,362,"无人处的姿势，才算自己的礼",9,BR)
    s.save("lj1474a-er-ru")

def f1475a():
    s=S(); s.t(380,52,"脱不脱鞋",15,INK); s.t(380,80,"祭主敬，燕主欢：两片地，两种松",10,LG)
    s.rc(110,104,240,130,BR,1.1); s.t(230,130,"祭",15,INK); s.t(230,156,"室中　无跣",9,LG); s.t(230,180,"堂上　无跣",9,LG)
    s.t(230,210,"敬时身不松",8,BR)
    s.rc(410,104,240,130,LG,0.9,"4 3"); s.t(530,130,"燕",15,LG); s.t(530,156,"降堂说屦",9,LG); s.t(530,180,"乃升堂而坐",9,LG)
    s.t(530,210,"欢时按序松",8,LG)
    s.t(380,262,"祭所尊在室　燕所尊在堂",9,LG)
    s.t(380,300,"敬的地方不许松",9,BR)
    s.t(380,340,"欢的地方可以松",9,LG)
    s.t(380,378,"别在敬的地方松",9,BR)
    s.save("lj1475a-bu-xian")

def f1476a():
    s=S(); s.t(380,52,"新谷下来了",15,INK); s.t(380,80,"先荐寝庙，然后入口",10,LG)
    s.rc(140,104,180,66,BR,1.1); s.t(230,132,"新　物",12,INK); s.t(230,154,"应时而来",8,LG)
    s.ln(320,137,380,137,BR,1.2)
    s.rc(380,104,240,66,LG,0.9); s.t(500,132,"寝　庙",12,LG); s.t(500,154,"先荐",8,LG)
    s.t(380,200,"「尝」者，荐新之名",9,LG)
    s.t(380,232,"「未尝」则口不动",9,BR)
    s.t(380,272,"不是不许，是不忍",10,BR)
    s.rc(160,298,440,48,LG,0.9,"4 3"); s.t(380,320,"一岁一茬新物",8,LG); s.t(380,338,"反复提醒你谁在先",8,LG)
    s.t(380,378,"第一口给谁，见心里的座次",9,BR)
    s.save("lj1476a-chang-xin")

def f1477a():
    s=S(); s.t(380,52,"御者的三个动作",15,INK); s.t(380,80,"手不离绥，身常在君之后",10,LG)
    s.rc(250,100,260,44,BR,1.1); s.t(380,128,"君　子",11,INK)
    s.rc(150,176,200,50,LG,0.9); s.t(250,200,"授绥",10,LG); s.t(250,218,"升、下皆递",8,LG)
    s.rc(390,176,200,50,LG,0.9); s.t(490,200,"式",10,LG); s.t(490,218,"先至凭轼以待",8,LG)
    s.rc(270,252,220,50,LG,0.9,"4 3"); s.t(380,276,"还立",10,LG); s.t(380,294,"君去乃安",8,LG)
    s.t(380,330,"仆先升，仆后下",9,BR)
    s.t(380,366,"全节无一「忠」字，只写站在哪里",9,LG)
    s.t(380,392,"把自己的舒服放在最后",9,BR)
    s.save("lj1477a-shou-sui")

f1473a(); f1474a(); f1475a(); f1476a(); f1477a()
print("ok")
