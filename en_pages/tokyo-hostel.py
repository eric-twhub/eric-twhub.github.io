# page: /tokyo/hostel/ | Cheap places to stay in Tokyo: 8 areas compared | Where to stay
# 東京平價住宿（跨區比較）英文版。結構與文字跟中文 hostels.json（HS）走，價格另用英文專用的日圓快照：
# en_pages/data/tokyo-hotels-en.json（hotels 以中文 json 的 name 為 key，price 為 null 表示那組日期訂不到）。
# 中文頁是台幣、樣本日期也不同，所以英文頁所有「最便宜、幾倍、排名」都用日圓資料當場算，不沿用中文句子。
# _EHS_OF 是翻譯當時 hostels.json（不含 checked、_說明）加上中文 FAQ 的雜湊：中文改了會印「英文版待更新」；
# 英文對照表（_EHS_*）缺的那一項英文頁先不放，並列進待更新。英文價格超過 120 天也會提醒重查。
# 刻意不放：分享圖卡（中文圖）、訂房比價（只有中文頁）、台灣虎航航班與各地開櫃規定、台灣連假與台日中韓撞期連結、
# 機票與早去晚回的互連、bad_cheap 裡英文資料 en 為 null 的兩家（Booking 搜不到）。
# gen.py 後段（觀景台）把 HS 重用成別的資料，所以這裡自己再讀一次 hostels.json。
if os.path.exists('hostels.json') and '_hs_faq' in globals() and os.path.exists('en_pages/data/tokyo-hotels-en.json'):
    _EHS_OF = '5055e9ac'
    _EHS_Z = json.load(open('hostels.json', encoding='utf-8'))
    _EHS_D = json.load(open('en_pages/data/tokyo-hotels-en.json', encoding='utf-8'))
    _EHS_H = _EHS_D['hotels']
    _ehs_s = _EHS_D['sample']; _ehs_as = _EHS_D['airport_sample']; _ehs_n = _ehs_s['nights']
    _ehs_r = _EHS_Z['redeye']; _ehs_ap = _EHS_Z['airport']
    _EHS_SM = '<br><small style="color:var(--dim)">'

    _ehs_src = {k: v for k, v in _EHS_Z.items() if k not in ('checked', '_說明')}
    _ehs_h = hashlib.sha1(json.dumps([_ehs_src, _hs_faq], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ehs_h != _EHS_OF:
        _en_todo.append(f'東京平價住宿：hostels.json 或中文 FAQ 改過（新雜湊 {_ehs_h}），對照英文更新後改 _EHS_OF')
    if (NOW.date() - datetime.date.fromisoformat(_EHS_D['checked'])).days > 120:
        _en_todo.append('東京平價住宿：英文版日圓價格超過 120 天，要重查 en_pages/data/tokyo-hotels-en.json')

    def _ehs_d(d, year=True):
        return _en_md(d) + (f', {d[:4]}' if year else '')

    def _ehs_span(a, b):
        return (f'{_en_md(a)} to {_ehs_d(b)}' if a[:4] == b[:4] else f'{_ehs_d(a)} to {_ehs_d(b)}')

    _ehs_y = lambda n: f'¥{n:,}'
    _ehs_ck = _ehs_d(_EHS_D['checked'])       # 英文價格查證日
    _ehs_zck = _ehs_d(_EHS_Z['checked'])          # 中文細項、櫃檯、評語的查證日

    # 連結不能帶已經過去的日期：照中文 budget-hotel 的作法，過期就改帶約一個月後的週日起算同樣晚數
    _ehs_ci, _ehs_co = _ehs_s['checkin'], _ehs_s['checkout']
    _ehs_aci, _ehs_aco = _ehs_as['checkin'], _ehs_as['checkout']
    if datetime.date.fromisoformat(_ehs_ci) <= NOW.date() + datetime.timedelta(days=3):
        _ehs_dd = NOW.date() + datetime.timedelta(days=30)
        _ehs_dd += datetime.timedelta(days=(6 - _ehs_dd.weekday()) % 7)
        _ehs_ci = _ehs_dd.isoformat()
        _ehs_co = (_ehs_dd + datetime.timedelta(days=_ehs_n)).isoformat()
    if datetime.date.fromisoformat(_ehs_aci) <= NOW.date() + datetime.timedelta(days=3):
        _ehs_aci = _ehs_co
        _ehs_aco = (datetime.date.fromisoformat(_ehs_co) + datetime.timedelta(days=_ehs_as['nights'])).isoformat()

    _ehs_aff = {k: v for k, v in urllib.parse.parse_qsl(urllib.parse.urlsplit(P['hotel']['template']).query)
                if k in ('Allianceid', 'SID', 'trip_sub3')}

    def _ehs_trip(hid, sub, ci, co):
        q = {'cityId': _EHS_Z['city_id'], 'hotelId': hid, 'checkIn': ci, 'checkOut': co,
             'adult': _ehs_s['adult'], 'children': 0, 'crn': 1, 'curr': 'JPY', 'locale': 'en-US'}
        q.update(_ehs_aff)
        q['trip_sub1'] = 'en_' + sub
        return 'https://www.trip.com/hotels/detail/?' + urllib.parse.urlencode(q)

    # 列表頁：同中文，只留青年旅社（TAG_519）與膠囊旅館（TAG_520），依含稅價排序
    _ehs_list = ('https://www.trip.com/hotels/list?' + urllib.parse.urlencode(
        {'cityId': _EHS_Z['city_id'], 'countryId': 78, 'searchType': 'CT', 'checkin': _ehs_ci, 'checkout': _ehs_co,
         'crn': 1, 'adult': _ehs_s['adult'], 'curr': 'JPY', 'locale': 'en-US'})
        + '&listFilters=75~TAG_519*75*519,75~TAG_520*75*520,17~3*17*3'
        + ''.join(f'&{k}={v}' for k, v in _ehs_aff.items()) + '&trip_sub1=en_tokyo-hostel-list')

    def _ehs_bk(zname, zurl=''):
        """Booking 英文頁（查價來源，沒有分潤）。slug 先看英文資料的 booking_slugs，沒有就從中文 json 的 Booking 網址取。"""
        slug = _EHS_D.get('booking_slugs', {}).get(zname)
        if not slug and 'booking.com/hotel/jp/' in (zurl or ''):
            slug = zurl.split('booking.com/hotel/jp/')[1].split('.')[0]
        return f'https://www.booking.com/hotel/jp/{slug}.en-gb.html' if slug else ''

    def _ehs_btn(url, lab, aff=False):
        rel = 'nofollow noopener sponsored' if aff else 'nofollow noopener'
        return f'<a class="btn" href="{html.escape(url)}" target="_blank" rel="{rel}">{lab}</a>'

    _EHS_AREA = {'上野': 'Ueno', '淺草': 'Asakusa', '東京鐵塔': 'Tokyo Tower area', '南千住': 'Minami-Senju',
                 '橫濱': 'Yokohama', '押上': 'Oshiage', '池袋': 'Ikebukuro', '新宿': 'Shinjuku'}
    # 每區代表：中文 name → (地點說明, 這一家的說明)。說明只放不靠價格的事；靠價格或評分的句子在下面當場算。
    _EHS_PICK = {
     'Hotel Tomariya Ueno': ('950 m from Ueno Park Station',
        'Staff 9.2 and value for money 8.7; the lowest of its six sub-scores is 8.4, so no weak spot.'),
     'plat hostel keikyu asakusa karin': ('400 m from Asakusa Station',
        'On Agoda: 8.9, 95% would recommend, 98% of comments on service and 100% on value for money positive. Cleanliness 9.2.'),
     'Akasaka Guesthouse HIVE': ('Akasaka, near the subway',
        'In our September 2026 search, the only place in Minato ward within budget with both a high enough score and enough reviews.'),
     '明月酒店 Hotel Meigetsu': ('450 m from Minami-Senju Station (about a 10-minute walk in practice)',
        'Cleanliness 9.0, service 9.2, value for money 9.1; has a small shared bath and a kitchen.'),
     '橫濱中華街 Global Cabin': ('Inside Yokohama Chinatown',
        'Part of the Dormy Inn group, with a large shared bath; all six sub-scores 8.8 or higher. You also pay for a daily round trip to central Tokyo.'),
     'Wise Owl Hostels River Tokyo': ('250 m from Honjo-azumabashi Station, 850 m from Oshiage Station',
        'Tokyo Skytree is 650 m away; café and bar on the ground floor.'),
     '可米旅館 Kimi Ryokan': ('550 m from Ikebukuro Station',
        '⚠️ Curfew from 01:00 to 07:00.'),
    }
    _EHS_MISS = {'新宿': 'Within 3 km, nothing rated 8.0 or higher that isn\'t a dorm or women-only'}

    _ehs_rows = []   # (中文 area dict, 英文資料, 英文說明)
    for a in _EHS_Z['areas']:
        if not a.get('name'):
            continue
        e, p = _EHS_H.get(a['name']), _EHS_PICK.get(a['name'])
        if not e or not e.get('en') or not p or a['area'] not in _EHS_AREA:
            _en_todo.append(f'東京平價住宿：區代表「{a["area"]}・{a["name"]}」沒有英文或日圓價格')
            continue
        _ehs_rows.append((a, e, p))
    _ehs_hit = sorted([r for r in _ehs_rows if r[1].get('price')], key=lambda r: r[1]['price'])
    _ehs_nop = [r for r in _ehs_rows if not r[1].get('price')]
    _ehs_lo = _ehs_hit[0]
    _ehs_by = {r[0]['area']: r for r in _ehs_rows}
    _ehs_bscore = [r[1]['score'] for r in _ehs_rows if r[1].get('score_src', 'Booking') == 'Booking' and r[1].get('score')]

    def _ehs_score(e):
        src = e.get('score_src', 'Booking')
        return (f'{e["score"]}{_EHS_SM}{e["reviews"]:,} reviews'
                + (f' on {html.escape(src)}' if src != 'Booking' else '') + '</small>')

    def _ehs_price(e, transport=False):
        if not e.get('price'):
            return '<small>No rooms on Booking.com for these dates</small>'
        return (f'<b>{_ehs_y(e["price"])}</b>'
                + (f'{_EHS_SM}{html.escape(e["deal"])}</small>' if e.get('deal') else '')
                + (f'{_EHS_SM}Trip.com price</small>' if e.get('src') == 'Trip.com' else '')
                + (f'{_EHS_SM}+ a daily round trip to central Tokyo</small>' if transport else ''))

    def _ehs_link(a):
        if a.get('trip_id'):
            return _ehs_btn(_ehs_trip(a['trip_id'], 'tokyo-area-' + a['trip_id'], _ehs_ci, _ehs_co), 'Check on Trip.com', True)
        u = _ehs_bk(a['name'], a.get('url'))
        return _ehs_btn(u, 'Check on Booking.com') if u else ''

    _ehs_tbl = ''.join(
        f'<tr><td><b>{_EHS_AREA[a["area"]]}</b></td>'
        f'<td>{html.escape(e["en"])}{_EHS_SM}{html.escape(" · ".join(x for x in (e.get("room"), p[0]) if x))}</small></td>'
        f'<td>{_ehs_score(e)}</td><td>{_ehs_price(e, bool(a.get("transport")))}</td><td>{_ehs_link(a)}</td></tr>'
        for a, e, p in _ehs_hit + _ehs_nop)
    _ehs_tbl += ''.join(f'<tr><td><b>{_EHS_AREA[a["area"]]}</b></td><td colspan="4">{html.escape(_EHS_MISS[a["area"]])} '
                        f'(our search on {_ehs_zck}).</td></tr>'
                        for a in _EHS_Z['areas'] if not a.get('name') and a['area'] in _EHS_MISS)
    for a in _EHS_Z['areas']:
        if not a.get('name') and a['area'] not in _EHS_MISS:
            _en_todo.append(f'東京平價住宿：沒有代表的區「{a["area"]}」沒有英文說明')

    # 每區說明：靠價格與評分的那一句當場算
    def _ehs_extra(a, e):
        out = []
        if (a, e) == _ehs_lo[:2]:
            out.append('Cheapest of the areas on these dates.')
        if e.get('score_src', 'Booking') == 'Booking' and _ehs_bscore and e['score'] == max(_ehs_bscore):
            out.append('Highest Booking.com score in the table.')
        if e['reviews'] == max(r[1]['reviews'] for r in _ehs_rows):
            out.append('More reviews than any other place in the table.')
        ms = _ehs_by.get('南千住')
        if a['area'] == '池袋' and ms and e.get('price') and ms[1].get('price'):
            out.append(f'At {_ehs_y(e["price"])} it costs {e["price"] / ms[1]["price"]:.1f} times as much as '
                       f'{ms[1]["en"]} in Minami-Senju ({_ehs_y(ms[1]["price"])}).')
        if not e.get('price'):
            out.append('No rooms on Booking.com for our sample dates.')
        return ' '.join(out)

    _ehs_why = ''.join(f'<li><b>{_EHS_AREA[a["area"]]}: {html.escape(e["en"])}</b> {html.escape(p[1])} '
                       f'{html.escape(_ehs_extra(a, e))}</li>' for a, e, p in _ehs_hit + _ehs_nop)

    # 低分的便宜住宿：英文資料 en 為 null（Booking 搜不到）的不放
    _ehs_bad = sorted([(r, _EHS_H[r['name']]) for r in _EHS_Z['bad_cheap']['rows']
                       if (_EHS_H.get(r['name']) or {}).get('en') and _EHS_H[r['name']].get('price')
                       and r['area'] in _EHS_AREA], key=lambda x: x[1]['score'])
    for r in _EHS_Z['bad_cheap']['rows']:
        if r['name'] not in _EHS_H:
            _en_todo.append(f'東京平價住宿：低分清單「{r["name"]}」沒有英文資料')
    _ehs_bad_tbl = ''.join(
        f'<tr><td>{_EHS_AREA[r["area"]]}</td><td>{html.escape(e["en"])}{_EHS_SM}{html.escape(e.get("room", ""))}</small></td>'
        f'<td class="lose"><b>{e["score"]}</b>{_EHS_SM}{e["reviews"]:,} reviews</small></td>'
        f'<td>{_ehs_y(e["price"])}</td></tr>' for r, e in _ehs_bad)
    _ehs_bad_rv = [e['reviews'] for _, e in _ehs_bad]
    _ehs_bad_all_more = _ehs_bad and all(e['price'] > _ehs_lo[1]['price'] for _, e in _ehs_bad)

    # 兩個平台的評分落差：中文資料、中文查證日（只有評分，沒有價格）
    _EHS_PG = {'新宿區役所前膠囊': 'Shinjuku Kuyakusho-mae Capsule Hotel', 'OCICA 押上': 'OCICA Oshiage',
               'A16 旅舍': 'A16 hostel', 'MyCUBE 藏前': 'MyCUBE Kuramae', 'CITAN 旅舍': 'CITAN hostel'}
    _ehs_pg = sorted([r for r in _EHS_Z['platform_gap']['rows'] if r['name'] in _EHS_PG], key=lambda r: r['bk'] - r['trip'])
    # 東京環球飯店：英文資料寫 Booking 用中英日文名都搜不到，沒有可靠的英文名，刻意不放
    for r in _EHS_Z['platform_gap']['rows']:
        if r['name'] not in _EHS_PG and r['name'] != '東京環球飯店':
            _en_todo.append(f'東京平價住宿：評分落差「{r["name"]}」沒有英文名，英文頁沒放')
    _ehs_pg_tbl = ''.join(
        f'<tr><td>{html.escape(_EHS_PG[r["name"]])}</td><td>{r["trip"]}{_EHS_SM}{r["trip_n"]:,} reviews</small></td>'
        f'<td class="win"><b>{r["bk"]}</b>{_EHS_SM}{r["bk_n"]:,} reviews</small></td><td>{r["trip"] - r["bk"]:+.1f}</td></tr>'
        for r in _ehs_pg)
    _ehs_pg0 = _ehs_pg[0] if _ehs_pg else None

    # 櫃檯時間：中文 name → (英文名, 開門, 備註)
    _EHS_DESK = {
     'OCICA 押上': ('OCICA Oshiage', '24 hours', 'Drop your bags as soon as you arrive'),
     '加優酒店（南千住）': ('Juyoh Hotel (Minami-Senju)', '07:30', 'Curfew 23:30; guests report being let in to check in from 8:00'),
     '明月酒店（南千住）': ('Hotel Meigetsu (Minami-Senju)', '08:00', 'Check-in from 15:00'),
     'Tora Hotel Asakusa': ('Tora Hotel Asakusa', '14:00', 'Check-in until 00:00, the widest window'),
     'Hotel Tomariya Ueno': ('Hotel Tomariya Ueno', '15:00', 'Until 23:00'),
     'Wise Owl（押上）': ('Wise Owl (Oshiage)', '15:00', 'Until 23:00; 18 and over only'),
     'plat karin（淺草）': ('plat karin (Asakusa)', '16:00', 'Until 23:00; no lift'),
     '可米旅館（池袋）': ('Kimi Ryokan (Ikebukuro)', '15:00', "⚠️ Curfew 01:00 to 07:00; you can't get in then"),
    }
    _ehs_desk = ''
    for r in _EHS_Z['desks']['rows']:
        d = _EHS_DESK.get(r['name'])
        if not d:
            _en_todo.append(f'東京平價住宿：櫃檯時間「{r["name"]}」沒有英文')
            continue
        _ehs_desk += f'<tr><td>{html.escape(d[0])}</td><td><b>{d[1]}</b></td><td>{html.escape(d[2])}</td></tr>'

    # 每一家的弱點
    _EHS_WEAK = {
     'Wise Owl（押上）': ('Wise Owl (Oshiage)',
        'Noise. On Agoda, 71 comments mention it and 69% are negative. The note on its Booking.com page, written by the property itself, '
        'says it sits under a railway viaduct and guests may hear some train noise. Showers: 50 mentions, half positive and half negative.'),
     'plat karin（淺草）': ('plat karin (Asakusa)',
        'Room size. On Agoda, 23 comments mention it and 39% are negative. No lift, and the stairs are narrow and steep, '
        'so you carry a big suitcase up yourself.'),
     '明月酒店（南千住）': ('Hotel Meigetsu (Minami-Senju)',
        'Location scores 7.7; the walk from Minami-Senju Station is about 10 minutes. Guests keep mentioning thin walls; one suggests '
        'asking the front desk for earplugs, because people catching early flights get up very early to pack. No lift up to the second floor.'),
     '鎧淺草 Yoroi': ('Yoroi Asakusa',
        'Staff scores 8.4, its only sub-score below 8.5 (the other six are all 8.9 or higher).'),
     'Tora Hotel Asakusa': ('Tora Hotel Asakusa', 'WiFi 8.1; facilities and comfort both 8.5.'),
     'Guest House Tokyo Samurai': ('Guest House Tokyo Samurai',
        'Comfort 8.3 and cleanliness 8.4, the lowest in its price range.'),
     '加優酒店（南千住）': ('Juyoh Hotel (Minami-Senju)',
        'Location 7.6 (an 11 to 15-minute walk in practice) and cleanliness 8.3. The shared toilets, baths and hair-dryer area '
        'are all separate rooms.'),
    }
    _ehs_weak = ''
    for r in _EHS_Z['weakness']['rows']:
        w = _EHS_WEAK.get(r['name'])
        if not w:
            _en_todo.append(f'東京平價住宿：弱點「{r["name"]}」沒有英文')
            continue
        _ehs_weak += f'<li><b>{html.escape(w[0])}</b> {html.escape(w[1])}</li>'

    # 清晨起飛：時間從資料算（起飛時間減關櫃分鐘數、減開櫃小時數）
    _ehs_dep = datetime.datetime.strptime(_ehs_r['example_dep'], '%H:%M')
    _ehs_close = (_ehs_dep - datetime.timedelta(minutes=_ehs_r['checkin_close_min'])).strftime('%H:%M')
    _ehs_openh = float(re.search(r'([\d.]+)\s*小時', _ehs_r['checkin_open']).group(1))
    _ehs_open = (_ehs_dep - datetime.timedelta(hours=_ehs_openh)).strftime('%H:%M')
    _ehs_openh_t = f'{_ehs_openh:g} hours'
    _ehs_ft = _ehs_r['first_train']
    if (_ehs_r['first_train']['from'], _ehs_r['terminal']) != ('品川', '羽田第 3 航廈'):
        _en_todo.append('東京平價住宿：清晨起飛那段的首班車起點或航廈改了，英文要跟著改')

    # 機場的最後一晚：英文資料用 airport_sample（1 晚）
    _EHS_APN = {'Haneda Excel Hotel Tokyu（T2）': "⚠️ In Terminal 2: you'd have to change terminals before dawn",
                'First Cabin Haneda（T1）': "⚠️ In Terminal 1: you'd have to change terminals before dawn"}
    _ehs_t3 = next((x for x in _ehs_ap['alts'] if not x.get('price') and x['name'] == '羽田第 3 航廈過夜'), None)
    _ehs_aph = []   # (中文 name, 英文資料)
    for nm in [_ehs_ap['name']] + [x['name'] for x in _ehs_ap['alts'] if x.get('price')]:
        e = _EHS_H.get(nm)
        if not e or not e.get('en'):
            _en_todo.append(f'東京平價住宿：機場住宿「{nm}」沒有英文資料')
            continue
        _ehs_aph.append((nm, e))
    _ehs_aph_p = sorted([x for x in _ehs_aph if x[1].get('price')], key=lambda x: x[1]['price'])

    def _ehs_ap_row(nm, e, main=False):
        bk = _ehs_bk(nm)
        btns = []
        if main:
            btns.append(_ehs_btn(_ehs_trip(_ehs_ap['id'], 'tokyo-hnd-lastnight', _ehs_aci, _ehs_aco), 'Check on Trip.com', True))
        if bk:
            btns.append(_ehs_btn(bk, 'Booking.com'))
        note = ('Connected directly to Terminal 3' if main else _EHS_APN.get(nm, ''))
        return (f'<tr{" class=win" if main else ""}><td>{"<b>" if main else ""}{html.escape(e["en"])}{"</b>" if main else ""}'
                f'{_EHS_SM}{e["score"]} / {e["reviews"]:,} reviews · {html.escape(e.get("room", ""))}</small></td>'
                f'<td>{_ehs_price(e)}</td><td>{html.escape(note)}{"<br>" if note and btns else ""}{" ".join(btns)}</td></tr>')

    _ehs_ap_tbl = ''
    if _ehs_aph and _ehs_aph[0][0] == _ehs_ap['name']:
        _ehs_ap_tbl += _ehs_ap_row(*_ehs_aph[0], main=True)
    if _ehs_t3:
        _ehs_ap_tbl += ('<tr><td>Stay overnight in Haneda Terminal 3</td><td><b>Free</b></td>'
                        '<td>The terminal is open 24 hours. Places to sleep: benches in the 2F arrivals lobby (with charging), '
                        '4F in front of Edo Komachi, 4F at Ito En (opens up after its café hours), and 5F on the way to the '
                        "observation deck. Shower rooms (2F): ¥1,500 per 30 minutes. Open 24 hours: TULLY'S (2F) and LAWSON (1F).</td></tr>")
    _ehs_ap_tbl += ''.join(_ehs_ap_row(nm, e) for nm, e in _ehs_aph if nm != _ehs_ap['name'])
    _ehs_ap_cheap = _ehs_aph_p[0] if _ehs_aph_p else None

    # 日本連假（只放日本的；名稱以中文 holidays.json 的名稱對照）
    _EHS_HOL = {'元旦': "New Year's Day", '成人之日': 'Coming of Age Day', '建國紀念日': 'National Foundation Day',
                '天皇誕生日': "Emperor's Birthday", '春分之日': 'Vernal Equinox Day', '昭和之日': 'Showa Day',
                '憲法紀念日': 'Constitution Memorial Day', '綠之日': 'Greenery Day', '兒童節': "Children's Day",
                '海之日': 'Marine Day', '山之日': 'Mountain Day', '敬老之日': 'Respect for the Aged Day',
                '秋分之日': 'Autumnal Equinox Day', '運動之日': 'Sports Day', '文化之日': 'Culture Day',
                '勤勞感謝日': 'Labour Thanksgiving Day', '補假': 'substitute holiday'}
    _ehs_hol = ''
    for r in [r for r in JPH_RUN if r['end'] >= TODAY][:4]:
        if any(n not in _EHS_HOL for n in r['names']):
            _en_todo.append(f'東京平價住宿：日本連假名稱「{"、".join(r["names"])}」沒有英文')
            continue
        nm = ', '.join(_EHS_HOL[n] for n in r['names']) or 'Weekend'
        left = (datetime.date.fromisoformat(r['start']) - datetime.date.fromisoformat(TODAY)).days
        when = 'Now' if r['start'] <= TODAY else (f'In {left} days' if left != 1 else 'Tomorrow')
        _ehs_hol += (f'<tr><td class="nm"><b>{_ehs_span(r["start"], r["end"])}</b><br><small>{html.escape(nm)}</small></td>'
                     f'<td class="lose"><b>{r["days"]} days</b></td><td class="nm"><small>{when}</small></td></tr>')

    # 價格分類（FAQ 用）：床位與膠囊、共用衛浴的私人房
    _ehs_beds = [r for r in _ehs_hit if re.search(r'dorm|capsule', r[1].get('room', ''), re.I)]
    _ehs_priv = [r for r in _ehs_hit if 'shared bathroom' in r[1].get('room', '').lower()]
    _ehs_ms, _ehs_ik = _ehs_by.get('南千住'), _ehs_by.get('池袋')
    _ehs_kuy = _EHS_H.get('新宿區役所前膠囊酒店') or {}
    _ehs_pn = lambda p: _ehs_y(round(p / _ehs_n))

    _ehs_faq = []
    _ehs_a1 = (f'On {_ehs_ck} we checked real, bookable prices for {_ehs_n} nights ({_ehs_span(_ehs_s["checkin"], _ehs_s["checkout"])}) '
               f'for 1 adult. ')
    if _ehs_beds:
        _ehs_a1 += (f'A bed in a dorm or capsule came to {_ehs_y(_ehs_beds[0][1]["price"])} to {_ehs_y(_ehs_beds[-1][1]["price"])} '
                    f'for the {_ehs_n} nights (about {_ehs_pn(_ehs_beds[0][1]["price"])} to {_ehs_pn(_ehs_beds[-1][1]["price"])} a night). ')
    if _ehs_priv:
        _ehs_a1 += (f'A private room with a shared bathroom started at {_ehs_y(_ehs_priv[0][1]["price"])} '
                    f'(about {_ehs_pn(_ehs_priv[0][1]["price"])} a night). ')
    _ehs_a1 += 'The area matters far more than the place itself. '
    if _ehs_ms and _ehs_ik and _ehs_ms[1].get('price') and _ehs_ik[1].get('price'):
        _ehs_a1 += (f'{_ehs_ik[1]["en"]} in Ikebukuro cost {_ehs_ik[1]["price"] / _ehs_ms[1]["price"]:.1f} times as much as '
                    f'{_ehs_ms[1]["en"]} in Minami-Senju. ')
    _ehs_a1 += 'Prices change every day; this is a snapshot from the day we checked, not a guarantee.'
    _ehs_faq.append(('How much does a cheap place to stay in Tokyo cost?', _ehs_a1))
    _ehs_faq.append(("Why aren't there cheap places to stay in Shinjuku and Ikebukuro?",
        'They are big Yamanote Line stations with shopping districts around them, so business and shopping travellers keep prices up '
        f'and budget places have little room. In our {_ehs_zck} search we found nothing within 3 km of Shinjuku rated 8 or higher that '
        "isn't a dorm or women-only."
        + (f' The cheap ones are low-rated on plenty of reviews: {_ehs_kuy["en"]} is {_ehs_kuy["score"]} on '
           f'{_ehs_kuy["reviews"]:,} reviews on Booking.com.' if _ehs_kuy.get('en') and _ehs_kuy.get('reviews') else '')
        + ' The stretch from Ueno to Asakusa and Minami-Senju is the sweet spot for budget stays in Tokyo.'))
    if _ehs_pg0:
        _ehs_faq.append(('Why are ratings so different between booking sites?',
            "Trip.com scores tend to run higher and are based on fewer reviews; Booking.com's are based on many more. "
            f'In {_EN_MONTH[int(_EHS_Z["checked"][5:7]) - 1]} {_EHS_Z["checked"][:4]}, '
            f'{_EHS_PG[_ehs_pg0["name"]]} in Shinjuku was {_ehs_pg0["trip"]} on Trip.com ({_ehs_pg0["trip_n"]:,} reviews) '
            f'and {_ehs_pg0["bk"]} on Booking.com ({_ehs_pg0["bk_n"]:,} reviews). To judge quality, go by the side with more reviews; '
            'to compare prices, you have to open each site.'))
    _ehs_faq.append(('I land early on a red-eye flight. What do I do with my luggage?',
        "Most budget places don't open the front desk until 2 or 3 in the afternoon, so you have to leave your bags somewhere first. "
        'The easiest option is a large coin locker at a station, about ¥700 to ¥1,000 a day. When the lockers are full, some 7-Eleven '
        'stores also take bags: ¥800 a day for a suitcase whose longest side is 45 cm or more, ¥500 a day for backpacks and bags under '
        "45 cm. You book and pay in advance in the ecbo cloak app or website; you can't just walk in with your bag. A 'day' here isn't "
        '24 hours: it ends at midnight at 24-hour stores and at closing time at other stores, and you pay again after that, so it suits '
        'dropping off and picking up on the same day. In July 2026 the official figure was 1,261 stores offering this, out of more than '
        "20,000 7-Elevens in Japan, so fewer than one in ten; check the app before you go. If you don't want to use a locker, pick a place "
        'with a 24-hour front desk, though those usually cost more. Also note that some places have a curfew and you can\'t even get '
        'through the front door in the small hours.'))
    _ehs_faq.append(('My flight leaves early in the morning. Where should I stay the last night?',
        f"At the airport, not in the city. Take a {_ehs_r['example_dep']} departure from Haneda Terminal 3 where check-in closes "
        f"{_ehs_r['checkin_close_min']} minutes before take-off: you have to be checked in by {_ehs_close}. The first train from "
        f"Shinagawa to Haneda Terminal 3 leaves at {_ehs_ft['dep']}, so by the time it arrives the plane has gone. The early-morning "
        "buses only get there some time after 4:00. Booking a room in the city for that last night means paying for a room you can't sleep in."))
    _ehs_faq.append(("What's the difference between a dorm bed, a capsule and a private room?",
        'A dorm is one room with several bunk beds, usually with only a curtain between them. A capsule is a pod for one person with a door '
        'or curtain, which is quieter and more private. A private room with a shared bathroom is a room of your own, with the bathroom shared'
        + (f'; the cheapest in the table was {_ehs_y(_ehs_priv[0][1]["price"])} for {_ehs_n} nights' if _ehs_priv else '')
        + '. All three share bathrooms; the difference is whether you can close a door.'))
    _ehs_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ehs_faq]}, ensure_ascii=False)

    # 頁尾：這頁是 Trip.com 分潤（不是 KKday），照車站美食英文版的作法換掉 en_foot 的分潤句
    _ehs_foot_a = ('Prices on this page are in Japanese yen, as listed by each official source. Boxes marked Ad link to KKday; '
                   "if you book through them, this site may earn a commission at no extra cost to you.")
    _ehs_foot_b = ('Prices on this page are in Japanese yen, as shown on Booking.com and Trip.com. Buttons that go to Trip.com are '
                   'affiliate links: if you book through them, this site may earn a commission at no extra cost to you. '
                   'Buttons that go to Booking.com are the price source, and this site earns nothing from them.')
    _ehs_foot = en_foot(True)
    if _ehs_foot_a not in _ehs_foot:
        _en_todo.append('東京平價住宿：en_foot 的分潤說明文字改了，頁尾要跟著改')

    _ehs_hi = _ehs_hit[-1]
    _ehs_see = ''
    if os.path.exists('en_pages/tokyo-budget-hotel.py') and '/tokyo/budget-hotel/' in EN_PAGES:
        _ehs_see = (f'<a class="ct" href="{U("/en/tokyo/budget-hotel/")}"><b>🛌 Cheap hotels in Tokyo</b>'
                    '<s>No dorm beds: private rooms with a shared bathroom</s></a>')

    write('en/tokyo/hostel/index.html',
      en_head(f'Cheap Places to Stay in Tokyo: {len(_EHS_Z["areas"])} Areas Compared, {_ehs_n} Nights from {_ehs_y(_ehs_lo[1]["price"])} '
              '(Hostels, Capsules, Private Rooms)',
              f'Budget stays in {len(_EHS_Z["areas"])} Tokyo areas side by side: dorm beds, capsules and private rooms with a shared bathroom, '
              f'with real {_ehs_n}-night prices in yen from {_ehs_y(_ehs_lo[1]["price"])} (checked {_ehs_ck}), ratings, each place\'s weak '
              'spot, front-desk hours, and where to sleep before an early flight from Haneda.',
              '/tokyo/hostel/', '<script type="application/ld+json">' + _ehs_ld + '</script>')
      + en_topnav('/tokyo/hostel/')
      + f'<h1>Cheap places to stay in Tokyo: {len(_EHS_Z["areas"])} areas compared</h1>'
      + f'<p class="lede">{"Every place picked below is rated 8 or more, yet " if min(r[1]["score"] for r in _ehs_rows) >= 8 else ""}{_ehs_n} nights cost {_ehs_y(_ehs_lo[1]["price"])} in '
        f'{_EHS_AREA[_ehs_lo[0]["area"]]} and {_ehs_y(_ehs_hi[1]["price"])} in {_EHS_AREA[_ehs_hi[0]["area"]]}. '
        '<b>The area sets the price more than the place itself.</b> This page puts the best option in each of '
        f'{len(_EHS_Z["areas"])} areas side by side and points out each one\'s weak spot.</p>'
      + f'<div class="today"><div class="tday">Prices checked on {_ehs_ck} · {_ehs_n} nights, {_ehs_span(_ehs_s["checkin"], _ehs_s["checkout"])}, '
        f'1 adult</div><div class="tans">Cheapest of the areas: {_ehs_y(_ehs_lo[1]["price"])} '
        f'({_EHS_AREA[_ehs_lo[0]["area"]]}, {html.escape(_ehs_lo[1].get("room", "")[:1].lower() + _ehs_lo[1].get("room", "")[1:])})</div>'
        f'<div class="tsub">Prices are the total for 1 adult, {_ehs_n} nights ({_ehs_span(_ehs_s["checkin"], _ehs_s["checkout"])}), '
        'as shown on Booking.com (Booking notes that additional charges may apply), except where marked Trip.com (including taxes and fees). '
        'A dorm price is for one bed, not the whole room. Member-only discounts are not included; public deals are. '
        'Prices change every day, so this is a snapshot from the day we checked, not a guarantee.</div></div>'
      + f'<h2>{len(_EHS_Z["areas"])} areas, the best place in each</h2>'
      + f'<p class="lede">One pick per area: the best mix of price, score and number of reviews in that area, chosen in our {_ehs_zck} search. '
        f'Sorted by the {_ehs_n}-night total.</p>'
      + '<div class="tw"><table><thead><tr><th>Area</th><th>Place</th><th>Score</th>'
        f'<th>{_ehs_n} nights</th><th> </th></tr></thead><tbody>' + _ehs_tbl + '</tbody></table></div>'
      + '<div class="tldr"><ul>' + _ehs_why + '</ul></div>'
      + f'<p class="disc">Sub-scores, guest comments and front-desk hours were read on {_ehs_zck}; prices, scores and review counts '
        f'were checked on {_ehs_ck}.</p>'
      + (('<h2>Cheap areas and expensive areas: the difference isn\'t only price</h2>'
          '<p class="lede">The cheap places in Shinjuku and Ikebukuro aren\'t low-rated for lack of reviews: the scores below rest on '
          f'{min(_ehs_bad_rv):,} to {max(_ehs_bad_rv):,} reviews each.'
          + (f' And every one of them cost more on our dates than {html.escape(_ehs_lo[1]["en"])} in {_EHS_AREA[_ehs_lo[0]["area"]]} '
             f'({_ehs_y(_ehs_lo[1]["price"])}, rated {_ehs_lo[1]["score"]}).' if _ehs_bad_all_more else '')
          + '</p><div class="tw"><table><thead><tr><th>Area</th><th>Place</th><th>Score</th>'
          f'<th>{_ehs_n} nights</th></tr></thead><tbody>' + _ehs_bad_tbl + '</tbody></table></div>') if _ehs_bad else '')
      + ((f'<h2>Same place, two sites: up to {_ehs_pg0["trip"] - _ehs_pg0["bk"]:.1f} points apart</h2>'
          '<p class="lede">The same places rated on two booking sites. Trip.com scores tend to run higher and rest on fewer reviews; '
          'Booking.com has far more reviews. To judge quality, look at the Booking.com column. '
          f'These ratings were read on {_ehs_zck}.</p>'
          '<div class="tw"><table><thead><tr><th>Place</th><th>Trip.com</th><th>Booking.com</th><th>Gap</th></tr></thead><tbody>'
          + _ehs_pg_tbl + '</tbody></table></div>') if _ehs_pg0 else '')
      + '<h2>When does the front desk open? It matters if you land at dawn</h2>'
      + "<p class=\"lede\">This is what matters most after an early-morning arrival on a red-eye. Most budget places don't open the front "
        'desk until the afternoon, so your bags go into a coin locker first (large ones are about ¥700 to ¥1,000 a day). '
        f'Read on {_ehs_zck}.</p>'
      + '<div class="tw"><table><thead><tr><th>Place</th><th>Front desk / check-in</th><th>Notes</th></tr></thead><tbody>'
      + _ehs_desk + '</tbody></table></div>'
      + '<h2>Every place has a weak spot</h2>'
      + "<p class=\"lede\">None of these places is free of bad reviews. Booking.com pages show good reviews first by default; the points "
        "below come from sub-scores, Agoda's sentiment analysis and the properties' own notes, read on "
        f'{_ehs_zck}.</p>'
      + '<div class="tldr"><ul>' + _ehs_weak + '</ul></div>'
      + '<h2>Early-morning flights: the night you can\'t actually sleep</h2>'
      + "<p class=\"lede\">Budget airlines' flights home often leave just after 5 a.m. It looks like an extra night; in practice it's "
        f'<b>one night less</b>. Take a {_ehs_r["example_dep"]} departure from Haneda Terminal 3 where check-in closes '
        f'{_ehs_r["checkin_close_min"]} minutes before take-off (Tigerair\'s rule, linked below):</p>'
      + '<div class="tw"><table><thead><tr><th>Time</th><th>What happens</th></tr></thead><tbody>'
      + f'<tr><td>{_ehs_open}</td><td>Check-in counters open ({_ehs_openh_t} before departure)</td></tr>'
      + f'<tr class="win"><td><b>{_ehs_close}</b></td><td><b>Check-in closes</b> ({_ehs_r["checkin_close_min"]} minutes before departure); '
        'after this you can\'t board even if you\'re there</td></tr>'
      + f'<tr><td>{_ehs_ft["dep"]}</td><td><b>The first train</b> leaves Shinagawa for Haneda Airport Terminal 3 (Keikyu Main Line)</td></tr>'
      + f'<tr><td>{_ehs_r["example_dep"]}</td><td>Take-off</td></tr>'
      + '</tbody></table></div>'
      + f'<p class="disc">Check-in times: <a href="{html.escape(_ehs_r["checkin_src"])}" rel="nofollow noopener" target="_blank" hreflang="zh-TW">'
        'Tigerair boarding information</a> (in Chinese). First train: '
        f'<a href="{html.escape(_ehs_ft["src"])}" rel="nofollow noopener" target="_blank" hreflang="ja">NAVITIME, Shinagawa to Haneda '
        'Airport Terminal 3</a> (in Japanese). The early-morning access buses (<span lang="ja">早朝アクセスバス</span>) don\'t reach '
        'Terminal 3 until some time after 4:00 at the earliest, and their timetable changed on Oct 1, 2026, so check again before you go '
        f'(<a href="{html.escape(_ehs_r["bus"]["src"])}" rel="nofollow noopener" target="_blank" hreflang="ja">Tokyo Bus Association: '
        f'Haneda late-night and early-morning access buses</a>, in Japanese). All checked on {_ehs_zck}; work it out again for your own flight.</p>'
      + '<h2>Where to spend the last night</h2>'
      + f'<p class="lede">{html.escape(_EHS_H.get(_ehs_ap["name"], {}).get("en", ""))} is connected directly to Terminal 3, '
        'about a 5-minute walk. Check-in and check-out are self-service, so you can leave in the middle of the night without waiting for '
        'the desk. The hot-spring bath on the 12th floor is open almost 24 hours, and there\'s a 24-hour LAWSON downstairs.</p>'
      + '<div class="tw"><table><thead><tr><th>Option</th><th>1 night</th><th>Notes</th></tr></thead><tbody>'
      + _ehs_ap_tbl + '</tbody></table></div>'
      + (f'<p class="disc">Hotel prices are for 1 adult, 1 night ({_ehs_span(_ehs_as["checkin"], _ehs_as["checkout"])}), as shown on '
         f'Booking.com on {_ehs_ck}. The cheapest of the {len(_ehs_aph_p)} hotels on that night was {html.escape(_ehs_ap_cheap[1]["en"])} '
         f'at {_ehs_y(_ehs_ap_cheap[1]["price"])}. Hotel scores and review counts are from Booking.com on {_ehs_ck}; '
         f'the Terminal 3 overnight details were checked on {_ehs_zck}.</p>' if _ehs_ap_cheap else '')
      + (f'<a class="cta" href="{html.escape(_ehs_list)}" target="_blank" rel="nofollow noopener sponsored"><span class="ci">🏨</span>'
         '<span class="ct"><b>See the full list of budget stays in Tokyo</b>'
         '<s>On Trip.com, filtered to hostels and capsules, sorted by price including tax</s></span><span class="ca">→</span></a>')
      + faq_visible(_ehs_faq, 'FAQ')
      + (f'<h2>See also</h2><div class="cities">{_ehs_see}</div>' if _ehs_see else '')
      + ('<h2>Dates when prices jump: Japanese long weekends</h2>'
         '<p class="lede">These are the days Japanese people travel themselves, and room prices jump. You\'re competing with them for the '
         'same rooms, and hotels can\'t add capacity the way airlines add flights.</p>'
         '<div class="tw narrow"><table><tr><th>Dates</th><th>Length</th><th>Starts</th></tr>' + _ehs_hol + '</table></div>'
         "<p class=\"disc\">Worked out from the Japanese Cabinet Office's national holiday data: Saturdays, Sundays and national holidays "
         'count as days off, and runs of three or more days are listed. Substitute holidays (<span lang="ja">振替休日</span>, furikae kyujitsu) '
         'are included.</p>' if _ehs_hol else '')
      + f'<p class="disc">Room prices and ratings change all the time on each site; check the booking page before you book. '
        'Flight times and check-in rules are as announced by the airline.</p>'
      + _ehs_foot.replace(_ehs_foot_a, _ehs_foot_b))
    pages.append(('/en/tokyo/hostel/', 0.6))
