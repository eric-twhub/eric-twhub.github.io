# page: /japan-fuji-q/ | Fuji-Q Highland: daily ticket prices, closed days and how to buy | Tickets and attractions
# 富士急樂園英文版。資料同 fujiq.json；逐日票價、營業時間與停駛沿用中文段算好的 _fq_days／_fq_hours／_fq_T 等，天天自動更新。
# _EFQ_OF 是翻譯當時 fujiq.json（不含逐日資料 days／hours／tiers／published_until、checked、Klook、說明欄）的雜湊：
# 中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 英文頁不放台幣、Klook、機票；KKday 只放中文段本來就有的 20133（英文商品頁）。
if 'FQ' in globals() and '_fq_days' in globals():
    _EFQ_OF = '0198d642'
    _efq_src = {k: v for k, v in FQ.items()
                if k not in ('checked', 'days', 'hours', 'tiers', 'published_until', 'src_pdf', 'klook')
                and not k.startswith('_')}
    _efq_h = hashlib.sha1(json.dumps(_efq_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _efq_h != _EFQ_OF:
        _en_todo.append(f'富士急樂園：fujiq.json 改過（新雜湊 {_efq_h}），對照英文更新後改 _EFQ_OF')

    _efq_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _efq_md(d, y=False):
        return f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')

    def _efq_mds(ds):
        # 連續的日子併成一段：Dec 1–3, Dec 8
        out, i = [], 0
        while i < len(ds):
            j = i
            while j + 1 < len(ds) and (ds[j + 1] - ds[j]).days == 1:
                j += 1
            out.append(_efq_md(ds[i]) if i == j else
                       (f'{_efq_md(ds[i])}–{ds[j].day}' if ds[i].month == ds[j].month else f'{_efq_md(ds[i])} to {_efq_md(ds[j])}'))
            i = j + 1
        return ', '.join(out)

    def _efq_close(c):
        h, m = c.split(':')
        return f'{int(h) - 24}:{m} (next day)' if int(h) >= 24 else c

    _EFQ_RIDE = {'FUJIYAMA': 'FUJIYAMA', 'ZOKKON': 'ZOKKON', '高飛車': 'Takabisha', 'ええじゃないか': 'Eejanaika',
                 '進撃の巨人 THE RIDE': 'Attack on Titan THE RIDE', '戦慄迷宮': 'Senritsu Labyrinth'}

    def _efq_ride(n):
        if n not in _EFQ_RIDE:
            _en_todo.append(f'富士急樂園：停駛設施「{n}」沒有英文名')
            return n
        return _EFQ_RIDE[n]

    def _efq_stops(v):
        if not v or not v[2]:
            return '–'
        return ', '.join(_efq_ride(n) + (f' (until {t}:00)' if t else '') for n, t in v[2])

    _efq_mlines = []
    for (_yy, _mm), _rows in _fq_months.items():
        _by = {}
        for d, v in _rows:
            if v:
                _by.setdefault(_fq_T[v][0], []).append(d)
        if not _by:
            continue
        _common = max(_by, key=lambda p: len(_by[p]))
        _parts = [f'¥{p:,} (' + ('other days' if p == _common and len(_by) > 1 else
                                 'every day' if len(_by) == 1 else _efq_mds(_by[p])) + ')' for p in sorted(_by)]
        _cl = [d for d, v in _rows if v is None]
        _efq_mlines.append(f'<li><b>{_EN_MONTH[_mm - 1]} {_yy}</b>: ' + '; '.join(_parts)
                           + (f'. <b>Closed {_efq_mds(_cl)}</b>' if _cl else '') + '</li>')

    _efq_14 = ''.join(
        f'<tr><td class="nm"><b>{_efq_wd[d.weekday()]}, {_efq_md(d)}</b></td>'
        + (f'<td class="nm">¥{_fq_T[FQ["days"][d.isoformat()]][0]:,}</td>' if FQ['days'].get(d.isoformat()) else
           ('<td class="nm">Closed</td>' if d.isoformat() in FQ['days'] else '<td class="nm">Not announced</td>'))
        + (f'<td class="nm">{v[0]}–{_efq_close(v[1])}</td><td class="nm">{html.escape(_efq_stops(v))}</td>' if v else
           '<td class="nm">–</td><td class="nm">–</td>')
        + '</tr>'
        for d, v in sorted(_fq_hours.items())[:14])

    _EFQ_AGE = ['Adult (18–64)', 'Junior high and high school', 'Elementary school', 'Infant (age 1 to preschool) and 65+']
    _efq_hdr = '<tr><th>Adult price</th>' + ''.join(f'<th>{a}</th>' for a in _EFQ_AGE) + '</tr>'
    _efq_tier_rows = ''.join(
        f'<tr><td class="nm"><b>¥{ps[0]:,} days</b></td>' + ''.join(f'<td class="nm">¥{p:,}</td>' for p in ps) + '</tr>'
        for k, ps in sorted(_fq_T.items(), key=lambda kv: kv[1][0]))

    if _fq_p30:
        _efq_range = (f'adults ¥{_fq_p30[0]:,} to ¥{_fq_p30[-1]:,} over the next 30 days' if len(_fq_p30) > 1
                      else f'adults ¥{_fq_p30[0]:,} every day for the next 30 days')
    else:
        _efq_range = ''
    _efq_cheap = (f'the cheapest day among those announced up to {_efq_md(_fq_until)} is ¥{_fq_allp[0]:,} ({_efq_mds(_fq_cheap)})'
                  if _fq_cheap and len(_fq_allp) > 1 else '')
    _efq_unpub = f"Prices after {_efq_md(_fq_until, True)} haven't been announced yet."

    # 文字欄位的英文（中文改了看 _EFQ_OF）
    _EFQ_OTHER = {
        '午後票（アフタヌーンパス）': ('Afternoon Pass', 'Entry from 13:00; adults ¥4,100 to ¥6,000 depending on the date'),
        '湯瑪士樂園票': ('Thomas Land ticket', 'Only the 12 rides in Thomas Land; adults ¥3,000 to ¥3,500'),
        '夜間票（サンセット★ナイトパス）': ('Sunset Night Pass',
                                     'Valid from 16:00 on days the park is open until 19:00 or later. Sold only at the park, for the same day; '
                                     'adults ¥3,700 or ¥4,000'),
    }
    _efq_free = "Entry to the park itself is free. If you only want a ride or two, you can buy single-ride tickets (¥2,000 a ride on the big roller coasters)"
    _efq_where = 'The official ticket site, CLUB Fuji-Q (CLUBフジQ, in Japanese). You register first; it is a free sign-up to the official newsletter'
    _efq_cancel = "No refunds, and you can't change the number of people or the age categories"
    _efq_change = ('One-day passes can be moved to another date within 60 days of purchase, under "My Tickets", '
                   'up to 23:00 on the original date; after that the ticket is void')
    _efq_soldout = "One-day passes, Afternoon Passes and Thomas Land tickets don't sell out, so you can even buy them on your way to the park"
    _efq_entry = ('There are two ways in: upload a face photo in advance and use the face-recognition gates (blue curtain), '
                  'or scan your QR code at a ticket machine at the entrance and have your face photographed at the gate (red curtain). '
                  'Infant tickets always go through the QR ticket machines')
    _efq_counter = 'There are ticket machines and a ticket window at the entrance, so you can also buy on the day'
    _efq_resale = 'The official site warns that tickets resold on auction or second-hand sites will be cancelled if found'
    _efq_early = "The official site's priority-entry one-day pass is not on sale from December 2026 to Feb 5, 2027"
    _efq_sen = ('The one-day pass does not include the Senritsu Labyrinth (戦慄迷宮, the haunted house). '
                'With a one-day pass, you buy a separate timed ticket: ¥4,000 per group of up to 4. '
                'Without a one-day pass it is ¥8,000 per group of up to 4, sold only at the ticket machines on site. '
                'Timed tickets go on sale at 18:00 three days before and are sold until 60 minutes before the slot; '
                "numbers are limited each day, and they can't be changed or refunded. "
                'Elementary school children must be with someone of junior high school age or older.')
    _efq_sen_len = 'The walk-through takes about 50 minutes and covers about 900 m.'
    _EFQ_LONG = {
        'レッドタワー 暫停營運（未定）': 'Red Tower: closed, with no reopening date yet',
        'テンテコマイ 停到 2027 年 7 月下旬（預定）': 'Tentekomai: closed until late July 2027 (planned)',
        '摩天輪（観覧車）2026/11/9～2027/1/31 整修停駛': 'Ferris wheel: closed for renovation from Nov 9, 2026 to Jan 31, 2027',
    }
    _efq_long = []
    for _x in FQ['long_stop']:
        if _x in _EFQ_LONG:
            _efq_long.append(_EFQ_LONG[_x])
        else:
            _en_todo.append(f'富士急樂園：長期停駛「{_x}」沒有英文')
    _efq_other = []
    for _n, _t in FQ['other_pass']:
        if _n in _EFQ_OTHER:
            _efq_other.append(_EFQ_OTHER[_n])
        else:
            _en_todo.append(f'富士急樂園：其他票種「{_n}」沒有英文')
    _efq_kk_valid = 'Exchange within 3 months of issue; no date to choose'
    _efq_kk_cancel = "Can't be cancelled or changed"
    _efq_kk_who = 'Visitors to Japan only; Japanese nationals and residents of Japan can\'t buy'
    _efq_kk_entry = ('KKday says you scan its QR code at the ticket machine at the entrance to get a physical ticket, '
                     'and register your face as you go in')
    _efq_bus = ('Highway bus from Busta Shinjuku (Shinjuku–Fuji Five Lakes line), about 1 hour 40 minutes. It stops at the bus stop of the '
                'Highland Resort hotel next door. Booking opens on the same date one month before; adults from ¥2,200 (¥2,000 if you pay online). '
                "Some buses don't run on days the park is closed")
    _efq_train = ('JR Chuo Line to Otsuki Station, then the Fujikyu Line to Fuji-Q Highland Station. From Shinjuku it is ¥2,508 one way by IC card '
                  '(the fare the official site gives from March 14, 2026)')
    _efq_pack = ('Fuji-Q sells "Toku-Q Pack" (得Qパック) packages: a round-trip bus from Shinjuku, Shibuya, Tokyo Station, Ikebukuro, '
                 'Haneda or other places, plus a one-day pass')

    def _efq_li(label, text):
        return f'<li><b>{label}</b>: {html.escape(text)}.</li>'

    _efq_kk = adbox_tickets(
        [{'provider': 'kkday', 'id': FQ['kkday']['id'], 'url': f'https://www.kkday.com/en/product/{FQ["kkday"]["id"]}',
          'name': 'Fuji-Q Highland one-day pass', 'area': 'Fujiyoshida, Yamanashi', 'note': ''}],
        'en_japan-fuji-q', 'Fuji-Q Highland tickets on KKday',
        "One price whatever the date, for visitors to Japan only; can't be cancelled.",
        "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    _efq_faq = [
     ('How much is a Fuji-Q Highland ticket?',
      'Entry is free; you buy a ticket to go on the rides. The one-day pass (ワンデイパス) costs a different amount each day'
      + (f': {_efq_range}' if _efq_range else '') + '. '
      + (_efq_cheap[0].upper() + _efq_cheap[1:] + '. ' if _efq_cheap else '')
      + 'Junior high and high school students, elementary school children, and infants and over-65s each have their own price.'),
     ('When is Fuji-Q Highland closed?',
      (f'On the official opening-hours calendar, the park is closed on {_efq_mds(_fq_closed)}. ' if _fq_closed else '')
      + (f"Opening hours after {_efq_md(_fq_hlast, True)} haven't been announced yet. " if _fq_hlast else '')
      + "Individual rides also close on maintenance days, listed on the official site's monthly opening-hours page."),
     ('Do I need to buy Fuji-Q tickets in advance? Do they sell out?',
      _efq_soldout + '. ' + _efq_counter + '. On busy days the ticket windows are crowded, and the official site suggests buying online first.'),
     ('Can I get a refund on tickets from the official site?',
      f'No: {_efq_cancel[0].lower() + _efq_cancel[1:]}. But {_efq_change[0].lower() + _efq_change[1:]}.'),
     ("How is the KKday ticket different from the official one?",
      f"KKday's one-day pass has no date to choose and one price: {_efq_kk_valid[0].lower() + _efq_kk_valid[1:]}. "
      f"It can't be cancelled, and it's for visitors to Japan only. Official tickets are priced by the day and can be moved to another date within 60 days. "
      "Before buying, compare KKday's price with the official price for your day."),
     ('Is the KKday ticket official?',
      "Fuji-Q's official site doesn't list any overseas ticket sellers. "
      f"{_efq_kk_entry}, which is the same QR process as the official site. {_efq_resale}."),
     ('Is the Senritsu Labyrinth (haunted house) included in the one-day pass?', _efq_sen),
     ('How do I get in? Is there face recognition?', _efq_entry + '.'),
     ('Which rides are closed?',
      ('Closed for a long period: ' + '; '.join(_efq_long) + '. ' if _efq_long else '')
      + 'The big roller coasters take turns for maintenance; see the 14-day table on this page or the official opening-hours page for which one is closed on which day.'),
     ('How do I get to Fuji-Q Highland from Tokyo?', f'{_efq_bus}. {_efq_train}.'),
    ]
    _efq_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _efq_faq]},
                         ensure_ascii=False)

    write('en/japan-fuji-q/index.html',
      en_head('Fuji-Q Highland Tickets: Daily Prices, Closed Days, the Haunted House, and Official Site vs KKday',
              'Fuji-Q Highland is free to enter, and the one-day pass costs a different amount each day. '
              'Official daily prices and closed days, which roller coaster is closed on which day, changing the date of an official ticket, '
              'the Senritsu Labyrinth, the KKday ticket, and getting there from Tokyo. Updated daily.',
              '/japan-fuji-q/', '<script type="application/ld+json">' + _efq_ld + '</script>')
      + en_topnav('/japan-fuji-q/')
      + '<h1>Fuji-Q Highland tickets: daily prices and how to buy</h1>'
      + '<p class="lede">Fuji-Q Highland is an amusement park in Fujiyoshida, Yamanashi, about 1 hour 40 minutes from Shinjuku by highway bus. '
        f'The prices, opening hours and rules below are from the official Fuji-Q site, checked on {FQ["checked"]}, and the dates update every day.</p>'
      + '<div class="tldr"><ul>'
        + (f'<li><b>Free entry; the one-day pass costs a different amount each day</b>: {_efq_range}'
           + (f'; {_efq_cheap}' if _efq_cheap else '') + '.</li>' if _efq_range else '')
        + (f'<li><b>Closed days</b>: {_efq_mds(_fq_closed)}.</li>' if _fq_closed else '')
        + "<li><b>It doesn't sell out</b>: there's no cap on one-day passes, so you can buy on the day; on busy days buying online first is quicker.</li>"
        "<li><b>Official tickets: no refunds, but you can change the date</b>, within 60 days of purchase and up to 23:00 on the original date.</li>"
        "<li><b>KKday's ticket has no date and one price, and can't be cancelled</b>: for visitors to Japan only. "
        "Compare its price with the official price for your day before deciding.</li>"
        '<li><b>The Senritsu Labyrinth is not in the one-day pass</b>: it needs a separate timed ticket, up to 4 people per group.</li>'
      + '</ul></div>'
      + '<h2>One-day pass prices: different every day</h2>'
      + '<p class="lede">The official calendar gives a price for each day. These are the price sets used on the days announced so far:</p>'
      + '<div class="tw"><table>' + _efq_hdr + _efq_tier_rows + '</table></div>'
      + ('<p class="lede">Adult prices by month:</p><ul class="lede">' + ''.join(_efq_mlines) + '</ul>' if _efq_mlines else '')
      + f'<p class="disc">{_efq_unpub} Prices include tax; the official calendar is what counts.</p>'
      + ('<details class="faq"><summary>Prices, opening hours and closed big rides for the next 14 days</summary><div>'
         '<div class="tw narrow"><table><tr><th>Date</th><th>Adult</th><th>Hours</th><th>Closed rides</th></tr>'
         + _efq_14 + '</table></div>'
         '<p class="disc">The last column only covers FUJIYAMA, ZOKKON, Takabisha, Eejanaika, Attack on Titan THE RIDE and the Senritsu Labyrinth. '
         'The official site says the closure plan may change without notice.</p>'
         '</div></details>' if _efq_14 else '')
      + '<h2>Other tickets</h2><ul class="lede">'
        + ''.join(_efq_li(n, t) for n, t in _efq_other)
        + _efq_li('No pass at all', _efq_free) + '</ul>'
      + '<h2>Official site, at the gate, or KKday</h2>'
      + '<div class="tw"><table><tr><th>Where</th><th>Date and price</th><th>Cancelling and changing</th><th>Who can buy</th></tr>'
        '<tr><td class="nm"><b>Official site (CLUB Fuji-Q)</b></td><td class="nm">Choose a date; the price changes daily</td>'
        f'<td class="nm">{html.escape(_efq_cancel)}; date can be changed within 60 days</td><td class="nm">Register first (free)</td></tr>'
        "<tr><td class=\"nm\"><b>At the park</b></td><td class=\"nm\">The day's price</td><td class=\"nm\">–</td><td class=\"nm\">Anyone</td></tr>"
        f'<tr><td class="nm"><b>KKday</b></td><td class="nm">{html.escape(_efq_kk_valid)}</td>'
        f'<td class="nm">{html.escape(_efq_kk_cancel)}</td><td class="nm">{html.escape(_efq_kk_who)}</td></tr>'
        '</table></div>'
      + "<p class=\"disc\">Fuji-Q's official site doesn't list any overseas ticket sellers. "
        f"{html.escape(_efq_kk_entry)}. KKday's ticket doesn't include the Senritsu Labyrinth. "
        f"KKday's early-entry plan depends on the day's opening hours; {html.escape(_efq_early[0].lower() + _efq_early[1:])}. {html.escape(_efq_resale)}.</p>"
      + '<h2>Where to buy</h2>'
      + f'<p class="lede">{html.escape(_efq_where)}.</p>'
      + f'<a class="cta" href="{html.escape(FQ["src_ticket"])}" target="_blank" rel="nofollow noopener" hreflang="ja">'
        '<span class="ci">🎫</span><span class="ct"><b>Fuji-Q official ticket prices and booking</b>'
        "<s>In Japanese; daily prices, date changes within 60 days</s></span><span class=\"ca\">→</span></a>"
      + _efq_kk
      + "<p class=\"disc\">This site earns nothing from the official site. KKday's prices and plans are as shown on KKday.</p>"
      + '<h2>Senritsu Labyrinth (haunted house)</h2>'
      + f'<p class="lede">{html.escape(_efq_sen)} {html.escape(_efq_sen_len)}</p>'
      + '<h2>Getting in and ride closures</h2><ul class="lede">'
        + _efq_li('Entry', _efq_entry)
        + (_efq_li('Closed for a long period', '; '.join(_efq_long)) if _efq_long else '')
        + '</ul>'
      + '<h2>Getting there from Tokyo</h2><ul class="lede">'
        + _efq_li('Highway bus', _efq_bus) + _efq_li('Train', _efq_train) + _efq_li('Bus and ticket package', _efq_pack)
        + '</ul>'
      + faq_visible(_efq_faq, 'FAQ')
      + '<p class="disc">Prices, opening hours and rules are as stated by the official Fuji-Q Highland site; this summary may miss things. '
        'This page has no connection with Fuji-Q Highland.</p>'
      + en_foot(True))
    pages.append(('/en/japan-fuji-q/', 0.6))
