# -*- coding: utf-8 -*-
import os
OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"
FONT = "Noto Serif CJK SC, Noto Serif SC, Songti SC, serif"
P="#F7F4EE"; INK="#25211D"; OCH="#994433"; BR="#7C6D5C"; LG="#9A9186"; LINE="#DCD5C8"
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

def a2436():
    s=S(); head(s,"隔一层看，永远看得不真","大臣不亲，百姓不宁，则忠敬不足")
    rows=[("毋以小谋大","小臣谋大臣之事"),("毋以远言近","远臣议论近臣"),("毋以内图外","内臣图谋外臣")]
    for i,(a,b) in enumerate(rows):
        y=90+i*38
        s.rc(90,y,180,30,LG,1.0); s.t(180,y+20,a,8.0,BR)
        s.t(290,y+20,b,7.0,LG,anchor='start')
    s.ln(70,216,690,216,LINE,1.0,"5,4")
    s.t(380,240,"则大臣不怨，迩臣不疾，远臣不蔽",7.4,INK)
    s.t(380,266,"叶公顾命：毋以小谋败大作",7.2,BR)
    s.t(380,292,"毋以嬖御人疾庄后，毋以嬖御士疾庄士",7.0,BR)
    s.t(380,320,"各于其党：同层议同层，才审得出过失",7.2,LG)
    s.t(380,350,"我这里有没有以小谋大",7.2,LG)
    s.save("lj2436a-da-chen-bu-qin")

def a2437():
    s=S(); head(s,"求时怕得不到，得后不肯用","大人不亲其所贤，而信其所贱")
    s.rc(80,92,270,60,LG,1.0); s.t(215,118,"不亲其所贤",7.8,INK); s.t(215,140,"贤在而不亲",6.6,LG)
    s.rc(410,92,270,60,LG,1.0); s.t(545,118,"而信其所贱",7.8,BR); s.t(545,140,"贱者无一德而当权",6.6,LG)
    s.ln(70,172,690,172,LINE,1.0,"5,4")
    s.t(380,196,"民是以亲失，而教是以烦",7.6,INK)
    s.t(380,222,"亲失不是民不亲，是民不知道该亲谁",7.0,LG)
    s.ln(160,242,600,242,BR,1.0,"3,3")
    s.t(380,268,"彼求我则，如不我得",7.4,OCH)
    s.t(380,294,"执我仇仇，亦不我力",7.4,OCH)
    s.t(380,320,"未见圣，若己弗克见；既见圣，亦不克由圣",7.0,LG)
    s.t(380,350,"我手边的贤人，我是亲还是放",7.2,LG)
    s.save("lj2437a-xin-qi-suo-jian")

def a2438():
    s=S(); head(s,"人只淹在自己轻慢的东西里","小人溺于水，君子溺于口，大人溺于民")
    cols=[("水","小人","近水而玩水",150),("口","君子","以口伤人",380),("民","大人","陵虐则离叛",610)]
    for a,b,c,x in cols:
        s.rc(x-90,86,180,58,LG,1.0); s.t(x,110,a,11,BR); s.t(x,132,b,8.4,INK)
        s.t(x,164,c,6.8,LG)
    s.t(380,196,"皆在其所亵也",8.6,OCH)
    s.ln(70,214,690,214,LINE,1.0,"5,4")
    s.t(380,238,"人不会淹在自己敬畏的东西里",7.4,INK)
    s.t(380,264,"只会淹在自己轻慢的东西里",7.4,INK)
    s.t(380,292,"口费而烦：不是说了错话，是说了太多空话",7.0,LG)
    s.t(380,320,"张弩看括：先看清，再发",7.2,BR)
    s.t(380,350,"我最轻慢的是哪一件事",7.2,LG)
    s.save("lj2438a-ni-yu-shui")

def a2439():
    s=S(); head(s,"心不会独自活着","民以君为心，君以民为体")
    s.rc(300,84,160,150,BR,1.2); s.t(380,150,"心",11,INK); s.t(380,172,"民",8.4,LG); s.t(380,208,"体",11,BR); s.t(380,228,"君",8.4,LG)
    s.t(200,124,"心庄则体舒",7.6,LG); s.t(200,148,"心肃则容敬",7.6,LG)
    s.t(560,124,"心好之，身必安",7.6,LG); s.t(560,148,"君好之，民必欲",7.6,LG)
    s.t(380,262,"心以体全，亦以体伤",8.4,OCH)
    s.t(380,288,"君以民存，亦以民亡",8.4,OCH)
    s.ln(70,310,690,310,LINE,1.0,"5,4")
    s.t(380,334,"昔吾有先正，其言明且清",7.2,BR)
    s.t(380,358,"夏日暑雨，小民惟曰怨",7.0,LG)
    s.save("lj2439a-min-yi-jun-wei-xin")

def a2440():
    s=S(); head(s,"闻见要多，执守要少","身不正，言不信，则义不壹，行无类也")
    rows=[("多闻","质而守之"),("多志","质而亲之"),("精知","略而行之")]
    for i,(a,b) in enumerate(rows):
        y=90+i*36
        s.rc(120,y,150,28,LG,1.0); s.t(195,y+19,a,8.0,BR); s.t(300,y+19,b,7.4,INK,anchor='start')
    s.ln(70,204,690,204,LINE,1.0,"5,4")
    s.t(380,228,"言有物而行有格",7.6,INK)
    s.t(380,254,"生则不可夺志，死则不可夺名",7.6,BR)
    s.t(380,282,"师虞庶言同：众度相同才叫一",7.2,LG)
    s.t(380,310,"淑人君子，其仪一也",7.4,OCH)
    s.t(380,342,"我守的那一条，是什么",7.2,LG)
    s.save("lj2440a-shen-bu-zheng")

def a2441():
    s=S(); head(s,"好恶有定，别人才不必猜你","唯君子能好其正，小人毒其正")
    s.rc(80,92,270,60,LG,1.0); s.t(215,118,"君子",8.4,INK); s.t(215,140,"爱其匹偶，好恶有类",6.8,LG)
    s.rc(410,92,270,60,LG,1.0); s.t(545,118,"小人",8.4,BR); s.t(545,140,"唯利是求，交无常",6.8,LG)
    s.ln(70,172,690,172,LINE,1.0,"5,4")
    s.t(380,198,"故君子之朋友有乡，其恶有方",7.8,INK)
    s.t(380,224,"好有类，恶也有类",7.2,LG)
    s.t(380,252,"是故迩者不惑，而远者不疑",7.6,BR)
    s.t(380,280,"别人算得出你怎么待人",7.0,LG)
    s.t(380,310,"君子好仇：以好人为匹",7.4,OCH)
    s.t(380,344,"我的好恶，别人算得出来吗",7.2,LG)
    s.save("lj2441a-hao-qi-zheng")

def a2442():
    s=S(); head(s,"看你怎么断交，不听你怎么说","轻绝贫贱，而重绝富贵")
    s.rc(80,92,270,60,LG,1.0); s.t(215,116,"轻绝贫贱",8.4,BR); s.t(215,138,"断得快",6.8,LG)
    s.rc(410,92,270,60,LG,1.0); s.t(545,116,"重绝富贵",8.4,INK); s.t(545,138,"断得慢",6.8,LG)
    s.ln(70,172,690,172,LINE,1.0,"5,4")
    s.t(380,196,"则好贤不坚，而恶恶不着",7.8,INK)
    s.t(380,222,"好里掺了利，恶里也掺了利",7.0,LG)
    s.t(380,250,"人虽曰不利，吾不信也",8.2,OCH)
    s.t(380,276,"话不必听，断交的速度已经说了",7.0,LG)
    s.ln(160,296,600,296,BR,1.0,"3,3")
    s.t(380,322,"朋友攸摄，摄以威仪",7.6,BR)
    s.t(380,348,"不是靠利益捆，是靠仪节扶",7.2,LG)
    s.save("lj2442a-qing-jue-pin-jian")

for f in (a2436,a2437,a2438,a2439,a2440,a2441,a2442): f()
print("story done")
