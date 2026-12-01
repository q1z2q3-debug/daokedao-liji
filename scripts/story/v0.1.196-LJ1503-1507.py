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











def f1503a():
    s=S(); s.t(380,52,"弟子在宴上",15,INK); s.t(380,80,"走而不趋，坐祭立饮",10,LG)
    s.rc(110,106,140,34,LG,0.9,"4 3"); s.t(180,129,"走",10,LG); s.t(320,129,"快步办事，不做礼步",9,LG)
    s.rc(110,148,140,34,LG,0.9,"4 3"); s.t(180,171,"趋",10,LG); s.t(320,171,"宾介才有徐趋之容",9,LG)
    s.t(380,200,"卑，不得具备礼容",9,BR)
    s.rc(110,222,140,34,BR,1.1); s.t(180,245,"坐祭",10,INK); s.t(320,245,"这一节不省",9,LG)
    s.rc(110,264,140,34,LG,0.9,"4 3"); s.t(180,287,"立饮",10,LG); s.t(320,287,"喝完站着",9,LG)
    s.t(380,320,"礼容可减，礼心不可减",9,BR)
    s.t(380,356,"位不同，敬同在",9,LG)
    s.t(380,390,"卑者亦有礼",9,BR)
    s.save("lj1503a-xiao-zi")

def f1504a():
    s=S(); s.t(380,52,"六个字",15,INK); s.t(380,80,"凡洗必盥",10,LG)
    s.rc(120,108,220,70,LG,0.9,"4 3"); s.t(230,136,"盥：洗手",11,LG); s.t(230,160,"先自絜",9,BR)
    s.rc(440,108,220,70,BR,1.1); s.t(550,136,"洗：洗爵",11,INK); s.t(550,160,"后",9,LG)
    s.ln(340,143,440,143,LINE,1.2)
    s.t(380,208,"序不可倒，倒过来就是假净",9,BR)
    s.rc(160,232,120,50,LG,0.9); s.t(220,254,"盥",10,LG); s.t(220,272,"常",8,LG)
    s.rc(400,232,120,50,LG,0.9); s.t(460,254,"洗",10,LG); s.t(460,272,"因",8,LG)
    s.t(380,318,"人先净，器才净",9,LG)
    s.rc(180,336,400,40,LG,0.9); s.t(380,358,"礼把自洁，摆在洁物之前",8,LG)
    s.t(380,390,"所有对外的干净，从对己开始",9,BR)
    s.save("lj1504a-xi-bi-guan")

def f1505a():
    s=S(); s.t(380,52,"一块肺",15,INK); s.t(380,80,"离而不提心：割而留一线",10,LG)
    s.rc(110,104,220,90,LG,0.9,"4 3"); s.t(220,132,"全断",12,LG); s.t(220,158,"散成片",8,LG); s.t(220,180,"无从取祭",8,BR)
    s.rc(430,104,220,90,BR,1.1); s.t(540,132,"不断",12,INK); s.t(540,158,"提不下来",8,LG); s.t(540,180,"亦无从祭",8,LG)
    s.t(380,216,"故留中央少许",9,LG)
    s.rc(160,240,440,46,LG,0.9); s.t(380,262,"使易绝以祭",9,INK); s.t(380,280,"留那一线，正是为用",8,LG)
    s.t(380,322,"分寸在丝",9,BR)
    s.t(380,356,"不到毫厘，事做不成",9,LG)
    s.t(380,390,"古人的手艺感",9,BR)
    s.save("lj1505a-li-pu")

def f1506a():
    s=S(); s.t(380,52,"加不成盐",15,INK); s.t(380,80,"凡羞有湆者，不以齐",10,LG)
    s.rc(120,106,250,84,LG,0.9,"4 3"); s.t(245,132,"主人",11,LG); s.t(245,158,"调其味",8,LG); s.t(245,180,"味已成",8,BR)
    s.rc(410,106,250,84,LG,0.9,"4 3"); s.t(535,132,"客人",11,LG); s.t(535,158,"不再加盐梅",8,LG); s.t(535,180,"加即嫌淡",8,BR)
    s.t(380,216,"调就是评",9,BR)
    s.rc(160,240,440,48,LG,0.9); s.t(380,262,"大羹不和",9,INK); s.t(380,280,"味到极处反无调",8,LG)
    s.t(380,322,"两说叠起来",9,LG)
    s.t(380,352,"是一个「信」字",9,BR)
    s.t(380,384,"信主人之味",9,LG)
    s.save("lj1506a-bu-yi-qi")

def f1507a():
    s=S(); s.t(380,52,"择菜",15,INK); s.t(380,80,"为君子择葱薤，则绝其本末",10,LG)
    s.rc(110,104,240,70,LG,0.9,"4 3"); s.t(230,130,"本：根",11,LG); s.t(230,154,"根带泥，去",8,BR)
    s.rc(410,104,240,70,LG,0.9,"4 3"); s.t(530,130,"末：梢",11,LG); s.t(530,154,"梢已枯，去",8,BR)
    s.rc(270,190,140,32,LG,0.9); s.t(340,211,"中段",9,LG)
    s.t(380,244,"两头去尽，才把中段递过去",9,BR)
    s.rc(160,268,440,48,LG,0.9); s.t(380,290,"为君子如此，非君子不然",9,INK); s.t(380,308,"敬其人，故尽其细",8,LG)
    s.t(380,348,"体贴落在这类小动作上",9,LG)
    s.t(380,382,"掐头去尾",9,BR)
    s.save("lj1507a-ze-cong")

f1503a(); f1504a(); f1505a(); f1506a(); f1507a()
print("ok")
