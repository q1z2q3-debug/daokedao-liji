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






def f1478a():
    s=S(); s.t(380,52,"两辆副车",15,INK); s.t(380,80,"同是副车，一个俯身，一个挺身",10,LG)
    s.rc(110,110,230,110,BR,1.1); s.t(225,140,"贰　车",14,INK); s.t(225,168,"朝祀之副",9,LG); s.t(225,198,"式：凭轼俯身",9,BR)
    s.rc(420,110,230,110,LG,0.9,"4 3"); s.t(535,140,"佐　车",14,LG); s.t(535,168,"戎猎之副",9,LG); s.t(535,198,"否：挺身不俯",9,LG)
    s.t(380,252,"朝祀尚敬　戎猎尚武",9,LG)
    s.rc(160,280,440,48,LG,0.9,"4 3"); s.t(380,302,"戎副曰倅，田副曰佐",8,LG); s.t(380,318,"七乘、五乘、三乘，数随爵",8,LG)
    s.t(380,362,"仪从於事，不从於车",9,BR)
    s.t(380,392,"名随事细",9,BR)
    s.save("lj1478a-er-che")

def f1479a():
    s=S(); s.t(380,52,"不打听",15,INK); s.t(380,80,"不问年岁，不问价钱",10,LG)
    s.rc(250,100,260,44,BR,1.1); s.t(380,128,"君　子",11,INK)
    s.rc(120,180,240,50,LG,0.9); s.t(240,204,"乘马不齿",9,LG); s.t(240,224,"不问马几岁",8,LG)
    s.rc(420,180,240,50,LG,0.9); s.t(540,204,"服车不齿",9,LG); s.t(540,224,"不问车新旧",8,LG)
    s.rc(160,254,440,50,LG,0.9,"4 3"); s.t(380,278,"衣、剑、马：观而弗贾",9,LG); s.t(380,298,"看了不估价",8,LG)
    s.t(380,336,"一估价，敬就散了",9,BR)
    s.t(380,370,"敬会扩散到他身边之物",9,LG)
    s.t(380,396,"不把人放进秤上",9,BR)
    s.save("lj1479a-bu-chi")

def f1480a():
    s=S(); s.t(380,52,"三样礼",15,INK); s.t(380,80,"酒、脯、犬：陈重的，拿轻的",10,LG)
    s.rc(90,104,180,70,LG,0.9,"4 3"); s.t(180,130,"四壶酒",11,LG); s.t(180,154,"陈於门外",8,LG)
    s.rc(290,104,180,70,BR,1.1); s.t(380,130,"束脩",11,INK); s.t(380,154,"执之在手",8,LG)
    s.rc(490,104,180,70,LG,0.9,"4 3"); s.t(580,130,"一犬",11,LG); s.t(580,154,"牵以致命",8,LG)
    s.t(380,206,"辞：有酒、有脯、有犬",9,BR)
    s.rc(160,232,440,50,LG,0.9); s.t(380,254,"鼎肉则执肉致辞",8,LG); s.t(380,272,"禽多，执一双，委其余於门外",8,LG)
    s.t(380,314,"赐以与卑，献以奉尊",9,LG)
    s.t(380,350,"手执其一，口报其三",9,BR)
    s.t(380,382,"多，不靠捧在怀里显示",9,LG)
    s.save("lj1480a-xiu-yi")

def f1481a():
    s=S(); s.t(380,52,"三根绳",15,INK); s.t(380,80,"犬緤、牛纼、马靮：送牲要牵它的系",10,LG)
    s.rc(150,104,150,54,BR,1.1); s.t(225,128,"犬　緤",11,INK); s.t(225,148,"守犬田犬",8,LG)
    s.rc(330,104,150,54,LG,0.9,"4 3"); s.t(405,128,"牛　纼",11,LG)
    s.rc(510,104,150,54,LG,0.9,"4 3"); s.t(585,128,"马　靮",11,LG)
    s.ln(225,158,225,186,LINE,1.0); s.ln(405,158,405,186,LINE,1.0); s.ln(585,158,585,186,LINE,1.0)
    s.rc(150,186,510,46,LG,0.9,"4 3"); s.t(405,214,"授之摈者：既受，乃问犬名",9,LG)
    s.t(380,258,"问名不是查验，是抬举",9,BR)
    s.rc(140,284,240,50,LG,0.9); s.t(260,306,"众物：右之",9,LG); s.t(260,324,"敬不妨便",8,LG)
    s.rc(420,284,240,50,BR,1.0); s.t(540,306,"臣：左之",9,INK); s.t(540,324,"异於众物",8,LG)
    s.t(380,370,"人不是牲口，所以换一只手",9,BR)
    s.save("lj1481a-zhi-sheng")

def f1482a():
    s=S(); s.t(380,52,"递东西的手",15,INK); s.t(380,80,"车、甲、器、弓、剑：各有可执之处",10,LG)
    rows=[("车","说绥","车太大，执绥"),
          ("甲","有前执甲，无前奉胄","取最显者示人"),
          ("器","执盖","有表里，执其外"),
          ("弓","屈韣执拊","一手握把，一手持梢"),
          ("剑","启椟加襓","气在装不在刃")]
    for i,(a,b,c) in enumerate(rows):
        y=106+i*46
        s.rc(90,y,90,34,BR if i==4 else LG,1.0 if i==4 else 0.9,None if i==4 else "4 3"); s.t(135,y+22,a,8,INK if i==4 else LG)
        s.rc(196,y,170,34,LG,0.9); s.t(281,y+22,b,8,LG)
        s.t(390,y+22,c,8,LG,anchor='start')
    s.t(380,352,"递刀递剪，握哪一头，此节早已说定",9,BR)
    s.t(380,384,"凡物皆有可执之处",9,LG)
    s.save("lj1482a-wu-zhi")

f1478a(); f1479a(); f1480a(); f1481a(); f1482a()
print("ok")
