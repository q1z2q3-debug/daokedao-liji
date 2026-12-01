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

def f1518a():
    s=S(); s.t(380,52,"一席两人，两种坐姿",15,INK); s.t(380,80,"同是折俎，宾立而尸坐",10,LG)
    s.rc(110,106,240,92,LG,0.9,"4 3"); s.t(230,132,"宾",12,LG); s.t(230,158,"取祭肺：立",10,BR); s.t(230,182,"不敢安其位",8,LG)
    s.rc(410,106,240,92,BR,1.1); s.t(530,132,"尸",12,INK); s.t(530,158,"取祭反之：坐",10,BR); s.t(530,182,"代神受祭",8,LG)
    s.t(380,226,"一立一坐，俱合於礼",9,BR)
    s.rc(160,250,440,52,LG,0.9); s.t(380,272,"立非皆敬，坐非皆慢",8,LG); s.t(380,292,"姿态称其位，才叫礼",8,LG)
    s.t(380,330,"注：尸尊也",9,LG)
    s.t(380,360,"疏：前云不坐者，是宾客耳",9,BR)
    s.t(380,388,"五字补住上一节",9,LG)
    s.save("lj1518a-shi-zuo")

def f1519a():
    s=S(); s.t(380,52,"衣在身上",15,INK); s.t(380,80,"却不知它叫什么",10,LG)
    s.rc(150,104,200,110,LG,0.9,"4 3"); s.t(250,134,"衣",11,LG)
    for i in range(4):
        s.ln(170,150+i*15,330,150+i*15,LINE,0.8)
    s.t(250,236,"日日贴身",8,LG)
    s.rc(430,104,180,110,BR,1.1); s.t(520,134,"名",11,INK); s.t(520,162,"制度",8,LG); s.t(520,182,"等差",8,LG); s.t(520,202,"德之表",8,BR)
    s.t(380,258,"一近一远，二者本以为一体",9,BR)
    s.rc(160,282,440,50,LG,0.9); s.t(380,304,"衣表其德，亦劝人慕德",8,LG); s.t(380,324,"着之而不识其名义，是罔罔无知",8,BR)
    s.t(380,362,"罔：无知之貌",9,LG)
    s.t(380,390,"最贴身处，最易糊塗",9,LG)
    s.save("lj1519a-yi-zai-gong")

def f1520a():
    s=S(); s.t(380,52,"看不见的人",15,INK); s.t(380,80,"要有人替他说",10,LG)
    s.rc(110,104,240,100,LG,0.9,"4 3"); s.t(230,130,"未有烛",11,LG); s.t(230,156,"一室皆暗",8,LG); s.t(230,180,"后来者一无所见",8,BR)
    s.rc(410,104,240,100,LG,0.9,"4 3"); s.t(530,130,"瞽者",11,LG); s.t(530,156,"恒如日暗",8,LG); s.t(530,180,"道示亦然",8,BR)
    s.t(380,228,"同一处境的两个人",9,BR)
    s.rc(120,252,520,44,BR,1.1); s.t(380,278,"以在者告：某在斯，某在斯",9,INK)
    s.t(380,322,"为其不见，意欲知之",9,LG)
    s.t(380,352,"不是他该知，是我该说",9,BR)
    s.t(380,384,"孔子及阶曰阶，及席曰席",9,LG)
    s.save("lj1520a-yi-zai-zhe-gao")

def f1521a():
    s=S(); s.t(380,52,"一夜的主人",15,INK); s.t(380,80,"手执一烛，怀抱一炬",10,LG)
    s.rc(120,104,180,96,BR,1.1); s.t(210,130,"执烛",11,INK); s.t(210,156,"已燃",8,LG); s.t(210,180,"照目前之坐",8,LG)
    s.rc(340,104,180,96,LG,0.9,"4 3"); s.t(430,130,"抱燋",11,LG); s.t(430,156,"未蓺之炬",8,LG); s.t(430,180,"备其后之续",8,LG)
    s.rc(560,104,120,96,LG,0.9,"4 3"); s.t(620,130,"客",10,LG); s.t(620,156,"坐中之人",8,LG)
    s.t(380,224,"一燃一备，两者都在主人手上",9,BR)
    s.rc(160,248,440,52,LG,0.9); s.t(380,270,"亲执：示不倦",8,LG); s.t(380,290,"客作而辞，然后授人：不强留",8,LG)
    s.t(380,328,"要留，但不困人",9,BR)
    s.t(380,358,"要敬，但不使客为难",9,LG)
    s.t(380,388,"礼之分寸，全在两手上",9,LG)
    s.save("lj1521a-zhi-zhu")

def f1522a():
    s=S(); s.t(380,52,"三个「不」",15,INK); s.t(380,80,"夜了，三样都可以省",10,LG)
    items=[("不让","宾主推让"),("不辞","更相辞谢"),("不歌","歌诗显德")]
    for i,(a,b) in enumerate(items):
        x=120+i*180
        s.rc(x,104,150,86,LG,0.9,"4 3"); s.t(x+75,134,a,12,INK); s.t(x+75,160,b,8,LG); s.t(x+75,182,"省",8,BR)
    s.t(380,222,"以烛继昼，礼杀",9,BR)
    s.rc(160,246,440,50,LG,0.9); s.t(380,268,"白天那套，夜里成负担",8,LG); s.t(380,288,"省得其所，才是懂礼",8,BR)
    s.t(380,330,"礼不是越繁越好",9,LG)
    s.t(380,360,"它知道什么时候该减",9,BR)
    s.t(380,390,"三事皆省，而敬不省",9,LG)
    s.save("lj1522a-san-bu")

f1518a(); f1519a(); f1520a(); f1521a(); f1522a()
print("ok")
