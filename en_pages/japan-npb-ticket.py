# page: /japan-npb-ticket/ | Pro baseball (NPB): how to buy tickets for all 12 teams | Shows and entertainment
# 職棒英文版。資料同 npb.json；英文翻譯放在這個檔：球團以 ja 名稱對應，其他以中文 name 對應。
# _ENB_OF 是翻譯當時 npb.json（不含 checked，球團不含 tw、tw_src）的雜湊：中文改了會在建置時印「英文版待更新」，
# 對不上的那一項英文頁先不放。改完英文後把 _ENB_OF 換成建置印出的新雜湊。
# 英文頁不放「台灣球員在哪一隊」那一段與那一題 FAQ（讀者不是台灣人）；購票入口裡提到台灣售票網的部分也拿掉。
if os.path.exists('npb.json'):
    _ENB = json.load(open('npb.json', encoding='utf-8'))
    _ENB_OF = 'fa7dce6f'  # 12/3 只拿掉 1% 清單的 89 Park（英文版本來就會跳過 1% 商品）
    _enb_src = {k: v for k, v in _ENB.items() if k != 'checked'}
    _enb_src['teams'] = [{k: v for k, v in t.items() if k not in ('tw', 'tw_src')} for t in _ENB['teams']]
    _enb_h = hashlib.sha1(json.dumps(_enb_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _enb_h != _ENB_OF:
        _en_todo.append(f'職棒：npb.json 改過（新雜湊 {_enb_h}），對照 _ENB_TEAM 等英文更新後改 _ENB_OF')

    # 球團：ja → dict(英文欄位)
    def _enb_t(name, stadium, city, station, intl, pay, pickup, outfield, sale, resale):
        return dict(name=name, stadium=stadium, city=city, station=station, intl=intl, pay=pay, pickup=pickup,
                    outfield=outfield, sale=sale, resale=resale)
    _ENB_TEAM = {
        '読売ジャイアンツ': _enb_t('Yomiuri Giants', 'Tokyo Dome', 'Tokyo', 'JR Suidobashi Station; Korakuen Station (Tokyo Metro)',
            'English and Traditional Chinese ticket pages; the team says overseas users may not be able to buy properly on the Japanese page '
            'and should use the English one',
            'Credit card (VISA, Mastercard, JCB, AMEX) or payment at a 7-Eleven in Japan; ¥220 fee per ticket',
            'QR e-ticket, or a paper ticket from a 7-Eleven in Japan (¥150 per ticket)',
            'Outfield reserved ¥2,300 / ¥2,600 / ¥2,900 (three price levels by date); outfield standing ¥1,500 to ¥1,800',
            'Six opening games: general sale Feb 14 (Sat), 11:00', 'Not stated'),
        '東京ヤクルトスワローズ': _enb_t('Tokyo Yakult Swallows', 'Meiji Jingu Stadium', 'Tokyo',
            'About 5 minutes on foot from exit 3 of Gaiemmae Station (Tokyo Metro Ginza Line)',
            'English ticket page Swallows Ticket (QUICKぴあ): Apple Pay and Google Pay only; e-tickets, no convenience-store pickup needed',
            'スワチケ: credit card (3D Secure required), 7-Eleven, FamilyMart; stadium windows take JCB, Mastercard, VISA, Diners, AMEX',
            'QR e-ticket, 7-Eleven, FamilyMart, or by post (¥990)',
            'Outfield B reserved, starting prices ¥2,100 to ¥2,900',
            'Games from Mar 31 to Apr 19 on sale Feb 21 (Sat), 11:00, then one batch a month',
            'Yes: QR tickets can be resold within スワチケ, at no more than the original price'),
        '横浜DeNAベイスターズ': _enb_t('Yokohama DeNA BayStars', 'Yokohama Stadium', 'Yokohama', '2 minutes on foot from JR Kannai Station',
            'ベイチケ can switch to English, Simplified Chinese, Traditional Chinese or Korean; the ticket page also links to an English ticket site',
            'Credit card, payment at 7-Eleven (¥350 per transaction), DeNA Pay; ¥110 system fee per ticket',
            'QR e-ticket, or 7-Eleven pickup (¥160 per ticket)',
            'No fixed prices listed; go by the purchase screen, and prices change after release',
            'Mar 27 to 29 games on sale Feb 14 (Sat), 12:00; the season is sold in 8 batches',
            'Yes: ベイチケリセール (e-tickets), with upper and lower price limits'),
        '中日ドラゴンズ': _enb_t('Chunichi Dragons', 'Vantelin Dome Nagoya', 'Nagoya',
            'About 5 minutes on foot from exit 1 of Nagoya Dome-mae Yada Station (subway Meijo Line)',
            'English ticket page Dragons Ticket (QUICKぴあ): Apple Pay and Google Pay only',
            'ドラチケ: credit card or payment at FamilyMart; stadium windows take cash or credit card',
            'QR e-ticket (credit card payment only), FamilyMart pickup, or by post (¥990); the ticket machines at the stadium are no longer in use',
            'Outfield cheering seats ¥1,800 / ¥2,200 / ¥2,600 (three levels by date), plus 20 dynamic-pricing days',
            'First batch: general sale Feb 28 (Sat), 10:00',
            'Yes: Dragons official resale, priced between the original price and the original price plus 10%'),
        '阪神タイガース': _enb_t('Hanshin Tigers', 'Hanshin Koshien Stadium', 'Nishinomiya, Hyogo', 'Koshien Station (Hanshin Railway)',
            'Not stated',
            'Credit card, or payment at a LAWSON or MINISTOP store; the advance-sale windows at the stadium take JCB, VISA and Mastercard only',
            'Card payers get a QR code and exchange it for a ticket at the ticket office next to Gate 9 at Koshien (some games allow entry '
            'with the QR code directly); store payers collect at a Loppi machine and must give their registered phone number',
            'See the Hanshin official site', 'See the Hanshin official site',
            'Not stated; the 甲チケ terms ban resale above face value'),
        '広島東洋カープ': _enb_t('Hiroshima Toyo Carp', 'MAZDA Zoom-Zoom Stadium Hiroshima', 'Hiroshima',
            'About 10 minutes on foot from the south exit of JR Hiroshima Station',
            'English buying guide; it lists online sellers including QUICKPIA and also suggests buying at the stadium windows. '
            'The team says tickets are not mailed overseas',
            'Official site: credit card (JCB, VISA, Mastercard, AMEX, Diners; 3D Secure required), bank transfer, LAWSON, MINISTOP; '
            'stadium windows take cash or credit card',
            "E-ticket, home delivery (¥700), LAWSON, MINISTOP; tickets bought online can't be collected at the stadium windows",
            'Outfield reserved ¥2,500; the cheapest is infield unreserved at ¥1,900',
            'On sale Mar 1 (Sun), 8:00 on the official site and ticket sites; stadium windows from Mar 6', 'Not stated'),
        '福岡ソフトバンクホークス': _enb_t('Fukuoka SoftBank Hawks', 'Mizuho PayPay Dome Fukuoka', 'Fukuoka',
            'About 15 minutes on foot from exit 3 of Tojinmachi Station (Fukuoka City Subway)',
            'Traditional Chinese, English, Simplified Chinese and Korean pages; the buy buttons link to outside ticket sellers, including Tickets in Japan',
            'Credit card (VISA, Mastercard, JCB, AMEX, Diners; 3D Secure required), PayPay, payment at 7-Eleven',
            'QR e-ticket (credit card or PayPay only), 7-Eleven pickup, or the ticket machines at the dome',
            'Outfield reserved at lottery prices ¥1,900 to ¥3,900 (by date); dynamic pricing from the first-come sale onward',
            'Lotteries and first-come sales in batches by membership level; no single general sale date',
            'Yes: タカチケット official resale; sellers can only set a minimum price'),
        '北海道日本ハムファイターズ': _enb_t('Hokkaido Nippon-Ham Fighters', 'ES CON FIELD HOKKAIDO', 'Kitahiroshima, Hokkaido',
            'JR Kitahiroshima Station, then walk or take the shuttle bus',
            'Official Traditional Chinese site and buying guide; its FAQ says Fチケ has Traditional Chinese and English interfaces, and it also '
            'lists outside sellers such as Tickets in Japan and FamiTicket',
            'Credit card (VISA, Mastercard, JCB, AMEX, Diners), PayPay. The Traditional Chinese FAQ says overseas cards work, but the buying '
            'guide says cards not issued in Japan may not be usable',
            'QR e-ticket, email, LINE, print at home, or by post; no convenience-store pickup',
            'The official seat page lists no prices; they change by date, so go by the Fチケ screen',
            'Six opening games: general sale Jan 18; first half of the season Feb 15, second half Mar 29 (all at 10:00)',
            'Yes: Fighters official resale within Fチケ (e-tickets)'),
        '千葉ロッテマリーンズ': _enb_t('Chiba Lotte Marines', 'ZOZO Marine Stadium', 'Chiba',
            'About 15 minutes on foot from JR Kaihin-Makuhari Station (Keiyo Line)', 'Not stated',
            'Credit card, payment at 7-Eleven or FamilyMart (¥330 fee), PayPay, M points',
            'QR e-ticket, stadium window (¥220), 7-Eleven or FamilyMart (¥165), or by post (¥990)',
            'Dynamic pricing for every seat; the team only shows a reference color chart',
            'Games from opening day to Apr 23: online Feb 25 (Wed), 10:00',
            'Yes: Chiba Lotte Marines official resale, run by チケット流通センター'),
        '東北楽天ゴールデンイーグルス': _enb_t('Tohoku Rakuten Golden Eagles', 'Rakuten Mobile Saikyo Park Miyagi', 'Sendai',
            'About 5 minutes on foot from Miyaginohara Station (JR Senseki Line)',
            'The official site links to English and Traditional Chinese pages, which showed as under maintenance on Nov 25',
            'Credit card (single payment), payment at 7-Eleven (¥220 per transaction, up to 4 days before the game); Rakuten membership required',
            'QR e-ticket (free), or 7-Eleven pickup (¥165 per ticket)',
            'No prices on the official page; they vary by date and seat type',
            'March and April games on sale Feb 22 (Sun), 10:00, then one batch a month',
            'Yes: e-tickets can be listed on みんなのチケットマーケットプレイス'),
        '埼玉西武ライオンズ': _enb_t('Saitama Seibu Lions', 'Belluna Dome', 'Tokorozawa, Saitama', 'Right outside Seibu Kyujo-mae Station (Seibu Railway)',
            'Official Traditional Chinese site, whose ticket buttons link to JRECTT and KKday; the ticket menu also has Tickets in Japan (in English)',
            'Credit card, PayPay, L points, payment at 7-Eleven (¥270 per transaction)',
            'QR e-ticket, or 7-Eleven pickup (¥140 per ticket)',
            'Five price levels by date; outfield reserved C (left field) up to ¥5,300 for adults; aisle seats ¥500 extra',
            'Games from Mar 31 to Apr 30: general sale Feb 23 (Mon), then one batch a month',
            'Yes: Lions official resale, plus one run by チケ流'),
        'オリックス・バファローズ': _enb_t('Orix Buffaloes', 'Kyocera Dome Osaka', 'Osaka',
            'Dome-mae Chiyozaki Station (Osaka Metro Nagahori Tsurumi-ryokuchi Line); Dome-mae Station (Hanshin Namba Line)', 'Not stated',
            'Credit card (VISA, Mastercard, JCB, Diners, AMEX); the team says prepaid cards, debit cards and cards without 3D Secure may be declined',
            'QR e-ticket (no fee), paper ticket at the stadium (¥100 per ticket), by post, or 7-Eleven pickup',
            'Outfield reserved base price ¥2,000 (free members); actual prices vary',
            'March and April games on sale Feb 18 (Wed), 12:00, then one batch a month',
            'Yes: Orix Buffaloes official resale by チケ流'),
    }
    _ENB_SEASON = {
        '開幕': ('Opening day', 'Mar 26 (Fri): the Central League and Pacific League open on the same day'),
        '交流戰': ('Interleague play', 'Jun 1 (Tue) to Jun 24 (Thu), including reserve days'),
        '明星賽': ('All-Star Games', 'Jul 21 (Wed) at Mizuho PayPay Dome, Fukuoka; Jul 22 (Thu) at ZOZO Marine Stadium, Chiba'),
        '日本一系列賽': ('Japan Series', 'Game 1 on Oct 23 (Sat); Game 7, if needed, on Oct 31 (Sun)'),
    }
    # 已公布的 2027 開賣：(中文球團名, date) → 英文說明
    _ENB_SALE = {
        ('北海道日本火腿鬥士', '2026-11-29'):
            "'Super early sale' of 3rd-floor STAR LEVEL infield seats for 65 games from Apr 13 to Sep 29, 2027: fan club members by tier from "
            'Nov 25, general sale Nov 29 (Sun) at 10:00; up to 9 tickets per account per game in this batch',
        ('北海道日本火腿鬥士', '2026-12-23'):
            'Lottery for the six 2027 opening games, Dec 23 to Jan 5. First-come sales: first half of the season in mid-February, '
            'second half in late March, September games in late May',
        ('福岡軟銀鷹', '2026-11-22'):
            "'2027 Opening Series special ticket' on sale from Nov 22 at 10:00: one of the three opening games plus one April weekday game "
            'as a set, from ¥2,900, limited numbers',
    }
    _ENB_LAW = {
        '哪些票不能高價轉賣': ('Which tickets are covered',
            "Japan's Ticket Resale Prohibition Act (チケット不正転売禁止法) covers 'specified performance tickets': at sale, the ticket states that "
            "resale without the organizer's consent is banned, it specifies the date and the seat or the person entering, and the buyer's name and "
            'contact details are confirmed. Sports events count too, but only those held in Japan.'),
        '什麼行為違法': ("What's illegal",
            "Reselling as a business above face value without the organizer's consent, and buying tickets in order to resell them. The Agency for "
            "Cultural Affairs' Q&A says even a single resale may count as a business if an intent to resell repeatedly can be seen. "
            "Penalties are up to 1 year's imprisonment, a fine of up to ¥1 million, or both."),
        '買到轉賣票的風險': ('The risk of buying a resold ticket',
            "The Agency for Cultural Affairs' Q&A says a ticket bought on a resale site can get you refused entry, removed partway through, "
            "or asked to pay damages. If you can't go, use the organizer's official resale."),
    }
    _ENB_KK = {'187357': ('Koshien Museum of History ticket', 'Nishinomiya, Hyogo'),
               '770575': ('Sadaharu Oh Baseball Museum 89 Park ticket', 'Fukuoka')}

    _enb_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _enb_days = lambda n: '1 day' if n == 1 else f'{n} days'

    def _enb_lk(u, t='Source'):
        if not u:
            return ''
        lang = ('zh' if any(x in u for x in ('/traditional-c', '/taiwanese', '/zh-tw')) else
                'en' if ('/en/' in u or '_en/' in u) else 'ja')
        note = {'zh': ' (in Chinese)', 'en': '', 'ja': ' (in Japanese)'}[lang]
        return f'<a href="{html.escape(u)}" target="_blank" rel="nofollow noopener" hreflang="{lang}">{html.escape(t)}</a>{note}'

    _enb_dim = lambda s: (f'<small style="color:var(--dim)">{html.escape(s)}</small>' if s == 'Not stated' else html.escape(s))

    _enb_T = []
    for _t in _ENB['teams']:
        _e = _ENB_TEAM.get(_t['ja'])
        if not _e:
            _en_todo.append(f'職棒：球團「{_t["ja"]}」沒有英文')
            continue
        _enb_T.append((_t, _e))
    _enb_zh2en = {t['zh']: e['name'] for t, e in _enb_T}
    _enb_open = datetime.date.fromisoformat(_ENB['season']['opening'])
    _enb_ndays = (_enb_open - _enb_today).days
    _enb_intl = [(t, e) for t, e in _enb_T if t['intl_yes']]
    _enb_dyn = [(t, e) for t, e in _enb_T if t['dyn']]

    _enb_sales = []
    for _s in _ENB['sales_2027']:
        _stop = _s.get('end') or _s.get('until')
        if _stop and _enb_today > datetime.date.fromisoformat(_stop):
            continue
        _txt = _ENB_SALE.get((_s['team'], _s['date']))
        if not _txt or _s['team'] not in _enb_zh2en:
            _en_todo.append(f'職棒：開賣「{_s["team"]} {_s["date"]}」沒有英文')
            continue
        _d = datetime.date.fromisoformat(_s['date'])
        _st = f'in {_enb_days((_d - _enb_today).days)}' if _d > _enb_today else ('today' if _d == _enb_today else 'started')
        _enb_sales.append((_s, _d, _st, _enb_zh2en[_s['team']], _txt))
    _enb_next = next((x for x in sorted(_enb_sales, key=lambda x: x[1]) if x[1] >= _enb_today), None)

    _enb_season_rows = ''
    for _x in _ENB['season']['items']:
        _e = _ENB_SEASON.get(_x['name'])
        if not _e:
            _en_todo.append(f'職棒：時程「{_x["name"]}」沒有英文')
            continue
        _enb_season_rows += f'<tr><td class="nm"><b>{html.escape(_e[0])}</b></td><td>{html.escape(_e[1])}</td></tr>'
    _enb_season = '<div class="tw"><table><tr><th>Event</th><th>Dates</th></tr>' + _enb_season_rows + '</table></div>'

    _enb_t1 = ('<div class="tw"><table><tr><th>Team</th><th>Home ballpark</th><th>Official ticket site</th><th>Page for foreign visitors</th></tr>'
               + ''.join(f'<tr><td class="nm"><b>{html.escape(e["name"])}</b></td>'
                         f'<td>{html.escape(e["stadium"])}<br><small>{html.escape(e["city"])}</small></td>'
                         f'<td>{_enb_lk(t["site_url"], t["site"])}</td>'
                         f'<td>{_enb_dim(e["intl"])}' + (f' ({_enb_lk(t["intl_url"], "link")})' if t['intl_url'] else '') + '</td></tr>'
                         for t, e in _enb_T)
               + '</table></div>')

    def _enb_cell(txt, src):
        return _enb_lk(src, txt) if txt.startswith('See ') else html.escape(txt) + ' (' + _enb_lk(src) + ')'

    _enb_t2 = ('<div class="tw"><table><tr><th>Team</th><th>Outfield prices (2026 season)</th><th>2026 first release (last season, for reference)</th></tr>'
               + ''.join(f'<tr><td class="nm"><b>{html.escape(e["name"])}</b>'
                         + ('<br><small class="xbadge">Dynamic pricing</small>' if t['dyn'] else '') + '</td>'
                         f'<td>{_enb_cell(e["outfield"], t["price_src"])}</td><td>{_enb_cell(e["sale"], t["sale_src"])}</td></tr>'
                         for t, e in _enb_T)
               + '</table></div>')

    _enb_cards = '<ul class="xl">' + ''.join(
        f'<li><div class="xh"><span class="xn">{html.escape(e["name"])}</span>'
        f'<span class="xbadge">{"Central League" if t["lg"] == "セ" else "Pacific League"}</span></div>'
        f'<div class="xt"><b>Getting there</b>: {html.escape(e["station"])}<br>'
        f'<b>Payment</b>: {html.escape(e["pay"])}<br>'
        f'<b>Tickets</b>: {html.escape(e["pickup"])}<br>'
        f'<b>Official resale</b>: {_enb_dim(e["resale"])}</div>'
        f'<div class="xw">{_enb_lk(t["pay_src"], "Payment and pickup source")}'
        + (f' · {_enb_lk(t["resale_src"], "Resale source")}' if t['resale_src'] else '') + '</div></li>'
        for t, e in _enb_T) + '</ul>'

    _enb_law = ''
    for _x in _ENB['law']:
        _e = _ENB_LAW.get(_x['name'])
        if not _e:
            _en_todo.append(f'職棒：法律「{_x["name"]}」沒有英文')
            continue
        _enb_law += (f'<li><div class="xh"><span class="xn">{html.escape(_e[0])}</span></div><div class="xt">{html.escape(_e[1])}</div>'
                     f'<div class="xw">{_enb_lk(_x["src"])}' + (f' · {_enb_lk(_x["src2"], "The Act")}' if _x.get('src2') else '') + '</div></li>')
    _enb_law = '<ul class="xl">' + _enb_law + '</ul>'

    _enb_salel = ('<ul class="xl">' + ''.join(
        f'<li><div class="xh"><span class="xn">{html.escape(nm)}</span><span class="xbadge">{html.escape(st)}</span></div>'
        f'<div class="xt">{html.escape(tx)}</div><div class="xw">{_enb_lk(s["src"])}</div></li>'
        for s, d, st, nm, tx in _enb_sales) + '</ul>') if _enb_sales else ''

    _enb_kk = []
    for _it in _ENB.get('kkday') or []:
        if _KK1 and str(_it['id']) in _KK1:
            continue
        _e = _ENB_KK.get(str(_it['id']))
        if not _e:
            _en_todo.append(f'職棒：KKday 商品 {_it["id"]} 沒有英文名稱')
            continue
        _enb_kk.append({'provider': 'kkday', 'id': _it['id'], 'url': f'https://www.kkday.com/en/product/{_it["id"]}',
                        'name': _e[0], 'area': _e[1], 'note': ''})

    _enb_and = lambda xs: (xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' and ' + xs[-1]) if xs else ''
    _enb_intl_names = _enb_and([e['name'] for t, e in _enb_intl])
    _enb_qp = [e['name'] for t, e in _enb_T if 'Apple Pay' in t['intl']]
    _enb_open_txt = (f'on {_en_md(_ENB["season"]["opening"])}, in {_enb_days(_enb_ndays)}' if _enb_ndays > 0
                     else f'on {_en_md(_ENB["season"]["opening"])}')
    _enb_faq = [
        ('Can foreign visitors buy tickets on Japanese baseball teams\' official sites?',
         f'Yes. {len(_enb_intl)} of the 12 teams have an official ticket page in English or Traditional Chinese: {_enb_intl_names}. '
         'The Giants say overseas users may not be able to buy properly on the Japanese page and should use the English one. '
         + (f'The English ticket pages of the {_enb_and(_enb_qp)} run on QUICKぴあ and take only Apple Pay and Google Pay. ' if _enb_qp else '')
         + "The other teams don't mention a page for foreign visitors."),
        ('When does the 2027 season start, and when do tickets go on sale?',
         f'NPB has announced that the 2027 season opens {_enb_open_txt}, with both leagues starting the same day. Most teams have not yet '
         'announced single-game sale dates; in the 2026 season most teams released their first batch between mid-February and early March, '
         'in several batches rather than the whole season at once.'
         + (' Already announced: ' + '; '.join(f'{nm}: {tx}' for s, d, st, nm, tx in _enb_sales) + '.' if _enb_sales else '')),
        ('How much are outfield tickets?',
         'It depends on the team and the date. In the 2026 season, Giants outfield reserved seats were ¥2,300 to ¥2,900, Carp ¥2,500 and '
         f'Dragons ¥1,800 to ¥2,600. {len(_enb_dyn)} of the 12 teams use dynamic pricing, where prices change with the date, the opponent and '
         'demand, so go by the purchase screen.'),
        ('Is it illegal to buy baseball tickets on a resale site?',
         "Japan's Ticket Resale Prohibition Act covers sports too: reselling as a business above face value without the organizer's consent, or "
         "buying in order to resell, is illegal, with penalties of up to 1 year's imprisonment or a fine of up to ¥1 million. The Agency for Cultural "
         'Affairs says tickets bought on resale sites may be refused at the gate. Most teams have official resale, which is the safer option.'),
    ]
    _enb_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _enb_faq]},
                         ensure_ascii=False)
    _enb_tsub = f'The 2027 season opens {_enb_open_txt}. '
    if _enb_next:
        _enb_tsub += f'Next ticket release: {_enb_next[3]}, {_en_md(_enb_next[0]["date"])} ({_enb_next[2]}). '
    write('en/japan-npb-ticket/index.html',
      en_head('Japanese Baseball Tickets: How to Buy for All 12 NPB Teams, Pages for Foreign Visitors, Outfield Prices and the 2027 Season',
              "How to buy Nippon Professional Baseball tickets: each of the 12 teams' official ticket site, English and other-language ticket pages, "
              f'payment and pickup, outfield prices (2026 season), the 2027 opening day ({_en_md(_ENB["season"]["opening"])}) and announced '
              "release dates, and the legal risk of resold tickets. All from the teams' official sites.",
              '/japan-npb-ticket/', '<script type="application/ld+json">' + _enb_ld + '</script>')
      + en_topnav('/japan-npb-ticket/')
      + '<h1>Pro baseball in Japan: how to buy tickets for all 12 NPB teams</h1>'
      + '<p class="lede">Nippon Professional Baseball (NPB) has 12 teams, six each in the Central League and the Pacific League. Every team runs '
        "its own official ticket site with its own rules. If you're coming from abroad, first check whether the team has a ticket page foreign "
        'visitors can use, which payment methods it takes, and how you get the ticket. '
        f"Everything below is from the teams' and NPB's official sites, checked on {_ENB['checked']}; where they say nothing, this page says 'Not stated'.</p>"
      + '<div class="today"><div class="tday">Check this first</div>'
        f'<div class="tans">{len(_enb_intl)} of the 12 teams have an official ticket page in English or Traditional Chinese</div>'
        f'<div class="tsub">{html.escape(_enb_tsub)}Most prices change by date level or are dynamic; prices below are for the 2026 season.</div></div>'
      + '<div class="tldr"><ul>'
        "<li><b>Buy on the official site:</b> the Giants ask overseas users to use their English ticket page"
        + (f'; the English pages of the {_enb_and(_enb_qp)} take only Apple Pay and Google Pay' if _enb_qp else '') + '.</li>'
        f'<li><b>Prices move:</b> {len(_enb_dyn)} teams use dynamic pricing, so the same seat costs different amounts on different dates.</li>'
        "<li><b>Don't buy resold tickets:</b> Japanese law bans reselling above face value; if the team has official resale, use that.</li>"
        '</ul></div>'
      + '<h2>2027 season dates</h2>' + _enb_season
      + f'<p class="disc">{_enb_lk(_ENB["season"]["src"], "NPB 2027 calendar")} · {_enb_lk(_ENB["season"]["pdf_src"], "Full 2027 schedule")}</p>'
      + ('<h2>2027 ticket releases announced so far</h2>' + _enb_salel
         + "<p class=\"disc\">Other teams haven't announced their 2027 single-game sale dates; they usually do before the season starts.</p>"
         if _enb_sales else '')
      + '<h2>How to buy, team by team</h2>' + _enb_t1
      + '<h2>Outfield prices and release dates</h2>'
      + "<p>The outfield is usually split into home and visiting cheering sections. The Carp's official English page says you can't wear Carp "
        "gear in the visitors' cheering section. Prices and release dates below are for the 2026 season and may change once the 2027 season is announced.</p>"
      + _enb_t2
      + '<h2>Payment, pickup and official resale</h2>' + _enb_cards
      + '<h2>Resold tickets: what Japanese law says</h2>' + _enb_law
      + (adbox_tickets(_enb_kk, 'en_npb', 'Baseball museums next to the ballparks', 'Worth a visit around a game day',
                       "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _enb_kk else '')
      + faq_visible(_enb_faq, 'FAQ')
      + f"<p class=\"disc\">Ticket rules as announced on each team's official site, checked on {_ENB['checked']}. "
        "This site doesn't sell tickets and doesn't buy them on anyone's behalf.</p>"
      + en_foot(bool(_enb_kk)))
    pages.append(('/en/japan-npb-ticket/', 0.6))
