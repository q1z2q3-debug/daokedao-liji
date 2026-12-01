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


def f1458a():
    s=S(); s.t(380,52,"陪坐一晚",15,INK); s.t(380,80,"不叫你，你就不动",10,LG)
    s.rc(140,104,480,140,LG,0.9,"4 3"); s.t(160,126,"尊者之席",8,LG)
    s.rc(300,150,160,64,BR,1.1); s.t(380,182,"静　坐",12,INK); s.t(380,204,"手不弄，地不画，扇不摇",8,LG)
    s.rc(120,262,240,58,LG,0.9); s.t(240,286,"热",9,LG); s.t(240,308,"扇在手而不动",8,LG)
    s.rc(420,262,240,58,BR,1.0); s.t(540,286,"尊者卧",9,INK); s.t(540,308,"跪而将命，不立",8,LG)
    s.t(380,348,"四不皆因一句：弗使",9,BR)
    s.t(380,382,"敬是收住身子",9,BR)
    s.save("lj1458a-pei-zuo")

def f1459a():
    s=S(); s.t(380,52,"赢了不许占",15,INK); s.t(380,80,"约矢、拥矢、洗而请",10,LG)
    s.rc(80,104,180,120,BR,1.0); s.t(170,126,"侍射",9,OCH)
    for i in range(4):
        s.ln(105+i*30,150,105+i*30,196,INK,0.9); s.t(105+i*30,214,"一",8,LG)
    s.t(170,240,"四矢并取：约矢",8,LG)
    s.rc(300,104,180,120,LG,0.9,"4 3"); s.t(390,126,"侍投",9,LG)
    s.rc(330,148,60,70,LG,0.9); s.t(360,192,"壶",10,LG)
    s.t(390,240,"抱矢不置地：拥矢",8,LG)
    s.rc(500,104,180,120,BR,1.0); s.t(590,126,"己胜",9,INK); s.t(590,160,"洗爵",10,INK)
    s.t(590,186,"而请",10,INK); s.t(590,240,"不敢直饮之",8,LG)
    s.rc(120,252,520,52,LG,0.9); s.t(380,274,"不角：不以罚爵加人",9,LG); s.t(380,294,"不擢马：不彻尊者之马足己胜",8,LG)
    s.t(380,334,"可以赢，不可以占",9,BR)
    s.t(380,378,"赢也要按礼走一遍",9,BR)
    s.save("lj1459a-she-tou")

def f1460a():
    s=S(); s.t(380,52,"御者的一身",15,INK); s.t(380,80,"剑往哪带，绥从哪绕，车走几步",10,LG)
    s.rc(150,100,460,180,LG,0.9); s.t(380,120,"车",9,LG)
    s.rc(180,140,120,110,BR,1.1); s.t(240,180,"君",11,INK); s.t(240,204,"在左",8,LG)
    s.rc(320,140,150,110,LG,0.9,"4 3"); s.t(395,180,"御者",11,LG); s.t(395,204,"居中",8,LG)
    s.t(395,226,"剑右带",8,BR)
    s.ln(470,150,600,150,LINE,1.0); s.t(535,142,"良绥",8,LG)
    s.t(380,304,"守空车则坐，示车不行",9,LG)
    s.t(380,334,"升执散绥，执辔行五步而立待君",9,LG)
    s.t(380,372,"位在哪，剑就带在哪",9,BR)
    s.save("lj1460a-yu-che")

def f1461a():
    s=S(); s.t(380,52,"告辞的三个字",15,INK); s.t(380,80,"同一回去，三处三名",10,LG)
    s.rc(180,100,400,44,BR,1.1); s.t(380,128,"请见：可　　请退：不可",9,INK)
    rows=[("朝廷","退","近君为进，远君为退"),
          ("燕游","归","礼亵，主於家"),
          ("师役","罢","罢劳：疲而休")]
    for i,(a,b,c) in enumerate(rows):
        y=176+i*58
        s.rc(120,y,140,44,LG,0.9,"4 3"); s.t(190,y+28,a,10,LG)
        s.rc(300,y,100,44,BR,1.0); s.t(350,y+28,b,13,INK)
        s.t(420,y+28,c,9,LG,anchor='start')
    s.t(380,352,"去止不敢自由",9,BR)
    s.t(380,386,"位定辞，辞定位",9,BR)
    s.save("lj1461a-qing-jian")

def f1462a():
    s=S(); s.t(380,52,"他困了",15,INK); s.t(380,80,"五样倦色，一样一样看",10,LG)
    rows=["欠伸","运笏","泽剑首","还屦","问日之蚤莫"]
    for i,a in enumerate(rows):
        x=70+i*128
        c=BR if i==4 else LG
        s.rc(x,112,110,56,c,1.0 if c==BR else 0.9,None if c==BR else "4 3")
        s.t(x+55,146,a,9,INK if c==BR else LG)
    s.rc(160,196,440,54,LG,0.9); s.t(380,220,"坐久体倦，欲起欲卧",9,LG); s.t(380,240,"此侍者请退之时",9,BR)
    s.t(380,286,"常礼不许请退　变礼许之",9,BR)
    s.t(380,322,"礼只要求看出来",9,LG)
    s.t(380,356,"不必等主人开口赶",9,LG)
    s.t(380,384,"见倦色即当辞",9,BR)
    s.save("lj1462a-wu-zhuang")

f1458a(); f1459a(); f1460a(); f1461a(); f1462a()
print("ok")
