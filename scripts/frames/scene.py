# -*- coding: utf-8 -*-
"""故事图场景层：页头、收尾、缩放、器物与手势。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import (t, vs, ln, rc, p, dot, ring, hatch, shade, table, mat, door, wall, steps, shelf,
                 dou, gui, zu, jue, yu, slips, board, ju, zhang, guan, ji, bo, kuai, sealclay, spool,
                 comb, base, save, PAPER, INK, OCH, BR, LG, LINE)

OUT = "/home/user/Doubao/chats/38456306325807874/daokedao-liji/book/story"


LAST = {}


def base(no, title, sub, concl, note="", inset=""):
    LAST[no] = concl
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400">',
         rc(0.5, 0.5, 759, 399, PAPER, BR, 0.9),
         rc(14, 14, 732, 372, "none", LINE, 0.6),
         t(380, 44, title, 13.8)]
    lines = [sub] if len(sub) <= 16 else [sub[:16], sub[16:32]]
    for i, L in enumerate(lines):
        o.append(t(380, 66 + i * 15, L, 8.4, LG))
    if inset:
        o.append(vs(714, 120, inset, 7.4, BR, 15))
    if note:
        o.append(t(380, 92, note, 7.0, LG))
    return o




def put(no, o):
    o = [x for x in o if x]
    o += [ln(250, 372, 510, 372, None, 0.5, LINE), t(380, 356, LAST.get(no, ""), 8.6, INK), "</svg>"]
    open(os.path.join(OUT, "lj%03da-tu1.html" % no), "w", encoding="utf-8").write("\n".join(o))


def wire(no, key=None):
    """把课稿里的图一占位换成 story 引用"""
    import re, glob
    f = glob.glob("book/LJ%03d-*.md" % no)[0]
    s = open(f, encoding="utf-8").read()
    key = key or ("lj%03da-tu1" % no)
    ttl = re.search(r"^# (.+)$", s, re.M).group(1).strip()
    s2 = re.sub(r'<div class="ph">图一[^<]*</div>', "{{story:%s|图一 · %s}}" % (key, ttl), s, count=1)
    if s2 == s:
        print("WARN no placeholder", no)
    open(f, "w", encoding="utf-8").write(s2)


def bowlw(x, y, w=60, s=1.0, notch=0, leaves=0):
    """宽口大器／羹器"""
    o = p("M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" % (x - w / 2, y - 16 * s, x, y + 4 * s, x + w / 2, y - 16 * s), PAPER, INK, 1.1)
    o += ln(x - w / 2, y - 16 * s, x + w / 2, y - 16 * s, None, 1.1, INK)
    # 双耳
    o += p("M%.1f,%.1f q%.1f,%.1f %.1f,%.1f" % (x - w / 2 + 4, y - 14 * s, -7 * s, 3 * s, 2 * s, 7 * s), stroke=INK, sw=0.9)
    o += p("M%.1f,%.1f q%.1f,%.1f %.1f,%.1f" % (x + w / 2 - 4, y - 14 * s, 7 * s, 3 * s, -2 * s, 7 * s), stroke=INK, sw=0.9)
    if notch:
        o += p("M%.1f,%.1f q%.1f,%.1f %.1f,%.1f" % (x - 6, y - 16 * s, 8 * s, 5 * s, 18 * s, 1 * s), stroke=LINE, sw=0.8)
    for i in range(leaves):
        xx = x - 10 + i * 9
        o += p("M%.1f,%.1f q%.1f,%.1f %.1f,0" % (xx, y - 14 * s, 4, -3, 7), stroke=BR, sw=0.8)
    o += hatch(x - w / 2 + 6, y + 6 * s, w - 12, 7, 3)
    return o


def dish(x, y, w=34, s=1.0):
    o = p("M%.1f,%.1f Q%.1f,%.1f %.1f,%.1f" % (x - w / 2, y - 8 * s, x, y + 2 * s, x + w / 2, y - 8 * s), PAPER, INK, 1.0)
    o += ln(x - w / 2, y - 8 * s, x + w / 2, y - 8 * s, None, 1.0, INK)
    return o


def kuai_small(x, y, s=1.0):
    return (rc(x - 15 * s, y - 12 * s, 30 * s, 12 * s, PAPER, BR, 0.9)
            + ln(x - 15 * s, y - 8 * s, x + 15 * s, y - 8 * s, None, 0.4, LINE)
            + hatch(x - 15 * s, y + 1, 30 * s, 6, 4))


def chopsticks(x, y, l=44, s=1.0):
    return (ln(x - l / 2, y, x + l / 2, y - 3, None, 1.4, BR)
            + ln(x - l / 2, y + 3 * s, x + l / 2, y, None, 1.4, BR)
            + dot(x + l / 2, y - 3, 1.6, OCH))


def bi_spoon(x, y, s=1.0):
    o = p("M%.1f,%.1f q%.1f,%.1f %.1f,0 q%.1f,%.1f %.1f,0 Z" % (
        x - 10 * s, y - 4 * s, 4 * s, -8 * s, 10 * s, 5 * s, 8 * s, 10 * s), PAPER, INK, 1.0)
    o += ln(x + 8 * s, y - 7 * s, x + 42 * s, y - 15 * s, None, 1.0, OCH)
    return o


def clot(x, y, s=1.0):
    """一撮（饭粒／肉末／弃饭）"""
    o = []
    for dx, dy, r in [(-5, 0, 1.6), (-1, -2, 1.4), (3, 0, 1.7), (7, -1, 1.2), (1, 2, 1.3)]:
        o.append(dot(x + dx * s, y + dy * s, r * s, INK, 0.55))
    return "".join(o)


def tuan(x, y, s=1.0):
    return (p("M%.1f,%.1f q%.1f,%.1f %.1f,0 q%.1f,%.1f 0,%.1f q%.1f,%.1f %.1f,-%.1f Z" % (
        x - 8 * s, y, 3 * s, -8 * s, 8 * s, 6 * s, 4 * s, 0, 8 * s, -6 * s, 4 * s, -4 * s), PAPER, OCH, 1.0)
        + dot(x - 3 * s, y - 5 * s, 0.9, "none").replace("/>", ' stroke="%s" stroke-width="0.5"/>' % OCH))


def meat_row(x, y, n=3, s=1.0):
    o = []
    for i in range(n):
        o.append(rc(x - 16 * s + i * 11 * s, y - 6 * s, 9 * s, 6 * s, PAPER, OCH, 0.8, 1))
    return "".join(o)


def shoulder(x, y, s=1.0):
    o = p("M%.1f,%.1f q%.1f,%.1f %.1f,0 q%.1f,%.1f 0,%.1f Z" % (
        x - 14 * s, y - 6 * s, 3 * s, -10 * s, 14 * s, 6 * s, 5 * s, 5 * s), PAPER, OCH, 1.0)
    o += ring(x + 10 * s, y - 12 * s, 3.4 * s, 0.8, INK)
    return o


