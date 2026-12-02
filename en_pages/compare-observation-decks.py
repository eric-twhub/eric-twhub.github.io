# page-en: /en/tokyo/shibuya-sky-vs-skytree-vs-tokyo-tower/ | SHIBUYA SKY vs Tokyo Skytree vs Tokyo Tower | Observation decks and towers
# page-en: /en/osaka/umeda-sky-vs-harukas-300-vs-tsutenkaku/ | Umeda Sky Building vs HARUKAS 300 vs Tsutenkaku | Observation decks and towers
# 只有英文、沒有中文版的兩頁比較頁（英文搜尋常見「shibuya sky vs tokyo skytree」「umeda sky building vs abeno harukas」）。
# 內容只用站上既有資料：東京讀 shibuya-sky.json、skytree.json、tokyo-tower.json、tokyo-decks.json（near_existing）、tokyo-views.json（富士山那頁）；
# 大阪讀 kansai-decks.json（umeda、tsutenkaku）、harukas.json、osakapass.json。json 一律從磁碟重讀，不靠 gen.py 的全域變數（常被後段蓋掉）。
# 每天重建：今天的時間、票價、日落、接下來 90 天的價格範圍與特別營業日都當場算。
# _ECD_TK_OF／_ECD_OS_OF 是寫英文當時這些資料（不含逐日 price／hours、點燈、checked 與 _ 開頭的說明）的雜湊；
# 中文資料改了會印「英文版待更新」，對照英文改完後換成建置印出的新雜湊。
# 這兩頁沒有中文版：不能用 en_head（它要 EN_PAGES 裡的中文網址），自己用 head() 組，canonical 是英文網址、沒有 hreflang 與中英切換鈕。
# 不放台幣、Klook；KKday 只放各詳細頁本來就用的商品（英文商品頁）。
_ECD_E = html.escape
_ECD_JST = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
_ECD_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
_ECD_CJK = re.compile(r'[　-ヿ㐀-鿿＀-￯]')
_ECD_N = 90
_ECD_CSS = ('<style>@media(max-width:1080px){.ecmp td[data-l]::before{content:attr(data-l)}}'
            '.ecmp td{vertical-align:top}.ecmp td small{display:block;color:var(--dim);font-size:.84rem;margin-top:3px}</style>')


def _ecd_md(d, y=False):
    return f'{_ECD_WD[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')


def _ecd_m(d):
    return f'{_EN_MON[d.month - 1]} {d.day}'


def _ecd_hash(x):
    return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]


def _ecd_tr(s):
    """'9:00～22:00' → '9:00–22:00'；還有中文就回 None（呼叫端列待更新）"""
    t = re.sub(r'(\d{1,2}:\d{2}) ?[～〜–-] ?(\d{1,2}:\d{2})', r'\1–\2', s)
    return None if _ECD_CJK.search(t) else t


def _ecd_min(t):
    h, m = t.split(':')
    return int(h) * 60 + int(m)


def _ecd_hm(m):
    m = int(round(m))
    return f'{m // 60}:{m % 60:02d}'


def _ecd_sun(d, lat=None, lon=None):
    """日落（分鐘數）；中文段的 _sky_sunset 不在就回 None"""
    f = globals().get('_sky_sunset')
    if not callable(f):
        return None
    return f(d) if lat is None else f(d, lat, lon)


def _ecd_ld(faq):
    return ('<script type="application/ld+json">'
            + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in faq]}, ensure_ascii=False)
            + '</script>')


def _ecd_head(title, desc, en_url, extra=''):
    # 同 en_head，但沒有中文版：canonical 用英文網址、不加 hreflang
    return (head(title, desc, en_url.lstrip('/'), '<style>.rem b::before{content:"Note"}</style>' + _ECD_CSS + extra)
            .replace('<html lang="zh-Hant">', '<html lang="en">', 1))


def _ecd_table(cols, rows):
    """cols：三家的欄名；rows：(項目, [三格 html])。1080px 以下攤成卡片，每格前面標欄名"""
    return ('<div class="tw cmpw"><table class="cmp2 ecmp"><thead><tr><th></th>'
            + ''.join(f'<th>{_ECD_E(c)}</th>' for c in cols) + '</tr></thead><tbody>'
            + ''.join(f'<tr><td class="nm"><b>{_ECD_E(k)}</b></td>'
                      + ''.join(f'<td data-l="{_ECD_E(c)}">{v}</td>' for c, v in zip(cols, vs)) + '</tr>'
                      for k, vs in rows)
            + '</tbody></table></div>')


def _ecd_link(zh, text):
    u = EN_PAGES.get(zh)
    return f'<a href="{U(u)}">{_ECD_E(text)}</a>' if u else ''


def _ecd_kk(ids, names, slug, title, sub, where):
    items = []
    for i in ids:
        i = str(i)
        if i not in names:
            _en_todo.append(f'{where}：KKday 商品 {i} 沒有英文名稱，英文頁先不放')
            continue
        if i not in [x['id'] for x in items]:
            items.append({'provider': 'kkday', 'id': i, 'url': f'https://www.kkday.com/en/product/{i}',
                          'name': names[i][0], 'area': names[i][1], 'note': ''})
    return adbox_tickets(items, slug, title, sub,
                         "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if items else ''


def _ecd_and(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]


# ======================= 東京：SHIBUYA SKY vs 晴空塔 vs 東京鐵塔 =======================
if all(os.path.exists(f) for f in ('shibuya-sky.json', 'skytree.json', 'tokyo-tower.json', 'tokyo-decks.json')):
    _ECD_TK_OF = '6ab2e98d'
    _ecd_sky = json.load(open('shibuya-sky.json', encoding='utf-8'))
    _ecd_str = json.load(open('skytree.json', encoding='utf-8'))
    _ecd_ttw = json.load(open('tokyo-tower.json', encoding='utf-8'))
    _ecd_td = json.load(open('tokyo-decks.json', encoding='utf-8'))
    _ecd_tv = json.load(open('tokyo-views.json', encoding='utf-8')) if os.path.exists('tokyo-views.json') else {}
    _ecd_fuji = {it['key']: it for it in (((_ecd_tv.get('pages') or {}).get('fuji') or {}).get('items') or [])
                 if it['key'] in ('skytree', 'tower', 'shibuya')}
    _ecd_tk_h = _ecd_hash({
        'sky': {k: v for k, v in _ecd_sky.items() if not k.startswith('_') and k != 'checked'},
        'str': {k: v for k, v in _ecd_str.items() if not k.startswith('_') and k not in ('price', 'hours', 'booking_until', 'checked', 'example')},
        'ttw': {k: v for k, v in _ecd_ttw.items() if not k.startswith('_') and k not in ('specials', 'lightup_until', 'checked', 'veil_colors')},
        'near': _ecd_td.get('near_existing'),
        'fuji': _ecd_fuji})
    if _ecd_tk_h != _ECD_TK_OF:
        _en_todo.append(f'東京三塔比較頁：shibuya-sky／skytree／tokyo-tower／tokyo-decks 的 near_existing／tokyo-views 的富士山改過'
                        f'（新雜湊 {_ecd_tk_h}），對照 en_pages/compare-observation-decks.py 的英文後改 _ECD_TK_OF')

    _ecd_t0 = _ECD_JST
    _ecd_days = [_ecd_t0 + datetime.timedelta(days=i) for i in range(_ECD_N)]

    # ---- SHIBUYA SKY ----
    _ecd_sp = _ecd_sky['price']
    _ecd_split = _ecd_sp['split']
    _ecd_shm = re.match(r'^(\d{1,2}:\d{2})\s*[–～〜-]\s*(\d{1,2}:\d{2})，最後入場\s*(\d{1,2}:\d{2})$', _ecd_sky['hours'])
    if _ecd_shm:
        _ecd_sky_hours = f'{_ecd_shm.group(1)}–{_ecd_shm.group(2)}, last entry {_ecd_shm.group(3)}'
        _ecd_sky_close = _ecd_shm.group(2)
    else:
        _ecd_sky_hours, _ecd_sky_close = None, None
        _en_todo.append(f'東京三塔比較頁：SHIBUYA SKY 營業時間「{_ecd_sky["hours"]}」格式變了，英文寫「看官網」')
    _ecd_sky_ny = '元旦休館' in _ecd_sky['closed']

    def _ecd_sky_today(d):
        if _ecd_sky_ny and (d.month, d.day) == (1, 1):
            return "Closed (New Year's Day)"
        return _ecd_sky_hours or 'Check the official site'

    _ecd_ny_in = [d for d in _ecd_days if (d.month, d.day) == (1, 1)]

    # ---- 晴空塔：逐日票價與時間 ----
    _ecd_st_pr = {datetime.date.fromisoformat(k): v for k, v in _ecd_str['price'].items()}
    _ecd_st_hr = {}
    for _k, _v in _ecd_str['hours'].items():
        _t = [_ecd_tr(x) for x in _v]
        if all(_t):
            _ecd_st_hr[datetime.date.fromisoformat(_k)] = _t
        elif datetime.date.fromisoformat(_k) >= _ecd_t0:
            _en_todo.append(f'東京三塔比較頁：晴空塔 {_k} 的營業時間「{"、".join(_v)}」沒有英文')

    def _ecd_st_hours(d):
        t = _ecd_st_hr.get(d)
        if not t:
            return None
        close = t[-1].split('–')[1]
        return f'{", ".join(t)}, last entry {_ecd_hm(_ecd_min(close) - 60)}'

    _ecd_st_fut = {d: p for d, p in _ecd_st_pr.items() if _ecd_t0 <= d < _ecd_t0 + datetime.timedelta(days=_ECD_N)}
    _ecd_st_today = _ecd_st_pr.get(_ecd_t0)
    _ecd_st_lo = min(_ecd_st_fut.values()) if _ecd_st_fut else None
    _ecd_st_hi = max(_ecd_st_fut.values()) if _ecd_st_fut else None
    _ecd_st_last = max(_ecd_st_fut) if _ecd_st_fut else None
    _ecd_st_hfut = [d for d in _ecd_st_hr if _ecd_t0 <= d < _ecd_t0 + datetime.timedelta(days=_ECD_N)]
    _ecd_st_closes = sorted({_ecd_st_hr[d][-1].split('–')[1] for d in _ecd_st_hfut}, key=_ecd_min)
    _ecd_fee = _ecd_str['counter_fee']
    _ecd_st_from = _ecd_str['from']

    if _ecd_st_today:
        _ecd_st_price_cell = f'<b>¥{_ecd_st_today:,}</b> today (Tembo Deck, online)'
    else:
        _ecd_st_price_cell = f'From ¥{_ecd_st_from["deck"]:,} (Tembo Deck); today\'s price: check the official site'
    if _ecd_st_fut and _ecd_st_lo != _ecd_st_hi:
        _ecd_st_price_cell += (f'<small>¥{_ecd_st_lo:,} to ¥{_ecd_st_hi:,} on the dates on sale up to {_ecd_m(_ecd_st_last)}; '
                               'the price changes by date</small>')

    # ---- 東京鐵塔 ----
    _ecd_tp = _ecd_ttw['price']
    _ecd_tt_hours = _ecd_tr(_ecd_ttw['hours'])
    _ecd_tt_top = _ecd_tr(_ecd_ttw['top_hours'])
    if not (_ecd_tt_hours and _ecd_tt_top):
        _en_todo.append('東京三塔比較頁：東京鐵塔營業時間有中文，英文寫「看官網」')
    _ecd_tt_close = _ecd_tt_hours.split('–')[1] if _ecd_tt_hours else None

    # ---- 日落 ----
    _ecd_ss = _ecd_sun(_ecd_t0)
    _ecd_ss_hm = _ecd_hm(_ecd_ss) if _ecd_ss is not None else None
    _ecd_ss_slot = None
    if _ecd_ss is not None:
        _s = int(_ecd_ss) // 20 * 20
        _ecd_ss_slot = f'{_ecd_hm(_s)}–{_ecd_hm(_s + 19)}'
        _ecd_ss_after_split = _s >= _ecd_min(_ecd_split)

    # ---- 最近車站（tokyo-decks.json 的 near_existing） ----
    _ECD_NEAR = {'押上站、東京晴空塔站直通': 'Directly connected to Oshiage and Tokyo Skytree stations',
                 '赤羽橋站走 5 分': '5 min walk from Akabanebashi Station (Toei Oedo Line)',
                 '澀谷站直通': 'Directly connected to Shibuya Station'}

    def _ecd_near(k):
        z = (_ecd_td.get('near_existing') or {}).get(k, '')
        if z not in _ECD_NEAR:
            _en_todo.append(f'東京三塔比較頁：最近車站「{z}」沒有英文')
            return 'See the official site'
        return _ECD_NEAR[z]

    # ---- 富士山（tokyo-views.json 只收官網有寫的；沒收的是官網沒寫，不是看不到） ----
    _ECD_FUJI = {'skytree': 'Yes, on clear days: the official site says you can see as far as Mount Fuji from the Tembo Deck'}

    def _ecd_fuji_cell(k):
        if k in _ecd_fuji:
            if k in _ECD_FUJI:
                return _ECD_E(_ECD_FUJI[k])
            _en_todo.append(f'東京三塔比較頁：富士山那頁新增了 {k}，沒有英文')
            return 'See the official site'
        return "The official site doesn't say either way"

    _ECD_COLS = ['SHIBUYA SKY', 'Tokyo Skytree', 'Tokyo Tower']
    _ecd_sky_price_cell = (f'<b>¥{_ecd_sp["web_day"]:,}</b> online for entry before {_ecd_split}, <b>¥{_ecd_sp["web_eve"]:,}</b> from {_ecd_split}'
                           f'<small>¥{_ecd_sp["win_day"] - _ecd_sp["web_day"]} more at the counter (¥{_ecd_sp["win_day"]:,} / ¥{_ecd_sp["win_eve"]:,})</small>')
    _ecd_tt_price_cell = (f'<b>¥{_ecd_tp["main"][0]:,}</b> Main Deck, same online and at the counter'
                          f'<small>Top Deck Tour ¥{_ecd_tp["top_web"][0]:,} online, ¥{_ecd_tp["top_counter"][0]:,} at the counter</small>')
    _ecd_sky_hours_cell = _ECD_E(_ecd_sky_today(_ecd_t0)) + (
        "<small>Closed on New Year's Day</small>" if _ecd_ny_in and (_ecd_t0.month, _ecd_t0.day) != (1, 1) else '')
    _ecd_st_hours_cell = _ECD_E(_ecd_st_hours(_ecd_t0) or 'Check the official site') + (
        f'<small>Hours vary by date; on the dates published up to {_ecd_m(max(_ecd_st_hfut))} it closes at {_ecd_and(_ecd_st_closes)}</small>'
        if len(_ecd_st_closes) > 1 else '')
    _ecd_tt_hours_cell = (f'{_ecd_tt_hours}, last Main Deck entry {_ecd_ttw["main_last"]}'
                          f'<small>Top Deck Tour {_ecd_tt_top}, last tour {_ecd_ttw["top_last"]}</small>') if _ecd_tt_hours else 'Check the official site'

    _ecd_tk_rows = [
        ('Height', ['229 m, on top of SHIBUYA SCRAMBLE SQUARE',
                    'Tembo Deck 350 m; Tembo Galleria 450 m (extra ticket)',
                    'Main Deck 150 m; Top Deck 250 m (Top Deck Tour only)']),
        ('Adult price', [_ecd_sky_price_cell, _ecd_st_price_cell, _ecd_tt_price_cell]),
        (f'Hours today ({_ecd_m(_ecd_t0)})', [_ecd_sky_hours_cell, _ecd_st_hours_cell, _ecd_tt_hours_cell]),
        ('Open air', ['Yes: an open-air rooftop, plus an indoor observation corridor on the 46th floor'
                      '<small>Only your phone and a strap or pocket-size camera on the rooftop; bags go in lockers on the 46th floor</small>',
                      'Not covered by the official pages this guide uses',
                      'The decks: not covered by the official pages this guide uses'
                      '<small>Outdoor stairs (about 600 steps) go up to the Main Deck: up on Saturdays, Sundays and holidays 9:00–16:00, down every day 9:00–20:00</small>']),
        ('Rain and wind', ['The rooftop closes for strong wind, rain, snow, lightning, photochemical smog or high heat, possibly without notice; '
                           'the 46th-floor indoor corridor stays open',
                           'Not covered by the official pages this guide uses',
                           'The Top Deck Tour may stop for bad weather; the outdoor stairs may close in the rain']),
        ('Mount Fuji', [_ecd_fuji_cell('shibuya'), _ecd_fuji_cell('skytree'), _ecd_fuji_cell('tower')]),
        ('Booking', [f'Date and 20-minute entry slot. Each date goes on sale at 0:00 Japan time two weeks before; '
                     'sold out online means sold out at the counter',
                     'Date and 30-minute entry slot online; there is no undated ticket',
                     'Main Deck: no booking, online tickets valid 60 days. Top Deck Tour: booked 15-minute slot']),
        ('Buying at the door', [f'Counter on the 14th floor, ¥{_ecd_sp["win_day"] - _ecd_sp["web_day"]} more, only while that slot has tickets left',
                                f'4th-floor counter or ticket machines, ¥{_ecd_fee} more per ticket; on busy days the counter may stop selling',
                                'Main Deck: same price at the 1st-floor counter (cash is only taken there)']),
        ('Cancelling', ['Official-site tickets: free until the day before. On the day only if the rooftop is closed during your slot, before you enter',
                        'Free 31 or more days before; 20% from 30 days before; no cancelling once your slot has started; free within 59 minutes of buying',
                        "Main Deck online tickets can't be cancelled. Top Deck Tour: 100% fee from 2 days before"]),
        ('Time limit and re-entry', ["No time limit once you're in; no re-entry",
                                     "No time limit once you're up; no re-entry",
                                     'No time limit; regular tickets are good for one entry (the counter-only 1DAY Pass allows more)']),
        ('Nearest station', [_ECD_E(_ecd_near('shibuya')), _ECD_E(_ecd_near('skytree')), _ECD_E(_ecd_near('tower'))]),
    ]
    if _ecd_ss_hm:
        _ecd_tk_rows.insert(3, (f'Sunset today ({_ecd_ss_hm} in Tokyo)', [
            f'Falls in the {_ecd_ss_slot} entry slot' + (f' (the ¥{_ecd_sp["web_eve"]:,} price, as it\'s after {_ecd_split})' if _ecd_ss_after_split else '')
            + '<small>Slots around sunset often sell out early</small>',
            'Choose a 30-minute entry slot before sunset; there is no time limit once you\'re up',
            'Main Deck needs no slot: go up any time before last entry']))

    _ecd_tk_table = _ecd_table(_ECD_COLS, _ecd_tk_rows)

    # 今天最便宜的（三家大人網路價：SHIBUYA SKY 取 15:00 前）
    _ecd_tk_cheap = sorted([(_ecd_sp['web_day'], 'SHIBUYA SKY'), (_ecd_tp['main'][0], 'Tokyo Tower')]
                           + ([(_ecd_st_today, 'Tokyo Skytree')] if _ecd_st_today else []))

    _ecd_sky_save = _ecd_sp['web_eve'] - _ecd_sp['web_day']
    _ecd_tk_pick = (
        '<h2>Pick SHIBUYA SKY if you want the sunset in the open air</h2>'
        '<ul class="lede">'
        '<li>Its rooftop is open-air. The rooftop closes for wind and rain; the indoor corridor on the 46th floor stays open.</li>'
        + (f'<li>Today\'s sunset in Tokyo is at {_ecd_ss_hm}, in the {_ecd_ss_slot} entry slot. Slots around sunset often sell out early, and each date '
           'goes on sale at 0:00 Japan time two weeks before.</li>' if _ecd_ss_hm else
           '<li>Slots around sunset often sell out early, and each date goes on sale at 0:00 Japan time two weeks before.</li>')
        + f'<li>Entry from {_ecd_split} costs ¥{_ecd_sky_save} more. There\'s no time limit once you\'re in, so a slot just before {_ecd_split} '
          'lets you stay through sunset into the night. You can\'t go back in once you leave.</li>'
        '<li>People living outside Japan buy on the official overseas ticket site or through official agents such as KKday, and show their passport at entry.</li>'
        '</ul>'
        + '<h2>Pick Tokyo Skytree if you want the highest view</h2>'
        '<ul class="lede">'
        '<li>The Tembo Deck is at 350 m and the Tembo Galleria at 450 m, higher than SHIBUYA SKY (229 m) or the Tokyo Tower Top Deck (250 m).</li>'
        "<li>Skytree's official site says that on clear days you can see as far as Mount Fuji.</li>"
        + (f'<li>The price changes by date: ¥{_ecd_st_today:,} today'
           + (f', and ¥{_ecd_st_lo:,} to ¥{_ecd_st_hi:,} on the dates on sale up to {_ecd_m(_ecd_st_last)}' if _ecd_st_fut and _ecd_st_lo != _ecd_st_hi else '')
           + f' (Tembo Deck, adult, online). Buying at the counter costs ¥{_ecd_fee} more per ticket.</li>' if _ecd_st_today else
           f'<li>The price changes by date, from ¥{_ecd_st_from["deck"]:,} for the Tembo Deck. Buying at the counter costs ¥{_ecd_fee} more per ticket.</li>')
        + '<li>Cancelling is free only up to 31 days before; after that it costs 20%.</li>'
        '</ul>'
        + '<h2>Pick Tokyo Tower if you\'re going late or don\'t want to book</h2>'
        '<ul class="lede">'
        + (f'<li>Open until {_ecd_tt_close} (last Main Deck entry {_ecd_ttw["main_last"]}), the latest of the three.</li>' if _ecd_tt_close else '')
        + f'<li>The Main Deck (150 m) is ¥{_ecd_tp["main"][0]:,} for adults, the same online and at the counter, with no booking or time slot. '
          'Online tickets are valid for 60 days but can\'t be cancelled.</li>'
        f'<li>For the Top Deck (250 m) you book a 15-minute slot for the Top Deck Tour: ¥{_ecd_tp["top_web"][0]:,} online. '
        'If you arrive after your slot, the booking is void, though you can still visit the Main Deck.</li>'
        '</ul>')

    # ---- FAQ（對應英文搜尋常見的問題） ----
    _ecd_st_today_s = (f"Today's Skytree Tembo Deck price is ¥{_ecd_st_today:,} online" if _ecd_st_today
                       else f'Skytree prices change by date, from ¥{_ecd_st_from["deck"]:,}')
    _ecd_tk_faq = [
        ('SHIBUYA SKY vs Tokyo Skytree: which is better?',
         'They suit different plans. For the sunset in the open air, SHIBUYA SKY: it has an open-air rooftop'
         + (f', and today\'s sunset ({_ecd_ss_hm}) falls in its {_ecd_ss_slot} entry slot' if _ecd_ss_hm else '')
         + '. For the highest view, Skytree: the Tembo Deck is at 350 m and the Tembo Galleria at 450 m, against 229 m at SHIBUYA SKY, '
           'and Skytree\'s official site says you can see Mount Fuji on clear days. '
         + f'{_ecd_st_today_s}; SHIBUYA SKY is ¥{_ecd_sp["web_day"]:,} online for entry before {_ecd_split} and ¥{_ecd_sp["web_eve"]:,} from {_ecd_split}.'),
        ('SHIBUYA SKY vs Tokyo Skytree vs Tokyo Tower: how do they compare?',
         f'SHIBUYA SKY (229 m) has an open-air rooftop and is the one to book early for sunset. Skytree (350 m and 450 m) is the highest, priced by date. '
         f'Tokyo Tower (150 m Main Deck, 250 m Top Deck) is the cheapest at ¥{_ecd_tp["main"][0]:,} for the Main Deck, needs no booking for the Main Deck, '
         + (f'and is open latest, until {_ecd_tt_close}.' if _ecd_tt_close else 'and is open latest of the three.')),
        ('Which is cheapest?',
         'Today, for one adult online: ' + '; '.join(f'{n} ¥{p:,}' for p, n in _ecd_tk_cheap)
         + f' (SHIBUYA SKY is the price for entry before {_ecd_split}; Skytree is the Tembo Deck; Tokyo Tower is the Main Deck).'),
        ('Is Tokyo Skytree worth it at night?',
         (f'Today it is open {_ecd_st_hours(_ecd_t0)}. ' if _ecd_st_hours(_ecd_t0) else '')
         + (f'Sunset in Tokyo is at about {_ecd_ss_hm}. ' if _ecd_ss_hm else '')
         + 'Last entry is 1 hour before closing, and once you\'re up there\'s no time limit, so if you go up before sunset you can stay for dusk and the night view. '
         + (f'If you want the latest possible visit, Tokyo Tower is open until {_ecd_tt_close}.' if _ecd_tt_close else '')),
        ('Is Tokyo Skytree worth it on a cloudy day?',
         'This guide has no data on how clouds affect the view; the official site only says Mount Fuji is visible on clear days. '
         f'What matters for planning: online tickets are for a set date and slot, free to cancel only up to 31 days before (20% after that). '
         f'Buying at the counter on the day lets you decide once you see the weather, but costs ¥{_ecd_fee} more per ticket, '
         'and on busy days the counter may stop selling.'),
        ('Is SHIBUYA SKY worth it in the rain or if the rooftop is closed?',
         'The rooftop closes for strong wind, rain, snow, lightning, photochemical smog or high heat, possibly without notice, but the indoor observation corridor on the '
         "46th floor stays open. If the rooftop is closed during your entry slot, tickets from the official site can be cancelled free before you enter. "
         "Once you're in, there are no refunds or discounts for rooftop closures, wind or bad weather. Tickets from KKday or other agents follow that platform's rules."),
        ('Is SHIBUYA SKY worth it after sunset?',
         f'Entry from {_ecd_split} costs ¥{_ecd_sp["web_eve"]:,} online, so every after-dark slot is at that price. '
         + (f'It is open {_ecd_sky_hours}. ' if _ecd_sky_hours else '')
         + f"There's no time limit once you're in, so a slot just before {_ecd_split} at ¥{_ecd_sp['web_day']:,} lets you stay for sunset and after dark. "
           "You can't go back in once you leave."),
        ('Which ones can I buy at the door?',
         f'Tokyo Tower Main Deck: yes, at the same price as online and with no time slot. Skytree: yes, at the 4th-floor counter or ticket machines for ¥{_ecd_fee} '
         'more per ticket, though the counter may stop selling on busy days. '
         f'SHIBUYA SKY: the 14th-floor counter is ¥{_ecd_sp["win_day"] - _ecd_sp["web_day"]} more, and slots sold out online are sold out at the counter too.'),
        ('Which is open latest?',
         (f'Tokyo Tower, until {_ecd_tt_close} (last Main Deck entry {_ecd_ttw["main_last"]}). ' if _ecd_tt_close else '')
         + (f'SHIBUYA SKY is open {_ecd_sky_hours}. ' if _ecd_sky_hours else '')
         + (f'Skytree today: {_ecd_st_hours(_ecd_t0)}.' if _ecd_st_hours(_ecd_t0) else '')),
    ]

    _ECD_TK_KK = {'133300': ('SHIBUYA SKY admission ticket', 'Shibuya, Tokyo'),
                  '10759': ('Tokyo Skytree tickets: Tembo Deck and Tembo Galleria', 'Oshiage, Tokyo'),
                  '12271': ('Tokyo Tower Main Observatory ticket', 'Shibakoen, Tokyo')}
    _ecd_tk_ad = _ecd_kk([_ecd_sky['kkday']['id'], _ecd_str['kkday']['id'], _ecd_ttw['kkday']['id']], _ECD_TK_KK,
                         'en_tokyo-sky-vs-skytree-vs-tower', 'Tickets for all three on KKday',
                         "Another way to book. This site hasn't checked KKday's ticket types, prices or cancellation rules; go by the KKday page.",
                         '東京三塔比較頁')

    _ecd_tk_more = [x for x in (
        _ecd_link('/japan-shibuya-sky/', 'SHIBUYA SKY tickets: sunset times for the next two weeks and which slot to buy'),
        _ecd_link('/japan-skytree/', 'Tokyo Skytree tickets: daily prices and hours for the next two weeks'),
        _ecd_link('/japan-tokyo-tower/', "Tokyo Tower tickets: Main Deck or Top Deck, and tonight's lighting"),
        _ecd_link('/tokyo/observation-decks/', 'All Tokyo observation decks, including free ones'),
        _ecd_link('/tokyo/observation-decks/fuji-view/', 'Tokyo observation decks where you can see Mount Fuji'),
        '<a href="' + U('/en/osaka/umeda-sky-vs-harukas-300-vs-tsutenkaku/') + '">Osaka: Umeda Sky Building vs HARUKAS 300 vs Tsutenkaku</a>',
    ) if x]

    _ecd_tk_url = '/en/tokyo/shibuya-sky-vs-skytree-vs-tokyo-tower/'
    write(_ecd_tk_url.lstrip('/') + 'index.html',
      _ecd_head('SHIBUYA SKY vs Tokyo Skytree vs Tokyo Tower: Prices Today, Hours, Sunset, Rain Rules and Which to Pick',
                f'SHIBUYA SKY, Tokyo Skytree and Tokyo Tower side by side: height, adult price today, opening hours, open-air or not, what happens in rain, '
                f'booking and buying at the door, and which one suits sunset, night or a late visit. Updated daily from the official sites.',
                _ecd_tk_url, _ecd_ld(_ecd_tk_faq))
      + en_topnav(_ecd_tk_url)
      + '<h1>SHIBUYA SKY vs Tokyo Skytree vs Tokyo Tower: which one to pick</h1>'
      + '<p class="lede">Tokyo\'s three best-known paid observation decks, compared point by point. Everything here comes from the official sites, '
        'as used on our detail pages; today\'s prices, opening hours and sunset are recalculated every day. Where the official pages we use don\'t cover a point, '
        'the table says so instead of guessing.</p>'
      + '<div class="today">'
        f'<div class="tday">Japan time: {_ecd_md(_ecd_t0)}</div>'
        f'<div class="tans">Cheapest today: {_ecd_tk_cheap[0][1]}, ¥{_ecd_tk_cheap[0][0]:,}</div>'
        '<div class="tsub">'
        + (f'Sunset in Tokyo at {_ecd_ss_hm} (SHIBUYA SKY slot {_ecd_ss_slot}). ' if _ecd_ss_hm else '')
        + (f'Open latest: Tokyo Tower, until {_ecd_tt_close}.' if _ecd_tt_close else '') + '</div></div>'
      + '<div class="tldr"><ul>'
        '<li><b>Sunset in the open air</b>: SHIBUYA SKY, booked ahead.</li>'
        '<li><b>Highest view</b>: Skytree, 350 m and 450 m; cheaper online than at the counter.</li>'
        '<li><b>Late, cheap or no booking</b>: Tokyo Tower Main Deck.</li>'
        '</ul></div>'
      + '<h2>Side by side</h2>' + _ecd_tk_table
      + '<p class="disc">Prices are for one adult and include tax. Sunset is calculated for ground level in Tokyo; '
        'from the decks you\'ll see the sun go down a little later. '
        "\"Not covered\" means the official pages this guide relies on don't mention it; it doesn't mean no.</p>"
      + _ecd_tk_pick
      + _ecd_tk_ad
      + faq_visible(_ecd_tk_faq, 'FAQ')
      + ('<h2>More detail</h2><ul class="lede">' + ''.join(f'<li>{x}</li>' for x in _ecd_tk_more) + '</ul>' if _ecd_tk_more else '')
      + f'<p class="disc">Prices, hours and rules are as given by the official sites of SHIBUYA SKY (checked {_ecd_sky["checked"]}), '
        f'Tokyo Skytree (checked {_ecd_str["checked"]}) and Tokyo Tower (checked {_ecd_ttw["checked"]}); this summary may have gaps. '
        'This page is an independent summary of public information and has no connection with any of the three.</p>'
      + en_foot(bool(_ecd_tk_ad)))
    pages.append((_ecd_tk_url, 0.6))


# ======================= 大阪：梅田空中庭園 vs HARUKAS 300 vs 通天閣 =======================
if os.path.exists('kansai-decks.json') and os.path.exists('harukas.json'):
    _ECD_OS_OF = '186f3fd5'
    _ecd_kd = json.load(open('kansai-decks.json', encoding='utf-8'))
    _ecd_hr = json.load(open('harukas.json', encoding='utf-8'))
    _ecd_op = json.load(open('osakapass.json', encoding='utf-8')) if os.path.exists('osakapass.json') else {}
    _ecd_kp = {p['key']: p for p in _ecd_kd['paid']}
    _ecd_um, _ecd_ts = _ecd_kp.get('umeda'), _ecd_kp.get('tsutenkaku')
    # 周遊卡：osakapass.json 的 facilities／not_free，名稱比對同中文段 _kd_pass
    _ECD_PASS_NAME = {'umeda': '梅田藍天大廈', 'tsutenkaku': '通天閣展望台', 'harukas': 'HARUKAS'}
    _ecd_pass_zh = {}
    for _k, _n in _ECD_PASS_NAME.items():
        for _a, _b in list(_ecd_op.get('facilities', [])) + list(_ecd_op.get('not_free', [])):
            if _n in _a:
                _ecd_pass_zh[_k] = _b
                break
    _ECD_HR_KEYS = ('price', 'price_from', 'age', 'hours', 'last', 'door_sale', 'crowd', 'no_reentry', 'no_refund', 'web',
                    'discounts', 'edge', 'heliport', 'access', 'kkday')
    _ecd_os_h = _ecd_hash({
        'umeda': {k: v for k, v in (_ecd_um or {}).items() if k != 'special'},
        'tsutenkaku': {k: v for k, v in (_ecd_ts or {}).items() if k != 'special'},
        'harukas': {k: _ecd_hr.get(k) for k in _ECD_HR_KEYS},
        'pass': _ecd_pass_zh})
    if _ecd_os_h != _ECD_OS_OF:
        _en_todo.append(f'大阪三塔比較頁：kansai-decks（梅田、通天閣）／harukas.json／osakapass.json 改過'
                        f'（新雜湊 {_ecd_os_h}），對照 en_pages/compare-observation-decks.py 的英文後改 _ECD_OS_OF')

    if not (_ecd_um and _ecd_ts):
        _en_todo.append('大阪三塔比較頁：kansai-decks.json 找不到 umeda 或 tsutenkaku，英文頁這次不產')

if os.path.exists('kansai-decks.json') and os.path.exists('harukas.json') and _ecd_um and _ecd_ts:
    _ecd_t0 = _ECD_JST
    _ecd_days = [_ecd_t0 + datetime.timedelta(days=i) for i in range(_ECD_N)]
    for _e in (_ecd_um, _ecd_ts):
        for _f in ('closed_rule', 'hours_table', 'stop', 'known_until', 'wd_hours', 'hours_we', 'md_special', 'price_we', 'rope_table', 'price_cell'):
            if _f in _e:
                _en_todo.append(f'大阪三塔比較頁：{_e["key"]} 多了 {_f} 規則，英文頁的逐日時間沒算它')

    def _ecd_in_md(d, a, b):
        md = d.strftime('%m-%d')
        return (a <= md <= b) if a <= b else (md >= a or md <= b)

    # 特別營業日括號裡的中文
    _ECD_SPN = {'設施點檢': 'facility inspection'}

    def _ecd_sp_tr(s):
        m = re.match(r'^(.*?)（(.+?)）$', s)
        base, note = (m.group(1), m.group(2)) if m else (s, None)
        t = _ecd_tr(base)
        if t is None or (note and note not in _ECD_SPN):
            return None
        return t + (f' ({_ECD_SPN[note]})' if note else '')

    _ECD_YE = ' (New Year hours: check the official site)'

    def _ecd_os_hours(e, d, last=True):
        """(英文時間, 是不是特別日)"""
        iso = d.isoformat()
        if any(_ecd_in_md(d, a, b) for a, b in e.get('closed_md', [])) or iso in e.get('closed_dates', []):
            return 'Closed', True
        if iso in e.get('special', {}):
            t = _ecd_sp_tr(e['special'][iso])
            if t is None:
                _en_todo.append(f'大阪三塔比較頁：{e["key"]} {iso} 的特別營業「{e["special"][iso]}」沒有英文')
                return 'Special hours: check the official site', True
            return t, True
        t = _ecd_tr(e['hours'])
        if t is None:
            _en_todo.append(f'大阪三塔比較頁：{e["key"]} 營業時間「{e["hours"]}」沒有英文')
            return 'Check the official site', False
        if last and e.get('last'):
            t += f', last entry {e["last"]}'
        if e.get('ye_caveat') and (d.month, d.day) in ((12, 31), (1, 1)):
            return t + _ECD_YE, True
        return t, False

    def _ecd_os_price(e, d):
        iso = d.isoformat()
        pp = e.get('price_peak')
        if pp and _ecd_in_md(d, pp['from'], pp['to']):
            return pp['adult']
        px = e.get('price_xmas')
        if px and px['from'] <= iso <= px['to']:
            return px['adult']
        return e['price_adult']

    # HARUKAS 補成同樣的欄位（同中文段 _kh：ye_caveat 也照中文段）
    _ecd_hp = _ecd_hr['price']
    _ecd_hk = {'key': 'harukas', 'hours': _ecd_hr['hours'], 'last': _ecd_hr['last'], 'ye_caveat': True,
               'price_adult': _ecd_hp['door'][0]}

    _ECD_OS = [('umeda', _ecd_um, 'Umeda Sky Building'), ('harukas', _ecd_hk, 'HARUKAS 300'), ('tsutenkaku', _ecd_ts, 'Tsutenkaku')]
    _ECD_OS_COLS = [n for _, _, n in _ECD_OS]

    # 接下來 90 天時間或票價和平常不一樣的日子
    _ecd_os_exc = []
    for _d in _ecd_days:
        _bits = []
        for _k, _e, _n in _ECD_OS:
            _h, _sp = _ecd_os_hours(_e, _d)
            _x = []
            if _sp:
                _x.append('check the official site for New Year hours' if _h.endswith(_ECD_YE) else _h)
            if _ecd_os_price(_e, _d) != _e['price_adult']:
                _x.append(f'adult ¥{_ecd_os_price(_e, _d):,}')
            if _x:
                _bits.append(f'{_n}: ' + ', '.join(_x))
        if _bits:
            _ecd_os_exc.append((_d, '; '.join(_bits)))
    _ecd_os_exc_tbl = ''
    if _ecd_os_exc:
        _ecd_os_exc_tbl = ('<div class="tw narrow"><table class="wrapt"><tr><th>Date</th><th>What\'s different</th></tr>'
                           + ''.join(f'<tr><td class="nm"><b>{_ecd_md(d)}</b></td><td>{_ECD_E(t)}</td></tr>' for d, t in _ecd_os_exc)
                           + '</table></div>')

    # 票價範圍（90 天）
    def _ecd_os_range(e):
        ps = [_ecd_os_price(e, d) for d in _ecd_days]
        return min(ps), max(ps)

    _ecd_ts_lo, _ecd_ts_hi = _ecd_os_range(_ecd_ts)
    _ecd_um_today = _ecd_os_price(_ecd_um, _ecd_t0)
    _ecd_ts_today = _ecd_os_price(_ecd_ts, _ecd_t0)
    _ecd_hr_today = _ecd_hp['door'][0]
    _ecd_hr_adv = _ecd_hp['web_adv'][0]
    _ecd_pp = _ecd_ts.get('price_peak')

    _ecd_um_price_cell = f'<b>¥{_ecd_um_today:,}</b><small>The official page doesn\'t give an online price</small>'
    _ecd_hr_price_cell = (f'<b>¥{_ecd_hr_today:,}</b> on the day'
                          f'<small>¥{_ecd_hr_adv:,} if bought on the official site by the day before</small>')
    _ecd_ts_price_cell = (f'<b>¥{_ecd_ts_today:,}</b> today'
                          + (f'<small>¥{_ecd_pp["adult"]:,} from {_ecd_m(datetime.date(2000, int(_ecd_pp["from"][:2]), int(_ecd_pp["from"][3:])))} '
                             f'to {_ecd_m(datetime.date(2000, int(_ecd_pp["to"][:2]), int(_ecd_pp["to"][3:])))}; '
                             f'¥{_ecd_ts["price_adult"]:,} the rest of the year</small>' if _ecd_pp else ''))

    def _ecd_os_hcell(e):
        h, sp = _ecd_os_hours(e, _ecd_t0)
        return _ECD_E(h)

    # 大阪周遊卡（osakapass.json）
    _ECD_PASS = {'免費，但要在 15:00 前入場；15:00 以後出示周遊卡打 9 折': 'Free if you enter before 15:00; from 15:00, 10% off when you show the pass',
                 '免費，當天到現場窗口換入場時段券': 'Free; exchange the pass at the window on the day for an entry-slot ticket',
                 '不是免費，出示周遊卡入場費打 9 折（不能和其他折扣併用）': 'Not free, but 10% off admission when you show the pass (not combinable with other discounts)'}

    def _ecd_pass(k):
        z = _ecd_pass_zh.get(k)
        if not z:
            return None
        if z not in _ECD_PASS:
            _en_todo.append(f'大阪三塔比較頁：周遊卡「{z}」沒有英文')
            return None
        return _ECD_PASS[z]

    _ecd_pass_cells = [_ecd_pass(k) for k, _, _ in _ECD_OS]
    _ecd_pass_link = EN_PAGES.get('/osaka/amazing-pass/')

    # 文字欄位：英文以 kansai-decks.json／harukas.json 的中文為準（雜湊保護）
    _ECD_OS_NEAR = {'umeda': '7 min walk from JR Osaka Station (3rd-floor Renrakubashi exit); 9 min from Hankyu Osaka-umeda Station and subway Umeda Station',
                    'harukas': 'Walk from JR Tennoji Station, subway Tennoji Station or Kintetsu Osaka-Abenobashi Station (minutes not stated); '
                               'a shuttle elevator from B1 or 2F goes up to the 16th-floor ticket counter',
                    'tsutenkaku': '3 min walk from exit 3 of Ebisucho Station (Sakaisuji Line); 6 min from Dobutsuen-mae Station and JR Shin-Imamiya Station'}
    _ecd_ss_os = _ecd_sun(_ecd_t0, 34.6937, 135.5023)
    _ecd_ss_os_hm = _ecd_hm(_ecd_ss_os) if _ecd_ss_os is not None else None
    _ecd_ed = _ecd_hr['edge']
    _ecd_ed_on = _ecd_ed.get('season_from', '') <= _ecd_t0.isoformat() <= _ecd_ed.get('season_until', '')
    _ecd_hp2 = _ecd_hr['heliport']

    # 最晚關門
    def _ecd_close(e):
        t = _ecd_tr(e['hours'])
        return t.split('–')[1] if t else None
    _ecd_os_close = sorted([(_ecd_min(_ecd_close(e)), n, _ecd_close(e), e.get('last')) for k, e, n in _ECD_OS if _ecd_close(e)], reverse=True)

    _ecd_os_rows = [
        ('Where the view is', ['39th and 40th floors and the rooftop level above them',
                               'Top of Abeno Harukas, a 300 m building; tickets and entry gates on the 16th floor',
                               "4th-floor 'Light' and 5th-floor 'Golden' observation decks, plus a special open-air deck above them"]),
        ('Adult price', [_ecd_um_price_cell, _ecd_hr_price_cell, _ecd_ts_price_cell]),
        (f'Hours today ({_ecd_m(_ecd_t0)})', [_ecd_os_hcell(e) for _, e, _ in _ECD_OS]),
        ('Open air', ['Yes: the two towers are joined at the top by an open-air ring corridor you can walk all the way round',
                      'The observatory: not covered by the official pages this guide uses'
                      f'<small>EDGE, a separate outdoor walk at the very top (¥{_ecd_ed["price"]:,}), runs only in season and is cancelled for rain, strong wind or snow</small>',
                      'Yes: the special open-air deck above the main decks']),
        ('Buying a ticket', ['Online on the official site, or buy on site',
                             'Same-day tickets at the 16th-floor counter, first come first served (on very busy days numbered tickets are handed out, '
                             'or same-day sales may stop); online by the day before for the lower price. No refunds, no re-entry',
                             'You choose an entry time slot when you buy, at the window on site too']),
        ('Child price', [f'¥{int(re.search(r"小學生 ([0-9,]+) 円", _ecd_um["price_detail"]).group(1).replace(",", "")):,} (age 4 to elementary school); under 4 free'
                         if re.search(r'小學生 ([0-9,]+) 円', _ecd_um['price_detail']) else 'See the official site',
                         f'¥{_ecd_hp["door"][1]:,} on the day, ¥{_ecd_hp["web_adv"][1]:,} online in advance (ages 6 to 14); 5 and under free',
                         f'¥{int(re.search(r"5～14 歲 ([0-9,]+) 円", _ecd_ts["price_detail"]).group(1).replace(",", "")):,} (ages 5 to 14)'
                         if re.search(r'5～14 歲 ([0-9,]+) 円', _ecd_ts['price_detail']) else 'See the official site']),
        ('Nearest station', [_ECD_E(_ECD_OS_NEAR[k]) for k, _, _ in _ECD_OS]),
    ]
    if any(_ecd_pass_cells):
        _ecd_os_rows.insert(4, ('With the Osaka Amazing Pass', [_ECD_E(x) if x else 'See the official pass site' for x in _ecd_pass_cells]))
    _ecd_os_table = _ecd_table(_ECD_OS_COLS, _ecd_os_rows)

    _ecd_os_cheap = sorted([(_ecd_um_today, 'Umeda Sky Building'), (_ecd_hr_today, 'HARUKAS 300 (on the day)'), (_ecd_ts_today, 'Tsutenkaku')])
    _ecd_um_pass, _ecd_hr_pass, _ecd_ts_pass = _ecd_pass_cells
    _ecd_hr_link = _ecd_link('/osaka/abeno-harukas/', 'Abeno Harukas 300 tickets guide')

    _ecd_os_pick = (
        '<h2>Pick the Umeda Sky Building if you want to walk around in the open air, late</h2>'
        '<ul class="lede">'
        '<li>The two towers are joined at the top by an open-air ring corridor that you can walk all the way round for a view of Osaka at night.</li>'
        f'<li>Open until {_ecd_close(_ecd_um)} (last entry {_ecd_um["last"]}), the latest of the three and one of the latest-closing decks in central Osaka.</li>'
        + (f'<li>Osaka Amazing Pass: {_ECD_E(_ecd_um_pass)}.</li>' if _ecd_um_pass else '')
        + '</ul>'
        + '<h2>Pick HARUKAS 300 if you want the 300 m building and can buy a day ahead</h2>'
        '<ul class="lede">'
        f'<li>It\'s the observatory at the top of Abeno Harukas in Tennoji, a 300 m building. Tickets bought on the official site by the day before are ¥{_ecd_hr_adv:,} '
        f'instead of ¥{_ecd_hr_today:,}, and are valid for 30 days from the day after purchase with no date to choose.</li>'
        '<li>Same-day tickets are sold only at the 16th-floor counter, first come first served; on very busy days there may be numbered tickets or no same-day sales. '
        'No refunds, and no re-entry once you leave.</li>'
        + (f'<li>EDGE, the outdoor walk at the very top, costs ¥{_ecd_ed["price"]:,} on top of admission and runs on weekends and national holidays until '
           f'{_ecd_m(datetime.date.fromisoformat(_ecd_ed["season_until"]))}; it is cancelled for rain, strong wind or snow, with a full refund.</li>'
           if _ecd_ed_on else '')
        + f'<li>A heliport tour on the roof (¥{_ecd_hp2["price"]:,}, about 25 minutes) is signed up for on the day at the 60th-floor service counter, '
          'and is cancelled in bad weather.</li>'
        + (f'<li>Osaka Amazing Pass: {_ECD_E(_ecd_hr_pass)}.</li>' if _ecd_hr_pass else '')
        + (f'<li>More on discounts, EDGE and the heliport in our {_ecd_hr_link}.</li>' if _ecd_hr_link else '')
        + '</ul>'
        + '<h2>Pick Tsutenkaku if you want the cheapest, or you\'re in Shinsekai</h2>'
        '<ul class="lede">'
        f'<li>¥{_ecd_ts["price_adult"]:,} for adults'
        + (f' (¥{_ecd_pp["adult"]:,} over the New Year period)' if _ecd_pp else '')
        + ', the cheapest of the three, and it is the landmark of Shinsekai.</li>'
        '<li>Above the 4th and 5th-floor decks there\'s a special open-air deck. There\'s also the TOWER SLIDER, a slide that spirals round the tower from the 3rd floor '
        '(22 m up) to the basement in about 10 seconds; it costs extra.</li>'
        '<li>Every ticket has an entry time slot, including tickets bought at the window on site.</li>'
        + (f'<li>Osaka Amazing Pass: {_ECD_E(_ecd_ts_pass)}.</li>' if _ecd_ts_pass else '')
        + '</ul>')

    _ecd_os_faq = [
        ('Umeda Sky Building vs Abeno Harukas: which is better?',
         f'They differ in how you see the view and how you buy. The Umeda Sky Building has an open-air ring corridor joining its two towers at the top, '
         f'is open until {_ecd_close(_ecd_um)} and costs ¥{_ecd_um_today:,}. HARUKAS 300 is at the top of the 300 m Abeno Harukas building, is open until '
         f'{_ecd_close(_ecd_hk)} and costs ¥{_ecd_hr_today:,} on the day, or ¥{_ecd_hr_adv:,} if you buy on the official site by the day before.'),
        ('Umeda Sky Building or HARUKAS 300: which is cheaper?',
         f'On the day, the Umeda Sky Building (¥{_ecd_um_today:,}) is cheaper than HARUKAS 300 (¥{_ecd_hr_today:,}). Bought online by the day before, '
         f'HARUKAS 300 is ¥{_ecd_hr_adv:,}, ' + ('cheaper than Umeda. ' if _ecd_hr_adv < _ecd_um_today else 'still not cheaper than Umeda. ')
         + (f'With the Osaka Amazing Pass, the Umeda Sky Building is free if you enter before 15:00, while HARUKAS 300 is 10% off.'
            if _ecd_um_pass and _ecd_hr_pass and _ecd_um_pass.startswith('Free') and _ecd_hr_pass.startswith('Not free') else '')),
        ('Umeda Sky Building vs Tsutenkaku: which should I visit?',
         f'Tsutenkaku is cheaper (¥{_ecd_ts_today:,} today) and has a special open-air deck and the TOWER SLIDER; every ticket has an entry time slot. '
         f'The Umeda Sky Building (¥{_ecd_um_today:,}) has the open-air ring corridor and is open later, until {_ecd_close(_ecd_um)} '
         f'against {_ecd_close(_ecd_ts)} at Tsutenkaku.'),
        ('Which ones are free with the Osaka Amazing Pass?',
         ' '.join(f'{n}: {p}.' for (_, _, n), p in zip(_ECD_OS, _ecd_pass_cells) if p) or 'See the Osaka Amazing Pass official site.'),
        ('Which is open latest?',
         '; '.join(f'{n} until {c}' + (f' (last entry {l})' if l else '') for _, n, c, l in _ecd_os_close)
         + '. Special hours on some dates are listed on this page.'),
        ('Do I need to book?',
         'Umeda Sky Building: online tickets on the official site, or buy on site. HARUKAS 300: same-day tickets at the 16th-floor counter, or online by the day before '
         f'for ¥{_ecd_hr_adv:,}. Tsutenkaku: you choose an entry time slot when you buy, at the window on site too.'),
    ]

    _ECD_OS_KK = {'22352': ('Umeda Sky Building Kuchu Teien Observatory ticket', 'Umeda, Osaka'),
                  '19513': ('Abeno Harukas 300 observatory ticket', 'Tennoji, Osaka'),
                  '174504': ('Tsutenkaku admission ticket', 'Shinsekai, Osaka')}
    _ecd_os_ids = []
    for _u in ((_ecd_um.get('kkday') or {}).get('url', ''), (_ecd_hr.get('kkday') or {}).get('url', ''), (_ecd_ts.get('kkday') or {}).get('url', '')):
        _m = re.search(r'/product/(\d+)', _u)
        if _m:
            _ecd_os_ids.append(_m.group(1))
    _ecd_os_ad = _ecd_kk(_ecd_os_ids, _ECD_OS_KK, 'en_osaka-umeda-vs-harukas-vs-tsutenkaku', 'Tickets for all three on KKday',
                         "Another way to book. This site hasn't checked KKday's ticket types, prices or cancellation rules; go by the KKday page.",
                         '大阪三塔比較頁')

    _ecd_os_more = [x for x in (
        _ecd_link('/osaka/abeno-harukas/', 'Abeno Harukas 300 tickets: web discount, EDGE and the heliport'),
        _ecd_link('/osaka/amazing-pass/', 'Osaka Amazing Pass: which places are free'),
        _ecd_link('/osaka/observation-decks/', 'All Osaka observation decks, including free ones'),
        _ecd_link('/kansai/observation-decks/', 'Kansai observation decks: Osaka, Kyoto, Kobe and more'),
        '<a href="' + U('/en/tokyo/shibuya-sky-vs-skytree-vs-tokyo-tower/') + '">Tokyo: SHIBUYA SKY vs Tokyo Skytree vs Tokyo Tower</a>',
    ) if x]

    _ecd_os_url = '/en/osaka/umeda-sky-vs-harukas-300-vs-tsutenkaku/'
    write(_ecd_os_url.lstrip('/') + 'index.html',
      _ecd_head('Umeda Sky Building vs HARUKAS 300 vs Tsutenkaku: Prices, Hours, Osaka Amazing Pass and Which to Pick',
                'The Umeda Sky Building, Abeno Harukas 300 and Tsutenkaku side by side: adult price today, opening hours, open-air or not, how to buy, '
                'what the Osaka Amazing Pass gets you at each, and dates with special hours or prices in the next 90 days. Updated daily from the official sites.',
                _ecd_os_url, _ecd_ld(_ecd_os_faq))
      + en_topnav(_ecd_os_url)
      + '<h1>Umeda Sky Building vs HARUKAS 300 vs Tsutenkaku: which one to pick</h1>'
      + '<p class="lede">Osaka\'s three best-known paid viewpoints, compared point by point. Everything here comes from the official sites, as used on our '
        'Osaka guides; today\'s prices and hours are recalculated every day. Where the official pages we use don\'t cover a point, the table says so instead of guessing.</p>'
      + '<div class="today">'
        f'<div class="tday">Japan time: {_ecd_md(_ecd_t0)}</div>'
        f'<div class="tans">Cheapest today: {_ecd_os_cheap[0][1]}, ¥{_ecd_os_cheap[0][0]:,}</div>'
        '<div class="tsub">'
        + (f'Sunset in Osaka at {_ecd_ss_os_hm}. ' if _ecd_ss_os_hm else '')
        + (f'Open latest: {_ecd_os_close[0][1]}, until {_ecd_os_close[0][2]}.' if _ecd_os_close else '') + '</div></div>'
      + '<div class="tldr"><ul>'
        '<li><b>Open-air walk and the latest closing</b>: Umeda Sky Building.</li>'
        f'<li><b>The 300 m building</b>: HARUKAS 300; buy online by the day before for ¥{_ecd_hr_adv:,}.</li>'
        '<li><b>Cheapest, with a slide</b>: Tsutenkaku in Shinsekai.</li>'
        '</ul></div>'
      + '<h2>Side by side</h2>' + _ecd_os_table
      + '<p class="disc">Prices are for one adult and include tax. Sunset is calculated for ground level in Osaka. '
        "\"Not covered\" means the official pages this guide relies on don't mention it; it doesn't mean no.</p>"
      + (f'<h2>Dates with different hours or prices (next {_ECD_N} days)</h2>' + _ecd_os_exc_tbl
         + '<p class="disc">Any date not listed has the regular hours and prices shown above.</p>' if _ecd_os_exc_tbl else '')
      + _ecd_os_pick
      + _ecd_os_ad
      + faq_visible(_ecd_os_faq, 'FAQ')
      + ('<h2>More detail</h2><ul class="lede">' + ''.join(f'<li>{x}</li>' for x in _ecd_os_more) + '</ul>' if _ecd_os_more else '')
      + f'<p class="disc">Prices, hours and rules are as given by the official sites of the Umeda Sky Building and Tsutenkaku (checked {_ecd_kd["checked"]}) '
        f'and HARUKAS 300 (checked {_ecd_hr["checked"]}); this summary may have gaps. '
        'This page is an independent summary of public information and has no connection with any of the three.</p>'
      + en_foot(bool(_ecd_os_ad)))
    pages.append((_ecd_os_url, 0.6))
