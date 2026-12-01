# page: /ishigaki/ferry/ | Ishigaki island ferries: fares, timetables and cancellations | Trains and getting around
# 石垣島離島船票英文版。資料同 ishigaki-ferry.json；票價、時刻、時刻表有效期、周遊券都直接讀 json 當場算，
# 只有中文說明文字在這個檔翻成英文（_EIF 以 json 欄位名對應、_EIF_RT 以航線 id 對應）。
# _EIF_OF 是翻譯當時 ishigaki-ferry.json（不含 _ 開頭、checked、src、products 的 Klook）的雜湊。
# 英文頁不放台幣、飛石垣的虎航票價、Klook 套票、刷卡回饋與台灣向的互連；KKday 38531 是中文頁本來就放的西表島一日遊。
if 'ISF' in globals():
    _EIF_OF = '8037d702'
    _eif_src = {k: v for k, v in ISF.items() if not k.startswith('_') and k not in ('checked', 'src', 'products')}
    _eif_src['kkday'] = ISF['products']['kkday']
    _eif_h = hashlib.sha1(json.dumps(_eif_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eif_h != _EIF_OF:
        _en_todo.append(f'石垣島船票：ishigaki-ferry.json 改過（新雜湊 {_eif_h}），對照 en_pages/ishigaki-ferry.py 更新英文後改 _EIF_OF')

    _EIF_RT = {
     'taketomi': ('Taketomi', "Anei's 14:50 from Taketomi is the boat that leaves Ohara at 14:00 and calls at Taketomi on its way back to Ishigaki"),
     'ohara': ('Iriomote (Ohara port)', 'Anei also runs a boat leaving Ishigaki at 7:30 and Ohara at 8:30, but only when the Uehara route is cancelled'),
     'uehara': ('Iriomote (Uehara port)', 'Some boats call at Hatoma, which stretches the trip to 70 to 80 minutes; often cancelled in winter'),
     'kohama': ('Kohama', None),
     'kuroshima': ('Kuroshima', None),
     'hatoma': ('Hatoma', 'The Hatoma route goes via Uehara, so when Uehara is cancelled, Hatoma is too'),
     'hateruma': ('Hateruma', ('Only Anei runs boats. The route crosses open sea, and the company says all sailings are sometimes cancelled for several days '
                               'in a row. When the larger ship Paijima 2 (ぱいじま2) is used, it takes 90 to 100 minutes')),
    }
    _EIF = {
     'surcharge': ("Both companies' fares include the fuel surcharge, at level 4 since Apr 1, 2026. Before that, one way to Taketomi was ¥880 (level 3) "
                   'or ¥790 (level 2), which are the prices most older articles online give'),
     'ages': ('Adults are junior high school age and older, and children are elementary school age; each adult can bring one preschool child free, '
              'and from the second child you buy a child ticket'),
     'seats': 'All seats are unreserved',
     'no_common': ('The shared ticket valid on both companies ended on Sep 30, 2020, so you can only ride the company you bought from, '
                   'including on the return leg of a round-trip ticket'),
     'ykf_price': ('An online one-way ticket is half the round-trip fare, so even one way you get the round-trip discount; online and counter tickets '
                   "can't be combined into a round trip"),
     'ykf_pay': 'card only',
     'ykf_use': "on the day you don't need to go to the counter; go straight to boarding gates 3 and 4",
     'ykf_soldout': ("Online sales have a cap; the company says sold out online doesn't mean the boat is full, and you can buy at the counter on the day"),
     'ykf_cancel': ('Free to cancel yourself on the website up to the day before; on the day you have to phone, and if you neither travel nor cancel '
                    'you pay 100%'),
     'ykf_uehara': ("When the Uehara route is cancelled, online Uehara tickets aren't cancelled automatically; cancel them yourself (by the day before) "
                    'or phone'),
     'anei_price': 'Booking on the official site is about 5% cheaper; the fuel surcharge isn\'t discounted',
     'anei_deadline': 'by 18:00 the day before, online or by phone',
     'anei_pay': 'prepaid by card',
     'anei_use': 'be at the boarding gate 10 minutes before departure and show the QR code on your member page',
     'anei_uehara': ('When the Uehara route is cancelled, prepaid Uehara tickets are cancelled and refunded automatically (not switched to Ohara); '
                     'to take the boat to Ohara you have to buy again at the counter'),
     'anei_hours': '6:00 to 19:00, every day',
     'anei_buy': "if the boat isn't full you can buy at the counter on the day, at least 15 minutes before departure",
     'ykf_buy': 'buying about 30 minutes before departure; boarding starts 15 minutes before',
     'anei_bag': "Anei's counter stores luggage: ¥500 for a large item, ¥300 for a small one",
     'pass_name': 'Island Hopping Pass (アイランドホッピングパス)',
     'pass_rule': ("Valid on consecutive days; sold only at Anei's counter at Ishigaki port; the fuel surcharge is paid separately for each trip; "
                   "exchange it for a ticket at the counter before each boat; Anei boats only; no refunds if boats are cancelled for weather or are full"),
     'ykf_pass_name': 'Kariyushi Pass (かりゆし周遊券)',
     'ykf_pass_status': 'is suspended because of rising fuel prices',
     'wx_rule': "Yaeyama Kanko's criteria are wind of 15 m/s or more, waves of 3 m or more, or visibility of 500 m or less",
     'wx_decide': ("Neither company publishes a fixed time for the decision; their websites show the status of each sailing that day and give notice "
                   'for the next day'),
     'wx_uehara': ("Uehara is on the north side of Iriomote and is often cancelled in winter when the north wind blows, as both companies point out. "
                   'When it is, you take the boat to Ohara and change to a connecting bus to Uehara'),
     'wx_uehara_ticket': 'With both companies you need a ticket to Uehara to get the bus voucher; a ticket to Ohara ends at Ohara',
     'ykf_bus_note': 'The boat to Ohara takes about 50 minutes and the bus about 60; the 9:00 and 15:30 boats have no connecting bus; seats are limited',
     'anei_bus_note': 'First come, first served, Anei passengers only',
     'wx_refund': ('If the company cancels, refunds are free of charge; if you decide not to travel, both companies\' terms charge a ¥200 fee'),
     'bags': 'Hand luggage up to 2 m in total dimensions and 30 kg; 2 pieces per person, up to 20 kg in total, free',
     'wet': 'Both companies refuse passengers in wet clothes, so change after snorkelling',
     'dream': ('Ishigakijima Dream Kanko only runs irregular boats for its own tours; the fare is part of the tour, and it sells no regular tickets'),
     'karry_name': 'Karry Kanko direct bus (カリー観光)',
     'karry_from_apt': '9:35, then :05 and :35 past each hour from 10:00 to 18:00, last 19:05',
     'karry_from_port': '8:40, then :10 and :40 past each hour from 9:00 to 17:00, last 18:10',
     'karry_pay': 'pay as you board, cash or contactless credit card',
     'azuma_name': 'Azuma Bus routes 4 and 10, airport line (東運輸)',
     'azuma_note': ('Route 4 runs about every 30 minutes, and the last bus from the airport that reaches the ferry terminal leaves at 19:00; route 10 runs '
                    '5 times a day. The former route 14 direct bus stopped on Oct 1'),
     'azuma_pay': 'cash or contactless credit card, no change given on board',
     'ap_stop': 'Buses leave from the left as you come out of the central exit of the domestic terminal; taxis are on the right',
     'ap_terminal': ("Both ferry companies' counters, the Taketomi Town Tourist Association, shops, coin lockers and ATMs (JA Bank, Seven Bank)"),
     'tk_walk': "From the port it's about 15 minutes on foot to the village and about 40 minutes to Kondoi Beach",
     'tk_bike': ('Maruhachi Rent-a-Cycle (丸八レンタサイクル): regular bikes ¥1,000 for 2 hours or ¥2,000 for 4 hours or more; e-bikes ¥1,600 for 2 hours or '
                 '¥3,200 for 4 hours or more; return by 17:00; there is a pick-up from the port'),
     'tk_bus': "Taketomi Kotsu's route bus is ¥300 a ride; you need to book unless you board at the port",
     'tk_buffalo': ("Nitta Kanko's water buffalo carts are currently closed (only its bike rental is open); the other operator, Taketomi Kanko Center, "
                    "doesn't publish prices, so check on site"),
     'tk_fee': ('¥300 per person (an island entry fee), paid voluntarily at the window at Ishigaki ferry terminal or Taketomi port, '
                'or by QR code next to shops'),
     'tk_tax': ("Taketomi Town has also set a ¥1,000 per person visitor tax (訪問税); the ordinance was published on Jun 13, 2025, but collection hasn't "
                'started yet, with the aim of starting within fiscal 2026'),
     'ir_bus': ("Iriomote Kotsu's route bus runs only 4 times a day and isn't timed to the boats; it doesn't go into Uehara port, so catch it at the "
                "'Uehara' stop"),
     'ir_bus_fare': 'Ohara port to Uehara is ¥1,070, and to the Yubu Island water buffalo cart stop ¥450; a one-day pass is ¥1,500 for adults',
     'ir_yubu': ('A round-trip water buffalo cart ride plus admission is ¥2,000 for adults and ¥1,000 for elementary school children. Carts leave the '
                 'Iriomote side every 30 minutes from 9:15 to 15:45 and take about 15 minutes to cross; buy tickets at Tabibito no Eki (旅人の駅) '
                 'at least 10 minutes before the cart leaves'),
     'ir_cruise': ('50 to 60 minutes, ¥3,500 for adults (raised on Oct 1). Online booking only, but you can board on the spot if there are seats; '
                   'tickets are sold at Shop Jugon (ショップじゅごん) next to Ohara port'),
     'ir_locker': 'At Ohara port, 7:30 to 17:30 from October to March, same-day use only',
     'kk_what': ('Meet at the Yaeyama Kanko counter at 8:30 or 10:00; Nakama River cruise, Yubu Island water buffalo cart and lunch, guided in Japanese, '
                 'minimum 2 people'),
     'kk_ferry': 'includes round-trip ferry tickets (Yaeyama Kanko)',
     'kk_cancel': 'free cancellation up to 6 days before, no refunds after that',
    }

    def _eif_rt(r):
        e = _EIF_RT.get(r['id'])
        if e is None:
            _en_todo.append(f'石垣島船票：航線「{r["id"]}」沒有英文')
        return e

    _eif_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _eif_D = datetime.date.fromisoformat

    def _eif_d(s, y=True):
        d = _eif_D(s)
        return f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')

    def _eif_t(t):
        return t.lstrip('0') if t[:1] == '0' else t

    def _eif_li(label, text):
        return f'<li><b>{label}</b>: {html.escape(text)}</li>'

    _eif_ops = ISF['ops']
    _eif_SHORT = {'ykf': 'Yaeyama Kanko', 'anei': 'Anei'}
    _eif_R = {r['id']: r for r in ISF['routes']}
    _eif_routes = [(r, _eif_rt(r)) for r in ISF['routes']]
    _eif_routes = [(r, e) for r, e in _eif_routes if e]
    _eif_tk, _eif_oh = _eif_R['taketomi'], _eif_R['ohara']
    _eif_wx, _eif_ap = ISF['weather'], ISF['airport']
    _eif_pa = ISF['pass']['anei']

    def _eif_valid(op):
        o = _eif_ops[op]
        return _eif_D(o['tt_from']) <= _eif_today <= _eif_D(o['tt_to'])

    def _eif_mins(m):
        return m.replace('～', ' to ')

    _eif_frows = ''
    for r, e in _eif_routes:
        f = r['fare']
        who = ', '.join(_eif_SHORT[o] for o in ('ykf', 'anei') if o in r['tt'])
        wv = sorted({v[0] for v in r['web'].values()})
        wtxt = ' to '.join(f'¥{x:,}' for x in (wv[0], wv[-1])) if len(wv) > 1 else f'¥{wv[0]:,}'
        _eif_frows += (f'<tr><td class="nm"><b>{e[0]}</b><br><small>{_eif_mins(r["min"])} min, {who}</small></td>'
                       f'<td class="nm"><b>¥{f[0]:,}</b> / ¥{f[1]:,}</td>'
                       f'<td class="nm">{wtxt}</td>'
                       f'<td class="nm">¥{f[2]:,} / ¥{f[3]:,}</td></tr>')

    def _eif_times(r, op):
        t = r['tt'].get(op)
        if not t:
            return '<small style="color:var(--dim)">No boats on this route</small>'
        if not _eif_valid(op):
            return "<small style=\"color:var(--dim)\">New timetable not out yet; check the company's site</small>"
        return (f'<small><b>From Ishigaki</b> ({len(t["go"])} a day) ' + ' '.join(_eif_t(x) for x in t['go'])
                + f'<br><b>Back</b> ({len(t["back"])} a day) ' + ' '.join(_eif_t(x) for x in t['back']) + '</small>')
    _eif_trows = ''.join(
        f'<tr><td class="nm"><b>{e[0]}</b><br><small>{_eif_mins(r["min"])} min</small></td>'
        f'<td class="nm">{_eif_times(r, "ykf")}</td><td class="nm">{_eif_times(r, "anei")}</td></tr>'
        for r, e in _eif_routes)
    _eif_tnotes = ''
    for r, e in _eif_routes:
        if r.get('note'):
            if e[1]:
                _eif_tnotes += _eif_li(e[0], e[1])
            else:
                _en_todo.append(f'石垣島船票：航線「{r["id"]}」的 note 沒有英文')

    _eif_kb, _eif_ab = _eif_wx['ykf_bus'], _eif_wx['anei_bus']
    _eif_bus_ykf = '<br>'.join(f'Boat from Ishigaki {_eif_t(a)}, bus from Ohara {_eif_t(b)}' for a, b in _eif_kb['go'])
    _eif_bus_ykf_b = ', '.join(_eif_t(x) for x in _eif_kb['back'])
    _eif_bus_anei = '<br>'.join(f'Boat from Ishigaki {_eif_t(a)}, bus from Ohara {_eif_t(b)}' for a, b in _eif_ab['go'])
    _eif_bus_anei_b = ', '.join(f'{_eif_t(a)} (reaches Ohara {_eif_t(b)})' for a, b in _eif_ab['back'])

    _eif_passrows = ''.join(
        f'<tr><td class="nm"><b>{d} days</b></td><td class="nm">¥{a:,} / ¥{c:,}</td><td class="nm">¥{ah:,} / ¥{ch:,}</td></tr>'
        for d, a, c, ah, ch in zip(_eif_pa['days'], _eif_pa['adult'], _eif_pa['child'], _eif_pa['adult_h'], _eif_pa['child_h']))
    _eif_ka, _eif_az = _eif_ap['karry'], _eif_ap['azuma']
    _eif_ir = ISF['islands']['iriomote']

    _eif_kd = (ISF['products'].get('kkday') or [{}])[0]
    _eif_kks = []
    if _eif_kd.get('id') == '38531':
        _eif_kks = [{'provider': 'kkday', 'id': '38531', 'url': 'https://www.kkday.com/en/product/38531',
                     'name': 'Iriomote and Yubu Island day tour from Ishigaki', 'area': 'Ishigaki, Okinawa', 'note': ''}]
    elif _eif_kd:
        _en_todo.append(f'石垣島船票：KKday 商品換成 {_eif_kd.get("id")}，英文頁先不放')
    _eif_ad = (adbox_tickets(_eif_kks, 'en_ishigaki_ferry', 'An Iriomote and Yubu Island day tour on KKday',
                             f'{_EIF["kk_ferry"][0].upper() + _EIF["kk_ferry"][1:]}; {_EIF["kk_cancel"]}',
                             "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _eif_kks else '')

    _eif_tldr = (
        f'<li><b>Taketomi is ¥{_eif_tk["fare"][0]:,} one way and ¥{_eif_tk["fare"][1]:,} return</b>, and Iriomote (Ohara port) ¥{_eif_oh["fare"][0]:,} '
        f'one way and ¥{_eif_oh["fare"][1]:,} return, fuel surcharge included. Many articles online still give the old Taketomi fare (¥880 or ¥790).</li>'
        "<li><b>The two ferry companies charge the same, but their tickets aren't interchangeable</b>: a return bought from Yaeyama Kanko only works on "
        'Yaeyama Kanko boats.</li>'
        "<li><b>No need to book</b>: all seats are unreserved, so you can buy at the port counter on the day; buying online is a little cheaper and skips the counter.</li>"
        '<li><b>For Iriomote in winter, Ohara port is safer</b>: Uehara port on the north side is often cancelled in a north wind, and then you go to Ohara '
        'and change to a connecting bus.</li>'
        f'<li><b>Airport to the ferry terminal</b>: bus ¥{_eif_ka["fare"]}, about 30 minutes, or a taxi for about ¥3,500.</li>')

    _eif_faq = [
     ('How much is the ferry from Ishigaki to Taketomi?',
      f'¥{_eif_tk["fare"][0]:,} one way and ¥{_eif_tk["fare"][1]:,} return for adults, ¥{_eif_tk["fare"][2]:,} one way for elementary school children, '
      f'fuel surcharge included (level 4 since Apr 1, 2026). Bought online, one way is about ¥{_eif_tk["web"]["ykf"][0]:,}. The crossing takes '
      f'{_eif_mins(_eif_tk["min"])} minutes.'),
     ('Do I need to book ferries to Taketomi or Iriomote?',
      "No. Both companies' boats are unreserved, so you can buy at the counter in the Ishigaki ferry terminal on the day; you only miss out if the boat is full. "
      f'Buying online is cheaper and skips the counter: with Yaeyama Kanko, {_EIF["ykf_price"][0].lower() + _EIF["ykf_price"][1:]}; with Anei, '
      f'{_EIF["anei_price"][0].lower() + _EIF["anei_price"][1:]}, booking {_EIF["anei_deadline"]}.'),
     ("Can I use a Yaeyama Kanko ticket on Anei's boats?",
      f'No. {_EIF["no_common"]}. Both charge the same on the same route, so pick the one with more sailings or times that suit you.'),
     ('Should I go to Ohara or Uehara on Iriomote?',
      f"It depends where you're heading, but in winter Uehara is often cancelled. {_EIF['wx_uehara']}. {_EIF['wx_uehara_ticket']}. "
      'Yubu Island and the Nakama River cruise are both on the Ohara side.'),
     ('Are ferries cancelled for weather? How do I find out?',
      f"{_EIF['wx_rule']}. {_EIF['wx_decide']}. The Hateruma route crosses open sea, and Anei says all sailings are sometimes cancelled for several days "
      f"in a row. {_EIF['wx_refund']}."),
     ('Is there a pass for several islands?',
      f"Anei has the {_EIF['pass_name']}, from ¥{_eif_pa['adult'][0]:,} for 3 days for adults (not including Hateruma). "
      f"{_EIF['pass_rule']}. Yaeyama Kanko's {_EIF['ykf_pass_name']} {_EIF['ykf_pass_status']}."),
     ('How do I get from Ishigaki Airport to the ferry terminal?',
      f"The {_EIF['karry_name']} takes about 30 minutes and costs ¥{_eif_ka['fare']}; the {_EIF['azuma_name']} is also ¥{_eif_az['fare']}. "
      "A taxi takes about 25 minutes and costs about ¥3,500. Neither bus takes transport IC cards."),
     ('Is there a fee to visit Taketomi?',
      f"{_EIF['tk_fee']}. {_EIF['tk_tax']}."),
    ]
    _eif_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _eif_faq]},
                         ensure_ascii=False)

    _eif_see = ''.join(
        f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
        for z, t, s in (('/okinawa/churaumi/', '🐋 Churaumi Aquarium', 'Do you need to buy tickets ahead?'),)
        if z in EN_PAGES)
    _eif_src_h = {k: html.escape(v) for k, v in ISF['src'].items()}
    _eif_ext = lambda u, t: f'<a href="{u}" target="_blank" rel="nofollow noopener" hreflang="ja">{t}</a> (in Japanese)'

    write('en/ishigaki/ferry/index.html',
      en_head(f'Ishigaki Island Ferries: Taketomi ¥{_eif_tk["fare"][0]:,} One Way, the Two Ferry Companies, Booking and Cancellations',
              'Ferries from Ishigaki to Taketomi, Iriomote, Kohama, Kuroshima, Hatoma and Hateruma: current fares, how Yaeyama Kanko and Anei differ, '
              'online and counter tickets, timetables, the island-hopping pass, what to do when Uehara port is cancelled in winter, and getting from '
              'the airport to the ferry terminal.',
              '/ishigaki/ferry/', '<script type="application/ld+json">' + _eif_ld + '</script>')
      + en_topnav('/ishigaki/ferry/')
      + '<h1>Ishigaki island ferries: fares, timetables and how to buy</h1>'
      + '<p class="lede">Boats to Taketomi, Iriomote and the other outer islands all leave from the ferry terminal at Ishigaki port '
        '(ユーグレナ石垣港離島ターミナル). Fares, timetables and rules below are from the websites of the two ferry companies, Yaeyama Kanko Ferry '
        f'(八重山観光フェリー) and Anei Kanko (安栄観光), checked on {ISF["checked"]}.</p>'
      + '<div class="tldr"><ul>' + _eif_tldr + '</ul></div>'
      + '<h2>Ferry fares</h2>'
      + f'<p class="lede">Both companies charge the same at the counter on the same route. {html.escape(_EIF["surcharge"])}.</p>'
      + '<div class="tw"><table><tr><th>Island (crossing)</th><th>Adult one way / return</th><th>Online one way</th><th>Child one way / return</th></tr>'
      + _eif_frows + '</table></div>'
      + f'<p class="disc">{html.escape(_EIF["ages"])}. Online one way is the price when booking on each company\'s website: Yaeyama Kanko\'s is half the '
        "return fare, and Anei's about 5% cheaper. Ohara and Uehara are two ports on the same island, Iriomote; Uehara is further and costs more.</p>"
      + '<h2>Which company to choose</h2>'
      + '<div class="tw"><table><tr><th></th><th>Yaeyama Kanko</th><th>Anei</th></tr>'
        f'<tr><td class="nm"><b>Taketomi sailings</b></td><td class="nm">{len(_eif_tk["tt"]["ykf"]["go"])} a day</td><td class="nm">{len(_eif_tk["tt"]["anei"]["go"])} a day</td></tr>'
        f'<tr><td class="nm"><b>Iriomote (Ohara)</b></td><td class="nm">{len(_eif_oh["tt"]["ykf"]["go"])} a day</td><td class="nm">{len(_eif_oh["tt"]["anei"]["go"])} a day</td></tr>'
        '<tr><td class="nm"><b>Hateruma</b></td><td class="nm">None</td><td class="nm">2 a day</td></tr>'
        "<tr><td class=\"nm\"><b>Online tickets</b></td><td class=\"nm\">One way is half the return fare</td><td class=\"nm\">About 5% cheaper</td></tr>"
        "<tr><td class=\"nm\"><b>When Uehara is cancelled</b></td><td class=\"nm\">Connecting bus for 4 boats; online tickets aren't cancelled automatically</td>"
        '<td class="nm">Connecting bus for 2 boats; online tickets are cancelled and refunded automatically</td></tr>'
        "<tr><td class=\"nm\"><b>Return tickets</b></td><td class=\"nm\">The website doesn't give a validity period; check the ticket</td><td class=\"nm\">Return valid for 14 days</td></tr>"
        '<tr><td class="nm"><b>Pass</b></td><td class="nm">Suspended</td><td class="nm">3 to 5 day pass</td></tr>'
        "<tr><td class=\"nm\"><b>Bicycles</b></td><td class=\"nm\">Not carried (OK folded in a bike bag)</td><td class=\"nm\">Carried for a fee (not e-bikes)</td></tr>"
        '</table></div>'
      + '<ul class="lede">'
        + _eif_li("Tickets aren't interchangeable", _EIF['no_common'])
        + _eif_li('Which one', 'same fare on the same route, so go with whichever times fit your plans; for Hateruma, only Anei runs boats')
        + _eif_li('A third company', _EIF['dream'])
        + '</ul>'
      + '<h2>Buy online or at the port</h2>'
      + '<ul class="lede">'
        + _eif_li('At the port', f'{_EIF["seats"]}; {_EIF["anei_buy"]}; Yaeyama Kanko suggests {_EIF["ykf_buy"]}. Anei\'s counter is open {_EIF["anei_hours"]}')
        + _eif_li('Yaeyama Kanko online', f'{_EIF["ykf_price"]}; {_EIF["ykf_pay"]}; {_EIF["ykf_use"]}')
        + _eif_li('Sold out online', _EIF['ykf_soldout'])
        + _eif_li('Yaeyama Kanko cancellations', _EIF['ykf_cancel'])
        + _eif_li('Anei online', f'{_EIF["anei_price"]}; {_EIF["anei_deadline"]}; {_EIF["anei_pay"]}; {_EIF["anei_use"]}')
        + _eif_li('Hateruma', "Anei says the 8:00 boat from Ishigaki is often very full and suggests booking online by 18:00 the day before")
        + _eif_li('Left luggage', _EIF['anei_bag'])
        + _eif_li('Luggage limits', _EIF['bags'])
        + '</ul>'
      + f'<p class="lede">Book online with {_eif_ext(html.escape(ISF["web"]["ykf"]["site"]), "Yaeyama Kanko")} or '
        f'{_eif_ext(html.escape(ISF["web"]["anei"]["site"]), "Anei")}.</p>'
      + '<h2>Timetables</h2>'
      + f'<p class="lede">Yaeyama Kanko\'s timetable runs until {_eif_d(_eif_ops["ykf"]["tt_to"])}, and Anei\'s until {_eif_d(_eif_ops["anei"]["tt_to"])}. '
        '"Back" is the departure time from each island to Ishigaki.</p>'
      + '<div class="tw"><table><tr><th>Route</th><th>Yaeyama Kanko</th><th>Anei</th></tr>' + _eif_trows + '</table></div>'
      + '<ul class="lede">' + _eif_tnotes + _eif_li('Changing boats', 'Anei suggests allowing at least 30 minutes to change boats at Ishigaki or on the islands') + '</ul>'
      + '<p class="disc">Both companies say times may change during the period, and weather and tides can shift them slightly; on the day, check the '
        "company's operating status.</p>"
      + '<h2>Is the island-hopping pass worth it?</h2>'
      + f'<p class="lede">The only pass on sale now is Anei\'s {_EIF["pass_name"]}, for unlimited Anei high-speed boats on consecutive days. '
        f'Yaeyama Kanko\'s {_EIF["ykf_pass_name"]} {_EIF["ykf_pass_status"]}.</p>'
      + '<div class="tw"><table><tr><th>Days</th><th>Adult / child</th><th>With Hateruma<br><small>Adult / child</small></th></tr>' + _eif_passrows + '</table></div>'
      + '<ul class="lede">'
        + _eif_li('Rules', _EIF['pass_rule'])
        + _eif_li('The maths', f'a return each to Taketomi, Iriomote (Ohara) and Kohama over three days costs '
                  f'¥{_eif_tk["fare"][1] + _eif_oh["fare"][1] + _eif_R["kohama"]["fare"][1]:,} bought separately; with the pass you also pay the fuel '
                  "surcharge on every trip, and the website doesn't say how much that is, so ask for the total at the counter and compare")
        + '</ul>'
      + f'<p class="disc">The pass prices are from an Anei notice posted on {_eif_d(_eif_pa["posted"])}. Fares have changed since; the notice is still on '
        'the company\'s home page, but check at the counter whether the prices still apply.</p>'
      + '<h2>When ferries are cancelled</h2>'
      + '<ul class="lede">'
        + _eif_li('Criteria', _EIF['wx_rule'])
        + _eif_li('When they decide', _EIF['wx_decide'])
        + _eif_li('Uehara port', _EIF['wx_uehara'])
        + _eif_li('Which ticket to buy', _EIF['wx_uehara_ticket'])
        + _eif_li('Refunds', _EIF['wx_refund'])
        + '</ul>'
      + '<div class="tw"><table><tr><th>When Uehara is cancelled</th><th>Yaeyama Kanko</th><th>Anei</th></tr>'
        f'<tr><td class="nm"><b>To Uehara</b></td><td class="nm"><small>{_eif_bus_ykf}</small></td><td class="nm"><small>{_eif_bus_anei}</small></td></tr>'
        f'<tr><td class="nm"><b>From Uehara</b></td><td class="nm"><small>Bus leaves Uehara {_eif_bus_ykf_b}</small></td><td class="nm"><small>Bus leaves Uehara {_eif_bus_anei_b}</small></td></tr>'
        f'<tr><td class="nm"><b>Note</b></td><td class="nm"><small>{html.escape(_EIF["ykf_bus_note"])}</small></td><td class="nm"><small>{html.escape(_EIF["anei_bus_note"])}</small></td></tr>'
        f'<tr><td class="nm"><b>Online tickets</b></td><td class="nm"><small>{html.escape(_EIF["ykf_uehara"])}</small></td><td class="nm"><small>{html.escape(_EIF["anei_uehara"])}</small></td></tr>'
        '</table></div>'
      + f'<p class="lede">Today\'s and tomorrow\'s status: {_eif_ext(_eif_src_h["ykf_status"], "Yaeyama Kanko")}, with each sailing marked as running or cancelled; '
        f'{_eif_ext(_eif_src_h["anei_status"], "Anei")}, where you can also sign up for cancellation emails.</p>'
      + '<h2>From the airport to the ferry terminal</h2>'
      + '<div class="tw"><table><tr><th>How</th><th>Fare</th><th>Time and frequency</th></tr>'
        f'<tr><td class="nm"><b>{html.escape(_EIF["karry_name"])}</b></td><td class="nm">¥{_eif_ka["fare"]}</td>'
        f'<td class="nm"><small>{_eif_ka["min"].replace("約", "about").strip()} min; from the airport {html.escape(_EIF["karry_from_apt"])}; from the ferry terminal {html.escape(_EIF["karry_from_port"])}</small></td></tr>'
        f'<tr><td class="nm"><b>{html.escape(_EIF["azuma_name"])}</b></td><td class="nm">¥{_eif_az["fare"]}<br><small>return ¥{_eif_az["rt"]:,}</small></td>'
        f'<td class="nm"><small>{_eif_az["min"].replace("約", "about").replace("～", " to ").strip()} min; {html.escape(_EIF["azuma_note"])}</small></td></tr>'
        "<tr><td class=\"nm\"><b>Taxi</b></td><td class=\"nm\">About ¥3,500</td><td class=\"nm\"><small>About 25 min (reference figure from the airport's website)</small></td></tr>"
        '</table></div>'
      + '<ul class="lede">'
        + _eif_li('Payment', f'Karry Kanko: {_EIF["karry_pay"]}; Azuma Bus: {_EIF["azuma_pay"]}; neither takes transport IC cards')
        + _eif_li('Where to board', _EIF['ap_stop'])
        + _eif_li('In the ferry terminal', _EIF['ap_terminal'])
        + '</ul>'
      + '<h2>On Taketomi and Iriomote</h2>'
      + '<p class="lede"><b>Taketomi</b></p><ul class="lede">'
        + _eif_li('On foot', _EIF['tk_walk'])
        + _eif_li('Bicycles', _EIF['tk_bike'])
        + _eif_li('Bus', _EIF['tk_bus'])
        + _eif_li('Water buffalo carts', _EIF['tk_buffalo'])
        + _eif_li('Entry fee', _EIF['tk_fee'])
        + _eif_li('Visitor tax', _EIF['tk_tax'])
        + '</ul>'
      + '<p class="lede"><b>Iriomote</b></p><ul class="lede">'
        + _eif_li('Route bus', _EIF['ir_bus'] + '; ' + _EIF['ir_bus_fare'])
        + _eif_li('Ohara port → Uehara', ', '.join(f'{_eif_t(a)}→{_eif_t(b)}' for a, b in _eif_ir['bus_go']))
        + _eif_li('Uehara → Ohara port', ', '.join(f'{_eif_t(a)}→{_eif_t(b)}' for a, b in _eif_ir['bus_back']))
        + _eif_li('Yubu Island', _EIF['ir_yubu'])
        + _eif_li('Nakama River cruise', _EIF['ir_cruise'])
        + _eif_li('Lockers', _EIF['ir_locker'])
        + '</ul>'
      + f'<p class="disc">{html.escape(_EIF["wet"])}.</p>'
      + (('<h2>Day tours</h2>'
          '<p class="lede">For Taketomi alone, buying your own ferry ticket is easy. For Iriomote and Yubu Island, going on your own means matching the boats '
          'with a bus that runs 4 times a day, so a day tour saves effort. On this one: '
          f'{html.escape(_EIF["kk_what"][0].lower() + _EIF["kk_what"][1:])}. The tour uses one ferry company, and you come back with the same one. '
          'Prices, plans and inclusions on booking platforms can change; the booking page is what counts.</p>' + _eif_ad) if _eif_ad else '')
      + faq_visible(_eif_faq, 'FAQ')
      + (f'<h2>See also</h2><div class="cities">{_eif_see}</div>' if _eif_see else '')
      + f'<p class="disc">Fares, times and rules are as given on each official site ({_eif_ext(_eif_src_h["ykf_fare"], "Yaeyama Kanko fares")}, '
        f'{_eif_ext(_eif_src_h["anei_tt"], "Anei timetable")}); this summary may miss something. This page is an independent summary of public '
        'information and has no connection with Yaeyama Kanko Ferry, Anei Kanko, Azuma Bus, Karry Kanko or Iriomote Kotsu.</p>'
      + en_foot(bool(_eif_ad)))
    pages.append(('/en/ishigaki/ferry/', 0.6))
