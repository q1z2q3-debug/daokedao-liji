# -*- coding: utf-8 -*-
import os
OUT="/home/user/Doubao/chats/38456306325807874/daokedao-liji/book"
def md(d):
    L=[]
    L.append("# 第%s课　%s\n" % (d['cn'], d['title']))
    if d.get('pian'):
        L.append("> %s · %s · 第 %d 课\n" % (d['pian'], d['sec'], d['no']))
    else:
        L.append("> 玉藻 · %s · 第 %d 课\n" % (d['sec'], d['no']))
    L.append("## 一　解题\n")
    L.append(d['jie'].strip()+"\n")
    L.append("## 二　经文\n")
    L.append("【经】%s\n" % d['jing'])
    L.append("【注】%s\n" % d['zhu'])
    L.append("【疏】%s\n" % d['shu'])
    L.append("## 三　字义与句读\n")
    for a,b in d['zi']:
        L.append("**%s**　%s" % (a,b))
    L.append("\n")
    L.append(d.get('ju','').strip()+"\n")
    L.append("## 四　今译\n")
    L.append(d['yi']+"\n")
    L.append("## 五　章旨\n")
    L.append("**%s**\n" % d['zhang'])
    L.append("## 六　礼义\n")
    for t,z,p in d['li']:
        L.append("**%s**\n" % t)
        L.append("**——%s。**\n" % z)
        L.append(p+"\n")
    L.append("**与今日何干**　"+d['re']+"\n")
    L.append("## 七　分寸与边界\n")
    for x in d['fen']:
        L.append("- **%s**　%s" % (x[0],x[1]))
    L.append("\n## 八　存疑\n")
    for x in d['cun']:
        L.append("- **%s**　%s" % (x[0],x[1]))
    L.append("\n## 九　跨典\n")
    for x in d['kua']:
        L.append("- "+x)
    L.append("\n## 十　双卡\n")
    for hdr,rows in d['card']:
        L.append("| %s |\n|---|" % hdr)
        for r in rows:
            L.append("| %s |" % r)
        L.append("")
    L.append("## 十一　图\n")
    st,fg,nm=d['figs']
    L.append("{{story:%s|图一 · %s}}\n" % (st,st))
    L.append("{{fig:%s|图二 · %s · %s}}" % (fg,nm,fg))
    s="\n".join(L)+"\n"
    pth=os.path.join(OUT,"LJ%d-%s.md"%(d['no'],d['fname']))
    open(pth,"w",encoding="utf-8").write(s)
    return pth
