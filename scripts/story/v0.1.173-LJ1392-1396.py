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

def f1392a():
    s=S(); s.t(380,52,"恩轻而服不轻",15,INK); s.t(380,80,"妾为君之长子，与女君同",10,LG)
    s.t(220,120,"女君（嫡妻）",9,OCH); s.t(560,120,"妾（侧室）",9,OCH)
    s.rc(140,140,160,70,BR,1.2); s.t(220,170,"为长子三年",9,INK); s.t(220,194,"恩厚",8,LG)
    s.rc(480,140,160,70,LG,0.9); s.t(560,170,"为君之长子三年",9,INK); s.t(560,194,"恩轻",8,LG)
    s.ln(300,175,480,175,BR,0.9,dash="4 3"); s.t(390,166,"同",9,BR)
    s.t(380,250,"位不同而服同",9,BR)
    s.t(380,352,"服之轻重，看所服者承什么",9,BR)
    s.save("lj1392a-yu-nv-jun")

def f1393a():
    s=S(); s.t(380,52,"先动哪一根带子",15,INK); s.t(380,80,"除先重，易先轻",10,LG)
    s.t(180,112,"男",10,OCH); s.t(560,112,"女",10,OCH)
    for i,(x,y) in enumerate([(180,140),(180,230)]): pass
    s.rc(140,130,80,54,LG,0.9); s.t(180,154,"首绖",9,INK); s.t(180,174,"重",8,OCH)
    s.rc(140,196,80,54,LG,0.9,dash="4 3"); s.t(180,220,"要绖",9,LG); s.t(180,240,"轻",8,LG)
    s.rc(520,130,80,54,LG,0.9,dash="4 3"); s.t(560,154,"首绖",9,LG); s.t(560,174,"轻",8,LG)
    s.rc(520,196,80,54,LG,0.9); s.t(560,220,"要绖",9,INK); s.t(560,240,"重",8,OCH)
    s.t(380,160,"除：先除重",9,BR); s.t(380,220,"易：先易轻",9,BR)
    s.t(380,300,"重者只除不改，轻者先换",9,LG)
    s.t(380,352,"除从重下手，易从轻下手",9,BR)
    s.save("lj1393a-xian-zhong")

def f1394a():
    s=S(); s.t(380,52,"门内与庐次",15,INK); s.t(380,80,"无事不辟庙门，哭皆於其次",10,LG)
    s.rc(150,110,200,140,LG,1.0); s.t(250,134,"殡宫",10,INK)
    s.ln(150,200,350,200,LG,0.8,dash="3 3")
    s.t(250,180,"门内：朝夕哭即位",9,BR); s.t(250,224,"门常闭",9,LG)
    s.rc(430,110,190,140,LG,1.0,dash="4 3"); s.t(525,134,"倚庐（次）",10,LG)
    s.t(525,190,"昼夜无时之哭",9,BR); s.t(525,214,"皆在此处",9,LG)
    s.ln(350,170,430,170,BR,0.9,dash="4 3"); s.t(390,160,"分",8,LG)
    s.t(380,300,"有节之哭入内，无节之哭守外",9,LG)
    s.t(380,352,"礼不禁止人哭，只给哭指定位置",9,BR)
    s.save("lj1394a-bu-pi")

def f1395a():
    s=S(); s.t(380,52,"称呼标记时代",15,INK); s.t(380,80,"复与书铭，其辞一也",10,LG)
    s.t(200,116,"殷：质",10,OCH); s.t(560,116,"周：文",10,OCH)
    s.rc(120,132,170,72,BR,1.0); s.t(205,158,"男子称名",9,INK); s.t(205,180,"臣得名君",8,LG)
    s.rc(470,132,180,72,LG,0.9); s.t(560,158,"皋天子复",9,INK); s.t(560,180,"臣不名君",8,LG)
    s.rc(120,222,170,60,LG,0.9,dash="4 3"); s.t(205,248,"妇人书姓与伯仲",9,LG); s.t(205,268,"不知姓则书氏",8,LG)
    s.t(380,160,"同 一 事",9,BR); s.t(380,214,"两 种 辞",9,BR)
    s.t(380,352,"天子达於士，其辞一也",9,BR)
    s.save("lj1395a-ci-yi")

def f1396a():
    s=S(); s.t(380,52,"上下两层如何对接",15,INK); s.t(380,80,"斩衰之葛＝齐衰之麻，齐衰之葛＝大功之麻",10,LG)
    rows=[(116,"斩衰初丧","苴绖九寸",9,BR), (156,"斩衰既虞","葛绖七寸五分寸之一",8,INK),
          (200,"齐衰初丧","麻绖同之",9,OCH), (240,"齐衰既虞","葛同大功之麻",8,INK),
          (284,"大功初丧","麻绖五寸二十五分寸之十九",8,OCH)]
    for y,a,b,sz,c in rows:
        s.rc(120,y-14,170,28,LG,0.8); s.t(205,y+4,a,9,INK)
        s.t(320,y+4,b,sz,c,"start")
    s.ln(300,156,300,200,OCH,1.2); s.t(340,182,"等",8,OCH)
    s.ln(300,240,300,284,OCH,1.2); s.t(340,266,"等",8,OCH)
    s.t(560,180,"变服降一等",9,OCH); s.t(560,204,"恰等下一等之初",8,LG)
    s.t(560,240,"尺寸可算",9,OCH); s.t(560,264,"故可兼服",8,LG)
    s.t(380,352,"重丧未毕又遇轻丧，两套服同时穿在身上",9,BR)
    s.save("lj1396a-ge-ma-tong")

for fn in [f1392a,f1393a,f1394a,f1395a,f1396a]: fn()
print("story173 ok")
