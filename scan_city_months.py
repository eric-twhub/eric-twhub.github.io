# -*- coding: utf-8 -*-
"""各城市逐月最低來回票價（城市頁的「幾月去比較便宜」表）。

主掃描（scan_all.py）只抓本月與下個月，用途是列出今天能訂的便宜票；
城市頁需要的是往後一年每個月大概多少。這裡用 /v1/prices/monthly，
一組「出發地→航點」一次就回傳每個月最便宜的一張來回票，
33 城 × 4 個出發地約 150 次呼叫，不拖慢每日更新。

這支 API 是票價資料庫的快取：最近有人搜過、資料庫收到報價的月份才有數字。
冷門航點、遠月常常是空的，頁面上照實寫「沒有報價」，不推估。

用法：python3 scan_city_months.py
輸出：/tmp/scan_city_months.json（gen.py 讀不到時沿用 repo 裡的 fares-city-months.json）
"""
import json, os, datetime, urllib.request, urllib.parse, time

# 台北用城市代碼 TPE，桃園、松山兩個機場都算進去
ORIGINS = ['TPE', 'RMQ', 'KHH', 'TNN']

# 和 gen.py 的 CITIES 同一份航點代碼（只取代碼，不 import gen.py：它一跑就建全站）
CITY_CODES = {
    'tokyo': ['TYO'], 'osaka': ['OSA'], 'okinawa': ['OKA'], 'fukuoka': ['FUK'],
    'nagoya': ['NGO'], 'sapporo': ['SPK'], 'sendai': ['SDJ'], 'hakodate': ['HKD'],
    'kobe': ['UKB'], 'kanazawa': ['KMQ'], 'toyama': ['TOY'], 'niigata': ['KIJ'],
    'shizuoka': ['FSZ'], 'hiroshima': ['HIJ'], 'okayama': ['OKJ'], 'yonago': ['YGJ'],
    'takamatsu': ['TAK'], 'matsuyama': ['MYJ'], 'kochi': ['KCZ'], 'kitakyushu': ['KKJ'],
    'saga': ['HSG'], 'kumamoto': ['KMJ'], 'oita': ['OIT'], 'miyazaki': ['KMI'],
    'kagoshima': ['KOJ'], 'nagasaki': ['NGS'], 'ishigaki': ['ISG'],
    'miyakojima': ['MMY', 'SHI'], 'akita': ['AXT'], 'aomori': ['AOJ'],
    'morioka': ['HNA'], 'fukushima': ['FKS'], 'wakkanai': ['WKJ'],
}


def _token():
    t = os.environ.get('TRAVELPAYOUTS_TOKEN')
    if t:
        return t.strip()
    try:
        for l in open('.env', encoding='utf-8'):
            if l.startswith('TRAVELPAYOUTS_TOKEN='):
                return l.split('=', 1)[1].strip()
    except FileNotFoundError:
        pass
    raise SystemExit('找不到 TRAVELPAYOUTS_TOKEN（環境變數或 .env 皆無）')


TOK = _token()


FAILED = []


def get(**p):
    """被限流（429）時等一下再試。第一版把錯誤吞掉，跑到熊本之後的 17 城全部變 0 個月，
    看起來像「沒有報價」，其實是被擋。重試三次還是失敗就記下來，結尾印出。"""
    p['token'] = TOK
    p['currency'] = 'twd'
    url = 'https://api.travelpayouts.com/v1/prices/monthly?' + urllib.parse.urlencode(p)
    for wait in (0, 5, 20, 60):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(url, timeout=25) as r:
                j = json.loads(r.read().decode())
                if j.get('success'):
                    return j.get('data') or {}
        except Exception:
            pass
    FAILED.append(f"{p['origin']}-{p['destination']}")
    return {}


this_month = datetime.date.today().strftime('%Y-%m')
out, calls = {}, 0
for slug, codes in CITY_CODES.items():
    best = {}
    for o in ORIGINS:
        for d in codes:
            for m, x in get(origin=o, destination=d).items():
                p = x.get('price')
                dep, ret = (x.get('departure_at') or '')[:10], (x.get('return_at') or '')[:10]
                # 只收來回、而且出發日真的落在那個月的；過去的月份不收
                if not p or not ret or dep[:7] != m or m < this_month:
                    continue
                if m not in best or p < best[m]['price']:
                    best[m] = {'price': p, 'o': o, 'd': d, 'dep': dep, 'ret': ret,
                               'tr': x.get('transfers') or 0, 'air': x.get('airline') or ''}
            calls += 1
            time.sleep(0.6)
    out[slug] = dict(sorted(best.items()))
    print(f'{slug:<12} {len(best):>2} 個月', flush=True)

doc = {'generated': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
       'origins': ORIGINS, 'cities': out}
json.dump(doc, open('/tmp/scan_city_months.json', 'w'), ensure_ascii=False)
print(f'\n共 {calls} 次呼叫，{sum(len(v) for v in out.values())} 個「城市×月份」有報價')
if FAILED:
    print(f'⚠ {len(FAILED)} 組重試後仍失敗（不是沒有報價）：{"、".join(FAILED)}')
    doc['failed'] = FAILED
    json.dump(doc, open('/tmp/scan_city_months.json', 'w'), ensure_ascii=False)
