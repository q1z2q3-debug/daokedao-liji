# -*- coding: utf-8 -*-
import os, sys, math
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import P, INK, OCH, BR, LG, LINE
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
class S:
    def __init__(self):
        self.b=['<rect x="0.5" y="0.5" width="759" height="399" fill="%s" stroke="%s" stroke-width="0.8"/>'%(P,BR)]
    def ln(self,x1,y1,x2,y2,c=INK,w=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>'%(x1,y1,x2,y2,c,w,d))
    def rc(self,x,y,w,h,c=INK,sw=1.1,dash=None):
        d=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<rect x="%s" y="%s" width="%s" height="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(x,y,w,h,c,sw,d))
    def p(self,d,c=BR,w=1.2,dash=None):
        dd=' stroke-dasharray="%s"'%dash if dash else ''
        self.b.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'%(d,c,w,dd))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def dot(self,x,y,r=3,c=BR):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(x,y,r,c))
    def arr(self,x1,y1,x2,y2,c=BR,w=1.0):
        self.ln(x1,y1,x2,y2,c,w); ang=math.atan2(y2-y1,x2-x1)
        for k in (0.42,-0.42): self.ln(x2,y2,x2-9*math.cos(ang-k),y2-9*math.sin(ang-k),c,w)
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s,t1,t2): s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2298():
    s=S(); head(s,"本伤则枝亡","身也者，亲之枝也")
    s.p("M 150 320 L 150 150 M 150 240 L 100 190 M 150 240 L 205 186",BR,1.8)
    s.t(150,140,"亲（本）",8.6,BR)
    s.t(86,180,"身（枝）",8,LG); s.t(222,176,"子（枝）",8,LG)
    s.dot(150,320,4,BR)
    s.t(380,120,"不敢不敬者三",8.8,BR)
    for i,(a,b) in enumerate((("妻","亲之主：供粢盛，与亲为主"),("子","亲之后：承其嗣"),("身","亲之枝：本枝一体"))):
        y=146+i*44
        s.rc(310,y,300,34,LG,1.0); s.t(330,y+22,a,8.6,INK,anchor='start'); s.t(372,y+22,b,7.6,LG,anchor='start')
    s.rc(310,282,300,34,BR,1.2); s.t(460,304,"敬身为大",8.6,INK)
    s.ln(70,340,690,340,LINE,1.0,"5,4")
    s.t(380,366,"我怎么待自己的身，就是怎么待百姓的身",8.2,LG)
    s.t(380,390,"伤枝即伤本；本伤，枝从而亡",8.6,BR)
    s.save("lj2298a-jing-shen")

def a2299():
    s=S(); head(s,"失言成俗语，失步成规矩","君子过言则民作辞，过动则民作则")
    s.rc(80,100,180,70,LG,1.2); s.t(170,130,"君子一言",8.6,INK); s.t(170,152,"偶有过",7.4,OCH)
    s.arr(266,135,340,135,BR,1.2)
    for i in range(3):
        s.rc(350,96+i*30,300,24,LG,0.9); s.t(500,113+i*30,["这话我听过","书上这么写","老人也这样说"][i],7.6,LG)
    s.t(500,192,"→ 变成民间的成语",7.8,BR)
    s.rc(80,236,180,70,LG,1.2); s.t(170,266,"君子一步",8.6,INK); s.t(170,288,"偶有过",7.4,OCH)
    s.arr(266,271,340,271,BR,1.2)
    s.rc(350,236,300,70,LG,1.0); s.t(500,266,"大家照着做，成了规矩",7.8,LG)
    s.t(500,300,"→ 变成民间的法则",7.8,BR)
    s.t(380,338,"言不过辞，动不过则，百姓不命而敬恭",8.6,BR)
    s.t(380,372,"我随口一句、随手动一下，被人学了去会怎样",8.0,LG)
    s.save("lj2299a-guo-yan")

def a2300():
    s=S(); head(s,"五连「不能」","抽掉第一环，后面全倒")
    items=["爱人","有身","安土","乐天","成身"]
    for i,a in enumerate(items):
        x=60+i*136
        s.rc(x,120,110,44,BR if i==0 else LG,1.2); s.t(x+55,148,a,9,(INK if i==0 else INK))
        if i<4: s.arr(x+114,142,x+130,142,BR,0.9)
    s.t(115,104,"起点",7.4,BR)
    s.t(660,190,"终",7.4,BR)
    s.p("M 115 176 C 115 200, 300 214, 380 220 C 470 226, 620 210, 660 190",OCH,1.2,dash="5,3")
    s.t(380,240,"断一环，全链皆废",8.2,OCH)
    s.rc(200,264,360,38,BR,1.3); s.t(380,288,"百姓归之名：谓之君子之子",8.2,INK)
    s.ln(70,318,690,318,LINE,1.0,"5,4")
    s.t(380,344,"名不是自称，是别人给的",8.6,BR)
    s.t(380,372,"我父母的脸面，是我挣的还是我要的",8.2,LG)
    s.save("lj2300a-cheng-qin")

def a2301():
    s=S(); head(s,"事上不过","不过乎物：物，犹事也")
    s.ln(70,180,690,180,LG,1.6)
    s.t(76,168,"过",7.4,OCH,anchor='start'); s.t(684,168,"不及",7.4,OCH,anchor='end')
    s.ln(380,120,380,240,BR,2.4); s.t(380,110,"中",9,BR)
    for i in range(7):
        x=120+i*90
        if abs(x-380)>24: s.dot(x,180,2.6,LG)
    s.t(380,264,"万事得中，不有过误，则诸行并善",8.4,LG)
    s.rc(240,288,280,36,BR,1.3); s.t(380,311,"不过乎物 ＝ 成身",8.8,INK)
    s.ln(70,340,690,340,LINE,1.0,"5,4")
    s.t(380,366,"问得越大，答得越小",8.6,BR)
    s.t(380,390,"我今天有没有在哪件事上「过」了",8.2,LG)
    s.save("lj2301a-guo-wu")

def a2302():
    s=S(); head(s,"贵其不已","如日月东西相从而不已")
    s.ln(80,140,680,140,LINE,1.2)
    for i in range(5): s.ln(120+i*140,140,120+i*140,126,LINE,0.8)
    s.dot(150,140,5,BR); s.t(150,120,"日",8,BR)
    s.dot(560,140,5,LG); s.t(560,120,"月",8,LG)
    s.arr(160,156,548,156,BR,0.8); s.t(354,174,"东西相从，往来不息",7.8,LG)
    for i,(a,b) in enumerate((("不已","时间：不止"),("不闭","空间：不塞"),("无为","方法：不烦"),("已成而明","结果：昭著"))):
        x=60+i*160
        s.rc(x,206,140,54,LG,1.0); s.t(x+70,228,a,8.8,INK); s.t(x+70,248,b,6.8,LG)
    s.t(380,282,"四者皆「是天道也」，人君法之",8.2,BR)
    s.ln(70,300,690,300,LINE,1.0,"5,4")
    s.t(380,326,"天道之可贵，不在高远，在不停",8.8,INK)
    s.t(380,354,"一时的不过不难，难在不已",8.2,LG)
    s.t(380,380,"我做的事，能不能不停",8.2,BR)
    s.save("lj2302a-bu-yi")

def a2303():
    s=S(); head(s,"事亲如事天","事天如事亲，是故孝子成身")
    s.rc(300,90,160,44,LG,1.2); s.t(380,118,"天",9.4,INK)
    s.rc(300,260,160,44,BR,1.2); s.t(380,288,"亲",9.4,INK)
    s.arr(276,120,276,268,BR,1.0); s.t(240,196,"事亲如事天",7.8,BR)
    s.arr(484,268,484,120,LG,1.0); s.t(524,196,"事天如事亲",7.8,LG)
    s.t(380,196,"同一敬",9,BR)
    s.ln(70,320,690,320,LINE,1.0,"5,4")
    s.t(380,344,"仁人不过乎物，孝子不过乎物",8.4,INK)
    s.t(380,370,"我对父母的态度，够不够格拿去对天",8.0,LG)
    s.save("lj2303a-shi-qin")

def a2304():
    s=S(); head(s,"以惧终，不以悟终","无如后罪何！——是臣之福也")
    s.ln(80,220,680,220,LINE,1.4)
    s.dot(220,220,5,BR); s.t(220,206,"既闻此言",7.8,BR)
    s.dot(540,220,5,LG); s.t(540,206,"后罪",7.8,LG)
    s.p("M 240 232 C 320 268, 440 268, 520 232",OCH,1.0,dash="4,3")
    s.t(380,290,"怕做不到",8.8,OCH)
    s.t(160,152,"听得进去",7.6,LG,anchor='start')
    s.t(600,152,"守不守得住",7.6,LG,anchor='end')
    s.ln(70,318,690,318,LINE,1.0,"5,4")
    s.t(380,344,"礼学不是知识，是长期的自我看管",8.6,BR)
    s.t(380,372,"我上一次下决心之后，怕不怕自己做不到",7.8,LG)
    s.save("lj2304a-hou-zui")

for f in (a2298,a2299,a2300,a2301,a2302,a2303,a2304): f()
print("story done")
