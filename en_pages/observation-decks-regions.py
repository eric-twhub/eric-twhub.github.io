# page: /kyushu/observation-decks/ | Kyushu observation decks: hours and prices, paid and free | Observation decks and towers
# page: /fukuoka/observation-decks/ | Fukuoka observation decks: Fukuoka Tower, ACROS and free city views | Observation decks and towers
# page: /kitakyushu/observation-decks/ | Kitakyushu observation decks: Mt. Sarakura, Kokura Castle, Mojiko | Observation decks and towers
# page: /nagasaki/observation-decks/ | Nagasaki night views: Mt. Inasa and free city hall decks | Observation decks and towers
# page: /kumamoto/observation-decks/ | Kumamoto observation decks: Kumamoto Castle, city hall and Aso | Observation decks and towers
# page: /kagoshima/observation-decks/ | Kagoshima observation decks: where to see Sakurajima | Observation decks and towers
# page: /beppu/observation-decks/ | Beppu and Oita observation decks: steam views and Mt. Tsurumi | Observation decks and towers
# ---- 上面是九州（DK）。DT1 的頁面登記加在這行下面 ----
# page: /kansai/observation-decks/ | Kansai observation decks: Osaka, Kyoto, Kobe, Nara, Himeji and Wakayama | Observation decks and towers
# page: /osaka/observation-decks/ | Osaka observation decks: Umeda Sky Building, HARUKAS 300, Tsutenkaku | Observation decks and towers
# page: /kobe/observation-decks/ | Kobe observation decks: Port Tower, Mt. Maya, Mt. Rokko and City Hall | Observation decks and towers
# page: /kyoto/observation-decks/ | Kyoto observation decks: Kyoto Tower, Shogunzuka and Amanohashidate | Observation decks and towers
# page: /hokkaido/observation-decks/ | Hokkaido observation decks: hours, prices and winter closures | Observation decks and towers
# page: /sapporo/observation-decks/ | Sapporo observation decks: TV Tower, JR Tower T38, Mt. Moiwa, nORIA | Observation decks and towers
# page: /hakodate/observation-decks/ | Hakodate observation decks: Mt. Hakodate, Goryokaku Tower and free viewpoints | Observation decks and towers
# ---- DT2 的頁面登記加在這行下面 ----
# page: /kanto/observation-decks/ | Greater Tokyo observation decks: Yokohama, Enoshima, Chiba and Choshi in one table | Observation decks and towers
# page: /yokohama/observation-decks/ | Yokohama observation decks: Marine Tower, Cosmo Clock 21, Osanbashi Pier | Observation decks and towers
# page: /kitakanto/observation-decks/ | North Kanto observation decks: Gunma Prefectural Office, Mt. Tsukuba, Nikko | Observation decks and towers
# page: /koshin/observation-decks/ | Fuji Five Lakes, Matsumoto and Nagano observation decks: Arakurayama, Kawaguchiko Ropeway, Matsumoto Castle | Observation decks and towers
# page: /shizuoka/observation-decks/ | Shizuoka observation decks: Nihondaira Yume Terrace, Atami Castle, Mishima Skywalk | Observation decks and towers
# page: /nagoya/observation-decks/ | Nagoya observation decks: MIRAI TOWER, Midland Square, Inuyama Castle | Observation decks and towers
# page: /kanazawa/observation-decks/ | Kanazawa observation decks: Kenrokuen, Ishikawa Prefectural Office, Shinhotaka Ropeway | Observation decks and towers
# ---- DT3 的頁面登記加在這行下面 ----
# page: /sendai/observation-decks/ | Sendai observation decks: AER, SS30, Matsushima, Yamadera and Zao | Observation decks and towers
# page: /tohoku/observation-decks/ | Tohoku observation decks: Aomori, Akita, Hachinohe, Morioka and Fukushima | Observation decks and towers
# page: /niigata/observation-decks/ | Niigata observation decks: Toki Messe, Mediaship and Mt. Yahiko | Observation decks and towers
# page: /hiroshima/observation-decks/ | Hiroshima observation decks: Orizuru Tower, Miyajima, Onomichi and Iwakuni | Observation decks and towers
# page: /yamaguchi/observation-decks/ | Yamaguchi observation decks: Kaikyo Yume Tower, Tsunoshima and Akiyoshidai | Observation decks and towers
# page: /sanin/observation-decks/ | San'in observation decks: Tottori Sand Dunes, Matsue Castle and Sakaiminato | Observation decks and towers
# page: /shikoku/observation-decks/ | Shikoku and Okayama observation decks: Takamatsu, Naruto, Matsuyama and Kochi | Observation decks and towers
# page: /okinawa/observation-decks/ | Okinawa observation decks: Shurijo, castle ruins, capes and Kouri Island | Observation decks and towers
# page: /sakishima/observation-decks/ | Ishigaki and Miyako observation decks: viewpoints you can reach by bus or boat | Observation decks and towers
#
# 各地區觀景台頁（東京以外）的英文版共用這個產生器。英文字全部在 en_pages/decks/*.json（一個中文 *-decks.json 對一個英文檔），
# 這個檔只有程式：頁面要不要產生，看上面的 # page: 登記；登記了、英文檔裡也有那一頁（pages 裡的中文網址）才寫。
# 每天的時間與票價不另外算：拿中文區塊登記在 OBS 的 cell(d)（_ky_hours／_kd_hours 那些）算出來的中文字串，
# 用 _eod_tr 換成英文（英文檔的 cells 整句對照、phrases 片段對照，加上這裡的通用規則）；換不掉的寫 Check the official site 並列進待更新。
# 雜湊（中文改了印「英文版待更新」，英文先照舊出）：
#   英文檔 _of ＝ 中文 json 去掉 _ 開頭、checked、paid／free／cafe 以外的欄位（free_intro、unverified…）
#   decks.<key>._of ＝ 中文 json 那一筆＋deck-nearby.json 同地區同 key 的清單
#   pages.<網址>._of ＝ gen.py 裡那一頁中文文字所在的程式段落（城市頁是 _OBS_CITY 那一筆，區域頁見 _EOD_HUB_SRC），
#   因為很多中文段落會依今天日期增減句子，拿算出來的文字算雜湊每天都會變，所以改算原始碼。
# 英文頁沒有台幣、沒有 Klook；KKday 只放中文 json 那一筆本來就有的商品（英文商品頁，英文名在英文檔的 kk）。
# 插圖是中文頁同一批 SVG，中文 aria-label 換成 aria-hidden。
# 翻譯員：設 EOD_SKELETON=<資料夾> 跑試建，會在那個資料夾寫出每個地區的英文檔骨架（中文原文放在 _zh、雜湊已算好）。
if 'OBS' in globals() and OBS and '_OBS_CITY' in globals() and '_ob_cell' in globals():
    _EOD_DIR = 'en_pages/decks'
    _EOD_SELF = 'en_pages/observation-decks-regions.py'
    _EOD_CJK = re.compile(r'[　-ヿ㐀-鿿＀-￯]')
    _eod_e = html.escape

    def _eod_h(x):
        return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]

    def _eod_todo(m):
        _en_todo.append('觀景台英文：' + m)

    # 中文 json → gen.py 裡讀進來的那份（執行時會補欄位，例如 HARUKAS、函館山纜車），沒列的從 _OBC 找
    _EOD_LIVE = {'kyushu-decks.json': 'KY', 'kansai-decks.json': 'KD', 'hokkaido-decks.json': 'HK',
                 'kyoto-decks.json': 'KT', 'kanto-decks.json': 'KN', 'tokyo-decks.json': 'TD'}
    # 區域頁的中文文字在 gen.py 哪一段（從含第一個字串的那一行到含第二個字串的那一行）
    _EOD_HUB_SRC = {
        '/kyushu/observation-decks/': ('    ky_faq = [', "pages.append(('/kyushu/observation-decks/'"),
        '/kansai/observation-decks/': ('kd_faq = [', "pages.append(('/kansai/observation-decks/'"),
        '/hokkaido/observation-decks/': ('# ---- 北海道懶人包', "srcs=[(r['name'], next(e['src'] for e in HK["),
        '/kanto/observation-decks/': ('# ---- 首都圈懶人包', "srcs=[(r['name'], next(e['src'] for e in KN["),
    }
    _EOD_HUB_RECS = {'/hokkaido/observation-decks/': '_hk_recs', '/kanto/observation-decks/': '_kn_all'}
    # 城市名、氣象廳地區名（日落與天氣預報連結用）；各英文檔的 places 可以補或蓋掉
    _EOD_PLACES = {
        '東京': 'Tokyo', '大阪': 'Osaka', '神戶': 'Kobe', '兵庫': 'Hyogo', '福岡': 'Fukuoka', '北九州': 'Kitakyushu', '長崎': 'Nagasaki',
        '札幌': 'Sapporo', '函館': 'Hakodate', '京都': 'Kyoto', '橫濱': 'Yokohama', '神奈川': 'Kanagawa', '名古屋': 'Nagoya', '愛知': 'Aichi',
        '仙台': 'Sendai', '宮城': 'Miyagi', '廣島': 'Hiroshima', '那霸': 'Naha', '沖繩本島': 'Okinawa Main Island', '金澤': 'Kanazawa',
        '石川': 'Ishikawa', '靜岡': 'Shizuoka', '青森': 'Aomori', '秋田': 'Akita', '岩手': 'Iwate', '福島': 'Fukushima', '新潟': 'Niigata',
        '松江': 'Matsue', '鳥取': 'Tottori', '島根': 'Shimane', '石垣': 'Ishigaki', '八重山': 'Yaeyama', '宮古島': 'Miyakojima',
        '熊本': 'Kumamoto', '鹿兒島': 'Kagoshima', '別府': 'Beppu', '大分': 'Oita', '高松': 'Takamatsu', '香川': 'Kagawa', '德島': 'Tokushima',
        '愛媛': 'Ehime', '高知': 'Kochi', '岡山': 'Okayama', '甲府': 'Kofu', '山梨': 'Yamanashi', '長野': 'Nagano', '前橋': 'Maebashi',
        '群馬': 'Gunma', '栃木': 'Tochigi', '茨城': 'Ibaraki', '下關': 'Shimonoseki', '山口': 'Yamaguchi', '岐阜': 'Gifu', '三重': 'Mie',
        '佐世保': 'Sasebo', '雲仙': 'Unzen', '佐賀': 'Saga', '唐津': 'Karatsu', '阿蘇': 'Aso', '宮崎': 'Miyazaki', '奄美': 'Amami',
        '屋久島': 'Yakushima',
    }
    # 時間、票價字串的通用片段（各英文檔的 phrases 會先比對，長的先換）
    _EOD_EXACT = {
        '免費': 'Free', '官網沒寫': 'Not stated', '休館': 'Closed', '休園': 'Closed', '休': 'Closed', '全館休': 'Building closed',
        '官網還沒公布': 'Not announced yet', '以官網為準': 'Check the official site', '整修關閉': 'Closed for renovation',
        '臨時休館': 'Temporarily closed', '纜車公休': 'Cable car closed (regular day off)', '纜車檢修停駛': 'Cable car suspended for maintenance',
        '纜車停駛檢修': 'Cable car suspended for maintenance', '冬季封山': 'Closed for winter', '24 小時': '24 hours', '自由參觀': 'Open access',
    }
    _EOD_PH = [
        ('（年末年始以官網為準）', ' (New Year: check the official site)'), ('；年末年始以官網為準）', '; New Year: check the official site)'),
        ('年末年始以官網為準', 'New Year: check the official site'), ('以官網為準', 'check the official site'),
        ('最後入場 ', 'last entry '), ('最後入館 ', 'last entry '), ('24 小時', '24 hours'), ('官網沒寫', 'not stated'),
        ('週六日與假日 ', 'Weekends and holidays '), ('週末假日 ', 'Weekends and holidays '), ('平日 ', 'Weekdays '),
        ('（', ' ('), ('）', ')'), ('；', '; '), ('、', ', '), ('，', ', '),
    ]
    _EOD_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _eod_md(d):
        return f'{_EOD_WD[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _eod_m(d):
        return f'{_EN_MON[d.month - 1]} {d.day}'

    def _eod_ymd(iso):
        d = datetime.date.fromisoformat(iso)
        return f'{_EN_MON[d.month - 1]} {d.day}, {d.year}'

    def _eod_and(xs):
        xs = list(xs)
        return '' if not xs else xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]

    # ---- 讀英文檔 ----
    _EOD_FILES = {}     # 檔名 → 英文檔內容（加 _file、_live）
    _EOD_DECK = {}      # (地區, key) → (英文那一筆, 英文檔)
    _EOD_PAGE = {}      # 中文網址 → (英文頁設定, 英文檔)

    def _eod_live(zj):
        g = _EOD_LIVE.get(zj)
        if g:
            return globals().get(g) if isinstance(globals().get(g), dict) and 'paid' in globals().get(g) else None
        return (globals().get('_OBC') or {}).get(zj[:-len('-decks.json')]) if zj.endswith('-decks.json') else None

    def _eod_entries(d):
        return (d.get('paid') or []) + (d.get('free') or []) + (d.get('cafe') or [])

    for _eod_f in sorted(glob.glob(_EOD_DIR + '/*.json')):
        _eod_n = os.path.basename(_eod_f)
        if _eod_n.startswith('_'):
            continue
        try:
            _eod_F = json.load(open(_eod_f, encoding='utf-8'))
            assert isinstance(_eod_F, dict) and _eod_F.get('region') and _eod_F.get('zh_json'), '少了 region 或 zh_json'
            assert isinstance(_eod_F.get('decks', {}), dict) and isinstance(_eod_F.get('pages', {}), dict), 'decks／pages 要是物件'
        except Exception as _eod_x:
            _eod_todo(f'{_eod_f} 讀不進來（{_eod_x}），這個檔的頁面這次不產生')
            continue
        _eod_F['_file'] = _eod_f
        _eod_F['_live'] = _eod_live(_eod_F['zh_json'])
        _EOD_FILES[_eod_n] = _eod_F
        if os.path.exists(_eod_F['zh_json']):
            _eod_disk = json.load(open(_eod_F['zh_json'], encoding='utf-8'))
            _eod_rh = _eod_h({k: v for k, v in _eod_disk.items()
                              if not k.startswith('_') and k not in ('checked', 'paid', 'free', 'cafe')})
            if _eod_rh != _eod_F.get('_of'):
                _eod_todo(f'{_eod_F["zh_json"]} 的 free_intro／unverified 等欄位改過（新雜湊 {_eod_rh}），對照英文後改 {_eod_f} 的 _of')
            _eod_nb = (DNB.get(_eod_F['region']) or {}) if 'DNB' in globals() else {}
            for _eod_z in _eod_entries(_eod_disk):
                _eod_x = _eod_F.get('decks', {}).get(_eod_z['key'])
                if not _eod_x:
                    continue
                _eod_dh = _eod_h({'deck': _eod_z, 'nearby': _eod_nb.get(_eod_z['key']) or []})
                if _eod_dh != _eod_x.get('_of'):
                    _eod_todo(f'{_eod_F["zh_json"]} 的「{_eod_z["key"]}」改過（新雜湊 {_eod_dh}），對照英文後改 {_eod_f} 的 decks.{_eod_z["key"]}._of')
        else:
            _eod_todo(f'{_eod_f} 對應的 {_eod_F["zh_json"]} 不存在')
        for _eod_k, _eod_x in _eod_F.get('decks', {}).items():
            _EOD_DECK[(_eod_F['region'], _eod_k)] = (_eod_x, _eod_F)
        for _eod_u, _eod_p in _eod_F.get('pages', {}).items():
            _EOD_PAGE[_eod_u] = (_eod_p, _eod_F)

    def _eod_zh(r):
        """OBS 那一筆在中文 json（執行時那份）裡的原始資料"""
        F = _EOD_DECK.get((r['region'], r['key']), (None, None))[1]
        return next((e for e in _eod_entries((F or {}).get('_live') or {}) if e.get('key') == r['key']), {})

    # ---- 時間、票價字串 → 英文 ----
    _eod_tr_cache = {}

    def _eod_tr(s, F, quiet=False):
        """中文頁算出來的時間、票價、特別營業字串 → 英文；換不掉回傳 None（並列進待更新）"""
        if s is None or s == '':
            return s
        k = (s, F['_file'] if F else '')
        if k in _eod_tr_cache:
            return _eod_tr_cache[k]
        cells = (F or {}).get('cells') or {}
        if cells.get(s):
            t = cells[s]
        elif s in cells:
            t = None        # 骨架留空沒填
            if not quiet:
                _eod_todo(f'{F["_file"] if F else "?"} 的 cells「{s}」還沒填英文')
            _eod_tr_cache[k] = t
            return t
        elif s in _EOD_EXACT:
            t = _EOD_EXACT[s]
        else:
            t = s
            for a, b in sorted([tuple(x) for x in (F or {}).get('phrases') or []] + _EOD_PH, key=lambda x: -len(x[0])):
                t = t.replace(a, b)
            t = re.sub(r'(\d{1,2}:\d{2}) ?[～〜] ?翌 ?(\d{1,2}:\d{2})', r'\1–\2 (next day)', t)
            t = re.sub(r'(\d{1,2}:\d{2}) ?[～〜–] ?(\d{1,2}:\d{2})', r'\1–\2', t)
            t = re.sub(r'([\d,]+) ?円(起)?', lambda m: ('from ' if m.group(2) else '') + '¥' + m.group(1), t)
            t = re.sub(r'\s+', ' ', t).replace('( ', '(').replace(' )', ')').strip()
            if t[:1].islower():
                t = t[0].upper() + t[1:]
        if _EOD_CJK.search(t or ''):
            if not quiet:
                _eod_todo(f'{F["_file"] if F else "?"} 的 cells／phrases 少了「{s}」')
            t = None
        _eod_tr_cache[k] = t
        return t

    def _eod_cell(r, d):
        """(英文時間, 英文票價)；換不掉的寫 Check the official site"""
        F = _EOD_DECK.get((r['region'], r['key']), (None, None))[1]
        h, p = _ob_cell(r, d)
        return (_eod_tr(h, F) or 'Check the official site', _eod_tr(p, F) or 'Check the official site')

    # ---- 插圖：同一批 SVG，中文 aria-label 換成 aria-hidden ----
    def _eod_ill(path, cls='ill sp'):
        p = os.path.join('illust', path + '.svg')
        if not os.path.exists(p):
            return ''
        s = re.sub(r'\s*role="img"\s*aria-label="[^"]*"', ' aria-hidden="true"', open(p, encoding='utf-8').read(), count=1)
        return '' if _EOD_CJK.search(s) else f'<div class="{cls}">{s}</div>'

    def _eod_place(z, F=None):
        return ((F or {}).get('places') or {}).get(z) or _EOD_PLACES.get(z)

    # ---- 文字範本：{n}、{link:/中文網址/|字}…（說明在 DECK_TRANSLATE.md） ----
    _EOD_TPL = re.compile(r'\{([a-z_]+)(?::([^{}]*))?\}')

    def _eod_fill(s, cx, as_html=True):
        """把範本換成文字；有一個換出空字串或不認得，回傳 None（那一項整句不放）"""
        bad = []

        def one(m):
            f, a = m.group(1), m.group(2) or ''
            v = None
            try:
                v = _eod_fn(f, a, cx, as_html)
            except Exception as x:
                _eod_todo(f'{cx["url"]} 的範本 {{{f}:{a}}} 算不出來（{x}）')
            if not v:
                bad.append(f)
                return ''
            return v if (f == 'link' and as_html) else (_eod_e(v) if as_html else v)
        t = _EOD_TPL.sub(one, s)
        return None if bad else t

    def _eod_spec(cx, key):
        r = next((r for r in cx['recs'] if r['key'] == key), None) or next((r for r in OBS if r['key'] == key), None)
        return r, (_eod_zh(r) if r else {})

    def _eod_fn(f, a, cx, as_html):
        sec = cx['sec']
        if f == 'n':
            return str(len(cx['recs']))
        if f in ('n_paid', 'n_free', 'n_cafe'):
            return str(len(cx[f[2:]]))
        if f == 'n_region':
            return str(sum(1 for r in cx['recs'] if r['region'] == a))
        if f in ('names_free', 'names_unstated'):
            want = '免費' if f == 'names_free' else '官網沒寫'
            return _eod_and(cx['x'][id(r)]['short'] for r in cx['free'] if _ob_cell(r, _ob_today)[1] == want)
        if f == 'names_region':
            rg, _, k = a.partition(':')
            rs = [r for r in cx['recs'] if r['region'] == rg and id(r) in cx['x']]
            return ', '.join(cx['x'][id(r)]['short'] for r in rs[:int(k) if k else None])
        if f == 'names_today':
            return _eod_and(cx['x'][id(r)]['short'] for r in cx['recs'] if id(r) in cx['x'] and a in _ob_cell(r, _ob_today)[0])
        if f in ('range', 'dates', 'first', 'count', 'closed_dates'):
            key, _, sub = a.partition(':')
            r, e = _eod_spec(cx, key)
            if f == 'closed_dates':
                ds = sorted(datetime.date.fromisoformat(k) for k in (e.get('closed_dates') or []) if k >= _ob_today.isoformat())
            else:
                ds = sorted(datetime.date.fromisoformat(k) for k, v in (e.get('special') or {}).items()
                            if k >= _ob_today.isoformat() and sub in v)
            if not ds:
                return ''
            if f == 'range':
                return _eod_m(ds[0]) + (f' to {_eod_m(ds[-1])}' if ds[-1] != ds[0] else '')
            if f == 'first':
                return _eod_m(ds[0])
            if f == 'count':
                return str(len(ds))
            return _eod_and(_eod_m(d) for d in ds)
        if f in ('hours', 'price'):
            r, e = _eod_spec(cx, a)
            return _eod_cell(r, _ob_today)[0 if f == 'hours' else 1] if r else ''
        if f == 'days':
            key, _, val = a.partition(':')
            r, e = _eod_spec(cx, key)
            return str(sum(1 for d in _ob_days if _ob_cell(r, d)[0] == val)) if r else ''
        if f == 'field':
            key, _, fld = a.partition(':')
            r, e = _eod_spec(cx, key)
            x = _EOD_DECK.get((r['region'], key), ({}, None))[0] if r else {}
            return x.get(fld, '')
        if f == 'kd_pass':
            if '_kd_pass' not in globals():
                return ''
            r, e = _eod_spec(cx, a)
            z = _kd_pass(a)
            return (_eod_tr(z, _EOD_DECK.get((r['region'], a), (None, None))[1]) or '') if z and r else ''
        if f == 'link':
            u, _, t = a.partition('|')
            en = EN_PAGES.get(u)
            if not en:
                return ''
            return f'<a href="{U(en)}">{_eod_e(t)}</a>' if as_html else t
        if f == 'last_day':
            return _eod_md(_ob_days[-1])
        if f == 'today':
            return _eod_m(_ob_today)
        if f == 'checked':
            return _eod_ymd(cx['F']['_live']['checked']) if cx['F'].get('_live', {}).get('checked') else ''
        raise ValueError('不認得的範本')

    def _eod_items(xs, cx, as_html=True):
        """清單裡每一項：字串，或 {text, alt, from, until}，或 {dated: [[到哪天, 字], …], lead, join, tail, alt}。
        不在 from～until 期間、dated 全部過期、或範本換出空字串時，改用 alt；沒有 alt 就整項不放。"""
        out = []
        iso = _ob_today.isoformat()
        for it in xs or []:
            if isinstance(it, str):
                it = {'text': it}
            if not isinstance(it, dict):
                continue
            t = None
            if (it.get('from') and iso < it['from']) or (it.get('until') and iso > it['until']):
                pass    # 不在期間內：有 alt 用 alt，沒有就不放
            elif 'dated' in it:
                ok = [s for u, s in it['dated'] if iso <= u]
                if ok:
                    t = _eod_fill(it.get('lead', '') + it.get('join', '; ').join(ok) + it.get('tail', ''), cx, as_html)
            else:
                t = _eod_fill(it.get('text', ''), cx, as_html)
            if t is None and it.get('alt'):
                t = _eod_fill(it['alt'], cx, as_html)
            if t:
                out.append(t)
        return out

    def _eod_one(s, cx, as_html=True):
        r = _eod_items([s] if s else [], cx, as_html)
        return r[0] if r else ''

    # ---- 每一處的段落 ----
    def _eod_lk(src, q):
        _m = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(q)
        return (f'<p class="lk"><a href="{_eod_e(_m)}" target="_blank" rel="nofollow noopener">Map</a>'
                f'<a href="{_eod_e(src)}" target="_blank" rel="nofollow noopener">Official site</a></p>')

    def _eod_val(x, e, fld, F):
        v = x.get(fld, '')
        if v == '@live':
            v = _eod_tr(e.get(fld, ''), F) or 'Check the official site'
        return v

    def _eod_sp(e, F, paid):
        """特別營業：同一句的日期合在一起，連續的寫成區間（同中文頁 _ky_sp）"""
        iso0 = _ob_today.isoformat()
        grp = {}
        for k, v in sorted((e.get('special') or {}).items()):
            if k >= iso0:
                grp.setdefault(v, []).append(datetime.date.fromisoformat(k))
        out = []
        for v, ds in grp.items():
            t = _eod_tr(v, F)
            if not t:
                continue
            runs = [[ds[0], ds[0]]]
            for d in ds[1:]:
                if (d - runs[-1][1]).days == 1:
                    runs[-1][1] = d
                else:
                    runs.append([d, d])
            out.append((ds[0], ', '.join(_eod_m(a) + (f' to {_eod_m(b)}' if b != a else '') for a, b in runs) + ': ' + t))
        for a, b, v in e.get('hours_dates') or []:
            if b >= iso0:
                t = _eod_tr(v, F)
                if t:
                    a, b = datetime.date.fromisoformat(a), datetime.date.fromisoformat(b)
                    out.append((a, f'{_eod_m(a)} to {_eod_m(b)}: {t}'))
        s = '; '.join(t for _, t in sorted(out, key=lambda z: z[0]))
        if paid and e.get('md_special'):
            md = []
            for m, v in e['md_special'].items():
                t = _eod_tr(v, F)
                if t:
                    md.append(f'{_EN_MON[int(m[:2]) - 1]} {int(m[3:])}: {t}')
            s = '; '.join(([s] if s else []) + md)
        return s

    def _eod_nearby(r, x):
        its = ((DNB.get(r['region']) or {}).get(r['key']) or []) if 'DNB' in globals() else []
        out = []
        for it in its:
            n = (x.get('nearby') or {}).get(it['name'])
            if not n:
                _eod_todo(f'{r["region"]}「{r["key"]}」的附近順便去「{it["name"]}」沒有英文')
                continue
            en = EN_PAGES.get(it.get('page') or '')
            if en:
                a = f'<a href="{U(en)}">{_eod_e(n[0])}</a>'
            else:
                _m = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(it.get('ja') or it['name'])
                a = f'<a href="{_eod_e(_m)}" target="_blank" rel="nofollow noopener">{_eod_e(n[0])}</a>'
            out.append(f'<li>{a}' + (f'<s>: {_eod_e(n[1])}</s>' if len(n) > 1 and n[1] else '') + '</li>')
        return f'<div class="nby"><b>Nearby</b><ul>{"".join(out)}</ul></div>' if out else ''

    def _eod_sec(r, x, F, cx):
        e = _eod_zh(r)
        kind = 'cafe' if r.get('cafe') else 'free' if r['free'] else 'paid'
        ill = e.get('ill') or ''
        path = ('sp/' + ill[3:]) if ill.startswith('../') else \
            f'sp/{e.get("_ill_dir") or F.get("ill_dir") or F["zh_json"].replace("-decks.json", "-observation-decks")}/{ill}'
        city = _eod_place(r['city'], F) or ''
        loc = ', '.join(z for z in (city, x.get('area', '')) if z)
        sp = x.get('sat_text') or _eod_sp(e, F, kind == 'paid')
        V = lambda f: _eod_e(_eod_val(x, e, f, F))
        if kind == 'paid':
            ps = _eod_fn('kd_pass', r['key'], cx, False) if (r['region'] == '關西' and '_kd_pass' in globals()) else ''
            rows = [('Floor', V('floor')), ('Hours', V('hours')), ('Last entry', V('last')), ('Special hours', _eod_e(sp)),
                    ('Closed', V('closed')), ('Price', V('price_detail')),
                    ('Osaka Amazing Pass', _eod_e(ps) + (f' ({_eod_fill("{link:/osaka/amazing-pass/|what the pass covers}", cx)})'
                                                          if ps and EN_PAGES.get('/osaka/amazing-pass/') else '') if ps else ''),
                    ('Booking', V('book')), ('Getting there', V('station'))]
        else:
            rows = ([('Floor', V('floor'))] if kind == 'cafe' else []) + [
                    ('Hours', V('hours')), ('Special notices', _eod_e(sp)), ('Closed', V('closed')),
                    ('To go up' if kind == 'cafe' else 'Entry', V('cond')), ('Getting there', V('station'))]
        memo = (f'<div class="memo"><b class="mt">{_eod_e(x["short"])}</b><dl>'
                + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in rows if v)
                + '</dl>' + _eod_lk(e.get('src', ''), e.get('map') or e.get('name', '')) + '</div>')
        more = _eod_one(x.get('more'), cx)
        return (f'<section class="spot" id="{r["key"]}">{_eod_ill(path)}<div>'
                f'<h3>{_eod_e(x["name"])}' + (f'<small> · {_eod_e(loc)}</small>' if loc else '') + '</h3>'
                f'<p class="ap">{_eod_e(x.get("desc", ""))}</p>{memo}'
                + (f'<p class="ap">{more}</p>' if more else '')
                + _eod_nearby(r, x) + '</div></section>')

    # ---- 日期選擇的 CSS 與 JS（同中文頁，標籤換英文） ----
    _EOD_CSS = ('<style>'
      '.tdpk{border:2px dashed var(--edge);border-radius:14px;padding:12px 14px;margin:10px 0 14px;background:var(--paper)}'
      '.tdpk>b{color:var(--ink);font-size:1.02rem}'
      '.tdch{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}'
      '.tdch button{font:inherit;font-size:.88rem;padding:5px 10px;border:1.5px solid var(--edge);border-radius:999px;'
      'background:var(--card);color:var(--ink);cursor:pointer}'
      '.tdch button.on{background:#c2410c;border-color:#c2410c;color:#fff;font-weight:700}'
      '.tdmore{display:flex;align-items:center;gap:8px;font-size:.9rem;flex-wrap:wrap}'
      '.tdmore input{font:inherit;font-size:16px;padding:5px 8px;border:1.5px solid var(--edge);border-radius:8px;background:var(--card)}'
      '.tdpk .disc{margin:8px 0 0}'
      '#tdtb td:last-child{white-space:nowrap}#tdtb td:nth-child(2){white-space:normal}'
      '#tdtb small{color:var(--dim);font-size:.8em}'
      '@media(max-width:600px){#tdtb thead{display:none}#tdtb table,#tdtb tbody,#tdtb tr,#tdtb td{display:block;width:auto}#tdtb tr{border:1px solid var(--line);border-radius:10px;margin:0 0 10px;padding:8px 12px;background:var(--card)}#tdtb td{border:0;padding:2px 0;white-space:normal}#tdtb td:first-child{font-weight:700;font-size:1.02rem}#tdtb td:nth-child(2)::before{content:"Nearest station: ";color:var(--dim);font-size:.8rem}#tdtb td:nth-child(3)::before{content:"Open: ";color:var(--dim);font-size:.8rem}#tdtb td:nth-child(4)::before{content:"Adult: ";color:var(--dim);font-size:.8rem;font-weight:400}}'
      '</style>')

    def _eod_js(data):
        return ('<script>(function(){var D=' + json.dumps(data, ensure_ascii=False, separators=(',', ':'))
          + ';var pk=document.getElementById("tdpk");if(!pk)return;'
          'var t=new Date(Date.now()+324e5).toISOString().slice(0,10);'
          'var ks=Object.keys(D).sort().filter(function(k){return k>=t});if(!ks.length)return;'
          'var ch=document.getElementById("tdch"),inp=document.getElementById("tddt"),th=document.getElementById("tdth"),'
          'wh=document.getElementById("tdwhen"),nt=document.getElementById("tdnote"),'
          'rs=document.querySelectorAll("#tdtb tbody tr"),bs=[];'
          'function show(k){var v=D[k];if(!v)return;'
          'for(var i=0;i<rs.length&&i<v[2].length;i++){var c=rs[i].cells;c[2].textContent=v[2][i][0];c[3].textContent=v[2][i][1];'
          'c[3].className=/^¥[\\d,]+$/.test(v[2][i][1])?"xpay":"";'
          'if(c[2].hasAttribute("data-l"))c[2].setAttribute("data-l",k===t?"Open today":"Open "+D[k][0]);}'
          'th.textContent=k===t?"Open today":"Open "+v[0];'
          'wh.textContent=k===t?"today (Japan time, "+v[0]+")":v[0];'
          'if(nt)nt.textContent=(k===t?"Today, "+v[0]+" (Japan time)":v[0])+": "+v[1];'
          'bs.forEach(function(b){b.className=b.getAttribute("data-k")===k?"on":""});inp.value=k;}'
          'ks.slice(0,14).forEach(function(k){var b=document.createElement("button");b.type="button";'
          'b.setAttribute("data-k",k);b.textContent=k===t?"Today":D[k][0];'
          'b.onclick=function(){show(k)};ch.appendChild(b);bs.push(b);});'
          'inp.min=ks[0];inp.max=ks[ks.length-1];inp.onchange=function(){if(D[inp.value])show(inp.value)};'
          'pk.hidden=false;show(ks[0]);})();</script>')

    def _eod_note(d, cx):
        s = ''
        for c in cx['suns']:
            if '_sky_sunset' in globals() and c in _OB_SUN and _eod_place(c, cx['F']):
                m = int(round(_sky_sunset(d, *_OB_SUN[c])))
                s += f'Sunset in {_eod_place(c, cx["F"])} around {m // 60}:{m % 60:02d}. '
        shut = [cx['x'][id(r)]['short'] for r in cx['recs'] if id(r) in cx['x'] and _ob_cell(r, d)[0] in _OB_SHUT]
        if shut:
            s += _eod_and(shut) + (' is' if len(shut) == 1 else ' are') + ' closed this day. '
        iso = d.isoformat()
        for r in cx['recs']:
            if id(r) not in cx['x']:
                continue
            z = (_eod_zh(r).get('notes') or {}).get(iso)
            if z:
                t = (cx['x'][id(r)].get('notes') or {}).get(iso)
                if t:
                    s += t.rstrip('.') + '. '
                else:
                    _eod_todo(f'{r["region"]}「{r["key"]}」{iso} 的 notes 沒有英文')
        md = d.strftime('%m-%d')
        for it in cx['P'].get('day_notes') or []:
            a, b = it.get('dates') or it.get('md') or ('', '')
            k = iso if it.get('dates') else md
            if a and ((a <= k <= b) if a <= b else (k >= a or k <= b)):
                s += it['text'] + ' '
        return s.strip() or 'Everything is on its usual hours this day.'

    def _eod_table(cx):
        P = cx['P']
        rows_r = [r for r in cx['recs'] if id(r) in cx['x']]
        data = {d.isoformat(): [_eod_md(d), _eod_note(d, cx), [list(_eod_cell(r, d)) for r in rows_r]] for d in _ob_days}
        multi = len({r['city'] for r in rows_r}) > 1

        def loc(r):
            F = _EOD_DECK[(r['region'], r['key'])][1]
            c, a = _eod_place(r['city'], F) or '', cx['x'][id(r)].get('area', '')
            if P.get('show_region'):    # 跨區頁（免費、夜景）：地區，城市（城市和地區同名只寫一次，同中文 _ob_table）
                rg = (P.get('region_names') or {}).get(r['region']) or _eod_place(r['region'], F) or ''
                return ', '.join(z for z in (rg, c if r['city'] != r['region'] and c != rg else '') if z)
            if multi:
                return ', '.join(z for z in (c, a if a != c else '') if z)
            return a or c

        def href(r):
            if id(r) in cx['secs']:
                return '#' + r['key']
            en = EN_PAGES.get(r['page'])
            return U(en) + '#' + r['key'] if en else ''

        trs = ''
        for r in rows_r:
            x = cx['x'][id(r)]
            h, p = data[_ob_today.isoformat()][2][rows_r.index(r)]
            hf, lc = href(r), loc(r)
            nm = f'<a href="{_eod_e(hf)}">{_eod_e(x["short"])}</a>' if hf else _eod_e(x['short'])
            trs += (f'<tr><td>{nm}' + (f'<small> ({_eod_e(lc)})</small>' if lc else '') + f'</td><td>{_eod_e(x["near"])}</td>'
                    f'<td>{_eod_e(h)}</td>' + ('<td class="xpay">' if re.fullmatch(r'¥[\d,]+', p) else '<td>') + f'{_eod_e(p)}</td></tr>')
        jl = []
        for code, nm in cx['jma']:
            en = _eod_place(nm, cx['F'])
            if en:
                jl.append(f'<a href="https://www.jma.go.jp/bosai/forecast/#area_type=offices&area_code={code}" target="_blank" '
                          f'rel="nofollow noopener">{_eod_e(en)}</a>')
            else:
                _eod_todo(f'{cx["url"]} 的氣象廳地區「{nm}」沒有英文（加在英文檔的 places）')
        notes = [n for k, n in ((cx['F'].get('table_notes') or {}).items()) if any(r['key'] == k for r in rows_r)]
        for f in _EOD_FILES.values():
            if f is not cx['F']:
                notes += [n for k, n in (f.get('table_notes') or {}).items() if any(r['key'] == k and r['region'] == f['region'] for r in rows_r)]
        if any(_ob_cell(r, _ob_today)[1] == '官網沒寫' for r in rows_r):
            notes.append("\"Not stated\" means the official site says neither that it charges nor that it's free")
        tbl = ('<div class="tdpk" id="tdpk" hidden><b>Which day are you going?</b><div class="tdch" id="tdch"></div>'
               '<label class="tdmore">A later date<input type="date" id="tddt"></label>'
               + (f'<p class="disc">Not decided yet? Check the Japan Meteorological Agency forecast (in Japanese, with a one-week forecast) for '
                  f'{_eod_and(jl)}, then come back and pick a date. ' if jl else '<p class="disc">')
               + f"You can pick up to {_eod_md(_ob_days[-1])}; days the official sites haven't announced yet, or don't cover, are marked as such.</p></div>"
               '<div class="tw qk" id="tdtb"><table><thead><tr><th>Observation deck</th><th>Nearest station</th>'
               '<th id="tdth">Open today</th><th>Adult</th></tr></thead><tbody>' + trs + '</tbody></table></div>'
               + f'<p class="disc">The table shows <span id="tdwhen">today (Japan time, {_eod_md(_ob_today)})</span>. '
               + 'Prices are for one adult' + ('; ' + '; '.join(n.rstrip('.') for n in notes) if notes else '') + '.</p>')
        return tbl, _eod_js(data), f'Today, {_eod_md(_ob_today)} (Japan time): ' + data[_ob_today.isoformat()][1]

    # ---- 中文段落的原始碼雜湊 ----
    _eod_src_lines = open('gen.py', encoding='utf-8').read().split('\n') if os.path.exists('gen.py') else []

    def _eod_src_hash(url, P):
        L = _eod_src_lines
        mk = P.get('zh_src') or _EOD_HUB_SRC.get(url)
        try:
            if mk:
                i = next(n for n, l in enumerate(L) if mk[0] in l)
                j = next(n for n in range(i, len(L)) if mk[1] in L[n])
            else:
                slug = url.strip('/').split('/')[0]
                i0 = next(n for n, l in enumerate(L) if '_OBS_CITY = []' in l)
                i = next(n for n in range(i0, len(L)) if f"slug='{slug}'" in L[n])
                s = i
                while s > i0 and not L[s - 1].rstrip().endswith(']))'):
                    s -= 1
                j = next(n for n in range(i, len(L)) if L[n].rstrip().endswith(']))'))
                i = s
        except StopIteration:
            return None
        return _eod_h('\n'.join(l.strip() for l in L[i:j + 1]))

    # ---- 一頁 ----
    _EOD_CAFE_INTRO = ("These aren't observation decks: they're high-floor cafés, restaurants and bars where you order something, or pay an entry "
                       'or table charge, to sit and enjoy the view. Prices and hours are as on each venue\'s official site; popular times may mean '
                       'a queue or a reservation, and bars often have age limits.')

    def _eod_page(url):
        P, F = _EOD_PAGE[url]
        c = None
        if url in _EOD_HUB_SRC:
            g = _EOD_HUB_RECS.get(url)
            recs = list(globals().get(g) or []) if g else [r for r in OBS if r['page'] == url]
            suns, jma = P.get('suns') or [], [tuple(j) for j in P.get('jma') or []]
            zh_unver = (F.get('_live') or {}).get('unverified') or []
            region_page = None
        else:
            slug = url.strip('/').split('/')[0]
            c = next((c for c in _OBS_CITY if c['slug'] == slug), None)
            if not c:
                _eod_todo(f'{url} 中文頁這次沒有產生（_OBS_CITY 沒有 {slug}），英文頁跳過')
                return False
            recs = list(c['recs'])
            suns = P.get('suns') or c.get('suns') or [c['city']]
            jma = [tuple(j) for j in P.get('jma') or []] or c.get('jma') or ([_OB_JMA[c['city']]] if c['city'] in _OB_JMA else [])
            zh_unver = c.get('unver') or []
            region_page = c.get('region_page')
        h = _eod_src_hash(url, P)
        if h is None:
            _eod_todo(f'{url} 在 gen.py 找不到中文段落，雜湊算不出來')
        elif h != P.get('_of'):
            _eod_todo(f'{url} 的中文文字改過（新雜湊 {h}），對照英文後改 {F["_file"]} 的 pages["{url}"]._of')
        X = {}
        for r in recs:
            x = _EOD_DECK.get((r['region'], r['key']), (None, None))[0]
            if x and x.get('name') and x.get('short') and 'near' in x:
                X[id(r)] = x
            else:
                _eod_todo(f'{url}：{r["region"]}「{r["key"]}」沒有英文（或少了 name／short／near），英文頁先不放')
        tonly = set(P.get('table_only_regions') or [])
        srecs = [r for r in recs if id(r) in X and r['region'] not in tonly]
        order = P.get('section_city_order')
        if order:
            srecs = sorted(srecs, key=lambda r: order.index(r['city']) if r['city'] in order else 99)
        cx = dict(url=url, P=P, F=F, recs=recs, x=X, suns=suns, jma=jma,
                  paid=[r for r in srecs if not r['free'] and not r.get('cafe')], free=[r for r in srecs if r['free']],
                  cafe=[r for r in srecs if r.get('cafe')], secs={id(r) for r in srecs})
        cx['sec'] = cx['secs']
        tbl, js, note0 = _eod_table(cx)
        hd = {'paid': 'Observation decks with a ticket', 'free': 'Viewpoints with no ticket', 'cafe': 'Order something to go up'}
        hd.update(P.get('headings') or {})
        # KKday：中文 json 那一筆本來就有的商品，集中成一個版位
        kk = []
        for r in srecs:
            m = re.search(r'/product/(\d+)', (_eod_zh(r).get('kkday') or {}).get('url', ''))
            if not m:
                continue
            nm = ((_EOD_DECK[(r['region'], r['key'])][1].get('kk') or {}).get(m.group(1)) or F.get('kk', {}).get(m.group(1)))
            if not nm:
                _eod_todo(f'{url}：KKday 商品 {m.group(1)} 沒有英文名稱（加在英文檔的 kk）')
                continue
            if m.group(1) not in [k['id'] for k in kk]:
                kk.append({'provider': 'kkday', 'id': m.group(1), 'url': f'https://www.kkday.com/en/product/{m.group(1)}',
                           'name': nm[0], 'area': nm[1] if len(nm) > 1 else '', 'note': ''})
        ad = adbox_tickets(kk, 'en_' + url.strip('/'), P.get('kk_title') or 'Observation deck tickets on KKday',
                           "Another way to book. Check what the ticket covers; this site hasn't checked KKday's prices, ticket types or cancellation rules.",
                           "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if kk else ''
        # body_before：放在「要買票」前面的段落；以 <h2 開頭的項目原樣放（首都圈的「東京都內」小節用）
        body = ''.join(t if t.startswith('<h2') else f'<p class="ap">{t}</p>' for t in _eod_items(P.get('body_before'), cx))
        if cx['paid']:
            body += (f'<h2 id="paid">{_eod_e(hd["paid"])}</h2>'
                     + ''.join(f'<p class="ap">{t}</p>' for t in _eod_items(P.get('paid_intro'), cx))
                     + ''.join(_eod_sec(r, X[id(r)], _EOD_DECK[(r['region'], r['key'])][1], cx) for r in cx['paid']) + ad)
        if cx['free']:
            fi = (F.get('free_intro') or '') if P.get('free_intro') else ''
            body += (f'<h2 id="free">{_eod_e(hd["free"])}</h2>' + (f'<p class="ap">{_eod_e(fi)}</p>' if fi else '')
                     + ''.join(_eod_sec(r, X[id(r)], _EOD_DECK[(r['region'], r['key'])][1], cx) for r in cx['free']))
        if cx['cafe']:
            body += (f'<h2 id="cafe">{_eod_e(hd["cafe"])}</h2><p class="ap">{_eod_e(_EOD_CAFE_INTRO)}</p>'
                     + ''.join(_eod_sec(r, X[id(r)], _EOD_DECK[(r['region'], r['key'])][1], cx) for r in cx['cafe']))
        if not cx['paid'] and ad:
            body += ad
        faq = []
        for it in P.get('faq') or []:
            it = {'q': it[0], 'a': it[1]} if isinstance(it, list) else it
            a = _eod_one({k: v for k, v in it.items() if k != 'q'} | {'text': it.get('a', '')}, cx, as_html=False)
            if a:
                faq.append((it['q'], a))
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                         'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
                        ensure_ascii=False)
        unv = []
        if P.get('unverified', c is not None):     # 城市頁：中文頁有這份清單就照放；區域頁要在英文檔設 unverified: true
            for z in zh_unver:
                t = (F.get('unverified') or {}).get(z) or next(
                    (f['unverified'][z] for f in _EOD_FILES.values() if (f.get('unverified') or {}).get(z)), None)
                if t:
                    unv.append(t)
                else:
                    _eod_todo(f'{F["_file"]} 的 unverified 少了「{z}」')
        srcs = [(X[id(r)]['short'], _eod_zh(r).get('src')) for r in srecs] if P.get('sources') else []
        rel = [(u, t, s) for u, t, s in P.get('related') or [] if EN_PAGES.get(u) and u != url]
        intro = _eod_items(P.get('intro'), cx)
        if region_page and EN_PAGES.get(region_page) and P.get('region_label'):
            intro.append(f'To compare the whole of {_eod_e(P["region_label"])}, see our '
                         f'<a href="{U(EN_PAGES[region_page])}">{_eod_e(P["region_label"])} observation decks guide</a>.')
            rel.append((region_page, f'🗺️ {P["region_label"]} observation decks', 'The whole region in one table'))
        by = (f'Updated {_eod_ymd(F["_live"]["checked"])}' if c is None and (F.get('_live') or {}).get('checked')
              else f'Updated {_eod_ymd(_ob_today.isoformat())}') + " · from each observation deck's official site"
        hero = _eod_ill(f'sp/{(c or {}).get("hero") or P.get("hero") or F["zh_json"].replace("-decks.json", "")}-observation-decks/hero', 'ill hero')
        toc = ''
        if P.get('toc'):
            toc = ('<nav class="atoc"><b>On this page</b><ol><li><a href="#all">All decks at a glance (pick a date)</a></li>'
                   '<li><a href="#pick">How I\'d choose</a></li>'
                   + ''.join(f'<li><a href="#{k}">{_eod_e(hd[k])}</a></li>' for k in ('paid', 'free', 'cafe') if cx[k])
                   + '<li><a href="#faq">FAQ</a></li></ol></nav>')
        write('en' + url + 'index.html',
          en_head(_eod_one(P['title'], cx, False), _eod_one(P['desc'], cx, False), url,
                  '<script type="application/ld+json">' + ld + '</script>' + _EOD_CSS)
          + en_topnav(url)
          + '<article class="art">'
          + f'<h1>{_eod_e(_eod_one(P["h1"], cx, False))}</h1>'
          + f'<p class="by">{_eod_e(by)}</p>' + hero
          + ''.join(f'<p class="ap">{t}</p>' for t in intro)
          + f'<p class="sticky" id="tdnote">{_eod_e(note0)}</p>' + toc
          + '<h2 id="all">All decks at a glance (pick a date)</h2>' + tbl
          + '<h2 id="pick">How I\'d choose</h2><ul class="pick">' + ''.join(f'<li>{p}</li>' for p in _eod_items(P.get('picks'), cx)) + '</ul>'
          + body
          + '<div id="faq"></div>' + faq_visible(faq, 'FAQ')
          + (('<details class="more"><summary>What this page couldn\'t verify</summary><ul>'
              + ''.join(f'<li>{_eod_e(t)}</li>' for t in unv) + '</ul></details>') if unv else '')
          + (('<details class="more"><summary>Sources (official sites, mostly in Japanese)</summary><ul>'
              + ''.join(f'<li>{_eod_e(n)}: <a href="{_eod_e(u)}" target="_blank" rel="nofollow noopener">{_eod_e(u.split("//")[1].split("/")[0])}</a></li>'
                        for n, u in srcs if u) + '</ul></details>') if srcs else '')
          + (('<h2>Related guides</h2><div class="cities">'
              + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{_eod_e(t)}</b><s>{_eod_e(s)}</s></a>' for u, t, s in rel) + '</div>') if rel else '')
          + '<p class="disc">Hours and prices can change; check each official site before you go. This page may have gaps and may not keep up '
            'with later changes. It is a summary of public information, and this site has no business relationship with the places listed.</p>'
          + '</article>' + js + en_foot(bool(kk)))
        pages.append(('/en' + url, 0.6))
        return True

    # ---- 往後看：日期選單每天往後推一天，新的中文時間字串會陸續進來；先算 400 天，缺翻譯的提早列出來（不寫進頁面） ----
    _EOD_AHEAD = 400

    def _eod_ahead():
        last = _ob_days[-1]
        miss, bad = {}, {}
        for r in OBS:
            x, F = _EOD_DECK.get((r['region'], r['key']), (None, None))
            if not F:
                continue
            try:
                for i in range(_EOD_AHEAD + 1):
                    d = _ob_today + datetime.timedelta(days=i)
                    for z in r['cell'](d):
                        if not z or (F['_file'], z) in miss:
                            continue
                        if _eod_tr(z, F, quiet=True) is None:
                            _eod_tr_cache.pop((z, F['_file']), None)   # 別讓頁面產生時拿到快取而漏列待更新
                            miss[(F['_file'], z)] = d
            except Exception as e:
                bad.setdefault((r['region'], str(e)), []).append(r['key'])
        for (rg, e), ks in bad.items():
            _eod_todo(f'往後看：{rg} {len(ks)} 處的時間算不出來（{e}；{"、".join(ks[:5])}…），這幾處沒檢查（多半是別的模組蓋掉了中文段落用的全域變數）')
        for (f, z), d in sorted(miss.items(), key=lambda kv: kv[1]):
            if d > last:    # 日期選單內的，頁面產生時本來就會列
                _eod_todo(f'{os.path.basename(f)} 缺「{z}」的翻譯（{d.isoformat()} 起出現在日期選單）')
    # 東京的時間函式（_td_cells）用到全域的 _ss、_hc，gen.py 後段和別的英文模組會拿同名變數做別的事；
    # 往後看的這段時間暫時換回東京段落的值，算完照原樣放回去
    _eod_keep = {k: globals()[k] for k in ('_ss', '_hc') if k in globals()}
    try:
        if isinstance(globals().get('_TDP'), dict):
            _ss, _hc = _TDP.get('sunshine', _eod_keep.get('_ss')), _TDP.get('hachitama', _eod_keep.get('_hc'))
        _eod_ahead()
    except Exception as _eod_x:
        _eod_todo(f'往後看的檢查失敗（{_eod_x}），略過')
    finally:
        globals().update(_eod_keep)

    _eod_mine = [l[len('# page:'):].split('|')[0].strip() for l in open(_EOD_SELF, encoding='utf-8') if l.startswith('# page:')]
    for _eod_u in _eod_mine:
        if _eod_u not in _EOD_PAGE:
            _eod_todo(f'{_eod_u} 有登記但 en_pages/decks/ 裡沒有這一頁的英文，中文頁的英文連結會是 404')
            continue
        try:
            _eod_page(_eod_u)
        except Exception:
            import traceback
            _eod_todo(f'{_eod_u} 建置失敗，這次跳過（中文頁的英文連結會是 404）')
            print(f'   ⚠ 觀景台英文 {_eod_u} 建置失敗：\n' + traceback.format_exc(limit=4))

    # ---- 翻譯員用：寫出每個地區英文檔的骨架 ----
    _eod_skel = os.environ.get('EOD_SKELETON')
    if _eod_skel:
        os.makedirs(_eod_skel, exist_ok=True)
        _EOD_TXT = ('name', 'short', 'area', 'near', 'desc', 'floor', 'hours', 'last', 'sat_text', 'closed', 'price_detail', 'book',
                    'station', 'cond', 'notes', 'more')
        _eod_sk_files = {}
        _eod_zj = dict(_EOD_LIVE)
        for _eod_s in (globals().get('_OBC') or {}):
            _eod_zj[f'{_eod_s}-decks.json'] = None
        for _eod_n in sorted(_eod_zj):
            _eod_d = _eod_live(_eod_n)
            if not _eod_d or not os.path.exists(_eod_n):
                continue
            _eod_disk = json.load(open(_eod_n, encoding='utf-8'))
            _eod_rg = next((e.get('_region') for e in _eod_entries(_eod_d) if e.get('_region')), None) or \
                      {'kyushu-decks.json': '九州', 'kansai-decks.json': '關西', 'tokyo-decks.json': '東京'}.get(_eod_n)
            _eod_nb = (DNB.get(_eod_rg) or {}) if 'DNB' in globals() else {}
            _eod_F0 = {'_file': '(skeleton)', 'cells': {}, 'phrases': []}
            _eod_cl = set()
            for r in OBS:
                if r['region'] == _eod_rg and (_eod_rg == '東京' or any(e['key'] == r['key'] for e in _eod_entries(_eod_d))):
                    for d in _ob_days:
                        _eod_cl.update(_ob_cell(r, d))
            for e in _eod_entries(_eod_d):
                if _eod_rg == '關西' and '_kd_pass' in globals() and _kd_pass(e['key']):
                    _eod_cl.add(_kd_pass(e['key']))
                _eod_cl.update((e.get('special') or {}).values())
                _eod_cl.update((e.get('md_special') or {}).values())
                _eod_cl.update(v for a, b, v in (e.get('hours_dates') or []))
            _eod_sk = {
                '_of': _eod_h({k: v for k, v in _eod_disk.items() if not k.startswith('_') and k not in ('checked', 'paid', 'free', 'cafe')}),
                'zh_json': _eod_n, 'region': _eod_rg,
                'places': {e['city']: _eod_place(e['city']) or '' for e in _eod_entries(_eod_d) if e.get('city')},
                'cells': {s: '' for s in sorted(_eod_cl) if s and _eod_tr(s, _eod_F0, quiet=True) is None},
                'phrases': [], 'table_notes': {},
                'kk': {m.group(1): ['', ''] for e in _eod_entries(_eod_d)
                       for m in [re.search(r'/product/(\d+)', (e.get('kkday') or {}).get('url', ''))] if m},
                'free_intro': _eod_disk.get('free_intro', ''),
                'unverified': {z: '' for z in _eod_disk.get('unverified') or []},
                'decks': {}, 'pages': {}}
            for z in _eod_entries(_eod_disk):
                # _zh 取執行時那份（HARUKAS、函館山纜車這類在 gen.py 裡補的欄位才看得到），雜湊照磁碟上的算
                _eod_lz = next((e for e in _eod_entries(_eod_d) if e.get('key') == z['key']), z)
                _eod_x = {'_of': _eod_h({'deck': z, 'nearby': _eod_nb.get(z['key']) or []}),
                          '_zh': {f: _eod_lz[f] for f in _EOD_TXT if _eod_lz.get(f) not in (None, '', {}, [])}}
                if _eod_nb.get(z['key']):
                    _eod_x['_zh']['nearby'] = [it['name'] for it in _eod_nb[z['key']]]
                # 中文頁段落實際顯示的每一列（有些地區的時間、休館是 gen.py 程式裡寫的，json 看不到）
                _eod_r = next((r for r in OBS if r['region'] == _eod_rg and r['key'] == z['key']), None)
                if _eod_r:
                    try:
                        _eod_sh = _eod_r['sec']()
                        _eod_x['_zh_page'] = [[re.sub(r'<[^>]+>', '', a), html.unescape(re.sub(r'<[^>]+>', '', b))]
                                              for a, b in re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>', _eod_sh, flags=re.S)]
                    except Exception:
                        pass
                _eod_sk['decks'][z['key']] = _eod_x
            if _eod_rg == '東京':
                # 晴空塔、東京鐵塔、SHIBUYA SKY 的資料在各自的 json，首都圈總表只要表格那幾欄
                for r in OBS:
                    if r['region'] == '東京' and r['key'] not in _eod_sk['decks']:
                        _eod_sk['decks'][r['key']] = {'_zh': {'short': r['name'], 'near': r['near']}}
            _eod_sk_files[_eod_n] = _eod_sk
        # 頁面：城市頁放在第一筆所在的檔，區域頁放在自己那個檔
        for _eod_u, (_eod_a, _eod_b) in _EOD_HUB_SRC.items():
            _eod_z = {'/kyushu/observation-decks/': 'kyushu-decks.json', '/kansai/observation-decks/': 'kansai-decks.json',
                      '/hokkaido/observation-decks/': 'hokkaido-decks.json', '/kanto/observation-decks/': 'kanto-decks.json'}[_eod_u]
            if _eod_z in _eod_sk_files:
                _eod_sk_files[_eod_z]['pages'][_eod_u] = {'_of': _eod_src_hash(_eod_u, {})}
        for c in _OBS_CITY:
            _eod_u = f'/{c["slug"]}/observation-decks/'
            for _eod_n, _eod_sk in _eod_sk_files.items():
                if any(r['key'] in _eod_sk['decks'] and r['region'] == _eod_sk['region'] for r in c['recs'][:1]):
                    _eod_sk['pages'][_eod_u] = {'_of': _eod_src_hash(_eod_u, {}),
                                                '_zh': {k: c.get(k) for k in ('lede', 'lede2', 'picks', 'faq', 'related') if c.get(k)}}
                    break
        for _eod_n, _eod_sk in _eod_sk_files.items():
            json.dump(_eod_sk, open(os.path.join(_eod_skel, _eod_n.replace('-decks.json', '.json')), 'w', encoding='utf-8'),
                      ensure_ascii=False, indent=1)
        print(f'   觀景台英文骨架：{len(_eod_sk_files)} 個檔寫到 {_eod_skel}')
