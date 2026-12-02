# page: /osaka/kaiyukan/ | Osaka Aquarium Kaiyukan: daily prices and buying at the door | Tickets and attractions
# 海遊館英文版。資料同 kaiyukan.json；每日票價、休館日、各月價格分組沿用中文段算好的 _kyk_days／_kyk_T／_kyk_30／_kyk_p30／_kyk_closed。
# _EKYK_OF 是翻譯當時 kaiyukan.json（不含 checked、days、published_until、tiers、klook 與底線開頭的註記）的雜湊：
# 中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 英文頁不放台幣、Klook、eSIM 與機票；KKday 只放中文段本來就有的 4849（英文商品頁）。
if 'KYK' in globals() and '_kyk_days' in globals():
    _EKYK_OF = '23a5a5ab'
    _ekyk_src = {k: v for k, v in KYK.items()
                 if k not in ('checked', 'days', 'published_until', 'tiers', 'klook') and not k.startswith('_')}
    _ekyk_h = hashlib.sha1(json.dumps(_ekyk_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ekyk_h != _EKYK_OF:
        _en_todo.append(f'海遊館：kaiyukan.json 改過（新雜湊 {_ekyk_h}），對照英文更新後改 _EKYK_OF')

    _ekyk_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _ekyk_md(d, wd=False, y=False):
        return ((f'{_ekyk_wd[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}'
                + (f', {d.year}' if y else ''))

    def _ekyk_span(ns):
        # 連續的日子併成「21–23」
        out, i = [], 0
        while i < len(ns):
            j = i
            while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1:
                j += 1
            out.append(f'{ns[i]}' if i == j else f'{ns[i]}–{ns[j]}')
            i = j + 1
        return ', '.join(out)

    _ekyk_age = ['Adult (16 and over, incl. high school)', 'Child (elementary and junior high school)', 'Infant (3 and over)']
    _ekyk_age_note = ("Children switch to the Child ticket from April 1 of the year they start elementary school, and to the Adult ticket "
                      "from April 1 of the year they finish junior high. The official price list stops at infants aged 3 and over; "
                      "there's no price column for under-3s. There's no senior discount and no annual pass.")
    _ekyk_counter = ("The ticket windows sell same-day tickets only, from opening until last entry. Each time slot has a sales cap, "
                     "so you may not get the slot you want, and on long holidays, weekends and public holidays you may wait a long time")
    _ekyk_slot = 'Admission numbers are adjusted every 15 minutes'
    _ekyk_official = ("The official FAQ says tickets not bought from an official ticket sales site can't be used for entry "
                      "(オフィシャルチケット販売サイト以外のチケットでは入館できません), but it doesn't list which sites count as official.")
    _ekyk_reentry = ("No re-entry. You can go back to the start of the route and walk it again, "
                     'but not after last entry (1 hour before closing).')
    _ekyk_night = "From 17:00 the lighting and music inside change to 'Kaiyukan at night' (夜の海遊館)"
    _ekyk_kids = 'Under-16s without an adult must leave by 19:00 under an Osaka Prefecture ordinance; their last entry is 18:00'
    _ekyk_dur = 'The official site says most people take about 2 hours'
    _ekyk_lug = ("Suitcases, carts and toys with wheels can't come in, nor can large bags over 120 cm in total length, width and height, "
                 'or over 70 cm on any side. Strollers are allowed if they are no more than 85 cm wide, pushed from behind, '
                 'and have wheel locks and a safety harness.')
    _ekyk_locker = ('The entrance building, before you go in, has lockers for ¥400 to ¥1,500 depending on size; inside the paid area '
                    'there are only small ¥400 lockers. Tempozan Marketplace next door has lockers in 4 places')
    _ekyk_pass = "The Osaka Amazing Pass can't be used at Kaiyukan"
    _ekyk_cpay = 'The ticket windows take credit cards (JCB, VISA, Mastercard, Diners, UnionPay), iD, PiTaPa, PayPay and Rakuten Pay'
    _ekyk_web = {
        'advance': 'sales open 30 days before your visit',
        'change': ('You can change the date and time slot twice, to slots already on sale in the same price band, '
                   'up to the day you originally booked'),
        'cancel': ('Cancel it yourself on your Webket member page up to the day of your visit, free of charge '
                   "(not once a receipt has been issued)"),
        'late': ("The official FAQ says that if you're running late, change your time slot on your Webket member page; "
                 "if the slot you want isn't available, you may have to wait"),
        'early': "You can't enter earlier than the time slot on your ticket",
        'login': 'You need to register and log in as a Webket member to buy',
        'pay': 'credit card or QR code payment',
    }
    _ekyk_kk = {
        'time': "The product page says Kaiyukan can't be entered before 15:00",
        'valid': "Valid on the booked date, within that day's opening hours",
        'cancel': "Marked as free cancellation, but the notes say bookings can't be changed or cancelled",
        'entry': ("Show the QR code on site and go straight in; you may be asked for your passport to check age, "
                  "and you can't enter if the ticket type doesn't match your age"),
    }
    _ekyk_acc = [
        ('Subway', 'About 5 minutes on foot from Exit 1 of Osakako Station on the Osaka Metro Chuo Line; walk toward the big Ferris wheel'),
        ('Bus', "Osaka City Bus to Tempozan Harbor Village (天保山ハーバービレッジ): route 88 from Osaka Station, or route 60 from Namba toward Tempozan"),
        ('From Kansai Airport', "Limousine buses run from Kansai Airport to 'Tempozan (Kaiyukan)'"),
        ('From Universal Studios Japan', 'The Captain Line shuttle boat runs from the Universal Studios side to Kaiyukan Nishi-hatoba (海遊館西はとば)'),
    ]

    def _ekyk_li(label, text):
        return f'<li><b>{html.escape(label)}</b>: {html.escape(text)}' + ('' if text.endswith('.') else '.') + '</li>'

    # 接下來 30 天的價格範圍（沿用中文段的 _kyk_p30／_kyk_30）
    if _kyk_p30:
        _ekyk_range = (f'¥{_kyk_p30[0]:,} to ¥{_kyk_p30[-1]:,} for adults over the next 30 days' if len(_kyk_p30) > 1
                       else f'¥{_kyk_p30[0]:,} for adults every day for the next 30 days')
        _ekyk_top_d = [d for d, v in _kyk_30 if _kyk_T[v[0]][0] == _kyk_p30[-1]]
        _ekyk_top = ((', most expensive on ' + ', '.join(_ekyk_md(d) for d in _ekyk_top_d[:6])
                      + (' and others' if len(_ekyk_top_d) > 6 else '')) if len(_kyk_p30) > 1 else '')
    else:
        _ekyk_range, _ekyk_top = '', ''
    _ekyk_unpub = (f'Prices and opening hours from {_ekyk_md(_kyk_until + datetime.timedelta(days=1), y=True)} '
                   "haven't been published on the official site yet.")

    _ekyk_mlines = []
    for (yy, mm), rows in _kyk_months.items():
        by = {}
        for d, v in rows:
            if v:
                by.setdefault(_kyk_T[v[0]][0], []).append(d.day)
        if not by:
            continue
        common = max(by, key=lambda p: len(by[p]))
        parts = [f'¥{p:,} (' + ('other days' if p == common else _EN_MON[mm - 1] + ' ' + _ekyk_span(by[p])) + ')' for p in sorted(by)]
        cl = [d.day for d, v in rows if v is None]
        _ekyk_mlines.append(f'<li><b>{_EN_MONTH[mm - 1]} {yy}</b>: ' + ', '.join(parts)
                            + (f'; <b>closed {_EN_MON[mm - 1]} {_ekyk_span(cl)}</b>' if cl else '') + '</li>')

    _ekyk_14 = ''.join(
        f'<tr><td class="nm"><b>{_ekyk_md(d, wd=True)}</b></td>'
        + (f'<td class="nm">¥{_kyk_T[v[0]][0]:,}</td><td class="nm">{_kyk_hm(v[1])}–{v[2]}</td>'
           f'<td class="nm">{v[3]}</td>' if v else '<td class="nm">Closed</td><td class="nm">–</td><td class="nm">–</td>')
        + '</tr>'
        for d, v in _kyk_days[:14])

    def _ekyk_rng(i):
        xs = sorted({v[i] for v in _kyk_T.values()})
        return f'¥{xs[0]:,}' + (f' to ¥{xs[-1]:,}' if len(xs) > 1 else '')

    _ekyk_hdr = '<tr><th>Adult price band</th>' + ''.join(f'<th>{html.escape(a)}</th>' for a in _ekyk_age) + '</tr>'
    _ekyk_tiers = ''.join(
        f'<tr><td class="nm"><b>¥{ps[0]:,} days</b></td>' + ''.join(f'<td class="nm">¥{p:,}</td>' for p in ps) + '</tr>'
        for k, ps in sorted(_kyk_T.items(), key=lambda kv: kv[1][0]))
    _ekyk_cl_txt = (' Closed on ' + ', '.join(_ekyk_md(d, wd=True, y=True) for d in _kyk_closed) + '.' if _kyk_closed else '')

    _ekyk_kkbox = adbox_tickets(
        [{'provider': 'kkday', 'id': KYK['kkday']['id'], 'url': f'https://www.kkday.com/en/product/{KYK["kkday"]["id"]}',
          'name': 'Osaka Aquarium Kaiyukan admission ticket', 'area': 'Tempozan, Osaka', 'note': 'Entry from 15:00'}],
        'en_osaka-kaiyukan', 'Kaiyukan tickets on KKday',
        'The KKday product page says entry is from 15:00 only; for a morning visit, buy the official e-ticket or at the door.',
        "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    _ekyk_faq = [
     ('Can I buy Kaiyukan tickets at the door?',
      'Yes. ' + _ekyk_counter + '. The official site recommends buying an e-ticket for a set date and time slot in advance, so entry goes more smoothly.'),
     ('Do I have to book Kaiyukan in advance?',
      "No; you can buy on the day at the window or on the official site. But " + _ekyk_slot[0].lower() + _ekyk_slot[1:]
      + ", so if you buy on the day you may have to wait for the next slot with space."),
     ('How much are Kaiyukan tickets?',
      'Prices change by date, and the official calendar shows the price for each day. '
      + (_ekyk_range[0].upper() + _ekyk_range[1:] + _ekyk_top + '. ' if _ekyk_range else '')
      + f'Across the dates published up to {_ekyk_md(_kyk_until, y=True)}, adults pay {_ekyk_rng(0)}, '
      f'elementary and junior high students {_ekyk_rng(1)}, and infants aged 3 and over {_ekyk_rng(2)}. ' + _ekyk_age_note),
     ("I bought an official e-ticket but I'm running late. What can I do?",
      _ekyk_web['late'] + '. ' + _ekyk_web['change'] + '. ' + _ekyk_web['early'] + '.'),
     ('Can I enter in the morning with a KKday ticket?',
      "Not according to the product page: it says Kaiyukan can't be entered before 15:00. For a morning or midday visit, "
      'buy the official e-ticket or buy at the door.'),
     ('The official site says only official tickets are valid. Can I use a KKday ticket?',
      _ekyk_official + ' The KKday page says you show the QR code and go straight in. '
      "If you don't want any doubt, use the official e-ticket."),
     ('Can I cancel?',
      f'Official e-ticket: {_ekyk_web["cancel"][0].lower() + _ekyk_web["cancel"][1:]}. KKday: {_ekyk_kk["cancel"][0].lower() + _ekyk_kk["cancel"][1:]}, '
      'so check the rules on the plan page before you book.'),
     ('Can I leave and come back in?', _ekyk_reentry),
     ('Can I bring a suitcase?', _ekyk_lug + ' ' + _ekyk_locker + '.'),
     ('Can I use the Osaka Amazing Pass?', 'No. ' + _ekyk_pass + '.'),
     ('What are the opening hours, and how long does a visit take?',
      'Opening time varies by day (mostly between 8:30 and 10:30), it usually closes at 20:00, and last entry is 1 hour before closing. '
      + _ekyk_night + '. ' + _ekyk_dur + '.' + _ekyk_cl_txt),
     ('How do I get to Kaiyukan?', ' '.join(t + '.' for _, t in _ekyk_acc)),
    ]
    _ekyk_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                           'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ekyk_faq]},
                          ensure_ascii=False)
    _ekyk_pass_en = EN_PAGES.get('/osaka/amazing-pass/')
    _ekyk_w = _ekyk_web

    write('en/osaka/kaiyukan/index.html',
      en_head('Osaka Aquarium Kaiyukan Tickets: Can You Buy at the Door? Daily Prices, Official E-tickets, Being Late',
              "Kaiyukan's ticket windows sell same-day tickets only, with a cap per time slot, and prices change daily. "
              "Updated daily: the official daily prices and opening hours, how to change or cancel an official e-ticket, "
              'why KKday tickets are for entry from 15:00, luggage rules and how to get there.',
              '/osaka/kaiyukan/', '<script type="application/ld+json">' + _ekyk_ld + '</script>')
      + en_topnav('/osaka/kaiyukan/')
      + '<h1>Osaka Aquarium Kaiyukan tickets: can you buy them at the door?</h1>'
      + '<p class="lede">Osaka Aquarium Kaiyukan (海遊館) is at Tempozan, by Osaka Port. Prices, opening hours and rules below are from '
        f'the official Kaiyukan site and the Webket ticket page it links to, checked on {KYK["checked"]}. Prices update daily.</p>'
      + '<div class="tldr"><ul>'
        "<li><b>Yes, you can buy at the door</b>: the windows sell same-day tickets only, each time slot has a cap, "
        'and on weekends and holidays you may wait a long time. Buying online first lets you pick your slot.</li>'
        + (f'<li><b>Prices change daily</b>: {_ekyk_range}{_ekyk_top}.</li>' if _ekyk_range else '')
        + '<li><b>KKday tickets are for entry from 15:00</b>, according to the product page. For a morning visit, '
          'buy the official e-ticket or at the door.</li>'
          "<li><b>Official e-tickets can be changed and cancelled</b>: if you're running late, change your slot yourself "
          '(twice at most, same price band), and cancel free up to the day of your visit.</li>'
          "<li><b>No suitcases inside</b>: there are lockers outside the entrance.</li>"
        + (f'<li><b>Closed on {", ".join(_ekyk_md(d) for d in _kyk_closed)}</b>: the official site says it closes for 2 days every January.</li>'
           if _kyk_closed else '')
        + '</ul></div>'
      + '<h2>Ticket prices: they change daily</h2>'
      + "<p class=\"lede\">Kaiyukan uses dynamic pricing, and each day's price is shown on the official calendar. "
        'The dates published so far use these price bands:</p>'
      + '<div class="tw"><table>' + _ekyk_hdr + _ekyk_tiers + '</table></div>'
      + ('<p class="lede">Adult prices by month:</p><ul class="lede">' + ''.join(_ekyk_mlines) + '</ul>' if _ekyk_mlines else '')
      + f'<p class="disc">{html.escape(_ekyk_age_note)} {_ekyk_unpub} Prices include tax; the official calendar is what counts.</p>'
      + ('<details class="faq"><summary>Prices and opening hours for the next 14 days</summary><div>'
         '<div class="tw narrow"><table><tr><th>Date</th><th>Adult</th><th>Open</th><th>Last entry</th></tr>'
         + _ekyk_14 + '</table></div></div></details>' if _ekyk_14 else '')
      + '<h2>At the door, official e-ticket or KKday</h2>'
      + '<div class="tw"><table><tr><th>Where you buy</th><th>When you can enter</th><th>Cancelling and changing</th><th>Getting in</th></tr>'
        '<tr><td class="nm"><b>Ticket window</b></td><td class="nm">Any slot with space left that day</td><td class="nm">–</td>'
        '<td class="nm">Enter in the slot on your ticket</td></tr>'
        f'<tr><td class="nm"><b>Official e-ticket</b></td><td class="nm">Any slot on sale ({html.escape(_ekyk_w["advance"])})</td>'
        f'<td class="nm">{html.escape(_ekyk_w["cancel"])}; {html.escape(_ekyk_w["change"][0].lower() + _ekyk_w["change"][1:])}</td>'
        '<td class="nm">Show the QR code on your phone</td></tr>'
        f'<tr><td class="nm"><b>KKday</b></td><td class="nm">{html.escape(_ekyk_kk["time"])}</td>'
        f'<td class="nm">{html.escape(_ekyk_kk["cancel"])}</td><td class="nm">{html.escape(_ekyk_kk["entry"])}</td></tr>'
        '</table></div>'
      + f'<p class="disc">{html.escape(_ekyk_official)} KKday\'s cancellation rules are worded inconsistently on the same page; '
        "the rules on the plan page when you book are what count. "
        f'{html.escape(_ekyk_w["login"])} the official e-ticket; payment is by {html.escape(_ekyk_w["pay"])}.</p>'
      + '<h2>Where to buy</h2>'
      + f'<a class="cta" href="{html.escape(KYK["src_web"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🎫</span><span class="ct"><b>Official Kaiyukan e-tickets (Webket)</b>'
        '<s>Any time slot, changeable, free cancellation up to the day; in Japanese</s></span><span class="ca">→</span></a>'
      + _ekyk_kkbox
      + "<p class=\"disc\">This site earns nothing from the official e-ticket site. KKday's prices and plans are as shown on KKday.</p>"
      + '<h2>Before you go</h2>'
      + '<ul class="lede">'
        + _ekyk_li('Time slots', _ekyk_slot + '; ' + _ekyk_w['early'][0].lower() + _ekyk_w['early'][1:])
        + _ekyk_li('Re-entry', _ekyk_reentry)
        + _ekyk_li('Luggage', _ekyk_lug)
        + _ekyk_li('Lockers', _ekyk_locker)
        + _ekyk_li('Going at night', _ekyk_night + ", which fits KKday's from-15:00 tickets")
        + _ekyk_li('Children on their own', _ekyk_kids)
        + _ekyk_li('Paying at the window', _ekyk_cpay)
        + _ekyk_li('How long to allow', _ekyk_dur)
        + _ekyk_li('Osaka Amazing Pass', _ekyk_pass)
        + (f'<li>See <a href="{U(_ekyk_pass_en)}">what the Osaka Amazing Pass covers</a>.</li>' if _ekyk_pass_en else '')
        + '</ul>'
      + '<h2>Getting there</h2>'
      + '<ul class="lede">' + ''.join(_ekyk_li(a, b) for a, b in _ekyk_acc) + '</ul>'
      + faq_visible(_ekyk_faq, 'FAQ')
      + '<p class="disc">Prices, opening hours and rules are as stated by the official Kaiyukan site; this summary may miss something. '
        'This page is a summary of public information and has no connection with Kaiyukan.</p>'
      + en_foot(True))
    pages.append(('/en/osaka/kaiyukan/', 0.6))
