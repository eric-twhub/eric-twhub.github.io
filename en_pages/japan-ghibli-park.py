# page: /japan-ghibli-park/ | Ghibli Park: when tickets go on sale, Premium vs Standard | Tickets and attractions
# 吉卜力公園英文版。資料同 ghibli.json，開賣月份沿用中文段算好的 _gb_months／_gb_next；英文翻譯放在這個檔。
# _EGB_OF 是翻譯當時 ghibli.json（不含 checked、closed、_回查）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 票種用中文 n 對應英文（_EGB_TK），對不上的那一種英文頁先不放。
# 英文頁不放台幣、虎航票價、Klook；海外購票只連官網海外購票頁與 Lawson Ticket 英文版；
# KKday 只放中文段本來就有的 JTB 行程（139872，英文商品頁）。
if 'GB' in globals() and '_gb_months' in globals():
    _EGB_OF = '1241fa67'
    _egb_src = {k: v for k, v in GB.items() if k not in ('checked', 'closed', '_回查')}
    _egb_h = hashlib.sha1(json.dumps(_egb_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _egb_h != _EGB_OF:
        _en_todo.append(f'吉卜力公園：ghibli.json 改過（新雜湊 {_egb_h}），對照英文更新後改 _EGB_OF')

    _egb_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _egb_md(d):
        return f'{_egb_wd[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    def _egb_closed(y, m):
        c = GB['closed'].get(f'{y}-{m:02d}')
        if c is None:
            return 'Not announced yet'
        mon = _EN_MON[m - 1]
        out, i = [], 0
        while i < len(c):
            j = i
            while j + 1 < len(c) and c[j + 1] == c[j] + 1:
                j += 1
            if j - i >= 2:
                out.append(f'{mon} {c[i]}–{c[j]}')
            else:
                out += [f'{mon} {c[k]}' for k in range(i, j + 1)]
            i = j + 1
        return ', '.join(out)

    # 中文票名 → (英文票名, 英文區域, 英文說明)
    _EGB_TK = {
     '大散步券 高級版（Premium）': ('O-Sanpo Day Pass Premium', 'All five areas',
        "Includes going inside the Okino House, Howl's Castle, the Witch's House, the Earth House (Chikyu-ya) and Satsuki and Mei's House. "
        "Only Ghibli's Grand Warehouse needs a set entry time."),
     '大散步券 標準版（Standard）': ('O-Sanpo Day Pass Standard', "Ghibli's Grand Warehouse, Mononoke Village, Valley of Witches",
        "Doesn't include Hill of Youth or Dondoko Forest. To go inside the Okino House, Howl's Castle and the Witch's House in the Valley of Witches, "
        "you queue on the day for a numbered voucher and buy an extra entry ticket (Howl's Castle ¥1,000 for adults, the other two ¥400 each). Numbers are limited."),
    }
    _EGB_DOM = {
     '里山散步券': ('Satoyama stroll pass', 'Top of Dondoko Forest, Mononoke Village, Valley of Witches (afternoon)'),
     '魔女之谷・魔法公主之里': ('Valley of Witches and Mononoke Village', 'Two areas, including inside every building in the Valley of Witches'),
     '吉卜力大倉庫': ("Ghibli's Grand Warehouse", 'The Grand Warehouse only'),
     '青春之丘': ('Hill of Youth', 'Hill of Youth only, including inside the Earth House'),
     '動動力森林': ('Dondoko Forest', "Dondoko Forest only, including inside Satsuki and Mei's House"),
    }

    def _egb_tk(t, d, where):
        e = d.get(t['n'])
        if not e:
            _en_todo.append(f'吉卜力公園：{where}「{t["n"]}」沒有英文')
        return e

    _egb_rows = ''.join(
        f'<tr><td class="nm"><b>{_EN_MONTH[x["m"] - 1]} {x["y"]}</b></td>'
        f'<td class="nm">{"On sale now" if x["sale"] < _gb_today else _egb_md(x["sale"]) + ", 14:00"}</td>'
        f'<td class="nm"><small>{_egb_closed(x["y"], x["m"])}</small></td></tr>'
        for x in _gb_months)

    _egb_os, _egb_os_notes = '', ''
    for t in GB['overseas']:
        e = _egb_tk(t, _EGB_TK, '海外票種')
        if not e:
            continue
        _egb_os += (f'<tr><td class="nm"><b>{html.escape(e[0])}</b><br><small style="color:var(--dim)">{html.escape(e[1])}</small></td>'
                    f'<td class="nm">¥{t["p"]["wd"]:,}</td><td class="nm">¥{t["p"]["we"]:,}</td>'
                    f'<td class="nm">¥{t["c"]["wd"]:,} / ¥{t["c"]["we"]:,}</td></tr>')
        _egb_os_notes += f'<li><b>{html.escape(e[0])}</b>: {html.escape(e[2])}</li>'
    _egb_dom = ''
    for t in GB['domestic_only']:
        e = _egb_tk(t, _EGB_DOM, '國內票種')
        if not e:
            continue
        _egb_dom += (f'<tr><td class="nm"><b>{html.escape(e[0])}</b></td><td class="nm">{html.escape(e[1])}</td>'
                     '<td class="nm">' + (f'¥{t["p"]["wd"]:,}' if t['p']['wd'] == t['p']['we']
                                          else f'Weekdays ¥{t["p"]["wd"]:,}<br>Weekends and holidays ¥{t["p"]["we"]:,}') + '</td></tr>')

    _egb_access = ("The nearest station is Ai-Chikyuhaku-Kinen-Koen, about an hour from Nagoya Station on the Higashiyama subway line, "
                   'changing to the Linimo maglev line.')
    _egb_sale_rule = ('Tickets go on sale at 14:00 Japan time on the 10th of the month two months before your visit. '
                      'For example, tickets for January go on sale on November 10.')
    _egb_aichi = ("The 27th of each month (or the next open day, if the park is closed that day) is Aichi Residents' Day. "
                  'Tickets for that day are sold by lottery only to people who live in Aichi Prefecture, and they must show ID with their address at the entrance.')
    _egb_rules = [
        'You can apply once per ticket type per month, for up to 6 tickets at a time. Children 3 and under are free and not counted.',
        "Once bought, tickets can't be changed (date, time, ticket type or number) or refunded. Lost tickets aren't reissued.",
        "ID is checked at random at the entrance, so the person who bought the tickets must come, with their passport. "
        "Everyone in the group enters together with the buyer (with the Premium pass, only for the first area of the day and Ghibli's Grand Warehouse; "
        "after you get your wristbands you can split up). E-tickets can't be split between people.",
        "Buying on someone else's behalf is not allowed, nor is buying to resell or give away. Tickets obtained through auctions or other unofficial channels will be refused at the entrance.",
        "Tickets aren't sold anywhere in the park, including at each area's entrance.",
    ]
    _egb_dom_note = ("Inside Japan, seven ticket types are sold on the Boo-Woo Ticket website and at machines in Lawson and Ministop convenience stores; "
                     'the overseas ticket page sells only the Premium and Standard passes. Domestic tickets carry a ¥110 system fee each. '
                     "The overseas page only says a handling fee is added, without saying how much.")
    _egb_kk_plans = ('A bus day trip from Nagoya (with the Standard pass and a boxed lunch), day trips by shinkansen from Tokyo or Osaka, '
                     'and a two-night Nagoya hotel package that uses the Premium pass on day two.')
    _egb_kk_watch = ("On the bus day trip the guide hands you your ticket on the day; the park doesn't accept a booking platform's confirmation for entry. "
                     'Book under the name in your passport, because passports are checked at entry. The guide does not go into the park with you. '
                     'The bus tour from Nagoya runs with a minimum of one person and can be cancelled free up to two days before.')

    _egb_kk = adbox_tickets(
        [{'provider': 'kkday', 'id': GB['kkday']['id'], 'url': f'https://www.kkday.com/en/product/{GB["kkday"]["id"]}',
          'name': 'Ghibli Park with guaranteed entry: JTB tours and packages', 'area': 'From Nagoya, Tokyo or Osaka', 'note': ''}],
        'en_japan-ghibli-park', 'Sold out? JTB tours that include entry',
        'The supplier on the product page is JTB, one of the travel companies the park names for packages.',
        "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    _egb_mus = EN_PAGES.get('/japan-ghibli-museum/')

    if _gb_next:
        _egb_left = (_gb_next['sale'] - _gb_today).days
        _egb_tans = (f'Tickets for {_EN_MONTH[_gb_next["m"] - 1]} {_gb_next["y"]} go on sale {_egb_md(_gb_next["sale"])}, 14:00 Japan time, '
                     + ('today' if _egb_left == 0 else ('tomorrow' if _egb_left == 1 else f'in {_egb_left} days')))
    else:
        _egb_tans = _egb_sale_rule

    _egb_faq = [
     ('When do Ghibli Park tickets go on sale?',
      _egb_sale_rule + (f' The next sale is on {_EN_MON[_gb_next["sale"].month - 1]} {_gb_next["sale"].day}, '
                        f'for visits in {_EN_MONTH[_gb_next["m"] - 1]} {_gb_next["y"]}.' if _gb_next else '')),
     ('Where can overseas visitors buy tickets?',
      "From the park's official overseas ticket page, which links to the sellers it authorises, including Lawson Ticket's English site. "
      f'From abroad you can buy only the O-Sanpo Day Pass Premium and Standard; {len(GB["domestic_only"])} more tickets that cover only some areas are sold only in Japan.'),
     ("What's the difference between Premium and Standard?",
      'Premium covers all five areas and lets you go inside every building. Standard covers three areas (Ghibli\'s Grand Warehouse, Mononoke Village and the Valley of Witches); '
      "to go inside Howl's Castle and the other two buildings in the Valley of Witches you queue on the day and pay extra, and numbers are limited."),
     ('Can I get a refund or change the date?',
      "No. The official site says that once bought, you can't change the date, time, ticket type or number of tickets, and you can't get a refund. Lost tickets aren't reissued."),
     ('Can I visit on the 27th of the month?', _egb_aichi),
     ('Are Ghibli Park and the Ghibli Museum the same place?',
      "No. The Ghibli Museum is in Mitaka, Tokyo, and its tickets aren't valid at Ghibli Park (or the other way round). Ghibli Park is in Nagakute, Aichi Prefecture."),
    ]
    _egb_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _egb_faq]},
                         ensure_ascii=False)

    write('en/japan-ghibli-park/index.html',
      en_head('Ghibli Park Tickets: When They Go on Sale, Premium vs Standard, and How to Buy From Abroad',
              'Ghibli Park tickets go on sale at 14:00 Japan time on the 10th, two months ahead. Which months are on sale now, closed days, '
              'the two passes sold to overseas visitors, the rules on ID and refunds, and the 27th-of-the-month residents\' day.',
              '/japan-ghibli-park/', '<script type="application/ld+json">' + _egb_ld + '</script>')
      + en_topnav('/japan-ghibli-park/')
      + '<h1>Ghibli Park tickets: when they go on sale and which one to buy</h1>'
      + '<p class="lede">Ghibli Park is inside the Expo 2005 Aichi Commemorative Park (Ai-Chikyuhaku Kinen Koen) in Aichi Prefecture. '
        f"Entry is by advance ticket only, and the park doesn't sell tickets on site. {html.escape(_egb_access)} "
        f'The rules and prices below are from the official site, checked on {GB["checked"]}.</p>'
      + '<div class="today">'
        f'<div class="tday">From the official site, checked on {GB["checked"]}</div>'
        f'<div class="tans">{_egb_tans}</div>'
        "<div class=\"tsub\">From abroad, buy through the links on the park's official overseas ticket page. "
        "Tickets can't be refunded or changed.</div></div>"
      + '<div class="tldr"><ul>'
        '<li><b>Only two tickets are sold abroad</b>: the O-Sanpo Day Pass (大さんぽ券, "big stroll" pass) Premium, covering all five areas, and Standard, covering three.</li>'
        "<li><b>Visitors can't buy for the 27th</b>: that is Aichi Residents' Day, with tickets sold by lottery to Aichi residents only.</li>"
        '<li><b>Bring your passport</b>: ID is checked at random at the entrance, and your group enters together with the buyer.</li>'
        '</ul></div>'
      + '<h2>Which months are on sale</h2>'
      + '<div class="tw"><table><tr><th>Month of visit</th><th>On sale (Japan time)</th><th>Closed days</th></tr>'
      + _egb_rows + '</table></div>'
      + '<p class="disc">Sale dates are worked out from the official rule (14:00 on the 10th, two months before the month of your visit); '
        f'the official site says sale dates may change. Opening hours are {GB["hours"]["weekday"]} on weekdays and {GB["hours"]["holiday"]} '
        f'on weekends and holidays, last entry {GB["hours"]["last_entry"]}.</p>'
      + '<h2>The two tickets sold to overseas visitors</h2>'
      + '<div class="tw"><table><tr><th>Ticket</th><th>Adult, weekdays</th><th>Adult, weekends and holidays</th>'
        '<th>Ages 4 to 12 (weekdays / weekends)</th></tr>' + _egb_os + '</table></div>'
      + '<ul class="lede">' + _egb_os_notes + '</ul>'
      + '<p class="disc">Children 3 and under are free. Prices include tax; a handling fee is added.</p>'
      + f'<a class="cta" href="{html.escape(GB["_來源"]["overseas"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🎫</span><span class="ct"><b>Official overseas ticket page</b>'
        '<s>In English; it links to the authorised sellers</s></span><span class="ca">→</span></a>'
      + f'<p class="lede">One of the sellers it links to is <a href="{html.escape(GB["lawson"]["url"])}" target="_blank" rel="nofollow noopener">Lawson Ticket\'s English site</a>.</p>'
      + '<h2>Tickets sold only in Japan</h2>'
      + f'<p class="lede">{html.escape(_egb_dom_note)}</p>'
      + '<div class="tw"><table><tr><th>Ticket</th><th>Areas</th><th>Adult</th></tr>' + _egb_dom + '</table></div>'
      + '<h2>Rules to know before you buy</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(r)}</li>' for r in _egb_rules)
        + f'<li>{html.escape(_egb_aichi)}</li></ul>'
      + '<h2>Sold out? JTB day trips and hotel packages</h2>'
      + '<p class="lede">If you can\'t get tickets for the day you want, travel companies sell trips that bundle entry with transport or a hotel. '
        'They cost more than a ticket on its own. The park\'s official site says packages with accommodation are sold by travel companies such as JTB.</p>'
      + '<div class="card"><h3>JTB Ghibli Park trips and packages</h3><ul>'
        f'<li><b>Options:</b> {html.escape(_egb_kk_plans)}</li>'
        f'<li><b>Good to know:</b> {html.escape(_egb_kk_watch)}</li>'
        f'<li><b>Checked on:</b> {GB["checked"]}</li></ul></div>'
      + _egb_kk
      + (f'<p class="lede">Going to the Ghibli Museum in Mitaka, Tokyo instead? See <a href="{U(_egb_mus)}">how to get Ghibli Museum tickets</a>.</p>'
         if _egb_mus else '')
      + faq_visible(_egb_faq, 'FAQ')
      + '<p class="disc">Ticket types, prices and rules are as stated by the official Ghibli Park site. '
        'Tour details, prices and availability are as shown on KKday.</p>'
      + en_foot(True))
    pages.append(('/en/japan-ghibli-park/', 0.6))
