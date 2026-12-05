#!/usr/bin/env python3
"""用法：python3 en_pages/xmas_ny_check.py <region>（聖誕跨年英文翻譯的骨架與對照；這個檔沒有 page 檔頭，建置不會執行）
- 檔案不存在：建立一份骨架 en_pages/data/xmas-ny-<region>-en.json（_of 已填、英文欄位是空字串），印出要翻的欄位。
- 檔案存在：檢查每一頁、每一項的 _of 是否和中文一致、英文欄位有沒有空的、有沒有殘留中文、有沒有禁用字。"""
import json, hashlib, os, re, sys
REPO = os.environ.get("REPO", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ITEM_TXT = ('name', 'short', 'where', 'hours', 'fee', 'booking', 'note', 'nh')
def h(o):
    return hashlib.sha1(json.dumps(o, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
def item_of(x):
    return h({k: x[k] for k in ITEM_TXT if k in x})
def page_of(P):
    return h({k: v for k, v in P.items() if k != 'path'})
key = sys.argv[1]
Z = json.load(open(f'{REPO}/xmas-ny.json', encoding='utf-8'))['regions'][key]
fn = f'{REPO}/en_pages/data/xmas-ny-{key}-en.json'
if not os.path.exists(fn):
    sk = {'name': '', 'pages': {}, 'items': {}}
    for k, P in Z['pages'].items():
        sk['pages'][k] = {'_of': page_of(P), 'crumb': '', 'navt': '', 'title': '', 'desc': '', 'h1': '',
                          'intro': ['' for _ in P.get('intro', [])], 'picks': ['' for _ in P.get('picks', [])],
                          'faq': [['', ''] for _ in P.get('faq', [])], 'unverified': ['' for _ in P.get('unverified', [])],
                          'related': {r[0]: ['', ''] for r in P.get('related', [])}}
        if P.get('cat_intro'):
            sk['pages'][k]['cat_intro'] = {c: '' for c in P['cat_intro']}
    for x in Z['items']:
        sk['items'][x['name']] = dict({'_of': item_of(x)}, **{k: '' for k in ITEM_TXT if k in x})
    json.dump(sk, open(fn, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('建立骨架', fn); sys.exit(0)
E = json.load(open(fn, encoding='utf-8'))
bad = []
HAN = re.compile(r'[一-鿿]')
FORB = re.compile(r'NT\$|台灣|Taiwan|台幣|Klook|—|——|本頁|本站')
def chk(where, s):
    if not isinstance(s, str) or not s.strip():
        bad.append(f'空的：{where}'); return
    if FORB.search(s): bad.append(f'禁用字：{where}：{s[:60]}')
    t = re.sub(r'<span lang="ja">.*?</span>', '', s)
    if HAN.search(t) and not re.search(r'[぀-ヿ]', t):
        bad.append(f'疑似殘留中文（日文請包 <span lang="ja">）：{where}：{s[:70]}')
if not E.get('name'): bad.append('空的：name')
for k, P in Z['pages'].items():
    EP = E['pages'].get(k)
    if not EP: bad.append(f'少了 pages.{k}'); continue
    if EP.get('_of') != page_of(P): bad.append(f'pages.{k}._of 對不上（中文 {page_of(P)}）')
    for f in ('crumb', 'navt', 'title', 'desc', 'h1'): chk(f'pages.{k}.{f}', EP.get(f))
    for f in ('intro', 'picks', 'unverified'):
        if len(EP.get(f, [])) != len(P.get(f, [])): bad.append(f'pages.{k}.{f} 條數不同')
        for i, s in enumerate(EP.get(f, [])): chk(f'pages.{k}.{f}[{i}]', s)
    if len(EP.get('faq', [])) != len(P.get('faq', [])): bad.append(f'pages.{k}.faq 題數不同')
    for i, (q, a) in enumerate(EP.get('faq', [])): chk(f'pages.{k}.faq[{i}].q', q); chk(f'pages.{k}.faq[{i}].a', a)
    for c in P.get('cat_intro', {}): chk(f'pages.{k}.cat_intro.{c}', EP.get('cat_intro', {}).get(c))
    for r in P.get('related', []):
        t = EP.get('related', {}).get(r[0])
        if not t: bad.append(f'pages.{k}.related 少了 {r[0]}')
        else: chk(f'pages.{k}.related[{r[0]}].title', t[0]); chk(f'pages.{k}.related[{r[0]}].sub', t[1])
for x in Z['items']:
    EX = E['items'].get(x['name'])
    if not EX: bad.append(f'少了 item {x["name"]}'); continue
    if EX.get('_of') != item_of(x): bad.append(f'item {x["name"]} _of 對不上（中文 {item_of(x)}）')
    for f in ITEM_TXT:
        if f in x: chk(f'item {x["name"]}.{f}', EX.get(f))
print(f'{key}：{len(Z["items"])} 項、{len(Z["pages"])} 頁；問題 {len(bad)} 個')
for b in bad[:80]: print(' ', b)
