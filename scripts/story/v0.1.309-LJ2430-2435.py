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

def a2430():
    s=S(); head(s,"说之前先想结局，做之前先想弊病","君子道人以言，而禁人以行")
    s.rc(70,94,270,86,LG,1.0); s.t(205,122,"言",9.6,BR); s.t(205,146,"虑其所终",7.8,INK); s.t(205,166,"这句话能行到底吗",6.8,LG)
    s.rc(420,94,270,86,LG,1.0); s.t(555,122,"行",9.6,BR); s.t(555,146,"稽其所敝",7.8,INK); s.t(555,166,"到出弊病时还撑得住吗",6.8,LG)
    s.ln(70,204,690,204,LINE,1.0,"5,4")
    s.t(380,228,"则民谨于言而慎于行",7.6,BR)
    s.t(380,258,"慎尔出话，敬尔威仪",7.4,INK)
    s.t(380,284,"穆穆文王，于缉熙敬止",7.4,OCH)
    s.t(380,316,"稽：不是查，是掂量",7.2,LG)
    s.t(380,348,"我这句话，说到最后还站得住吗",7.2,LG)
    s.save("lj2430a-dao-ren-yi-yan")

def a2431():
    s=S(); head(s,"上面每天看起来都一样，民的德才齐一","衣服不贰，从容有常，以齐其民，则民德壹")
    s.rc(90,92,150,60,LG,1.0); s.t(165,118,"衣服不贰",8.0,BR); s.t(165,140,"不变来变去",6.6,LG)
    s.t(280,126,"＋",9,LG)
    s.rc(320,92,150,60,LG,1.0); s.t(395,118,"从容有常",8.0,BR); s.t(395,140,"举动有常度",6.6,LG)
    s.t(530,126,"→",9,LG)
    s.t(620,124,"民德壹",9.0,OCH)
    s.ln(70,176,690,176,LINE,1.0,"5,4")
    s.t(380,200,"狐裘黄黄，其容不改，出言有章",7.4,INK)
    s.t(380,226,"行归于周：周，忠信",7.4,BR)
    s.t(380,252,"万民所望，以法则之",7.0,LG)
    s.t(380,282,"幽王之时，君臣衣服无常",7.0,LG)
    s.t(380,308,"所以诗人怀念明王之时",7.0,LG)
    s.t(380,342,"我每天给人的样子一样吗",7.2,LG)
    s.save("lj2431a-yi-fu-bu-er")

def a2432():
    s=S(); head(s,"不用猜，是最好的政治状态","为上可望而知也，为下可述而志也")
    s.rc(70,94,240,58,LG,1.0); s.t(190,120,"为上可望而知",7.8,BR); s.t(190,140,"貌不藏情",6.6,LG)
    s.rc(450,94,240,58,LG,1.0); s.t(570,120,"为下可述而志",7.8,BR); s.t(570,140,"行可叙述",6.6,LG)
    s.ln(70,172,690,172,LINE,1.0,"5,4")
    s.t(260,198,"君不疑于其臣",7.6,INK)
    s.t(500,198,"臣不惑于其君",7.6,INK)
    s.t(380,226,"政治的成本，一大半花在猜上",7.2,LG)
    s.ln(200,246,560,246,BR,1.0,"3,3")
    s.t(380,272,"咸有壹德：伊尹与成汤，都有纯一之德",7.4,BR)
    s.t(380,298,"其仪不忒：仪不差错，因为里头只有一个",7.2,OCH)
    s.t(380,334,"我这里，谁在猜谁",7.2,LG)
    s.save("lj2432a-ke-wang-er-zhi")

def a2433():
    s=S(); head(s,"赏罚不是报复，是宣告厚在哪一边","章善瘅恶，以示民厚")
    s.rc(100,92,180,52,LG,1.0); s.t(190,116,"章善",8.4,BR); s.t(190,136,"把善彰明出来",6.6,LG)
    s.rc(480,92,180,52,LG,1.0); s.t(570,116,"瘅恶",8.4,INK); s.t(570,136,"把恶痛治下去",6.6,LG)
    s.t(380,124,"＋",9,LG)
    s.p("M380,152 L380,180",BR,1.1); s.t(380,198,"以示民厚",8.2,OCH)
    s.ln(70,216,690,216,LINE,1.0,"5,4")
    s.t(380,240,"只彰善不瘅恶，厚就软了",7.2,INK)
    s.t(380,266,"只瘅恶不彰善，厚就没了",7.2,INK)
    s.t(380,294,"则民情不贰",7.8,BR)
    s.t(380,322,"靖共尔位，好是正直",7.4,LG)
    s.t(380,352,"我这里，善彰明了吗，恶痛治了吗",7.2,LG)
    s.save("lj2433a-zhang-shan")

def a2434():
    s=S(); head(s,"不拿尧舜去要求一个人","上人疑则百姓惑，下难知则君长劳")
    s.rc(70,92,300,92,LG,1.0); s.t(220,116,"上人疑",8.2,BR); s.t(220,140,"在上多疑、有二心",6.6,LG); s.t(220,166,"→ 百姓惑",7.2,OCH)
    s.rc(390,92,300,92,LG,1.0); s.t(540,116,"下难知",8.2,BR); s.t(540,140,"在下有奸心，摸不透",6.6,LG); s.t(540,166,"→ 君长劳",7.2,OCH)
    s.ln(70,204,690,204,LINE,1.0,"5,4")
    s.t(380,228,"章好以示民俗，慎恶以御民之淫",7.2,INK)
    s.t(380,254,"不援其所不及，不烦其所不知",7.2,INK)
    s.t(380,282,"随其才以诱之",8.0,OCH)
    s.t(380,308,"不要拿尧舜去要求一个人",7.0,LG)
    s.t(380,340,"我这里，是惑还是劳",7.2,LG)
    s.save("lj2434a-shang-ren-yi")

def a2435():
    s=S(); head(s,"赏罚一旦失准，政教自然两空","政之不行也，教之不成也")
    s.rc(70,92,300,60,LG,1.0); s.t(220,116,"政之不行",8.2,BR); s.t(220,138,"教之不成",8.2,BR)
    s.t(430,126,"←",9,LG)
    s.rc(470,92,220,60,LG,1.0); s.t(580,116,"爵禄不足劝",7.8,INK); s.t(580,138,"刑罚不足耻",7.8,INK)
    s.ln(70,174,690,174,LINE,1.0,"5,4")
    s.t(380,198,"爵加小人，就不足以劝善",7.2,INK)
    s.t(380,224,"刑加无罪，就不足以耻恶",7.2,INK)
    s.t(380,252,"故上不可以亵刑而轻爵",8.0,OCH)
    s.t(380,280,"敬明乃罚：敬是不轻，明是不暗",7.2,LG)
    s.t(380,308,"播刑之迪：施刑要有道",7.0,LG)
    s.t(380,342,"我这边的赏与罚，还值钱吗",7.2,LG)
    s.save("lj2435a-zheng-zhi-bu-xing")

for f in (a2430,a2431,a2432,a2433,a2434,a2435): f()
print("story done")
