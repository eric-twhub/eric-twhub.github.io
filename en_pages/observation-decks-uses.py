# page: /japan-free-observation-decks/ | Free observation decks in Japan: Tokyo, Osaka and more | Observation decks and towers
# page: /japan-night-observation-decks/ | Night views in Japan: observation decks open after 9 pm | Observation decks and towers
#
# 跨區用途頁（日本免費觀景台、晚上開到 21 點以後的觀景台）的英文版。
# 檔名排在 observation-decks-regions.py 後面（字母順），所以可以直接用那個引擎的 _eod_* 函式與 en_pages/decks/*.json 的英文：
# 每一處的英文名稱、最近車站、條件都沿用各地區英文檔，不另外翻；地區英文檔沒有那一處就不放，並列進待更新。
# 東京那幾處的「條件」在東京英文頁（tokyo-observation-decks.py 的 _ETD），那個檔排在後面還沒執行，所以直接讀原始碼取字串。
# 哪些算免費、哪些開到 21:00 以後，跟中文頁同一套算法（_ob_cell、_ob_late），每天重算。
# 雜湊：gen.py 裡這兩頁的中文程式段落（中文改了印「英文版待更新」，英文照舊出）。
if 'OBS' in globals() and OBS and '_eod_table' in globals() and '_EOD_DECK' in globals() and '_ob_late' in globals():
    _EODU_OF = {'/japan-free-observation-decks/': '8e8220eb', '/japan-night-observation-decks/': 'eda2dcd5'}
    _EODU_SRC = {
        '/japan-free-observation-decks/': ('# ---- 用途頁：不用門票', '# ---- 用途頁：晚上開到 21:00 以後'),
        '/japan-night-observation-decks/': ('# ---- 用途頁：晚上開到 21:00 以後', "官網', show_region=True)"),
    }
    # 地區：表格裡的短名、h2 與常見問題用的長名
    _EODU_RG = {
        '東京': ('Tokyo', 'Tokyo'), '首都圈': ('Greater Tokyo', 'Greater Tokyo (Kanagawa, Chiba, Saitama)'),
        '北關東': ('North Kanto', 'North Kanto (Gunma, Tochigi, Ibaraki)'), '東北': ('Tohoku', 'Tohoku'), '仙台': ('Sendai', 'Sendai and Yamagata'),
        '新潟': ('Niigata', 'Niigata'), '富士五湖・甲信': ('Fuji Five Lakes and Koshin', 'Fuji Five Lakes, Kofu and Nagano'),
        '靜岡': ('Shizuoka', 'Shizuoka'), '名古屋': ('Nagoya', 'Nagoya and around'), '金澤': ('Kanazawa', 'Kanazawa, Toyama and Takayama'),
        '關西': ('Kansai', 'Kansai (Osaka, Kyoto, Kobe, Nara)'), '山陰': ("San'in", "San'in (Tottori, Shimane)"), '廣島': ('Hiroshima', 'Hiroshima'),
        '山口': ('Yamaguchi', 'Yamaguchi'), '四國・岡山': ('Shikoku and Okayama', 'Shikoku and Okayama'), '九州': ('Kyushu', 'Kyushu'),
        '沖繩': ('Okinawa', 'Okinawa'), '石垣・宮古': ('Ishigaki and Miyako', 'Ishigaki and Miyako'), '北海道': ('Hokkaido', 'Hokkaido'),
    }
    _EODU_REL = [
        ('/tokyo/observation-decks/', '🌃 Tokyo observation decks', 'Skytree, Tokyo Tower, SHIBUYA SKY'),
        ('/kanto/observation-decks/', '🗼 Greater Tokyo observation decks', 'Yokohama, Enoshima, Chiba, Choshi'),
        ('/kansai/observation-decks/', '🌆 Kansai observation decks', 'Osaka, Kyoto, Kobe, Nara'),
        ('/osaka/observation-decks/', '🏙️ Osaka observation decks', 'Umeda Sky Building, HARUKAS 300, Tsutenkaku'),
        ('/nagoya/observation-decks/', '🏯 Nagoya observation decks', 'MIRAI TOWER, Midland Square, Inuyama Castle'),
        ('/kyushu/observation-decks/', '🗼 Kyushu observation decks', 'Fukuoka Tower, Mt. Inasa, Kumamoto Castle'),
        ('/hokkaido/observation-decks/', '❄️ Hokkaido observation decks', 'Sapporo TV Tower, Mt. Moiwa, Mt. Hakodate'),
    ]
    _eodu_e = html.escape

    def _eodu_tokyo_cond():
        """東京英文頁 _ETD 裡每一處的 cond（那個模組還沒執行，讀原始碼）"""
        out = {}
        try:
            import ast
            for n in ast.walk(ast.parse(open('en_pages/tokyo-observation-decks.py', encoding='utf-8').read())):
                if isinstance(n, ast.Assign) and any(getattr(g, 'id', '') == '_ETD' for g in n.targets) and isinstance(n.value, ast.Dict):
                    for k, v in zip(n.value.keys, n.value.values):
                        if isinstance(k, ast.Constant) and isinstance(v, ast.Call):
                            for kw in v.keywords:
                                if kw.arg == 'cond' and isinstance(kw.value, ast.Constant):
                                    out[k.value] = kw.value.value
        except Exception:
            pass
        return out
    _EODU_TKC = _eodu_tokyo_cond()

    def _eodu_x(r, url, need_cond=False):
        x = _EOD_DECK.get((r['region'], r['key']), (None, None))[0]
        if not (x and x.get('name') and x.get('short') and x.get('near')):
            _eod_todo(f'{url}：{r["region"]}「{r["key"]}」在 en_pages/decks/ 沒有英文（或少了 name／short／near），英文頁先不放')
            return None
        if need_cond and r.get('cond') and not x.get('cond') and not (r['region'] == '東京' and _EODU_TKC.get(r['key'])):
            _eod_todo(f'{url}：{r["region"]}「{r["key"]}」沒有英文 cond，那一項先不寫條件')
        return x

    def _eodu_cond(r, x):
        return x.get('cond') or (_EODU_TKC.get(r['key']) if r['region'] == '東京' else '') or ''

    def _eodu_city(r):
        F = _EOD_DECK[(r['region'], r['key'])][1]
        return _eod_place(r['city'], F) or _EODU_RG.get(r['region'], ('',))[0]

    def _eodu_cl(m):
        return 'open 24 hours' if m > 24 * 60 else f'until {m // 60}:{m % 60:02d}'

    def _eodu_href(r):
        en = EN_PAGES.get(r['page'])
        return (U(en) + '#' + r['key']) if en else ''

    def _eodu_nm(r, x):
        h = _eodu_href(r)
        return f'<a href="{_eodu_e(h)}"><b>{_eodu_e(x["short"])}</b></a>' if h else f'<b>{_eodu_e(x["short"])}</b>'

    def _eodu_write(url, X, recs, regions, title, desc, h1, hero, intro, picks, body, faq, by):
        F = {'_file': 'en_pages/observation-decks-uses.py', 'region': '', 'places': {}, 'table_notes': {}}
        suns = [_OB_REGION_SUN[g] for g in regions if g in _OB_REGION_SUN]
        jma = [_OB_JMA[c] for c in suns if c in _OB_JMA]
        P = {'show_region': True, 'region_names': {g: v[0] for g, v in _EODU_RG.items()}}
        cx = dict(url=url, P=P, F=F, recs=recs, x=X, suns=suns, jma=jma, secs=set(), sec=set(), paid=[], free=[], cafe=[])
        tbl, js, note0 = _eod_table(cx)
        h = _eod_src_hash(url, {'zh_src': _EODU_SRC[url]})
        if h is None:
            _eod_todo(f'{url} 在 gen.py 找不到中文段落，雜湊算不出來')
        elif h != _EODU_OF[url]:
            _eod_todo(f'{url} 的中文文字改過（新雜湊 {h}），對照英文後改 en_pages/observation-decks-uses.py 的 _EODU_OF')
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                         'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
                        ensure_ascii=False)
        rel = [(u, t, s) for u, t, s in _EODU_REL if EN_PAGES.get(u)]
        other = '/japan-night-observation-decks/' if 'free' in url else '/japan-free-observation-decks/'
        if EN_PAGES.get(other):
            rel.insert(0, (other, '🌃 Observation decks open after 9 pm' if 'night' in other else '🆓 Free observation decks in Japan',
                           'For night views' if 'night' in other else 'Where the official site says it\'s free'))
        write('en' + url + 'index.html',
          en_head(title, desc, url, '<script type="application/ld+json">' + ld + '</script>' + _EOD_CSS)
          + en_topnav(url)
          + '<article class="art">'
          + f'<h1>{_eodu_e(h1)}</h1>'
          + f'<p class="by">{_eodu_e(by)}</p>' + hero
          + ''.join(f'<p class="ap">{t}</p>' for t in intro)
          + f'<p class="sticky" id="tdnote">{_eodu_e(note0)}</p>'
          + '<h2 id="all">All of them at a glance (pick a date)</h2>' + tbl
          + '<h2 id="pick">How I\'d choose</h2><ul class="pick">' + ''.join(f'<li>{p}</li>' for p in picks if p) + '</ul>'
          + body
          + '<div id="faq"></div>' + faq_visible(faq, 'FAQ')
          + (('<h2>Related guides</h2><div class="cities">'
              + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{_eodu_e(t)}</b><s>{_eodu_e(s)}</s></a>' for u, t, s in rel) + '</div>') if rel else '')
          + '<p class="disc">Hours and prices can change; check each official site before you go. This page may have gaps and may not keep up '
            'with later changes. It is a summary of public information, and this site has no business relationship with the places listed.</p>'
          + '</article>' + js + en_foot())
        pages.append(('/en' + url, 0.6))

    _eodu_regions = [g for g in ('東京', '首都圈', '北關東', '東北', '仙台', '新潟', '富士五湖・甲信', '靜岡', '名古屋', '金澤', '關西', '山陰', '廣島',
                                 '山口', '四國・岡山', '九州', '沖繩', '石垣・宮古', '北海道') if any(r['region'] == g for r in OBS)]
    _eodu_free_all = [r for r in OBS if _ob_cell(r, _ob_today)[1].startswith('免費')]
    _eodu_unk_all = [r for r in OBS if r['free'] and r not in _eodu_free_all and _ob_cell(r, _ob_today)[1] == '官網沒寫'
                     and not _ob_h(r).startswith('官網沒寫')]
    _eodu_and = _eod_and

    # ---- 日本免費觀景台 ----
    def _eodu_free_page():
        url = '/japan-free-observation-decks/'
        X = {}
        for r in _eodu_free_all + _eodu_unk_all:
            x = _eodu_x(r, url, need_cond=True)
            if x:
                X[id(r)] = x
        fr = [r for r in _eodu_free_all if id(r) in X]
        uk = [r for r in _eodu_unk_all if id(r) in X]
        if not fr:
            _eod_todo(f'{url}：沒有任何一處有英文，英文頁跳過')
            return
        regs = [g for g in _eodu_regions if any(r['region'] == g for r in fr)]
        nby = {g: sum(1 for r in fr if r['region'] == g) for g in regs}
        S = lambda r: X[id(r)]['short']

        def card(r):
            x = X[id(r)]
            cd = _eodu_cond(r, x)
            return (f'<li>{_eodu_nm(r, x)} ({_eodu_e(_eodu_city(r))}). Today: {_eodu_e(_eod_cell(r, _ob_today)[0])}. '
                    f'{_eodu_e(x["near"].rstrip("."))}.' + (f' {_eodu_e(cd.rstrip("."))}.' if cd else '') + '</li>')
        tk = [S(r) for r in fr if r['region'] == '東京']
        osa_c = next((c for c in _OBS_CITY if c['slug'] == 'osaka'), None)
        osa = [S(r) for r in fr if osa_c and any(r is z for z in osa_c['recs'])]
        n_tk = len(tk)
        intro = [
            f'Across {len(_eodu_regions)} regions of Japan, from Tokyo to Hokkaido and Okinawa, these are the observation decks whose official site '
            f'(or a city or tourism website) says they are free: {len(fr)} in all ('
            + ', '.join(f'{_EODU_RG[g][0]} {n}' for g, n in nby.items() if n) + f'). Another {len(uk)} (prefectural offices, city halls, '
            'station buildings, shopping-mall rooftops, bridge walkways and so on) give opening hours or say you can walk in, but don\'t say whether '
            'they charge; the table marks those "Not stated".',
            (f'In Tokyo the free ones are {_eodu_e(_eodu_and(tk))}.' if tk else '')
            + (f' In Osaka: {_eodu_e(_eodu_and(osa))}.' if osa else ''),
            'Click a name for its hours, access and notes in that region\'s guide.',
        ]
        late = sorted([r for r in fr if (_ob_late(r) or 0) >= 21 * 60], key=lambda r: -(_ob_late(r) or 0))
        keys = {r['key']: r for r in fr}
        picks = []
        if late:
            picks.append('<b>Free and open late</b>: ' + _eodu_e(', '.join(f'{S(r)} ({_eodu_cl(_ob_late(r))})' for r in late))
                         + ' (the usual closing time on most days in the next 90 days).')
        if 'nerima' in keys and 'funabori' in keys:
            picks.append(f'<b>Mount Fuji from Tokyo</b>: {_eodu_e(S(keys["nerima"]))} and {_eodu_e(S(keys["funabori"]))} are both free, '
                         'according to their official sites.')
        if 'yokamon' in keys and 'acros' in keys:
            picks.append(f'<b>Weekends</b>: in Fukuoka, the {_eodu_e(S(keys["yokamon"]))} is open on weekdays only; the rooftop deck at the very top '
                         f'of {_eodu_e(S(keys["acros"]))} is the other way round and opens only on weekends and holidays.')
        if 'inasa' in keys:
            picks.append(f'<b>Up by ropeway</b>: the {_eodu_e(S(keys["inasa"]))} observatory in Nagasaki is free, but the Nagasaki Ropeway up costs '
                         'extra (¥1,900 return).')
        body = ''.join(f'<h2>{_eodu_e(_EODU_RG[g][1])}</h2><ul class="obl">' + ''.join(card(r) for r in fr if r['region'] == g) + '</ul>'
                       for g in regs)
        if uk:
            body += ('<h2 id="unstated">Opening hours given, but the official site doesn\'t say whether it\'s free</h2><ul class="obl">'
                     + ''.join(card(r) for r in uk) + '</ul>')
        faq = []
        for g in regs:
            a = 'The official sites (or city and tourism websites) say these are free: ' + _eodu_and(S(r) for r in fr if r['region'] == g) + '.'
            u2 = [S(r) for r in uk if r['region'] == g]
            if u2:
                a += ' These give opening hours but don\'t say whether they charge: ' + _eodu_and(u2) + '.'
            faq.append((f'Are there free observation decks in {_EODU_RG[g][1]}?', a))
        faq.append(('Why do some say "Not stated"?',
                    'The observation floors of prefectural offices, city halls, stations and shopping malls often give only their opening hours, '
                    'without saying whether they charge or are free. This page doesn\'t decide for them; it says what the official site says.'))
        cities = [c for c, ok in (('Tokyo', tk), ('Osaka', osa), ('Fukuoka', any(r['city'] == '福岡' for r in fr))) if ok]
        _eodu_write(
            url, X, fr + uk, _eodu_regions,
            f'Free Observation Decks in Japan: {len(fr)} Free Views in {", ".join(cities)} and More (Hours by Date)',
            f'{len(fr)} observation decks in Japan whose official sites say they are free, including '
            + _eodu_and([S(r) for r in fr][:6]) + f', plus {len(uk)} that give opening hours but don\'t say whether they charge. '
            'Pick a date to see that day\'s hours.',
            f'Free observation decks in Japan: {len(fr)} free views in ' + (', '.join(cities[:2]) if cities else 'Japan') + ' and beyond',
            _eod_ill('sp/tokyo-observation-decks/hero', 'ill hero'),
            [t for t in intro if t], picks, body, faq,
            f'Updated {_eod_ymd(_ob_today.isoformat())} · from each observation deck\'s official site and prefectural and city government websites')

    # ---- 晚上開到 21:00 以後 ----
    def _eodu_night_page():
        url = '/japan-night-observation-decks/'
        ng = [r for r in OBS if not r.get('cafe') and (_ob_late(r) or 0) >= 21 * 60]
        ng.sort(key=lambda r: (_eodu_regions.index(r['region']) if r['region'] in _eodu_regions else 99, -_ob_late(r)))
        X = {}
        for r in ng:
            x = _eodu_x(r, url)
            if x:
                X[id(r)] = x
        ng = [r for r in ng if id(r) in X]
        if not ng:
            _eod_todo(f'{url}：沒有任何一處有英文，英文頁跳過')
            return
        S = lambda r: X[id(r)]['short']
        regs = [g for g in _eodu_regions if any(r['region'] == g for r in ng)]
        top = sorted(ng, key=lambda r: -_ob_late(r))
        frn = [r for r in ng if r in _eodu_free_all]
        tkf = [S(r) for r in frn if r['region'] == '東京']
        suns = []
        for g in _eodu_regions:
            c = _OB_REGION_SUN.get(g)
            if c and c in _OB_SUN and '_sky_sunset' in globals() and _eod_place(c):
                m = int(round(_sky_sunset(_ob_today, *_OB_SUN[c])))
                suns.append(f'{_eod_place(c)} about {m // 60}:{m % 60:02d}')
        intro = [
            'For night views, the worst thing is to arrive and find the deck has closed or last entry has passed. From the observation decks in '
            f'{len(_eodu_regions)} regions of Japan, this page picks the {len(ng)} that stay open past 9 pm on most days in the next 90 days; '
            'the note above the table gives that day\'s sunset time for each region.',
            'The table shows closing time. Last entry is usually around 30 minutes earlier; click a name to see the last entry time each official '
            'site gives, in that region\'s guide.',
        ]
        picks = ['<b>Open latest</b>: ' + _eodu_e(', '.join(f'{S(r)} ({_eodu_cl(_ob_late(r))})' for r in top[:6])) + '.']
        if frn:
            picks.append('<b>Free</b>: ' + _eodu_e(_eodu_and(S(r) for r in frn)) + ' (the official sites say they are free).')
        if tkf:
            picks.append('<b>Free in Tokyo at night</b>: ' + _eodu_e(_eodu_and(tkf)) + '.')
        if suns:
            picks.append('<b>Check the sunset first</b>: today the sun sets in ' + _eodu_e(_eodu_and(suns))
                         + '. Pick a date above and the note gives that day\'s sunset.')

        def li(r):
            x = X[id(r)]
            h, p = _eod_cell(r, _ob_today)
            return (f'<li>{_eodu_nm(r, x)} ({_eodu_e(_eodu_city(r))}): usually {_eodu_e(_eodu_cl(_ob_late(r)))}. '
                    f'Today: {_eodu_e(h)}. Adult: {_eodu_e(p)}. {_eodu_e(x["near"].rstrip("."))}.</li>')
        body = ''.join(f'<h2>{_eodu_e(_EODU_RG[g][1])}</h2><ul class="obl">' + ''.join(li(r) for r in ng if r['region'] == g) + '</ul>'
                       for g in regs)
        faq = [('Which observation deck in Japan stays open latest?',
                ', '.join(f'{S(r)} ({_eodu_cl(_ob_late(r))})' for r in top[:5])
                + ' (times on most days in the next 90 days; last entry is earlier at each).')]
        if frn:
            faq.append(('Are there free places for night views?',
                        'These stay open past 9 pm and their official sites say they are free: ' + _eodu_and(S(r) for r in frn) + '.'))
        faq.append(('What time is last entry?',
                    'It differs, but it is usually around 30 minutes before closing. Click a name in the table to go to that region\'s guide, '
                    'which gives the last entry time from each official site.'))
        _eodu_write(
            url, X, ng, _eodu_regions,
            f'Best Night Views in Japan: {len(ng)} Observation Decks Open After 9 pm in Tokyo, Osaka and More (Pick a Date)',
            f'For night views: {len(ng)} observation decks in Japan open past 9 pm, including '
            + _eodu_and([S(r) for r in ng if r['key'] in ('tower', 'shibuya', 'umeda', 'porttower', 'fukuokatower', 'inasa')] or [S(r) for r in ng][:6])
            + '. These are the ones open past 9 pm on most days in the next 90 days, with each region\'s sunset time. '
              'Pick a date to see how late each one is open that day.',
            f'Night views in Japan: {len(ng)} observation decks open after 9 pm',
            _eod_ill('sp/kansai-observation-decks/hero', 'ill hero'),
            intro, picks, body, faq,
            f'Updated {_eod_ymd(_ob_today.isoformat())} · from each observation deck\'s official site')

    for _eodu_fn in (_eodu_free_page, _eodu_night_page):
        try:
            _eodu_fn()
        except Exception:
            import traceback
            _eod_todo(f'{_eodu_fn.__name__} 建置失敗，這次跳過（中文頁的英文連結會是 404）')
            print('   ⚠ 觀景台英文（用途頁）建置失敗：\n' + traceback.format_exc(limit=4))
