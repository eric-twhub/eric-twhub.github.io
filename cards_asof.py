# -*- coding: utf-8 -*-
"""cards.json 照某一天的狀態整理：套 _from、拿掉過期的層與已經結束的卡。

規則和 gen.py 的 load_cards() 一樣。圖卡程式直接讀 cards.json 的話，
換檔日之後圖上還會是舊回饋（2027/1/1 有六張卡同一天換），所以一律經過這裡。
要預先產某一天的圖：CARDS_DATE=2027-01-01 python3 make_creditcard_cards.py
"""
import copy, datetime, os, re

_D = re.compile(r'(20\d\d)/(\d{1,2})/(\d{1,2})')


def today():
    v = os.environ.get('CARDS_DATE')
    if v:
        return datetime.date.fromisoformat(v)
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).date()


def asof(d, day=None):
    t = (day or today()).isoformat()
    d = copy.deepcopy(d)
    keep = []
    for c in d.get('cards', []):
        for ch in sorted(c.pop('_from', []), key=lambda x: x['date']):
            if ch['date'] <= t:
                c.update(ch['set'])
        ends = [f'{y}-{int(m):02d}-{int(x):02d}' for y, m, x in _D.findall(c.get('period') or '')]
        if ends and max(ends) < t:
            continue
        for k in ('tiers', 'over_tiers'):
            if c.get(k):
                c[k] = [x for x in c[k] if not x.get('end') or x['end'] >= t]
        keep.append(c)
    d['cards'] = keep
    return d


def ease(c):
    """拿回饋要花多少工夫，越小越省事。回饋金額一樣時用來決定先後。

    2027 年起好幾張卡同樣是 6%，照未四捨五入的小數排會變成
    「刷 ¥10,000 用甲卡、刷到 ¥50,000 要換乙卡」，其實兩張一樣多。
    """
    r = c.get('reg_short') or ''
    if c.get('reg_race'):
        return 3
    if r == '免登錄':
        return 0
    return 1 if '免登錄' in r else 2
