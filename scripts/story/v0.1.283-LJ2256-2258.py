# -*- coding: utf-8 -*-
import os, sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG, LINE
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
class S:
    def __init__(self):
        self.b = ['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>' % (P, BR)]
    def ln(self, x1, y1, x2, y2, c=INK, w=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (x1,y1,x2,y2,c,w,d))
    def rc(self, x, y, w, h, c=INK, sw=1.1, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (x,y,w,h,c,sw,d))
    def p(self, d, c=BR, w=1.2):
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (d,c,w))
    def t(self, x, y, s, size=10, c=LG, anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>' % (x,y,size,c,anchor,FONT,s))
    def arr(self, x1, y1, x2, y2, c=BR, w=1.0):
        self.ln(x1,y1,x2,y2,c,w)
        ang = math.atan2(y2-y1, x2-x1)
        for k in (0.42,-0.42):
            self.ln(x2,y2,x2-9*math.cos(ang-k),y2-9*math.sin(ang-k),c,w)
    def save(self, key):
        open(os.path.join(OUT, key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s, t1, t2):
    s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2256():
    s = S(); head(s, "天子面北", "易抱龟南面，天子卷冕北面")
    s.rc(120,104,150,56,BR,1.2); s.t(195,126,"易（大卜）",8.5,INK); s.t(195,148,"抱龟·南面",8,BR)
    s.rc(490,104,150,56,BR,1.2); s.t(565,126,"天子",8.5,INK); s.t(565,148,"衮冕·北面",8,BR)
    s.arr(275,132,485,132,BR,1.0); s.t(380,120,"进断其志",7.5,BR)
    s.t(380,188,"虽有明知之心，必进龟前令其断决",8, LG)
    s.ln(70,206,690,206,LINE,1.0,"5,4")
    s.t(380,230,"示不敢专，以尊天也",9,BR)
    s.t(380,258,"善则称人，过则称己",8.5,LG)
    s.t(380,284,"教不伐以尊贤",8, LG)
    s.t(380,314,"一个占卜的官面南，天子面北",9,INK)
    s.t(380,344,"天子亲执卑道：不是谦辞，是主动下位",8,LG)
    s.t(380,378,"我最后一次让别人拍板",9,BR)
    s.save("lj2256a-yi-bao-gui")

def a2257():
    s = S(); head(s, "等一个不会来的回答", "如语焉而未之然")
    row = ("齐庄之心","虑事具物","修室治百事")
    for i,a in enumerate(row):
        x = 120 + i*170
        s.rc(x,96,150,44,LG,1.0); s.t(x+75,123,a,7.8,INK)
    s.ln(70,158,690,158,LINE,1.0,"5,4")
    four = ("如惧不及爱","如语而未之然","如将弗见","如将复入")
    for i,a in enumerate(four):
        x = 96 + i*146
        s.rc(x,178,130,44,BR if i==1 else LG,1.0)
        s.t(x+65,205,a,7.2,INK)
    s.t(380,242,"祭日 → 设奠 → 宾出 → 祭后",8,LG)
    s.t(380,272,"悫善不违身　耳目不违心　思虑不违亲",7.8,LG)
    s.t(380,302,"结诸心，形诸色，术省之",8.5,BR)
    s.t(380,332,"礼把「没有回应」也写成规定的容",9,INK)
    s.t(380,364,"我对谁说过一句等不到回答的话",9,BR)
    s.save("lj2257a-ji-rong")

def a2258():
    s = S(); head(s, "礼的终点是一个坐标", "建国之神位，右社稷而左宗庙")
    s.rc(230,110,300,120,LG,1.2)
    s.t(380,96,"庙堂",7.5,LG)
    s.t(300,140,"左：宗庙",9,BR); s.t(300,162,"尚亲亲",7.5,LG)
    s.t(462,140,"右：社稷",9,BR); s.t(462,162,"上尊尊",7.5,LG)
    s.ln(380,120,380,220,LG,0.8,"3,3")
    s.ln(70,254,690,254,LINE,1.0,"5,4")
    s.t(380,278,"周尚左也（注只三字）",8.5,BR)
    s.t(380,302,"质家右宗庙　文家右社稷（何休说）",7.8,LG)
    s.t(380,332,"一个方位，就是一套排序",9.5,INK)
    s.t(380,364,"我的价值排序，落在哪一个方位上",9,BR)
    s.save("lj2258a-shen-wei")
for f in (a2256,a2257,a2258): f()
print("story done")
