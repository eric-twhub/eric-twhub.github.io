# page: /japan-chiikawa-park/ | Chiikawa Park, Ikebukuro: when tickets go on sale and how to buy | Tickets and attractions
# 吉伊卡哇樂園英文版。資料同 chiikawa.json，開賣月份沿用中文段算好的 _ck_months／_ck_next（含週末與日本假日提前）。
# _ECK_OF 是翻譯當時 chiikawa.json（不含 checked、hours、events、_回查）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 營業時間用固定句型換成英文（換不乾淨就不放並列待更新）；活動與票種用中文對應英文，對不上的先不放。
# 英文頁不放台幣、虎航票價、Klook；購票只連官方售票站 Asoview。中文段沒有 KKday 商品，英文頁也沒有版位。
if 'CK' in globals() and '_ck_months' in globals():
    _ECK_OF = 'f334772b'
    _eck_src = {k: v for k, v in CK.items() if k not in ('checked', 'hours', 'events', '_回查')}
    _eck_h = hashlib.sha1(json.dumps(_eck_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _eck_h != _ECK_OF:
        _en_todo.append(f'吉伊卡哇樂園：chiikawa.json 改過（新雜湊 {_eck_h}），對照英文更新後改 _ECK_OF')

    _eck_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _eck_md(d):
        return f'{_eck_wd[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _eck_dt(d):
        return f'{_EN_MON[d.month - 1]} {d.day}'

    def _eck_ht(s):
        """'10:00–19:00，最後入場 17:40' → '10:00–19:00, last entry 17:40'；還剩中文就回 None"""
        e = s.replace('，最後入場 ', ', last entry ')
        if re.search(r'[぀-ヿ㐀-鿿]', e):
            _en_todo.append(f'吉伊卡哇樂園：營業時間「{s}」換不成英文')
            return None
        return e

    def _eck_hours(y, m):
        sp = [h for h in CK['hours']['special']
              if datetime.date.fromisoformat(h['from']).year == y and datetime.date.fromisoformat(h['from']).month == m]
        if not sp:
            return html.escape(_eck_ht(CK['hours']['normal']) or 'See the official site')
        out = []
        for h in sp:
            a, z = datetime.date.fromisoformat(h['from']), datetime.date.fromisoformat(h['to'])
            t = _eck_ht(h['t'])
            if t:
                out.append(_eck_dt(a) + (f'–{_eck_dt(z)}' if z != a else '') + f': {html.escape(t)}')
        return '<br>'.join(out) or 'See the official site'

    _eck_rows = ''.join(
        f'<tr><td class="nm"><b>{_EN_MONTH[x["m"] - 1]} {x["y"]}</b></td>'
        f'<td class="nm">{"On sale now" if x["sale"] < _ck_today else _eck_md(x["sale"]) + ", 12:00"}</td>'
        f'<td class="nm"><small>{_eck_hours(x["y"], x["m"])}</small></td></tr>'
        for x in _ck_months)

    _ECK_TK = {
     '大人（12 歲以上）': ('Adults (12 and over)', ''),
     '學生（國中以上）': ('Students (junior high school and up)', 'Show your student ID at entry'),
     '兒童（4～11 歲）': ('Children (4 to 11)', ''),
    }
    _eck_price = ''
    for t in CK['price']:
        e = _ECK_TK.get(t['n'])
        if not e:
            _en_todo.append(f'吉伊卡哇樂園：票種「{t["n"]}」沒有英文')
            continue
        _eck_price += (f'<tr><td class="nm"><b>{html.escape(e[0])}</b>'
                       + (f'<br><small style="color:var(--dim)">{html.escape(e[1])}</small>' if e[1] else '')
                       + f'</td><td class="nm">¥{t["p"]:,}</td>'
                       + (f'<td class="nm">¥{t["dis"]:,}</td>' if t.get('dis')
                          else '<td class="nm"><small style="color:var(--dim)">Not listed for this ticket</small></td>')
                       + '</tr>')

    _ECK_EV = {
     '聖誕節限定裝飾與穿聖誕服裝的角色見面會（見面會的時間與角色以官方公布為準）。':
        'Christmas decorations, and meet-and-greets with characters in Christmas outfits (times and characters as announced by the park).',
    }
    _eck_ev = ''
    for e in CK['events']:
        if datetime.date.fromisoformat(e['to']) < _ck_today:
            continue
        t = _ECK_EV.get(e['t'])
        if not t:
            _en_todo.append(f'吉伊卡哇樂園：活動「{e["t"][:20]}」沒有英文')
            continue
        _eck_ev += (f'<li><b>{_eck_dt(datetime.date.fromisoformat(e["from"]))}–{_eck_dt(datetime.date.fromisoformat(e["to"]))}</b>: '
                    f'{html.escape(t)}</li>')

    _eck_access = ("About 8 minutes' walk from the east exit of JR Ikebukuro Station, or about 3 minutes through the underground passage "
                   'from exits 6 and 7 of Higashi-Ikebukuro Station on the Tokyo Metro Yurakucho Line. The entrance is on the basement floor (B1).')
    _eck_sale_rule = ('Tickets for a whole month go on sale at 12:00 Japan time on the 15th, two months before. For example, tickets for January '
                      'go on sale on November 15. If the 15th falls on a weekend or a Japanese public holiday, sales start on the weekday before.')
    _eck_price_note = ('A 12-year-old who is still in elementary school buys a child ticket. Children under 4 are free and need no ticket, '
                       'but each adult or student can bring only one. Children of elementary school age and younger can\'t enter alone; '
                       'they must come with someone holding an adult or student ticket. Disability tickets need proof at entry.')
    _eck_as = [
        ('Tickets', 'Up to 5 people per account per purchase.'),
        ('Payment', 'Credit card, Paidy or PayPay.'),
        ('Language', 'The ticket page has a Language switch at the bottom right.'),
        ('Account', 'You need to register as an Asoview member first, with an email address or by signing in with LINE, Yahoo, Facebook, X or Apple.'),
        ('Entry', 'After buying you get a QR code, which you show at the entrance and at several attractions inside, so bring your phone.'),
    ]
    _eck_same_day = ('There are same-day tickets at the entrance, but only for time slots that still have space, and only by cashless payment. '
                     "If a slot is sold out on Asoview, there won't be tickets on site either.")
    _eck_rules = [
        "Once bought, tickets can't be cancelled, refunded or moved to another date or time, including because of the weather.",
        "The person who bought the tickets must come, and the whole group enters together; you can't go in separately. If the buyer doesn't come, the tickets are void.",
        'Reselling, transferring, swapping or lending tickets is not allowed, whether or not money changes hands. Tickets used by someone else are refused at the entrance.',
        'If you arrive after your booked entry time, you may not get in.',
        "You can't go in just to shop without a ticket: the shop is inside the park.",
    ]
    _eck_inside = [
        'The park is cashless: credit cards, transit IC cards, e-money, PayPay, Alipay, WeChat Pay and similar are accepted, but not cash.',
        "There are no lockers. Leave suitcases in lockers in Sunshine City or nearby; suitcases and large bags can't be taken in.",
        "Strollers can't be pushed inside. You can fold them and leave them, but space is limited.",
        "As a rule there's no re-entry. There are few restrooms, and the official site suggests going before you enter.",
        "Cosplay, or clothes that could be mistaken for staff uniforms, isn't allowed.",
        "The two games in the game area cost ¥700 per play. You can play again, but you queue and pay each time. "
        "Win and you choose a character cushion; if you don't, you still get a small prize.",
    ]
    _eck_osaka = ("There's no Chiikawa Park in Osaka. What opened on November 24, 2026 on the 11th floor of LUCUA SOUTH, directly connected to JR Osaka Station, "
                  "is the Chiikawa Park Store: it sells goods only, charges no admission, and has nothing to do with tickets for the Ikebukuro park. "
                  'For a while after opening, getting onto the character floors (10th to 13th) needs a lottery win or a first-come entry ticket.')

    _eck_poke = EN_PAGES.get('/japan-pokemon-cafe/')

    if _ck_next:
        _eck_left = (_ck_next['sale'] - _ck_today).days
        _eck_tans = (f'Tickets for {_EN_MONTH[_ck_next["m"] - 1]} {_ck_next["y"]} go on sale {_eck_md(_ck_next["sale"])}, 12:00 Japan time, '
                     + ('today' if _eck_left == 0 else ('tomorrow' if _eck_left == 1 else f'in {_eck_left} days')))
        _eck_shift = ('' if _ck_next['sale'].day == 15
                      else "The 15th falls on a weekend or holiday this time, so sales start earlier. ")
    else:
        _eck_tans, _eck_shift = _eck_sale_rule, ''

    _eck_faq = [
     ('When do Chiikawa Park tickets go on sale?',
      _eck_sale_rule + (f' The next sale is on {_eck_dt(_ck_next["sale"])}, for visits in {_EN_MONTH[_ck_next["m"] - 1]} {_ck_next["y"]}. '
                        "It's first come, first served, not a lottery." if _ck_next else '')),
     ('Where do I buy tickets?',
      "The park's website links to its official ticket site, Asoview, where you need an Asoview account. "
      'In August 2025 the park also announced additional overseas sales channels, including Trip.com.'),
     ('Can I buy tickets at the door?', _eck_same_day),
     ('Can I go in just to buy goods?', "No. The shop is inside the park, so only people with tickets can use it."),
     ('Is Chiikawa Land at Tokyo Station the same thing?',
      "No. Chiikawa Land (ちいかわらんど) is a chain of Chiikawa goods shops, including one on Tokyo Station's Ichibangai arcade, and needs no ticket. "
      'Chiikawa Park in Sunshine City, Ikebukuro, is the one you book in advance, with photo spots and a game area.'),
     ('Is there a Chiikawa Park in Osaka?', _eck_osaka),
     ('Can I get a refund or change the date?',
      "No. The official site says tickets can't be cancelled, refunded or changed for any reason, including the weather."),
     ('Do children need tickets?', _eck_price_note),
    ]
    _eck_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _eck_faq]},
                         ensure_ascii=False)

    write('en/japan-chiikawa-park/index.html',
      en_head('Chiikawa Park Tokyo Tickets: When They Go on Sale, Prices, and How to Buy on Asoview',
              'Chiikawa Park in Sunshine City, Ikebukuro sells tickets at 12:00 Japan time on the 15th, two months ahead, first come first served. '
              'Which months are on sale, prices, the official ticket site Asoview, same-day tickets, and the rules on entry.',
              '/japan-chiikawa-park/', '<script type="application/ld+json">' + _eck_ld + '</script>')
      + en_topnav('/japan-chiikawa-park/')
      + '<h1>Chiikawa Park tickets: when they go on sale and how to buy</h1>'
      + '<p class="lede">Chiikawa Park (ちいかわパーク) is in Sunshine City, Ikebukuro, Tokyo. You need a ticket for a set date and time to get in; '
        f'inside there are photo spots, a game area and goods you can only buy here. {html.escape(_eck_access)} '
        f"The rules and prices below are from the park's official site, checked on {CK['checked']}.</p>"
      + '<div class="today">'
        f'<div class="tday">From the official site, checked on {CK["checked"]}</div>'
        f'<div class="tans">{_eck_tans}</div>'
        f"<div class=\"tsub\">{_eck_shift}First come, first served, not a lottery. Tickets are sold on the official site Asoview "
        "and can't be refunded or changed.</div></div>"
      + '<div class="tldr"><ul>'
        "<li><b>The buyer must come</b>: the group enters together, and if the buyer doesn't come, the tickets are void.</li>"
        '<li><b>No cash inside</b>: pay for goods by credit card, transit IC card or e-money.</li>'
        "<li><b>No lockers</b>: suitcases and strollers can't go in.</li>"
        '</ul></div>'
      + '<h2>Which months are on sale</h2>'
      + '<div class="tw"><table><tr><th>Month of visit</th><th>On sale (Japan time)</th><th>Opening hours</th></tr>'
      + _eck_rows + '</table></div>'
      + '<p class="disc">Sale dates are worked out from the official rule.</p>'
      + ('<h2>Coming up</h2><ul class="lede">' + _eck_ev + '</ul>' if _eck_ev else '')
      + '<h2>Prices</h2>'
      + '<div class="tw"><table><tr><th>Ticket</th><th>Standard</th><th>Disability</th></tr>' + _eck_price + '</table></div>'
      + f'<p class="disc">{html.escape(_eck_price_note)} Every date and time slot costs the same. Prices include tax.</p>'
      + '<h2>Where to buy</h2>'
      + '<div class="card"><h3>Official ticket site: Asoview</h3><ul>'
      + ''.join(f'<li><b>{k}:</b> {html.escape(v)}</li>' for k, v in _eck_as) + '</ul>'
      + f'<a class="cta" href="{html.escape(CK["asoview"]["url"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🎟️</span><span class="ct"><b>See available times on Asoview</b>'
        "<s>The ticket page the park's site links to, at the official yen price</s></span><span class=\"ca\">→</span></a></div>"
      + '<p class="disc">Asoview is the park\'s official ticket site; this site earns nothing from it.</p>'
      + f'<p class="lede">In August 2025 the park also announced additional overseas sales channels, including Trip.com. On the day: {html.escape(_eck_same_day)}</p>'
      + '<h2>Rules to know before you buy</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(r)}</li>' for r in _eck_rules) + '</ul>'
      + '<h2>On the day</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(r)}</li>' for r in _eck_inside) + '</ul>'
      + '<p class="disc">Address: Sunshine City Annex B1F and 1F, 3-3-5 Higashi-Ikebukuro, Toshima-ku, Tokyo.</p>'
      + (f'<p class="lede">Also in Tokyo: <a href="{U(_eck_poke)}">how to book the Pokémon Cafe</a>.</p>' if _eck_poke else '')
      + faq_visible(_eck_faq, 'FAQ')
      + '<p class="disc">Prices, sale rules and entry rules are as stated by the official Chiikawa Park site.</p>'
      + en_foot())
    pages.append(('/en/japan-chiikawa-park/', 0.6))
