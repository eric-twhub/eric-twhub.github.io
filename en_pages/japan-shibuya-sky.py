# page: /japan-shibuya-sky/ | SHIBUYA SKY: when tickets go on sale and which slot for sunset | Tickets and attractions
# SHIBUYA SKY 英文版。資料同 shibuya-sky.json；開賣範圍、日落與時段沿用中文段算好的 _sky_jst／_sky_grp／_sky_sunset 等。
# _ESKY_OF 是翻譯當時 shibuya-sky.json（不含 checked、_回查）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 英文頁不放台幣、Klook；購票放官網海外購票站，KKday 只放中文段本來就有的 133300（英文商品頁）。
if 'SKY' in globals() and '_sky_grp' in globals():
    _ESKY_OF = '83846faa'
    _esky_src = {k: v for k, v in SKY.items() if k not in ('checked', '_回查')}
    _esky_h = hashlib.sha1(json.dumps(_esky_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _esky_h != _ESKY_OF:
        _en_todo.append(f'SHIBUYA SKY：shibuya-sky.json 改過（新雜湊 {_esky_h}），對照英文更新後改 _ESKY_OF')

    _esky_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _esky_md(d):
        return f'{_esky_wd[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    _esky_rows = ''
    for g in _sky_grp:
        dr = _esky_md(g['from']) + ('' if g['to'] == g['from'] else ' to ' + _esky_md(g['to']))
        if g['m0'] is None:
            _esky_rows += (f'<tr><td class="nm"><b>{dr}</b></td>'
                           '<td class="nm" colspan="2"><small style="color:var(--dim)">Closed (New Year\'s Day)</small></td></tr>')
            continue
        sr = _sky_hm(g['m0']) + ('' if _sky_hm(g['m1']) == _sky_hm(g['m0']) else ' → ' + _sky_hm(g['m1']))
        _esky_rows += (f'<tr><td class="nm"><b>{dr}</b></td><td class="nm"><b>{sr}</b></td>'
                       f'<td class="nm">{g["slot"]}</td></tr>')
    _esky_m0 = _sky_sunset(_sky_jst)
    _esky_pr = SKY['price']
    _esky_sp = _esky_pr['split']
    _esky_save = _esky_pr['web_eve'] - _esky_pr['web_day']
    _esky_chg = datetime.date.fromisoformat(SKY['change_date'])
    _esky_chg_md = f'{_EN_MON[_esky_chg.month - 1]} {_esky_chg.day}'

    _esky_price = (
        f'<tr><td class="nm"><b>Online, entry before {_esky_sp}</b></td><td class="nm">¥{_esky_pr["web_day"]:,}</td></tr>'
        f'<tr><td class="nm"><b>Online, entry from {_esky_sp}</b></td><td class="nm">¥{_esky_pr["web_eve"]:,}</td></tr>'
        f'<tr><td class="nm"><b>At the counter, entry before {_esky_sp}</b></td><td class="nm">¥{_esky_pr["win_day"]:,}</td></tr>'
        f'<tr><td class="nm"><b>At the counter, entry from {_esky_sp}</b></td><td class="nm">¥{_esky_pr["win_eve"]:,}</td></tr>'
        f'<tr><td class="nm"><b>Children (counter only)</b></td><td class="nm">¥{_esky_pr["child"]:,}</td></tr>')
    _esky_price_note = ('Adults are 12 and over (a 12-year-old still in elementary school counts as a child). Child tickets (11 and under, plus 12-year-olds in elementary school) '
                        'are sold only at the 14th-floor counter on the day; the child must be there, with an adult who has a ticket. '
                        'Child tickets are still sold when adult tickets are sold out. Children under elementary school age, including 6-year-olds not yet in school, are free.')
    _esky_sale = ('Tickets for each day go on sale at 0:00 Japan time two weeks before, online and at the counter alike, so you can always buy up to two weeks ahead.')
    _esky_soldout = ("When adult tickets for a time slot are sold out online, they're sold out at the counter too, so you can't buy them on the day. "
                     'Tickets only come back if someone cancels.')
    _esky_slot = ("There's an entry slot every 20 minutes, and you must arrive at the 14th-floor entrance within your 20 minutes. Once inside there's no time limit, "
                  "but you can't go back in once you leave. If you're late, you may have to wait for a slot staff arrange, or be turned away; "
                  f"if that moves you past {_esky_sp}, you pay the difference.")
    _esky_cancel = [
        "Online tickets from the official ticket site can be cancelled free until the day before your visit, from your member page. "
        "A single payment can only be cancelled as a whole, not ticket by ticket.",
        "You can't cancel on the day, except when the rooftop is closed: if it's closed during your entry slot, you can cancel free before entering "
        "(but not once your entry time is well past).",
        'When the rooftop is closed, the indoor observation corridor on the 46th floor stays open. After you enter, there are no refunds or discounts '
        'for rooftop closures, wind or bad weather.',
        "Paper tickets bought at the counter can't be cancelled. Dates and times can't be changed; to change, you cancel and buy again.",
        "Tickets bought from KKday, Trip.com or other agents follow that platform's cancellation rules, and questions go to the platform.",
    ]
    _esky_change = [
        "People living outside Japan now buy on the official site for overseas residents, or through official agents such as KKday and Trip.com.",
        "Tickets from the overseas site and these agents are checked by passport at entry: everyone in your group brings their original passport, "
        "and the passport details you entered when buying must match on the day. If they don't, or you forget it, you may not get in. You don't show a QR code.",
        'The ticket site for residents of Japan (in Japanese only) still uses QR codes.',
    ]
    _esky_roof = [
        "On the rooftop you can only take your phone, plus a camera or binoculars on a strap or small enough for a pocket. Bags, tripods, selfie sticks, headphones, "
        'hats, food and drinks stay in the dedicated lockers on the 46th floor.',
        "Suitcases and other large bags can't come in. Leave them in lockers around Shibuya Station, or at the luggage storage in the shibuya-san tourist information centre on the 1st floor of Shibuya Fukuras.",
        'The rooftop closes for strong wind, rain, snow, lightning, photochemical smog or high heat, possibly without notice.',
        "Strollers going up to the rooftop have to be swapped for one lent by the venue, and some areas, such as the helipad, are off limits to them.",
        "No eating or drinking anywhere (except the 46th-floor Paradise Lounge and the seasonal rooftop bar), and no smoking anywhere.",
    ]
    _esky_hours = '10:00–22:30, last entry 21:20'
    _esky_counter = '14th-floor ticket counter 10:00–21:20'
    _esky_closed = "Closed on New Year's Day, plus occasional closures or shorter hours announced on the official site."
    _esky_where = 'The entrance and ticket counter are on the 14th floor of SHIBUYA SCRAMBLE SQUARE, a building connected directly to Shibuya Station.'

    _esky_tans = (f'Tickets are on sale up to {_esky_md(_sky_last)}. Tickets for {_esky_md(_sky_next)} go on sale at 0:00 Japan time on '
                  f'{_esky_md(_sky_jst + datetime.timedelta(days=1))}')
    _esky_tsub = f"Today's sunset in Tokyo is at {_sky_hm(_esky_m0)}, in the {_sky_slot(_esky_m0)} entry slot."
    _esky_chg_note = ''
    if _sky_jst < _esky_chg:
        _esky_chg_note = (f'<div class="tbuf"><b>Passport entry for visit dates from {_esky_chg_md}</b>: with tickets from the overseas ticket site '
                          'or agents such as KKday and Trip.com, everyone in your group brings their original passport.</div>')

    _esky_kk = adbox_tickets(
        [{'provider': 'kkday', 'id': SKY['kkday']['id'], 'url': f'https://www.kkday.com/en/product/{SKY["kkday"]["id"]}',
          'name': 'SHIBUYA SKY admission ticket', 'area': 'Shibuya, Tokyo', 'note': ''}],
        'en_japan-shibuya-sky', 'SHIBUYA SKY tickets on KKday',
        'KKday is one of the authorised sellers listed in the official FAQ.',
        "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    _esky_decks = EN_PAGES.get('/tokyo/observation-decks/')

    _esky_faq = [
     ('When do SHIBUYA SKY tickets go on sale?', _esky_sale + ' ' + _esky_soldout),
     ('How much are SHIBUYA SKY tickets?',
      f'Online, ¥{_esky_pr["web_day"]:,} for entry before {_esky_sp} and ¥{_esky_pr["web_eve"]:,} from {_esky_sp}. '
      f'At the counter on the day each is ¥300 more (¥{_esky_pr["win_day"]:,} / ¥{_esky_pr["win_eve"]:,}). '
      f'Child tickets, ¥{_esky_pr["child"]:,}, are sold only at the counter, and children not yet in elementary school are free.'),
     ('What time slot should I book for sunset?',
      f"It depends on the day's sunset. Today in Tokyo it's at {_sky_hm(_esky_m0)}; the table on this page shows the sunset and its entry slot for every day on sale. "
      f"The official site says there's no time limit once you're in, so you can enter before {_esky_sp} and stay until sunset for ¥{_esky_pr['web_day']:,}, "
      f"¥{_esky_save} less than a ticket from {_esky_sp}. You just can't go back in once you leave."),
     ('How do overseas visitors buy tickets?',
      f"For visit dates from {_esky_chg_md}, people living outside Japan buy on the official overseas ticket site (in English) or through official agents such as KKday and Trip.com. "
      'Entry is by passport check: everyone in your group brings their original passport, and the details you entered when buying must match on the day.'),
     ('Are tickets from KKday valid?',
      "Yes. The official FAQ lists KKday and Trip.com among its authorised sellers. Tickets resold on Fliggy, Taobao or any other resale site outside the authorised sellers won't get you in."),
     ('Can I cancel?', _esky_cancel[0] + ' ' + _esky_cancel[1] + ' ' + _esky_cancel[4]),
     ('What if it rains or the rooftop is closed?', _esky_cancel[1] + ' ' + _esky_cancel[2]),
     ('Can I bring a suitcase?', _esky_roof[1]),
     ('What are the opening hours?', f'{_esky_hours}. {_esky_counter}. {_esky_closed}'),
    ]
    _esky_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                           'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _esky_faq]},
                          ensure_ascii=False)

    write('en/japan-shibuya-sky/index.html',
      en_head('SHIBUYA SKY Tickets: When They Go on Sale, Which Slot for Sunset, Prices and Passport Entry',
              'SHIBUYA SKY tickets go on sale at 0:00 Japan time two weeks before your visit, and when they sell out online, the counter is sold out too. '
              f'Updated daily: how far ahead you can buy, Tokyo sunset times and their entry slots, prices before and after {_esky_sp}, cancellations, and passport entry for overseas visitors.',
              '/japan-shibuya-sky/', '<script type="application/ld+json">' + _esky_ld + '</script>')
      + en_topnav('/japan-shibuya-sky/')
      + '<h1>SHIBUYA SKY tickets: when to buy and which slot for sunset</h1>'
      + '<p class="lede">SHIBUYA SKY is the observation deck on top of SHIBUYA SCRAMBLE SQUARE, above Shibuya Station, with an open-air rooftop. '
        'Tickets are for a set date and a 20-minute entry slot. The rules and prices below are from the official ticket page and FAQ, '
        f'checked on {SKY["checked"]}.</p>'
      + '<div class="today">'
        f'<div class="tday">Japan time, {_esky_md(_sky_jst)}</div>'
        f'<div class="tans">{_esky_tans}</div>'
        f'<div class="tsub">{_esky_tsub}</div>'
        + _esky_chg_note + '</div>'
      + '<div class="tldr"><ul>'
        f'<li><b>{_esky_sp} is the price line</b>: ¥{_esky_pr["web_day"]:,} or ¥{_esky_pr["web_eve"]:,} online, depending on your entry slot. '
        "Once you're in, there's no time limit.</li>"
        '<li><b>Sold out online means sold out at the counter</b>: buy popular slots online in advance.</li>'
        '<li><b>Only your phone on the rooftop</b>: bags, tripods and even hats go in the lockers on the 46th floor.</li>'
        '</ul></div>'
      + '<h2>Sunset times for the next two weeks</h2>'
      + '<div class="tw narrow"><table><tr><th>Date</th><th>Tokyo sunset</th><th>Entry slot it falls in</th></tr>'
      + _esky_rows + '</table></div>'
      + "<p class=\"disc\">Sunset is calculated with an astronomical formula for ground level in Tokyo, within a minute of the National Astronomical Observatory of Japan's figures. "
        "The deck is 229 m up, so you'll see the sun go down a little later. The dates in the table are the ones on sale now.</p>"
      + f'<p class="lede">{html.escape(_esky_slot)}</p>'
      + '<h2>Prices</h2>'
      + '<div class="tw narrow"><table><tr><th>Ticket</th><th>Price (incl. tax)</th></tr>' + _esky_price + '</table></div>'
      + f'<p class="disc">{html.escape(_esky_price_note)}</p>'
      + f'<p class="lede"><b>To save ¥{_esky_save}</b>: book the last slot before {_esky_sp} and wait inside for sunset. '
        "The official site says there's no time limit once you're in; you just can't go back in once you leave, and the rooftop may close at short notice for weather.</p>"
      + '<h2>When tickets go on sale</h2>'
      + f'<p class="lede">{html.escape(_esky_sale)} {html.escape(_esky_soldout)}</p>'
      + f'<h2>Passport entry for overseas visitors from {_esky_chg_md}</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _esky_change) + '</ul>'
      + '<h2>Where to buy</h2>'
      + "<p class=\"lede\">The official FAQ lists authorised sellers, including KKday and Trip.com. Tickets from Fliggy, Taobao and other resale sites won't get you in.</p>"
      + f'<a class="cta" href="{html.escape(SKY["_來源"]["overseas"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🌇</span><span class="ct"><b>Official overseas ticket site</b>'
        '<s>In English, at the official yen price</s></span><span class="ca">→</span></a>'
      + _esky_kk
      + "<p class=\"disc\">This site earns nothing from the official ticket site. KKday's prices and cancellation rules haven't been checked by this site; see the KKday page.</p>"
      + '<h2>Cancellations and refunds</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _esky_cancel) + '</ul>'
      + '<h2>Rooftop rules</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _esky_roof) + '</ul>'
      + '<h2>Opening hours and entrance</h2>'
      + f'<p class="lede">{_esky_hours}; {html.escape(_esky_counter)}. {html.escape(_esky_closed)} {html.escape(_esky_where)}</p>'
      + (f'<p class="lede">Comparing decks? See <a href="{U(_esky_decks)}">Tokyo observation decks</a>.</p>' if _esky_decks else '')
      + faq_visible(_esky_faq, 'FAQ')
      + '<p class="disc">Prices, sale rules and entry rules are as stated by the official SHIBUYA SKY site.</p>'
      + en_foot(True))
    pages.append(('/en/japan-shibuya-sky/', 0.6))
