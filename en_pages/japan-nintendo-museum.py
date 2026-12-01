# page: /japan-nintendo-museum/ | Nintendo Museum, Kyoto: the ticket lottery, phone check and prices | Tickets and attractions
# 任天堂博物館英文版。資料同 nintendo-museum.json，抽籤月份沿用中文段算好的 _nm_rounds／_nm_cur。
# _ENM_OF 是翻譯當時 nintendo-museum.json（不含 checked、_回查）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 票種用中文 n 對應英文，對不上的先不放。
# 英文頁不放台幣、虎航票價；門票只在官方購票站賣，中文頁本來就沒有商品，英文頁也沒有版位。
if 'NM' in globals() and '_nm_rounds' in globals():
    _ENM_OF = 'dae56551'
    _enm_src = {k: v for k, v in NM.items() if k not in ('checked', '_回查')}
    _enm_h = hashlib.sha1(json.dumps(_enm_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _enm_h != _ENM_OF:
        _en_todo.append(f'任天堂博物館：nintendo-museum.json 改過（新雜湊 {_enm_h}），對照英文更新後改 _ENM_OF')

    _enm_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _enm_md(d):
        return f'{_enm_wd[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _enm_dt(d):
        return f'{_EN_MON[d.month - 1]} {d.day}'

    def _enm_status(r):
        if _nm_today < r['open']:
            return f'Opens {_enm_md(r["open"])}<br><small style="color:var(--dim)">until {_enm_dt(r["close"])}, 23:59</small>'
        return f'<b>Open now</b><br><small style="color:var(--dim)">until {_enm_md(r["close"])}, 23:59</small>'

    _enm_rows = ''.join(
        f'<tr><td class="nm"><b>{_EN_MONTH[r["m"] - 1]} {r["y"]}</b></td>'
        f'<td class="nm">{_enm_status(r)}</td>'
        f'<td class="nm">Results {_enm_dt(r["result"])} (afternoon)<br>'
        f'<small style="color:var(--dim)">Pay by {_enm_md(r["pay"])}, 23:59</small></td></tr>'
        for r in _nm_rounds)

    _ENM_TK = {
     '大人（18 歲以上）': 'Adults (18 and over)',
     '國中生、高中生': 'Junior high and high school students',
     '小學生': 'Elementary school children',
     '學齡前': 'Preschool children',
    }
    _enm_price = ''
    for p in NM['price']:
        n = _ENM_TK.get(p['n'])
        if not n:
            _en_todo.append(f'任天堂博物館：票種「{p["n"]}」沒有英文')
            continue
        _enm_price += (f'<tr><td class="nm">{html.escape(n)}</td><td class="nm"><b>'
                       + (f'¥{p["p"]:,}' if p['p'] else 'Free') + '</b></td></tr>')

    _enm_done = [_nm_add(_nm_today.year, _nm_today.month, k) for k in (1, 2)]
    _enm_left = (_nm_cur['close'] - _nm_today).days
    _enm_tans = (f'The lottery for {_EN_MONTH[_nm_cur["m"] - 1]} {_nm_cur["y"]} is open: apply by {_enm_md(_nm_cur["close"])}, 23:59 Japan time, '
                 + ('today is the last day' if _enm_left == 0 else ('it closes tomorrow' if _enm_left == 1 else f'{_enm_left} days left')))
    _enm_tsub = (f'Results come out on the afternoon of {_enm_dt(_nm_cur["result"])}, and winners pay by {_enm_dt(_nm_cur["pay"])}, 23:59. '
                 f'The lotteries for {_EN_MONTH[_nm_today.month - 1]} to {_EN_MONTH[_enm_done[1][1] - 1]} are finished. '
                 "When there are cancellations or unsold tickets, the ticket site sells them first come, first served, with no advance notice.")

    _enm_rule = ('You apply during the whole month three months before your visit, until 23:59 Japan time on the last day. '
                 'For example, for February you apply from November 1 to 30. You can apply only once per lottery period.')
    _enm_result = ('Results are announced on the afternoon of the 1st of the month after you apply, by email to your Nintendo Account address, and on the ticket site.')
    _enm_pay = ('Winners pay by card by 23:59 on the 7th, or the win is cancelled automatically. You may be put on a waiting list; if someone cancels, '
                'people on it move up in order and must pay by the 14th.')
    _enm_left_txt = ('If tickets are left after the lottery, the ticket site sells them first come, first served, up to two months ahead. '
                     "There's no advance notice of when, so you have to keep checking the ticket site.")
    _enm_change = 'To change an application, you can only cancel it by the end of the month you applied in, then apply again.'
    _enm_price_note = ('Prices include tax. An 18-year-old still in high school buys a junior high and high school ticket; age is as of the day of your visit. '
                       'Children of elementary school age and younger must come with an adult, and buying elementary school tickets requires at least one adult ticket in the same purchase. '
                       'Visitors with disabilities pay ¥1,100 (preschool children free) and must show a Japanese disability certificate or Mirairo ID.')
    _enm_need = [
        "A Nintendo Account for the buyer (free to register).",
        "A phone number (mobile or landline). You'll use this phone to verify later, and once registered it can't be changed.",
        'A Visa, Mastercard or JCB credit card with 3D Secure. Debit and prepaid cards with a security code also work.',
        "The names of everyone visiting, matching the ID they'll show on the day. Your group has to be decided when you apply.",
    ]
    _enm_phone = ("When you win and go to pay, you call the number shown on the ticket page from your registered phone. It rings once and hangs up; you don't need to speak. "
                  "From outside Japan, dial with Japan's country code +81 and caller ID switched on. A data-only SIM that can't make calls won't work. "
                  "If you registered the wrong number, you can't change it; you have to enter the lottery again with the right one.")
    _enm_rules = [
        'Up to 8 tickets per visit date.',
        "Tickets are sold only on the official ticket site. There are no same-day tickets, and travel agency group bookings aren't accepted.",
        "Tickets are in your name and can only go to the companions registered when you bought them. Tickets bought on other websites are treated as invalid and won't get you in. "
        'If resale is found, all tickets bought by that person may be cancelled with no refund.',
        "From 14:00 the day before your visit you can issue your QR tickets on the ticket site. Once issued, they can't be cancelled.",
        "You can cancel yourself on the ticket site only before issuing the QR tickets, before sharing tickets with companions, and before the visit date.",
    ]
    _enm_entry = [
        "Show your QR tickets and ID at entry; overseas visitors bring a passport. If they can't confirm who you are, you may not get in.",
        "There's an X-ray bag check and metal detector at the entrance. Suitcases and large bags can't go in; there are free lockers before security (put in ¥100, returned after use).",
        "Each person's entry pass holds 10 museum tokens for the hands-on exhibits. You can't buy more, and they're valid that day only.",
        'The hanafuda card-making and play workshop (Craft & Play) is booked on the spot after you enter, costs extra, and is first come, first served.',
        "Photos are allowed in the hands-on area of Exhibition Building 1, but not in the exhibition area. No selfie sticks, tripods or cosplay.",
        'The cafe and shop are only for ticket holders, and take cash, credit cards, transit IC cards and QR-code payments (goods in the gallery are cashless only).',
    ]
    _enm_closed = 'Closed on Tuesdays (if a Japanese public holiday falls on a Tuesday it opens, and closes on the Wednesday instead), and from December 30 to January 3.'
    _enm_access = [
        'Address: 56 Kaguraden, Ogura-cho, Uji, Kyoto Prefecture.',
        '5 minutes on foot from the east exit of Ogura Station (Kintetsu Kyoto Line); 8 minutes from the north exit of JR Ogura Station (JR Nara Line); '
        'or about 6 minutes on bus route 64 from the south exit of Uji Station on the JR Nara Line.',
        'There is no car or bicycle parking. The official site asks visitors to use public transport, and turns away taxis, cars, motorbikes and bicycles.',
        "At Kintetsu Ogura Station, the west and east exits are linked only by an underground passage with stairs; with a stroller or wheelchair, take the detour on the official map.",
    ]

    _enm_faq = [
     ('Can overseas visitors buy Nintendo Museum tickets?',
      'Yes. The official ticket site has an English interface. You need a free Nintendo Account, a Visa, Mastercard or JCB card with 3D Secure, '
      'and a phone number that can make calls for verification: from outside Japan you dial with +81 and caller ID switched on. A data-only SIM can\'t do it.'),
     ('When is the Nintendo Museum ticket lottery?', _enm_rule + ' ' + _enm_result + ' ' + _enm_pay),
     ("I lost the lottery. Is there another chance?", _enm_left_txt + " Nintendo's support Q&A also says there are no same-day tickets."),
     ('How much are tickets?',
      'Adults ¥3,300, junior high and high school students ¥2,200, elementary school children ¥1,100, preschool children free. '
      + _enm_price_note.split('. ', 1)[1]),
     ('How does the phone verification work?', _enm_phone),
     ('How many tickets can I buy at once?', 'Up to 8 per visit date, and you enter the names of everyone visiting when you apply.'),
     ('Can I buy through a travel agency or a buying service?',
      "No. Tickets are sold only on the official ticket site, and Nintendo's support says travel agency group bookings aren't accepted for now. "
      "The official site has announced that people have already bought invalid tickets elsewhere and couldn't get in."),
     ('Can I cancel or change the date?',
      _enm_rules[4] + " There's no way to change the date; you cancel and buy again. " + _enm_change),
     ('What do I bring on the day?', "Your QR tickets and passport. QR tickets are issued on the ticket site from 14:00 the day before, and can't be cancelled once issued."),
     ('How do I get to the Nintendo Museum?', _enm_access[1]),
    ]
    _enm_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _enm_faq]},
                         ensure_ascii=False)

    write('en/japan-nintendo-museum/index.html',
      en_head('Nintendo Museum Tickets: How the Lottery Works for Overseas Visitors, Phone Verification, Prices and Access',
              'Nintendo Museum tickets in Uji, Kyoto are sold only by lottery on the official ticket site: apply during the month three months ahead, '
              'results on the 1st, pay by the 7th. You need a Nintendo Account and a phone that can make calls. Prices, rules and how to get there.',
              '/japan-nintendo-museum/', '<script type="application/ld+json">' + _enm_ld + '</script>')
      + en_topnav('/japan-nintendo-museum/')
      + '<h1>Nintendo Museum tickets: the lottery and how to buy</h1>'
      + '<p class="lede">The Nintendo Museum is in Uji, Kyoto Prefecture, in Nintendo\'s former Uji Ogura plant. It shows the company\'s products from hanafuda cards '
        'to the Nintendo Switch, and has hands-on exhibits you can play. Every ticket is for a set date and time, sold first by lottery, and only on the official ticket site. '
        f"The rules and prices below are from the official site, the official ticket site and Nintendo's support Q&A, checked on {NM['checked']}.</p>"
      + '<div class="today">'
        f'<div class="tday">Official ticket site, checked on {NM["checked"]}</div>'
        f'<div class="tans">{_enm_tans}</div>'
        f'<div class="tsub">{_enm_tsub}</div></div>'
      + '<div class="tldr"><ul>'
        "<li><b>You need a phone that can make calls</b>: before paying, you verify by calling from your registered number. A data-only SIM can't do it.</li>"
        "<li><b>Official ticket site only</b>: no same-day tickets, no travel agency groups, and tickets bought elsewhere are invalid.</li>"
        "<li><b>Closed on Tuesdays</b>: if it's a Japanese public holiday, it opens and closes the next day instead.</li>"
        '</ul></div>'
      + '<h2>Which months are in the lottery</h2>'
      + '<div class="tw"><table><tr><th>Month of visit</th><th>Lottery applications (Japan time)</th><th>Results and payment</th></tr>'
      + _enm_rows + '</table></div>'
      + '<p class="disc">Lottery months are worked out from the official ticket site\'s rules. The museum is between Kyoto and Nara.</p>'
      + '<h2>Prices</h2>'
      + '<div class="tw narrow"><table><tr><th>Ticket</th><th>Price (incl. tax)</th></tr>' + _enm_price + '</table></div>'
      + f'<p class="disc">{html.escape(_enm_price_note)}</p>'
      + '<h2>How to buy</h2>'
      + '<h3>What you need</h3>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _enm_need) + '</ul>'
      + '<h3>Step by step</h3>'
      + '<ol class="lede">'
        f'<li><b>Enter the lottery</b>: {html.escape(_enm_rule)}</li>'
        f'<li><b>Check the result</b>: {html.escape(_enm_result)}</li>'
        f'<li><b>Verify by phone and pay</b>: {html.escape(_enm_pay)}</li>'
        "<li><b>Issue your QR tickets</b>: from 14:00 the day before your visit, on the ticket site. Once issued, they can't be cancelled.</li>"
        '</ol>'
      + f'<p class="lede"><b>Phone verification:</b> {html.escape(_enm_phone)}</p>'
      + f'<p class="lede"><b>If you lose the lottery:</b> {html.escape(_enm_left_txt)}</p>'
      + f'<a class="cta" href="{html.escape(NM["_來源"]["tickets"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🎮</span><span class="ct"><b>Nintendo Museum official ticket site</b>'
        '<s>English interface, official yen prices, credit cards only</s></span><span class="ca">→</span></a>'
      + "<p class=\"disc\">The official ticket site is Nintendo's own; this site earns nothing from it.</p>"
      + '<h2>Rules to know before you buy</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _enm_rules) + '</ul>'
      + '<h2>On the day</h2>'
      + f'<p class="lede">Open {NM["hours"]}. {html.escape(_enm_closed)}</p>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _enm_entry) + '</ul>'
      + '<h2>Getting there</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _enm_access) + '</ul>'
      + faq_visible(_enm_faq, 'FAQ')
      + '<p class="disc">Lottery rules, prices and entry rules are as stated by the official Nintendo Museum site and ticket site.</p>'
      + en_foot())
    pages.append(('/en/japan-nintendo-museum/', 0.6))
