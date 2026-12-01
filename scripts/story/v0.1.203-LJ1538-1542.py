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

def f1538a():
    s=S(); s.t(380,52,"先断句，再辨志",15,INK); s.t(380,80,"一年看眼，三年看心",10,LG)
    s.rc(110,104,240,104,LG,0.9,"4 3"); s.t(230,130,"一年",12,LG); s.t(230,156,"离经",10,BR); s.t(230,178,"断章绝句",8,LG); s.t(230,198,"辨志：志意所向",8,LG)
    s.rc(410,104,240,104,LG,0.9,"4 3"); s.t(530,130,"三年",12,LG); s.t(530,156,"敬业乐群",10,BR); s.t(530,178,"敬艺业长者",8,LG); s.t(530,198,"乐与善者处",8,LG)
    s.t(380,234,"一落在书上，一落在人上",9,BR)
    s.rc(160,258,440,50,LG,0.9); s.t(380,280,"先能读进去",8,LG); s.t(380,300,"才谈得上与谁同处",8,BR)
    s.t(380,336,"离经：把整块的书断开",9,LG)
    s.t(380,364,"辨志：看他心里往哪儿去",9,LG)
    s.t(380,392,"序不可倒",9,BR)
    s.save("lj1538a-yi-nian")

def f1539a():
    s=S(); s.t(380,52,"七年，只叫小成",15,INK); s.t(380,80,"博习、亲师、论学、取友",10,LG)
    ys=[104,152]
    s.rc(110,104,240,120,LG,0.9,"4 3"); s.t(230,130,"五年",12,LG); s.t(230,156,"博习：不守一门",9,BR); s.t(230,180,"亲师：与师近",9,BR); s.t(230,204,"有根",8,LG)
    s.rc(410,104,240,120,LG,0.9,"4 3"); s.t(530,130,"七年",12,LG); s.t(530,156,"论学：能判是非",9,BR); s.t(530,180,"取友：能择人",9,BR); s.t(530,204,"有识有眼",8,LG)
    s.t(380,254,"七年功夫，界碑上只刻一个「小」",9,BR)
    s.rc(160,278,440,50,LG,0.9); s.t(380,300,"比六年以前稍成",8,LG); s.t(380,320,"比九年之学则小",8,LG)
    s.t(380,356,"标准不因年深而降",9,LG)
    s.t(380,386,"反因年深而更严",9,BR)
    s.save("lj1539a-wu-nian")

def f1540a():
    s=S(); s.t(380,52,"由类而通",15,INK); s.t(380,80,"不是记得多，是能推过去",10,LG)
    s.rc(110,104,180,86,LG,0.9,"4 3"); s.t(200,130,"知类",11,LG); s.t(200,156,"知事义之比",8,BR); s.t(200,180,"由此及彼",8,LG)
    s.rc(290,104,180,86,LG,0.9,"4 3"); s.t(380,130,"通达",11,LG); s.t(380,156,"通而无碍",8,BR); s.t(380,180,"无疑滞",8,LG)
    s.rc(470,104,180,86,LG,0.9,"4 3"); s.t(560,130,"强立",11,LG); s.t(560,156,"临事不惑",8,BR); s.t(560,180,"站得住",8,LG)
    s.t(380,216,"推得出，还要站得住",9,BR)
    s.rc(160,240,440,48,BR,1.1); s.t(380,262,"不反：不违失师道",10,INK); s.t(380,282,"推得再远，也不背其所从来",8,LG)
    s.t(380,318,"小成：学得好",9,LG)
    s.t(380,346,"大成：学得通",9,BR)
    s.t(380,378,"一个在地上走，一个能自己开路",9,LG)
    s.save("lj1540a-zhi-lei")

def f1541a():
    s=S(); s.t(380,52,"一圈一圈往外推",15,INK); s.t(380,80,"己成、近服、远怀",10,LG)
    s.rc(270,96,220,52,BR,1.1); s.t(380,120,"学至大成",11,INK); s.t(380,138,"先有本",8,LG)
    s.rc(190,170,380,52,LG,0.9,"4 3"); s.t(380,194,"化民",10,LG); s.t(380,212,"由己及人",8,BR)
    s.rc(140,236,480,52,LG,0.9,"4 3"); s.t(380,260,"易俗",10,LG); s.t(380,278,"由人及地，风气才改得动",8,BR)
    s.rc(100,302,560,44,LG,0.9,"4 3"); s.t(380,326,"近者说服　·　远者怀之",10,LG)
    s.t(380,364,"怀：来也，安也——不只见来，还要安",9,BR)
    s.t(380,392,"此大学之道：非小学技艺",9,LG)
    s.save("lj1541a-si-xiao")

def f1542a():
    s=S(); s.t(380,52,"一只搬土的蚁",15,INK); s.t(380,80,"时时学，终成大垤",10,LG)
    s.rc(150,110,180,100,LG,0.9,"4 3"); s.t(240,138,"蛾子",11,LG); s.t(240,164,"蚍蜉之子",8,LG); s.t(240,188,"微虫耳",8,BR)
    s.ln(345,160,415,160,LINE,1.0); s.t(380,148,"时术")
    s.rc(430,110,180,100,BR,1.1); s.t(520,138,"大垤",12,INK); s.t(520,164,"蚁冢",8,LG); s.t(520,188,"积小而成",8,LG)
    s.t(380,240,"不是一次大成，是日日衔土",9,BR)
    s.rc(160,264,440,50,LG,0.9); s.t(380,286,"犹如学者时时学问，而成大道",8,LG); s.t(380,306,"道理可以很大，样子要很小",8,BR)
    s.t(380,344,"引旧《记》作结",9,LG)
    s.t(380,374,"大学之道，落在一只蚁身上",9,LG)
    s.save("lj1542a-yi-zi")

f1538a(); f1539a(); f1540a(); f1541a(); f1542a()
print("ok")
