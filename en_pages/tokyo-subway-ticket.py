# page: /tokyo/subway-ticket/ | Tokyo Subway Ticket: 24/48/72 hours, passport stamp, airport exchange | Trains and getting around
# 東京地鐵券英文版。資料同 tsub.json，價格、回本趟數沿用中文區塊算好的 _ts_* 變數。
# 英文翻譯放在 _ETS_T（中文原句 → 英文），中文改了對不到的那一句英文頁先不放，並列進「英文版待更新」。
# _ETS_OF 是翻譯當時 tsub.json（不含 _ 開頭的說明欄、checked、klook）的雜湊。
# 不放：台幣換算、Klook（比較表、卡片與連結）、機票、西瓜卡與機場末班車互連；KKday 5989 改用英文商品頁的版位（中文區塊本來就有 KKday 連結）。
if 'TST' in globals():
    _ETS_OF = '51ae43dd'
    _ets_src = {k: v for k, v in TST.items() if not k.startswith('_') and k not in ('checked', 'klook')}
    _ets_h = hashlib.sha1(json.dumps(_ets_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ets_h != _ETS_OF:
        _en_todo.append(f'東京地鐵券：tsub.json 改過（新雜湊 {_ets_h}），對照 _ETS_T 更新英文後改 _ETS_OF')

    _ETS_T = {
     '小孩票是 6～11 歲（12 歲還在念小學也算）；1～5 歲由大人或小孩帶，每人最多 2 名免費，第 3 名起要買小孩票':
        'Child tickets are for ages 6 to 11 (a 12-year-old still in elementary school counts too). Children aged 1 to 5 travel free, '
        'up to 2 per adult or child ticket holder; from the third one you need a child ticket',
     # others
     '東京メトロ 24 時間券': 'Tokyo Metro 24-hour Ticket (東京メトロ24時間券)',
     '只有東京 Metro，不含都營；從第一次過閘門起 24 小時，沒有身分限制':
        'Tokyo Metro only, no Toei lines; 24 hours from the first time you go through a gate, and anyone can buy it',
     '東京メトロ・都営地下鉄共通 1 日乗車券': 'Tokyo Metro and Toei Subway one-day ticket (共通1日乗車券)',
     '東京 Metro 加都營地下鐵，但只限指定的那一天首班車到末班車，不是 24 小時':
        'Tokyo Metro plus the Toei Subway, but only from first to last train on one set day, not 24 hours',
     '東京フリーきっぷ': 'Tokyo Free Kippu (東京フリーきっぷ)',
     '東京 Metro、都營地下鐵之外，還含都電、都營巴士、日暮里・舎人ライナー與 JR 東京都區內，限指定的那一天':
        "Besides Tokyo Metro and the Toei Subway, it covers the Toden tram, Toei buses, the Nippori-Toneri Liner and JR lines within Tokyo's 23 wards, "
        'on one set day',
     # scope / validity
     '住在東京都、神奈川、埼玉、千葉、茨城、栃木、群馬、山梨以外的人，以及來日本觀光的外國旅客':
        'People who live outside Tokyo, Kanagawa, Saitama, Chiba, Ibaraki, Tochigi, Gunma and Yamanashi, and overseas visitors on a trip to Japan',
     '要出示護照正本，看護照上有沒有「短期滯在」的入境章或貼紙；沒有章就不能買，就算你是用短期滯在身分入境也一樣':
        "You must show your actual passport, and staff check it for a 'Temporary Visitor' (短期滞在) landing stamp or sticker. Without one you can't buy the ticket, "
        'even if you did enter Japan as a temporary visitor',
     '入境時走自動通關閘門，護照上不會有章；要章的話，走有人員的閘門或請現場人員蓋':
        "If you use the automated gates at immigration, your passport won't be stamped. To get the stamp, use a staffed booth or ask the staff there to stamp it",
     '線上買（官方販售站、Klook、KKday）要不要出示護照章，官方沒有寫':
        "The official sources don't say whether you need to show the stamp when you buy online (the official sales site or KKday)",
     '東京 Metro 9 條線加都營地下鐵 4 條線全線，其他公司的路線都不能坐':
        "All 9 Tokyo Metro lines and all 4 Toei Subway lines; other companies' lines aren't covered",
     '地鐵直通到其他公司的路線時，要在交界站先出站，另外買那一段的票':
        "When a subway train runs through onto another company's line, get off at the boundary station and buy a separate ticket for that part",
     'JR（包括山手線）不能坐': 'JR lines, including the Yamanote Line, are not covered',
     '紙票和 QR 版從第一次過閘門起算 24／48／72 小時，跨日沒關係；PASMO 版從購買的時間起算':
        "Paper and QR tickets run for 24, 48 or 72 hours from the first time you go through a gate, across calendar days; "
        'the PASMO version runs from the time you buy it',
     # ways
     '日本臨櫃買紙票': 'Paper ticket from a counter in Japan',
     '機場、東京 Metro 主要車站的旅客服務中心與定期券售票處、Bic Camera 等指定店家與合作飯店':
        'Airports, the travel service centers and commuter pass offices at main Tokyo Metro stations, designated shops such as Bic Camera, and partner hotels',
     '要出示有短期滯在章的護照': "You need to show a passport with a 'Temporary Visitor' stamp",
     '在東京 Metro 櫃台買的，沒用過可以回原購買處退，收 220 円手續費，要帶專用信封':
        'If bought at a Tokyo Metro counter and unused, you can get a refund where you bought it, for a ¥220 fee; bring the special envelope',
     '線上買、到車站換實體票': 'Buy online, exchange for a paper ticket at a station',
     '到東京 Metro、都營地下鐵主要車站有「Pick up your ticket」標誌的旅客專用售票機，按「QR code」掃憑證出票；東京 Metro 大部分車站的站務室也能換':
        "At main Tokyo Metro and Toei Subway stations, find the ticket machines for visitors marked 'Pick up your ticket', press 'QR code' and scan your voucher. "
        'The station offices at most Tokyo Metro stations can exchange it too',
     '羽田機場、成田機場都沒有這種售票機，機場不能換；從機場到能換票的車站，車資要自己付':
        "Neither Haneda nor Narita Airport has these machines, so you can't exchange at the airport; "
        'you pay the fare from the airport to a station where you can exchange',
     '官方販售站：還沒兌換可以退，每筆收 220 円手續費': 'Official sales site: refundable before exchange, for a ¥220 fee per order',
     '線上買 QR 電子票': 'Buy a QR e-ticket online',
     '2026/3/25 起手機上的 QR code 可以直接刷閘門，不用換票':
        'Since March 25, 2026, you can scan the QR code on your phone at the gates, with no exchange',
     '要先在票券畫面按「開始使用」；截圖或列印不能用，手機要能上網；少數車站閘門沒有 QR 讀取機，要找站務員':
        "Press 'Start using' on the ticket screen first. Screenshots and printouts don't work, and your phone needs an internet connection. "
        "A few stations' gates have no QR reader; ask station staff there",
     '官方販售站：同一筆付款的票全部沒用過才能退，收 220 円手續費，一張用了整筆都不能退':
        'Official sales site: refundable only if every ticket in the same payment is unused, for a ¥220 fee; once one is used, none of the order can be refunded',
     'PASMO 版': 'PASMO version',
     '只在新宿站、池袋站的東京 Metro 定期券售票處賣，把票載進 PASMO':
        'Sold only at the Tokyo Metro commuter pass offices at Shinjuku and Ikebukuro stations, loaded onto a PASMO card',
     '從購買的時間開始算；Suica、Welcome Suica 不能用': "Starts from the time you buy it; Suica and Welcome Suica can't be used",
     # QR stations
     '北千住（日比谷線）': 'Kita-Senju (Hibiya Line)', '中目黒': 'Naka-Meguro', '中野': 'Nakano', '西船橋': 'Nishi-Funabashi',
     '代々木上原': 'Yoyogi-Uehara', '和光市': 'Wakoshi', '渋谷（半蔵門線・副都心線）': 'Shibuya (Hanzomon and Fukutoshin lines)',
     '押上（浅草線）': 'Oshiage (Asakusa Line)', '目黒（三田線・南北線）': 'Meguro (Mita and Namboku lines)', '新宿（新宿線）': 'Shinjuku (Shinjuku Line)',
     # airport
     '羽田機場第 3 航廈 2 樓': 'Haneda Airport Terminal 3, 2F',
     '東京觀光情報中心（24 小時）、京急旅遊服務中心（8:00～22:00）':
        'Tokyo Tourist Information Center (24 hours) and Keikyu Tourist Information Center (8:00 to 22:00)',
     '成田機場第 1、第 2 航廈 1 樓入境大廳': 'Narita Airport Terminals 1 and 2, arrivals lobby, 1F',
     '官方資料列了販售點，但沒寫是哪個櫃台與營業時間':
        "The official list includes sales points here but doesn't say which counter or its hours",
     '羽田第 1、第 2 航廈官方販售清單沒有列': "Haneda Terminals 1 and 2 aren't on the official list of sales points",
     # combo
     'Skyliner 單程＋Tokyo Subway Ticket': 'Skyliner one way',
     'Skyliner 來回＋Tokyo Subway Ticket': 'Skyliner round trip',
     '成田機場的京成 Skyliner 櫃台': 'the Keisei Skyliner counters at Narita Airport',
     '京成官網': "Keisei's official site",
     'Skyliner 單程原價 2,580 円。套票只在京成等其他公司賣，東京 Metro 和都營的車站不賣':
        "A regular Skyliner one-way ticket is ¥2,580. The sets are sold only by Keisei and other companies, not at Tokyo Metro or Toei stations",
     '在 Bic Camera 與 Sofmap 指定店家免稅買家電時出示 Tokyo Subway Ticket，退稅之外最多再折 7%':
        'At designated Bic Camera and Sofmap stores, show your Tokyo Subway Ticket when buying electronics tax-free and get up to 7% off on top of the tax exemption',
     # KKday
     '有實體票（到旅客專用售票機換）和電子票（QR code 直接進站）兩種':
        'Paper ticket (exchanged at the ticket machines for visitors) or e-ticket (scan the QR code at the gates)',
     '不可取消': "Can't be cancelled",
     '一次買多張只會有一個 QR code，換票時會一次全部換出來':
        'If you buy several tickets in one order, there is only one QR code, and all of them are issued at once when you exchange',
    }

    def _ets_t(s):
        e = _ETS_T.get(s)
        if e is None:
            _en_todo.append(f'東京地鐵券：「{s[:20]}」沒有英文')
        return e

    def _ets_lc(s):
        s = s or ''
        return s[:1].lower() + s[1:]

    def _ets_tt(s):
        return html.escape(_ets_t(s) or '')

    def _ets_li(label, text):
        return f'<li><b>{html.escape(label)}</b>: {html.escape(text)}</li>' if text else ''

    def _ets_ymd(d):
        return f'{_EN_MON[d.month - 1]} {d.day}, {d.year}'

    _ets_from = _ets_ymd(_ts_from)
    _ets_way = {w['name']: w for w in TST['ways']}
    _ets_w1 = TST['ways'][1]
    _ets_others = [(n, p, s) for n, p, s in TST['others'] if _ETS_T.get(n) and _ETS_T.get(s)]
    for _n, _p, _s in TST['others']:
        _ets_t(_n), _ets_t(_s)

    _ets_faq = [
     ('How much is the Tokyo Subway Ticket?',
      f'The 72-hour ticket is ¥{_ts_p[2][1]:,} for adults and ¥{_ts_p[2][2]:,} for children; 48 hours ¥{_ts_p[1][1]:,} and 24 hours ¥{_ts_p[0][1]:,}. '
      f'Prices went up on {_ets_from}; the 72-hour ticket used to be ¥{TST["price_old"][2]:,}.'),
     ('What does it cover? Can I ride JR?',
      f'{_ets_t(TST["scope"]) or ""}. {_ets_t(TST["scope_jr"]) or ""}. {_ets_t(TST["scope_through"]) or ""}.'),
     ('How are the 72 hours counted?',
      f'{_ets_t(TST["valid"]) or ""}. For example, if you first go through a gate at 15:00 on day one, a 72-hour ticket lasts until 15:00 on day four.'),
     ('Where can I buy it, and do I need my passport?',
      f'At a counter in Japan: {_ets_lc(_ets_t(TST["stamp"]["rule"]))}. {_ets_t(TST["stamp"]["gate"]) or ""}. '
      f'{_ets_t(TST["stamp"]["online"]) or ""}.'),
     ('Can I exchange a ticket bought online at Narita or Haneda?',
      f'No. {_ets_t(_ets_w1["note"]) or ""}. To exchange: {_ets_lc(_ets_t(_ets_w1["where"]))}. '
      "If you buy the QR e-ticket, you don't need to exchange anything; scan it at the gates."),
     ('Can I buy it at the airport?',
      "Yes, as a paper ticket from a counter (you need the passport stamp): "
      + '; '.join(f'{_ets_t(a)}: {_ets_t(b)}' for a, b in TST['airport'] if _ETS_T.get(a) and _ETS_T.get(b))
      + f'. {_ets_t(TST["airport_note"]) or ""}.'),
     ('Is the Tokyo Subway Ticket worth it?',
      f'Using the shortest Tokyo Metro IC fare of ¥{_ts_min_ic}, you break even at '
      + ', '.join(f'{n} rides on the {h}-hour ticket' for h, a, n in _ts_be)
      + f'. If you only ride Tokyo Metro, the Tokyo Metro 24-hour Ticket is cheaper at ¥{_ts_m24:,}, and anyone can buy it.'),
     ('Can I get a refund?',
      '; '.join(f'{_ets_t(w["name"])}: {_ets_lc(_ets_t(w["refund"]))}'
                for w in TST['ways'] if w['refund'] and _ETS_T.get(w['name']) and _ETS_T.get(w['refund']))
      + f'. KKday: {_ets_lc(_ets_t(_ts_kk["cancel"]))}.'),
     ('How do child tickets work?', f'{_ets_t(TST["child"]) or ""}.'),
    ]
    _ets_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}
                                         for q, a in _ets_faq]}, ensure_ascii=False)

    _ets_ways = ''
    for _w in TST['ways']:
        _wn = _ets_t(_w['name'])
        if not _wn:
            continue
        _ets_ways += (f'<h3>{html.escape(_wn)}</h3><ul class="lede">' + _ets_li('Where', _ets_t(_w['where']))
                      + _ets_li('Watch out for', _ets_t(_w['note']))
                      + (_ets_li('Refunds', _ets_t(_w['refund'])) if _w['refund'] else '') + '</ul>')
    _ets_qr = ', '.join(e for e in (_ets_t(s) for s in TST['qr_no_reader']) if e)
    _ets_combo = ''
    for _c in TST['combo']:
        _cn = _ets_t(_c['name'])
        if not _cn:
            continue
        _ets_combo += (f'<tr><td class="nm"><b>{html.escape(_cn)}</b></td>'
                       + ''.join(f'<td class="nm">¥{p:,}</td>' for p in _c['price']) + '</tr>')
    _ets_kk = [{'provider': 'kkday', 'id': _ts_kk['id'], 'url': f'https://www.kkday.com/en/product/{_ts_kk["id"]}',
                'name': 'Tokyo Subway Ticket (24, 48 or 72 hours)', 'area': 'Tokyo', 'note': ''}]

    _ets_html = (
      en_head(f'Tokyo Subway Ticket: ¥{_ts_p[0][1]:,} / ¥{_ts_p[1][1]:,} / ¥{_ts_p[2][1]:,} for 24/48/72 Hours, Passport Stamp, Airport Exchange and Break-even Rides',
              f'The Tokyo Subway Ticket costs ¥{_ts_p[0][1]:,}, ¥{_ts_p[1][1]:,} or ¥{_ts_p[2][1]:,} for 24, 48 or 72 hours, for unlimited rides on Tokyo Metro '
              "and the Toei Subway, but not JR. The official rules: the passport stamp you need at a counter, why online vouchers can't be exchanged at Narita "
              'or Haneda, how QR e-tickets work, refunds, and how many rides it takes to break even.',
              '/tokyo/subway-ticket/', '<script type="application/ld+json">' + _ets_ld + '</script>')
      + en_topnav('/tokyo/subway-ticket/')
      + '<h1>Tokyo Subway Ticket: how to buy it and where to exchange it</h1>'
      + '<p class="lede">The Tokyo Subway Ticket is a 24, 48 or 72-hour pass for visitors, with unlimited rides on every line of both Tokyo subway '
        "operators, Tokyo Metro and the Toei Subway. Prices and rules below are from Tokyo Metro's official site and its official guide (PDF), "
        f'checked on {_ets_ymd(_ts_D(TST["checked"]))}.</p>'
      + '<div class="tldr"><ul>'
        f'<li><b>¥{_ts_p[0][1]:,} / ¥{_ts_p[1][1]:,} / ¥{_ts_p[2][1]:,} for 24 / 48 / 72 hours</b>; prices went up on {_ets_from}.</li>'
        "<li><b>No JR</b>: only Tokyo Metro and the Toei Subway, so not the Yamanote Line.</li>"
        "<li><b>Buying at a counter in Japan needs a 'Temporary Visitor' stamp in your passport</b>. The automated immigration gates don't stamp, "
        "and without the stamp you can't buy it.</li>"
        "<li><b>Vouchers bought online can't be exchanged at Narita or Haneda</b>: use the visitor ticket machines at stations in the city. QR e-tickets need no exchange.</li>"
        f'<li><b>Break-even</b>: at the shortest fare of ¥{_ts_min_ic}, {_ts_be[0][2]} rides for the 24-hour ticket, {_ts_be[2][2]} rides over three days for the 72-hour ticket.</li>'
        '</ul></div>'
      + '<h2>Prices</h2>'
      + '<div class="tw"><table><tr><th>Ticket</th><th>Adult</th><th>Child (6 to 11)</th><th>Old price (adult)</th></tr>'
        + ''.join(f'<tr><td class="nm"><b>{h} hours</b></td><td class="nm">¥{a:,}</td><td class="nm">¥{c:,}</td>'
                  f'<td class="nm">¥{o:,}</td></tr>' for (h, a, c), o in zip(_ts_p, TST['price_old']))
        + '</table></div>'
      + f'<p class="disc">{_ets_tt(TST["child"])}. Paper, QR e-ticket and PASMO versions cost the same. The old prices applied before {_ets_from}; '
        'older guides online still quote them.</p>'
      + '<h3>Other subway day passes</h3><ul class="lede">'
        + ''.join(_ets_li(f'{_ets_t(n)} (¥{p:,})', _ets_t(s)) for n, p, s in _ets_others)
        + '</ul>'
      + '<h2>What it covers and how long it lasts</h2><ul class="lede">'
        + _ets_li('Covered', _ets_t(TST['scope'])) + _ets_li('JR', _ets_t(TST['scope_jr']))
        + _ets_li('Through trains', _ets_t(TST['scope_through'])) + _ets_li('How time is counted', _ets_t(TST['valid']))
        + '</ul>'
      + '<h2>Who can buy it, and the passport stamp</h2><ul class="lede">'
        + _ets_li('Who', _ets_t(TST['who'])) + _ets_li('At a counter in Japan', _ets_t(TST['stamp']['rule']))
        + _ets_li('Automated gates', _ets_t(TST['stamp']['gate'])) + _ets_li('Buying online', _ets_t(TST['stamp']['online']))
        + '</ul>'
      + '<h2>Four ways to buy</h2>' + _ets_ways
      + f'<p class="disc">Stations whose gates have no reader for QR e-tickets: {html.escape(_ets_qr)}. At these, ask station staff.</p>'
      + '<h2>Buying at the airport</h2><ul class="lede">'
        + ''.join(_ets_li(_ets_t(a), _ets_t(b)) for a, b in TST['airport'] if _ETS_T.get(a))
        + f'<li>{_ets_tt(TST["airport_note"])}.</li></ul>'
      + '<h3>Skyliner sets (Narita)</h3>'
      + '<div class="tw"><table><tr><th>Skyliner + Tokyo Subway Ticket</th><th>24 hours</th><th>48 hours</th><th>72 hours</th></tr>'
        + _ets_combo + '</table></div>'
      + f'<p class="disc">Adult prices. {_ets_tt(TST["combo_note"])}. The 24-hour one-way set is ¥{_ts_c1_save:,} cheaper than buying both separately. '
        f'Sold at {_ets_tt(_ts_c1["where"])}; source: {_ets_tt(_ts_c1["src"])}.</p>'
      + '<h2>How many rides to break even</h2>'
      + '<div class="tw narrow"><table><tr><th>Ticket</th><th>Price</th><th>Rides at the shortest fare</th></tr>'
        + ''.join(f'<tr><td class="nm"><b>{h} hours</b></td><td class="nm">¥{a:,}</td><td class="nm">{n}</td></tr>' for h, a, n in _ts_be)
        + '</table></div>'
      + f'<p class="disc">Based on the Tokyo Metro IC fare for 1 to 6 km, ¥{_ts_min_ic} (¥{_ts_min_tk} with a paper ticket); the further you ride, the sooner '
        f'you break even. Tokyo Metro 7 to 11 km is ¥{TST["metro_fare"][1][2]} by IC. If you only ride Tokyo Metro, its own 24-hour ticket at ¥{_ts_m24:,} '
        f'is cheaper than the 24-hour Tokyo Subway Ticket; you only need the Tokyo Subway Ticket for Toei lines. The Tokyo Metro and Toei one-day ticket '
        f'at ¥{_ts_one:,} covers one set day only and costs more than the 24-hour ticket.</p>'
      + f'<p class="lede">{_ets_tt(TST["bic"])}.</p>'
      + '<h2>Official site or KKday</h2>'
      + '<div class="tw"><table><tr><th>Where you buy</th><th>Ticket type</th><th>Cancellation</th><th>Watch out for</th></tr>'
        '<tr><td class="nm"><b>Official sales site</b></td><td class="nm">QR e-ticket, or a voucher to exchange</td>'
        '<td class="nm">Unused: ¥220 refund fee</td><td class="nm">The buy button on Tokyo Metro\'s official site links here</td></tr>'
        f'<tr><td class="nm"><b>KKday</b></td><td class="nm">{_ets_tt(_ts_kk["type"])}</td>'
        f'<td class="nm">{_ets_tt(_ts_kk["cancel"])}</td><td class="nm">{_ets_tt(_ts_kk["note"])}</td></tr>'
        '</table></div>'
      + "<p class=\"disc\">Paper tickets are always exchanged at the visitor ticket machines at stations in the city, not at the airport. "
        "Whether you need to show the passport stamp when buying online isn't stated officially.</p>"
      + '<h2>Where to buy</h2>'
      + f'<ul class="lede"><li><a href="{html.escape(TST["src_shop"])}" target="_blank" rel="nofollow noopener">The official sales site\'s QR e-ticket</a> '
        '(the link opens the Traditional Chinese version): yen prices, and your credit card needs 3-D Secure. No commission for this site.</li>'
        f'<li><a href="{html.escape(TST["src_official"])}" target="_blank" rel="nofollow noopener">Tokyo Metro\'s Tokyo Subway Ticket page</a> '
        '(in Traditional Chinese): the official explanation.</li></ul>'
      + adbox_tickets(_ets_kk, 'en_tokyo-subway-ticket', 'Tokyo Subway Ticket on KKday',
                      'Paper ticket or QR e-ticket', "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)
      + faq_visible(_ets_faq, 'FAQ'))
    _ets_see = [(u, t, s) for u, t, s in (
        ('/japan-hakone-freepass/', '🚠 Hakone Freepass', 'A day out from Shinjuku'),
        ) if EN_PAGES.get(u)]
    if _ets_see:
        _ets_html += ('<h2>See also</h2><div class="cities">'
                      + ''.join(f'<a class="ct" href="{U(EN_PAGES[u])}"><b>{t}</b><s>{s}</s></a>' for u, t, s in _ets_see) + '</div>')
    _ets_html += ('<p class="disc">Prices, coverage and rules are as given on Tokyo Metro\'s official site, and this summary may have gaps. '
                  'This page is not affiliated with Tokyo Metro or the Toei Subway.</p>'
                  + en_foot(True))
    write('en/tokyo/subway-ticket/index.html', _ets_html)
    pages.append(('/en/tokyo/subway-ticket/', 0.6))
