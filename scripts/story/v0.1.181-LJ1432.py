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
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")

def f1432a():
    s=S(); s.t(380,52,"名分之外，还要看承当",15,INK); s.t(380,80,"適妇不为舅后，则姑为之小功",10,LG)
    s.rc(100,110,220,58,BR,1.0); s.t(210,136,"名：適妇",9,OCH); s.t(210,158,"本当大功",8,LG)
    s.rc(440,110,220,58,LG,0.9,"4 3"); s.t(550,136,"实：不传重",9,LG); s.t(550,158,"夫废疾・无子",8,LG)
    s.t(380,196,"服降一等，与庶妇同",9,BR)
    s.rc(150,220,460,46,LG,0.9); s.t(380,248,"重之所在，即服之所在",9,INK)
    s.t(380,294,"名可以给你一个位置",9,LG)
    s.t(380,328,"重才给你一副服",9,BR)
    s.t(380,372,"《丧服小记》至此篇毕",9,BR)
    s.save("lj1432a-bu-wei-hou")

f1432a()
print("ok")
