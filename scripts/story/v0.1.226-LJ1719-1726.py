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
    def cir(self,x,y,r,c=BR,w=1.0):
        self.b.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/>'%(x,y,r,c,w))
    def t(self,x,y,s,size=10,c=LG,anchor='middle'):
        self.b.append('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-family="%s">%s</text>'%(x,y,size,c,anchor,FONT,s))
    def save(self,key):
        open(os.path.join(OUT,key+".html"),"w",encoding="utf-8").write(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">\n'+"\n".join(self.b)+"\n</svg>\n")

def s1719a():
    s=S(); s.t(380,44,"卑高已陈，贵贱位矣",14,INK); s.t(380,68,"位是照着山泽的高卑排出来的",10,LG)
    s.b.append('<path d="M80,280 Q190,180 300,280" fill="none" stroke="%s" stroke-width="1.3"/>'%BR)
    s.b.append('<path d="M300,280 Q380,280 460,280" fill="none" stroke="%s" stroke-width="1.0"/>'%LINE)
    s.b.append('<path d="M460,280 Q570,204 680,280" fill="none" stroke="%s" stroke-width="1.3"/>'%BR)
    s.t(190,302,"山",9,LG); s.t(380,302,"泽",9,LG); s.t(570,302,"山",9,LG)
    s.t(190,158,"贵",10,OCH); s.t(380,256,"贱",10,OCH); s.t(570,182,"贵",10,OCH)
    s.t(380,340,"已陈：本来就在那儿，不是新设",9,BR)
    s.rc(170,354,420,40,LINE,0.9,"4 3"); s.t(380,378,"位排得不合实情，人站上去也不稳",8.5,LG)
    s.save("lj1719a-bei-gao")

def s1720a():
    s=S(); s.t(380,44,"动静有常，小大殊矣",14,INK); s.t(380,68,"常者，有节也，不是不动",10,LG)
    s.rc(80,96,270,150,BR,1.0); s.t(215,120,"小：草木昆虫",9,INK)
    s.ln(130,214,170,214,LINE,0.9); s.ln(170,214,190,168,BR,1.1); s.ln(190,168,215,214,LINE,1.0)
    s.t(215,150,"春生秋杀，夏生冬伏",8,LG); s.t(215,232,"随四时出入",8,BR)
    s.rc(410,96,270,150,BR,1.0); s.t(545,120,"大：常存之物",9,INK)
    s.ln(480,214,610,214,BR,1.3); s.t(545,196,"不随四时改易",8,LG); s.t(545,232,"有其常度",8,BR)
    s.t(380,278,"有节奏的动，才分得出大小",9.5,BR)
    s.rc(160,294,440,40,LINE,0.9,"4 3"); s.t(380,318,"随风向而改的为小，守常度的为大",8.5,LG)
    s.t(380,354,"动静有常，故礼能给小者以时节，给大者以常度",8.5,BR)
    s.save("lj1720a-dong-jing")

def s1721a():
    s=S(); s.t(380,44,"方以类聚，物以群分",14,INK); s.t(380,68,"类既分，性命寿夭便各各不同",10,LG)
    s.rc(80,96,270,150,BR,1.0); s.t(215,120,"行虫：以类聚",9,INK)
    for i in range(4):
        x=140+i*40
        s.cir(x,178,9,BR,1.0); s.ln(x-12,196,x-12,214,LINE,0.9); s.ln(x+12,196,x+12,214,LINE,0.9)
    s.t(215,232,"同类相就，不相杂",8,LG)
    s.rc(410,96,270,150,BR,1.0); s.t(545,120,"殖生：以群分",9,INK)
    for i in range(3):
        s.ln(500+i*44,214,500+i*44,150,LINE,1.0)
        s.ln(500+i*44,182,520+i*44,164,LINE,0.9); s.ln(500+i*44,182,480+i*44,164,LINE,0.9)
    s.t(545,232,"各有区分，自殊於薮泽",8,LG)
    s.t(380,278,"性，生也；命，长短也",9,BR)
    s.rc(160,294,440,40,LINE,0.9,"4 3"); s.t(380,318,"同一种待法施于草木与鸟兽，必有一头不合",8.5,LG)
    s.t(380,356,"礼之别，是照着物性本来的分",9,BR)
    s.save("lj1721a-lei-ju")

def s1722a():
    s=S(); s.t(380,44,"在天成象，在地成形",14,INK); s.t(380,68,"象是明，形是体",10,LG)
    s.t(380,112,"天：日月星辰，有明可睹",9,LG)
    for i in range(3):
        x=250+i*130; s.cir(x,150,10,BR,1.0)
        s.ln(x-22,150,x+22,150,LINE,0.8); s.ln(x,128,x,172,LINE,0.8)
    s.ln(80,214,680,214,BR,1.4)
    s.t(380,242,"地：山川草木，有体可触",9,LG)
    s.rc(250,264,60,54,BR,1.0)
    s.b.append('<path d="M350,318 L380,264 L410,318 Z" fill="none" stroke="%s" stroke-width="1.0"/>'%BR)
    s.cir(460,290,26,BR,1.0)
    s.t(380,352,"把明处的当成实处的，或把实处的当成明处的，判断就偏",9,BR)
    s.t(380,382,"天上归象，地上归形",8.5,LG)
    s.save("lj1722a-xiang-xing")

def s1723a():
    s=S(); s.t(380,44,"如此，则礼者，天地之别也",14,INK); s.t(380,68,"礼不是造别，是承别",10,LG)
    s.t(380,112,"位之别　类之别　性之别　见之别",8.5,LG)
    s.ln(80,150,680,150,BR,1.6)
    s.t(380,182,"↑ 天地本有之别",8.5,BR)
    s.t(380,222,"↓ 圣人制为节度",8.5,BR)
    s.ln(80,254,680,254,BR,1.6)
    s.t(380,290,"承之别之，则礼可细可繁；造别，则苛",9.5,BR)
    s.rc(160,306,440,40,LINE,0.9,"4 3"); s.t(380,330,"先问这分别是天地本有的，还是人添的",8.5,LG)
    s.t(380,368,"规则越密，越要看这一条",8.5,BR)
    s.save("lj1723a-tian-di-bie")

def s1724a():
    s=S(); s.t(380,44,"地气上齐，天气下降",14,INK); s.t(380,68,"气自下起，形自上定",10,LG)
    s.t(150,120,"天",10,BR); s.ln(150,136,150,206,BR,1.1); s.b.append('<path d="M144,196 L150,208 L156,196" fill="none" stroke="%s" stroke-width="1.0"/>'%BR)
    s.t(600,300,"地",10,BR); s.ln(600,310,600,372,BR,1.1); s.b.append('<path d="M594,362 L600,350 L606,362" fill="none" stroke="%s" stroke-width="1.0"/>'%BR)
    s.cir(380,190,30,LINE,1.0); s.t(380,194,"交",9,OCH)
    s.b.append('<path d="M170,210 Q280,200 350,190" fill="none" stroke="%s" stroke-width="1.0"/>'%LINE)
    s.b.append('<path d="M580,350 Q480,220 410,190" fill="none" stroke="%s" stroke-width="1.0"/>'%LINE)
    s.t(380,258,"积气从下升，故言乐先自地起",9,BR)
    s.rc(160,274,440,40,LINE,0.9,"4 3"); s.t(380,298,"形以上为尊，故言礼先自天起",8.5,LG)
    s.t(380,336,"一头自下而上，一头自上而下：起手处正相反",9,BR)
    s.t(380,366,"拿定形的方法催生气，或用催气的方法定形，都会拧",8.5,LG)
    s.save("lj1724a-qi-jiang")

def s1725a():
    s=S(); s.t(380,44,"阴阳相摩，天地相荡",14,INK); s.t(380,68,"摩者迫，荡者动：交而非斗",10,LG)
    s.b.append('<path d="M110,200 Q230,150 356,196" fill="none" stroke="%s" stroke-width="1.4"/>'%BR)
    s.b.append('<path d="M404,196 Q530,150 650,200" fill="none" stroke="%s" stroke-width="1.4"/>'%BR)
    s.cir(380,198,12,OCH,1.2)
    s.ln(330,232,368,210,BR,1.0); s.ln(430,232,392,210,BR,1.0)
    s.t(210,254,"阴",9,INK); s.t(550,254,"阳",9,INK)
    s.t(380,290,"两气切近而相逼，摇动而相感",9,BR)
    s.rc(160,306,440,40,LINE,0.9,"4 3"); s.t(380,330,"不是一方压一方，是彼此切近",8.5,LG)
    s.t(380,368,"气不相摩便是死寂；磨到只剩对抗才成斗",8.5,BR)
    s.save("lj1725a-mo-dang")

def s1726a():
    s=S(); s.t(380,44,"鼓之以雷霆，奋之以风雨",14,INK); s.t(380,68,"一使之动，一使之出",10,LG)
    s.b.append('<path d="M200,110 L232,168 L210,168 L252,232 L230,232 L272,296" fill="none" stroke="%s" stroke-width="2.4"/>'%BR)
    s.t(220,96,"雷霆",8.5,LG)
    for i in range(5):
        s.ln(470+i*32,140,452+i*32,200,LINE,1.0)
        s.ln(486+i*32,220,468+i*32,282,LINE,1.0)
    s.t(560,124,"风雨",8.5,LG)
    s.ln(80,310,680,310,LINE,1.0,"4 3")
    s.t(380,334,"气已生而物未发：先震之，再润之",9,BR)
    s.rc(160,350,440,38,LINE,0.9,"4 3"); s.t(380,374,"只有声势是燥，只有润泽是滞",8.5,LG)
    s.save("lj1726a-gu-fen")

for fn in [s1719a,s1720a,s1721a,s1722a,s1723a,s1724a,s1725a,s1726a]:
    fn()
print("ok")
