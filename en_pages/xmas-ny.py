# page: /tokyo/christmas/ | Tokyo at Christmas: illuminations, markets and Christmas Eve | Winter and seasonal events
# page: /tokyo/new-year/ | Tokyo New Year: countdowns, bell ringing, hatsumode and first sunrise | Winter and seasonal events
# page: /yokohama/christmas/ | Yokohama at Christmas: illuminations and markets | Winter and seasonal events
# page: /yokohama/new-year/ | Yokohama New Year: harbor fireworks, shrines and temples | Winter and seasonal events
# page: /osaka/christmas/ | Osaka at Christmas: Midosuji, Nakanoshima and Umeda lights | Winter and seasonal events
# page: /osaka/new-year/ | Osaka New Year: countdowns, bell ringing and hatsumode | Winter and seasonal events
# page: /kyoto/christmas/ | Kyoto at Christmas: illuminations and light-ups | Winter and seasonal events
# page: /kyoto/new-year/ | Kyoto New Year: bell ringing, Yasaka Shrine and Fushimi Inari | Winter and seasonal events
# page: /kobe/christmas/ | Kobe at Christmas: Harborland and the waterfront lights | Winter and seasonal events
# page: /kobe/new-year/ | Kobe New Year: Ikuta Shrine, bell ringing and first sunrise | Winter and seasonal events
# page: /nagoya/christmas/ | Nagoya at Christmas: illuminations and Christmas markets | Winter and seasonal events
# page: /nagoya/new-year/ | Nagoya New Year: Atsuta Jingu, bell ringing and all-night trains | Winter and seasonal events
# page: /hokkaido/christmas/ | Hokkaido at Christmas: Sapporo White Illumination and markets | Winter and seasonal events
# page: /hokkaido/new-year/ | Hokkaido New Year: Hokkaido Jingu and first sunrise | Winter and seasonal events
# page: /fukuoka/christmas/ | Fukuoka at Christmas: Hakata Station, Tenjin and Nakasu lights | Winter and seasonal events
# page: /fukuoka/new-year/ | Fukuoka New Year: Dazaifu Tenmangu and bell ringing | Winter and seasonal events
# page: /okinawa/christmas/ | Okinawa at Christmas: illuminations and Christmas events | Winter and seasonal events
# page: /okinawa/new-year/ | Okinawa New Year: countdowns, bell ringing and hatsumode | Winter and seasonal events
# page: /japan-disney-christmas/ | Tokyo Disney Resort at Christmas: parades and fireworks | Winter and seasonal events
# page: /japan-disney-new-year/ | Tokyo Disney Resort at New Year: hours, fireworks and events | Winter and seasonal events
# page: /japan-usj-christmas/ | Universal Studios Japan at Christmas: night shows and events | Winter and seasonal events
# page: /japan-usj-new-year/ | Universal Studios Japan at New Year: countdown party and fireworks | Winter and seasonal events
# 各地聖誕節／跨年新年頁的英文版（中文引擎：gen.py 的 _xny_page，資料 xmas-ny.json）。
# 英文翻譯在 en_pages/data/xmas-ny-<地區>-en.json：
#   pages.<xmas|ny>：標題、前言、我會這樣排、FAQ、查不到的、延伸閱讀；_of＝翻譯當時中文那一頁（不含 path）的雜湊。
#   items：以中文 name 為鍵；_of＝翻譯當時中文那一項文字欄位（_EXNY_TXT）的雜湊。
# 日期、今天有沒有、哪天開始、已結束、12/24・12/31 有哪些，都用中文那份資料與 _xny_state／_xny_next 當場算，英文檔只放文字。
# 中文改了：那一項英文先不放、印「英文版待更新」；頁層級文字改了照樣出頁（免得中文頁的切換鈕變死連結）但印待更新。
# 翻譯檔缺整區、或那頁沒有任何一項有英文，就不出那頁並印待更新。
# 對照與骨架工具：python3 en_pages/xmas_ny_check.py <地區>（同一套雜湊定義；中文改過後跑，會列出要改的頁與項目）。
if 'XNY' in globals() and XNY.get('regions'):
    _EXNY_TXT = ('name', 'short', 'where', 'hours', 'fee', 'booking', 'note', 'nh')
    _EXNY_CATS = {'illum': ('🎄', 'Illuminations'), 'market': ('🎁', 'Christmas markets'), 'xmas': ('🎅', 'Christmas events'),
                  'countdown': ('🎆', 'New Year countdowns'), 'joya': ('🔔', "New Year's Eve bell ringing (joya no kane)"),
                  'hatsumode': ('⛩️', 'First shrine and temple visit (hatsumode)'),
                  'sunrise': ('🌅', 'First sunrise of the year (hatsuhinode)'), 'newyear': ('🎍', 'New Year events'),
                  'ticket': ('🎫', 'Tickets and park entry'), 'transport': ('🚃', "Trains on New Year's Eve")}
    _EXNY_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _exny_h(o):
        return hashlib.sha1(json.dumps(o, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]

    def _exny_md(s, wd=True):
        d = datetime.date.fromisoformat(s)
        return (f'{_EXNY_WD[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}'

    def _exny_span(x, wd=True):
        f, t = x.get('from'), x.get('to') or x.get('from')
        if not f:
            return ''
        if f == t:
            return _exny_md(f, wd)
        return f'{_exny_md(f, wd)} to {_exny_md(t, wd)}'

    def _exny_badge(x, E):
        g = _xny_state(x)[0]
        if g == 5:
            return f'<span class="xbadge">{html.escape(E.get("nh") or "Not held this year")}</span>'
        if g == 3:
            return '<span class="xbadge">Not announced yet</span>'
        if g == 2:
            return '<span class="xbadge">Same date every year</span>' if x.get('status') == 'annual' else ''
        if g == 0:
            return '<span class="xbadge on">On today</span>'
        if g == 1:
            if _xny_iso < x['from']:
                return f'<span class="xbadge">From {_exny_md(x["from"], False)}</span>'
            return f'<span class="xbadge">Next: {_exny_md(_xny_next(x), False)}</span>'
        return '<span class="xbadge">Over</span>'

    def _exny_item(x, E):
        g = _xny_state(x)[0]
        _m = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(x.get('map') or x.get('name_ja') or x['name'])
        ja = f'<span class="fdja" lang="ja">{html.escape(x["name_ja"])}</span>' if x.get('name_ja') else ''
        when = _exny_span(x)
        if x.get('status') == 'last_year' and when:
            when = f'Last year: {when}'
        elif x.get('status') == 'annual' and when:
            when = 'Every year, ' + _exny_span(x, False)
        t = []
        if when or E.get('hours'):
            t.append(f'<b>{html.escape(when)}</b>' + (f'　{html.escape(E["hours"])}' if E.get('hours') else ''))
        for k, lab in (('fee', 'Cost'), ('booking', 'Booking and tickets')):
            if E.get(k):
                t.append(f'{lab}: {html.escape(E[k])}')
        if E.get('note'):
            t.append(html.escape(E['note']))
        lk = (f'<a href="{html.escape(x["src"])}" target="_blank" rel="nofollow noopener">Official page</a>' if x.get('src') else '')
        if x.get('cat') != 'transport' and not x.get('nomap'):
            lk += f'　<a href="{html.escape(_m)}" target="_blank" rel="nofollow noopener">Map</a>'
        _cls = ' class="dim"' if g >= 4 else ''
        return (f'<li{_cls}><div class="xh"><span class="xn">{html.escape(E["name"])}</span>{_exny_badge(x, E)}</div>'
                + ja + (f'<div class="xw">{html.escape(E["where"])}</div>' if E.get('where') else '')
                + ''.join(f'<div class="xt">{s}</div>' for s in t)
                + (f'<div class="xw">{lk}</div>' if lk else '') + '</li>')

    def _exny_en(key):
        fn = f'en_pages/data/xmas-ny-{key}-en.json'
        return json.load(open(fn, encoding='utf-8')) if os.path.exists(fn) else None

    _EXNY = {k: _exny_en(k) for k in XNY['regions']}

    def _exny_url(zu):
        # 同系列英文頁：翻譯檔在、而且那頁至少有一項英文，才算有
        for k, R in XNY['regions'].items():
            for kind, P in R.get('pages', {}).items():
                if '/' + P['path'] == zu:
                    E = _EXNY.get(k)
                    return EN_PAGES.get(zu) if E and (E.get('pages', {}).get(kind) or {}).get('title') and any(
                        x['cat'] in _XNY_PAGECATS[kind] and x['name'] in E.get('items', {}) for x in R.get('items', [])) else None
        return EN_PAGES.get(zu)

    def _exny_page(key, R, kind):
        P = R['pages'][kind]
        zu = '/' + P['path']
        if zu not in EN_PAGES:
            _en_todo.append(f'聖誕跨年：{zu} 沒在 en_pages/xmas-ny.py 檔頭登記')
            return
        E = _EXNY.get(key)
        EP = (E or {}).get('pages', {}).get(kind)
        if not EP or not all(EP.get(k) for k in ('title', 'desc', 'h1')):
            _en_todo.append(f'聖誕跨年：{zu} 還沒有英文翻譯（en_pages/data/xmas-ny-{key}-en.json）')
            return
        _ph = _exny_h({k: v for k, v in P.items() if k != 'path'})
        if EP.get('_of') != _ph:
            _en_todo.append(f'聖誕跨年：{zu} 的標題／前言／FAQ 等中文改過（新雜湊 {_ph}），對照改 xmas-ny-{key}-en.json 的 pages.{kind}')
        EI = E.get('items', {})
        items = []
        for x in R['items']:
            if x['cat'] not in _XNY_PAGECATS[kind]:
                continue
            ex = EI.get(x['name'])
            if not ex or not all(ex.get(k) for k in _EXNY_TXT if x.get(k)):
                _en_todo.append(f'聖誕跨年：{zu}「{x["name"]}」沒有英文')
                continue
            _ih = _exny_h({k: x[k] for k in _EXNY_TXT if k in x})
            if ex.get('_of') != _ih:
                _en_todo.append(f'聖誕跨年：{zu}「{x["name"]}」中文改過（新雜湊 {_ih}）')
                continue
            items.append((x, ex))
        if not items:
            _en_todo.append(f'聖誕跨年：{zu} 沒有任何一項有英文，英文頁不出')
            return
        nm = lambda x, ex: ex.get('short') or ex['name']
        cats = [c for c in _XNY_CATS if any(x['cat'] == c[0] for x, _ in items)]
        live = [(x, ex) for x, ex in items if _xny_state(x)[0] == 0 and x['cat'] != 'transport']
        soon = sorted([(x, ex) for x, ex in items if _xny_state(x)[0] == 1 and x['cat'] != 'transport'], key=lambda p: _xny_next(p[0]))
        _end = max([x.get('to') or x.get('from') or '' for x, _ in items if x.get('status', '2026') == '2026'] or [''])
        _place = E.get('name') or key
        if live:
            today_s = f'On today ({_exny_md(_xny_iso)}): ' + ', '.join(nm(*p) for p in live) + '.'
        elif _end and _xny_iso > _end:
            today_s = f'This year\'s {"Christmas" if kind == "xmas" else "New Year"} events in {_place} are all over. See you next year.'
        else:
            today_s = f'Nothing has started yet today ({_exny_md(_xny_iso)}).'
        if soon:
            _s = _xny_next(soon[0][0])
            today_s += f' Next up, from {_exny_md(_s, False)}: ' + ', '.join(nm(*p) for p in soon if _xny_next(p[0]) == _s) + '.'

        _yr = int(R.get('year', 2026))
        if kind == 'xmas':
            _after = sorted([(x, ex) for x, ex in items if x.get('status', '2026') == '2026' and (x.get('to') or '') > f'{_yr}-12-26'],
                            key=lambda p: p[0]['to'], reverse=True)
            _dtitle = 'Still on after Christmas'
            keytab = ('<div class="tw qk" style="max-width:560px"><table><thead><tr><th>Still on after Christmas</th><th>Until</th></tr></thead><tbody>'
                      + ''.join(f'<tr><td>{html.escape(nm(x, ex))}</td><td>{_exny_md(x["to"], False)}</td></tr>' for x, ex in _after)
                      + '</tbody></table></div>') if _after else ''
            _keynote = 'Everything else ends on Dec 25 or earlier. Only events whose dates for this year are officially announced are listed.'
        else:
            keyd = [(f'{_yr}-12-31', "Dec 31, New Year's Eve"), (f'{_yr + 1}-01-01', "Jan 1, New Year's Day"),
                    (f'{_yr + 1}-01-02', 'Jan 2'), (f'{_yr + 1}-01-03', 'Jan 3')]
            _dtitle = "What's on from New Year's Eve to Jan 3"
            rows = ''
            for d, lab in keyd:
                on = [nm(x, ex) for x, ex in items
                      if x.get('status', '2026') in ('2026', 'annual') and x.get('from') and x['cat'] != 'transport'
                      and x['from'] <= d <= (x.get('to') or x['from']) and d not in x.get('off', [])]
                if on:
                    rows += f'<tr><td>{lab}</td><td>{html.escape(", ".join(dict.fromkeys(on)))}</td></tr>'
            keytab = ('<div class="tw qk qw"><table><thead><tr><th>Day</th><th>Open or happening</th></tr></thead><tbody>'
                      + rows + '</tbody></table></div>') if rows else ''
            _keynote = ('Only events with officially announced dates for this year, or held on the same date every year according to the official site, are counted. '
                        'Events with only last year\'s details are left out.')

        secs = ''
        for c, ic, lab in cats:
            xs = sorted([p for p in items if p[0]['cat'] == c],
                        key=lambda p: (_xny_state(p[0])[0] >= 3, bool(p[0].get('far')), _xny_state(p[0])[0], p[0].get('from') or '9'))
            intro = (EP.get('cat_intro') or {}).get(c, '') if P.get('cat_intro', {}).get(c) else ''
            secs += (f'<h2 id="{c}">{_EXNY_CATS[c][0]} {_EXNY_CATS[c][1]}</h2>'
                     + (f'<p class="ap">{intro}</p>' if intro else '')
                     + '<ul class="xl">' + ''.join(_exny_item(x, ex) for x, ex in xs) + '</ul>')

        faq = [tuple(f) for f in EP.get('faq', [])]
        ld = ('<script type="application/ld+json">' + json.dumps(
            {'@context': 'https://schema.org', '@type': 'FAQPage',
             'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
            ensure_ascii=False) + '</script>') if faq else ''
        toc = ('<nav class="atoc"><b>On this page</b><ol>'
               + (f'<li><a href="#days">{_dtitle}</a></li>' if keytab else '')
               + ('<li><a href="#pick">How to plan it</a></li>' if EP.get('picks') else '')
               + ''.join(f'<li><a href="#{c}">{_EXNY_CATS[c][1]}</a></li>' for c, ic, lab in cats)
               + ('<li><a href="#faq">FAQ</a></li>' if faq else '') + '</ol></nav>')
        # 延伸閱讀：同地區另一頁＋中文 related 裡有英文版的
        rel = []
        _sk = 'ny' if kind == 'xmas' else 'xmas'
        _sP = R['pages'].get(_sk)
        if _sP:
            _su = _exny_url('/' + _sP['path'])
            _sE = (E.get('pages') or {}).get(_sk) or {}
            if _su and _sE.get('navt'):
                rel.append((_su, _sE['navt'], 'Countdowns, bell ringing, hatsumode, first sunrise' if kind == 'xmas'
                            else 'Illuminations, markets and Christmas events'))
        for r in P.get('related', []):
            _ru = _exny_url(r[0]) if (r[0].endswith(('/christmas/', '/new-year/')) or r[0].startswith(('/japan-disney-', '/japan-usj-'))) else EN_PAGES.get(r[0])
            _rt = (EP.get('related') or {}).get(r[0])
            if _ru and _rt:
                rel.append((_ru, _rt[0], _rt[1]))
        related = ''.join(f'<a class="ct" href="{U(u)}"><b>{html.escape(t)}</b><s>{html.escape(s)}</s></a>' for u, t, s in rel)
        _chk = R.get('checked') or XNY['checked']
        page = (en_head(EP['title'], EP['desc'], zu, ld)
          + en_topnav(zu)
          + lang_toggle(zu, 'en')
          + '<article class="art">'
          + f'<h1>{html.escape(EP["h1"])}</h1>'
          + f'<p class="by">Updated {_chk} · from organizers\', venues\' and railway companies\' official sites</p>'
          + ''.join(f'<p class="ap">{p}</p>' for p in EP.get('intro', []))
          + f'<p class="sticky">{html.escape(today_s)}</p>'
          + toc
          + ((f'<h2 id="days">{_dtitle}</h2>' + keytab + f'<p class="disc">{_keynote}</p>') if keytab else '')
          + (('<h2 id="pick">How to plan it</h2><ul class="pick">'
              + ''.join(f'<li>{p}</li>' for p in EP['picks']) + '</ul>') if EP.get('picks') else '')
          + secs
          + ('<div id="faq"></div>' + faq_visible(faq, 'FAQ') if faq else '')
          + (('<details class="more"><summary>What we couldn\'t confirm</summary><ul>'
              + ''.join(f'<li>{html.escape(u)}</li>' for u in EP['unverified']) + '</ul></details>') if EP.get('unverified') else '')
          + (('<h2>See also</h2><div class="cities">' + related + '</div>') if related else '')
          + f'<p class="disc">Dates and times follow each official page; weather or crowds can bring last-minute changes or cancellations, '
            f'and this summary may miss something. Checked on {_chk}; if organizers change anything later, this page may not catch up straight away.</p>'
          + '</article>' + en_foot(False))
        _left = re.findall(r'[一-鿿]+', re.sub(r'<(script|style)[^>]*>.*?</\1>|<span[^>]*lang="ja"[^>]*>.*?</span>|<a[^>]*lang="zh-Hant"[^>]*>.*?</a>|<div class="langtg".*?</div>', '', page, flags=re.S))
        _left = [w for w in _left if w not in ('中文',)]
        if _left:
            _en_todo.append(f'聖誕跨年：{EN_PAGES[zu]} 還有中文字元 {"".join(_left)[:30]}')
        write(EN_PAGES[zu].lstrip('/') + 'index.html', page)
        pages.append((EN_PAGES[zu], 0.6))

    for _exk, _exr in XNY['regions'].items():
        for _exkind in ('xmas', 'ny'):
            if _exr.get('items') and _exkind in _exr.get('pages', {}):
                _exny_page(_exk, _exr, _exkind)
