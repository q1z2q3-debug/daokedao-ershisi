# -*- coding: utf-8 -*-
"""读史·双图画具封装：five（图一 事势五框）／duo（图二 义理两偶）。

用法：
    import sys; sys.path.insert(0, "<repo>/scripts")
    from figlib import five, duo
"""
import sys
sys.path.insert(0, "/home/user/.doubao/agent_mode/workspace/.user_skills/runze-daokedao-yili-fig/scripts")
from figkit import Fig, INK, OCH, BR, LG


def _box(fig, x, y, w, h, name, note):
    fig.rect(x, y, w, h)
    fig.t(x + w / 2, y + 28, name, 16, INK, 'middle')
    fig.t(x + w / 2, y + h - 12, note, 11, BR, 'middle')


def five(key, t, segs, cap, l1, c1, l2, c2, mid, concl):
    fig = Fig(t, key)
    xs = [55, 190, 325, 460, 595]
    for i, (n, note) in enumerate(segs):
        _box(fig, xs[i], 150, 115, 64, n, note)
        if i < 4:
            fig.arr(xs[i] + 115, 182, xs[i + 1] - 2, 182)
    fig.t(380, 122, cap, 13, OCH, 'middle')
    _box(fig, 55, 300, 205, 62, l1, c1)
    _box(fig, 320, 300, 205, 62, l2, c2)
    fig.t(380, 392, mid, 14, BR, 'middle')
    fig.concl(concl)
    fig.save("docs/fig")


def duo(key, t, a1, a2, b1, b2, l, r, mid, concl):
    fig = Fig(t, key)
    fig.rect(60, 118, 270, 104)
    fig.rect(430, 118, 270, 104, stroke=OCH)
    fig.t(195, 152, a1, 16, INK, 'middle')
    fig.t(195, 180, a2, 11, BR, 'middle')
    fig.t(565, 152, b1, 16, OCH, 'middle')
    fig.t(565, 180, b2, 11, BR, 'middle')
    fig.rect(60, 256, 270, 104)
    fig.rect(430, 256, 270, 104, stroke=OCH)
    fig.t(195, 290, l, 15, INK, 'middle')
    fig.t(565, 290, r, 15, OCH, 'middle')
    fig.line(195, 222, 195, 256, BR, 1.0, '4,4')
    fig.line(565, 222, 565, 256, BR, 1.0, '4,4')
    fig.t(380, 392, mid, 14, BR, 'middle')
    fig.concl(concl)
    fig.save("docs/fig")
