# page: /nagoya/nabana-no-sato/ | Nabana no Sato illuminations: tickets, Christmas and getting there from Nagoya | Tickets and attractions
# 名花之里英文版。資料同 nabana.json；今天的票價、未來 7 天點燈與營業時間、聖誕期間是否顯示，沿用中文段的
# _nb_hours／_nb_light／_nb_p_now／_nb_xm_on 等（今天與未來 7 天自己重算）。
# _ENB_OF 是翻譯當時 nabana.json（不含 checked、klook 與底線開頭的註記）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 英文頁不放台幣、Klook 與機票；KKday 只放中文段本來就有的 136896（名古屋出發一日遊，英文商品頁）。
if os.path.exists('nabana.json') and '_nb_hours' in globals():
    # gen.py 後段的職棒區段（npb.json）也用 NB、_nb_today、_nb_days、_nb_kk 這幾個名字，跑到這裡時已被蓋掉，
    # 所以資料自己重讀、這幾個自己重算；中文段的 _nb_period 讀全域 NB，也不能用
    _ENB = json.load(open('nabana.json', encoding='utf-8'))
    _enb_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _enb_kkd = _ENB['kkday']
    _enb_days = []
    if _enb_today <= _nb_until:
        _enb_d0 = max(_enb_today, _nb_from)
        for _enb_i in range(7):
            _enb_dd = _enb_d0 + datetime.timedelta(days=_enb_i)
            if _enb_dd > _nb_until:
                break
            _enb_days.append(_enb_dd)
    _ENB_OF = '2523c2b2'
    _enb_src = {k: v for k, v in _ENB.items() if k not in ('checked', 'klook') and not k.startswith('_')}
    _enb_h = hashlib.sha1(json.dumps(_enb_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _enb_h != _ENB_OF:
        _en_todo.append(f'名花之里：nabana.json 改過（新雜湊 {_enb_h}），對照英文更新後改 _ENB_OF')

    _enb_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _enb_md(d, wd=False, y=False):
        return ((f'{_enb_wd[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}'
                + (f', {d.year}' if y else ''))

    def _enb_li(label, text):
        return f'<li><b>{html.escape(label)}</b>: {html.escape(text)}' + ('' if text.endswith('.') else '.') + '</li>'

    def _enb_lc(s):
        return s[0].lower() + s[1:]

    def _enb_hm(s):
        return s.replace('～', '–')

    def _enb_period(d):
        for p in _ENB['periods']:
            if _nb_D(p['from']) <= d <= _nb_D(p['until']):
                return p
        return None

    def _enb_prange(p):
        a, b = _nb_D(p['from']), _nb_D(p['until'])
        return f'{_enb_md(a, y=a.year != b.year and a.year != _enb_today.year)} to {_enb_md(b, y=b.year != _enb_today.year)}'

    _enb_incl = 'entry, one ¥1,000 voucher (kinken, 金券) to spend inside, and entry to the Begonia Garden (ベゴニアガーデン)'
    _enb_conv_rule = ('Sold at FamilyMart (as a JTB leisure ticket) and 7-Eleven (7 Ticket), including on the day for same-day use; '
                      "each period's tickets are sold until 19:00 on the last day of that period")
    _enb_conv_entry = 'Show the ticket printed at the convenience store at the village entry gate and walk in; no exchange needed'
    _enb_door_wait = "The official site warns that if you haven't bought in advance, getting a ticket at the window may take 30 minutes or more"
    _enb_door_pay = 'The windows take credit cards, QR code payments and e-money'
    _enb_no_refund = "Tickets can't be changed to another type or refunded"
    _enb_kids = 'Elementary school age and under are free with an adult'
    _enb_rain = 'It stays open and lit in the rain'
    _enb_coupon = ('Vouchers can be used at the restaurants and shops inside, but not at some places such as ticket machines; '
                   'the expiry depends on the ticket and is printed on it')
    _enb_light_note = ('Lighting times follow sunset. The table shows the approximate time the main illuminations come on; '
                       'some paths light up a little earlier')
    _enb_last = 'Entry closes 30 minutes before closing time'
    _enb_xm = {
        'rule': ("On these three days only date-specific tickets are accepted: regular tickets, member benefits and the usual discounts can't be used, "
                 "and it doesn't open before 15:00"),
        'sale': 'Limited and first come first served until sold out, sold until 1 hour before closing on the day; any left over are sold on site',
        'free': "People with a booking that day at a designated restaurant, or staying at an official hotel, don't need one",
        'asoview': 'the official site says e-tickets (Asoview) are being prepared',
    }
    _enb_visit = {
        'arrive': ('The official site suggests people driving arrive by 16:00 on weekdays and 15:00 on weekends and holidays, '
                   'then eat, soak in a hot spring or see the Begonia Garden while waiting for the lights'),
        'leave': ('For the way back it suggests leaving after 19:00 on weekdays and 20:00 on weekends and holidays, to avoid the busiest time '
                  '(it notes this may not help on extremely crowded days)'),
    }
    _enb_begonia = 'Free with your entry ticket, with a light and sound show after the lights come on'
    _ENB_SEASON = {
        '紅葉點燈': ('Autumn leaves illumination', 'late November to late December'),
        '河津櫻、垂枝梅點燈': ('Kawazu cherry blossom and weeping plum illumination', 'late February to late March'),
        '鬱金香點燈': ('Tulip illumination', 'late March to late April'),
        '粉蝶花': ('Nemophila', 'late April to mid-May, lit up along with the illuminations'),
    }
    _enb_season = ''
    for n, t in _ENB['seasonal']:
        e = _ENB_SEASON.get(n)
        if not e:
            _en_todo.append(f'名花之里：季節項目「{n}」沒有英文')
            continue
        _enb_season += _enb_li(e[0], e[1])
    _enb_rest = ('Book a set meal in advance at one of the 4 restaurants inside (Italian Mugi, Western-style Marseille, Japanese Hisui, Chinese Tosen), '
                 'give your booking name at the village entry gate on the day, and you get in free without a ticket (no voucher). '
                 "Same-day bookings aren't taken; if you've booked, don't buy a ticket as well, since tickets can't be refunded")
    _enb_hotels = 'Guests at the official hotels (Hotel Hanamizuki, Garden Hotel Olive, Hotel Nagashima) get in free on their check-in day and the next day'
    _enb_kt = {
        'what': 'a Kintetsu train return, a return bus between Kintetsu-Nagashima Station and Nabana no Sato, an entry ticket and one ¥1,000 voucher',
        'where': 'Sold at the limited express ticket windows at major Kintetsu stations',
        'when': 'from a month before up to the day of travel, choosing your travel date',
        'valid': 'valid for 2 consecutive days from the chosen travel date',
        'no_xmas': 'not sold for trips starting Dec 23 to 25',
        'limited_express': 'limited express tickets not included',
        'refund': 'refundable only within validity and if completely unused, with a ¥180 fee',
        'A_dates': 'trips starting Oct 17 to Nov 21, or Mar 1 to Jun 1',
        'B_dates': 'trips starting Nov 21 to Dec 23, or Dec 26 to Mar 1 (except the closing days, Jan 6 and 7)',
    }
    _ENB_KT_ST = {'近鐵名古屋': 'Kintetsu-Nagoya', '大阪難波': 'Osaka-Namba', '京都': 'Kyoto', '近鐵奈良': 'Kintetsu-Nara'}
    _enb_kt_rows = ''
    for n, a, b, s in _nb_kt['rows']:
        if n not in _ENB_KT_ST:
            _en_todo.append(f'名花之里：近鐵套票出發站「{n}」沒有英文')
            continue
        _enb_kt_rows += (f'<tr><td class="nm"><b>{_ENB_KT_ST[n]}</b></td><td class="nm">¥{a:,}</td><td class="nm">¥{b:,}</td>'
                         f'<td class="nm">¥{s:,}</td></tr>')
    _enb_bk = {
        'time': 'about 10 minutes',
        'freq': '1 to 3 buses an hour',
        'first': 'from Kintetsu-Nagashima Station from 9:50 on weekdays and 9:53 on weekends and holidays',
        'last': ('The last bus from Nabana no Sato back to Kintetsu-Nagashima Station follows closing time: 21:10 on days it closes at 21:00, '
                 '22:00 when it closes at 22:00, and 23:00 when it closes at 23:00'),
        'ic': "Japan's nationwide transport IC cards are accepted",
        'kuwana': ("During the illumination season the route bus from Kuwana Station to Nabana no Sato doesn't run at all; "
                   'take the bus from Kintetsu-Nagashima Station'),
    }
    _enb_tr = {
        'semi': 'Kintetsu-Nagoya to Kintetsu-Nagashima takes about 25 minutes by semi-express, weekdays too; semi-express and local trains stop at Kintetsu-Nagashima',
        'express': 'On weekends and holidays from Oct 31 to Jan 11 and on Dec 23 to 25, some express trains make an extra stop at Kintetsu-Nagashima, about 17 minutes',
        'transfer': ("Other express trains don't stop at Kintetsu-Nagashima, so from Nagoya change at Kintetsu-Yatomi; "
                     "limited expresses don't stop"),
    }
    _enb_bm = {
        'where': 'Meitetsu Bus Center, 4th floor, platform 22; buy tickets at the 3rd-floor ticket office',
        'time_to': 'about 35 minutes',
        'time_back': 'about 40 minutes',
        'ic': 'manaca, Suica, ICOCA and other transport IC cards are accepted, but there\'s no return discount when you pay by card',
        'no_adv': 'no advance sales',
    }
    _enb_kk = {
        'route': ('From Nagoya: Nagashima outlet mall plus Nabana no Sato. Meet at the Gold Clock at JR Nagoya Station at 12:00, '
                  'back at Nagoya Station around 21:00'),
        'ticket': 'Includes Nabana no Sato entry',
        'cancel': 'Free cancellation up to 3 days before; 30% fee 2 days before, 40% 1 day before; no cancellation on the day',
        'min': 'Minimum 8 people',
    }

    _enb_xm_rng = f'{_enb_md(_nb_xdates[0])} to {_enb_md(_nb_xdates[-1])}'
    _enb_bm_fd = _nb_bm_fd
    _enb_bm_fare = (f'¥{_nb_bm["fare_new"][0]:,} one way, ¥{_nb_bm["rt_new"]:,} return for adults' if _nb_bm_new else
                    f'¥{_nb_bm["fare_old"][0]:,} one way, ¥{_nb_bm["rt_old"]:,} return for adults; from {_enb_md(_enb_bm_fd)}, '
                    f'¥{_nb_bm["fare_new"][0]:,} one way and ¥{_nb_bm["rt_new"]:,} return')

    if not _nb_in:
        _enb_now = (f'This season starts on {_enb_md(_nb_from, y=True)}' if _enb_today < _nb_from
                    else "This season has ended; the official site will announce next season's dates")
    elif _enb_today in _nb_xdates:
        _enb_now = f'Today is a Christmas special opening day: date-specific tickets only, ¥{_nb_xm["price"]:,}'
    elif _enb_today in _nb_closed:
        _enb_now = 'Closed today'
    elif _nb_p_now:
        _enb_now = (f'Today ({_enb_md(_enb_today, wd=True)}): ¥{_nb_p_now["conv"]:,} at a convenience store in advance, ¥{_nb_p_now["door"]:,} at the window; '
                    f'this price runs until {_enb_md(_nb_D(_nb_p_now["until"]))}')
    else:
        _enb_now = ''

    def _enb_row(d):
        hrs = _nb_hours(d)
        if hrs == '休園':
            return (f'<tr><td class="nm"><b>{_enb_md(d, wd=True)}</b></td><td class="nm">Closed</td>'
                    '<td class="nm">–</td><td class="nm">Closed</td></tr>')
        if d in _nb_xdates:
            price = f'Date-specific ticket ¥{_nb_xm["price"]:,}'
        else:
            p = _enb_period(d)
            price = f'Store ¥{p["conv"]:,}<br><small style="color:var(--dim)">Window ¥{p["door"]:,}</small>'
        hrs_txt = _enb_hm(hrs) if hrs else 'Not yet on the official calendar'
        return (f'<tr><td class="nm"><b>{_enb_md(d, wd=True)}</b></td><td class="nm">{price}</td>'
                f'<td class="nm">About {_nb_light(d)}</td><td class="nm">{hrs_txt}</td></tr>')

    _enb_kkbox = adbox_tickets(
        [{'provider': 'kkday', 'id': _enb_kkd['id'], 'url': f'https://www.kkday.com/en/product/{_enb_kkd["id"]}',
          'name': 'Nagashima outlet and Nabana no Sato day trip', 'area': 'From Nagoya', 'note': 'Entry included'}],
        'en_nagoya-nabana-no-sato', 'Day trip from Nagoya on KKday',
        'The KKday tour page lists Nabana no Sato entry as included; check what\'s included on any tour before you book.',
        "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    _enb_chk = _nb_D(_ENB['checked'])
    _enb_faq = [
     ('How much are Nabana no Sato tickets?',
      'It depends on the date, in four periods: '
      + '; '.join(f'{_enb_prange(p)}, ¥{p["conv"]:,} at a convenience store in advance or ¥{p["door"]:,} at the window' for p in _ENB['periods'])
      + f'. For the Christmas special opening, {_enb_xm_rng}, there are date-specific tickets at ¥{_nb_xm["price"]:,}. {_enb_kids}.'),
     ("What's included in the ticket?",
      f'{_enb_incl[0].upper() + _enb_incl[1:]}. The Christmas date-specific ticket comes with a ¥{_nb_xm["coupon"]:,} voucher. {_enb_coupon}.'),
     ('Do I need to buy in advance? Can I buy at the gate?',
      f'You can buy at the window, but except from March to May it costs ¥200 more than at a convenience store, and {_enb_lc(_enb_door_wait)}. '
      f'{_enb_conv_rule}. {_enb_conv_entry}.'),
     (f'Can I go at Christmas ({_enb_xm_rng})?',
      f'Yes, but {_enb_lc(_enb_xm["rule"])}. Date-specific tickets cost ¥{_nb_xm["price"]:,}. {_enb_xm["sale"]}. {_enb_xm["free"]}.'),
     ('What time do the lights come on, and how late is it open?',
      f'Lighting follows sunset: about {_nb_lt[0][1]} on {_enb_md(_nb_lt[0][0])}, earliest around 17:00 in November and December, '
      f'and as late as {_nb_lt[-1][1]} in late May. Open {_enb_hm(_nb_h["weekday"])} on weekdays and {_enb_hm(_nb_h["holiday"])} on weekends and holidays; '
      f'{_enb_lc(_enb_last)}. {_enb_rain}.'),
     ('How do I get there from Nagoya?',
      f'Take Kintetsu to Kintetsu-Nagashima Station (about 25 minutes by semi-express), then the direct bus, {_enb_bk["time"]}, ¥{_nb_bk["fare"][0]}. '
      f'Or take the direct bus from Meitetsu Bus Center, {_enb_bm["time_to"]}, {_enb_bm_fare}. The last direct bus back to Nagoya leaves at '
      f'{_nb_bm["last_back"]}, so if you stay until closing, go back by Kintetsu.'),
     ('Do day tours include the entry ticket?',
      "Not always; check what's included on each tour. When this site checked on "
      f'{_enb_md(_enb_chk, y=True)}, the KKday tour from Nagoya (no. {_enb_kkd["id"]}) included Nabana no Sato entry, but not every tour does.'),
     ('Is there a way to get in free?', f'Two: {_enb_lc(_enb_rest)}. {_enb_hotels}.'),
    ]
    _enb_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _enb_faq]},
                         ensure_ascii=False)

    _enb_xmas_sec = ''
    if _nb_xm_on:
        _enb_xmas_sec = (
            f'<h2>Christmas special opening, {_enb_xm_rng}</h2><ul class="lede">'
            + _enb_li('Rules', _enb_xm['rule'])
            + _enb_li('Opening hours', ', '.join(f'{_enb_md(_nb_D(d))} {_enb_hm(h)}' for d, h in _nb_xm['hours'].items()))
            + _enb_li('Date-specific ticket', f'¥{_nb_xm["price"]:,}, including entry, a ¥{_nb_xm["coupon"]:,} voucher (valid until '
                      f'{_enb_md(_nb_D(_nb_xm["coupon_until"]), y=True)}) and the Begonia Garden')
            + _enb_li('How to buy', f'From 0:00 on {_enb_md(_nb_D(_nb_xm["sale_from"]))} at FamilyMart (JTB product number '
                      + ' / '.join(_nb_xm['fami']) + f', by date) or 7-Eleven (code {_nb_xm["seven"]}); {_enb_xm["asoview"]}')
            + _enb_li('If sold out', _enb_xm['sale'])
            + _enb_li("Who doesn't need one", _enb_xm['free'])
            + '</ul>')

    write('en/nagoya/nabana-no-sato/index.html',
      en_head(f'Nabana no Sato Illumination Tickets: ¥{_nb_conv_lo:,}–{_nb_conv_hi:,} at Convenience Stores, Christmas Tickets, Getting There from Nagoya',
              f'The Nabana no Sato winter illuminations run from {_enb_md(_nb_from, y=True)} to {_enb_md(_nb_until, y=True)}, '
              f'with tickets at ¥{_nb_conv_lo:,} to ¥{_nb_conv_hi:,} depending on the date. Updated daily: official prices, buying at convenience stores, '
              'Christmas date-specific tickets, lighting times, and getting there from Nagoya by Kintetsu or direct bus.',
              '/nagoya/nabana-no-sato/', '<script type="application/ld+json">' + _enb_ld + '</script>')
      + en_topnav('/nagoya/nabana-no-sato/')
      + '<h1>Nabana no Sato illuminations: how to buy tickets</h1>'
      + '<p class="lede">Nabana no Sato (なばなの里) is a flower park in Nagashima, Kuwana, Mie Prefecture, 30 to 40 minutes from Nagoya, '
        'best known for its winter illuminations. Prices and times below are from the official Nabana no Sato site, '
        f'checked on {_ENB["checked"]}. Dates update daily.</p>'
      + '<div class="tldr"><ul>'
        + (f'<li><b>{html.escape(_enb_now)}</b>.</li>' if _enb_now else '')
        + '<li><b>¥200 cheaper at a convenience store than at the window</b> (same price March to May). Buying at FamilyMart or 7-Eleven on the day counts too; '
          'show the printout at the gate.</li>'
        + (f'<li><b>{_enb_xm_rng}: date-specific tickets only</b>, ¥{_nb_xm["price"]:,}, limited'
           + ('; on sale now' if _nb_xm_open else f'; on sale from 0:00 on {_enb_md(_nb_D(_nb_xm["sale_from"]))}') + '.</li>'
           if _nb_xm_on else '')
        + '<li><b>The ticket includes a ¥1,000 voucher</b> for food and shopping inside.</li>'
        + f'<li><b>The last direct bus to Nagoya leaves at {_nb_bm["last_back"]}</b>, before closing; if you stay later, go back by Kintetsu.</li>'
        + "<li><b>Not every day tour includes entry</b>: the KKday tour does, but check what's included before you book any tour.</li>"
        '</ul></div>'
      + (('<h2>Prices and lighting times for the next few days</h2>'
          '<div class="tw"><table><tr><th>Date</th><th>Price (adult)</th><th>Lights on</th><th>Open</th></tr>'
          + ''.join(_enb_row(d) for d in _enb_days)
          + '</table></div>'
          + f'<p class="disc">{html.escape(_enb_light_note)}. {html.escape(_enb_last)}. {html.escape(_enb_kids)}.</p>') if _enb_days else '')
      + '<h2>Prices</h2>'
      + '<div class="tw"><table><tr><th>Visit date</th><th>Convenience store, in advance</th><th>Window</th></tr>'
        + ''.join(f'<tr><td class="nm"><b>{_enb_prange(p)}</b></td><td class="nm">¥{p["conv"]:,}</td>'
                  f'<td class="nm">¥{p["door"]:,}</td></tr>' for p in _ENB['periods'])
        + f'<tr><td class="nm"><b>{_enb_xm_rng}</b><br><small>Christmas special opening</small></td>'
          f'<td class="nm">Date-specific ticket ¥{_nb_xm["price"]:,}</td>'
          f'<td class="nm">Only if any are left, ¥{_nb_xm["price"]:,}</td></tr>'
        + '</table></div>'
      + f'<p class="disc">The price includes {html.escape(_enb_incl)}; the Christmas date-specific ticket comes with a ¥{_nb_xm["coupon"]:,} voucher. '
        f'{html.escape(_enb_kids)}. {html.escape(_enb_no_refund)}. Closed on '
        + ' and '.join(_enb_md(_nb_D(x), y=(i == len(_ENB['closed']) - 1)) for i, x in enumerate(_ENB['closed'])) + '.</p>'
      + '<h2>How to buy tickets</h2><ul class="lede">'
        + _enb_li('Convenience stores', f'{_enb_conv_rule}; {_enb_lc(_enb_conv_entry)}')
        + _enb_li('At the window', f'{_enb_door_wait}; {_enb_lc(_enb_door_pay)}')
        + _enb_li('Vouchers', _enb_coupon)
        + _enb_li('Free entry with a restaurant booking', _enb_rest)
        + _enb_li('Staying at an official hotel', _enb_hotels)
        + '</ul>'
      + '<div class="tw"><table><tr><th>Visit date</th><th>FamilyMart (JTB product number)</th><th>7-Eleven (7 Ticket code)</th><th>Voucher valid until</th></tr>'
        + ''.join(f'<tr><td class="nm"><b>{_enb_prange(p)}</b></td><td class="nm">{p["fami"]}</td>'
                  f'<td class="nm">{p["seven"]}</td><td class="nm">{_enb_md(_nb_D(p["coupon_until"]), y=True)}</td></tr>'
                  for p in _ENB['periods'])
        + '</table></div>'
      + "<p class=\"disc\">Numbers and codes are from the official advance-ticket schedule page. Each period's tickets are sold only during that period, "
        'until 19:00 on its last day.</p>'
      + _enb_xmas_sec
      + '<h2>Getting there from Nagoya</h2>'
      + '<div class="tw"><table><tr><th>Route</th><th>Time</th><th>Fare (adult)</th><th>Note</th></tr>'
        f'<tr><td class="nm"><b>Kintetsu + direct bus</b><br><small>Kintetsu-Nagoya → Kintetsu-Nagashima → Nabana no Sato</small></td>'
        f'<td class="nm">About 25 minutes by train + bus {html.escape(_enb_bk["time"])}</td>'
        f'<td class="nm">Bus ¥{_nb_bk["fare"][0]} one way (train extra)</td>'
        '<td class="nm">Last bus follows closing time</td></tr>'
        f'<tr><td class="nm"><b>Direct bus from Meitetsu Bus Center</b></td><td class="nm">There {html.escape(_enb_bm["time_to"])}, back {html.escape(_enb_bm["time_back"])}</td>'
        f'<td class="nm">{html.escape(_enb_bm_fare)}</td>'
        f'<td class="nm">Last bus to Nagoya {_nb_bm["last_back"]}</td></tr>'
        f'<tr><td class="nm"><b>Kintetsu package ticket</b><br><small>Train + bus + entry + voucher</small></td>'
        f'<td class="nm">About 25 minutes by train + bus {html.escape(_enb_bk["time"])}</td>'
        f'<td class="nm">From Kintetsu-Nagoya ¥{_nb_kt["rows"][0][1]:,} to ¥{_nb_kt["rows"][0][2]:,}</td>'
        f'<td class="nm">¥{_nb_kt["rows"][0][3]} less than buying separately</td></tr>'
        '</table></div>'
      + '<ul class="lede">'
        + _enb_li('Kintetsu', f'{_enb_tr["semi"]}; {_enb_lc(_enb_tr["express"])}; {_enb_lc(_enb_tr["transfer"])}')
        + _enb_li('Bus from Kintetsu-Nagashima', f'{_enb_bk["freq"]}, {_enb_bk["first"]}; {_enb_lc(_enb_bk["last"])}; '
                  f'children ¥{_nb_bk["fare"][1]}; {_enb_bk["ic"]}')
        + _enb_li('Kuwana Station', _enb_bk['kuwana'])
        + _enb_li('Meitetsu direct bus', f'{_enb_bm["where"]}; {_enb_bm["ic"]}; {_enb_bm["no_adv"]}')
        + _enb_li('When to arrive', f'{_enb_visit["arrive"]}; {_enb_lc(_enb_visit["leave"])}')
        + '</ul>'
      + '<h3>Kintetsu package ticket (adult)</h3>'
      + '<div class="tw"><table><tr><th>From</th><th>Period A</th><th>Period B</th><th>Saving vs buying separately</th></tr>'
        + _enb_kt_rows + '</table></div>'
      + f'<p class="disc">Period A: {html.escape(_enb_kt["A_dates"])}; Period B: {html.escape(_enb_kt["B_dates"])}. '
        f'It combines {html.escape(_enb_kt["what"])}. {html.escape(_enb_kt["where"])}, {html.escape(_enb_kt["when"])}; '
        f'{html.escape(_enb_kt["valid"])}; {html.escape(_enb_kt["no_xmas"])}; {html.escape(_enb_kt["limited_express"])}; '
        f'{html.escape(_enb_kt["refund"])}.</p>'
      + '<h2>Day tour from Nagoya</h2>'
      + '<div class="tw"><table><tr><th>Tour</th><th>Route</th><th>Nabana no Sato entry</th><th>Cancelling</th></tr>'
        f'<tr><td class="nm"><b>KKday {_enb_kkd["id"]}</b></td><td class="nm">{html.escape(_enb_kk["route"])}</td>'
        f'<td class="nm"><b>{html.escape(_enb_kk["ticket"])}</b></td><td class="nm">{html.escape(_enb_kk["cancel"])}; {html.escape(_enb_lc(_enb_kk["min"]))}</td></tr>'
        '</table></div>'
      + "<p class=\"disc\">The tour visits the Nagashima outlet mall before the illuminations. If you compare it with a tour that doesn't include entry, "
        "add that day's ticket price. Prices, plans and inclusions can change at any time; the booking page is what counts.</p>"
      + _enb_kkbox
      + f'<a class="cta" href="{html.escape(_ENB["src_fee"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🎫</span><span class="ct"><b>Official Nabana no Sato prices page</b>'
        '<s>In Japanese; explains convenience-store tickets</s></span><span class="ca">→</span></a>'
      + "<p class=\"disc\">This site earns nothing from the official site. KKday's prices and plans are as shown on KKday.</p>"
      + '<h2>What else to see inside</h2><ul class="lede">'
        + _enb_li('Begonia Garden', _enb_begonia)
        + _enb_season
        + '</ul>'
      + faq_visible(_enb_faq, 'FAQ')
      + '<p class="disc">Prices, times and rules are as stated by the official Nabana no Sato site; this summary may miss something. '
        'This page is a summary of public information and has no connection with Nabana no Sato.</p>'
      + en_foot(True))
    pages.append(('/en/nagoya/nabana-no-sato/', 0.6))
