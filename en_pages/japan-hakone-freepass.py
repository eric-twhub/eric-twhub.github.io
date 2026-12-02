# page: /japan-hakone-freepass/ | Hakone Freepass: prices, no 1-day pass, Romancecar and e-tickets | Trains and getting around
# 箱根周遊券英文版。資料同 hakone.json，價格、空中纜車停駛沿用中文區塊算好的 _hk_* 變數（停駛只列還沒結束的）。
# 英文翻譯放在 _EHK_T（中文原句 → 英文），中文改了對不到的那一句英文頁先不放，並列進「英文版待更新」。
# _EHK_OF 是翻譯當時 hakone.json（不含 _ 開頭的說明欄、checked、klook）的雜湊。
# 不放：台幣換算、Klook（比較表與連結）、機票、eSIM 互連；KKday 2329 改用英文商品頁的版位（中文區塊本來就有 KKday 連結）。
if 'HKP' in globals():
    _EHK_OF = 'f1208dc7'
    _ehk_src = {k: v for k, v in HKP.items() if not k.startswith('_') and k not in ('checked', 'klook')}
    _ehk_h = hashlib.sha1(json.dumps(_ehk_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ehk_h != _EHK_OF:
        _en_todo.append(f'箱根周遊券：hakone.json 改過（新雜湊 {_ehk_h}），對照 _EHK_T 更新英文後改 _EHK_OF')

    _EHK_T = {
     # prices
     '新宿': 'Shinjuku', '南新宿到梅丘之間各站同價': 'same fare from any station between Minami-Shinjuku and Umegaoka',
     '町田': 'Machida', '藤澤': 'Fujisawa',
     '小田原、箱根湯本、御殿場、三島': 'Odawara, Hakone-Yumoto, Gotemba or Mishima',
     '不含小田急線，從這幾站開始用': 'no Odakyu Line travel; the pass starts at one of these stations',
     '小孩票是 6～11 歲；12 歲還在念小學也算小孩，6 歲還沒上小學算幼兒':
        'Child passes are for ages 6 to 11; a 12-year-old still in elementary school also counts as a child, '
        'and a 6-year-old not yet in elementary school counts as an infant',
     # romancecar
     '新宿到箱根湯本約 80 分鐘（最快 75 分鐘）': 'Shinjuku to Hakone-Yumoto takes about 80 minutes (75 at the fastest)',
     '不搭浪漫特快、坐一般電車約 2 小時，只要周遊券就能坐':
        'Regular trains take about 2 hours, and the pass alone covers them',
     '乘車日 1 個月前的 10:00 開始訂': 'Seats go on sale at 10:00 one month before the travel date',
     '發車前退票每個座位收 100 円手續費，過了發車時間不能退也不能改':
        "Refunds before departure cost ¥100 per seat; after the departure time you can't refund or change",
     'EMot 上的浪漫特快特急券只能用手機買（不支援電腦、平板），一次最多 8 人份':
        'Romancecar tickets on EMot can only be bought on a smartphone (not a computer or tablet), for up to 8 people at a time',
     '從小田原出發的周遊券要搭小田原～箱根湯本這段浪漫特快，特急券大人 200 円、小孩 100 円，只能當天在月台有空位時買':
        'With a pass starting at Odawara, riding the Romancecar between Odawara and Hakone-Yumoto needs a limited express ticket '
        '(¥200 adults, ¥100 children), sold only on the day, on the platform, when seats are free',
     # covers
     '小田急線': 'Odakyu Line',
     '出發站到小田原來回各一次，途中可以下車（小田原、箱根湯本、御殿場、三島版不含）':
        'One trip each way between your starting station and Odawara, with stopovers allowed '
        '(not included in the Odawara, Hakone-Yumoto, Gotemba and Mishima version)',
     '箱根登山電車': 'Hakone Tozan Train', '全線（小田原～強羅）': 'The whole line (Odawara to Gora)',
     '箱根登山纜車': 'Hakone Tozan Cable Car', '全線（強羅～早雲山）': 'The whole line (Gora to Sounzan)',
     '箱根空中纜車': 'Hakone Ropeway', '全線（早雲山～大涌谷～姥子～桃源台）': 'The whole line (Sounzan, Owakudani, Ubako, Togendai)',
     '箱根海賊船': 'Hakone Sightseeing Cruise (the pirate ships)', '全航線，普通船艙不限次數': 'All routes, unlimited rides in standard class',
     '箱根登山巴士': 'Hakone Tozan Bus', '箱根地區全線，定期觀光巴士除外': 'All routes in the Hakone area, except scheduled sightseeing tours',
     '觀光設施巡迴巴士': 'Sightseeing facilities loop bus', '箱根登山巴士營運': 'Run by Hakone Tozan Bus',
     '小田急高速巴士': 'Odakyu Highway Bus',
     '箱根地區全線；持指定車票的人優先，客滿就不能上車':
        "All routes in the Hakone area; passengers with reserved tickets have priority, and you can't board when it's full",
     '東海巴士': 'Tokai Bus', '元箱根港～三島站～沼津站': 'Motohakone-ko to Mishima Station and Numazu Station',
     '強羅公園': 'Gora Park', '憑票免費入園': 'Free entry with the pass',
     '另外約 70 個溫泉、美術館等設施出示周遊券有折扣，優惠設施會變動，完整清單看官方優惠設施頁':
        'About 70 hot springs, museums and other places also give discounts if you show the pass; '
        'the list changes, so check the official list of discount facilities',
     '周遊券在旅程終點站出閘時會被回收（從周遊範圍內的車站出發的票除外）':
        'The pass is collected at the ticket gate of your final station (except passes starting at a station inside the pass area)',
     # not covered
     '浪漫特快': 'Romancecar', '特急券要另外買': 'Needs a separate limited express ticket',
     '伊豆箱根巴士': 'Izuhakone Bus', '不能搭，和箱根登山巴士是不同公司': "Not covered; it's a different company from Hakone Tozan Bus",
     '定期觀光巴士': 'Scheduled sightseeing buses', '不能搭': 'Not covered',
     '海賊船特別船艙': 'Special class on the sightseeing cruise',
     '每次另外付費；持周遊券單程大人折 100 円、小學生折 50 円':
        'Extra charge each time; with the pass, ¥100 off per one-way trip for adults and ¥50 off for elementary school children',
     '芦ノ湖ライナー': 'Lake Ashi Liner (芦ノ湖ライナー)', '要另外付，持周遊券每次 500 円（小孩 250 円）':
        'Extra charge; with the pass, ¥500 per ride (¥250 for children)',
     '新宿～御殿場高速巴士': 'Shinjuku to Gotemba highway bus',
     '不在範圍內，持周遊券單程大人 1,400 円、小孩 700 円': 'Not covered; with the pass, ¥1,400 one way for adults and ¥700 for children',
     '指定區間外': 'Outside the pass area', '坐過站或出了範圍要補差額': 'If you ride beyond the pass area, you pay the difference',
     # buying
     '乘車日 1 個月前開始賣；自動售票機只賣當天開始用的票':
        'On sale from one month before the travel date; ticket machines only sell passes starting that day',
     '小田急線各站的售票機與窗口、小田急旅遊服務中心、箱根登山電車主要車站、箱根登山巴士服務處、御殿場站與三島站的服務處，以及 7-11 的セブンチケット（只賣新宿出發的版本，不收發券手續費）':
        'Ticket machines and counters at Odakyu Line stations, Odakyu Sightseeing Service Centers, main Hakone Tozan Train stations, '
        'Hakone Tozan Bus service desks, the service desks at Gotemba and Mishima stations, and Seven Ticket (セブンチケット) at 7-Eleven '
        '(Shinjuku version only, no issuing fee)',
     '小田急的售票機收信用卡（Visa、Mastercard、JCB、AMEX、Diners）與 Suica、PASMO；箱根登山電車這邊要刷卡請到箱根湯本站或強羅站的窗口':
        'Odakyu ticket machines take credit cards (Visa, Mastercard, JCB, AMEX, Diners) and Suica or PASMO; '
        'on the Hakone Tozan Train side, pay by card at the counters at Hakone-Yumoto or Gora stations',
     '新宿站西口': 'Shinjuku Station, West Exit', '新宿站南口': 'Shinjuku Station, South Exit',
     '小田原站': 'Odawara Station', '箱根湯本站': 'Hakone-Yumoto Station',
     '小田急旅遊服務中心是專為外國旅客服務的櫃台，全年無休，可以買周遊券':
        'Odakyu Sightseeing Service Centers are counters for overseas visitors. They are open every day of the year and sell the pass',
     # EMot
     '小田急的電子票系統，有 App「EMot」，也可以直接用網頁版 EMot Online Tickets，有繁體中文介面':
        "Odakyu's e-ticket system. There's an app called EMot, or you can use the web version, EMot Online Tickets",
     '信用卡（Visa、Mastercard、JCB、AMEX、Diners）、PayPay、Alipay+': 'Credit card (Visa, Mastercard, JCB, AMEX, Diners), PayPay or Alipay+',
     '買的時候要選使用日；使用日之前不能啟用，使用日當天凌晨 3:00 以後才能啟用':
        "You choose the date of use when you buy. The pass can't be activated before that date, and on the day only after 3:00",
     '有含小田急來回的版本（新宿等出發站），也有從小田原、箱根湯本、御殿場、三島開始用的「當地版」':
        'There are versions that include the Odakyu round trip (from Shinjuku and other starting stations), '
        "and 'local' versions starting at Odawara, Hakone-Yumoto, Gotemba or Mishima",
     '只能用手機（不支援平板），一支手機一張票；同行的人可以把票轉給對方的手機':
        "Smartphones only (no tablets), one pass per phone; you can transfer a pass to a travel companion's phone",
     '網頁版有群組票，一支手機最多 4 人（大人小孩合計）共用，但全程要一起行動，不能分開走':
        'The web version has group tickets for up to 4 people (adults and children combined) on one phone, '
        'but the group must stay together the whole time',
     '電車、纜車、船在閘門或上下船處掃 QR 碼；巴士下車時給司機看票面的動畫畫面':
        'Scan the QR code at the gates for trains, cable cars and ropeways and when boarding boats; '
        'on buses, show the moving image on the ticket screen to the driver when you get off',
     '使用時手機要能上網，截圖不能用': "Your phone needs an internet connection when you use it; screenshots don't work",
     '退票每張收 220 円手續費': 'Refunds cost ¥220 per pass',
     '因天候停駛的區間，可以聯絡 EMot 客服退那一段；有其他車可以繞過去的不退':
        "For a section suspended because of the weather, contact EMot customer support for a refund of that section; "
        "there's no refund if another route can get you around it",
     # refunds (paper)
     '還沒開始用：每張扣 220 円手續費退剩下的錢': 'Not yet used: refunded minus a ¥220 fee per pass',
     '已經開始用：只有在去程的出發站到箱根湯本之間提出才能退，扣掉實際坐過的車資和 220 円手續費':
        'Already used: refunds only if you ask between your outbound starting station and Hakone-Yumoto, '
        'minus the fares for what you rode and the ¥220 fee',
     '天候停駛：沒坐過的交通工具可以不收手續費退那一段（空中纜車、海賊船各有固定退款額）':
        "Suspended because of the weather: transport you didn't ride can be refunded for that section with no fee "
        '(the Ropeway and the sightseeing cruise each have a fixed refund amount)',
     '強羅公園休園不退': 'No refund if Gora Park is closed',
     '旅行社賣的票，小田急的車站不幫忙退；在海外旅行社買的處理方式可能不同':
        "Odakyu stations won't refund passes sold by travel agencies; passes bought from agencies outside Japan may be handled differently",
     # ropeway
     '空中纜車 2～11 月 9:00～17:00、12～1 月 9:00～16:15；大涌谷火山氣體濃度升高時會臨時停駛':
        'The Ropeway runs 9:00 to 17:00 from February to November and 9:00 to 16:15 in December and January. '
        'It can stop at short notice when volcanic gas levels rise at Owakudani',
     '大涌谷～早雲山': 'Owakudani to Sounzan', '桃源台～姥子～大涌谷': 'Togendai, Ubako and Owakudani',
     '停駛區間改搭代駛巴士，大約每 15 分鐘一班，周遊券可以坐；官方提醒代駛巴士很擠、路上會塞車':
        'Replacement buses run on the closed section about every 15 minutes, and the pass covers them. '
        'Odakyu warns that the buses get crowded and the roads can be congested',
     '箱根周遊券沒有外國人專用版，日本人和外國人同價；外國旅客專用的是另一種「富士箱根周遊券」':
        'There is no foreigners-only Hakone Freepass: Japanese residents and visitors pay the same. '
        'The pass only for overseas visitors is a different one, the Fuji Hakone Pass (富士箱根周遊券)',
     # KKday
     '兌換時指定開始日，可選兌換當天起 1 個月內': 'You set the start date when you exchange, any day within 1 month of the exchange',
     '還沒兌換可免費取消，兌換後不能退': 'Free cancellation before you exchange; no refund after',
     '電子憑證要到新宿站西口或小田原站的小田急旅遊服務中心換實體票，箱根湯本不能換；在小田原換的只能從小田原開始用':
        "Exchange the e-voucher for a paper pass at the Odakyu Sightseeing Service Center at Shinjuku Station (West Exit) or Odawara Station; "
        "you can't exchange it at Hakone-Yumoto. A pass exchanged at Odawara can only start from Odawara",
     '電子憑證要到新宿站西口或小田原站的小田急旅遊服務中心換實體票，箱根湯本不能換；在小田原換的只能從小田原開始用；日本國籍不能買':
        "Exchange at the Odakyu Sightseeing Service Center at Shinjuku Station (West Exit) or Odawara Station, not Hakone-Yumoto; "
        "a pass exchanged at Odawara can only start from Odawara. Japanese nationals can't buy it",
    }

    def _ehk_t(s):
        e = _EHK_T.get(s)
        if e is None:
            _en_todo.append(f'箱根周遊券：「{s[:20]}」沒有英文')
        return e

    def _ehk_lc(s):
        s = s or ''
        return s[:1].lower() + s[1:]

    def _ehk_tt(s):
        return html.escape(_ehk_t(s) or '')

    def _ehk_md(d):
        return f'{_EN_MON[d.month - 1]} {d.day}'

    def _ehk_ymd(d):
        return f'{_EN_MON[d.month - 1]} {d.day}, {d.year}'

    def _ehk_li(label, text):
        return f'<li><b>{html.escape(label)}</b>: {html.escape(text)}</li>' if text else ''

    def _ehk_yc(a, c):
        return f'Adult ¥{a:,}<br>Child ¥{c:,}'

    def _ehk_lk(u, t, note):
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener">{html.escape(t)}</a>{note}'

    _ehk_stops = [(s, _ehk_t(s['seg'])) for s in _hk_stops]
    _ehk_stops = [(s, e) for s, e in _ehk_stops if e]
    _ehk_stop_txt = '; '.join(f'{e} ({_ehk_md(_hk_D(s["from"]))} to {_ehk_md(_hk_D(s["until"]))})' for s, e in _ehk_stops)
    _ehk_rc = _hk_rc
    _ehk_c0 = HKP['centers'][0][1].replace('～', ' to ')
    _ehk_c1 = HKP['centers'][1][1].replace('～', ' to ')
    _ehk_c0_close = HKP['centers'][0][1].split('～')[1]
    _ehk_child = _ehk_t(HKP['child_rule']) or ''

    _ehk_faq = [
     ('Is there a one-day Hakone Freepass?',
      f'No. There are only 2-day and 3-day passes, so even for one day you buy the 2-day pass. '
      f'From Shinjuku, the 2-day pass is ¥{_hk_sj[0]:,} for adults and ¥{_hk_sj[1]:,} for children.'),
     ('How much is the Hakone Freepass?',
      f'From Shinjuku: 2-day pass ¥{_hk_sj[0]:,} for adults and ¥{_hk_sj[1]:,} for children; 3-day pass ¥{_hk_sj[2]:,} and ¥{_hk_sj[3]:,}. '
      f'The version starting at Odawara, Hakone-Yumoto, Gotemba or Mishima is ¥{_hk_od[0]:,} (2 days) and ¥{_hk_od[2]:,} (3 days) for adults. '
      f'Prices went up on {_ehk_ymd(_hk_from)}; the 2-day pass from Shinjuku used to be ¥{_hk_old[0]:,}. '
      'Online (EMot) and counter prices are the same.'),
     ('Does the Hakone Freepass include the Romancecar?',
      f'No. The Romancecar needs a separate limited express ticket: ¥{_ehk_rc["fee"][0]:,} for adults and ¥{_ehk_rc["fee"][1]:,} for children, '
      f'one way between Shinjuku and Hakone-Yumoto, and ¥{_ehk_rc["emot_discount"]} less on EMot. Without it, '
      f'{_ehk_lc(_ehk_t(_ehk_rc["local_time"]))}.'),
     ('Where can I buy it in Shinjuku?',
      'At Odakyu ticket machines and counters at Shinjuku Station, or at the Odakyu Sightseeing Service Centers at the West Exit '
      f'({_ehk_c0}) or the South Exit ({_ehk_c1}). {_ehk_t(HKP["buy_paper"]["when"]) or ""}. You can also buy an e-ticket on EMot beforehand.'),
     ('Is it cheaper to start from Odawara?',
      f'The Odawara version of the 2-day pass is ¥{_hk_od[0]:,} for adults, ¥{_hk_sj[0] - _hk_od[0]:,} less than the Shinjuku version, '
      'but it has no Odakyu Line travel, so you pay the fare from Shinjuku to Odawara separately. '
      'If you are coming from Tokyo to Odawara by shinkansen or JR, the Odawara version is the one to buy.'),
     ("What's the difference between the e-ticket and the paper pass?",
      f'The price is the same. EMot e-ticket: {_ehk_lc(_ehk_t(HKP["emot"]["date"]))}; {_ehk_lc(_ehk_t(HKP["emot"]["device"]))}; '
      f'{_ehk_lc(_ehk_t(HKP["emot"]["net"]))}. Paper passes: {_ehk_lc(_ehk_t(HKP["buy_paper"]["when"]))}.'),
     ('Where do I exchange a Hakone Freepass bought on KKday?',
      f'{_ehk_t(_hk_kk["exchange"]) or ""}. The West Exit center at Shinjuku closes at {_ehk_c0_close}, so arriving late means no exchange. '
      'You choose the start date when you exchange, any day within 1 month.'),
     ('Can I get a refund?',
      f'Paper passes not yet used are refunded minus a ¥220 fee per pass; for EMot e-tickets, {_ehk_lc(_ehk_t(HKP["emot"]["refund"]))}. '
      'Once you have started using the pass, you can only get a refund if you ask between your outbound starting station and Hakone-Yumoto.'),
     ('Does the Hakone Ropeway run in winter?',
      f'Yes. {_ehk_t(HKP["ropeway_hours"]) or ""}. '
      + (f'It is also closed for scheduled maintenance on these sections: {_ehk_stop_txt}. {_ehk_t(HKP["ropeway_stop_note"]) or ""}.'
         if _ehk_stops else '')),
     ('How do child fares work?', f'{_ehk_child}.'),
    ]
    _ehk_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _ehk_faq]}, ensure_ascii=False)

    _ehk_rows = ''
    for _n, _p, _note in HKP['prices']:
        _en = _ehk_t(_n)
        if not _en:
            continue
        _ehk_rows += (f'<tr><td class="nm"><b>{html.escape(_en)}</b>'
                      + (f'<br><small>{_ehk_tt(_note)}</small>' if _note else '')
                      + f'</td><td class="nm">{_ehk_yc(_p[0], _p[1])}</td><td class="nm">{_ehk_yc(_p[2], _p[3])}</td></tr>')

    def _ehk_pairs(xs):
        out = ''
        for n, s in xs:
            a, b = _ehk_t(n), _ehk_t(s)
            if a and b:
                out += _ehk_li(a, b)
        return out

    _ehk_em = HKP['emot']
    _ehk_ctr = '; '.join(f'{_ehk_t(n)}, {h.replace("～", " to ")}' for n, h in HKP['centers'] if _ehk_t(n))
    _ehk_kk = [{'provider': 'kkday', 'id': _hk_kk['id'], 'url': f'https://www.kkday.com/en/product/{_hk_kk["id"]}',
                'name': 'Hakone Freepass (2 or 3 days)', 'area': 'Exchange at Shinjuku or Odawara', 'note': ''}]
    _ehk_rt = _hk_sj[0] + _ehk_rc['fee'][0] * 2

    _ehk_html = (
      en_head(f'Hakone Freepass: No 1-Day Pass, ¥{_hk_sj[0]:,} for 2 Days From Shinjuku, Romancecar Extra, E-tickets and Exchange Rules',
              f"The Hakone Freepass has no 1-day version; the 2-day pass from Shinjuku is ¥{_hk_sj[0]:,} for adults. Odakyu's official fares from each station, "
              'what is and isn\'t covered, Romancecar tickets, where to buy in Shinjuku, EMot e-ticket rules, refunds and winter Ropeway closures.',
              '/japan-hakone-freepass/', '<script type="application/ld+json">' + _ehk_ld + '</script>')
      + en_topnav('/japan-hakone-freepass/')
      + '<h1>Hakone Freepass: how to buy it, and why there\'s no 1-day pass</h1>'
      + '<p class="lede">The Hakone Freepass (箱根フリーパス) is an Odakyu pass for unlimited rides on 8 kinds of transport around Hakone. '
        f"Prices and rules below are from Odakyu's official site, terms and the EMot ticket pages, checked on {_ehk_ymd(_hk_D(HKP['checked']))}.</p>"
      + '<div class="tldr"><ul>'
        '<li><b>No 1-day pass</b>: only 2-day and 3-day passes. Even for one day, you buy the 2-day pass.</li>'
        f'<li><b>¥{_hk_sj[0]:,} for 2 days from Shinjuku</b>, including one Odakyu trip each way; the version starting at Odawara is ¥{_hk_od[0]:,}.</li>'
        f'<li><b>The Romancecar is extra</b>: ¥{_ehk_rc["fee"][0]:,} one way for the limited express ticket. Regular trains take about 2 hours.</li>'
        '<li><b>E-tickets are for a set date</b>: one pass per phone, and it can only be activated from 3:00 on the day.</li>'
        f'<li><b>KKday vouchers are exchanged only at Shinjuku (West Exit) or Odawara</b>, not at Hakone-Yumoto; the Shinjuku West Exit counter closes at {_ehk_c0_close}.</li>'
        + (f'<li><b>Winter Ropeway maintenance</b>: {html.escape(_ehk_stop_txt)}. Replacement buses run, and the pass covers them.</li>'
           if _ehk_stops else '')
        + '<li><b>Refunds</b>: an unused pass is refunded minus ¥220 per pass.</li>'
        '</ul></div>'
      + '<h2>Prices</h2>'
      + '<div class="tw"><table><tr><th>Where the pass starts</th><th>2-day pass</th><th>3-day pass</th></tr>' + _ehk_rows + '</table></div>'
      + f'<p class="disc">{html.escape(_ehk_child)}. Prices went up on {_ehk_ymd(_hk_from)}; the 2-day pass from Shinjuku used to be '
        f'¥{_hk_old[0]:,} for adults and ¥{_hk_old[1]:,} for children. EMot e-tickets cost the same as at the counter. '
        'The Shinjuku price already includes the Odakyu round trip between Shinjuku and Odawara.</p>'
      + f'<p class="lede">From Shinjuku with the Romancecar both ways: pass ¥{_hk_sj[0]:,} + limited express tickets ¥{_ehk_rc["fee"][0] * 2:,} = '
        f"<b>¥{_ehk_rt:,}</b>. That is how Odakyu's own guide adds it up.</p>"
      + '<h2>What the pass covers</h2><ul class="lede">' + _ehk_pairs(HKP['covers']) + '</ul>'
      + f'<p class="disc">{_ehk_tt(HKP["discount_note"])}. {_ehk_tt(HKP["returned"])}.</p>'
      + '<h3>Not covered: pay separately</h3><ul class="lede">' + _ehk_pairs(HKP['not_covers']) + '</ul>'
      + '<h2>The Romancecar costs extra</h2><ul class="lede">'
        + _ehk_li('Price', f'Shinjuku to Hakone-Yumoto, one way: ¥{_ehk_rc["fee"][0]:,} for adults and ¥{_ehk_rc["fee"][1]:,} for children; '
                  f'¥{_ehk_rc["emot_discount"]} less on EMot, where you can buy it together with the pass')
        + _ehk_li('Time', _ehk_t(_ehk_rc['time'])) + _ehk_li('Without the Romancecar', _ehk_t(_ehk_rc['local_time']))
        + _ehk_li('When to book', _ehk_t(_ehk_rc['booking'])) + _ehk_li('Refunds', _ehk_t(_ehk_rc['cancel']))
        + _ehk_li('EMot limits', _ehk_t(_ehk_rc['emot_rule'])) + _ehk_li('Odawara version', _ehk_t(_ehk_rc['odawara']))
        + '</ul>'
      + '<h2>Where and how to buy</h2><ul class="lede">'
        + _ehk_li('When', _ehk_t(HKP['buy_paper']['when'])) + _ehk_li('Where', _ehk_t(HKP['buy_paper']['where']))
        + _ehk_li('Paying by card', _ehk_t(HKP['buy_paper']['card']))
        + '</ul>'
      + f'<h3>Odakyu Sightseeing Service Centers</h3><p class="lede">{_ehk_tt(HKP["centers_note"])}: {html.escape(_ehk_ctr)}.</p>'
      + '<h3>E-tickets (EMot)</h3><ul class="lede">'
        + _ehk_li('What it is', _ehk_t(_ehk_em['what'])) + _ehk_li('Payment', _ehk_t(_ehk_em['pay']))
        + _ehk_li('Date of use', _ehk_t(_ehk_em['date'])) + _ehk_li('Versions', _ehk_t(_ehk_em['types']))
        + _ehk_li('Phones', _ehk_t(_ehk_em['device'])) + _ehk_li('Groups', _ehk_t(_ehk_em['group']))
        + _ehk_li('Using it', _ehk_t(_ehk_em['use'])) + _ehk_li('Internet', _ehk_t(_ehk_em['net']))
        + '</ul>'
      + '<h2>Refunds</h2><ul class="lede">'
        + ''.join(f'<li>{html.escape(e)}</li>' for e in (_ehk_t(s) for s in HKP['refund_paper']) if e)
        + _ehk_li('E-tickets', f'{_ehk_t(_ehk_em["refund"]) or ""}; {_ehk_lc(_ehk_t(_ehk_em["weather"]))}')
        + '</ul>'
      + '<h2>The Ropeway in winter</h2><ul class="lede">'
        + f'<li>{_ehk_tt(HKP["ropeway_hours"])}</li>'
        + ''.join(f'<li><b>{_ehk_md(_hk_D(s["from"]))} to {_ehk_md(_hk_D(s["until"]))}</b>: {html.escape(e)} closed for scheduled maintenance</li>'
                  for s, e in _ehk_stops)
        + (f'<li>{_ehk_tt(HKP["ropeway_stop_note"])}</li>' if _ehk_stops else '')
        + '</ul>'
      + '<h2>Official EMot or KKday</h2>'
      + '<div class="tw"><table><tr><th>Where you buy</th><th>Start date</th><th>Cancellation</th><th>Watch out for</th></tr>'
        '<tr><td class="nm"><b>Official EMot</b></td><td class="nm">Chosen when you buy</td><td class="nm">¥220 fee per pass</td>'
        '<td class="nm">One pass per phone; group tickets for up to 4 people who travel together</td></tr>'
        f'<tr><td class="nm"><b>KKday</b></td><td class="nm">{_ehk_tt(_hk_kk["valid"])}</td>'
        f'<td class="nm">{_ehk_tt(_hk_kk["cancel"])}</td><td class="nm">{_ehk_tt(_hk_kk["note"])}</td></tr>'
        '</table></div>'
      + f'<p class="disc">{_ehk_tt(HKP["foreign_note"])}. Odakyu\'s terms say passes bought from travel agencies outside Japan may be handled differently, '
        'so refunds and exchanges follow each seller\'s rules.</p>'
      + '<h2>Where to buy</h2>'
      + '<ul class="lede"><li>' + _ehk_lk(HKP['src_emot_tc'], 'Odakyu EMot online tickets', ' (the link opens the Traditional Chinese version)')
      + ': the official e-ticket, where you can add the Romancecar. No commission for this site.</li>'
      + '<li>' + _ehk_lk(HKP['src_official'], "Odakyu's Hakone Freepass page", ' (in Traditional Chinese)') + ': the official explanation.</li></ul>'
      + adbox_tickets(_ehk_kk, 'en_japan-hakone-freepass', 'Hakone Freepass on KKday',
                      'A voucher you exchange for the paper pass at Shinjuku (West Exit) or Odawara',
                      "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)
      + faq_visible(_ehk_faq, 'FAQ'))
    _ehk_see = [(u, t, s) for u, t, s in (
        ('/tokyo/subway-ticket/', '🚇 Tokyo Subway Ticket', '24, 48 and 72 hours on the Tokyo subway'),
        ) if EN_PAGES.get(u)]
    if _ehk_see:
        _ehk_html += ('<h2>See also</h2><div class="cities">'
                      + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{t}</b><s>{s}</s></a>' for u, t, s in _ehk_see) + '</div>')
    _ehk_html += ('<p class="disc">Prices, coverage and rules are as given on Odakyu\'s official sites, and this summary may have gaps. '
                  'This page is not affiliated with Odakyu.</p>'
                  + en_foot(True))
    write('en/japan-hakone-freepass/index.html', _ehk_html)
    pages.append(('/en/japan-hakone-freepass/', 0.6))
