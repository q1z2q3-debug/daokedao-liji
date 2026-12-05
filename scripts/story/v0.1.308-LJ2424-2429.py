# -*- coding: utf-8 -*-
import os, sys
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
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s,t1,t2): s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2424():
    s=S(); head(s,"先有那个人，才配那身衣","为上易事也，为下易知也，则刑不烦矣")
    s.rc(70,92,240,50,LG,1.0); s.t(190,114,"为上易事",8.4,BR); s.t(190,132,"君不苛虐",6.6,LG)
    s.rc(450,92,240,50,LG,1.0); s.t(570,114,"为下易知",8.4,BR); s.t(570,132,"臣无奸心",6.6,LG)
    s.t(380,168,"＝ 刑不烦",8.6,OCH)
    s.ln(70,186,690,186,LINE,1.0,"5,4")
    s.t(380,210,"刑可以措：搁在那里，用不上",7.6,BR)
    s.t(380,238,"刑烦，从来不是民太坏，是上下不通",7.4,INK)
    s.t(380,266,"篇名《缁衣》而开篇不说缁衣",7.2,LG)
    s.t(380,292,"欲见君明臣贤如此，后乃可服缁衣",7.0,LG)
    s.t(380,328,"我们这里，刑为什么这么多",7.4,LG)
    s.save("lj2424a-yi-shi")

def a2425():
    s=S(); head(s,"态度走到极处，制度才能省到极处","好贤如《缁衣》，恶恶如《巷伯》")
    s.rc(80,90,230,54,LG,1.0); s.t(195,112,"好贤如缁衣",8.2,BR); s.t(195,132,"欲其贵之甚",6.6,LG)
    s.rc(450,90,230,54,LG,1.0); s.t(565,112,"恶恶如巷伯",8.2,INK); s.t(565,132,"欲其死亡之甚",6.6,LG)
    s.ln(70,164,690,164,LINE,1.0,"5,4")
    s.t(380,188,"爵不渎而民作愿",7.8,BR)
    s.t(380,214,"刑不试而民咸服",7.8,BR)
    s.t(380,242,"正因为爱恨极分明，才省得下刑罚",7.4,INK)
    s.t(380,270,"爱人爱到给他做新衣，恨人恨到投给豺虎",7.0,LG)
    s.t(380,298,"仪刑文王，万国作孚",7.4,OCH)
    s.t(380,332,"我的赏与罚，态度够不够分明",7.2,LG)
    s.save("lj2425a-hao-xian")

def a2426():
    s=S(); head(s,"把刑当法，是关键处最刺人的一笔","教之以德，齐之以礼，则民有格心")
    s.rc(70,90,240,50,LG,1.0); s.t(190,112,"德与礼",8.4,BR); s.t(190,130,"民有格心（来）",6.6,LG)
    s.rc(450,90,240,50,LG,1.0); s.t(570,112,"政与刑",8.4,INK); s.t(570,130,"民有遁心（走）",6.6,LG)
    s.ln(70,160,690,160,LINE,1.0,"5,4")
    s.t(380,184,"子以爱之，则民亲之",7.4,INK)
    s.t(380,210,"信以结之，则民不倍",7.4,INK)
    s.t(380,236,"恭以莅之，则民有孙心",7.4,INK)
    s.t(380,266,"苗民：作五虐之刑，曰法",7.6,BR)
    s.t(380,292,"把刑当法，自以为有法",7.2,LG)
    s.t(380,318,"是以民有恶德，而遂绝其世",7.4,OCH)
    s.t(380,350,"我这里，民是格还是遁",7.2,LG)
    s.save("lj2426a-jiao-zhi-yi-de")

def a2427():
    s=S(); head(s,"标杆一歪，影子歪得更远","不从其所令，从其所行")
    s.rc(330,86,100,120,BR,1.2); s.t(380,150,"表",10.4,BR)
    s.p("M520,96 L620,124",LG,1.0,"4,3"); s.t(640,128,"影",7.6,INK)
    s.p("M540,140 L660,186",BR,1.0,"4,3"); s.t(676,192,"影更远",7.0,BR)
    s.t(210,120,"令",8.4,LG); s.t(210,142,"人未必从",6.6,LG)
    s.t(250,182,"行",8.4,INK); s.t(250,202,"人都跟着学",6.6,LG)
    s.ln(70,222,690,222,LINE,1.0,"5,4")
    s.t(380,246,"上好是物，下必有甚者",7.8,BR)
    s.t(380,272,"禹立三年，百姓以仁遂——岂必尽仁",7.2,INK)
    s.t(380,298,"一人有庆，兆民赖之",7.4,LG)
    s.t(380,330,"我做的，和我说的，差多少",7.4,LG)
    s.save("lj2427a-cong-qi-suo-xing")

def a2428():
    s=S(); head(s,"先让人知道你要什么","上好仁，则下之为仁争先人")
    rows=[("章志","彰明己志"),("贞教","端正教化"),("尊仁","尊崇仁道"),("子爱百姓","视民如子")]
    for i,(a,b) in enumerate(rows):
        y=90+i*40
        s.rc(120,y,170,32,LG,1.0); s.t(205,y+21,a,8.2,BR)
        s.t(340,y+21,b,7.2,LG)
    s.ln(70,258,690,258,LINE,1.0,"5,4")
    s.t(380,282,"下之为仁争先人：不止效，还要争",7.6,INK)
    s.t(380,308,"民致行己以说其上",7.4,BR)
    s.t(380,334,"这也是权力最有效的样子",7.0,LG)
    s.t(380,362,"我有没有把志说明白",7.2,LG)
    s.save("lj2428a-shang-hao-ren")

def a2429():
    s=S(); head(s,"一句话出宫门，就被放大三级","王言如丝，其出如纶")
    s.rc(70,90,120,44,LG,1.0); s.t(130,118,"丝",9.6,LG)
    s.t(215,118,"→",9,LG)
    s.rc(250,80,150,64,LG,1.0); s.t(325,110,"纶",9.6,BR); s.t(325,128,"绶带",6.6,LG)
    s.t(430,118,"→",9,LG)
    s.rc(465,70,180,84,BR,1.2); s.t(555,106,"绋",9.6,BR); s.t(555,128,"引棺之素",6.6,LG)
    s.ln(70,180,690,180,LINE,1.0,"5,4")
    s.t(380,204,"故大人不倡游言",7.8,BR)
    s.t(380,230,"可言也不可行，君子弗言",7.4,INK)
    s.t(380,256,"可行也不可言，君子弗行",7.4,INK)
    s.t(380,284,"言不危行，行不危言",8.0,OCH)
    s.t(380,312,"话不高于事，事不高于话",7.2,LG)
    s.t(380,344,"我上句话被传成了什么",7.2,LG)
    s.save("lj2429a-wang-yan")

for f in (a2424,a2425,a2426,a2427,a2428,a2429): f()
print("story done")
