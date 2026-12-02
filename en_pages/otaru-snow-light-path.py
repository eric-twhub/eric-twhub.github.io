# page: /sapporo/otaru-snow-light-path/ | Otaru Snow Light Path 2027: dates, venues, volunteering and getting there | Winter and seasonal events
# 小樽雪燈之路 2027 的英文版。資料同 otaru.json：日期、點燈時間、歷年、車資、分鐘數、和札幌雪祭重疊天數都直接讀 json 當場算
# （算法照 gen.py「小樽雪燈之路 2027」區段）；中文結論句寫死的志工時段、餐券金額、天狗山點燈結束時間改從 json 文字欄位用正規式抓，抓不到那句就不放。
# 顯示的文字在 en_pages/data/otaru-en.json：venues 以 ja、access 以「from|to|mode」、rules／unverified 以中文原文、conflicts 以中文 what 對應；
# volunteer、snowfes 是整段。少一項就印「英文版待更新」、那一項英文頁先不放（不會印出中文）。
# otaru-en.json 的 _of 是翻譯當時 otaru.json（不含 _ 開頭與 checked）的雜湊：中文改了建置會印「英文版待更新」，對照改完英文後把 _of 換成新雜湊。
# 英文頁拿掉的：「台灣人可以當志工嗎」改成海外志工通用的問法，海外志工來源照官方日文頁與英文頁兩種寫法並列，不提台灣志工團體名；
# 城市麵包屑；延伸連結只連有英文版的頁。只寫 ¥，沒有 Klook／平台商品。全部全域變數用 _eot_ 開頭，json 重新從檔案讀。
if os.path.exists('otaru.json') and os.path.exists('en_pages/data/otaru-en.json'):
    _eot_D = json.load(open('otaru.json', encoding='utf-8'))
    _eot_E = json.load(open('en_pages/data/otaru-en.json', encoding='utf-8'))
    _eot_src = {k: v for k, v in _eot_D.items() if not k.startswith('_') and k != 'checked'}
    _eot_h = hashlib.sha1(json.dumps(_eot_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eot_h != _eot_E.get('_of'):
        _en_todo.append(f'小樽雪燈之路：otaru.json 改過（新雜湊 {_eot_h}），對照 en_pages/data/otaru-en.json 更新英文後改 _of')

    _eot_es = html.escape
    _eot_zu = '/sapporo/otaru-snow-light-path/'
    _eot_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _eot_chk = _eot_D['checked']
    _eot_chk_txt = f'{_EN_MON[int(_eot_chk[5:7]) - 1]} {int(_eot_chk[8:10])}, {_eot_chk[:4]}'
    _eot_e = _eot_D['edition_2027']
    _eot_sf = _eot_D['snowfes']
    _eot_hist = _eot_D['history']
    _eot_vol = _eot_D['volunteer']
    _eot_acc = _eot_D['access']
    _eot_cjk = re.compile(r'[぀-ヿ㐀-鿿！-～]')
    _EOT_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _eot_tr(d, key, what):
        t = (d or {}).get(key)
        if not t:
            _en_todo.append(f'小樽雪燈之路：{what}「{str(key)[:30]}」沒有英文，英文頁先不放')
        return t

    def _eot_d(s, wd=True, yr=False):
        d = datetime.date.fromisoformat(s) if isinstance(s, str) else s
        return (f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if yr else '')
                + (f' ({_EOT_WD[d.weekday()]})' if wd else ''))

    def _eot_hr(s):
        return (s or '').replace('～', '–')

    def _eot_min(a):
        s = str(a.get('mins') or '').replace('約 ', '約').replace('～', '–')
        if not s:
            return 'not stated'
        return f'about {s[1:]} min' if s.startswith('約') else f'{s} min'

    def _eot_re(pat, s, g=1):
        m = re.search(pat, s or '')
        return m.group(g) if m else None

    _eot_from = datetime.date.fromisoformat(_eot_e['from']) if _eot_e.get('from') else None
    _eot_to = datetime.date.fromisoformat(_eot_e['to']) if _eot_e.get('to') else None
    _eot_over = None
    if _eot_from and _eot_sf.get('from'):
        _a = max(_eot_from, datetime.date.fromisoformat(_eot_sf['from']))
        _b = min(_eot_to, datetime.date.fromisoformat(_eot_sf['to']))
        if _a <= _b:
            _eot_over = (_a, _b, (_b - _a).days + 1)
    _eot_past = _eot_to and _eot_today > _eot_to
    _eot_hh = sorted({h['hours'] for h in _eot_hist if h.get('hours')})
    _eot_hours = (_eot_hr(_eot_e['hours']) if _eot_e.get('hours') else
                  'not announced yet' + (f' ({_eot_hist[0]["year"]} to {_eot_hist[-1]["year"]}: {_eot_hr(_eot_hh[0])} every year)'
                                         if len(_eot_hh) == 1 else ''))
    _eot_jr = next((a for a in _eot_acc if a['from'] == '札幌' and '快速' in a['mode']), None)
    _eot_bus = next((a for a in _eot_acc if a['from'] == '札幌站前'), None)
    _eot_cts = next((a for a in _eot_acc if a['from'] == '新千歲機場' and 'JR' in a['mode']), None)
    _eot_walk = next((a for a in _eot_acc if a['to'] == '運河會場'), None)
    _eot_days = (_eot_from - _eot_today).days if _eot_from else None
    _eot_ndays = (_eot_to - _eot_from).days + 1 if _eot_from else None

    # 志工：時段、餐券門檻與金額從 volunteer 文字欄位抓
    _eot_vy = _eot_vol['year_of_info']
    _eot_slot = _eot_re(r'每天(\d+:\d+～\d+:\d+)', _eot_vol.get('period'))
    _eot_mealh = _eot_re(r'做滿(\d+)小時', _eot_vol.get('cost'))
    _eot_meal = _eot_re(r'發([\d,]+)日圓餐券', _eot_vol.get('cost'))
    _eot_vnew = '' if _eot_vy >= 2027 else 'Recruitment for 2027 hasn\'t been announced yet. '
    _eot_tengu = next((v for v in _eot_D['venues'] if v['ja'] == '天狗山会場'), None)
    _eot_tg_end = _eot_re(r'點燈\d+:\d+～(\d+:\d+)', (_eot_tengu or {}).get('hours'))
    _eot_tg_yr = _eot_re(r'(\d{4})年', (_eot_tengu or {}).get('hours'))

    _EV = _eot_E.get('venues') or {}
    _EA = _eot_E.get('access') or {}

    def _eot_vname(v):
        return (_EV.get(v['ja']) or {}).get('name') or ''

    def _eot_aen(a):
        return _eot_tr(_EA, f'{a["from"]}|{a["to"]}|{a["mode"]}', '交通')

    _eot_main = [_eot_vname(v) for v in _eot_D['venues']
                 if '2027' in (v.get('note') or '') and '沒有列' not in (v.get('note') or '') and _eot_vname(v)]

    _eot_picks = [
        (f'<b>2027, the 29th event</b>: {_eot_d(_eot_from)} to {_eot_d(_eot_to)}, {_eot_ndays} days'
         + (f', <mark>{_eot_days} days to go</mark>' if _eot_days and _eot_days > 0 else '') + '.'
         if _eot_from else '<b>2027 dates</b>: not announced yet.'),
        f'<b>Lighting hours</b>: {_eot_hours}.',
        ('<b>Main venues</b>: ' + ', '.join(_eot_es(n) for n in _eot_main) + '.') if _eot_main else '',
        (f'<b>Same trip as the Sapporo Snow Festival</b>: the Snow Festival runs {_eot_d(_eot_sf["from"])} to '
         f'{_eot_d(_eot_sf["to"])}, so both are on for {_eot_over[2]} days, {_eot_d(_eot_over[0])} to {_eot_d(_eot_over[1])}: '
         'the Snow Festival by day, Otaru\'s lights in the evening.' if _eot_over else ''),
        (f'<b>From Sapporo</b>: JR Rapid Airport ¥{_eot_jr["fare"]:,}, {_eot_min(_eot_jr)}; highway bus Kosoku Otaru '
         f'¥{_eot_bus["fare"]:,}, {_eot_min(_eot_bus)}. From Otaru Station it\'s about {str(_eot_walk["mins"]).replace("～", "–")} '
         'minutes on foot to the Canal venue.' if _eot_jr and _eot_bus and _eot_walk else ''),
        (f'<b>Volunteering</b>: {_eot_vnew}In {_eot_vy} you signed up through an online form on the official site'
         + (f', and slots ran {_eot_hr(_eot_slot)} every day' if _eot_slot else '')
         + '; the notice mentioned no fee and no help with travel or accommodation'
         + (f', and anyone working {_eot_mealh} hours or more got a ¥{_eot_meal} meal voucher' if _eot_mealh and _eot_meal else '')
         + '.'),
    ]
    _eot_picks = [p for p in _eot_picks if p]

    def _eot_venue(v):
        t = _eot_tr(_EV, v['ja'], '會場')
        if not t:
            return ''
        for f in ('where', 'walk', 'hours', 'note'):
            if v.get(f) and not t.get(f):
                _en_todo.append(f'小樽雪燈之路：會場「{v["ja"]}」的 {f} 沒有英文')
        rows = [('Where', t.get('where') if v.get('where') else None), ('Getting there', t.get('walk') if v.get('walk') else None),
                ('Hours', t.get('hours') if v.get('hours') else None)]
        return (f'<div class="memo"><b class="mt">🕯️ {_eot_es(t["name"])}</b><dl>'
                + ''.join(f'<dt>{k}</dt><dd>{_eot_es(x)}</dd>' for k, x in rows if x)
                + '</dl>' + (f'<p class="wnn">{_eot_es(t["note"])}</p>' if v.get('note') and t.get('note') else '')
                + f'<p class="lk"><a href="{_eot_es(v["src"])}" target="_blank" rel="nofollow noopener">Official source</a></p></div>')

    _EVOL = _eot_E.get('volunteer') or {}
    _eot_vrows = []
    for _k, _f in (('How to sign up', 'how'), ('Overseas volunteers', 'overseas'), ('Cost', 'cost'),
                   ('Dates and times', 'period'), ('Who and what', 'conditions')):
        if _eot_vol.get(_f):
            _x = _eot_tr(_EVOL, _f, '志工')
            if _x:
                _eot_vrows.append((_k, _x))

    _eot_arows = ''
    for _a in _eot_acc:
        _t = _eot_aen(_a)
        if not _t:
            continue
        if _a.get('note') and not _t.get('note'):
            _en_todo.append(f'小樽雪燈之路：交通「{_a["from"]}→{_a["to"]}」的 note 沒有英文')
        _fa = 'Free' if _a['fare'] == 0 else f'¥{_a["fare"]:,}'
        _eot_arows += (f'<div class="apr"><div class="apm"><b>{_eot_es(_t["from"])} → {_eot_es(_t["to"])}</b><small>{_eot_es(_t["mode"])}</small>'
                       + (f'<small>{_eot_es(_t["note"])}</small>' if _a.get('note') and _t.get('note') else '') + '</div>'
                       f'<div class="apv" data-l="Fare">{_fa}</div>'
                       f'<div class="apv" data-l="Time">{_eot_min(_a)}</div></div>')

    _eot_faq = [
        ('When is the Otaru Snow Light Path 2027?',
         (f'The {_eot_e.get("no", 29)}th event runs from {_eot_d(_eot_from, False, True)} to {_eot_d(_eot_to, False, True)}, as announced by the Otaru Tourism '
          'Association. ' if _eot_from else 'The 2027 dates haven\'t been announced yet. ')
         + 'In recent years it has been in early to mid February: ' + '; '.join(f'{h["year"]}: {_eot_d(h["from"], False)} to {_eot_d(h["to"], False)}'
                                                         for h in _eot_hist) + '.'),
        ('What time are the lights on?',
         (f'In 2027: {_eot_hr(_eot_e["hours"])}.' if _eot_e.get('hours') else
          'The organizers say the 2027 hours will be announced once details are decided. Past years: '
          + '; '.join(f'{h["year"]}: {_eot_hr(h["hours"])}' for h in _eot_hist if h.get('hours')) + '.')
         + (f' The Mt. Tengu venue has had shorter hours (lit until {_eot_tg_end} in {_eot_tg_yr}).' if _eot_tg_end and _eot_tg_yr else '')),
        ('Can I combine it with the Sapporo Snow Festival?',
         (f'Yes. The Sapporo Snow Festival 2027 runs {_eot_d(_eot_sf["from"])} to {_eot_d(_eot_sf["to"])}, so both events are on from '
          f'{_eot_d(_eot_over[0])} to {_eot_d(_eot_over[1])} ({_eot_over[2]} days). Sapporo to Otaru is {_eot_min(_eot_jr)} on the JR Rapid Airport.'
          if _eot_over and _eot_jr else 'The dates don\'t overlap.')),
        ('How do I volunteer, and does it cost anything?',
         f'{_eot_vnew}In {_eot_vy} you signed up through an online form on the official site (in Japanese and English) and checked in at '
         'the volunteer desk on the day. The recruitment notice mentioned no fee and no help with travel or accommodation'
         + (f'; anyone working {_eot_mealh} hours or more in a day got a ¥{_eot_meal} meal voucher' if _eot_mealh and _eot_meal else '')
         + ', and the organizers lend the tools.'),
        ('Can overseas visitors volunteer?',
         'Yes. The organizers\' Japanese introduction says many overseas volunteers take part, from Korea, Taiwan and elsewhere, and '
         'their English page mentions volunteers from Korea and China; the sign-up form comes in Japanese and English. No age or '
         'language requirement is stated.'),
        ('How do I get from Sapporo to Otaru?',
         ' '.join(x for x in (
             (f'JR Rapid Airport from Sapporo to Otaru: ¥{_eot_jr["fare"]:,}, {_eot_min(_eot_jr)}.' if _eot_jr else ''),
             (f'Highway bus Kosoku Otaru from Sapporo Station to Otaru Station: ¥{_eot_bus["fare"]:,}, {_eot_min(_eot_bus)}, no booking '
              'needed, transit IC cards accepted.' if _eot_bus else ''),
             (f'From New Chitose Airport, a JR through train is ¥{_eot_cts["fare"]:,}, {_eot_min(_eot_cts)}.' if _eot_cts else ''),
         ) if x)),
        ('Can I bring a tripod or a drone?',
         'Neither the organizing committee nor the Otaru Tourism Association states rules on tripods or drones. Otaru City bans '
         'individuals from flying drones in its urban parks, but the organizers don\'t say whether the venues count as urban parks. '
         'The Canal venue gets crowded and a tripod easily blocks the path; follow the staff\'s instructions on site.'),
    ]
    _eot_faq = [(q, a) for q, a in _eot_faq if a]
    _eot_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _eot_faq]}, ensure_ascii=False)
    _eot_ev = json.dumps({'@context': 'https://schema.org', '@type': 'Event',
                          'name': f'Otaru Snow Light Path 2027 (the {_eot_e.get("no", 29)}th)',
                          'startDate': _eot_e['from'], 'endDate': _eot_e['to'],
                          'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
                          'eventStatus': 'https://schema.org/EventScheduled',
                          'location': {'@type': 'Place', 'name': 'Otaru Canal, former JNR Temiya Line and other venues',
                                       'address': {'@type': 'PostalAddress', 'addressLocality': 'Otaru', 'addressRegion': 'Hokkaido',
                                                   'addressCountry': 'JP'}},
                          'isAccessibleForFree': True}, ensure_ascii=False) if _eot_from else ''

    _eot_conf = ''
    for _c in _eot_D.get('conflicts') or []:
        _t = _eot_tr(_eot_E.get('conflicts'), _c['what'], '官方寫法不一致')
        if _t:
            _eot_conf += f'<li><b>{_eot_es(_t["what"])}</b>: {_eot_es(_t["text"])}</li>'
    _eot_unv = ''.join(f'<li>{_eot_es(t)}</li>' for t in (_eot_tr(_eot_E.get('unverified'), u, '還沒確認')
                                                          for u in _eot_D.get('unverified') or []) if t)
    _eot_rules = ''.join(f'<li>{_eot_es(t)}</li>' for t in (_eot_tr(_eot_E.get('rules'), r['text'], '注意事項')
                                                            for r in _eot_D.get('rules') or []) if t)
    _eot_sfn = _eot_tr({'x': _eot_E.get('snowfes')}, 'x', '札幌雪祭說明') if _eot_sf.get('note') else ''

    def _eot_link(zh, label):
        u = EN_PAGES.get(zh)
        return f'<a href="{U(u)}">{_eot_es(label)}</a>' if u else ''

    _eot_sflink = _eot_link('/sapporo/snow-festival/', 'Sapporo Snow Festival 2027')
    _eot_more = [x for x in (_eot_link('/japan-winter-illumination/', 'winter illuminations still lit after New Year'),
                             _eot_link('/japan-snow-day-trip/', 'snow day trips without skiing')) if x]

    _eot_body = (
        '<h1>Otaru Snow Light Path 2027: dates, lighting hours, venues, volunteering and getting there from Sapporo</h1>'
        f'<p class="by">Updated {_eot_chk} · from the organizing committee, the Otaru Tourism Association, Otaru City and the transport operators\' official sites</p>'
        + ('<p class="warn">The 2027 Otaru Snow Light Path is over; below is the information for this year\'s event, to be updated once the next dates are announced.</p>' if _eot_past else '')
        + '<p class="ap">Every February, Otaru Canal and the old Temiya Line railway are lined with snow lanterns, and floating candles '
          'drift on the canal, each one lit by volunteers and local people. The dates overlap with the Sapporo Snow Festival, so '
          'many visitors do both on the same trip.</p>'
        '<div class="pick"><b>The short answer</b><ul>' + ''.join(f'<li>{p}</li>' for p in _eot_picks) + '</ul></div>'
        '<nav class="atoc"><b>On this page</b><ol><li><a href="#date">Dates and past years</a></li><li><a href="#venue">Venues</a></li>'
        '<li><a href="#access">From Sapporo and New Chitose Airport</a></li><li><a href="#vol">Volunteering</a></li>'
        '<li><a href="#rule">Good to know</a></li><li><a href="#faq">FAQ</a></li></ol></nav>'
        '<h2 id="date">Dates and past years</h2>'
        + (f'<p class="ap"><b>2027, the {_eot_e.get("no", 29)}th event: {_eot_d(_eot_from)} to {_eot_d(_eot_to)}</b>; lighting hours '
           + (_eot_es(_eot_hr(_eot_e['hours'])) if _eot_e.get('hours') else 'not announced yet') + '. '
           'Until the organizing committee\'s site and Otaru City\'s page are updated, the dates follow the Otaru Tourism Association\'s '
           'winter events calendar.</p>' if _eot_from else '')
        + '<div class="aprs">' + ''.join(
            f'<div class="apr ohr"><div class="apm"><b>{h["no"]}th event ({h["year"]})</b></div>'
            f'<div class="apv" data-l="Dates">{_eot_d(h["from"])} to {_eot_d(h["to"])}</div>'
            f'<div class="apv" data-l="Lit">{_eot_es(_eot_hr(h.get("hours")) or "Not stated")}</div></div>' for h in reversed(_eot_hist)) + '</div>'
        '<h2 id="venue">Venues</h2>'
        '<p class="ap">Besides the main venues, neighbourhood associations, shopping streets and schools around the city decorate their '
        'own community venues, each with its own dates.</p>'
        '<div class="memos">' + ''.join(_eot_venue(v) for v in _eot_D['venues']) + '</div>'
        '<h2 id="access">From Sapporo and New Chitose Airport</h2>'
        f'<div class="aprs">{_eot_arows}</div>'
        + (f'<h2>Combining it with the Sapporo Snow Festival</h2><p class="ap">{_eot_es(_eot_sfn)}</p>'
           + (f'<p class="ap">For the sites and hours in Sapporo, see {_eot_sflink}.</p>' if _eot_sflink else '')
           if _eot_over and _eot_sfn else '')
        + '<h2 id="vol">Volunteering</h2>'
        f'<p class="ap">This is the {_eot_vy} recruitment information'
        + ('; it will be updated when the 2027 notice is published.' if _eot_vy < 2027 else '.') + '</p>'
        '<div class="memo"><dl>' + ''.join(f'<dt>{k}</dt><dd>{_eot_es(x)}</dd>' for k, x in _eot_vrows) + '</dl>'
        f'<p class="lk"><a href="{_eot_es(_eot_vol["src"])}" target="_blank" rel="nofollow noopener">Organizing committee: volunteer recruitment</a></p></div>'
        + f'<h2 id="rule">Good to know</h2><ul>{_eot_rules}</ul>'
        + (('<p class="ap">More winter trips: ' + ' and '.join(_eot_more) + '.</p>') if _eot_more else '')
        + '<div id="faq"></div>' + faq_visible(_eot_faq, 'FAQ')
        + (f'<details class="more"><summary>Where the official sources disagree</summary><ul>{_eot_conf}</ul></details>' if _eot_conf else '')
        + (f'<details class="more"><summary>Not yet confirmed</summary><ul>{_eot_unv}</ul></details>' if _eot_unv else '')
        + f'<p class="disc">The organizers\' and operators\' official notices are what count for dates, times and fares, and this summary may '
          f'miss something. Checked on {_eot_chk_txt}; if anything changes later, this page may not catch up straight away. This page is '
          'an independent summary and has no connection with the organizers or any of these companies.</p>'
    )
    _eot_css = ('<style>.aprs{margin:.3em 0 1.2em;border-top:1px solid var(--line)}'
                '.apr{display:grid;grid-template-columns:minmax(0,1fr) 7em 7em;gap:2px 12px;padding:9px 0;border-bottom:1px solid var(--line);align-items:start}'
                '.apr.ohr{grid-template-columns:minmax(0,1fr) 13em 8em}'
                '.apr small{display:block;color:var(--dim);font-size:.78rem;font-weight:400;line-height:1.45}'
                '@media(max-width:600px){.apr,.apr.ohr{grid-template-columns:repeat(2,minmax(0,1fr))}.apm{grid-column:1/-1}'
                '.apv::before{content:attr(data-l);display:block;color:var(--dim);font-size:.74rem}}'
                '.wnn{font-size:.86rem;color:var(--dim);margin:.4em 0 0}</style>')
    _eot_desc = ((f'Otaru Snow Light Path 2027 (the {_eot_e.get("no", 29)}th) runs {_eot_d(_eot_from, False)} to {_eot_d(_eot_to, False)}. '
                  if _eot_from else 'Otaru Snow Light Path 2027: ')
                 + 'Lighting hours, the Canal and Temiya Line venues, how to volunteer and what it costs, getting there from Sapporo '
                   'and New Chitose Airport, and combining it with the Sapporo Snow Festival.')
    _eot_page = (en_head('Otaru Snow Light Path 2027: Dates, Hours, Venues, Volunteering and How to Get There from Sapporo',
                         _eot_desc, _eot_zu,
                         '<script type="application/ld+json">' + _eot_ld + '</script>'
                         + ('<script type="application/ld+json">' + _ev_more(_eot_ev, EN_PAGES[_eot_zu], _eot_desc) + '</script>' if _eot_ev else ''))
                 + en_topnav(_eot_zu) + _eot_css + '<article class="art">' + _eot_body + '</article>' + en_foot())
    _eot_left = sorted(set(_eot_cjk.findall(re.sub(r'<script.*?</script>|<head>.*?</head>', '', _eot_body, flags=re.S))))
    if _eot_left:
        _en_todo.append(f'小樽雪燈之路：{EN_PAGES[_eot_zu]} 還有中日文字元 {"".join(_eot_left)[:20]}')
    write(EN_PAGES[_eot_zu].lstrip('/') + 'index.html', _eot_page)
    pages.append((EN_PAGES[_eot_zu], 0.6))
