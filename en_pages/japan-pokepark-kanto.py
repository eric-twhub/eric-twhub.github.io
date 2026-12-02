# page: /japan-pokepark-kanto/ | PokéPark KANTO: the overseas ticket lottery and the three passes | Tickets and attractions
# 寶可夢公園英文版。資料同 pokepark.json；抽籤月份沿用中文段照規則算好的 _pp_rounds／_pp_cur，票價分級與休園日讀 PP['tiers']／PP['closed']。
# _EPP_OF 是翻譯當時 pokepark.json（不含 checked、tiers、closed、hours、底線開頭的說明欄）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 英文頁不放台幣、虎航票價欄；中文段本來就不放任何商品（查不到授權），英文頁也不放。
if 'PP' in globals() and '_pp_rounds' in globals():
    _EPP_OF = 'ecf1019c'
    _epp_src = {k: v for k, v in PP.items() if k not in ('checked', 'tiers', 'closed', 'hours') and not k.startswith('_')}
    _epp_h = hashlib.sha1(json.dumps(_epp_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _epp_h != _EPP_OF:
        _en_todo.append(f'寶可夢公園：pokepark.json 改過（新雜湊 {_epp_h}），對照英文更新後改 _EPP_OF')

    _epp_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    _epp_sm = '<br><small style="color:var(--dim)">'

    def _epp_md(d):
        return f'{_epp_wd[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _epp_mon(y, m):
        return f'{_EN_MONTH[m - 1]} {y}'

    def _epp_days(m, ds):
        return _EN_MON[m - 1] + ' ' + ', '.join(str(d) for d in ds)

    def _epp_runs(m, ds):
        out, i = [], 0
        while i < len(ds):
            j = i
            while j + 1 < len(ds) and ds[j + 1] == ds[j] + 1:
                j += 1
            out += ([f'{ds[i]}–{ds[j]}'] if j - i >= 2 else [str(ds[x]) for x in range(i, j + 1)])
            i = j + 1
        return _EN_MON[m - 1] + ' ' + ', '.join(out)

    def _epp_status(r):
        if _pp_today < r['open']:
            return f'Opens {_epp_md(r["open"])}, 19:00{_epp_sm}until {_EN_MON[r["close"].month - 1]} 12</small>'
        if _pp_today <= r['close']:
            return f'<b>Open now</b>{_epp_sm}until {_epp_md(r["close"])}</small>'
        return f'Closed{_epp_sm}results at the end of the month</small>'

    def _epp_info(y, m):
        key = f'{y}-{m:02d}'
        t = PP['tiers'].get(key)
        c = PP['closed'].get(key)
        if not t:
            return '<small style="color:var(--dim)">The overseas ticket site publishes this once applications open</small>'
        return (f'<small>Cheapest (tier A): {_epp_days(m, t["A"])}<br>Most expensive (tier C): {_epp_runs(m, t["C"])}'
                + (f'<br>Closed: {_epp_days(m, c)}' if c else '') + '</small>')

    _epp_rows = ''
    for r in _pp_rounds:
        _h = _pp_hours(r['y'], r['m'])
        _epp_rows += (
            f'<tr><td class="nm"><b>{_epp_mon(r["y"], r["m"])}</b>'
            + (f'{_epp_sm}open {_h}</small>' if _h else '') + '</td>'
            f'<td class="nm">{_epp_status(r)}</td>'
            f'<td class="nm">{_epp_info(r["y"], r["m"])}</td></tr>')

    # 票種：中文 name → (英文名, 英文說明)
    _EPP_PASS = {
        "精英訓練家通行證（Ace Trainer's Pass）": ("Ace Trainer's Pass",
            'The Pokémon Forest at any time, with re-entry; one ride on each of the two attractions (through the priority lane); '
            "one reserved seat at the gym's stage show; entry to the mansion in the Town for the Pikachu and Eevee meet-and-greet; exclusive goods."),
        "訓練家通行證（Trainer's Pass）": ("Trainer's Pass",
            "One visit to the Pokémon Forest in a set time slot (you can't go back in once you leave); the Town at any time. Rides cost extra."),
        '小鎮通行證（Town Pass）': ('Town Pass',
            "The Town only; no entry to the Pokémon Forest. Rides cost extra."),
    }
    _epp_pass = []
    for _t in PP['price']:
        if _t['n'] in _EPP_PASS:
            _epp_pass.append((_EPP_PASS[_t['n']], _t))
        else:
            _en_todo.append(f'寶可夢公園：票種「{_t["n"]}」沒有英文')

    def _epp_y(p):
        return f'¥{p[0]:,}{_epp_sm}child ¥{p[1]:,}</small>'

    _epp_price = ''.join(
        f'<tr><td class="nm"><b>{html.escape(e[0])}</b></td>'
        f'<td class="nm">{_epp_y(t["A"])}</td><td class="nm">{_epp_y(t["B"])}</td><td class="nm">{_epp_y(t["C"])}</td></tr>'
        for e, t in _epp_pass)

    _EPP_EV = {
        '伊布週，比平常更多伊布在園內。': ('Eevee Week', 'Eevee Week: more Eevee than usual around the park.'),
        '皮卡丘週，比平常更多皮卡丘在園內，部分營運內容會不同。': ('Pikachu Week', 'Pikachu Week: more Pikachu than usual around the park, and some things run differently.'),
    }

    def _epp_evd(e):
        a, b = datetime.date.fromisoformat(e['from']), datetime.date.fromisoformat(e['to'])
        return (f'{_EN_MON[a.month - 1]} {a.day}–{b.day}, {a.year}' if a.month == b.month else
                f'{_EN_MON[a.month - 1]} {a.day} to {_EN_MON[b.month - 1]} {b.day}, {b.year}')

    _epp_ev_h = ''
    for _e in _pp_ev:
        if _e['t'] not in _EPP_EV:
            _en_todo.append(f'寶可夢公園：活動「{_e["t"][:10]}」沒有英文')
            continue
        _epp_ev_h += f'<li><b>{_epp_evd(_e)}</b>: {html.escape(_EPP_EV[_e["t"]][1])}</li>'

    _epp_rule = ('Applications for a whole month of visits are taken from the 1st to the 12th of the month three months before: for May visits, '
                 'for example, you apply from Feb 1 to 12. Since October 2026, applications open at 19:00 Japan time on the 1st.')
    _epp_result = 'Results come out around the end of the month, and only winners are notified; winners must pay by the last day of that month.'
    _epp_redraw = ("If winners don't pay, or cancel after paying, and there were more applicants than places, there may be a second draw. "
                   "It isn't announced; winners are told by email.")
    _epp_cancel = ('You can cancel an application before the application period ends. After paying, you may be able to cancel during a set period '
                   'before the visit date; the conditions are as explained on the ticket purchase page.')
    _epp_resident = ('Only people living in Japan with a Japanese mobile number for SMS verification can buy on the Japanese official site or app '
                     '(by lottery, and some first come, first served). Visitors from abroad can only use the lottery on the overseas ticket site.')
    _epp_forest = ('The Pokémon Forest is about a 60-minute walk with 110 steps. Children under 5 on the day of the visit can\'t go in, '
                   'not even carried, in a stroller or with an adult. Pregnant women and people who would find it hard to climb 110 steps on their own '
                   "can't go in either. Families with children under 5 only need a Town Pass.")
    _epp_passport = ('From November 2026 visits, people who bought on the overseas ticket site have their passport scanned by a machine at entry '
                     'and checked against the passport number registered when applying. Bring the original passport you registered (copies aren\'t accepted); '
                     "if it doesn't match, you may not get in. The passport number can't be changed after you apply.")
    _epp_price_note = ('There is also a senior ticket for 65 and over, a little cheaper than adult, and disability tickets cost the same as child tickets. '
                       'Age is as of the day of the visit. Every ticket includes entry to Yomiuriland, but Yomiuriland\'s rides cost extra. '
                       'Children under 3 can enter the Town free, without a ticket.')
    _epp_rules = [
        'On the overseas ticket site you register the names of everyone in your group and their passport numbers; tickets can only be used by the buyer and the registered companions.',
        "Tickets can't be changed: not the date, ticket type, age category or visitor details.",
        'Credit card payment only.',
        "Buying to resell is prohibited. The official site says ticket QR codes from unofficial channels won't be accepted, and if resale is found, "
        'all tickets bought by those involved may be cancelled without refund.',
        'Entry is by the QR code on your ticket, and the official app is recommended; some shows and shops need a numbered ticket from the app after you enter.',
    ]
    _epp_inside = [
        "The park is cashless: credit cards, transport IC cards, PayPay, Alipay, WeChat Pay, UnionPay and others are accepted. To top up, "
        "there's a Seven Bank ATM next to the Aurora Gate at the Yomiuriland entrance.",
        "There's no luggage storage in the park; use Yomiuriland's coin lockers.",
        'No selfie sticks, tripods or monopods; photos are not allowed at some shows and attractions.',
        "No outside meals or alcohol, and the park doesn't sell alcohol; food for dietary needs or for small children is fine.",
        'There are no toilets in the Pokémon Forest; go before you enter.',
        "It's an outdoor park and stays open in the rain; it may close for typhoons, heavy snow and the like.",
    ]
    _epp_access = [
        'PokéPark KANTO is inside Yomiuriland, at 4015-1 Yanokuchi, Inagi, Tokyo.',
        'The suggested route is the Sky Shuttle gondola from Keio-Yomiuri-Land Station on the Keio Sagamihara Line: about 10 minutes, ¥300 one way or ¥500 return. '
        'Children under 12 must ride with someone.',
        'Or take the Yomi 01 (読01) bus from Keio-Yomiuri-Land Station, about 5 minutes; the Yomi 01 bus from Yomiuri-Land-mae Station on the Odakyu Line, '
        'about 10 minutes; or the Shin 07 (新07) bus from stop 4 at the south exit of Shin-Yurigaoka Station on the Odakyu Line, about 20 minutes.',
        'The official site says it takes about 2 hours by public transport from Haneda Airport and about 2 and a half hours from Narita Airport.',
    ]
    if (len(PP['rules']) != len(_epp_rules) or len(PP['inside']) != len(_epp_inside) or len(PP['access']) != len(_epp_access)):
        _en_todo.append('寶可夢公園：rules／inside／access 的條數和英文對不上')

    # 最上面那塊：照今天是不是在申請期間
    if _pp_today < _pp_cur['open'] or _pp_today > _pp_cur['close']:
        _enx = _pp_rounds[1] if _pp_today > _pp_cur['close'] else _pp_cur
        _eleft = (_enx['open'] - _pp_today).days
        _epp_tans = (f'The lottery for {_epp_mon(_enx["y"], _enx["m"])} visits opens at 19:00 on {_epp_md(_enx["open"])} '
                     + ('(tomorrow)' if _eleft == 1 else f'(in {_eleft} days)'))
    else:
        _eleft = (_pp_cur['close'] - _pp_today).days
        _epp_tans = (f'The lottery for {_epp_mon(_pp_cur["y"], _pp_cur["m"])} visits is open until {_epp_md(_pp_cur["close"])} '
                     + ('(today is the last day)' if _eleft == 0 else ('(closes tomorrow)' if _eleft == 1 else f'({_eleft} days left)')))
    _epp_tsub = ''
    if _pp_cur_ev and _pp_today <= _pp_cur['close'] and _pp_cur_ev['t'] in _EPP_EV:
        _epp_tsub = (f'This month includes {_EPP_EV[_pp_cur_ev["t"]][0]} ({_epp_evd(_pp_cur_ev)}); those days are in the most expensive tier. ')

    _epp_cafe = EN_PAGES.get('/japan-pokemon-cafe/')
    _epp_pr = {e[0]: t for e, t in _epp_pass}

    def _epp_rng(n):
        t = _epp_pr.get(n)
        return f'¥{t["A"][0]:,} to ¥{t["C"][0]:,}' if t else ''

    _epp_faq = [
     ('How can overseas visitors buy PokéPark KANTO tickets?',
      'The official site says visitors living outside Japan buy on the overseas ticket site (in English), run by the authorised ticket seller JTRWeb, '
      'and only by lottery. ' + _epp_rule + ' ' + _epp_resident),
     ('When is the PokéPark KANTO lottery?', _epp_rule + ' ' + _epp_result),
     ("Is there another chance if I don't win?", _epp_redraw),
     ("What's the difference between the three passes?", ' '.join(f'{e[0]}: {e[1]}' for e, t in _epp_pass)),
     ('How much are tickets?',
      "Prices depend on the visit date, in three tiers. Adults: Trainer's Pass " + _epp_rng("Trainer's Pass")
      + ', Town Pass ' + _epp_rng('Town Pass') + ", Ace Trainer's Pass " + _epp_rng("Ace Trainer's Pass") + '. ' + _epp_price_note),
     ('Can small children go into the Pokémon Forest?', _epp_forest),
     ('What do I need to bring?', _epp_passport),
     ('Do I need a separate Yomiuriland ticket?',
      "No. Every PokéPark ticket includes entry to Yomiuriland, but Yomiuriland's rides cost extra."),
     ('Can I cancel or change the date?',
      "You can't change the date, ticket type or visitor details. " + _epp_cancel),
    ]
    _epp_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _epp_faq]},
                         ensure_ascii=False)

    write('en/japan-pokepark-kanto/index.html',
      en_head('PokéPark KANTO Tickets: the Overseas Lottery Dates, the Three Passes and Prices, and Passport Checks',
              'PokéPark KANTO, inside Yomiuriland in Tokyo, sells tickets to people living outside Japan only by lottery on its official overseas ticket site: '
              "apply from the 1st to the 12th of the month, for visits three months later. The Ace Trainer's, Trainer's and Town passes, prices in three date tiers, "
              'no Pokémon Forest for under-5s, and passport checks at entry. Updated daily.',
              '/japan-pokepark-kanto/', '<script type="application/ld+json">' + _epp_ld + '</script>')
      + en_topnav('/japan-pokepark-kanto/')
      + '<h1>PokéPark KANTO: how to get tickets</h1>'
      + '<p class="lede">PokéPark KANTO is inside Yomiuriland in Inagi, Tokyo, in two areas: the Pokémon Forest and the Town. '
        'Tickets are for a set date. People living outside Japan can only get them through the lottery on the official overseas ticket site; '
        'there are no tickets at the gate. '
        + (f'The Pokémon Café is booked separately; see <a href="{U(_epp_cafe)}">how to book the Pokémon Café</a>. ' if _epp_cafe else '')
        + f'The rules and prices below are from the official site and the overseas ticket site, checked on {PP["checked"]}.</p>'
      + '<div class="today">'
        f'<div class="tday">Official overseas ticket site, checked on {PP["checked"]}</div>'
        f'<div class="tans">{_epp_tans}</div>'
        f'<div class="tsub">{_epp_tsub}Applications open at 19:00 Japan time on the 1st of each month and close on the 12th; '
        'results come at the end of the month, and winners pay by the end of that month.</div></div>'
      + '<div class="tldr"><ul>'
        "<li><b>Overseas visitors: lottery only</b>. The Japanese official site needs a Japanese mobile number, so use the overseas ticket site in English.</li>"
        "<li><b>Your passport number is registered</b>: at entry a machine scans your passport, so bring the original you registered.</li>"
        "<li><b>No Pokémon Forest for under-5s</b>: with small children, a Town Pass is enough.</li>"
        '</ul></div>'
      + '<h2>Which month is in the lottery</h2>'
      + '<div class="tw"><table><tr><th>Visit month</th><th>Applications (Japan time)</th><th>Price tiers and closed days</th></tr>'
      + _epp_rows + '</table></div>'
      + f'<p class="disc">The months are worked out from the overseas ticket site\'s rules. {html.escape(_epp_result)}</p>'
      + ('<h2>Coming events</h2><ul class="lede">' + _epp_ev_h + '</ul>' if _epp_ev_h else '')
      + '<h2>The three passes and prices</h2>'
      + '<div class="tw"><table><tr><th>Pass</th><th>Tier A (cheapest)</th><th>Tier B</th><th>Tier C (most expensive)</th></tr>'
        + _epp_price + '</table></div>'
      + f'<p class="disc">Adult (13 and over) prices, with the child (3 and over) price below. {html.escape(_epp_price_note)} '
        "Each day's tier is shown by color on the overseas ticket site's calendar.</p>"
      + '<ul class="lede">' + ''.join(f'<li><b>{html.escape(e[0])}</b>: {html.escape(e[1])}</li>' for e, t in _epp_pass) + '</ul>'
      + f'<p class="lede">{html.escape(_epp_forest)}</p>'
      + '<h2>Where to buy</h2>'
      + '<div class="card"><h3>Official overseas ticket site (in English)</h3><ul>'
        "<li><b>Who sells it:</b> the external site linked from the official ticket page; its header says the operator, JTRWeb, is PokéPark KANTO's authorised ticket seller.</li>"
        f'<li><b>How it works:</b> {html.escape(_epp_rule)}</li>'
        f'<li><b>Results:</b> {html.escape(_epp_result)}</li>'
        f'<li><b>Second draw:</b> {html.escape(_epp_redraw)}</li>'
        f'<li><b>Cancelling:</b> {html.escape(_epp_cancel)}</li></ul>'
        f'<a class="cta" href="{html.escape(PP["_來源"]["overseas"])}" target="_blank" rel="nofollow noopener" hreflang="en">'
        '<span class="ci">🎟️</span><span class="ct"><b>Apply for the lottery on the official overseas ticket site</b>'
        '<s>Official yen prices, credit card only</s></span><span class="ca">→</span></a></div>'
        f'<p class="lede">{html.escape(_epp_resident)}</p>'
      + '<p class="disc">The overseas ticket site is an authorised official seller; this site earns nothing from it.</p>'
      + '<h2>Rules to know before you buy</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(r)}</li>' for r in _epp_rules)
        + f'<li>{html.escape(_epp_passport)}</li></ul>'
      + '<h2>On the day</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(r)}</li>' for r in _epp_inside) + '</ul>'
      + '<h2>Getting there</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(r)}</li>' for r in _epp_access) + '</ul>'
      + faq_visible(_epp_faq, 'FAQ')
      + '<p class="disc">Lottery rules, prices and entry rules are as stated by the PokéPark KANTO official site and its official overseas ticket site. '
        'This page has no connection with PokéPark KANTO.</p>'
      + en_foot())
    pages.append(('/en/japan-pokepark-kanto/', 0.6))
