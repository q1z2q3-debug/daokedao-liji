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









def f1493a():
    s=S(); s.t(380,52,"三只爵",15,INK); s.t(380,80,"介、酢、僎：都是要喝的酒",10,LG)
    rows=[("介爵","宾之副"),("酢爵","客答主人"),("僎爵","观礼副主")]
    for i,(a,b) in enumerate(rows):
        y=106+i*44
        s.rc(120,y,150,32,LG,0.9,"4 3"); s.t(195,y+21,a,9,LG); s.t(300,y+21,b,8,LG)
    s.rc(470,100,150,132,BR,1.1); s.t(545,158,"皆居右",11,INK); s.t(545,186,"饮　位",9,LG)
    s.t(380,254,"此三人既不被优",9,BR)
    s.rc(160,278,440,46,LG,0.9); s.t(380,300,"优只给客，礼有等差",8,LG); s.t(380,318,"不因人而异，只以一位分",8,LG)
    s.t(380,364,"位即言",9,BR)
    s.save("lj1493a-san-jue")

def f1494a():
    s=S(); s.t(380,52,"进湿鱼",15,INK); s.t(380,80,"尾朝客人：从后剖，胁肉易离",10,LG)
    s.rc(170,104,420,54,LG,0.9,"4 3"); s.t(380,128,"湿鱼：肉松易散",9,LG)
    s.rc(200,180,360,38,LG,0.9)
    s.t(250,205,"尾",10,BR); s.t(380,205,"鱼身",9,LG); s.t(520,205,"首",9,LG)
    s.t(380,244,"尾向食者",9,BR)
    s.rc(130,266,500,48,LG,0.9); s.t(380,288,"擗之由后：胁肉易离",9,INK); s.t(380,306,"法为人便",8,LG)
    s.t(380,352,"从好剖的一头下刀",9,LG)
    s.t(380,386,"礼从物性，不硬来",9,BR)
    s.save("lj1494a-ru-yu")

def f1495a():
    s=S(); s.t(380,52,"进干鱼",15,INK); s.t(380,80,"首朝客人：从前剖，肌理易析",10,LG)
    s.rc(110,110,240,110,BR,1.1); s.t(230,138,"濡鱼",12,INK); s.t(230,166,"肉松，从后",8,LG); s.t(230,192,"进尾",9,LG)
    s.rc(410,110,240,110,LG,0.9,"4 3"); s.t(530,138,"乾鱼",12,LG); s.t(530,166,"肉紧，从前",8,LG); s.t(530,192,"进首",9,LG)
    s.t(380,246,"同是鱼，摆法相反",9,BR)
    s.rc(160,270,440,50,LG,0.9); s.t(380,292,"死守一法，两样都难",8,LG); s.t(380,312,"顺物之性，让人好下箸",8,LG)
    s.t(380,356,"礼法不一律",9,LG)
    s.t(380,390,"法随物变",9,BR)
    s.save("lj1495a-gan-yu")

def f1496a():
    s=S(); s.t(380,52,"一鱼两向",15,INK); s.t(380,80,"冬右腴，夏右鳍",10,LG)
    s.rc(110,110,240,120,LG,0.9,"4 3"); s.t(230,138,"冬",13,LG); s.t(230,164,"气在下",8,LG); s.t(230,190,"腴：鱼腹",9,BR); s.t(230,212,"右之",8,LG)
    s.rc(410,110,240,120,BR,1.1); s.t(530,138,"夏",13,INK); s.t(530,164,"气在上",8,LG); s.t(530,190,"鳍：鱼脊",9,LG); s.t(530,212,"右之",8,LG)
    s.t(380,258,"肥美随气走，摆法随肥美走",9,BR)
    s.rc(160,282,440,50,LG,0.9); s.t(380,304,"天时、物性、人身三者对齐",8,LG); s.t(380,324,"什么当令，什么上席",8,LG)
    s.t(380,368,"礼跟着天时走",9,LG)
    s.t(380,394,"不是死条文",9,BR)
    s.save("lj1496a-dong-xia")

def f1497a():
    s=S(); s.t(380,52,"两个字",15,INK); s.t(380,80,"祭膴：吃鱼先祭鱼腹大脔",10,LG)
    s.rc(140,112,220,110,LG,0.9,"4 3"); s.t(250,140,"膴",14,LG); s.t(250,168,"大脔",9,LG); s.t(250,194,"刳鱼腹",8,BR)
    s.rc(400,112,220,110,BR,1.1); s.t(510,140,"何以祭此",10,INK); s.t(510,168,"不取余",9,LG); s.t(510,194,"取盛",8,LG)
    s.t(380,250,"先祭后食",9,BR)
    s.rc(160,274,440,50,LG,0.9); s.t(380,296,"祭不以余，敬必以盛",9,INK); s.t(380,316,"最好的那口，先让出去",8,LG)
    s.t(380,362,"与「未尝不食新」同一动作",9,LG)
    s.t(380,394,"把最好的先给人",9,BR)
    s.save("lj1497a-ji-pu")

f1493a(); f1494a(); f1495a(); f1496a(); f1497a()
print("ok")
