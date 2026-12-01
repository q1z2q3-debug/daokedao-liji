# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, P, INK, OCH, BR, LG, LINE
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/assets/fig"

def f1432b():
    f=Fig("名是名，重是重","lj1432b-ming-yu-shi")
    f.t(380,88,"適妇本当大功；不承舅之重，则服如庶妇",9,LG)
    f.rect(110,116,220,56,BR,P,1.1); f.t(220,142,"名：適妇",9,OCH); f.t(220,164,"宗妇之位",8,LG)
    f.rect(430,116,220,56,BR,P,1.1); f.t(540,142,"实：不传重",9,OCH); f.t(540,164,"夫废疾・无子",8,LG)
    f.line(330,144,430,144,LINE,1.0); f.t(380,134,"分",8,BR)
    f.rect(110,206,250,50,LG,P,0.9,"4,3"); f.t(235,228,"能传重",9,LG); f.t(235,248,"姑为大功",8,INK)
    f.rect(400,206,250,50,BR,P,1.0); f.t(525,228,"不传重",9,OCH); f.t(525,248,"姑为小功，如庶妇",8,INK)
    f.line(120,286,640,286,LINE,0.9)
    f.t(380,312,"名可给一个位，重才给一副服",9,BR)
    f.t(380,342,"重之所在，即服之所在",9,LG)
    f.concl("一断：服随所承，不随所名")
    f.save(OUT)

f1432b()
print("ok")
