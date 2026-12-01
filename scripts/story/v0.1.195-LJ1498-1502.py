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










def f1498a():
    s=S(); s.t(380,52,"两只手",15,INK); s.t(380,80,"右手调，左手托：由便",10,LG)
    s.rc(110,108,220,100,BR,1.1); s.t(220,136,"右手",12,INK); s.t(220,164,"执齐：盐梅",8,LG); s.t(220,190,"巧",9,BR)
    s.rc(420,108,220,100,LG,0.9,"4 3"); s.t(530,136,"左手",12,LG); s.t(530,164,"居食：托羹食",8,LG); s.t(530,190,"稳",9,LG)
    s.t(380,236,"把稳的给左，把巧的给右",9,BR)
    s.rc(160,260,440,48,LG,0.9); s.t(380,282,"执之以右，居之以左",9,INK); s.t(380,300,"注两字：由便",8,LG)
    s.t(380,346,"礼要的不是服从",9,LG)
    s.t(380,380,"是得手",9,BR)
    s.save("lj1498a-qi-he")

def f1499a():
    s=S(); s.t(380,52,"站哪边",15,INK); s.t(380,80,"赞币自左，诏辞自右",10,LG)
    s.rc(140,108,180,78,LG,0.9,"4 3"); s.t(230,136,"币：物",11,LG); s.t(230,162,"由左",10,LG)
    s.rc(440,108,180,78,BR,1.1); s.t(530,136,"辞：话",11,INK); s.t(530,162,"由右",10,LG)
    s.t(380,214,"立者尊右",9,BR)
    s.rc(160,238,440,48,LG,0.9); s.t(380,260,"物在人手，辞在人口",8,LG); s.t(380,278,"君辞贵重，故就尊位",8,LG)
    s.t(380,322,"一实一虚，各走一边",9,LG)
    s.t(380,358,"走位，就是排轻重",9,BR)
    s.t(380,390,"物走左，辞走右",9,LG)
    s.save("lj1499a-zan-bi")

def f1500a():
    s=S(); s.t(380,52,"一辆车上的礼",15,INK); s.t(380,80,"酌尸之仆，如君之仆",10,LG)
    s.rc(120,104,200,60,LG,0.9,"4 3"); s.t(220,130,"尸之仆",10,LG); s.t(220,152,"为尸御车",8,LG)
    s.rc(440,104,200,60,BR,1.1); s.t(540,130,"君之仆",10,INK); s.t(540,152,"礼数同",8,LG)
    s.ln(320,134,440,134,LINE,1.0); s.t(380,126,"如",9,BR)
    s.rc(80,186,270,56,LG,0.9); s.t(215,208,"左执辔",10,LG); s.t(215,230,"手不空",8,LG)
    s.rc(430,186,270,56,LG,0.9); s.t(565,208,"右受爵",10,LG); s.t(565,230,"礼不废",8,LG)
    s.t(380,266,"祭轨范，乃饮：先敬后享",9,BR)
    s.rc(160,290,440,42,LG,0.9); s.t(380,312,"为其神助己，不使倾危",8,LG)
    s.t(380,356,"当其为尸则尊",9,LG)
    s.t(380,390,"人随所事而移",9,BR)
    s.save("lj1500a-zhuo-pu")

def f1501a():
    s=S(); s.t(380,52,"一个「内」字",15,INK); s.t(380,80,"凡羞有俎者，则於俎内祭",10,LG)
    s.rc(110,114,240,100,LG,0.9,"4 3"); s.t(230,150,"俎",14,LG); s.t(230,180,"祭在其中",9,LG)
    s.rc(410,114,240,100,LG,0.9,"4 3"); s.t(530,150,"俎",14,LG); s.t(530,180,"不越而祭",9,LG)
    s.rc(350,150,60,28,LG,0.9); s.t(380,170,"间",8,BR)
    s.t(380,246,"俎横於人前，间不可祭",9,BR)
    s.rc(160,270,440,46,LG,0.9); s.t(380,292,"器在哪里，礼就在哪里",8,LG); s.t(380,310,"离器，礼就散成动作",8,LG)
    s.t(380,352,"有器即有界",9,LG)
    s.t(380,386,"礼先立界",9,BR)
    s.save("lj1501a-zu-nei")

def f1502a():
    s=S(); s.t(380,52,"六个字",15,INK); s.t(380,80,"君子不食圂腴",10,BR)
    s.rc(120,106,220,96,LG,0.9,"4 3"); s.t(230,134,"圂",13,LG); s.t(230,162,"豢养之所",8,LG); s.t(230,186,"圈中之物",8,LG)
    s.rc(420,106,220,96,BR,1.1); s.t(530,134,"腴",13,INK); s.t(530,162,"腹下最肥",8,LG); s.t(530,186,"最肥反不食",8,LG)
    s.t(380,224,"注四字：有似人秽",9,BR)
    s.t(380,258,"不是讲卫生，是讲分寸",9,LG)
    s.rc(160,282,440,48,LG,0.9); s.t(380,304,"有所不食，才有所为",9,INK); s.t(380,322,"君子立於肯舍",8,LG)
    s.t(380,366,"口味之上有分寸",9,LG)
    s.t(380,394,"取中有舍",9,BR)
    s.save("lj1502a-bu-shi")

f1498a(); f1499a(); f1500a(); f1501a(); f1502a()
print("ok")
