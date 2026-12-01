# page: /japan-smart-ex/ | smart EX: booking the shinkansen online as a visitor | Trains and getting around
# smart EX 頁英文版。資料同 smartex.json；清單項目以中文 name 對應 _ESX，不一致與官方沒寫的事以原句對應。
# _ESX_OF 是翻譯當時 smartex.json（不含 checked 與 _ 開頭的說明欄）的雜湊：中文改了建置會印「英文版待更新」，改完英文後換成新雜湊。
# 「在台灣下載的 App 名字不一樣」只對台灣讀者有用，英文版只留 iOS 18.1 那半句、只附那則公告（_ESX_SRC2）。
# 中文版沒有商品版位，英文版也不放。
if 'SX' in globals():
    _ESX_OF = '8b51fa60'
    _ESX = {
     '英文版不用填電話': ('The English version asks for no phone number',
        'Signing up on the English version asks for your name, date of birth, a login password, a credit card and an email address; '
        "a transit IC card is optional, and there's no phone number field. The English home page says you can book and reserve seats "
        'from your own country before coming to Japan.'),
     '日文版要日本能收的電話': ('The Japanese version needs a phone',
        'On the Japanese version, accounts registered from May 21, 2022 receive one-time passwords only by phone (text message or voice call). '
        "The Japanese version doesn't say whether overseas numbers work. For overseas visitors the English version is simpler."),
     '收哪些卡': ('Cards accepted',
        'Visa, Mastercard, JCB, AMEX, Diners and Discover. The site says card issuers may restrict overseas use, and debit and prepaid cards may be declined.'),
     '要過 3D 驗證': ('3D Secure required', "Cards without 3D Secure turned on, or that don't support it, may fail to register."),
     '要登錄卡面的英文姓名': ('Register the name as printed on your card',
        'From September 27, 2025 you have to register the name on your credit card in roman letters; accounts that had not done so by May 24, 2026 '
        "can't make new bookings. Change it in the credit card section of your member details."),
     '年齡': ('Age', 'You must be 18 or older and have a credit card to sign up.'),
     '在台灣下載的 App 名字不一樣': ('Signing up in the app',
        "On iOS 18.1 or later you can't sign up as a new member in the app; use the website instead."),
     '最早一年前': ('Up to a year ahead',
        'You can apply from 5:30 on the same day one year before your travel date, but only against a provisional timetable: '
        'the train, time and seat are confirmed one month before, and you get an email. The number of seats you can apply for this early is limited.'),
     '一個月前 10:00 正式開賣': ('Regular sales open one month ahead at 10:00',
        "If you didn't get a seat a year ahead, you can still book from 10:00 (Japan time) one month before. Where the previous month has no matching date, "
        'the Japanese site lists which day applies (for example, March 30 and 31 open on March 1).'),
     '一年前不能訂的': ("What you can't book a year ahead",
        'Hayatoku (early-booking) fares, S Work seats, wheelchair seats and seats with oversized baggage space.'),
     '一次幾人': ('How many people per booking',
        "1 to 6 people per booking. Between 23:30 and 5:30 the next morning, at most 3 people per booking, and you can't see the seat map."),
     '附大型行李空間的座位': ('Seats with oversized baggage space',
        'You can book them on smart EX from the day sales open one month ahead; at most 5 people per booking (4 in the Green Car). '
        'If you change trains, book this kind of seat for each leg.'),
     '改班次免費、不限次數': ('Free changes, as many as you like',
        "As long as you haven't gone through the gate or collected a ticket, and the train hasn't left, changes are free; "
        'you can switch to another train up to 4 minutes before departure.'),
     '退票': ('Refunds',
        "Cancel before departure for a fee of ¥320 per person. If you've already collected a paper ticket, you can't cancel online; "
        'take the ticket and the credit card you paid with to a ticket office at a major station.'),
     '沒搭到': ('Missing your train',
        'You can take a non-reserved seat on a later train the same day on the same route (not with Hayatoku fares). '
        'If you miss a Green Car or Supreme Class booking, tell the staff on the later train you board.'),
     '早特沒搭到': ('Missing a Hayatoku train',
        "You can't even use a non-reserved seat; you have to buy a new ticket. The only exception is EX Hayatoku 1 (EX早特1), "
        'which lets you use a non-reserved seat on any train that day.'),
     '交通 IC 卡': ('Transit IC card',
        'Register an IC card in your account and tap it at the shinkansen gate; the fare is charged to your credit card, not taken from the card balance. '
        'Welcome Suica and PASMO PASSPORT can be registered, but a card bought overseas has to be used once at a station gate in the Suica or PASMO area '
        'before it works at the shinkansen gates.'),
     'QR 票': ('QR ticket',
        "On the English version, the QR ticket shows in the app or on the website (on iPhone you can add it to Apple Wallet). It only works at shinkansen gates "
        "marked 'QR', on the way out too. Take the 'Seat Information' slip when you go through the gate. "
        'On the Japanese version, QR tickets are only for travel packages (EX旅パック).'),
     '紙本票': ('Paper ticket',
        'Use your pickup code (QR or 16 digits) and login password at ticket machines or ticket offices in major JR Central, JR West and JR Kyushu stations. '
        "In JR East's area, only ticket machines in Tokyo's 23 wards, Yokohama city, Kawasaki, Odawara and Atami can issue them. "
        'Staff may ask to see the credit card you paid with.'),
     '不能和 JR Pass 一起用': ("Can't be combined with the JR Pass",
        "The English FAQ says it can't be combined with the JR Pass or other tickets, and reserved seats booked on smart EX can't be used as JR Pass seats."),
     'JR Pass 搭希望號的利用券也不能在網路買': ("The JR Pass Nozomi ticket isn't sold online either",
        "JR Central says the special Nozomi/Mizuho ticket for JR Pass holders can't be booked online before entering Japan; "
        'buy it at a ticket machine or ticket office.'),
    }
    _ESX_SRC2 = {'在台灣下載的 App 名字不一樣'}
    _ESX_ST = {
     '英文註冊流程': 'Sign-up steps', '日文 FAQ': 'FAQ', '日文註冊流程': 'Sign-up steps', '英文 FAQ': 'FAQ', '英文公告': 'Notice',
     '受理時間': 'Booking hours', '日文一年前預約': 'Booking a year ahead', '商品說明': 'Product details', '英文說明': 'Guide',
     'IC 卡搭車': 'Riding with an IC card', '外國人 IC 卡': 'IC cards for visitors', '英文 QR 票說明': 'QR tickets',
     '取票說明': 'Picking up tickets', 'JR 東海': 'JR Central',
    }
    _ESX_CONF = {
     '一年前申請的座位幾點確定：英文商品頁和日文頁寫一個月前 8:00 以後，英文受理時間頁寫 14:00 以後。':
        'When seats applied for a year ahead are confirmed: the English product page and the Japanese page say after 8:00 one month before; '
        'the English booking-hours page says after 14:00.',
     '售票機最早幾天前能取票：英文取票頁寫乘車 3 天前起，英文 FAQ 寫 7 天前起；窗口一個月前就能取。':
        'How early ticket machines issue tickets: the English pickup page says from 3 days before travel, the English FAQ says from 7 days before. '
        'Ticket offices can issue them a month before.',
     '免費改票的期限怎麼算：英文受理時間頁和日文頁寫原本乘車日起 3 個月內，英文商品頁寫原本購買日起 3 個月內。':
        'How the deadline for free changes is counted: the English booking-hours page and the Japanese page say within 3 months of the original travel date; '
        'the English product page says within 3 months of the original purchase date.',
     '最早幾點能訂：英文 FAQ 寫一個月前 10:00，英文商品頁寫一年前 5:30。兩種都對，一年前那種是先申請、一個月前才確定。':
        'The earliest you can book: the English FAQ says 10:00 one month before, the English product page says 5:30 one year before. '
        'Both are right: a year ahead you apply, and the booking is confirmed one month before.',
    }
    _ESX_UNK = {
     '台灣發行的卡能不能註冊成功：官網只寫發卡公司可能限制海外刷卡。':
        'Whether a particular card issued outside Japan will register: the site only says card issuers may restrict overseas use.',
     '日文版能不能用台灣手機號碼收簡訊。': 'Whether the Japanese version can send text messages to a non-Japanese phone number.',
     'smart EX 票價跟車站買的差多少：官網商品頁沒寫。': "How much smart EX fares differ from tickets bought at the station: the product page doesn't say.",
    }
    _ESX_STN = {'東京': 'Tokyo', '名古屋': 'Nagoya', '京都': 'Kyoto', '新大阪': 'Shin-Osaka', '廣島': 'Hiroshima', '博多': 'Hakata'}

    _esx_src = {k: v for k, v in SX.items() if k != 'checked' and not k.startswith('_')}
    _esx_h = hashlib.sha1(json.dumps(_esx_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _esx_h != _ESX_OF:
        _en_todo.append(f'smart EX：smartex.json 改過（新雜湊 {_esx_h}），對照 _ESX 與本檔的段落更新英文後改 _ESX_OF')

    _esx_d = lambda s: f'{_EN_MONTH[int(s[5:7]) - 1]} {int(s[8:10])}, {s[:4]}'

    def _esx_lk(u, t):
        lang, note = (('en', '') if '/en/' in u else ('ja', ' (in Japanese)'))
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    def _esx_st(t):
        if t not in _ESX_ST:
            _en_todo.append(f'smart EX：出處標籤「{t}」沒有英文')
        return _ESX_ST.get(t, 'Source')

    def _esx_list(xs):
        out = []
        for x in xs:
            e = _ESX.get(x['name'])
            if not e:
                _en_todo.append(f'smart EX：「{x["name"]}」沒有英文')
                continue
            srcs = [(x.get('src'), x.get('src_t', '')), (x.get('src2'), x.get('src2_t', ''))]
            if x['name'] in _ESX_SRC2:
                srcs = srcs[1:]
            w = ' · '.join(_esx_lk(u, _esx_st(t)) for u, t in srcs if u)
            out.append(f'<li><div class="xh"><span class="xn">{html.escape(e[0])}</span></div>'
                       f'<div class="xt">{html.escape(e[1])}</div>' + (f'<div class="xw">{w}</div>' if w else '') + '</li>')
        return '<ul class="xl">' + ''.join(out) + '</ul>'

    def _esx_route(s):
        a, b = s.split(' → ')
        if a not in _ESX_STN or b not in _ESX_STN:
            _en_todo.append(f'smart EX：站名「{s}」沒有英文')
            return None
        return f'{_ESX_STN[a]} to {_ESX_STN[b]}'

    _esx_fares = [(_esx_route(a), b, c) for a, b, c in SX['fares']]
    _esx_fares = [r for r in _esx_fares if r[0]]
    _esx_fare_tbl = ('<div class="tw"><table class="wrapt"><thead><tr><th>Route</th><th>Nozomi (のぞみ)</th></tr></thead><tbody>'
                     + ''.join(f'<tr><td>{html.escape(a)}</td><td style="white-space:nowrap"><b>¥{b:,}</b></td></tr>' for a, b, c in _esx_fares)
                     + '</tbody></table></div>')
    _esx_hk = [(a, c) for a, b, c in _esx_fares if c]
    _esx_hk_txt = ('Taking the Hikari or Kodama the whole way is cheaper: ' + ', '.join(f'{html.escape(a)} ¥{c:,}' for a, c in _esx_hk) + '. ') if _esx_hk else ''
    _esx_tko = next(x for x in SX['fares'] if x[0] == '東京 → 新大阪')
    _esx_fd = SX['fare_date'].split('/')
    _esx_fd = f'{_EN_MONTH[int(_esx_fd[1]) - 1]} {int(_esx_fd[2])}, {_esx_fd[0]}'
    _esx_jrp = EN_PAGES.get('/japan-jr-pass/')
    _esx_lug = EN_PAGES.get('/japan-shinkansen-luggage/')
    _esx_faq = [
        ('Can foreign visitors use smart EX?',
         'Yes. Signing up on the English version needs no phone number: just your name, date of birth, a password, a credit card and an email address, '
         'and you can book before coming to Japan. The card has to pass 3D Secure.'),
        ('Do I need a Japanese phone number to sign up for smart EX?',
         'Not on the English version. On the Japanese version, accounts registered from May 21, 2022 receive one-time passwords only by phone (text message or voice call).'),
        ('How much is smart EX from Tokyo to Osaka?',
         f'Tokyo to Shin-Osaka, ordinary reserved seat, regular season: ¥{_esx_tko[1]:,} on the Nozomi and ¥{_esx_tko[2]:,} on the Hikari '
         f'(the official fare PDF is dated {_esx_fd}). Off-peak and peak seasons are a little cheaper or dearer.'),
        ('Can I use smart EX with the JR Pass?',
         "No. The English FAQ says it can't be combined with the JR Pass or other tickets, and the JR Pass ticket for the Nozomi can't be bought online either."),
        ('What if I miss my smart EX train?',
         'You can take a non-reserved seat on a later train the same day on the same route, except with Hayatoku fares (EX Hayatoku 1 is the exception). '
         'Before departure you can change trains for free, as many times as you like.'),
        ('Can I ride with Welcome Suica on smart EX?',
         'You can register it, but a card bought overseas has to be used once at a station gate in the Suica or PASMO area before it works at the shinkansen gates. '
         'You can also use a QR ticket or pick up a paper ticket.'),
    ]
    _esx_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _esx_faq]},
                         ensure_ascii=False)
    write('en/japan-smart-ex/index.html',
      en_head('smart EX for Visitors: Sign Up Without a Japanese Phone, Book the Shinkansen, QR Tickets, Changes and Refunds (From the Official Site)',
              'smart EX is online booking for the Tokaido, Sanyo and Kyushu Shinkansen. Visitors sign up on the English version without a Japanese phone number. '
              'Apply up to a year ahead, regular sales open one month ahead at 10:00, free changes before departure, ¥320 to cancel; '
              "IC cards, QR tickets and paper tickets, and why it can't be used with the JR Pass.",
              '/japan-smart-ex/', '<script type="application/ld+json">' + _esx_ld + '</script>')
      + en_topnav('/japan-smart-ex/')
      + '<h1>smart EX for overseas visitors: signing up, booking and boarding</h1>'
      + '<p class="lede">smart EX (スマートEX) is the online shinkansen booking service of JR Central, JR West and JR Kyushu. '
        'It only covers the Tokaido, Sanyo and Kyushu Shinkansen (Tokyo to Kagoshima-Chuo), and there is no annual fee. '
        "Overseas visitors use the English version, which the site calls the 'Tokaido Sanyo Kyushu Shinkansen Internet Reservation Service' (the logo says smartEX). "
        f'This page sums up the rules on the official site and its FAQ, checked on {_esx_d(SX["checked"])}.</p>'
      + '<div class="today"><div class="tday">Overseas visitors</div><div class="tans">Use the English version, no Japanese phone needed</div>'
        '<div class="tsub">You need a credit card that passes 3D Secure, registered with the name as printed on the card. You can book before you come to Japan.</div></div>'
      + '<div class="tldr"><ul>'
        "<li><b>Only the Tokaido, Sanyo and Kyushu Shinkansen.</b> It doesn't work for the Tohoku, Hokuriku or other shinkansen lines.</li>"
        '<li><b>Free changes before departure,</b> as many as you like; cancelling costs ¥320 per person.</li>'
        "<li><b>Can't be used with the JR Pass.</b>"
      + (f' JR Pass holders, see <a href="{U(_esx_jrp)}">JR Pass seat reservations</a>.' if _esx_jrp else '') + '</li>'
        '</ul></div>'
      + '<h2>Signing up</h2>' + _esx_list(SX['register'])
      + '<h2>Fares on main routes</h2>' + _esx_fare_tbl
      + f'<p>{_esx_hk_txt}Ordinary reserved seat, one adult, one way, regular season. Off-peak (kansanki, 閑散期) is ¥200 less, peak (hanboki, 繁忙期) ¥200 more '
        'and the busiest season (saihanboki, 最繁忙期) ¥400 more; on routes that cross between the Tokaido, Sanyo and Kyushu Shinkansen, all three amounts double.</p>'
      + f'<p class="disc">From the {_esx_lk(SX["src"]["fare_pdf"], "smart EX reserved-seat fare PDF")} (dated {_esx_fd}) and the '
        f'{_esx_lk(SX["src"]["product_jp"], "product details")}. Green Car and non-reserved seats have their own fares.</p>'
      + '<h2>When you can book</h2>' + _esx_list(SX['book'])
      + (f'<p>Carrying luggage over 160 cm in total? See <a href="{U(_esx_lug)}">Shinkansen with big luggage</a>.</p>' if _esx_lug else '')
      + '<h2>Changes, refunds and missed trains</h2>' + _esx_list(SX['change'])
      + '<h2>How to board</h2>' + _esx_list(SX['ride'])
      + '<h2>smart EX and the JR Pass</h2>' + _esx_list(SX['jrp'])
      + "<h2>Where the official site contradicts itself</h2><ul class=\"pick\">"
      + ''.join(f'<li>{html.escape(_ESX_CONF[x])}</li>' for x in SX['conflict'] if x in _ESX_CONF) + '</ul>'
      + "<h2>What official sources don't say</h2><ul class=\"pick\">"
      + ''.join(f'<li>{html.escape(_ESX_UNK[x])}</li>' for x in SX['unknown'] if x in _ESX_UNK) + '</ul>'
      + faq_visible(_esx_faq, 'FAQ')
      + f'<p class="disc">The smart EX website is what counts. Checked on {_esx_d(SX["checked"])}.</p>'
      + en_foot())
    pages.append(('/en/japan-smart-ex/', 0.6))
    for _x in SX['conflict']:
        if _x not in _ESX_CONF:
            _en_todo.append(f'smart EX：不一致的「{_x}」沒有英文')
    for _x in SX['unknown']:
        if _x not in _ESX_UNK:
            _en_todo.append(f'smart EX：官方沒寫的「{_x}」沒有英文')
