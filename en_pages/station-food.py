# page: /tokyo/oshiage-food/ | Tokyo: Oshiage (Tokyo Skytree) | Food near stations
# page: /tokyo/kinshicho-food/ | Tokyo: Kinshicho | Food near stations
# page: /tokyo/shinjuku-food/ | Tokyo: Shinjuku | Food near stations
# page: /tokyo/shibuya-food/ | Tokyo: Shibuya | Food near stations
# page: /tokyo/ikebukuro-food/ | Tokyo: Ikebukuro | Food near stations
# page: /tokyo/ueno-food/ | Tokyo: Ueno | Food near stations
# page: /tokyo/asakusa-food/ | Tokyo: Asakusa | Food near stations
# page: /tokyo/ginza-food/ | Tokyo: Ginza | Food near stations
# page: /tokyo/tokyo-station-food/ | Tokyo: Tokyo Station | Food near stations
# page: /tokyo/akihabara-food/ | Tokyo: Akihabara | Food near stations
# page: /osaka/umeda-food/ | Osaka: Umeda and Osaka Station | Food near stations
# page: /osaka/namba-food/ | Osaka: Namba | Food near stations
# page: /osaka/shinsaibashi-food/ | Osaka: Shinsaibashi | Food near stations
# page: /osaka/tennoji-food/ | Osaka: Tennoji | Food near stations
# page: /osaka/shin-osaka-food/ | Osaka: Shin-Osaka | Food near stations
# page: /osaka/tsuruhashi-food/ | Osaka: Tsuruhashi | Food near stations
# page: /osaka/shinsekai-food/ | Osaka: Shinsekai and Dobutsuen-mae | Food near stations
# page: /osaka/nipponbashi-food/ | Osaka: Nippombashi | Food near stations
# page: /kyoto/kyoto-station-food/ | Kyoto: Kyoto Station | Food near stations
# page: /kyoto/kawaramachi-food/ | Kyoto: Kyoto-kawaramachi | Food near stations
# page: /kyoto/gion-shijo-food/ | Kyoto: Gion-shijo | Food near stations
# page: /kyoto/shijo-food/ | Kyoto: Shijo and Karasuma | Food near stations
# page: /kyoto/sanjo-food/ | Kyoto: Sanjo | Food near stations
# page: /kyoto/kiyomizu-gojo-food/ | Kyoto: Kiyomizu-gojo | Food near stations
# page: /kyoto/nijo-food/ | Kyoto: Nijo | Food near stations
# page: /kyoto/fushimi-inari-food/ | Kyoto: Fushimi Inari (Inari Station) | Food near stations
# page: /kyoto/demachiyanagi-food/ | Kyoto: Demachiyanagi | Food near stations
# page: /kyoto/arashiyama-food/ | Kyoto: Arashiyama | Food near stations
# page: /tokyo/shinagawa-food/ | Tokyo: Shinagawa | Food near stations
# page: /tokyo/omotesando-food/ | Tokyo: Omotesando | Food near stations
# page: /tokyo/kichijoji-food/ | Tokyo: Kichijoji | Food near stations
# page: /tokyo/nakameguro-food/ | Tokyo: Nakameguro | Food near stations
# page: /tokyo/shimokitazawa-food/ | Tokyo: Shimokitazawa | Food near stations
# page: /fukuoka/hakata-food/ | Fukuoka: Hakata Station | Food near stations
# page: /fukuoka/tenjin-food/ | Fukuoka: Tenjin | Food near stations
# page: /nagoya/nagoya-station-food/ | Nagoya: Nagoya Station | Food near stations
# page: /nagoya/sakae-food/ | Nagoya: Sakae | Food near stations
# page: /sapporo/sapporo-station-food/ | Sapporo: Sapporo Station | Food near stations
# page: /sapporo/susukino-food/ | Sapporo: Susukino | Food near stations
#
# 車站周邊美食英文版（39 頁）。資料同 station-food.json（中文段落讀進來的 FD），分數、預算、評論數、名次都直接用中文資料算，
# 英文只負責「字」：翻譯放在 en_pages/data/station-food-en.json。
#   stations：每站的英文站名、路線、標題補充；_of 是翻譯當時那一站 station／station_ja／lines／name／city 的雜湊，
#             對不上（中文改了站名或路線）就印「英文版待更新」，英文頁先不寫路線。
#   shops：Tabelog 店家 id → [日文店名, Tabelog 英文版的店名]。日文店名對不上或沒有這家（每月回查新增的店）就只放日文店名並列待更新。
#   genres／near：Tabelog 台灣版的類型名、車站名 → Tabelog 英文版的寫法（用同一家店兩邊的列表對出來的）。
#             near 分城市：同一個中文站名在東京和大阪是不同的站（日本橋：Nihombashi／Nippombashi）。
#   hotels：Trip.com 中文資料沒有英文名的住宿 → Trip.com 英文版的名稱。
# 缺翻譯不會讓中文漏出來：類型缺的那個不寫、車站缺的寫「nearest station」、公休缺的寫「see Tabelog」，全部列進待更新。
# 新增車站：中文 json 加站後，這裡要加 # page: 一行，data 檔 stations 加一筆，再跑 en_pages/station_food_check.py 補店名與類型。
if 'FD' in globals() and FD.get('stations') and os.path.exists('en_pages/data/station-food-en.json'):
    _ESF = json.load(open('en_pages/data/station-food-en.json', encoding='utf-8'))
    _ESF_CITY = {'tokyo': 'Tokyo', 'osaka': 'Osaka', 'kyoto': 'Kyoto', 'fukuoka': 'Fukuoka', 'nagoya': 'Nagoya', 'sapporo': 'Sapporo'}
    # 頁尾「也可以看」：只放有英文版的
    _ESF_MORE = {'tokyo': (('/tokyo/observation-decks/', 'Tokyo observation decks'),),
                 'osaka': (('/osaka/observation-decks/', 'Osaka observation decks'), ('/osaka/amazing-pass/', 'Osaka Amazing Pass'),
                           ('/osaka/nightlife/', 'Osaka nightlife')),
                 'kyoto': (('/kyoto/observation-decks/', 'Kyoto observation decks'), ('/kyoto/nightlife/', 'Kyoto nightlife')),
                 'fukuoka': (('/fukuoka/observation-decks/', 'Fukuoka observation decks'), ('/fukuoka/nightlife/', 'Fukuoka nightlife')),
                 'nagoya': (('/nagoya/observation-decks/', 'Nagoya observation decks'), ('/nagoya/nightlife/', 'Nagoya nightlife')),
                 'sapporo': (('/sapporo/observation-decks/', 'Sapporo observation decks'), ('/sapporo/nightlife/', 'Sapporo nightlife'))}
    _ESF_HY = {'curry': 'Curry', 'french': 'French', 'sushi': 'Sushi', 'wagashi': 'Japanese sweets', 'cafe': 'Cafe',
               'sweets': 'Sweets', 'bread': 'Bakery', 'kissaten': 'Kissaten', 'bar': 'Bar', 'chinese': 'Chinese',
               'asia_ethnic': 'Asian and ethnic', 'yakiniku': 'Yakiniku', 'japanese': 'Japanese', 'ramen': 'Ramen',
               'yakitori': 'Yakitori', 'hamburger': 'Burgers', 'sukiyaki_shabushabu': 'Sukiyaki and shabu-shabu',
               'ice_gelato': 'Ice cream and gelato', 'italian': 'Italian', 'tonkatsu': 'Tonkatsu', 'udon': 'Udon',
               'yoshoku': 'Yoshoku', 'unagi': 'Unagi', 'izakaya': 'Izakaya', 'tempura': 'Tempura', 'soba': 'Soba',
               'spanish': 'Spanish', 'steak': 'Steak', 'tachinomi': 'Standing bar', 'creative_innovative': 'Innovative',
               'pizza': 'Pizza', 'shokudo': 'Shokudo', 'toriryori': 'Chicken', 'okonomiyaki': 'Okonomiyaki', 'gyoza': 'Gyoza'}
    _ESF_AW = {'gold': 'Gold', 'silver': 'Silver', 'bronze': 'Bronze'}
    _ESF_TAG = (('提供多語言菜單', 'Multilingual menu'), ('有多語言服務人員', 'Multilingual staff'), ('可信用卡付款', 'Cards accepted'))
    _ESF_DAY = {'星期一': 'Mon', '星期二': 'Tue', '星期三': 'Wed', '星期四': 'Thu', '星期五': 'Fri', '星期六': 'Sat', '星期日': 'Sun',
                '節假日': 'public holidays', '節假日後': 'the day after a public holiday'}

    def _esf_of(F):
        return _exh8({k: F.get(k) for k in ('station', 'station_ja', 'lines', 'name', 'city')})

    def _exh8(x):
        return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]

    def _esf_yen(s):
        a, _, b = s.partition('-')
        if not a:
            return f'up to ¥{b}'
        return f'¥{a} and up' if not b else f'¥{a} to ¥{b}'

    def _esf_hol(h, todo, where):
        out = []
        for w in h.split('、'):
            e = _ESF_DAY.get(w)
            if not e:
                todo.append(f'{where} 公休「{h}」沒有英文')
                return 'see Tabelog'
            out.append(e)
        return ', '.join(out)

    def _esf_genres(r, todo, where):
        out = []
        for g in r['genre']:
            e = _ESF['genres'].get(g)
            if e:
                out.append(e)
            else:
                todo.append(f'{where} 類型「{g}」沒有英文')
        return out

    def _esf_name(r, todo, where):
        e = _ESF['shops'].get(r['id'])
        if e and e[0] == r['ja'] and e[1]:
            return e[1]
        todo.append(f'{where} 店家 {r["id"]}（{r["ja"]}）沒有英文店名')
        return ''

    def _esf_near(n, city, todo, where):
        e = _ESF['near'].get(city, {}).get(n)
        if not e:
            todo.append(f'{where} 車站「{n}」沒有英文')
        return e

    def _esf_url(r, city):
        return f'https://tabelog.com/en/{_FD_PREF.get(city, city)}/{r["area"][:5]}/{r["area"]}/{r["id"]}/'

    def _esf_lk(u, t):
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener">{html.escape(t)}</a>'

    def _esf_li(r, st, city, todo, where):
        en = _esf_name(r, todo, where)
        nm = en or r['ja']
        genre = ', '.join(_esf_genres(r, todo, where))
        if r['near'] == st:
            where_t = f'{r["dist"]} m from {_ESF["near"].get(city, {}).get(st) or "the"} Station'
        else:
            ne = _esf_near(r['near'], city, todo, where)
            where_t = f'nearest station {ne}, {r["dist"]} m' if ne else f'{r["dist"]} m from the nearest station'
        money = [f'Dinner {_esf_yen(r["dinner"])}' if r['dinner'] else 'Dinner budget not listed',
                 f'lunch {_esf_yen(r["lunch"])}' if r['lunch'] else 'lunch budget not listed']
        hol = f'Closed {_esf_hol(r["holiday"], todo, where)}' if r['holiday'] else 'Closing days: see Tabelog'
        tags = [z for t, z in _ESF_TAG if t in r['tags']]
        ja = (f'<span class="fdja" lang="ja">{html.escape(r["ja"])}</span>' if en and r['ja'] != en else '')
        name_html = (_esf_lk(_esf_url(r, city), nm) if en else
                     f'<a href="{html.escape(_esf_url(r, city))}" target="_blank" rel="nofollow noopener" lang="ja">{html.escape(nm)}</a>')
        hy = r['hy']
        return (f'<li><div class="xh"><span class="xn">{name_html}</span>'
                f'<span class="xbadge on">Tabelog {r["score"]:.2f}</span>'
                + (f'<span class="xbadge">Tabelog Award {r["aw"][:4]} {_ESF_AW.get(r["aw"][4:], "")}</span>' if r['aw'] else '')
                + (f'<span class="xbadge">Tabelog 100 {hy[:4]} ({html.escape(_ESF_HY.get(hy[4:], hy[4:]))})</span>' if hy else '')
                + f'</div><div class="xw">{ja}' + (f'{html.escape(genre)} · ' if genre else '')
                + f'{html.escape(where_t)} · {r["reviews"]:,} reviews</div>'
                f'<div class="xt">{html.escape(", ".join(money))} · {html.escape(hol)}'
                + (f' · <b>{html.escape(", ".join(tags))}</b>' if tags else '') + '</div></li>')

    def _esf_trip(hid, sub, cid):
        q = {'hotelId': hid, 'cityId': cid, 'adult': 2, 'crn': 1, 'curr': 'JPY', 'locale': 'en-US'}
        q.update({k: v for k, v in urllib.parse.parse_qsl(urllib.parse.urlsplit(P['hotel']['template']).query)
                  if k in ('Allianceid', 'SID', 'trip_sub3')})
        q['trip_sub1'] = sub
        return 'https://www.trip.com/hotels/detail/?' + urllib.parse.urlencode(q)

    def _esf_hotels(F, slug, checked, city, st_en, todo, where):
        track = f'en_{city}_{slug}-food_hotel'
        _aff = '&'.join(f'{k}={v}' for k, v in urllib.parse.parse_qsl(urllib.parse.urlsplit(P['hotel']['template']).query)
                        if k in ('Allianceid', 'SID', 'trip_sub3'))
        sp = urllib.parse.urlsplit(F['hotel_list'])
        lq = [(k, {'curr': 'JPY', 'locale': 'en-US'}.get(k, v)) for k, v in urllib.parse.parse_qsl(sp.query)
              if k not in ('searchWord', 'destName')]
        lst = 'https://www.trip.com/hotels/list?' + urllib.parse.urlencode(lq) + '&' + _aff + '&trip_sub1=' + track
        cells = ''
        for h in F['hotels']:
            nm = h[1] or _ESF['hotels'].get(h[2], '')
            if not nm:
                todo.append(f'{where} 住宿 {h[2]}（{h[0]}）沒有英文名')
                nm = h[0]
            d = h[3].replace('<', 'under ').replace('m', ' m')
            cells += (f'<a class="adp" href="{html.escape(_esf_trip(h[2], track + "_" + h[2], _FD_CITY[city][1]))}" target="_blank" rel="nofollow noopener sponsored">'
                      f'<b>{html.escape(nm)}</b><s>{html.escape(d)} from {html.escape(st_en)} Station</s>'
                      f'<u><i>★ {h[4]}</i><span>{h[5]:,} reviews</span></u></a>')
        one = ' one' if len(F['hotels']) == 1 else ''
        _ads = (f'Every place within 500 m of the station rated 8.8 or higher on Trip.com with more than 100 reviews. Ratings as of {_en_md(checked)}.'
                if F['hotels'] else
                f'On {_en_md(checked)} there was nothing within 500 m of the station rated 8.8 or higher on Trip.com with more than 100 reviews. '
                'The link below shows everything nearby.')
        return (f'<aside class="adbox mid" data-ad="auto"><div class="adhd"><i>Ad</i><span>Partner links: these take you to Trip.com, '
                'and this site may earn a commission if you book.</span></div>'
                f'<div class="adbd"><div class="adt">Places to stay near {html.escape(st_en)} Station</div>'
                f'<div class="ads">{_ads}</div>'
                + (f'<div class="adpl{one}">{cells}</div>' if cells else '') +
                f'<a class="adgo" href="{html.escape(lst)}" target="_blank" rel="nofollow noopener sponsored">'
                f'<span class="agi">🏨</span><span class="agt">See everything near {html.escape(st_en)} Station on Trip.com'
                '<s>Prices and availability as shown on Trip.com</s></span><span class="aga">→</span></a>'
                '</div>'
                f'<p class="adfp">This site doesn\'t sell these stays and hasn\'t checked prices or availability. Names and ratings checked on {_en_md(checked)}. '
                'The restaurant lists on this page are compiled separately and have nothing to do with these ads.</p></aside>')

    _esf_foot_a = ('Prices on this page are in Japanese yen, as listed by each official source. Boxes marked Ad link to KKday; '
                   "if you book through them, this site may earn a commission at no extra cost to you.")
    _esf_foot_b = ('Budgets on this page are in Japanese yen, as listed on Tabelog. Boxes marked Ad link to Trip.com; '
                   "if you book through them, this site may earn a commission at no extra cost to you.")

    _esf_pages = [(s, c) for s, c, _ in _FD_PAGES if f'/{c}/{s}-food/' in EN_PAGES and s in _ESF['stations']]
    for _esf_slug, F in FD['stations'].items():
        _city = F.get('city', 'tokyo')
        _zu = f'/{_city}/{_esf_slug}-food/'
        if _zu not in EN_PAGES:
            continue
        _todo_here = []
        _w = f'{_zu} 英文版'
        S = _ESF['stations'].get(_esf_slug)
        if not S or not S.get('name') or not S.get('station'):
            _en_todo.append(f'{_w}：data 檔沒有這一站的英文站名，英文頁沒寫')
            continue
        _lines_ok = S.get('_of') == _esf_of(F) and S.get('lines')
        if not _lines_ok:
            _en_todo.append(f'{_w}：中文的站名或路線改了（新雜湊 {_esf_of(F)}），英文頁先不寫路線')
        _ck = F.get('checked', FD['checked'])  # 後來加的站有自己的查證日
        _st = F['station']
        _nm, _sten = S['name'], S['station']
        _ce = _ESF_CITY[_city]
        _main, _sw = F['main'], F['sweets']
        _all = _main + _sw
        _hy = [r for r in _all if r['hy']]
        _aw = [r for r in _all if r['aw']]
        _top = _main[0]
        _cheap = [r for r in _main if r['lunch'].startswith(('-', '1,000-'))]
        _ramen = [r for r in _main if any(g in _FD_RAMEN for g in r['genre'])]
        _multi = [r for r in _all if '提供多語言菜單' in r['tags']]
        _sora = [r for r in _all if 'ソラマチ' in r['ja']]
        _n = len(_all)
        _rows_main = ''.join(_esf_li(r, _st, _city, _todo_here, _w) for r in _main)
        _rows_sw = ''.join(_esf_li(r, _st, _city, _todo_here, _w) for r in _sw)
        _hotels = _esf_hotels(F, _esf_slug, _ck, _city, _sten, _todo_here, _w)

        def _nm_of(r):
            return (_ESF['shops'].get(r['id']) or ['', ''])[1] if (_ESF['shops'].get(r['id']) or [''])[0] == r['ja'] else r['ja']

        _gc = collections.Counter(r['genre'][0] for r in _main)
        _g3 = [(_ESF['genres'].get(g) or '').split(' (')[0] for g, _ in _gc.most_common(3)]
        _g3 = [' '.join(w[:1].upper() + w[1:] for w in g.split()) for g in _g3 if g]
        if len(_hy) <= 8:
            _hyt = ': ' + ', '.join(html.escape(_nm_of(r)) for r in _hy) + '.'
        else:
            _hc = collections.Counter(_ESF_HY.get(r['hy'][4:], r['hy'][4:]) for r in _hy)
            _hyt = ('. By category: ' + ', '.join(f'{k} {v}' for k, v in _hc.most_common(6))
                    + (' and more.' if len(_hc) > 6 else '.'))
        _tldr = [f'<li><b>{len(_hy)} Tabelog 100 pick{"s" if len(_hy) > 1 else ""}</b>{_hyt}</li>' if _hy else
                 '<li><b>No Tabelog 100 picks</b> in the top 100 of the ranking for this station.</li>']
        if _aw:
            _awo = sorted(_aw, key=lambda r: ('gold', 'silver', 'bronze').index(r['aw'][4:]) if r['aw'][4:] in _ESF_AW else 9)
            _tldr.append(f'<li><b>{len(_aw)} Tabelog Award winner{"s" if len(_aw) > 1 else ""}</b>: '
                         + ', '.join(f'{html.escape(_nm_of(r))} ({_ESF_AW.get(r["aw"][4:], "")})' for r in _awo[:8])
                         + (". The rest are marked 'Tabelog Award' in the lists." if len(_aw) > 8 else '.') + '</li>')
        _tg = ', '.join(_esf_genres(_top, [], _w))
        _tldr.append(f'<li><b>Highest score</b>: {html.escape(_nm_of(_top))} ({_top["score"]:.2f}'
                     + (f', {html.escape(_tg)}' if _tg else '') + ').</li>')
        _cr = len([r for r in _cheap if r in _ramen])
        _tldr.append(f'<li><b>Lunch for under ¥2,000</b>: {len(_cheap)} of the {len(_main)} restaurants list{"s" if len(_cheap) == 1 else ""} a lunch budget of ¥1,999 or less'
                     + ((', and 1 of those is a ramen, tsukemen or mazesoba shop' if _cr == 1 else
                         f', and {_cr} of those are ramen, tsukemen or mazesoba shops' if _cr else
                         ', none of them ramen, tsukemen or mazesoba shops') if _ramen and _cheap else '') + '.</li>')
        _tldr.append(f"<li><b>{len(_multi)} with a multilingual menu</b> according to Tabelog: "
                     + ("it's" if len(_multi) == 1 else "they're") + " marked 'Multilingual menu' below. Tabelog doesn't say which languages.</li>"
                     if _multi else "<li><b>None marked on Tabelog as having a multilingual menu.</b></li>")
        if _sora:
            _tldr.append(f"<li><b>{len(_sora)} inside Tokyo Skytree Town's Solamachi</b>: "
                         "the ones with <span lang=\"ja\">ソラマチ</span> in their Japanese name, so you don't have to go out of the station to find them.</li>")
        if _top['near'] == _st:
            _topw = f'{_top["dist"]} m from {_sten} Station'
        else:
            _ne = _ESF['near'].get(_city, {}).get(_top['near'])
            _topw = f'nearest station {_ne} ({_top["dist"]} m)' if _ne else f'{_top["dist"]} m from the nearest station'
        _faq = [
            (f'Are there any Tabelog 100 restaurants near {_nm}?',
             (f'This page lists {len(_hy)} (checked on {_en_md(_ck)}): '
              + ', '.join(f'{_nm_of(r)} ({_ESF_HY.get(r["hy"][4:], r["hy"][4:])})' for r in _hy[:12])
              + ('. The full list is above.' if len(_hy) > 12 else '.')) if _hy else
             f'None of the top 100 in Tabelog\'s ranking for this station had the Tabelog 100 mark on {_en_md(_ck)}.'),
            (f'Which restaurant near {_nm} has the highest Tabelog score?',
             f'{_nm_of(_top)}, {_top["score"]:.2f}' + (f', {_tg}' if _tg else '') + f', {_topw}. '
             f'Checked on {_en_md(_ck)}; scores change.'),
        ]
        if _ramen:
            _faq.append((f'Is there cheap ramen near {_nm}?',
                         f'{len(_ramen)} of the restaurants on this page serve{"s" if len(_ramen) == 1 else ""} ramen, tsukemen or mazesoba, for example '
                         + ', '.join(f'{_nm_of(r)} (lunch {_esf_yen(r["lunch"]) if r["lunch"] else "budget not listed"})' for r in _ramen[:3]) + '.'))
        if _multi:
            _faq.append((f'Are there restaurants with English or multilingual menus near {_nm}?',
                         f'{len(_multi)} {"is" if len(_multi) == 1 else "are"} marked on Tabelog as having a multilingual menu, for example '
                         + ', '.join(_nm_of(r) for r in _multi[:4])
                         + ". Tabelog doesn't say which languages, so check with the restaurant whether English is one of them."))
        if _sora:
            _faq.append(('What is there to eat in Tokyo Skytree (Solamachi)?',
                         f'{len(_sora)} of the places on this page are inside Tokyo Solamachi: ' + ', '.join(_nm_of(r) for r in _sora) + '.'))
        _others = ', '.join(f'<a href="{U(f"/en/{c}/{s}-food/")}">{html.escape(_ESF["stations"][s]["name"])}</a>'
                            for s, c in _esf_pages if s != _esf_slug and c == _city)
        _more = [f'<a href="{U(EN_PAGES[u])}">{html.escape(t)}</a>' for u, t in _ESF_MORE[_city] if u in EN_PAGES]
        _lines = f' ({html.escape(S["lines"])})' if _lines_ok else ''
        _sfx = S.get('suffix', '')
        _foot = en_foot(True)
        if _esf_foot_a not in _foot:
            _en_todo.append(f'{_w}：en_foot 的分潤說明文字改了，頁尾要跟著改')
        write(f'en{_zu}index.html',
          en_head(f'{_nm} Food: {_n} Top-Rated Restaurants on Tabelog{(" " + _sfx) if _sfx else ""}'
                  + (f', {", ".join(_g3)}, Sweets and Hotels' if _g3 else ''),
                  f'The {len(_main)} highest-rated restaurants and {len(_sw)} sweets shops and cafes near {_nm} on Tabelog'
                  + (f', including {len(_hy)} Tabelog 100 picks' if _hy else '')
                  + f'. Nearest station, budget, closing days, multilingual menus and a Tabelog link for each. Checked on {_en_md(_ck)}.',
                  _zu, _alp_ld(_faq))
          + en_topnav(_zu)
          + crumbs([('English guides', '/en/'), (f'Food near {html.escape(_nm)}', None)])
          + f'<h1>Where to eat near {html.escape(_nm)}: {_n} top-rated places on Tabelog</h1>'
          + f'<p class="lede">Restaurants around {html.escape(_nm)}{_lines}, picked from the top of Tabelog\'s ranking for '
            f'{html.escape(_sten)} Station (<span lang="ja">{html.escape(F["station_ja"])}</span>) in score order: '
            f'{len(_main)} restaurants and {len(_sw)} sweets shops, bakeries and cafes, plus every Tabelog 100 pick. '
            "Names are as shown on Tabelog's English site, with the Japanese name (what the sign says) underneath, and the links go there too. "
            f'Scores, budgets and closing days are as listed on Tabelog on {_en_md(_ck)}.</p>'
          + '<div class="tldr"><ul>' + ''.join(_tldr) + '</ul></div>'
          + f'<h2>{len(_main)} restaurants</h2><p>Highest Tabelog score first. Distances are the straight-line distance to the nearest station as Tabelog lists it; '
            f'when that isn\'t {html.escape(_sten)} Station, the station is named.</p>'
          + '<ul class="xl">' + _rows_main + '</ul>'
          + _hotels
          + f'<h2>{len(_sw)} sweets shops, bakeries and cafes</h2>'
          + '<ul class="xl">' + _rows_sw + '</ul>'
          + '<h2>How these were picked</h2><ul class="pick">'
            f'<li>Tabelog\'s ranking for <span lang="ja">{html.escape(F["station_ja"])}</span>, sorted by score: the top 30 restaurants and the top 10 sweets shops, cafes and bakeries '
            f'({_esf_lk(F["rank"].replace("/tw/", "/en/"), "Tabelog ranking")}).</li>'
            '<li>Every place in the top 100 with a Tabelog 100 mark is included. The year on the mark is the year Tabelog selected it.</li>'
            "<li>Budgets are the ranges in Tabelog's listing. 'Not listed' means Tabelog doesn't give one, not that the meal isn't served.</li>"
            "<li>Closing days are as Tabelog's listing shows them. If none are listed, check the restaurant's page: it doesn't mean the place never closes.</li>"
            "<li>'Multilingual menu', 'Multilingual staff' and 'Cards accepted' appear only where Tabelog's listing says so. "
            "If it's not there, that doesn't mean it isn't available, or that the place is cash only.</li>"
            "<li>Scores change daily. Check opening hours and whether you need to book on the restaurant's page.</li></ul>"
          + (f'<p>Other stations in {_ce}: {_others}.' if _others else '<p>')
          + (f' See also: {", ".join(_more)}.' if _more else '') + '</p>'
          + faq_visible(_faq, 'FAQ')
          + f'<p class="disc">Tabelog and each restaurant\'s own announcements are what count. Checked on {_en_md(_ck)}.</p>'
          + _foot.replace(_esf_foot_a, _esf_foot_b))
        pages.append((f'/en{_zu}', 0.6))
        _en_todo.extend(dict.fromkeys(_todo_here))
