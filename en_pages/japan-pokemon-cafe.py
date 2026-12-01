# page: /japan-pokemon-cafe/ | Pokémon Cafe Tokyo and Osaka: when bookings open and how to book | Tickets and attractions
# 寶可夢咖啡廳英文版。資料同 pokemon-cafe.json，開放月份沿用中文段算好的 _pc_months／_pc_next（已公告用公告、沒公告照慣例推算）。
# _EPC_OF 是翻譯當時 pokemon-cafe.json（不含 checked、announced、_回查）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 兩店欄位以 k（tokyo／osaka）對應英文、菜單以中文 n 對應英文，對不上的先不放。
# 英文頁不放台幣、虎航票價；預約網站禁止代訂與轉賣，中文頁本來就沒有商品，英文頁也沒有版位。
# 注意：gen.py 後面的訂房比價段也用 PC 這個名字（price-check.json），所以這裡自己重讀 pokemon-cafe.json。
if os.path.exists('pokemon-cafe.json') and '_pc_months' in globals():
    _EPC = json.load(open('pokemon-cafe.json', encoding='utf-8'))
    _EPC_OF = '337dbc87'
    _epc_src = {k: v for k, v in _EPC.items() if k not in ('checked', 'announced', '_回查')}
    _epc_h = hashlib.sha1(json.dumps(_epc_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _epc_h != _EPC_OF:
        _en_todo.append(f'寶可夢咖啡廳：pokemon-cafe.json 改過（新雜湊 {_epc_h}），對照英文更新後改 _EPC_OF')

    _epc_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _epc_md(d):
        return f'{_epc_wd[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _epc_status(r):
        if r['guess']:
            if r['open'] <= _pc_today:
                return 'Should be open by now, going by the usual pattern<br><small style="color:var(--dim)">Check the booking site</small>'
            return (f'Expected {_epc_md(r["open"])}, 18:00<br>'
                    '<small style="color:var(--dim)">Not announced yet; based on the usual pattern</small>')
        if r['open'] <= _pc_today:
            return f'<b>Open</b><br><small style="color:var(--dim)">Since {_EN_MON[r["open"].month - 1]} {r["open"].day}</small>'
        return f'Opens {_epc_md(r["open"])}, 18:00<br><small style="color:var(--dim)">Announced</small>'

    _epc_rows = ''.join(
        f'<tr><td class="nm"><b>{_EN_MONTH[r["m"] - 1]} {r["y"]}</b></td><td class="nm">{_epc_status(r)}</td></tr>'
        for r in _pc_months)

    _epc_opened = [r for r in _pc_months if r['open'] <= _pc_today and not r['guess']]
    if _pc_next:
        _epc_left = (_pc_next['open'] - _pc_today).days
        _epc_tans = (f'Seats for {_EN_MONTH[_pc_next["m"] - 1]} {_pc_next["y"]} '
                     + ('are expected to open ' if _pc_next['guess'] else 'open ')
                     + f'{_epc_md(_pc_next["open"])}, 18:00 Japan time, '
                     + ('tomorrow' if _epc_left == 1 else f'in {_epc_left} days'))
        _epc_tsub = (("This month hasn't been announced yet; the date follows the pattern every month has followed since July 2026. "
                      'If an announcement says otherwise, the announcement wins. ' if _pc_next['guess'] else '')
                     + (f'Seats up to {_EN_MONTH[_epc_opened[-1]["m"] - 1]} are already open; for seats freed by cancellations, check the booking site yourself. '
                        if _epc_opened else ''))
    else:
        _epc_tans = 'Seats for the next few months are all open'
        _epc_tsub = ''

    _epc_rule = ('Seats for a whole month open at once at 18:00 Japan time on the 1st of the month before. For example, seats for December open at 18:00 on November 1. '
                 'The official site posts an announcement a week or two before.')
    _epc_deadline = 'You can book on the booking site until 8:00 on the morning of the day you want to go.'

    # 兩店：k → 英文欄位
    _EPC_ST = {
     'tokyo': {'n': 'Tokyo (Nihonbashi)',
               'addr': 'Nihonbashi Takashimaya S.C. East Building 5F, 2-11-2 Nihonbashi, Chuo-ku, Tokyo',
               'hours': '10:30–21:00',
               'last': 'Last booking 19:30, last order 20:30',
               'seats': 'A seats for 2 to 4, B seats for 1 to 2, C seats for 1 to 6',
               'arrive': 'Be at the door 15 minutes before your booking (10 minutes for the 10:40 A-seat session)',
               'pay': 'VISA, Mastercard, JCB, AMEX, Diners, Discover, UnionPay credit cards',
               'access': '5 minutes on foot from the Yaesu North exit of JR Tokyo Station; exit B2 of Nihombashi Station (Tokyo Metro Ginza and Tozai lines); '
                         '4 minutes on foot from Nihombashi Station on the Toei Asakusa Line.'},
     'osaka': {'n': 'Osaka (Shinsaibashi)',
               'addr': 'Daimaru Shinsaibashi Main Building 9F, 1-7-1 Shinsaibashisuji, Chuo-ku, Osaka',
               'hours': '10:00–20:00',
               'last': 'Last booking 18:00, last order 19:00',
               'seats': 'A and B seats for 2 to 6, C seats for 1 to 6',
               'arrive': 'Be at the door 10 minutes before your booking',
               'pay': 'VISA, Mastercard, JCB, AMEX, Diners, UnionPay credit cards (no Discover)',
               'access': 'Exit 4 of Shinsaibashi Station on the Osaka Metro Midosuji Line, connected by an underground passage.'},
    }
    _epc_st = []
    for s in _EPC['stores']:
        e = _EPC_ST.get(s['k'])
        if not e:
            _en_todo.append(f'寶可夢咖啡廳：店舖「{s["n"]}」沒有英文')
            continue
        _epc_st.append((s, e))
    _epc_cmp = ('<div class="tw"><table><tr><th></th>'
                + ''.join(f'<th>{html.escape(e["n"])}</th>' for s, e in _epc_st) + '</tr>'
                + ''.join('<tr><td class="nm"><b>' + lab + '</b></td>'
                          + ''.join(f'<td class="nm"><small>{html.escape(e[k])}</small></td>' for s, e in _epc_st) + '</tr>'
                          for lab, k in (('Where', 'addr'), ('Hours', 'hours'), ('Last booking and order', 'last'),
                                         ('Seats and group size', 'seats'), ('Arrive', 'arrive'), ('Payment', 'pay'),
                                         ('Getting there', 'access')))
                + '</table></div>')
    _epc_cta = ''.join(
        f'<a class="cta" href="{html.escape(s["reserve"])}" target="_blank" rel="nofollow noopener">'
        f'<span class="ci">{"🗼" if s["k"] == "tokyo" else "🏯"}</span><span class="ct">'
        f'<b>Official booking site: {html.escape(e["n"])}</b>'
        '<s>Booking is free; you pay for food at the cafe</s></span><span class="ca">→</span></a>'
        for s, e in _epc_st)

    _epc_steps = [
        'Open the booking site for the cafe you want and read the terms first; there is an English version below.',
        "Choose the number of people, date, time and seat type. Babies count too, even under 1. You can't choose a specific table.",
        "Fill in your details and get a verification code by email. It comes from @mail-pokemon-cafe.jp, so make sure it won't land in spam.",
        'You can add "booking bonus" goods, up to 3 per person, paid only by credit card (VISA, Mastercard, JCB, AMEX, Diners, Discover) and collected at the cafe on the day.',
        "Your booking is only made when the confirmation email arrives. If it doesn't, the booking didn't go through.",
    ]
    _epc_rules = [
        'One email address can hold only one booking. To book two days, or to split a group of 7 or more into two bookings, you need another email address.',
        "You can't change the number of people after booking.",
        "To cancel: by 22:00 the day before, use the cancel link in the confirmation email or the booking check page on the site (ご予約の確認). "
        'On the day, you can only cancel by phoning the cafe. Cancelling also cancels any bonus goods you bought with the booking.',
        'If you are 10 minutes late without contacting the cafe, the booking is cancelled automatically, even if your train was delayed.',
        "Seats are for 90 minutes, with last order 30 minutes before you leave. Arriving late doesn't extend your time.",
        "Booking for others, reselling and transferring bookings are all banned. If found, the booking is cancelled, you won't be let in, nothing is refunded and you don't get the bonus goods.",
    ]
    _EPC_MENU = {
     '主餐（咖哩、漢堡、蛋包飯）': 'Main dishes (curry, hamburg steak, omurice)',
     '甜點（皮卡丘聖代、伊布鬆餅）': 'Desserts (Pikachu sundae, Eevee pancakes)',
     '兒童餐（12 歲以下）': "Kids' meal (12 and under)",
     '特調飲料': 'Special drinks',
     '選擇寶可夢拉花拿鐵、咖啡': 'Latte or coffee with Pokémon latte art of your choice',
     '可可、果汁、可樂、烏龍茶': 'Cocoa, juice, cola, oolong tea',
     '附杯子的飲料（帶回家）': 'Drinks that come with a cup to take home',
    }
    _epc_menu = ''
    for x in _EPC['menu']:
        n = _EPC_MENU.get(x['n'])
        if not n:
            _en_todo.append(f'寶可夢咖啡廳：菜單「{x["n"]}」沒有英文')
            continue
        _epc_menu += (f'<tr><td class="nm">{html.escape(n)}</td>'
                      f'<td class="nm"><b>{html.escape("¥" + x["p"].replace(" 円", "").replace("～", " to ¥"))}</b></td></tr>')
    _epc_menu_note = ("Prices including tax from the official menu page, checked on 2026-11-10. For drinks that come with a mug, glass or stainless-steel cup, "
                      "the cup can't be bought on its own, and you can't swap it for a different one after ordering.")
    _epc_inside = [
        'Everyone aged 6 and over must order at least one food or drink item.',
        'Menus are available in English, Simplified Chinese and Korean.',
        'The roughly 10-minute show in the cafe may be changed or cancelled at short notice, with no refund or rebooking.',
        "Ingredients can't be removed or swapped for food allergies, and ordinary requests like leaving something out, swapping it or serving it separately aren't accepted either. "
        'The official site has an allergen chart.',
        'You can bring sealed, store-bought baby food. High chairs and children\'s cutlery are available (limited numbers).',
        'Staff look after strollers, and wheelchairs are welcome. The cafe is non-smoking, and food can\'t be taken away.',
    ]
    _epc_walkin = ("Walk-ins are seated only when there are cancellations on the day, with no guarantee. You don't need a booking just to buy goods (up to 3 of each item).")
    _epc_sw = [
        ('What it is', "A takeaway sweets shop run by the Pokémon Cafe. No booking: just go. There's no seating as such, but you can eat at the tables in the shop. "
                       "Sweets and drinks can't be reserved or shipped."),
        ('Where', 'Sunshine City Alpa shopping mall 2F, 3-1-2 Higashi-Ikebukuro, Toshima-ku, Tokyo'),
        ('Hours', "10:00–20:00 (follows Alpa's hours)"),
        ('Getting there', 'About 3 minutes on foot from Higashi-Ikebukuro Station (Tokyo Metro Yurakucho Line), about 8 minutes from Ikebukuro Station.'),
    ]

    _epc_ck = EN_PAGES.get('/japan-chiikawa-park/')
    _epc_pp = EN_PAGES.get('/japan-pokepark-kanto/')

    _epc_faq = [
     ('When do Pokémon Cafe bookings open?',
      _epc_rule + (f' Next up are seats for {_EN_MONTH[_pc_next["m"] - 1]} {_pc_next["y"]}, which '
                   + ('should open, going by the usual pattern, on ' if _pc_next['guess'] else 'open on ')
                   + f'{_EN_MON[_pc_next["open"].month - 1]} {_pc_next["open"].day} at 18:00.' if _pc_next else '') + ' ' + _epc_deadline),
     ('Can overseas visitors book?',
      "Yes. The official FAQ doesn't limit bookings to people living in Japan. The booking site's terms have an English version, and you finish the booking with a code sent by email. "
      "The cafe may contact you at the phone number or email you give, and may cancel if it can't reach you, so use contact details you can actually receive."),
     ("I couldn't get a booking. Can I just turn up?",
      _epc_walkin + ' If you don\'t want to wait, Pikachu Sweets by Pokémon Cafe in Ikebukuro needs no booking.'),
     ('Does booking cost anything?', 'Booking a seat is free; you pay for food at the cafe. Only the optional bonus goods are charged to your credit card when you book.'),
     ("What's the difference between the Tokyo and Osaka cafes?",
      'Tokyo is on the 5th floor of the Nihonbashi Takashimaya S.C. East Building, open until 21:00, and its B seats can be booked for 1 or 2 people. '
      "Osaka is on the 9th floor of Daimaru Shinsaibashi's main building, open until 20:00, and its A and B seats need at least 2 people. Osaka doesn't take Discover cards."),
     ('Can I cancel?', _epc_rules[2]),
     ('Can I go alone?', "Yes. Tokyo's B and C seats and Osaka's C seats can be booked for one. Everyone 6 and over orders at least one item."),
     ('How much is the food?',
      'From the official menu, including tax: main dishes ¥2,530, desserts ¥2,090, drinks ¥715 to ¥1,375, and drinks that come with a cup to take home ¥1,705 to ¥3,465.'),
     ('Can I book several days, or book for friends?',
      'One email address can hold only one booking, so a second day needs another address. Booking for others, reselling or transferring a booking are explicitly banned; '
      "if found, the booking is cancelled, you won't be let in, and nothing is refunded."),
    ]
    _epc_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _epc_faq]},
                         ensure_ascii=False)

    write('en/japan-pokemon-cafe/index.html',
      en_head('Pokémon Cafe Reservations in Tokyo and Osaka: When Bookings Open, How to Book, Menu Prices',
              'The Pokémon Cafe in Nihonbashi, Tokyo and Shinsaibashi, Osaka is by reservation only: a whole month of seats opens at 18:00 Japan time on the 1st of the month before. '
              'How to book, the one-booking-per-email rule, cancellations and lateness, the two cafes compared, menu prices, and Pikachu Sweets as a no-booking option.',
              '/japan-pokemon-cafe/', '<script type="application/ld+json">' + _epc_ld + '</script>')
      + en_topnav('/japan-pokemon-cafe/')
      + '<h1>Pokémon Cafe: when bookings open and how to book</h1>'
      + '<p class="lede">There are two Pokémon Cafes, one in Nihonbashi, Tokyo and one in Shinsaibashi, Osaka. Both are by reservation, made only on the official booking sites; '
        "they don't take bookings by phone or email. The rules and prices below are from the official site and the two cafes' booking sites, "
        f'checked on {_EPC["checked"]}.'
      + (f' The PokéPark is a separate ticket with its own lottery; see <a href="{U(_epc_pp)}">PokéPark Kanto tickets</a>.' if _epc_pp else '')
      + '</p>'
      + '<div class="today">'
        f'<div class="tday">From official announcements, checked on {_EPC["checked"]}</div>'
        f'<div class="tans">{_epc_tans}</div>'
        f'<div class="tsub">{_epc_tsub}Both cafes open at the same time.</div></div>'
      + '<div class="tldr"><ul>'
        '<li><b>One booking per email address</b>: to book two days, or split a group of 7 or more, you need a second email address.</li>'
        '<li><b>10 minutes late and the booking is cancelled</b>: arrive 15 minutes early in Tokyo, 10 minutes in Osaka.</li>'
        "<li><b>No booking services or resale</b>: if found, the booking is cancelled with no entry and no refund, so this page doesn't link to any.</li>"
        '</ul></div>'
      + '<h2>Which months you can book</h2>'
      + '<div class="tw"><table><tr><th>Month</th><th>Bookings open (Japan time)</th></tr>' + _epc_rows + '</table></div>'
      + '<p class="disc">Announced months follow the official news page. Months not yet announced follow the pattern used since July 2026 '
        "(18:00 on the 1st of the month before); the official site says dates may change at short notice.</p>"
      + '<h2>Tokyo and Osaka cafes compared</h2>' + _epc_cmp
      + "<p class=\"disc\">At both cafes seats are for 90 minutes, and you choose a seat type when booking but can't pick a table.</p>"
      + '<h2>How to book</h2>'
      + '<ol class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _epc_steps) + '</ol>'
      + f'<p class="lede">{html.escape(_epc_deadline)}</p>'
      + _epc_cta
      + "<p class=\"disc\">Both booking sites are the Pokémon Cafe's own; this site earns nothing from them.</p>"
      + '<h2>Booking rules</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _epc_rules) + '</ul>'
      + '<h2>Menu prices</h2>'
      + '<div class="tw narrow"><table>' + _epc_menu + '</table></div>'
      + f'<p class="disc">{html.escape(_epc_menu_note)}</p>'
      + '<h2>At the cafe</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _epc_inside) + '</ul>'
      + "<h2>If you couldn't get a booking</h2>"
      + f'<p class="lede">{html.escape(_epc_walkin)}</p>'
      + '<div class="card"><h3>Pikachu Sweets by Pokémon Cafe (Ikebukuro)</h3><ul>'
      + ''.join(f'<li><b>{k}:</b> {html.escape(v)}</li>' for k, v in _epc_sw) + '</ul></div>'
      + (f'<p class="lede">Chiikawa Park is also in Sunshine City (on the Annex basement floor, with tickets bought in advance), so you can do both on the same day: '
         f'see <a href="{U(_epc_ck)}">how to get Chiikawa Park tickets</a>.</p>' if _epc_ck else '')
      + faq_visible(_epc_faq, 'FAQ')
      + '<p class="disc">Booking rules, opening hours and prices are as stated by the official Pokémon Cafe site and booking sites.</p>'
      + en_foot())
    pages.append(('/en/japan-pokemon-cafe/', 0.6))
