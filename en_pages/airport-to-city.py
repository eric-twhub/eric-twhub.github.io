# page: /tokyo/narita-airport-to-city/ | Narita Airport to Tokyo: Skyliner, N'EX or bus | Trains and getting around
# page: /tokyo/haneda-airport-to-city/ | Haneda Airport to central Tokyo: Keikyu, Monorail or bus | Trains and getting around
# page: /osaka/kansai-airport-to-city/ | Kansai Airport to Osaka and Kyoto: Haruka, rapi:t or bus | Trains and getting around
# page: /sapporo/new-chitose-airport-to-city/ | New Chitose Airport to Sapporo: JR or airport bus | Trains and getting around
# page: /nagoya/chubu-airport-to-city/ | Chubu Centrair Airport to Nagoya: μSKY, Meitetsu or bus | Trains and getting around
# page: /fukuoka/fukuoka-airport-to-city/ | Fukuoka Airport to Hakata and Tenjin: bus or subway | Trains and getting around
# page: /okinawa/naha-airport-to-city/ | Naha Airport to the city: Yui Rail or bus | Trains and getting around
# 成田、羽田、關西、新千歲、中部、福岡、那霸七個機場到市區的英文版。資料同 airport-city.json：車資、時間、換車次數、優惠票價格、upcoming 日期都直接讀 json，
# 結論句與 FAQ 的數字跟中文頁一樣當場拿（算法照 gen.py「機場進市區怎麼選」區段的 _apc_page）。
# 顯示的文字在 en_pages/data/airport-city-en.json：options 以 key、routes 以「to|opt」、discounts 以「opt|中文 name」、
# 售票處／unverified／suspended 以中文原文、時間補充（mins_kind 括號）以中文、upcoming 與 conflicts 以中文 what 對應；
# 少一項就印「英文版待更新」、那一項英文頁先不放（不會印出中文）。
# airport-city-en.json 的 _of 是翻譯當時 airport-city.json（不含 _ 開頭與 checked）的雜湊：中文改了建置會印「英文版待更新」，
# 對照改完英文後把 _of 換成建置印出的新雜湊。中文頁寫死在 gen.py 的結論句、FAQ 也照翻在這個檔，改中文那段要記得一起改。
# 英文頁拿掉的：台灣護照的說法（改照 who 原文寫資格）、「台灣廉航多半在第3航廈」「從台灣飛…降落在國際線」「台灣虎航」這類句子（改成一般敘述）、
# 城市麵包屑（札幌、名古屋、福岡、沖繩也還沒有英文城市頁）；只寫 ¥，沒有 Klook／平台商品。
# 新千歲、中部、福岡、那霸的結論句裡中文頁寫死的數字（直通班數、uシート 加價、站牌號碼、末班時間、μチケット）用正規式從資料文字欄位抓，抓不到那句就不放。
# 全部全域變數用 _eap_ 開頭，json 一律重新從檔案讀（不靠中文區段留下的 APC 與 _apc_ 函式）。
if os.path.exists('airport-city.json') and os.path.exists('en_pages/data/airport-city-en.json'):
    _eap_D = json.load(open('airport-city.json', encoding='utf-8'))
    _eap_E = json.load(open('en_pages/data/airport-city-en.json', encoding='utf-8'))
    _eap_src = {k: v for k, v in _eap_D.items() if not k.startswith('_') and k != 'checked'}
    _eap_h = hashlib.sha1(json.dumps(_eap_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eap_h != _eap_E.get('_of'):
        _en_todo.append(f'機場到市區：airport-city.json 改過（新雜湊 {_eap_h}），對照 en_pages/data/airport-city-en.json 更新英文後改 _of')

    _eap_es = html.escape
    _eap_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date().isoformat()
    _eap_chk = _eap_D['checked']
    _eap_chk_txt = f'{_EN_MON[int(_eap_chk[5:7]) - 1]} {int(_eap_chk[8:10])}, {_eap_chk[:4]}'
    _EAP_PAGE = {'NRT': '/tokyo/narita-airport-to-city/', 'HND': '/tokyo/haneda-airport-to-city/',
                 'KIX': '/osaka/kansai-airport-to-city/', 'CTS': '/sapporo/new-chitose-airport-to-city/',
                 'NGO': '/nagoya/chubu-airport-to-city/', 'FUK': '/fukuoka/fukuoka-airport-to-city/',
                 'OKA': '/okinawa/naha-airport-to-city/'}
    _EAP_ICON = {'train': '🚆', 'bus': '🚌', 'ferry': '⛴️', 'taxi': '🚕'}
    _EAP_IC = {'yes': 'Yes', 'no': 'No', 'partial': 'Partly', 'unknown': 'Not stated by the operator'}
    _eap_cjk = re.compile(r'[぀-ヿ㐀-鿿！-～]')

    def _eap_tr(d, key, what):
        t = (d or {}).get(key)
        if not t:
            _en_todo.append(f'機場到市區：{what}「{key}」沒有英文，英文頁先不放')
        return t

    def _eap_min(r):
        m = r.get('mins')
        if m is None:
            return None
        n = re.search(r'\d+', str(m))
        return int(n.group()) if n else None

    def _eap_mins(r):
        # 算法同中文頁 _apc_mins：最短／最快、約、範圍
        m = r.get('mins')
        if m is None:
            return 'not stated by the operator' if '沒寫' in (r.get('transfer_note') or '') else 'not yet confirmed'
        k = r.get('mins_kind') or ''
        s = str(m).replace('約 ', '約').replace('～', '–')
        if s.startswith('約'):
            return f'about {s[1:]} min'
        if '最短' in k or '最快' in k:
            return f'fastest {s} min'
        if k.startswith('約'):
            return f'about {s} min'
        return f'{s} min'

    def _eap_cap(s):
        return s[:1].upper() + s[1:]

    def _eap_low(s):
        return s[:1].lower() + s[1:]

    def _eap_mk(r):
        # mins_kind 括號裡的補充（從哪個航廈出發、一天幾班），日期與檢索方式拿掉；同中文頁 _apc_mk
        m = re.search(r'（(.*)）', r.get('mins_kind') or '')
        if not m:
            return ''
        s = re.sub(r'\d{4}-\d{2}(-\d{2})?( ?起| ?時刻表| ?改正)?[，、]?', '', m.group(1)).strip('，、 ')
        if s in ('', '自由席', '京急路線檢索', '機場官網'):
            return ''
        return _eap_tr(_eap_E['mk'], s, '時間補充') or ''

    def _eap_yen(n):
        return f'¥{n:,}'

    def _eap_ud(d):
        return (f'{_EN_MON[int(d[5:7]) - 1]} {int(d[8:])}, {d[:4]}' if len(d) == 10
                else f'{_EN_MONTH[int(d[5:7]) - 1]} {d[:4]}')

    _eap_css = ('<style>.lk.apj{display:flex;flex-wrap:wrap;row-gap:4px}.aprs{margin:.3em 0 1.2em;border-top:1px solid var(--line)}'
                '.apr{display:grid;grid-template-columns:minmax(0,1fr) 8.5em 7em 5em;gap:2px 12px;'
                'padding:9px 0;border-bottom:1px solid var(--line);align-items:start}'
                '.apr small{display:block;color:var(--dim);font-size:.78rem;font-weight:400;line-height:1.45}'
                '.apv{font-size:.95rem}'
                '@media(max-width:600px){.apr{grid-template-columns:repeat(3,minmax(0,1fr))}.apm{grid-column:1/-1}'
                '.apv::before{content:attr(data-l);display:block;color:var(--dim);font-size:.74rem}}'
                '.apsm{margin:.2em 0 .5em;font-size:.9rem;color:var(--dim)}'
                '.wnn{font-size:.86rem;color:var(--dim);margin:.4em 0 0}</style>')

    def _eap_page(a):
        code = a['code']
        zu = _EAP_PAGE[code]
        E = _eap_E[code]
        opts = {o['key']: o for o in a['options']}
        oen = {k: (_eap_tr(E['options'], k, f'{code} 交通方式') or {}) for k in opts}
        routes = a['routes']

        def oname(k):
            return oen.get(k, {}).get('name') or opts.get(k, {}).get('en') or k

        def oshort(k):
            return oen.get(k, {}).get('short') or oname(k)

        def R(to, opt):
            return next((r for r in routes if r['to'] == to and r['opt'] == opt), None)

        def fare(to, opt):
            r = R(to, opt)
            return _eap_yen(r['fare']) if r and r.get('fare') else 'not yet confirmed'

        def mins(to, opt):
            r = R(to, opt)
            return _eap_mins(r) if r else 'not yet confirmed'

        dests = []
        for r in routes:
            if r['to'] not in dests:
                dests.append(r['to'])
        dlab = {r['to']: ('Tokyo Station' if r['to'] == 'tokyo' else r['to_en']) for r in routes}

        def _dest_sec(i, to):
            rs = [r for r in routes if r['to'] == to]
            priced = [r for r in rs if r.get('fare')]
            timed = [r for r in rs if _eap_min(r) is not None and not r.get('mins_partial')]
            cheap = min(priced, key=lambda r: r['fare']) if priced else None
            fast = min(timed, key=lambda r: _eap_min(r)) if timed else None
            sm = []
            if cheap and fast and cheap is fast and len(priced) > 1 and len(timed) > 1:
                sm.append(f'Cheapest and fastest: {_eap_es(oshort(cheap["opt"]))} ({_eap_yen(cheap["fare"])}, '
                          f'{_eap_mins(fast).replace("fastest ", "")})')
                cheap = fast = None
            if cheap and len(priced) > 1:
                sm.append(f'Cheapest: {_eap_es(oshort(cheap["opt"]))} ({_eap_yen(cheap["fare"])})')
            if fast and len(timed) > 1:
                sm.append(f'fastest: {_eap_es(oshort(fast["opt"]))} ({_eap_mins(fast).replace("fastest ", "")})')
            rows = ''
            for r in sorted(rs, key=lambda r: (r.get('fare') is None, r.get('fare') or 0)):
                o = opts.get(r['opt'], {})
                t = _eap_tr(E['routes'], f'{r["to"]}|{r["opt"]}', f'{code} 路線') or {}
                st = t.get('station') or r.get('dest_station_en') or ''
                if r.get('transfer_note') and not t.get('note'):
                    _en_todo.append(f'機場到市區：{code} 路線「{r["to"]}|{r["opt"]}」的 transfer_note 沒有英文')
                sub = _eap_es(st) + (f' · {_eap_es(t["note"])}' if t.get('note') else '')
                ic = (f'<small>IC {_eap_yen(r["fare_ic"])}</small>'
                      if r.get('fare') and r.get('fare_ic') and r['fare_ic'] != r['fare'] else '')
                mk = _eap_mk(r)
                fa = f'<b>{_eap_yen(r["fare"])}</b>' if r.get('fare') else 'Not yet confirmed'
                tr = r.get('transfers')
                rows += (f'<div class="apr"><div class="apm">{_EAP_ICON.get(o.get("kind"), "")} <b>{_eap_es(oname(r["opt"]))}</b>'
                         f'<small>to {sub}</small></div>'
                         f'<div class="apv" data-l="Fare">{fa}{ic}</div>'
                         f'<div class="apv" data-l="Time">{_eap_cap(_eap_mins(r))}{"<small>" + _eap_es(mk) + "</small>" if mk else ""}</div>'
                         f'<div class="apv" data-l="Changes">{"Direct" if not tr else str(tr) + (" change" if tr == 1 else " changes")}</div></div>')
            return (f'<h3 id="to-{i}">To {_eap_es(dlab[to])}</h3>'
                    + (f'<p class="apsm">{_eap_cap("; ".join(sm))}</p>' if sm else '')
                    + f'<div class="aprs">{rows}</div>')

        def _opt_card(o):
            t = oen.get(o['key'], {})
            ic = _EAP_IC.get(o.get('ic_ok')) or 'Not stated by the operator'
            rows = []
            for lab, f in (('Seats', 'seat'), ('Frequency', 'freq'), ('IC cards', None), ('Where to buy', 'buy'), ('Luggage', 'luggage')):
                if f is None:
                    if not (o.get('ic_ok') or o.get('ic_note')):
                        continue
                    if o.get('ic_note') and not t.get('ic_note'):
                        _en_todo.append(f'機場到市區：{code} {o["key"]} 的 ic_note 沒有英文')
                    rows.append((lab, ic + (': ' + t['ic_note'] if o.get('ic_note') and t.get('ic_note') else '')))
                elif o.get(f):
                    if t.get(f):
                        rows.append((lab, t[f]))
                    else:
                        _en_todo.append(f'機場到市區：{code} {o["key"]} 的 {f} 沒有英文')
            if o.get('notes') and not t.get('notes'):
                _en_todo.append(f'機場到市區：{code} {o["key"]} 的 notes 沒有英文')
            return (f'<div class="memo"><b class="mt">{_EAP_ICON.get(o.get("kind"), "")} {_eap_es(oname(o["key"]))}</b><dl>'
                    + ''.join(f'<dt>{k}</dt><dd>{_eap_es(v)}</dd>' for k, v in rows)
                    + '</dl>' + (f'<p class="wnn">{_eap_es(t["notes"])}</p>' if o.get('notes') and t.get('notes') else '')
                    + (f'<p class="lk"><a href="{_eap_es(o["src"])}" target="_blank" rel="nofollow noopener">Official site</a></p>' if o.get('src') else '')
                    + '</div>')

        def _disc_card(x):
            t = _eap_tr(E['discounts'], f'{x["opt"]}|{x["name"]}', f'{code} 優惠票')
            if not t:
                return ''
            pt = x.get('price_text') or ''
            if pt and pt.endswith('起') and x.get('price'):
                price = f'From {_eap_yen(x["price"])}'
            elif pt:
                price = t.get('price_text') or ''
                if not price:
                    _en_todo.append(f'機場到市區：{code} 優惠票「{x["name"]}」的 price_text 沒有英文')
            elif x.get('price'):
                price = _eap_yen(x['price'])
            else:
                price = 'Not stated by the operator'
            rows = [('Price', price), ('Who can buy', t.get('who')), ('What you get', t.get('valid')), ('Where to buy', t.get('where'))]
            for f in ('who', 'valid', 'where', 'note'):
                if x.get(f) and not t.get(f):
                    _en_todo.append(f'機場到市區：{code} 優惠票「{x["name"]}」的 {f} 沒有英文')
            return (f'<div class="memo"><b class="mt">{_eap_es(x.get("en") or x["name"])}</b><dl>'
                    + ''.join(f'<dt>{k}</dt><dd>{_eap_es(v)}</dd>' for k, v in rows if v)
                    + '</dl>' + (f'<p class="wnn">{_eap_es(t["note"])}</p>' if x.get('note') and t.get('note') else '')
                    + f'<p class="lk"><a href="{_eap_es(x["src"])}" target="_blank" rel="nofollow noopener">Official site</a></p></div>')

        ups = sorted((u for u in _eap_D['upcoming'] if code in u.get('airports', [])), key=lambda u: u['date'])
        up_next = [u for u in ups if u['date'] >= _eap_today[:len(u['date'])]]
        up_past = [u for u in ups if u['date'] < _eap_today[:len(u['date'])] and u['date'] > _eap_chk[:len(u['date'])]]
        nxt = ''
        for u in up_next:
            w = _eap_tr(_eap_E['upcoming'], u['what'], '接下來會變的')
            if w:
                nxt += f'<li><b>From {_eap_ud(u["date"])}</b>: {_eap_es(w)}.</li>'
        for u in up_past:
            w = _eap_tr(_eap_E['upcoming'], u['what'], '接下來會變的')
            if w:
                nxt += (f'<li><b>In effect since {_eap_ud(u["date"])}</b>: {_eap_es(w)}. '
                        'The figures in the tables above are from before the change.</li>')
        for s in a.get('suspended') or []:
            w = _eap_tr(E.get('suspended'), s['what'], f'{code} 停駛中')
            if w:
                nxt += f'<li><b>Suspended</b>: {_eap_es(w)}.</li>'

        def dprice(opt, kw):
            x = next((x for x in a['discounts'] if x['opt'] == opt and kw in x['name']), None)
            return f'¥{x["price"]:,}' if x and x.get('price') else 'not yet confirmed'
        _sk1, _nx, _kt = dprice('skyliner', '單程'), dprice('nex', '去回'), dprice('rapit', 'トク割')
        _hkx = next((x for x in a['discounts'] if x['opt'] == 'haruka'), None)
        _hkm = re.search(r'京都 ([\d,]+)', _hkx['valid']) if _hkx else None
        _hk = f'¥{_hkm.group(1)}' if _hkm else 'not yet confirmed'
        tnote = _eap_tr(E, 'terminal_note', f'{code} 航廈說明') or ''

        # 每個目的地最便宜的一種（FAQ「最便宜怎麼去」用）
        def cheapest_list():
            out = []
            for to in dests:
                pr = [r for r in routes if r['to'] == to and r.get('fare')]
                if pr:
                    c = min(pr, key=lambda r: r['fare'])
                    tr = c.get('transfers')
                    out.append(f'{dlab[to]}: {oshort(c["opt"])}, {_eap_yen(c["fare"])} ({_eap_mins(c)}'
                               + (f', {tr} change{"s" if tr > 1 else ""})' if tr else ')'))
            return '; '.join(out)
        _allp = [r for r in routes if r.get('fare')]
        _c0 = min(_allp, key=lambda r: r['fare']) if _allp else None
        cheapest_ans = ((f'The cheapest fare on this page is the {oshort(_c0["opt"])} to {dlab[_c0["to"]]}, {_eap_yen(_c0["fare"])}. ' if _c0 else '')
                        + 'By destination, the cheapest option is: ' + cheapest_list() + '.')

        if code == 'NRT':
            title = "Narita Airport to Tokyo: Skyliner vs N'EX vs Bus (Fares and Times to Ueno, Tokyo Station, Shinjuku)"
            h1 = "Narita Airport to Ueno, Tokyo Station, Shinjuku and Asakusa: Skyliner, N'EX or bus?"
            desc = (f"Every way from Narita Airport into Tokyo, by destination: Skyliner to Ueno {fare('ueno', 'skyliner')}, "
                    f"N'EX to Tokyo Station {fare('tokyo', 'nex')}, Keisei Main Line to Ueno {fare('ueno', 'keisei_main')}, "
                    f"TYO-NRT bus to Tokyo Station {fare('tokyo', 'tyo_nrt')}. Fares, journey times, changes, IC cards, "
                    'and who can buy the discount tickets for foreign visitors.')
            _d = None
            _a, _b = R('ueno', 'keisei_main'), R('ueno', 'skyliner')
            if _a and _b and _eap_min(_a) and _eap_min(_b):
                _d = _eap_min(_a) - _eap_min(_b)
            lede = ('Narita is a long way from central Tokyo'
                    + (f': even to Ueno, the fastest and slowest trains differ by {_d} minutes or more' if _d else '')
                    + ". Find the station nearest where you're staying, then check the tables below; "
                      "every number comes from the operator's own site or the airport's.")
            picks = [
                f"Staying near <b>Ueno or Nippori</b>: the Skyliner is fastest, {mins('ueno', 'skyliner')} and {fare('ueno', 'skyliner')} to Ueno; "
                f"with the discount ticket for foreign visitors it's {_sk1} one way. To save money take the Keisei Main Line, "
                f"{fare('ueno', 'keisei_main')}, but it takes {mins('ueno', 'keisei_main')}.",
                f"<b>Asakusa</b>: the Access Express goes straight to Asakusa with no change, {fare('asakusa', 'access_express')}, "
                f"{mins('asakusa', 'access_express')}.",
                f"<b>Tokyo Station or Ginza</b>: the cheapest is the TYO-NRT bus, {fare('tokyo', 'tyo_nrt')} ({mins('tokyo', 'tyo_nrt')}); "
                f"to avoid road traffic take the N'EX, {fare('tokyo', 'nex')}, {mins('tokyo', 'nex')}.",
                f"<b>Shinjuku, Shibuya or Ikebukuro</b>: the N'EX goes to Shinjuku and Shibuya for {fare('shinjuku', 'nex')} with no change; "
                f"the Skyliner to Nippori then JR to Shinjuku is {fare('shinjuku', 'skyliner')}, {mins('shinjuku', 'skyliner')}; "
                f"the Limousine Bus to Shinjuku Station West Exit is {fare('shinjuku', 'limousine')}.",
                "Arriving at <b>Terminal 3</b>: there's no station there. Walk to Airport Terminal 2·3 Station in Terminal 2, about 10 minutes.",
            ]
            _ic = lambda k: (oen.get(k, {}).get('ic_note') or '').rstrip('.')
            faq = [
                ("Skyliner or N'EX: which is better from Narita?",
                 f"It depends where you're staying. The Skyliner runs on the Keisei line to Nippori and Ueno: {mins('ueno', 'skyliner')} "
                 f"and {fare('ueno', 'skyliner')} to Ueno. The N'EX is JR: {fare('tokyo', 'nex')} and {mins('tokyo', 'nex')} to Tokyo Station, "
                 f"and {fare('shinjuku', 'nex')} to Shinjuku, Shibuya or Shinagawa, all with no change. For foreign visitors, the Skyliner "
                 f"discount ticket is {_sk1} one way, and the N'EX TOKYO Round Trip Ticket is {_nx} (return within 14 days)."),
                ('What is the cheapest way from Narita Airport to central Tokyo?', cheapest_ans),
                ('How do I get from Narita to Shinjuku or Shibuya?',
                 f"With no change: the N'EX, {fare('shinjuku', 'nex')} to Shinjuku or Shibuya, or the Limousine Bus, {fare('shinjuku', 'limousine')} "
                 f"to Shinjuku Station West Exit ({mins('shinjuku', 'limousine')}). With one change: the Skyliner to Nippori then JR, "
                 f"{fare('shinjuku', 'skyliner')} and {mins('shinjuku', 'skyliner')} to Shinjuku, {fare('shibuya', 'skyliner')} and "
                 f"{mins('shibuya', 'skyliner')} to Shibuya."),
                ('How do I get to the train from Terminal 3?', tnote),
                ('Can I just tap in with Suica or PASMO?',
                 'On the Access Express, the Keisei Main Line and the JR Sobu Line Rapid, yes. Skyliner: ' + _ic('skyliner')
                 + ". N'EX: " + _ic('nex') + '. Buses each have their own rules; see each option above.'),
                ('Do I need to book the Limousine Bus?',
                 "The Limousine Bus has reserved seats: online booking opens one month ahead, and the airport ticket counters also sell "
                 "same-day tickets. For the TYO-NRT bus you buy a ticket for a set departure at the counter in the terminal; it doesn't take "
                 'advance bookings at the moment.'),
            ]
        elif code == 'HND':
            title = 'Haneda Airport to Shinjuku, Shibuya and Tokyo Station: Keikyu vs Monorail vs Bus (Fares and Times)'
            h1 = 'Haneda Airport to Shinagawa, Shinjuku, Shibuya and Asakusa: Keikyu, Monorail or bus?'
            desc = (f"Haneda Airport Terminal 3 to central Tokyo: Keikyu to Shinagawa {fare('shinagawa', 'keikyu')}, Tokyo Monorail to "
                    f"Hamamatsucho {fare('hamamatsucho', 'monorail')}, Limousine Bus to Shinjuku {fare('shinjuku', 'limousine')}. "
                    'Fares, times and changes by destination, plus late-night buses and discount tickets.')
            lede = ("Haneda is close to the city, so none of the options is expensive; the difference is whether you change trains and how "
                    "much luggage you have. Find the station nearest where you're staying, then check the tables below; every number comes "
                    "from the operator's own site or the airport's.")
            picks = [
                f"Staying near <b>Shinagawa, Asakusa or Yokohama</b>: Keikyu is easiest, {fare('shinagawa', 'keikyu')} and "
                f"{mins('shinagawa', 'keikyu')} to Shinagawa; it runs through onto the Toei Asakusa Line to Asakusa for "
                f"{fare('asakusa', 'keikyu')} with no change; {fare('yokohama', 'keikyu')} to Yokohama.",
                f"<b>Shinjuku, Shibuya or Ikebukuro</b>: by train, Keikyu to Shinagawa then JR, {fare('shinjuku', 'keikyu')} and "
                f"{mins('shinjuku', 'keikyu')} to Shinjuku. With lots of luggage take the Limousine Bus to Shinjuku Station West Exit, "
                f"{fare('shinjuku', 'limousine')}, {mins('shinjuku', 'limousine')}, no change.",
                f"<b>Hamamatsucho or around Tokyo Tower</b>: the Tokyo Monorail to Hamamatsucho, {fare('hamamatsucho', 'monorail')}, "
                f"{mins('hamamatsucho', 'monorail')} on the Airport Rapid.",
                f"<b>Tokyo Station or Ueno</b>: Keikyu to Shinagawa then JR, {fare('tokyo', 'keikyu')} to Tokyo Station and "
                f"{fare('ueno', 'keikyu')} to Ueno.",
            ]
            _hd = {x['opt']: x for x in a['discounts']}
            _hdt = {k: (E['discounts'].get(f'{k}|{x["name"]}') or {}) for k, x in _hd.items()}
            _disc_ans = ''
            if 'keikyu' in _hd and _hd['keikyu'].get('price') and _hdt['keikyu']:
                _disc_ans += (f'{_hd["keikyu"]["en"]}, from {_eap_yen(_hd["keikyu"]["price"])}. {_hdt["keikyu"].get("valid", "")}. '
                              f'{_hdt["keikyu"].get("where", "")} ')
            if 'monorail' in _hd and _hd['monorail'].get('price') and _hdt['monorail']:
                _disc_ans += (f'{_hd["monorail"]["en"]}, {_eap_yen(_hd["monorail"]["price"])}. {_hdt["monorail"].get("valid", "")}. '
                              f'Sold at: {_hdt["monorail"].get("where", "")}.')
            _late = (E.get('faq') or {}).get('late_bus') or ''
            faq = [
                ('Keikyu or the Tokyo Monorail: which is better from Haneda?',
                 f"Keikyu is {fare('shinagawa', 'keikyu')} and {mins('shinagawa', 'keikyu')} to Shinagawa, and runs through onto the Toei "
                 'Asakusa Line to Asakusa, Oshiage and Shimbashi with no change; for Tokyo Station, Shinjuku, Shibuya, Ikebukuro and Ueno you '
                 f"change to JR at Shinagawa. The Tokyo Monorail only goes to Hamamatsucho ({fare('hamamatsucho', 'monorail')}, "
                 f"{mins('hamamatsucho', 'monorail')} on the Airport Rapid), where you change to the JR Yamanote Line."),
                ('Haneda to Shinjuku: train or bus?',
                 f"Keikyu to Shinagawa then JR is {fare('shinjuku', 'keikyu')} and {mins('shinjuku', 'keikyu')}. The Limousine Bus to Shinjuku "
                 f"Station West Exit is {fare('shinjuku', 'limousine')} and {mins('shinjuku', 'limousine')} with no change, and there are many "
                 "buses from Terminal 3. If you have lots of luggage and don't want to drag it through the change at Shinagawa, take the bus."),
                ('What is the cheapest way from Haneda Airport to central Tokyo?', cheapest_ans),
                ('Is there any way into the city late at night?',
                 (_late + ' ' if _late else '') + "For last trains, see this site's guide to last trains from Japan's airports."),
                ('Are there discount tickets from Haneda?',
                 'Both tickets on this page are open to anyone, not just foreign visitors. ' + _disc_ans.strip()),
                ('Can I just tap in with Suica or PASMO?',
                 'Yes, on both Keikyu and the Tokyo Monorail, and Keikyu also takes contactless credit cards. The Limousine Bus ticket '
                 'machines at the airport take IC cards.'),
            ]
        elif code in ('CTS', 'NGO', 'FUK', 'OKA'):
            def _rx(to, opt, pat, field='transfer_note'):
                r = R(to, opt)
                m = re.search(pat, (r or {}).get(field) or '')
                return m.group(1) if m else None

            def _ot(k, f):
                return oen.get(k, {}).get(f) or ''

            def _dt(x, f):
                return (E['discounts'].get(f'{x["opt"]}|{x["name"]}') or {}).get(f) or ''
            _tx = _ot('taxi', 'notes') if opts.get('taxi', {}).get('notes') else ''
            _src = "every number comes from the operator's own site or timetable."
            if code == 'CTS':
                _otn = _rx('otaru', 'airport_rapid', r'直通小樽每天 (\d+) 班')
                _us = _rx('sapporo', 'airport_rapid', r'uシート 加 ([\d,]+)')
                _usx = _rx('sapporo', 'airport_rapid', r'えきねっと ([\d,]+)')
                _stp = re.search(r'往札幌市區的巴士在國際線 (\d+) 號乘車處', a.get('terminal_note') or '')
                _sn = next((x for x in a['discounts'] if '登別' in x['name']), None)
                _snd = re.search(r'連續 (\d+) 天', (_sn or {}).get('valid') or '')
                _bup = next((u for u in up_next if '巴士' in u['what']), None)
                _jr, _bs = R('sapporo', 'airport_rapid'), R('sapporo', 'airport_bus')
                _jr_best = bool(_jr and _bs and _jr.get('fare') and _bs.get('fare') and _jr['fare'] < _bs['fare']
                                and _eap_min(_jr) and _eap_min(_bs) and _eap_min(_jr) < _eap_min(_bs))
                title = 'New Chitose Airport to Sapporo: JR Rapid Airport vs Airport Bus (Fares and Times)'
                h1 = 'New Chitose Airport to Sapporo Station, Odori, Susukino and Otaru: JR or airport bus?'
                desc = (f"Every way from New Chitose Airport into Sapporo: JR Rapid Airport to Sapporo {fare('sapporo', 'airport_rapid')} "
                        f"({mins('sapporo', 'airport_rapid')}), the airport bus to Sapporo Station, Odori and Susukino "
                        f"{fare('susukino', 'airport_bus')}, JR through trains to Otaru {fare('otaru', 'airport_rapid')}. Getting from the "
                        'international terminal, whether Suica works, whether taxis have fixed fares'
                        + (f", and the airport bus timetable change on {_eap_ud(_bup['date'])}." if _bup else '.'))
                lede = ('International flights arrive at the international terminal. '
                        + ('For Sapporo Station, JR is both the fastest and the cheapest; ' if _jr_best else 'For Sapporo Station there is JR; ')
                        + 'for hotels around Odori, Susukino and Nakajima Park, the airport bus drops you nearby. '
                        "Find where you're staying, then check the tables below; " + _src)
                picks = [
                    f"Staying near <b>Sapporo Station</b>: JR Rapid Airport is {'the cheapest and the fastest, ' if _jr_best else ''}"
                    f"{fare('sapporo', 'airport_rapid')}, {mins('sapporo', 'airport_rapid')}."
                    + ((f' To be sure of a seat, the u-Seat reserved car (car 4) is ¥{_us} extra'
                        + (f' (¥{_usx} booked ticketless on Eki-net)' if _usx else '') + '.') if _us else ''),
                    f"<b>Odori, Susukino or Nakajima Park</b>: the airport bus takes you close to the hotels, {mins('odori', 'airport_bus')} "
                    f"to Odori and {mins('susukino', 'airport_bus')} to Susukino, both {fare('susukino', 'airport_bus')}, "
                    'with no dragging your luggage onto the subway.',
                    f"<b>Straight to Otaru</b>: JR through trains to Otaru, {fare('otaru', 'airport_rapid')}, {mins('otaru', 'airport_rapid')}"
                    + (f', {_otn} through trains a day' if _otn else '')
                    + '. Take a train showing Otaru as its destination; trains for Teine or Hoshimi don\'t go to Otaru.',
                    'Arriving at the <b>international terminal</b>: New Chitose Airport Station is on B1F of the domestic terminal; from the '
                    'international terminal, walk there through the connecting facility (with moving walkways).'
                    + (f' Buses into Sapporo leave from stop {_stp.group(1)} at the international terminal.' if _stp else ''),
                ]
                if _sn and _sn.get('price'):
                    picks.append(f"Visiting <b>Sapporo, Otaru and Noboribetsu</b>: the {_eap_es(_sn['en'])} for non-Japanese passport "
                                 f"holders costs from {_eap_yen(_sn['price'])}"
                                 + (f', valid for {_snd.group(1)} consecutive days,' if _snd else ',')
                                 + ' and covers JR from the airport to Sapporo and Otaru.')
                faq = [
                    ('New Chitose Airport to Sapporo: JR or bus?',
                     f"To Sapporo Station take JR: {fare('sapporo', 'airport_rapid')} and {mins('sapporo', 'airport_rapid')}"
                     + (', cheaper and faster than the bus. ' if _jr_best else '. ')
                     + f"If you're staying around Odori, Susukino or Nakajima Park, take the airport bus: {fare('susukino', 'airport_bus')}, "
                     f"{mins('susukino', 'airport_bus')} to Susukino, and you get off right in the hotel area."),
                    ('Can I just tap in with Suica?',
                     (_eap_cap(_ot('airport_rapid', 'ic_note')) + ' Airport bus: ' + _eap_cap(_ot('airport_bus', 'ic_note')))
                     if _ot('airport_rapid', 'ic_note') and _ot('airport_bus', 'ic_note') else ''),
                    ('Do I need to change trains to get to Otaru?',
                     'Not always. ' + (f'JR runs {_otn} through trains a day to Otaru' if _otn else 'Some JR trains run through to Otaru')
                     + f", {fare('otaru', 'airport_rapid')} and {mins('otaru', 'airport_rapid')}; at other times change at Sapporo. "
                     'Before boarding, check that the destination shown is Otaru.'),
                    ('Do taxis have a fixed fare?', _tx),
                    ('What if heavy snow stops JR?',
                     'When JR Hokkaido suspends services it suggests the airport bus or a taxi instead; buses may also be suspended or heavily '
                     'delayed when expressways close. On snowy days, check the service information on the JR Hokkaido and bus company '
                     'websites before you set off.'),
                ]
                _rp = [x for x in a['discounts'] if x['opt'] == 'airport_rapid' and _dt(x, 'price_text')]
                if _sn and _rp:
                    faq.append(('Are there discount tickets for foreign visitors?',
                                "Yes, JR Hokkaido's passes all cover New Chitose Airport Station: "
                                + '; '.join(f'{x["en"]}, {_dt(x, "price_text")}' for x in _rp) + '. Who can buy them: '
                                + _eap_low(_dt(_sn, 'who'))))
            elif code == 'NGO':
                _lmn = re.search(r'每天 (\d+) 班', opts.get('centrair_limousine', {}).get('freq') or '')
                _mtm = re.search(r'μチケット（特別車両券）([\d,]+)', opts.get('musky', {}).get('ic_note') or '')
                _mt = f'¥{_mtm.group(1)}' if _mtm else ''
                _t2 = re.search(r'步行約 (\d+) 分鐘', a.get('terminal_note') or '')
                _nl = re.search(r'（(0:\d{2})', opts.get('nagoya_bus_liner', {}).get('freq') or '')
                title = 'Chubu Centrair Airport to Nagoya: Meitetsu μSKY vs Limited Express vs Bus (Fares and Times)'
                h1 = 'Chubu Centrair International Airport to Nagoya Station, Kanayama and Sakae: μSKY, Meitetsu Limited Express or bus?'
                desc = (f"From Chubu Centrair into Nagoya: Meitetsu μSKY to Meitetsu Nagoya {fare('nagoya', 'musky')} "
                        f"({mins('nagoya', 'musky')}), the Meitetsu Limited Express in a regular car {fare('nagoya', 'meitetsu_ltd_exp')}, "
                        f"the Centrair Limousine bus to Sakae {fare('sakae', 'centrair_limousine')}. Getting from Terminal 2, taxi fares "
                        'and the late-night bus.')
                lede = ('From Centrair into Nagoya almost everyone takes Meitetsu; the difference is whether you pay extra for a μ-ticket '
                        "and a reserved seat. Find the station nearest where you're staying, then check the tables below; every number "
                        "comes from the operator's own site or the airport's.")
                picks = [
                    f"Staying near <b>Nagoya Station</b>: the regular cars of the Meitetsu Limited Express are the cheapest, "
                    f"{fare('nagoya', 'meitetsu_ltd_exp')}, {mins('nagoya', 'meitetsu_ltd_exp')}; the all-reserved μSKY is "
                    f"{fare('nagoya', 'musky')}, {mins('nagoya', 'musky')}" + (f'; the difference is the {_mt} μ-ticket.' if _mt else '.'),
                    f"<b>Kanayama</b>: both stop there, the Limited Express {fare('kanayama', 'meitetsu_ltd_exp')} and the μSKY "
                    f"{fare('kanayama', 'musky')}.",
                    f"<b>Sakae or Fushimi</b>: the Centrair Limousine goes straight to Sakae, {fare('sakae', 'centrair_limousine')}, "
                    f"{mins('sakae', 'centrair_limousine')}"
                    + (f', but there are only {_lmn.group(1)} buses a day' if _lmn else '') + ", and it doesn't pick up at Terminal 2.",
                    "Flying into <b>Terminal 2</b>: there's no station there; walk to Meitetsu's Central Japan International Airport Station"
                    + (f' (about {_t2.group(1)} minutes)' if _t2 else '') + ', or take the free terminal shuttle bus.',
                ]
                if R('nagoya', 'nagoya_bus_liner') and _nl:
                    picks.append(f"<b>Landing after midnight</b>: the Nagoya Bus Airport Liner leaves at {_nl.group(1)} for Nagoya Station "
                                 f"West Exit, {fare('nagoya', 'nagoya_bus_liner')}"
                                 + (', cash only.' if opts['nagoya_bus_liner'].get('ic_ok') == 'no' else '.'))
                faq = [
                    ('μSKY or the Meitetsu Limited Express?',
                     f"The μSKY is all reserved seats: {mins('nagoya', 'musky')} to Meitetsu Nagoya, {fare('nagoya', 'musky')}"
                     + (f' (the fare plus a {_mt} μ-ticket)' if _mt else ' (the fare plus a μ-ticket)')
                     + f". The regular cars of the Limited Express are unreserved: {fare('nagoya', 'meitetsu_ltd_exp')}, "
                     f"{mins('nagoya', 'meitetsu_ltd_exp')}; sitting in the Special Cars (cars 1 and 2) also needs a μ-ticket. "
                     'To save money take a regular car on the Limited Express; to be sure of a seat take the μSKY.'),
                    ('Can I pay for Meitetsu with an IC card or a credit card?', _eap_cap(_ot('musky', 'ic_note'))),
                    ('Flying into Terminal 2: how do I get to the train?', tnote),
                    ('How much is a taxi from Centrair to Nagoya?', _tx),
                    ('Are there discount tickets for foreign visitors?',
                     "Meitetsu's own page of discount tickets lists no airport ticket only for foreign visitors. Travel booking platforms "
                     'sell a Meitetsu airport ticket marked as for foreign passport holders only; its price and conditions are whatever '
                     'the platform states.'),
                ]
            elif code == 'FUK':
                def _ic(to, opt):
                    r = R(to, opt)
                    return f' (IC {_eap_yen(r["fare_ic"])})' if r and r.get('fare_ic') and r['fare_ic'] != r.get('fare') else ''
                _tbl = _rx('dazaifu', 'tabito', r'末班 ([\d:]+)')
                _tcp = next((x for x in a['discounts'] if 'TOURIST CITY' in x['name']), None)
                _shm = re.search(r'車程約 (\d+) 分鐘', opts.get('shuttle', {}).get('notes') or '')
                _sh = f' (about {_shm.group(1)} minutes)' if _shm else ''
                _dsm = re.search(r'國際線 ([\d、]+) 號站牌', opts.get('nishitetsu_direct', {}).get('notes') or '')
                _ds = (' from stop' + ('s ' if '、' in _dsm.group(1) else ' ') + ' and '.join(_dsm.group(1).split('、'))
                       + ' at the international terminal') if _dsm else ' from the international terminal'
                _aem = re.search(r'國際線 (\d+) 號站牌', opts.get('airport_express', {}).get('notes') or '')
                _ae = f' from stop {_aem.group(1)}' if _aem else ''
                title = 'Fukuoka Airport to Hakata and Tenjin: Direct Bus vs Subway vs Airport Express (Fares and Times)'
                h1 = 'Fukuoka Airport international terminal to Hakata Station, Tenjin, Dazaifu and Yufuin: bus or subway?'
                desc = (f"Fukuoka Airport's international terminal has no subway station. To Hakata Station, the Nishitetsu direct bus is "
                        f"{fare('hakata', 'nishitetsu_direct')} ({mins('hakata', 'nishitetsu_direct')}); to Tenjin, the Airport Express is "
                        f"{fare('tenjin', 'airport_express')}; or take the free shuttle bus to the subway, {fare('hakata', 'subway')}. "
                        'Plus direct buses to Dazaifu and Yufuin, taxis and passes.')
                lede = ('International flights arrive at the international terminal, but the subway station is at the domestic terminal on the '
                        'other side of the airport. To ride the subway you first take a free shuttle bus; if you would rather not change, '
                        'direct buses to Hakata, Tenjin, Dazaifu and Yufuin leave from right outside the international terminal. '
                        + _eap_cap(_src))
                picks = [
                    f"Staying near <b>Hakata Station</b>: the Nishitetsu direct bus{_ds}, {fare('hakata', 'nishitetsu_direct')}"
                    f"{_ic('hakata', 'nishitetsu_direct')}, {mins('hakata', 'nishitetsu_direct')}, with no change. For the subway, first take "
                    f"the free shuttle bus to the domestic terminal{_sh}; the subway then takes {mins('hakata', 'subway')}, "
                    f"{fare('hakata', 'subway')}.",
                    f"<b>Tenjin</b>: the Airport Express{_ae} goes straight to Tenjin, {fare('tenjin', 'airport_express')}"
                    f"{_ic('tenjin', 'airport_express')}, {mins('tenjin', 'airport_express')}, and <mark>takes only IC cards and cash</mark>; "
                    f"the shuttle bus and subway to Tenjin is {fare('tenjin', 'subway')}.",
                    f"<b>Straight to Dazaifu</b>: the direct bus Tabito, {fare('dazaifu', 'tabito')}, {mins('dazaifu', 'tabito')}"
                    + (f'; the last bus from the international terminal leaves around {_tbl}, so there is nothing later in the afternoon'
                       if _tbl else '') + '.',
                    f"<b>Straight to Yufuin</b>: the highway bus Yufuin-go, {fare('yufuin', 'yufuin_go')}, {mins('yufuin', 'yufuin_go')}; "
                    'all seats are reserved, so book ahead.',
                ]
                if _tcp and _tcp.get('price'):
                    picks.append(f"<b>Getting around the city all day</b>: the FUKUOKA TOURIST CITY PASS for foreign visitors, from "
                                 f"{_eap_yen(_tcp['price'])}, gives a day of unlimited rides on the subway and city buses.")
                faq = [
                    ('How do I get to the subway from the international terminal?', tnote),
                    ('International terminal to Hakata Station: bus or subway?',
                     f"The Nishitetsu direct bus goes from the international terminal straight to the Chikushi Exit of Hakata Station, "
                     f"{fare('hakata', 'nishitetsu_direct')} and {mins('hakata', 'nishitetsu_direct')}, with no change. The subway itself "
                     f"is only {mins('hakata', 'subway')} and {fare('hakata', 'subway')} to Hakata, but you first take the free shuttle bus "
                     f"to the domestic terminal{_sh}. With lots of luggage, take the direct bus."),
                    ('Can I use Suica?',
                     ('Subway: ' + _eap_cap(_ot('subway', 'ic_note')) + ' Nishitetsu direct bus: ' + _eap_cap(_ot('nishitetsu_direct', 'ic_note'))
                      + ' Airport Express: ' + _eap_cap(_ot('airport_express', 'ic_note')))
                     if _ot('subway', 'ic_note') and _ot('nishitetsu_direct', 'ic_note') and _ot('airport_express', 'ic_note') else ''),
                    ('Can I take a bus straight from Fukuoka Airport to Dazaifu or Yufuin?',
                     f"Yes, both leave from the international terminal. For Dazaifu take Tabito, {fare('dazaifu', 'tabito')} and "
                     f"{mins('dazaifu', 'tabito')}; it only runs from the morning to the early afternoon. For Yufuin take the Yufuin-go, "
                     f"{fare('yufuin', 'yufuin_go')} and {mins('yufuin', 'yufuin_go')}; all seats are reserved, so book ahead."),
                    ('Do taxis have a fixed fare?', _tx),
                ]
            else:
                _t5 = re.search(r'每天 (\d+) 班', opts.get('tk05', {}).get('freq') or '')
                _yb = re.search(r'每天 (\d+) 班', opts.get('yanbaru_express', {}).get('freq') or '')
                _lm1 = re.search(r'A 區[^；，]*?每天只有 (\d+) 班', opts.get('limousine', {}).get('freq') or '')
                _d1 = next((x for x in a['discounts'] if '1 日乘車券' in x['name']), None)
                _d2 = next((x for x in a['discounts'] if '2 日乘車券' in x['name']), None)
                _bp = next((x for x in a['discounts'] if '周遊券' in x['name']), None)
                title = 'Naha Airport to Kokusai-dori, American Village and Senagajima: Yui Rail vs Airport Bus (Fares and Times)'
                h1 = 'Naha Airport to Kokusai-dori, American Village, Senagajima, Churaumi Aquarium and the outlet mall: monorail or bus?'
                desc = (f"From Naha Airport: the Yui Rail to Kenchomae at the end of Kokusai-dori {fare('kokusai', 'yui_rail')} "
                        f"({mins('kokusai', 'yui_rail')}), the direct bus to American Village in Chatan {fare('chatan', 'tk05')}, "
                        f"Senagajima {fare('senaga', 'tk02')}, Churaumi Aquarium {fare('churaumi', 'yanbaru_express')}. Whether Suica "
                        'works, day passes and taxis.')
                lede = ("The Yui Rail (Okinawa's monorail) takes you into central Naha; for Chatan, Senagajima, the outlet mall and Churaumi "
                        'Aquarium there are direct buses from the airport. Decide where you are heading first, then check the tables below; '
                        + _src)
                picks = [
                    f"Staying on <b>Kokusai-dori</b>: the Yui Rail to Kenchomae Station at the west end, {fare('kokusai', 'yui_rail')}, "
                    f"{mins('kokusai', 'yui_rail')}; to Makishi Station at the east end, {fare('makishi', 'yui_rail')}, "
                    f"{mins('makishi', 'yui_rail')}; Miebashi Station in between is {fare('miebashi', 'yui_rail')}."
                    + (' Suica and other transport IC cards work.' if opts.get('yui_rail', {}).get('ic_ok') == 'yes' else ''),
                    f"<b>American Village in Chatan</b>: the TK05 goes straight to Chatan Gateway, {fare('chatan', 'tk05')}, "
                    f"{mins('chatan', 'tk05')}" + (f', but there are only {_t5.group(1)} buses a day' if _t5 else '') + '.',
                    f"<b>Senagajima or Outlet Mall Ashibinaa</b>: the TK02 Umikaji Liner, {fare('senaga', 'tk02')} and "
                    f"{mins('senaga', 'tk02')} to Senagajima, {fare('ashibinaa', 'tk02')} and {mins('ashibinaa', 'tk02')} to the outlet mall"
                    + ("; it doesn't take transport IC cards" if opts.get('tk02', {}).get('ic_ok') == 'no' else '')
                    + ("; the last two buses of the evening don't stop at the outlet mall" if '最後兩班不停' in (opts.get('tk02', {}).get('notes') or '') else '')
                    + '.',
                    f"<b>Straight to Churaumi Aquarium</b>: the Yanbaru Express Bus to Kinen Koen Mae, {fare('churaumi', 'yanbaru_express')}, "
                    f"{mins('churaumi', 'yanbaru_express')}" + (f', {_yb.group(1)} buses a day' if _yb else '') + '.',
                ]
                _dp = [x for x in (_d1, _d2) if x and x.get('price') and _dt(x, 'valid')]
                faq = [
                    ('How do I get from Naha Airport to Kokusai-dori?',
                     f"Take the Yui Rail. The west end of Kokusai-dori is at Kenchomae Station ({fare('kokusai', 'yui_rail')}, "
                     f"{mins('kokusai', 'yui_rail')}) and the east end at Makishi Station ({fare('makishi', 'yui_rail')}, "
                     f"{mins('makishi', 'yui_rail')}); get off at whichever end your hotel is nearer."),
                    ('Can I use Suica on the Yui Rail?', _eap_cap(_ot('yui_rail', 'ic_note'))),
                    ('Does the Yui Rail have a day pass?',
                     ('Yes, open to anyone: ' + '; '.join(f'{x["en"]}, {_eap_yen(x["price"])}, {_eap_low(_dt(x, "valid"))}' for x in _dp) + '.')
                     if _dp else ''),
                    ('How do I get from Naha Airport to American Village?',
                     f"The TK05 Chatan direct shuttle to Chatan Gateway, {fare('chatan', 'tk05')} and {mins('chatan', 'tk05')}"
                     + (f', {_t5.group(1)} buses a day' if _t5 else '')
                     + ('; the Airport Limousine Bus (zone A) also goes to Chatan Gateway, but only '
                        + ('once a day' if _lm1.group(1) == '1' else f'{_lm1.group(1)} times a day') + ' at the moment.' if _lm1 else '.')),
                    ('Do taxis have a fixed fare?', _tx),
                ]
                if _bp and _dt(_bp, 'valid') and _dt(_bp, 'who'):
                    _bpp = (f'from {_eap_yen(_bp["price"])}' if (_bp.get('price_text') or '').endswith('起') and _bp.get('price')
                            else _eap_low(_dt(_bp, 'price_text')))
                    faq.append(('Can I use the Okinawa Bus Pass on airport buses?',
                                f'The {_bp["en"]} costs {_bpp}. {_dt(_bp, "valid")}. Who can buy it: {_eap_low(_dt(_bp, "who"))}'))
        else:
            title = 'Kansai Airport to Osaka and Kyoto: Haruka vs rapi:t vs Bus (Fares and Times)'
            h1 = 'Kansai Airport to Namba, Umeda, Kyoto, Kobe and Nara: Haruka, rapi:t or bus?'
            desc = (f"Every way from Kansai Airport into Osaka, Kyoto, Kobe and Nara: Nankai Airport Express to Namba "
                    f"{fare('namba', 'nankai_airport_exp')}, rapi:t {fare('namba', 'rapit')}, Haruka to Kyoto {fare('kyoto', 'haruka')}, "
                    f"Limousine Bus to Kyoto {fare('kyoto', 'kate_bus')}. Fares, times and changes by destination, and the current "
                    'HARUKA One-way Ticket prices for foreign visitors.')
            lede = ("For Namba, Nankai is the most direct; for Umeda and Kyoto it's JR; for Kobe and Nara there are direct buses. "
                    "Find the station nearest where you're staying, then check the tables below; every number comes from the operator's "
                    "own site or the airport's.")
            picks = [
                f"Staying near <b>Namba or Shinsaibashi</b>: the Nankai Airport Express is {fare('namba', 'nankai_airport_exp')}, "
                f"{mins('namba', 'nankai_airport_exp')}; the all-reserved rapi:t is {fare('namba', 'rapit')} ({_kt} with the Kanku Tokuwari "
                f"ticket), {mins('namba', 'rapit')}.",
                f"<b>Umeda (Osaka Station)</b>: the JR Kansai Airport Rapid Service goes there with no change, {fare('osaka', 'kanku_rapid')}, "
                f"{mins('osaka', 'kanku_rapid')}; the Haruka (unreserved) is {fare('osaka', 'haruka')}, {mins('osaka', 'haruka')}; "
                f"the bus is {fare('osaka', 'kate_bus')}.",
                f"<b>Kyoto</b>: the Haruka (unreserved) is {fare('kyoto', 'haruka')}, {mins('kyoto', 'haruka')}. The HARUKA One-way Ticket "
                f"for foreign visitors is {_hk} to Kyoto, but <mark>it isn't sold in Japan</mark>, so buy it online before you go. "
                f"The bus to Kyoto Station Hachijo Exit is {fare('kyoto', 'kate_bus')}.",
                f"<b>Kobe-Sannomiya or Nara</b>: direct Limousine Buses, {fare('sannomiya', 'kate_bus')} to Kobe-Sannomiya and "
                f"{fare('nara', 'kate_bus')} to JR Nara Station.",
                'Flying <b>Peach</b> (Terminal 2): there\'s no station at Terminal 2, so first take the free shuttle bus to the Aeroplaza '
                '(about 7–9 minutes).',
            ]
            _hkt = (E['discounts'].get(f'haruka|{_hkx["name"]}') or {}) if _hkx else {}
            _ich = next((v for k, v in E['unverified'].items() if k.startswith('ICOCA & HARUKA') and k in a['unverified']), '')
            faq = [
                ('rapi:t or the Nankai Airport Express to Namba?',
                 f"The Airport Express is {fare('namba', 'nankai_airport_exp')} and {mins('namba', 'nankai_airport_exp')}, with no limited "
                 f"express ticket needed. The rapi:t is {fare('namba', 'rapit')} and {mins('namba', 'rapit')}, all seats reserved; with the "
                 f"Kanku Tokuwari ticket it's {_kt}. Pick the rapi:t if you want to be sure of a seat."),
                ('Haruka or the Limousine Bus to Kyoto?',
                 f"The Haruka (unreserved) is {fare('kyoto', 'haruka')} and {mins('kyoto', 'haruka')}. The Limousine Bus to Kyoto Station "
                 f"Hachijo Exit is {fare('kyoto', 'kate_bus')} and {mins('kyoto', 'kate_bus')}, with no change. The HARUKA One-way Ticket for "
                 f"foreign visitors is {_hk} to Kyoto, but it isn't sold in Japan: buy it beforehand on the JR-WEST website or from a travel "
                 'agent outside Japan.'),
                ('What is the cheapest way from Kansai Airport to Osaka and Kyoto?', cheapest_ans),
            ]
            if _hkt.get('where') and _hkt.get('valid'):
                faq.append(('Can I buy the HARUKA One-way Ticket at the airport?',
                            'No. ' + _hkt['where'] + ' What it covers: ' + _hkt['valid'][:1].lower() + _hkt['valid'][1:] + '.'))
            if _ich:
                faq.append(('Is ICOCA & HARUKA still sold?',
                            _ich + ' The ticket for foreign visitors that the official site does describe is the HARUKA One-way Ticket.'))
            faq += [
                ('Flying Peach into Terminal 2: how do I get to the train?', tnote),
                ('How do I get to Umeda (Osaka Station) without changing?',
                 f"The JR Kansai Airport Rapid Service runs via Tennoji and round the Osaka Loop Line to Osaka Station, "
                 f"{fare('osaka', 'kanku_rapid')} and {mins('osaka', 'kanku_rapid')}, with no change; the Limousine Bus to the Osaka Station "
                 f"area is {fare('osaka', 'kate_bus')} and {mins('osaka', 'kate_bus')}."),
            ]
        faq = [(q, x) for q, x in faq if x]

        ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                         'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': x}}
                                        for q, x in faq]}, ensure_ascii=False)
        other_names = {'NRT': 'Narita Airport to Tokyo', 'HND': 'Haneda Airport to central Tokyo',
                       'KIX': 'Kansai Airport to Osaka and Kyoto', 'CTS': 'New Chitose Airport to Sapporo',
                       'NGO': 'Chubu Centrair Airport to Nagoya', 'FUK': 'Fukuoka Airport to Hakata and Tenjin',
                       'OKA': 'Naha Airport to the city'}
        others = [(c, EN_PAGES[u]) for c, u in _EAP_PAGE.items() if c != code and EN_PAGES.get(u)]
        _lt = EN_PAGES.get('/japan-airport-last-train/')
        conf = ''
        for c in _eap_D['conflicts']:
            if ((code in c['airports']) if c.get('airports') else
                    ((code == 'NRT' and '京成' in c['what']) or (code == 'HND' and '京急' in c['what'])
                     or (code == 'KIX' and '關西' in c['what']))):
                t = _eap_tr(_eap_E['conflicts'], c['what'], '官方寫法不一致')
                if t:
                    conf += f'<li><b>{_eap_es(t["what"])}</b>: {_eap_es(t["text"])}</li>'
        unv = ''.join(f'<li>{_eap_es(t)}</li>' for t in (_eap_tr(E['unverified'], u, f'{code} 還沒確認') for u in a['unverified']) if t)
        counters = ''
        for tc in a.get('ticket_counters') or []:
            t = _eap_tr(E['counters'], tc['name'], f'{code} 售票處')
            if t:
                counters += f'<li><b>{_eap_es(t["name"])}</b>: {_eap_es(t.get("place") or "")}</li>'
        has_next = bool(nxt)
        body = (
            f'<h1>{_eap_es(h1)}</h1>'
            f'<p class="by">Updated {_eap_chk} · from each operator\'s and airport\'s official site</p>'
            f'<p class="ap">{_eap_es(lede)}</p>'
            '<div class="pick"><b>The short answer</b><ul>' + ''.join(f'<li>{p}</li>' for p in picks) + '</ul></div>'
            '<nav class="atoc"><b>On this page</b><ol>'
            '<li><a href="#dest">By destination</a></li><li><a href="#opts">Each way to travel</a></li>'
            + ('<li><a href="#disc">Discount tickets</a></li>' if a['discounts'] else '')
            + ('<li><a href="#next">Coming changes</a></li>' if has_next else '')
            + '<li><a href="#faq">FAQ</a></li></ol></nav>'
            '<h2 id="dest">By destination: fare, time and changes</h2>'
            '<p class="ap">Fares are one-way adult fares; where an IC card is a little cheaper than a paper ticket, the IC fare is shown '
            'underneath. Times are from the official sites or timetables: "fastest" is the fastest train, and a range covers the '
            'difference between departures.</p>'
            + '<p class="lk apj">' + ''.join(f'<a href="#to-{i}">{_eap_es(dlab[to])}</a>' for i, to in enumerate(dests)) + '</p>'
            + ''.join(_dest_sec(i, to) for i, to in enumerate(dests))
            + '<h2 id="opts">Each way to travel: seats, IC cards, where to buy</h2>'
            + (f'<p class="ap">{_eap_es(tnote)}</p>' if tnote else '')
            + '<div class="memos">' + ''.join(_opt_card(o) for o in a['options']) + '</div>'
            + (f'<h3>Where to buy tickets at the airport</h3><ul>{counters}</ul>' if counters else '')
            + (('<h2 id="disc">Discount tickets</h2><div class="memos">' + ''.join(_disc_card(x) for x in a['discounts']) + '</div>')
               if a['discounts'] else '')
            + (f'<h2 id="next">Coming changes</h2><ul>{nxt}</ul>' if has_next else '')
            + '<p class="ap">'
            + (f'Landing late? See <a href="{U(_lt)}">last trains from Japan\'s airports</a>. ' if _lt else '')
            + ('The other airports: ' + ', '.join(f'<a href="{U(u)}">{other_names[c]}</a>' for c, u in others) + '.' if others else '')
            + '</p>'
            + '<div id="faq"></div>' + faq_visible(faq, 'FAQ')
            + (f'<details class="more"><summary>Where the official sources disagree</summary><ul>{conf}</ul></details>' if conf else '')
            + (f'<details class="more"><summary>Not yet confirmed</summary><ul>{unv}</ul></details>' if unv else '')
            + '<details class="more"><summary>Sources</summary><ul>'
            + ''.join(f'<li>{_eap_es(oname(o["key"]))}: <a href="{_eap_es(o["src"])}" rel="nofollow noopener" target="_blank">'
                      f'{_eap_es(o["src"].split("//")[1].split("/")[0])}</a></li>' for o in a['options'] if o.get('src'))
            + '</ul></details>'
            + f'<p class="disc">The operators\' official notices are what count for fares and times, and this summary may miss something. '
              f'Checked on {_eap_chk_txt}; if the operators change anything later, this page may not catch up straight away. '
              'This page is an independent summary and has no connection with any of these companies or airports.</p>'
        )
        page = (en_head(title, desc, zu, '<script type="application/ld+json">' + ld + '</script>')
                + en_topnav(zu) + _eap_css + '<article class="art">' + body + '</article>' + en_foot())
        _left = sorted(set(_eap_cjk.findall(re.sub(r'<script.*?</script>|<head>.*?</head>', '', body, flags=re.S))))
        if _left:
            _en_todo.append(f'機場到市區：{EN_PAGES[zu]} 還有中日文字元 {"".join(_left)[:20]}')
        write(EN_PAGES[zu].lstrip('/') + 'index.html', page)
        pages.append((EN_PAGES[zu], 0.6))

    for _eap_a in _eap_D['airports']:
        if _eap_a['code'] in _EAP_PAGE and _eap_a['code'] in _eap_E:
            _eap_page(_eap_a)
