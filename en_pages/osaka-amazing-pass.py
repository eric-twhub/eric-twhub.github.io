# page: /osaka/amazing-pass/ | Osaka Amazing Pass: what's free, what isn't, and how it works | Trains and getting around
# 大阪周遊卡英文版。資料同 osakapass.json；停用公告、樂高免費日沿用中文段算好的 _op_stops／_op_lego／_op_lego_until。
# _EOP_OF 是翻譯當時 osakapass.json（不含 checked、lego_dates、lego_until、bogo_checked、klook 與底線開頭的註記）的雜湊：
# 中文改了會印「英文版待更新」，改完英文後換成新雜湊。設施、私鐵、停用公告以中文字串對應英文，對不上的那一項英文頁先不放。
# 英文頁不放台幣、Klook、eSIM 與機票；KKday 只放中文段本來就有的 12156（英文商品頁）。
if 'OPS' in globals() and '_op_stops' in globals():
    _EOP_OF = 'd504d4ff'
    _eop_src = {k: v for k, v in OPS.items()
                if k not in ('checked', 'lego_dates', 'lego_until', 'bogo_checked', 'klook') and not k.startswith('_')}
    _eop_h = hashlib.sha1(json.dumps(_eop_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eop_h != _EOP_OF:
        _en_todo.append(f'大阪周遊卡：osakapass.json 改過（新雜湊 {_eop_h}），對照英文更新後改 _EOP_OF')

    def _eop_md(d, y=False):
        return f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')

    def _eop_mds(ds):
        out, i = [], 0
        while i < len(ds):
            j = i
            while j + 1 < len(ds) and (ds[j + 1] - ds[j]).days == 1:
                j += 1
            out.append(_eop_md(ds[i]) if i == j else
                       (f'{_eop_md(ds[i])}–{ds[j].day}' if ds[i].month == ds[j].month else f'{_eop_md(ds[i])} to {_eop_md(ds[j])}'))
            i = j + 1
        return ', '.join(out)

    def _eop_li(label, text):
        return f'<li><b>{html.escape(label)}</b>: {html.escape(text)}' + ('' if text.endswith('.') else '.') + '</li>'

    def _eop_lc(s):
        return s[0].lower() + s[1:]

    _EOP_FAC = {
     '大阪城天守閣': ('Osaka Castle Main Tower', 'Free (and the Toyotomi Ishigaki-kan, 豊臣石垣館, the same day); closed Dec 28 to Jan 1'),
     '梅田藍天大廈空中庭園展望台': ('Umeda Sky Building, Kuchu Teien Observatory',
                       'Free if you enter before 15:00; from 15:00, 10% off with the pass'),
     '通天閣展望台': ('Tsutenkaku observation deck', 'Free; exchange the pass for a timed entry ticket at the window on the day'),
     '通天閣 TOWER SLIDER 溜滑梯': ('Tsutenkaku TOWER SLIDER (a slide)', 'Free; 120 cm tall and over, ages 7 to 65'),
     '道頓堀水上觀光船（とんぼりリバークルーズ）': ('Dotonbori river cruise (Tombori River Cruise, とんぼりリバークルーズ)',
                              'Free; exchange for a set departure on site on the day. Evening departures go early, and once a boat is full you can\'t board'),
     '大阪城御座船': ('Osaka Castle Gozabune boat', "Free; exchange for a set departure on site; junior high age and under can't ride alone"),
     '天保山大摩天輪': ('Tempozan Giant Ferris Wheel', 'Free; right next to Kaiyukan'),
     'Captain Line 船（海遊館～環球影城）': ('Captain Line boat (Kaiyukan to Universal Studios Japan)',
                                'Free; exchange at the ticket window before boarding. No sailings at all on days Universal Studios Japan or Kaiyukan is closed'),
     '天王寺動物園': ('Tennoji Zoo', 'Free'),
    }
    _EOP_NOTFREE = {
     '海遊館': ('Kaiyukan aquarium', "Not on the free list or the discount list; you need a separate ticket"),
     '阿倍野 HARUKAS 300 展望台': ('Abeno Harukas 300 observatory', 'Not free; 10% off entry with the pass (not combinable with other discounts)'),
    }
    _EOP_PRIV = {
     '阪急': ('Hankyu', 'Osaka-umeda to Kanzakigawa, Mikuni and Aikawa; Shimo-shinjo to Tenjimbashisuji 6-chome'),
     '阪神': ('Hanshin', 'Osaka-umeda to Amagasaki; Osaka-namba to Amagasaki'),
     '南海': ('Nankai', 'Namba to Nakamozu; Namba to Sakai'),
     '京阪': ('Keihan', 'Yodoyabashi to Sembayashi; Nakanoshima to Temmabashi'),
     '近鐵': ('Kintetsu', 'Osaka-namba to Imazato; Osaka-abenobashi to Yata'),
    }
    _EOP_STOP = {
     '國立國際美術館 2026/11/4～2027/3/31 不能用周遊卡': "National Museum of Art, Osaka: the pass can't be used from Nov 4, 2026 to Mar 31, 2027",
     '大阪今昔館臨時休館到 2027/1/5': 'Osaka Museum of Housing and Living (大阪くらしの今昔館): temporarily closed until Jan 5, 2027',
     '聖瑪麗亞號白天遊船 1/12～2/5 停航': 'Santa Maria daytime cruise: no sailings from Jan 12 to Feb 5',
     '大阪城櫓特別公開只到 11/29（週末假日）': 'Osaka Castle turrets special opening: only until Nov 29 (weekends and holidays)',
     '水上巴士 Aqua-Liner 1～2 月不定期休': 'Aqua-Liner water bus: irregular closures in January and February',
    }

    def _eop_items(xs, table, what):
        out = []
        for n, s in xs:
            e = table.get(n)
            if not e:
                _en_todo.append(f'大阪周遊卡：{what}「{n}」沒有英文')
                continue
            out.append(_eop_li(e[0], e[1]))
        return ''.join(out)

    _eop_stop_li = ''
    for s in _op_stops:
        e = _EOP_STOP.get(s['text'])
        if not e:
            _en_todo.append(f'大阪周遊卡：停用公告「{s["text"]}」沒有英文')
            continue
        _eop_stop_li += f'<li>{html.escape(e)}.</li>'

    _eop_price_note = 'Adult tickets only: there are no child tickets, so children need an adult pass too'
    _eop_price_hist = ('From the 2025 edition, the 1-day pass went up from ¥3,300 to ¥3,500 and the 2-day pass came down from ¥5,500 to ¥5,000; '
                       'there was no further change for 2026')
    _eop_valid = ('1-day passes can be used until Mar 31, 2027 and 2-day passes until Apr 1, 2027 (2 consecutive days), '
                  'and either must be used within 3 months of purchase')
    _eop_day = ('A day runs from 3:00 to 2:59 the next morning; it isn\'t a 24- or 48-hour pass. Tap "Start using" after 3:00 on the day you use it: '
                'if you tap it between 0:00 and 2:59, it stops working at 3:00')
    _eop_facrule = ('Each facility is free once during the validity period, and with the 2-day pass that means once across both days; '
                    "there's no limit on how many facilities you visit in a day")
    _eop_lego_rule = ("Book a date and time on the venue's website first: no entry without a booking, and adults or children can't go in on their own")
    _eop_hep = ('The official list still shows an old notice that the HEP FIVE Ferris wheel is closed for renovation until Apr 21, 2026. '
                'Check the HEP FIVE website for whether it is running now')
    _eop_rakuyu = ("The Osaka Convention & Tourism Bureau also sells the 'Osaka Rakuyu Pass' (大阪楽遊パス), a different ticket with facility entry only "
                   "and no transport; don't buy the wrong one")
    _eop_tr = {
        'metro': 'All Osaka Metro lines (including Yumeshima Station)',
        'bus': 'Osaka City Bus (except some routes, such as the IKEA Tsuruhama line, and on-demand buses that need booking)',
        'no': "JR isn't included, and reserved-seat limited expresses on the private railways cost extra",
        'itami': ('The Osaka Itami Airport version also covers the Osaka Monorail (Itami Airport to Banpaku-kinen-koen), Kita-Osaka Kyuko '
                  "(Esaka to Senri-chuo) and Hankyu (Mikuni to Hotarugaike, Shimo-shinjo to Yamada), plus entry to Expo '70 Commemorative Park"),
        'kix': ('The Kansai Airport 28-hour version adds one Nankai ride from Kansai Airport to Namba (not the other way, no stopovers, '
                'Rapi:t limited express ticket extra), and runs for 28 hours from when you start using it'),
    }
    _eop_web = {
        'how': ("QR e-tickets only, used in a web browser on the 'Surutto QRtto' (スルッとQRtto) site, not an app. "
                'You register an account before buying'),
        'pay': 'Credit cards only; no debit cards or cash',
        'max': "Up to 4 at a time, which you can share with people travelling with you; once you start using them they can't be split",
        'device': ("Each pass is tied to the first phone it's used on, and screenshots don't work; "
                   "with no phone, or a flat battery, you can't use it"),
        'where': ('Online, plus counter sales only at the Kansai Tourist Information Center (関西ツーリストインフォメーションセンター); '
                  'not sold at subway stations'),
        'refund': ('Unused passes within their validity can be refunded with no fee. Once you start using a pass there are no refunds, '
                   'even if a facility closes or transport stops'),
        'gate': ('On trains, tap your phone at QR-compatible ticket gates; on buses it is checked when you get off. If several people share one phone, '
                 'one QR code lets the whole group through on buses and at facilities'),
    }
    _eop_kk = {
        'valid': 'Use within 3 months of purchase',
        'cancel': 'Marked as free cancellation, but you can\'t cancel once you tap "Start using"',
        'note': ('To use two 1-day passes on different days, book them separately: passes in the same order activate together. '
                 'Versions: standard, Itami Airport and Kansai Airport 28-hour'),
    }

    _eop_lego_txt = (f'Coming free dates: {_eop_mds(_op_lego)} (published up to {_eop_md(_op_lego_until)})'
                     if _op_lego else f"Free dates have only been published up to {_eop_md(_op_lego_until)}; later dates aren't out yet")
    _eop_bogo = _op_D(OPS['bogo_checked'])

    _eop_kkbox = adbox_tickets(
        [{'provider': 'kkday', 'id': _op_kk['id'], 'url': f'https://www.kkday.com/en/product/{_op_kk["id"]}',
          'name': 'Osaka Amazing Pass, 1-day and 2-day', 'area': 'Osaka', 'note': ''}],
        'en_osaka-amazing-pass', 'Osaka Amazing Pass on KKday',
        'The same QR e-ticket as the official site, with the same activation rules.',
        "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    _eop_kyk = EN_PAGES.get('/osaka/kaiyukan/')
    _eop_hr = EN_PAGES.get('/osaka/abeno-harukas/')

    _eop_faq = [
     ('How much is the Osaka Amazing Pass?',
      f'¥{_op_p["1day"]:,} for 1 day and ¥{_op_p["2day"]:,} for 2 days. The Itami Airport version is ¥{_op_p["itami_1day"]:,} for 1 day '
      f'and ¥{_op_p["itami_2day"]:,} for 2 days, and the Kansai Airport 28-hour version is ¥{_op_p["kix_28h"]:,}. '
      f'{_eop_price_note}. {_eop_price_hist}.'),
     ('Can I use the Osaka Amazing Pass at Kaiyukan aquarium?',
      "No. Kaiyukan is on neither the free list nor the discount list, so you need a separate ticket. "
      'The Tempozan Giant Ferris Wheel next door, and the Captain Line boat to Universal Studios Japan, are free with the pass.'),
     ('Does the pass get me into the Abeno Harukas observatory?',
      "Not for free. Show the pass for 10% off HARUKAS 300 entry; it can't be combined with other discounts."),
     ('Is there a child pass?', f'No. {_eop_price_note}.'),
     ('Is there a buy-one-get-one-free deal?',
      f'When this site checked on {_eop_md(_eop_bogo, y=True)}, the official site, the operator\'s press releases and the Osaka Metro page '
      'had no buy-one-get-one or price-cut offer. Platforms offer discount codes from time to time; check the page when you book.'),
     ("What's the difference between the 1-day and 2-day pass?",
      f'The transport covered is the same. The 2-day pass is for 2 consecutive days. {_eop_facrule}. {_eop_day}.'),
     ('Which trains and buses does it cover?',
      f'{_eop_tr["metro"]}, {_eop_tr["bus"]}, and set sections of the Hankyu, Hanshin, Keihan, Kintetsu and Nankai lines within Osaka city. '
      f'{_eop_tr["no"]}.'),
     ('Where can I buy it?', f'{_eop_web["where"]}. {_eop_web["how"]}. {_eop_web["pay"]}.'),
     ('Can I get a refund?', _eop_web['refund'] + '.'),
     ('Which places need booking or have time limits?',
      'The Umeda Sky Building observatory is free only if you enter before 15:00. Tsutenkaku, the Dotonbori river cruise and the Osaka Castle Gozabune boat '
      'need you to exchange the pass for a time slot or departure on site on the day. LEGOLAND Discovery Center Osaka needs a booking on its website '
      f'first and is free only on set dates. {_eop_lego_txt}.'),
    ]
    _eop_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _eop_faq]},
                         ensure_ascii=False)

    write('en/osaka/amazing-pass/index.html',
      en_head("Osaka Amazing Pass: What's Free, Why Kaiyukan Isn't, Harukas at 10% Off, and 1-Day vs 2-Day",
              f'The Osaka Amazing Pass costs ¥{_op_p["1day"]:,} for 1 day and ¥{_op_p["2day"]:,} for 2 days, with no child pass. '
              'From the official site: prices, which trains and buses it covers, the rules for its free facilities, Kaiyukan and Harukas, '
              'how the e-ticket starts and refunds work.',
              '/osaka/amazing-pass/', '<script type="application/ld+json">' + _eop_ld + '</script>')
      + en_topnav('/osaka/amazing-pass/')
      + "<h1>Osaka Amazing Pass: what's free and how it works</h1>"
      + '<p class="lede">The Osaka Amazing Pass (大阪周遊パス) is an e-ticket that combines transport and sightseeing. Prices and rules below are from '
        f'the official site and notices from its operator, Surutto KANSAI (スルッとKANSAI), checked on {OPS["checked"]}.</p>'
      + '<div class="tldr"><ul>'
        f'<li><b>¥{_op_p["1day"]:,} for 1 day, ¥{_op_p["2day"]:,} for 2 days</b>: no child pass; children need an adult pass too.</li>'
        "<li><b>Not valid at Kaiyukan aquarium</b>: it's on neither the free nor the discount list. The Tempozan Ferris Wheel and Captain Line boat next to it are free.</li>"
        "<li><b>Abeno Harukas observatory is only 10% off</b>, not free.</li>"
        '<li><b>Each facility once</b>: even with the 2-day pass, once across both days.</li>'
        "<li><b>The day changes at 3:00</b>, not after 24 hours: tap \"Start using\" after 3:00 on the day.</li>"
        "<li><b>Unused passes get a full refund</b>; once you tap \"Start using\", no refund.</li>"
        "<li><b>No JR</b>: subway, city buses and set sections of five private railways in the city.</li>"
        '</ul></div>'
      + '<h2>Prices</h2>'
      + '<div class="tw narrow"><table><tr><th>Pass</th><th>Price (adult)</th></tr>'
        f'<tr><td class="nm"><b>1-day pass</b></td><td class="nm">¥{_op_p["1day"]:,}</td></tr>'
        f'<tr><td class="nm"><b>2-day pass</b></td><td class="nm">¥{_op_p["2day"]:,}</td></tr>'
        f'<tr><td class="nm"><b>Itami Airport version, 1 day</b></td><td class="nm">¥{_op_p["itami_1day"]:,}</td></tr>'
        f'<tr><td class="nm"><b>Itami Airport version, 2 days</b></td><td class="nm">¥{_op_p["itami_2day"]:,}</td></tr>'
        f'<tr><td class="nm"><b>Kansai Airport version, 28 hours</b></td><td class="nm">¥{_op_p["kix_28h"]:,}</td></tr>'
        '</table></div>'
      + f'<p class="disc">{html.escape(_eop_price_note)}. {html.escape(_eop_price_hist)}. '
        f'This edition is sold until {_eop_md(_op_sale_until, y=True)}; {html.escape(_eop_lc(_eop_valid))}.</p>'
      + '<h2>Trains and buses it covers</h2><ul class="lede">'
        + _eop_li('Subway', _eop_tr['metro']) + _eop_li('Buses', _eop_tr['bus'])
        + _eop_items(_op_t['private'], _EOP_PRIV, '私鐵')
        + _eop_li('Not included', _eop_tr['no']) + _eop_li('Itami Airport version', _eop_tr['itami'])
        + _eop_li('Kansai Airport version', _eop_tr['kix'])
        + '</ul>'
      + f'<h2>Free facilities: {OPS["facility_count"]}, once each</h2>'
      + f'<p class="lede">{html.escape(_eop_facrule)}. Some popular ones:</p><ul class="lede">'
        + _eop_items(OPS['facilities'], _EOP_FAC, '設施')
        + '</ul>'
      + f'<p class="lede"><b>LEGOLAND Discovery Center Osaka</b>: free only on dates the official site lists. {html.escape(_eop_lego_rule)}. '
        f'{_eop_lego_txt}. On other days the pass gets you ¥500 off a same-day ticket.</p>'
      + '<h3>Popular places that aren\'t free</h3><ul class="lede">'
        + _eop_items(OPS['not_free'], _EOP_NOTFREE, '不免費景點') + '</ul>'
      + '<h3>Currently not valid or closed</h3><ul class="lede">' + _eop_stop_li + f'<li>{html.escape(_eop_hep)}.</li></ul>'
      + "<p class=\"disc\">The full list is on the official site's facilities page. Opening hours can change at short notice; the official site is what counts.</p>"
      + '<h2>How to buy and use it</h2><ul class="lede">'
        + _eop_li('Ticket format', _eop_web['how']) + _eop_li('Payment', _eop_web['pay']) + _eop_li('Where to buy', _eop_web['where'])
        + _eop_li('How many', _eop_web['max']) + _eop_li('Your phone', _eop_web['device']) + _eop_li('When a day starts', _eop_day)
        + _eop_li('Gates and buses', _eop_web['gate']) + _eop_li('Refunds', _eop_web['refund'])
        + _eop_li("Don't mix it up", _eop_rakuyu)
        + '</ul>'
      + '<h2>Official site or KKday</h2>'
      + '<div class="tw"><table><tr><th>Where you buy</th><th>Validity</th><th>Cancelling</th><th>Note</th></tr>'
        f'<tr><td class="nm"><b>Official site</b></td><td class="nm">3 months from purchase</td><td class="nm">Full refund if unused</td>'
        f'<td class="nm">{html.escape(_eop_web["pay"])}; account needed</td></tr>'
        f'<tr><td class="nm"><b>KKday</b></td><td class="nm">{html.escape(_eop_kk["valid"])}</td>'
        f'<td class="nm">{html.escape(_eop_kk["cancel"])}</td><td class="nm">{html.escape(_eop_kk["note"])}</td></tr>'
        '</table></div>'
      + "<p class=\"disc\">The operator's notice says the pass is also sold on overseas agents' websites, without naming them. "
        "Either way you get the same QR e-ticket with the same activation rules.</p>"
      + '<h2>Where to buy</h2>'
      + f'<a class="cta" href="{html.escape(OPS["src_top"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🎫</span><span class="ct"><b>Official Osaka Amazing Pass website</b>'
        '<s>Credit cards only; full refund if unused</s></span><span class="ca">→</span></a>'
      + _eop_kkbox
      + "<p class=\"disc\">This site earns nothing from the official site. KKday's prices and plans are as shown on KKday.</p>"
      + ((('<p class="lede">Related: '
           + ' · '.join(x for x in (
               f'<a href="{U(_eop_kyk)}">Kaiyukan tickets (the pass isn\'t valid there)</a>' if _eop_kyk else '',
               f'<a href="{U(_eop_hr)}">Abeno Harukas observatory tickets (10% off with the pass)</a>' if _eop_hr else '') if x)
           + '.</p>')) if (_eop_kyk or _eop_hr) else '')
      + faq_visible(_eop_faq, 'FAQ')
      + '<p class="disc">Prices, facilities and rules are as stated by the official Osaka Amazing Pass site; this summary may miss something. '
        'This page is a summary of public information and has no connection with the issuer.</p>'
      + en_foot(True))
    pages.append(('/en/osaka/amazing-pass/', 0.6))
