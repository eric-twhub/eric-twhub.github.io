# page: /tokyo/budget-hotel/ | Tokyo: cheap private rooms with a shared bathroom | Where to stay
# 東京便宜旅館英文版。房型結構、說明、弱點、櫃檯時間等質性內容來自中文 budget-hotels.json（BH）；
# 價格、評分、評論數一律用英文專用的日圓快照 en_pages/data/tokyo-hotels-en.json（以中文 name 對應）。
# 不顯示台幣、不換算；凡是跟價格或分數有關的句子（最便宜、幾成、兩倍、評分最高）都用英文資料當場算，不成立就不寫。
# _EBH_OF 是翻譯當時 budget-hotels.json 加中文 FAQ 的雜湊：中文改了會印「英文版待更新」，改完英文後換成建置印出的新雜湊。
# 英文翻譯以中文旅館名對應；中文新增的旅館沒有英文翻譯或英文資料裡沒有價格資料，英文頁先不放並列待更新。
# 不放：分享圖卡（中文圖）、日本連假區塊（中文 helper，內文講台灣上班日）、東京機票／早去晚回互連（台灣出發）、
#       明月 9 月比價、嗨卡里 9 月分數與吸菸房、商務飯店 9 月 NT$14,287、OCICA 官網台幣金額。
if 'BH' in globals() and BH and os.path.exists('en_pages/data/tokyo-hotels-en.json'):
    _EBH_OF = 'de979620'
    _EBH_D = json.load(open('en_pages/data/tokyo-hotels-en.json', encoding='utf-8'))
    _EBH_H = _EBH_D['hotels']
    _ebh_s = _EBH_D['sample']; _ebh_n = _ebh_s['nights']

    _ebh_h = hashlib.sha1(json.dumps([BH, _bh_faq], ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ebh_h != _EBH_OF:
        _en_todo.append(f'東京便宜旅館：budget-hotels.json 或中文 FAQ 改過（新雜湊 {_ebh_h}），對照英文更新後改 _EBH_OF')
    if (NOW.date() - datetime.date.fromisoformat(_EBH_D['checked'])).days > 120:
        _en_todo.append('東京便宜旅館：英文版日圓價格超過 120 天，要重查 en_pages/data/tokyo-hotels-en.json')

    # 連結日期：照中文頁的做法，樣本入住日過了（或剩 3 天內）就改帶約 30 天後的週日起算同樣晚數
    _ebh_ci, _ebh_co = _ebh_s['checkin'], _ebh_s['checkout']
    if datetime.date.fromisoformat(_ebh_ci) <= NOW.date() + datetime.timedelta(days=3):
        _ebh_d = NOW.date() + datetime.timedelta(days=30)
        _ebh_d += datetime.timedelta(days=(6 - _ebh_d.weekday()) % 7)
        _ebh_ci = _ebh_d.isoformat()
        _ebh_co = (_ebh_d + datetime.timedelta(days=_ebh_n)).isoformat()

    _ebh_full = lambda d: f'{_en_md(d)}, {d[:4]}'
    _ebh_dates = (f'{_en_md(_ebh_s["checkin"])} to {_en_md(_ebh_s["checkout"])}, {_ebh_s["checkout"][:4]}'
                  if _ebh_s['checkin'][:4] == _ebh_s['checkout'][:4] else
                  f'{_ebh_full(_ebh_s["checkin"])} to {_ebh_full(_ebh_s["checkout"])}')
    _EBH_SM = '<br><small style="color:var(--dim)">'
    _ebh_yen = lambda n: f'¥{n:,}'
    _ebh_ja = lambda t: f'<span lang="ja">{t}</span>'

    _ebh_aff = {k: v for k, v in
                urllib.parse.parse_qsl(urllib.parse.urlsplit(P['hotel']['template']).query)
                if k in ('Allianceid', 'SID', 'trip_sub3')}

    def _ebh_trip(hid, sub):
        q = {'cityId': BH['city_id'], 'hotelId': hid,
             'checkIn': _ebh_ci, 'checkOut': _ebh_co,
             'adult': _ebh_s['adult'], 'children': 0, 'crn': 1,
             'curr': 'JPY', 'locale': 'en-US'}
        q.update(_ebh_aff)
        q['trip_sub1'] = 'en_' + sub
        return 'https://www.trip.com/hotels/detail/?' + urllib.parse.urlencode(q)

    def _ebh_bk(name):
        sl = _EBH_D.get('booking_slugs', {}).get(name)
        return f'https://www.booking.com/hotel/jp/{sl}.en-gb.html' if sl else ''

    # 中文旅館名 → 英文說明。值可以是函式（吃該家的英文資料 e），用來放要當場算的句子。
    # near：叢集表的位置；area：其他表的區域；note／warn／weak 同中文欄位。
    _EBH_TX = {
     '嗨卡里飯店': {
        'near': '430 m from Minami-Senju Station',
        'note': 'Pay at the hotel, free cancellation.',
        'warn': lambda e: (f'Only {e["reviews"]:,} reviews on Trip.com ({e["score"]}), a thin sample. '
                           'The front door is locked from 01:00 to 06:00.'),
     },
     '明月酒店': {
        'near': '450 m from Minami-Senju Station (about a 10-minute walk in practice)',
        'note': 'Has a small communal bath and a shared kitchen. On Agoda, 94% of guests said they would recommend it.',
        'weak': ('Thin walls. Guests repeatedly suggest asking the front desk for earplugs, because people catching early flights '
                 'get up very early to pack. The room fits only a single bed and a folding table, and the rooms are on the 2nd floor '
                 'with no lift.'),
     },
     '加優酒店': {
        'near': 'Minami-Senju Station (an 11 to 15-minute walk in practice)',
        'ja': 'ホテル寿陽',
        'note': '70 private rooms, with a lift. Café on the ground floor.',
        'weak': ("Cleanliness scored 8.4, lower than Hotel Meigetsu's 8.9. The shared toilets, showers and hair-dryer area are "
                 'in separate spaces, which makes them awkward to use, and there is no bathtub to soak in.'),
     },
     '日本宮殿飯店': {
        'near': '450 m from Minami-Senju Station',
        'note': 'Trip.com notes that it has had no negative reviews in the past 2 years. Pay at the hotel.',
        'weak': lambda e: (f'6 m² really is small: a bunk bed and a walkway. Only {e["reviews"]:,} reviews.'),
     },
     '丸忠中心飯店': {
        'near': '190 m from Minami-Senju Station',
        'note': 'The closest to the station in this group.',
        'weak': lambda e: (f'Only {e["reviews"]:,} reviews, a thin sample, so take the score with a pinch of salt.'),
     },
     'Hostel LodgingTokyo Minowa': {
        'area': 'Minowa',
        'warn': lambda e: ((f'Cheapest on this page, but ' if e is _ebh_lo else '')
                           + f'{e["score"]} from {e["reviews"]:,} reviews is consistently average, not a small-sample fluke.'),
     },
     'ZAITO 錦糸町 Economy Inn': {
        'area': '0.9 km from Kinshicho',
        'room': 'Twin room',
        'warn': 'No bookable rooms on Booking for these dates; try other dates.',
     },
     'Sugoi Sauna & Stay 麻布十番': {
        'area': '0.6 km from Tokyo Tower',
        'note': 'Has a sauna.',
        'warn': ("Men only. Booking classes it as a capsule hotel and doesn't list a floor area for the 'single room', so check "
                 "the room photos to see whether it's a room or a capsule pod before you book."),
     },
     '可米旅館 Kimi Ryokan': {
        'area': '550 m from Ikebukuro',
        'warn': "Curfew from 01:00 to 07:00: you can't even get through the front door then.",
     },
     '池袋賓館 House Ikebukuro': {
        'area': '0.6 km from Ikebukuro',
     },
     'OCICA 東京押上': {
        'area': '500 m from Oshiage',
        'note': ('All six sub-scores are 8.9 or higher, with no weak spot. 24-hour front desk, so you can drop your bags right '
                 'after an early-morning landing; the only one on this page that can.'),
     },
     '東京上野新伊豆酒店': {
        'area': 'Ueno',
        'warn': lambda e: (f'{_ebh_yen(e["price"])} for a single with a shared bathroom: {_ebh_x(e["price"], _ebh_best["price"])} '
                           f'{_ebh_best["en"]} in Minami-Senju.'),
     },
    }

    def _ebh_x(a, b):
        r = a / b
        return ('about twice the price of' if abs(r - 2) < 0.15 else f'{r:.1f} times the price of')

    def _ebh_tx(e, k):
        v = _EBH_TX.get(e['zh'], {}).get(k, '')
        return v(e) if callable(v) else v

    def _ebh_rows(rows, where):
        out = []
        for r in rows:
            d = _EBH_H.get(r['name'])
            if not d or not d.get('en'):
                _en_todo.append(f'東京便宜旅館：{where}「{r["name"]}」英文資料檔沒有這家（或找不到），英文頁先不放')
                continue
            if r['name'] not in _EBH_TX:
                _en_todo.append(f'東京便宜旅館：{where}「{r["name"]}」沒有英文翻譯')
                continue
            e = dict(d, zh=r['name'], trip_id=r.get('trip_id'), sco=d.get('score_src', 'Booking'))
            e['room'] = d.get('room') or _EBH_TX[r['name']].get('room', '')
            out.append(e)
        return out

    _ebh_cl = _ebh_rows(BH['cluster']['rows'], '南千住')
    _ebh_ot = _ebh_rows(BH['others']['rows'], '其他')
    _ebh_all = _ebh_cl + _ebh_ot
    _ebh_has = [e for e in _ebh_all if e.get('price')]
    _ebh_lo = min(_ebh_has, key=lambda e: e['price'])
    _ebh_hi = max(_ebh_has, key=lambda e: e['price'])
    _ebh_tk = lambda e: e.get('price') or 10 ** 9

    _ebh_bmd = _EBH_H[BH['benchmark']['name']]
    # 代表家：照中文頁的規則，只從「Booking 評分＋評論 500 則以上」裡挑分數最高的（Trip.com 小樣本分數偏高，不拿來當招牌）
    _ebh_solid = [e for e in _ebh_cl if e['sco'] == 'Booking' and (e.get('reviews') or 0) >= 500 and e.get('price')]
    _ebh_best = max(_ebh_solid or [e for e in _ebh_cl if e.get('price')],
                    key=lambda e: (e['score'], e.get('reviews') or 0))
    _ebh_save = _ebh_bmd['price'] - _ebh_best['price']
    _ebh_pct = round(_ebh_best['price'] / _ebh_bmd['price'] * 100)
    _ebh_dsc = _ebh_best['score'] - _ebh_bmd['score']
    _ebh_clp = [e['price'] for e in _ebh_cl if e.get('price')]
    _ebh_cpl, _ebh_cph = (round(min(_ebh_clp) / _ebh_bmd['price'] * 100), round(max(_ebh_clp) / _ebh_bmd['price'] * 100))
    _ebh_bkcl = [e for e in _ebh_cl if e['sco'] == 'Booking']
    _ebh_bktop = max(_ebh_bkcl, key=lambda e: e['score']) if _ebh_bkcl else None
    if _ebh_bktop and sum(1 for e in _ebh_bkcl if e['score'] == _ebh_bktop['score']) > 1:
        _ebh_bktop = None

    def _ebh_score(e):
        return f'{e["score"]}{_EBH_SM}{e["sco"]} · {e["reviews"]:,} reviews</small>'

    def _ebh_price(e):
        if not e.get('price'):
            return '<span class="dimcell">No rooms on Booking for these dates</span>'
        bk = _ebh_bk(e['zh'])
        if e['src'] == 'Booking':
            s = (f'<a href="{html.escape(bk)}" target="_blank" rel="nofollow noopener">Booking.com</a>' if bk else 'Booking.com')
            s = f'{_EBH_SM}Price on {s}' + (f' ({html.escape(e["deal"])})' if e.get('deal') else '') + '</small>'
        else:
            s = f'{_EBH_SM}Price on {html.escape(e["src"])}</small>'
            if e.get('booking_price'):
                s += f'{_EBH_SM}Booking.com: {_ebh_yen(e["booking_price"])}</small>'
        return f'<b>{_ebh_yen(e["price"])}</b>{s}'

    def _ebh_btn(e):
        if e.get('trip_id'):
            return (f'<a class="btn" href="{html.escape(_ebh_trip(e["trip_id"], "tokyo-bh-" + e["trip_id"]))}" '
                    'target="_blank" rel="nofollow noopener sponsored">Check on Trip.com</a>')
        bk = _ebh_bk(e['zh'])
        if bk:
            return f'<a class="btn" href="{html.escape(bk)}" target="_blank" rel="nofollow noopener">Check on Booking.com</a>'
        return ''

    def _ebh_name(e):
        j = _EBH_TX[e['zh']].get('ja')
        return f'<b>{html.escape(e["en"])}</b>' + (f' ({_ebh_ja(j)})' if j else '')

    def _ebh_notes(e):
        n = _ebh_tx(e, 'note')
        if e is _ebh_bktop:
            n = ('The highest Booking score in this group. ' + n).strip()
        w = _ebh_tx(e, 'warn')
        return html.escape(n) + (f'{_EBH_SM}⚠️ {html.escape(w)}</small>' if w else '')

    _ebh_jyz = next((r for r in BH['cluster']['rows'] if r.get('official_jpy')), None)
    _ebh_jy = next((e for e in _ebh_cl if _ebh_jyz and e['zh'] == _ebh_jyz['name']), None)

    _ebh_crows = ''
    for e in sorted(_ebh_cl, key=_ebh_tk):
        _o = (f'{_EBH_SM}Official site: {_ebh_yen(_ebh_jyz["official_jpy"])}</small>' if e is _ebh_jy else '')
        _ebh_crows += (
            f'<tr><td>{_ebh_name(e)}{_EBH_SM}{html.escape(e["room"])} · {html.escape(_ebh_tx(e, "near"))}</small></td>'
            f'<td>{_ebh_score(e)}</td><td>{_ebh_price(e)}{_o}</td>'
            f'<td>{_ebh_notes(e)}</td><td>{_ebh_btn(e)}</td></tr>')

    _ebh_orows = ''
    for e in sorted(_ebh_ot, key=_ebh_tk):
        _ebh_orows += (
            f'<tr><td>{_ebh_name(e)}{_EBH_SM}{html.escape(e["room"])}</small></td>'
            f'<td>{html.escape(_ebh_tx(e, "area"))}</td>'
            f'<td>{_ebh_score(e)}</td><td>{_ebh_price(e)}</td>'
            f'<td>{_ebh_notes(e)}</td><td>{_ebh_btn(e)}</td></tr>')

    _ebh_weak = ''.join(f'<li><b>{html.escape(e["en"])}</b>: {html.escape(_ebh_tx(e, "weak"))}</li>'
                        for e in _ebh_cl if _ebh_tx(e, 'weak'))

    # 南千住以外：比南千住那群最貴的還貴的有幾家
    _ebh_otp = [e for e in _ebh_ot if e.get('price')]
    _ebh_above = sum(1 for e in _ebh_otp if e['price'] > max(_ebh_clp))
    _ebh_ot_lede = ('Private rooms outside Minami-Senju. '
                    + ('Most cost more than anything in the Minami-Senju group, usually because of a better location or extra facilities.'
                       if _ebh_above * 2 > len(_ebh_otp) else
                       'Where they cost more, it is usually because of a better location or extra facilities.'))

    # 官網比價：加優官網價（中文資料 official_jpy）vs 英文資料的 Booking 價
    _ebh_off = ''
    _ebh_jyf = ''
    if _ebh_jy and _ebh_jy.get('price'):
        _ojp, _obk = _ebh_jyz['official_jpy'], _ebh_jy['price']
        _onight = _ojp // _ebh_n
        if _ojp < _obk:
            _ov = f'Official site {round((_obk - _ojp) / _obk * 100)}% cheaper'
            _od = f'{_ebh_yen(_obk - _ojp)} less than'
            _ebh_jyf = (f'Juyoh Hotel\'s own site lists {_ebh_yen(_onight)} a night for 3 nights or more, so {_ebh_yen(_ojp)} for '
                        f'{_ebh_n} nights, {round((_obk - _ojp) / _obk * 100)}% less than Booking\'s {_ebh_yen(_obk)}')
        else:
            _ov = 'Official site not cheaper'
            _od = 'no cheaper than' if _ojp == _obk else f'{_ebh_yen(_ojp - _obk)} more than'
            _ebh_jyf = (f'Juyoh Hotel\'s own site lists {_ebh_yen(_onight)} a night for 3 nights or more, so {_ebh_yen(_ojp)} for '
                        f'{_ebh_n} nights, {_od} Booking\'s {_ebh_yen(_obk)}')
        _ebh_off += (
            f'<tr><td>Juyoh Hotel{_EBH_SM}<a href="{html.escape(_ebh_jyz["official_url"])}" rel="nofollow noopener" target="_blank" '
            f'hreflang="ja">Official rates page</a> (in Japanese)</small></td><td><b>{_ov}</b></td>'
            f'<td>The official site lists {_ebh_yen(_onight)} a night for stays of 3 nights or more ({_ebh_yen(3500)} for a single night), '
            f'so {_ebh_yen(_ojp)} for {_ebh_n} nights, {_od} Booking\'s {_ebh_yen(_obk)}. The discount is only for direct bookings. '
            'The official site lists the base rate; in peak periods the booking system\'s price applies.'
            f'{_EBH_SM}⚠️ Cancellation: 100% is charged if you cancel within 2 days of arrival or on the day, and 50% from 3 days before; '
            'on Booking it was free cancellation.</small></td></tr>')
    _ebh_off += ('<tr><td>Hotel Meigetsu</td><td><b>No difference</b></td>'
                 "<td>The first line of the official rates page says 'For the latest availability and rates, please visit Booking.com', "
                 'sending you straight to Booking.</td></tr>'
                 '<tr><td>OCICA OSHIAGE TOKYO</td><td><b>Official site the most expensive</b></td>'
                 '<td>Checked on Sep 29, 2026: the official site was the most expensive of the channels we checked. '
                 'The hotel opened in April 2025.</td></tr>')
    _ebh_rule = ("Long-running independent inns are often cheaper on their own site; new chains aren't necessarily. "
                 "There's no general rule, so compare each one.")

    _ebh_oc = next((e for e in _ebh_ot if e['zh'] == 'OCICA 東京押上' and e.get('price')), None)
    _ebh_ocx = ''
    if _ebh_oc:
        _lo_r, _hi_r = _ebh_oc['price'] / max(_ebh_clp), _ebh_oc['price'] / min(_ebh_clp)
        _ebh_ocx = (f', but for these dates it cost {_lo_r:.1f} to {_hi_r:.1f} times as much as the Minami-Senju inns'
                    if round(_lo_r, 1) != round(_hi_r, 1) else f', but for these dates it cost {_lo_r:.1f} times as much as the Minami-Senju inns')

    def _ebh_why(ja, where):
        return ("Almost all of Tokyo's cheap private rooms are here. This area, once known as Sanya" + ja
                + ', was a post-war district of cheap lodging houses, and today it is lined with budget inns. '
                'Rooms are small and bathrooms are shared, and location is the weakest part of their scores. '
                f'In return, for these dates they cost {_ebh_cpl}% to {_ebh_cph}% of what {where} charges. '
                'The Hibiya Line runs to Ueno in 3 stops and to Ginza without changing.')

    _ebh_faq = [
     ('How much is the cheapest private room in Tokyo?',
      f'On {_ebh_full(_EBH_D["checked"])} we checked {_ebh_n} nights from {_ebh_dates} for one adult. '
      f'Private rooms with a shared bathroom started at {_ebh_yen(_ebh_lo["price"])} ({_ebh_lo["en"]}, rated {_ebh_lo["score"]}); '
      f'a solidly rated one was about {_ebh_yen(_ebh_best["price"])} ({_ebh_best["en"]}, {_ebh_best["score"]} on {_ebh_best["sco"]}). '
      f'For the same dates, a business hotel with a private bathroom ({_ebh_bmd["en"]}, {_ebh_bmd["score"]}) was '
      f'{_ebh_yen(_ebh_bmd["price"])}, {_ebh_yen(_ebh_save)} more.'),
     ('Why are the cheap inns all in Minami-Senju?', _ebh_why('', f'a business hotel by Roppongi Station ({_ebh_bmd["en"]})')),
     ('Is a shared bathroom a hassle?',
      "It depends on how the inn is laid out. Hotel Meigetsu's guests generally say the bathrooms are very clean and spacious, and "
      "there's a small communal bath; at Juyoh Hotel the toilets, showers and hair dryers are in separate spaces, which is more of "
      "a hassle. You can't tell this from the price; read the reviews."),
     ('Is the official site cheaper than booking sites?',
      _ebh_rule + (f' {_ebh_jyf}; ' if _ebh_jyf else ' ')
      + "but Hotel Meigetsu's official site sends you straight to Booking, and OCICA OSHIAGE TOKYO's official site was the most "
        'expensive channel we checked.'),
     ('Can I get into these inns after an early-morning red-eye arrival?',
      'Mostly not. Juyoh Hotel\'s front desk opens at 07:30 and Hotel Meigetsu\'s at 08:00, the friendliest in this group; '
      'Kimi Ryokan has a curfew from 01:00 to 07:00. If you really need to drop your bags right after landing, only OCICA OSHIAGE '
      f'TOKYO\'s 24-hour front desk can do it{_ebh_ocx}. For the hours you can\'t get in, you can leave bags in a large coin locker '
      'at the station, about ¥700 to ¥1,000 a day; if they are full, look for a 7-Eleven with a luggage storage service, ¥800 a day '
      'per suitcase, booked and paid in advance on the ecbo cloak app or website, and an overnight stay counts as two days.'),
    ]
    _ebh_why_html = _ebh_why(' (' + _ebh_ja('山谷') + ')', 'the business hotel above')

    _ebh_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _ebh_faq]}, ensure_ascii=False)

    _ebh_lq = {'cityId': BH['city_id'], 'countryId': 78, 'cityName': 'Tokyo', 'searchType': 'CT',
               'checkin': _ebh_ci, 'checkout': _ebh_co, 'crn': 1, 'adult': _ebh_s['adult'],
               'listFilters': '17~3*17*3', 'curr': 'JPY', 'locale': 'en-US'}
    _ebh_lq.update(_ebh_aff)
    _ebh_lq['trip_sub1'] = 'en_tokyo-budget-hotel'
    _ebh_list = 'https://www.trip.com/hotels/list?' + urllib.parse.urlencode(_ebh_lq)

    _ebh_chk = [
     ('Front desk hours and curfews',
      "Most of these inns don't have a 24-hour front desk. Juyoh Hotel opens at 07:30 and Hotel Meigetsu at 08:00, which is fairly "
      'friendly for early-morning red-eye arrivals. Kimi Ryokan has a curfew from 01:00 to 07:00 and Hotel Hikari locks its front '
      "door from 01:00 to 06:00; you can't even get through the door then. If you need to drop your bags right after landing, only "
      "OCICA OSHIAGE TOKYO's 24-hour front desk can do it."),
     ('Is it a smoking room?',
      'Many of the older inns in this area have only smoking rooms left. The same inn can differ from date to '
      'date, so check that the room name says non-smoking before you book.'),
     ('Is there a lift?',
      "Juyoh Hotel has a lift, and Hotel Hikari's facility list on Trip.com includes one too. Hotel Meigetsu's rooms are on the 2nd "
      'floor with no lift, and one guest wrote about worrying they would fall carrying a big suitcase down the stairs. We couldn\'t '
      'confirm the others, so ask first if your luggage is heavy. This matters more than the price.'),
    ]
    _ebh_chk_html = ''.join(f'<details class="faq"><summary>{html.escape(q)}</summary><div>{html.escape(a)}</div></details>'
                            for q, a in _ebh_chk)

    _ebh_foot_a = ('Prices on this page are in Japanese yen, as listed by each official source. Boxes marked Ad link to KKday; '
                   "if you book through them, this site may earn a commission at no extra cost to you.")
    _ebh_foot_b = ('Prices on this page are in Japanese yen, as shown by Booking.com or Trip.com on the check date. '
                   'Trip.com buttons and links are affiliate links; if you book through them, this site may earn a commission at no '
                   'extra cost to you. Booking.com links are not affiliate links.')
    _ebh_foot = en_foot(True)
    if _ebh_foot_a not in _ebh_foot:
        _en_todo.append('東京便宜旅館：en_foot 的分潤說明文字改了，頁尾要跟著改')

    _ebh_src_bk = any(e.get('trip_id') and e.get('src') == 'Booking' for e in _ebh_all)
    _ebh_cap = (f'Total for {_ebh_s["adult"]} adult, {_ebh_n} nights ({_ebh_dates}), as shown by Booking.com (Booking notes that '
                'additional charges may apply) or Trip.com (including taxes and fees); the source is under each price. Booking prices are '
                "the logged-out price, without Genius member discounts; where Booking showed a public deal, the deal price is used. "
                f'A snapshot from {_ebh_full(_EBH_D["checked"])}, not a guarantee.')
    _ebh_asof = (f'Sub-scores, guest comments, front-desk hours, curfews and booking conditions were read on {_ebh_full(BH["checked"])}; '
                 f'prices, scores and review counts were checked on {_ebh_full(_EBH_D["checked"])}.')

    _ebh_more = []
    if os.path.exists('en_pages/tokyo-hostel.py'):
        _ebh_more.append(f'<a class="ct" href="{U("/en/tokyo/hostel/")}"><b>🛏️ Budget stays in Tokyo</b>'
                         '<s>Area by area, including capsules and dorm beds</s></a>')

    write('en/tokyo/budget-hotel/index.html',
      en_head(f'Cheap Hotels in Tokyo: Private Rooms with a Shared Bathroom, {_ebh_n} Nights from {_ebh_yen(_ebh_lo["price"])}',
              f"Don't want a dorm bed, but don't want to pay for a business hotel? Tokyo has a whole district of cheap inns with private "
              f'rooms and shared bathrooms: about {_ebh_yen(_ebh_best["price"])} for {_ebh_n} nights for one adult, {_ebh_pct}% of a '
              f'business hotel for the same dates. {len(_ebh_all)} places checked, with each one\'s weak points and an official-site price check.',
              '/tokyo/budget-hotel/', '<script type="application/ld+json">' + _ebh_ld + '</script>')
      + en_topnav('/tokyo/budget-hotel/')
      + '<h1>Cheap private rooms in Tokyo with a shared bathroom</h1>'
      + f"<p class=\"lede\">Don't want a dorm bed, but don't want to pay for a business hotel either? There's an option in between that "
        f'few people write about: <b>a private room with a shared bathroom</b>. About {_ebh_yen(_ebh_best["price"])} for {_ebh_n} nights, '
        f'{_ebh_pct}% of a business hotel for the same dates. The catch: you share the bathroom, and almost all of these inns are in '
        'one area.</p>'
      + f'<div class="today"><div class="tday">Checked {_ebh_full(_EBH_D["checked"])} · Sample: {_ebh_dates}, {_ebh_n} nights, '
        f'{_ebh_s["adult"]} adult</div>'
        f'<div class="tans">{len(_ebh_all)} places checked, {_ebh_yen(_ebh_lo["price"])} to {_ebh_yen(_ebh_hi["price"])}</div>'
        f'<div class="tsub">All private rooms, no dorm beds (Sugoi Sauna &amp; Stay is the exception, see its row); bathrooms are '
        'shared unless noted. Scores are from Booking where it lists the hotel; otherwise from Trip.com, marked as such. '
        'Prices change every day: this page is a snapshot from the check date.</div></div>'
      + '<h2>How much do you save? Compared with a business hotel</h2>'
      + '<div class="tw"><table><thead><tr><th>Type</th><th>Example</th><th>Score</th>'
        f'<th>{_ebh_n} nights</th></tr></thead><tbody>'
      + f'<tr class="win"><td><b>Budget inn, shared bathroom</b></td>'
        f'<td>{html.escape(_ebh_best["en"])}{_EBH_SM}{html.escape(_ebh_tx(_ebh_best, "near"))}</small></td>'
        f'<td>{_ebh_score(_ebh_best)}</td><td><b>{_ebh_yen(_ebh_best["price"])}</b></td></tr>'
      + f'<tr><td>Business hotel, private bathroom</td><td>{html.escape(_ebh_bmd["en"])}</td>'
        f'<td>{_ebh_bmd["score"]}{_EBH_SM}Booking · {_ebh_bmd["reviews"]:,} reviews</small></td>'
        f'<td>{_ebh_yen(_ebh_bmd["price"])}</td></tr>'
      + '</tbody></table></div>'
      + f'<p class="disc">For comparison: a business hotel next to Roppongi Station with its own bathroom, cheapest room on Booking for '
        f'the same dates. The budget-inn example is the best-rated place in the Minami-Senju group on Booking with 500 or more reviews. '
        + (f'Both scores are from Booking, and the inn scores {_ebh_dsc:.1f} higher' if _ebh_dsc > 0 else
           f'Both scores are from Booking, and they are the same' if _ebh_dsc == 0 else
           f'Both scores are from Booking, and the inn is only {-_ebh_dsc:.1f} lower')
        + f'. The difference is {_ebh_yen(_ebh_save)}; what the extra money mainly buys is the toilet in your room.</p>'
      + f'<h2>The cheap private rooms are almost all in Minami-Senju and Minowa</h2>'
      + f'<p class="lede">{_ebh_why_html}</p>'
      + '<div class="tw"><table><thead><tr><th>Inn</th><th>Score</th>'
        f'<th>{_ebh_n} nights</th><th>Notes</th><th> </th></tr></thead><tbody>'
      + _ebh_crows + '</tbody></table></div>'
      + f'<p class="disc">{html.escape(_ebh_cap)}</p>'
      + '<h2>Each inn\'s weak points</h2>'
      + "<p class=\"lede\">There's no perfect choice at this price. The difference is whether the weak point is something you mind.</p>"
      + '<div class="tldr"><ul>' + _ebh_weak + '</ul></div>'
      + '<h2>Is the official site cheaper? We checked three</h2>'
      + '<p class="lede">It splits between long-running independent inns and new chains.</p>'
      + '<div class="tw"><table><thead><tr><th>Inn</th><th>Verdict</th><th>Details</th></tr></thead><tbody>'
      + _ebh_off + '</tbody></table></div>'
      + f'<p class="disc">{html.escape(_ebh_rule)} The official rate was read on {_ebh_full(BH["checked"])}, the Booking price on '
        f'{_ebh_full(_EBH_D["checked"])}.</p>'
      + '<h2>Beyond the Minami-Senju group</h2>'
      + f'<p class="lede">{html.escape(_ebh_ot_lede)}</p>'
      + '<div class="tw"><table><thead><tr><th>Inn</th><th>Area</th><th>Score</th>'
        f'<th>{_ebh_n} nights</th><th>Notes</th><th> </th></tr></thead><tbody>'
      + _ebh_orows + '</tbody></table></div>'
      + f'<p class="disc">{html.escape(_ebh_asof)}</p>'
      + '<h2>Three things to check before you book</h2>' + _ebh_chk_html
      + (f'<a class="cta" href="{html.escape(_ebh_list)}" target="_blank" rel="nofollow noopener sponsored">'
         f'<span class="ci">{P["hotel"]["icon"]}</span>'
         '<span class="ct"><b>See the full list of places to stay in Tokyo</b>'
         '<s>On Trip.com, sorted by price including taxes, from low to high, in yen</s></span>'
         '<span class="ca">→</span></a>')
      + faq_visible(_ebh_faq, 'FAQ')
      + ('<h2>See also</h2><div class="cities">' + ''.join(_ebh_more) + '</div>' if _ebh_more else '')
      + f'<p class="disc">Prices and scores change on each platform all the time; prices, scores and review counts on this page were '
        f'checked on {_ebh_full(_EBH_D["checked"])}. Go by what the booking page shows. The Trip.com buttons are affiliate links: if you '
        'book through them, this site may earn a commission at no extra cost to you.'
        + (" Where a price is marked as from Booking.com, that is where it was found; the Trip.com price behind the button may differ, "
           'so go by the checkout page.' if _ebh_src_bk else '')
        + ' Links to Booking.com are where the price was found, and this site earns nothing from them.</p>'
      + _ebh_foot.replace(_ebh_foot_a, _ebh_foot_b))
    pages.append(('/en/tokyo/budget-hotel/', 0.6))
