# page: /japan-winter-fireworks/ | Winter fireworks in Japan: December to March, plus New Year's Eve countdowns | Winter and seasonal events
# 日本冬天花火頁的英文版（中文：gen.py「日本冬天的花火」區段，資料 winter-fireworks.json）。
# 英文在 en_pages/data/winter-fireworks-en.json：items 以 id 為鍵，_h 是翻譯當時中文那一項 _EWF_TXT 欄位的雜湊，
# 對不上的那一項英文頁先不放（免得英文留著舊日期），印「英文版待更新」；改完英文把 _h 換成印出的新值。
# groups、tools（以網址對應）、unverified（以中文字串對應）沒英文的也先不放並印待更新。
# 日期、下一場、接下來兩週都從中文資料當場算（同一個 TODAY），英文檔只放文字。
# 中文頁 gen.py 寫死的段落（前言、注意事項、FAQ、跨年那段的說明）這裡照翻，改了中文那段要記得一起改。
# 住宿按鈕連 Trip.com 英文站（日圓），追蹤 trip_sub1=en_winterfw_<id>_hotel；頁尾分潤說明改成 Trip.com。
# 全域變數一律 _ewf_ 開頭，json 重新從檔案讀。
if os.path.exists('winter-fireworks.json') and os.path.exists('en_pages/data/winter-fireworks-en.json'):
    _ewf_D = json.load(open('winter-fireworks.json', encoding='utf-8'))
    _ewf_E = json.load(open('en_pages/data/winter-fireworks-en.json', encoding='utf-8'))
    _EWF_TXT = ('zh', 'where', 'pattern', 'time', 'scale', 'fee', 'access', 'note', 'last', 'stayzh',
                'days', 'tbd', 'until', 'always', 'g')

    def _ewf_ih(x):
        return hashlib.sha1(json.dumps({k: x.get(k) for k in _EWF_TXT}, ensure_ascii=False, sort_keys=True)
                            .encode('utf-8')).hexdigest()[:8]

    _EWF_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _ewf_d(s):
        d = datetime.date.fromisoformat(s)
        return f'{_EWF_WD[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _ewf_up(x):
        return [d for d in x['days'] if d >= TODAY]

    def _ewf_live(x):
        return bool(_ewf_up(x)) if not x.get('tbd') else x['until'] >= TODAY

    _ewf_aff = {k: v for k, v in urllib.parse.parse_qsl(urllib.parse.urlsplit(P['hotel']['template']).query)
                if k in ('Allianceid', 'SID', 'trip_sub3')}

    def _ewf_stay(x, E):
        st = x.get('stay')
        if not st or not E.get('stay'):
            return ''
        typ, _id, la, lo, nm = st
        sv = {'LM': f'13|{_id}*13*{la}|{lo}|{nm}|{_id}|1*1', 'T': f'10|{_id}*10*{la}|{lo}|{nm}|{_id}|hcz|1*1'}[typ]
        q = {'countryId': 78, 'searchType': typ, 'optionId': _id, 'searchWord': nm, 'destName': nm,
             'searchValue': sv, 'listFilters': '17~5*17*5'}
        up = _ewf_up(x)
        if up:
            q.update({'checkin': up[0], 'checkout': (datetime.date.fromisoformat(up[0]) + datetime.timedelta(1)).isoformat()})
        q.update({'crn': 1, 'adult': 2, 'curr': 'JPY', 'locale': 'en-US'})
        q.update(_ewf_aff)
        q['trip_sub1'] = f'en_winterfw_{x["id"]}_hotel'
        u = 'https://www.trip.com/hotels/list?' + urllib.parse.urlencode(q)
        lab = f'Hotels near {E["stay"]}' + (f' (check in {_ewf_d(up[0])})' if up else '')
        return (f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener sponsored">{html.escape(lab)}</a>'
                '<span class="tg">Ad</span>')

    def _ewf_li(x, E):
        up = _ewf_up(x)
        if x.get('tbd'):
            badge = '<span class="xbadge">This year\'s dates not announced</span>'
            when = f'<b>Last year:</b> {html.escape(E["last"])}. {html.escape(E["pattern"])}.'
        else:
            soon = (datetime.date.fromisoformat(up[0]) - datetime.date.fromisoformat(TODAY)).days <= 7
            badge = (f'<span class="xbadge{" on" if soon else ""}">'
                     + ('Today' if up[0] == TODAY else f'Next: {_ewf_d(up[0])}') + '</span>')
            if len(up) <= 6:
                when = '<b>Dates:</b> ' + '; '.join(_ewf_d(d) for d in up)
            else:
                when = (f'<b>Dates:</b> {html.escape(E["pattern"])} ({len(up)} more days: '
                        + '; '.join(_ewf_d(d) for d in up[:4]) + ' …)')
        bits = [when]
        for k, lab in (('time', 'Time'), ('scale', 'Size'), ('fee', 'Cost'), ('access', 'Getting there')):
            if E.get(k):
                bits.append(f'<b>{lab}:</b> ' + html.escape(E[k]))
        note = f'<div class="xt">{html.escape(E["note"])}</div>' if E.get('note') else ''
        stay = _ewf_stay(x, E)
        return (f'<li><div class="xh"><span class="xn">{html.escape(E["name"])}</span>{badge}</div>'
                f'<div class="xw">{html.escape(E["where"])}<span class="fdja" lang="ja">{html.escape(x["ja"])}</span></div>'
                f'<div class="xt">{"<br>".join(bits)}</div>{note}'
                f'<p class="xo"><a href="{html.escape(x["src"])}" target="_blank" rel="nofollow noopener" hreflang="ja">Official page (Japanese)</a>'
                + (f'　{stay}' if stay else '') + '</p></li>')

    # 中文改過、英文還沒跟上的項目先不放
    _ewf_items = []
    for _ewf_x in _ewf_D['items']:
        if not _ewf_live(_ewf_x):
            continue
        _ewf_e = _ewf_E['items'].get(_ewf_x['id'])
        if not _ewf_e:
            _en_todo.append(f'冬天花火：{_ewf_x["id"]}（{_ewf_x["zh"]}）沒有英文，加進 en_pages/data/winter-fireworks-en.json')
            continue
        if _ewf_e.get('_h') != _ewf_ih(_ewf_x):
            _en_todo.append(f'冬天花火：{_ewf_x["id"]} 中文改過（新 _h {_ewf_ih(_ewf_x)}），對照更新英文後改 _h')
            continue
        _ewf_items.append((_ewf_x, _ewf_e))

    _ewf_sorted = lambda L: sorted(L, key=lambda t: (bool(t[0].get('always')), bool(t[0].get('tbd')), (_ewf_up(t[0]) or ['9999'])[0]))
    _ewf_secs = ''
    for _ewf_g, _ in _ewf_D['groups']:
        _ewf_L = _ewf_sorted([t for t in _ewf_items if t[0]['g'] == _ewf_g])
        if not _ewf_L:
            continue
        _ewf_gn = _ewf_E['groups'].get(_ewf_g)
        if not _ewf_gn:
            _en_todo.append(f'冬天花火：分區 {_ewf_g} 沒有英文名')
            continue
        _ewf_lede = {'countdown': 'Fireworks at midnight on Dec 31. The theme park ones need a countdown ticket, '
                                  'and Odaiba in Tokyo is by advance lottery.'}.get(_ewf_g, '')
        _ewf_secs += (f'<h2 id="{_ewf_g}">{html.escape(_ewf_gn)}</h2>'
                      + (f'<p class="lede">{_ewf_lede}</p>' if _ewf_lede else '')
                      + '<ul class="xl">' + ''.join(_ewf_li(x, e) for x, e in _ewf_L) + '</ul>')

    _ewf_t0 = datetime.date.fromisoformat(TODAY)
    _ewf_soon = sorted(((d, x, e) for x, e in _ewf_items if not x.get('tbd') for d in _ewf_up(x)[:1]
                        if (datetime.date.fromisoformat(d) - _ewf_t0).days <= 14), key=lambda t: t[0])
    _ewf_soon = [t for t in _ewf_soon if t[1]['id'] != 'disney']
    _ewf_soon_txt = '; '.join(f'{_ewf_d(d)}: {e["name"]}' for d, x, e in _ewf_soon[:8])
    if len(_ewf_soon) > 8:
        _ewf_soon_txt += f'; and {len(_ewf_soon) - 8} more below'
    _ewf_n_ok = sum(1 for x, _ in _ewf_items if not x.get('tbd'))
    _ewf_n_tbd = sum(1 for x, _ in _ewf_items if x.get('tbd'))

    _ewf_tools = ''
    for _ewf_t in _ewf_D['tools']:
        _ewf_te = _ewf_E['tools'].get(_ewf_t['url'])
        if not _ewf_te:
            _en_todo.append(f'冬天花火：工具 {_ewf_t["name"]} 沒有英文')
            continue
        _ewf_tools += (f'<li><div class="xh"><span class="xn">{html.escape(_ewf_te["name"])}</span></div>'
                       f'<div class="xt">{html.escape(_ewf_te["what"])}</div><div class="xt">{html.escape(_ewf_te["how"])}</div>'
                       f'<p class="xo"><a href="{html.escape(_ewf_t["url"])}" target="_blank" rel="nofollow noopener">Open the site</a></p></li>')

    _ewf_unv = []
    for _ewf_u in _ewf_D['unverified']:
        if _ewf_u in _ewf_E['unverified']:
            _ewf_unv.append(_ewf_E['unverified'][_ewf_u])
        else:
            _en_todo.append(f'冬天花火：查不到清單「{_ewf_u}」沒有英文')

    _ewf_faq = [
     ('Are there fireworks in Japan in winter?',
      'Yes. Hakodate, Lake Toya and Niseko in Hokkaido, Lake Towada in Tohoku, the Yuzawa ski resorts in Niigata, '
      'Unazuki Onsen in Toyama and Gero Onsen in Gifu, as well as Odaiba in Tokyo, Yokohama harbor, Atami and Beppu, '
      'all have fireworks between December and March. Winter displays usually last only 5 to 20 minutes, much shorter than summer fireworks festivals.'),
     ("Where can I see New Year's Eve countdown fireworks in Japan?",
      'Universal Studios Japan, Huis Ten Bosch, Yokosuka, Shibayama in Chiba (next to Narita Airport), Greenland in Kumamoto, '
      'Joetsu Kokusai Ski Resort in Niigata, Nozawa Onsen Ski Resort in Nagano, and Furano and Niseko Village in Hokkaido '
      "all set off fireworks at midnight on Dec 31. The theme parks need a ticket; TOKYO NEW YEAR'S EVE in Odaiba is by advance lottery. "
      "Tokyo Disney Resort hasn't announced a separate countdown display."),
     ('Do winter fireworks cost anything?',
      'Most of the ones at hot spring towns and harbors are free. You pay for the ISOGAI Hanabi Theater at Nagoya Port (all seats are paid), '
      'Echigo-Tsumari Snow Fireworks (¥8,000 general), the paid viewing area at Wakakusa Yamayaki in Nara, '
      'and theme park fireworks (park ticket required).'),
     ('When are the Hakodate winter fireworks?',
      'In January 2027, every Friday and Saturday at Yunokawa Onsen; in February, every Friday and Saturday at the harbor '
      '(around the Kanemori Red Brick Warehouses). Both start at 6 pm and last about 10 minutes.'),
     ('How do I know where to stand to see the fireworks?',
      'Hanaview (hana-view.com), a free Japanese site, lets you pick a spot on a map and see how high the fireworks will appear '
      'from there and whether buildings are in the way. On the night, its AR mode marks where the fireworks will burst when you point '
      'your phone at the sky. It is in Japanese only and covers 99 fireworks displays across Japan.'),
    ]
    _ewf_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ewf_faq]},
        ensure_ascii=False)
    _ewf_see = ''.join(
        f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
        for z, t, s in (('/sapporo/snow-festival/', '⛄ Sapporo Snow Festival', 'Hokkaido in February'),
                        ('/japan-ski-lift-ticket/', '⛷️ Early-bird ski lift tickets', 'Ski by day, fireworks at night'),
                        ('/japan-winter-illumination/', '✨ Winter illuminations', 'Still lit after New Year'),
                        ('/japan-new-year-hours/', '🎍 New Year opening hours', 'Stores, trains and ATMs over the holidays'),
                        ('/japan-park-ticket/', '🎢 Disney and USJ tickets', 'Which days are cheaper'))
        if z in EN_PAGES)
    _ewf_foot_a = ('Prices on this page are in Japanese yen, as listed by each official source. Boxes marked Ad link to KKday; '
                   "if you book through them, this site may earn a commission at no extra cost to you.")
    _ewf_foot_b = ('Prices on this page are in Japanese yen, as listed by each official source. Links marked Ad go to Trip.com; '
                   "if you book through them, this site may earn a commission at no extra cost to you.")
    _ewf_foot = en_foot(True)
    if _ewf_foot_a not in _ewf_foot:
        _en_todo.append('冬天花火：en_foot 的分潤說明文字改了，頁尾要跟著改')

    write('en/japan-winter-fireworks/index.html',
      en_head("Winter Fireworks in Japan: Where to See Them from December to March (Hakodate, Yuzawa, Atami, New Year's Eve)",
              'Winter fireworks in Japan: Hakodate every Friday and Saturday in January and February, Lake Towada, the Yuzawa ski resorts, '
              "Unazuki Onsen on Saturdays, Odaiba, Yokohama, Atami and Beppu, plus New Year's Eve countdowns at USJ and Huis Ten Bosch. "
              'Every date checked against the official page; past dates drop off automatically.',
              '/japan-winter-fireworks/', '<script type="application/ld+json">' + _ewf_ld + '</script>')
      + en_topnav('/japan-winter-fireworks/')
      + '<h1>Winter fireworks in Japan: where to see them from December to March</h1>'
      + '<p class="lede">Everyone knows Japan\'s summer fireworks festivals, but there are winter ones too: at hot spring towns, '
        "ski resorts and harbors, plus the New Year's Eve countdowns. The cold, clear air makes them look sharper. "
        'The catch: most last only 5 to 20 minutes, so if you are late you miss them. '
        'Each one is checked against its official page, and past dates drop off automatically.</p>'
      + f'<div class="today"><div class="tday">Checked on {_ewf_D["checked"]}</div>'
        f'<div class="tans">{_ewf_n_ok} with dates announced, {_ewf_n_tbd} not announced yet this year</div>'
      + (f'<div class="tsub">Next two weeks: {html.escape(_ewf_soon_txt)}</div>' if _ewf_soon_txt else '')
      + '</div>'
      + _ewf_secs
      + '<p class="disc">Ad / affiliate links: "Hotels near …" goes to a Trip.com hotel search sorted by straight-line distance from the venue '
        'or station, with the night of the next fireworks as the check-in date. If you book through it, this site may earn a commission '
        'at no extra cost to you.</p>'
      + ('<h2 id="tools">Two Japanese websites for fireworks</h2><ul class="xl">' + _ewf_tools + '</ul>' if _ewf_tools else '')
      + '<h2 id="tips">Watching fireworks in winter</h2><div class="tldr"><ul>'
        '<li><b>They are short</b>: most winter displays last 5 to 20 minutes, and Yokohama and Unazuki only 5. Get there early.</li>'
        '<li><b>They can be postponed or called off</b>: last year the Asahikawa Winter Festival fireworks were pushed back by a snowstorm. '
        'Check the official site or social media before you set out.</li>'
        '<li><b>Snowy venues are cold and slippery</b>: the Sounkyo official site asks visitors to wear non-slip shoes and warm clothes, '
        'and venues in Hokkaido and Tohoku are often below freezing at night.</li>'
        '<li><b>At hot spring towns, stay nearby</b>: at Yunokawa, Lake Toya, Unazuki and Gero you can walk to the fireworks, '
        'then go back to the inn for a soak.</li>'
        '<li><b>Theme parks and ski resorts charge separately</b>: Disney, Moomin Valley Park, Laguna Ten Bosch and Huis Ten Bosch need park tickets, '
        'and releasing a sky lantern at Tsunan costs extra.</li>'
        '</ul></div>'
      + ('<h2>Not confirmed yet</h2><div class="tldr"><ul>' + ''.join(f'<li>{html.escape(u)}</li>' for u in _ewf_unv)
         + '</ul></div>' if _ewf_unv else '')
      + (f'<h2>See also</h2><div class="cities">{_ewf_see}</div>' if _ewf_see else '')
      + faq_visible(_ewf_faq, 'FAQ')
      + f'<p class="disc">Dates, times and prices are as announced by each organizer; this page was checked on {_ewf_D["checked"]}. '
        'Events in snow country often change with the weather, so check the official page again before you go.</p>'
      + _ewf_foot.replace(_ewf_foot_a, _ewf_foot_b))
    pages.append(('/en/japan-winter-fireworks/', 0.6))
