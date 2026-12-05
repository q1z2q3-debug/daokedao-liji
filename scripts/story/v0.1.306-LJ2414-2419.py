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
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")
def head(s,t1,t2): s.t(380,40,t1,15,INK); s.t(380,62,t2,9.5,LG)

def a2414():
    s=S(); head(s,"话有多大，禄有多厚，两不亏欠","大言入则望大利，小言入则望小利")
    s.rc(70,92,270,54,LG,1.0); s.t(205,114,"大言",9.2,BR); s.t(205,134,"立大事 → 大禄",6.8,LG)
    s.rc(430,92,270,54,LG,1.0); s.t(565,114,"小言",9.2,INK); s.t(565,134,"立小事 → 小禄",6.8,LG)
    s.ln(70,164,690,164,LINE,1.0,"5,4")
    s.t(380,190,"不以小言受大禄　小言受大禄则臣滥",7.6,BR)
    s.t(380,218,"不以大言受小禄　大言受小禄则君吝",7.6,BR)
    s.t(380,246,"两头都不许：一个怪臣贪，一个怪君吝",7.2,LG)
    s.t(380,276,"《易》曰：不家食吉 —— 君不与家人独食",7.2,INK)
    s.t(380,304,"贤有大小，禄有多少",7.0,LG)
    s.t(380,336,"我拿的禄，对得上我说的那句话吗",7.4,BR)
    s.save("lj2414a-da-yan")

def a2415():
    s=S(); head(s,"你跟谁走得近，就是你的名片","事君不下达，不尚辞，非其人弗自")
    s.t(190,100,"不下达",9.0,BR); s.t(190,122,"不拿私事烦君",6.8,LG)
    s.t(380,100,"不尚辞",9.0,BR); s.t(380,122,"不拿漂亮话当本事",6.8,LG)
    s.t(570,100,"非其人弗自",9.0,OCH); s.t(570,122,"不是那人就不亲近",6.8,LG)
    s.ln(60,140,700,140,LINE,1.0,"5,4")
    s.t(380,166,"靖共尔位　把自己这个位守好",7.8,INK)
    s.t(380,194,"正直是与　只与正直的人为伍",7.8,INK)
    s.t(380,222,"神之听之　交友之事，天也在听",8.0,BR)
    s.t(380,252,"式谷以女　神把福禄给你",7.2,LG)
    s.t(380,288,"交友提到天听的高度",7.6,BR)
    s.t(380,344,"我最近亲近的，是哪种人",7.4,LG)
    s.save("lj2415a-bu-shang-ci")

def a2416():
    s=S(); head(s,"当面说，不背后讲","远而谏则谄也，近而不谏则尸利也")
    s.rc(90,90,220,50,LG,1.0); s.t(200,112,"远而谏",8.6,LG); s.t(200,130,"谄：求自达",6.6,LG)
    s.rc(450,90,220,50,LG,1.0); s.t(560,112,"近而不谏",8.6,LG); s.t(560,130,"尸利：如尸受享",6.6,LG)
    s.ln(70,156,690,156,LINE,1.0,"5,4")
    s.t(380,180,"迩臣守和　宰正百官　大臣虑四方",7.4,INK)
    s.t(380,208,"各在其位说话，越位说话也是病",7.2,LG)
    s.ln(70,226,690,226,LINE,1.0,"5,4")
    s.t(380,254,"欲谏不欲陈",9.0,OCH)
    s.t(380,278,"谏是当面说，陈是向外说",7.4,BR)
    s.t(380,306,"心乎爱矣，瑕不谓矣——心里爱他，为何不当面讲",7.0,LG)
    s.t(380,344,"我上次不满，是当面说还是背后说",7.2,LG)
    s.save("lj2416a-yuan-er-jian")

def a2417():
    s=S(); head(s,"来的慢所以真，去的快所以不赖","难进而易退，则位有序")
    s.rc(120,90,90,42,LG,1.0); s.t(165,116,"进",9.4,BR)
    s.t(285,116,"难：三揖而进",7.4,LG)
    s.rc(430,90,90,42,LG,1.0); s.t(475,116,"退",9.4,INK)
    s.t(568,116,"易：一辞而退",7.4,LG)
    s.ln(70,152,690,152,LINE,1.0,"5,4")
    s.t(380,176,"难退→位有序；易进而难退→乱",7.6,INK)
    s.t(380,204,"三违而不出竟，则利禄也",7.4,BR)
    s.t(380,230,"人虽曰不要，吾弗信也",7.4,BR)
    s.t(380,258,"慎始而敬终",7.8,INK)
    s.t(380,286,"可贵可贱，可富可贫，可生可杀",7.2,LG)
    s.t(380,312,"而不可使为乱：命可给，礼不能废",7.2,OCH)
    s.t(380,346,"我这里，是进得慢还是退得慢",7.2,LG)
    s.save("lj2417a-nan-jin")

def a2418():
    s=S(); head(s,"占着位子不做事，就是乱","军旅不辟难，朝廷不辞贱")
    s.rc(80,90,180,46,LG,1.0); s.t(170,118,"难不躲",8.4,BR)
    s.rc(300,90,180,46,LG,1.0); s.t(390,118,"贱不辞",8.4,BR)
    s.rc(520,90,160,46,BR,1.2); s.t(600,118,"不履其事则乱",7.4,BR)
    s.ln(70,156,690,156,LINE,1.0,"5,4")
    s.t(380,182,"得志则慎虑而从之",7.6,INK)
    s.t(380,208,"否则孰虑而从之",7.6,INK)
    s.t(380,234,"合才也要慎，不合才也得做熟",7.2,LG)
    s.t(380,264,"终事而退，臣之厚也",8.0,BR)
    s.t(380,292,"《易》：不事王侯，高尚其事",7.2,LG)
    s.t(380,320,"退得体面，也是臣道的一段",7.0,LG)
    s.t(380,352,"我这个位子，我履了几分",7.4,LG)
    s.save("lj2418a-bu-pi-nan")

def a2419():
    s=S(); head(s,"你出的每道令，都会原样回到你身上","君命顺，则臣有顺命；君命逆，则臣有逆命")
    s.rc(110,88,180,46,LG,1.0); s.t(200,116,"君命顺",8.6,BR)
    s.t(320,116,"→",9,LG)
    s.rc(360,88,180,46,LG,1.0); s.t(450,116,"臣有顺命",8.6,BR)
    s.rc(110,150,180,46,LG,1.0); s.t(200,178,"君命逆",8.6,INK)
    s.t(320,178,"→",9,LG)
    s.rc(360,150,180,46,LG,1.0); s.t(450,178,"臣有逆命",8.6,INK)
    s.t(600,116,"上斗",7.0,LG); s.t(600,178,"下亦斗",7.0,LG)
    s.ln(70,216,690,216,LINE,1.0,"5,4")
    s.t(380,240,"唯当为虽：连天子也不敢自专",7.6,BR)
    s.t(380,268,"为君不易矣——每道令都原样回来",7.4,INK)
    s.t(380,296,"鹊之姜姜，鹑之贲贲",7.2,LG)
    s.t(380,324,"上梁不正，下梁有样学样",7.2,BR)
    s.save("lj2419a-shou-ming")

for f in (a2414,a2415,a2416,a2417,a2418,a2419): f()
print("story done")
