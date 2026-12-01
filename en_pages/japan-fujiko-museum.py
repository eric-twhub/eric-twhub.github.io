# page: /japan-fujiko-museum/ | Fujiko F. Fujio Museum (Doraemon): when tickets go on sale | Tickets and attractions
# 藤子・F・不二雄博物館英文版。資料同 fujiko-museum.json；開賣日程沿用中文段用日本時間算好的 _fzm_ev／_fzm_past／_fzm_up／_fzm_until。
# _EFZM_OF 是翻譯當時 fujiko-museum.json（不含 checked、klook_seen、底線開頭的說明欄）的雜湊：中文改了會印「英文版待更新」，改完英文後換成新雜湊。
# 中文段本來就不放任何代購商品（官方寫只能在官網預約、禁止轉售），英文頁也不放；不寫台灣時間。
if 'FZM' in globals() and '_fzm_up' in globals():
    _EFZM_OF = 'b7cd06b8'
    _efzm_src = {k: v for k, v in FZM.items() if k not in ('checked', 'klook_seen') and not k.startswith('_')}
    _efzm_h = hashlib.sha1(json.dumps(_efzm_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _efzm_h != _EFZM_OF:
        _en_todo.append(f'藤子不二雄博物館：fujiko-museum.json 改過（新雜湊 {_efzm_h}），對照英文更新後改 _EFZM_OF')

    _efzm_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _efzm_md(d):
        return f'{_efzm_wd[d.weekday()]}, {_EN_MON[d.month - 1]} {d.day}'

    _efzm_rows = ''.join(
        f'<tr><td class="nm"><b>{_efzm_md(e[0].date())}, 10:00</b></td>'
        f'<td class="nm">{_efzm_md(e[1])} to {_efzm_md(e[2])}</td>'
        + ('<td class="nm">On sale</td>' if e[0] <= _fzm_nowl else '<td class="nm"><b>Not yet on sale</b></td>')
        + '</tr>' for e in ([_fzm_past[-1]] + _fzm_up[:3]))

    _EFZM_PRICE = {'大人・大學生': ('Adults and university students', '18 and over'),
                   '高中生・國中生': ('High school and junior high students', '13 to 17'),
                   '兒童': ('Children', '4 to 12')}
    _efzm_prices = []
    for _n, _a, _y in FZM['price']:
        if _n in _EFZM_PRICE:
            _efzm_prices.append((_EFZM_PRICE[_n][0], _EFZM_PRICE[_n][1], _y))
        else:
            _en_todo.append(f'藤子不二雄博物館：票種「{_n}」沒有英文')
    _efzm_price = ''.join(
        f'<tr><td class="nm"><b>{html.escape(n)}</b></td><td class="nm">{html.escape(a)}</td>'
        f'<td class="nm"><b>¥{y:,}</b></td></tr>' for n, a, y in _efzm_prices)

    _efzm_slots = ''.join(
        f'<tr><td class="nm"><b>{s}</b></td><td class="nm">by {int(s[:2]) + 1}:00</td></tr>'
        for s in FZM['slots'])

    _efzm_left = _fzm_left
    _efzm_when = 'today' if _efzm_left == 0 else ('tomorrow' if _efzm_left == 1 else f'in {_efzm_left} days')

    _efzm_price_note = "Children 3 and under are free and don't need a ticket."
    _efzm_max = 'Up to 6 tickets per purchase.'
    _efzm_slot_rule = ('Tickets are for a set date and time. There are 7 entry slots a day, and you must go in within 60 minutes of the start '
                       "of your slot; arriving early doesn't get you in sooner. Once inside there's no time limit and you can stay until closing, "
                       "but you can't go back in once you leave.")
    _efzm_closed = ('Closed every Tuesday and over the New Year holidays. The museum sometimes opens on a Tuesday, or closes at short notice; '
                    'check the official announcements.')
    _efzm_sale = ('Tickets go on sale at 10:00 on the 5th of each month for the 16th to the end of that month, and at 10:00 on the 20th '
                  'for the 1st to the 15th of the next month (Japan time).')
    _efzm_same = ("The museum doesn't sell tickets on site. If a slot on the day still has space, you can buy it on the official ticket site "
                  'up to 45 minutes after the slot starts (for example, until 14:45 for the 14:00 slot).')
    _efzm_qr = ('Pay by credit card (VISA, MASTER, JCB or AMEX; 3D Secure required), with no fee. Show the QR code on your phone or print it; '
                'each QR code is for one person. The museum recommends showing the QR code in the confirmation email, as screenshots may not scan.')
    _efzm_711 = ('A fee of ¥150 per ticket plus ¥220 per order. Pay and collect at a 7-Eleven by 21:00 on the second day after ordering, '
                 "or the order is cancelled automatically. Once paid and collected, the tickets can't be cancelled or changed.")
    _efzm_cancel = ('QR code tickets bought by credit card can be cancelled up to 3 days before your entry time, using the cancellation form '
                    'on the official ticket site (for example, a 10:00 ticket for Sep 16 must be cancelled by 9:59 on Sep 13). '
                    "There's no fee; the whole order is cancelled together and refunded to your card. After the deadline you can't cancel.")
    _efzm_change = ("To change the date, cancel and buy again. If you can't come because of sudden illness, a natural disaster or transport disruption, "
                    f'call the official customer line before your visit on {FZM["phone"]} (9:30 to 18:00, closed over the New Year holidays). '
                    "They can move you to the same weekday and time slot within a month of the original date, but space isn't guaranteed.")
    _efzm_inside = [
        'The museum shop and café can only be used with an entry ticket.',
        "There are coin lockers on the 1st floor (they take a ¥100 coin, returned after use); bags too big for them can be left at the counter.",
        "Strollers can't go into the exhibition areas. There's a stroller parking area, and the museum suggests using a baby carrier.",
        "Photos and video aren't allowed in some exhibition areas or in the F Theater. Elsewhere you can take photos, but no flash in the exhibition areas.",
        "There's a free audio guide on your own phone: scan the QR code in the museum and enter the day's password posted inside (it changes daily).",
        "There's no ATM in the museum.",
    ]
    _efzm_access = [
        'The nearest station is Noborito (Odakyu Line and JR Nambu Line), about 15 minutes at the fastest from Shinjuku or Shibuya.',
        'From Noborito Station, a Kawasaki city shuttle bus (paid) runs straight to the museum about every 10 to 15 minutes and takes about 9 minutes. '
        'Adults ¥220, children ¥110, by IC card such as Suica or in cash.',
        'You can also walk from Mukogaoka-yuen Station (Odakyu Line) or Shukugawara Station (JR Nambu Line).',
        'The museum has no car park and asks visitors not to come by car.',
    ]
    _efzm_addr = '2-8-1 Nagao, Tama-ku, Kawasaki, Kanagawa'
    if len(FZM['inside']) != len(_efzm_inside) or len(FZM['access']) != len(_efzm_access):
        _en_todo.append('藤子不二雄博物館：inside／access 的條數和英文對不上')
    _efzm_hours = FZM['hours'].replace('～', ' to ')

    _efzm_cta = (f'<a class="cta" href="{html.escape(FZM["_來源"]["etix"])}" target="_blank" rel="nofollow noopener" hreflang="ja">'
                 '<span class="ci">🎫</span><span class="ct"><b>Buy on the official ticket site (e-tix)</b>'
                 '<s>Credit card; no fee for QR code tickets</s></span><span class="ca">→</span></a>')
    _efzm_ghibli = EN_PAGES.get('/japan-ghibli-museum/')

    _efzm_faq = [
     ('When do Fujiko F. Fujio Museum tickets go on sale?',
      _efzm_sale + f' The next sale is at 10:00 on {_EN_MON[_fzm_next[0].month - 1]} {_fzm_next[0].day}, '
      f'for visits from {_EN_MON[_fzm_next[1].month - 1]} {_fzm_next[1].day} to {_EN_MON[_fzm_next[2].month - 1]} {_fzm_next[2].day}.'),
     ('Can I buy tickets at the museum?', _efzm_same),
     ('Can I buy tickets from an agent?',
      'The official ticket site says tickets can only be booked through it, and that resale is strictly prohibited. '
      "The museum's site doesn't list any agents, so this page only covers the official ticket site."),
     ('How do overseas visitors buy tickets?',
      'On the official ticket site e-tix, choose the date, time slot and number of tickets, and pay by VISA, MASTER, JCB or AMEX credit card. '
      'Choose the QR code ticket to avoid fees; the QR code in the confirmation email is your ticket. ' + _efzm_max),
     ('How much are tickets?',
      'Adults and university students ¥1,000, high school and junior high students ¥700, children aged 4 and over ¥500. ' + _efzm_price_note),
     ('Can I cancel or change the date?', _efzm_cancel + ' ' + _efzm_change),
     ("When should I arrive? What if I'm late?",
      "You must go in within 60 minutes of the start of the time slot on your ticket; a 10:00 ticket, for example, means entering between 10:00 and 11:00. "
      "Arriving early doesn't get you in sooner."),
     ('How long can I stay? Can I go out and come back?',
      f"There's no time limit once you're in, and you can stay until closing at {FZM['hours'].split('～')[-1]}; you can't go back in once you leave."),
     ('When is the museum closed?', _efzm_closed),
     ('Do I need a ticket just for the shop or café?', 'Yes. The museum shop and café are only for people with an entry ticket.'),
     ('How do I get there?', _efzm_access[0] + ' ' + _efzm_access[1]),
    ]
    _efzm_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                           'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _efzm_faq]},
                          ensure_ascii=False)

    write('en/japan-fujiko-museum/index.html',
      en_head('Fujiko F. Fujio Museum Tickets: On Sale the 5th and 20th of Each Month, Prices, Time Slots and Cancellation (Doraemon Museum)',
              "The Fujiko F. Fujio Museum in Kawasaki (often called the Doraemon Museum) doesn't sell tickets at the door. "
              'Tickets for a set date and time go on sale at 10:00 on the 5th of each month for the 16th to the end of the month, and on the 20th for the 1st to the 15th of the next month. '
              'Updated daily: the next sale date, prices, the 7 entry slots, cancellation, Tuesday closures and getting there.',
              '/japan-fujiko-museum/', '<script type="application/ld+json">' + _efzm_ld + '</script>')
      + en_topnav('/japan-fujiko-museum/')
      + '<h1>Fujiko F. Fujio Museum: how to get tickets</h1>'
      + '<p class="lede">The Kawasaki City Fujiko F. Fujio Museum (often called the Doraemon Museum) is in Kawasaki, Kanagawa. '
        "Entry is by advance booking only, and there are no tickets at the door. The rules below are from the museum's official site and its official ticket site, e-tix, "
        f'checked on {FZM["checked"]}; the sale dates follow the fixed official schedule and update every day.</p>'
      + '<div class="today">'
        f'<div class="tday">Japan time, {_efzm_md(_fzm_today)}</div>'
        f'<div class="tans">Tickets are on sale for visits up to {_efzm_md(_fzm_until)}</div>'
        f'<div class="tsub">The next sale is at 10:00 on {_efzm_md(_fzm_next[0].date())} ({_efzm_when}), '
        f'for visits from {_efzm_md(_fzm_next[1])} to {_efzm_md(_fzm_next[2])}.'
        + (" Today is a Tuesday, normally a closing day." if _fzm_tue else '') + '</div>'
        "<div class=\"tbuf\">Once a time slot sells out, it's gone, and the museum doesn't take phone bookings.</div></div>"
      + '<div class="tldr"><ul>'
        "<li><b>No tickets at the door</b>: buy on the official ticket site first. If a slot on the day still has space, you can buy it up to 45 minutes after the slot starts.</li>"
        '<li><b>Closed on Tuesdays</b>, and over the New Year holidays. It sometimes opens on a Tuesday; check the official announcements.</li>'
        "<li><b>Official site only, no resale</b>: so this page doesn't list any agents, only the official ticket site.</li>"
        '</ul></div>'
      + '<h2>Which dates go on sale when</h2>'
      + '<div class="tw"><table><tr><th>On sale (Japan time)</th><th>Visit dates</th><th>Status</th></tr>'
      + _efzm_rows + '</table></div>'
      + f'<p class="disc">{html.escape(_efzm_sale)} This is the fixed official schedule, and this page works the dates out from it; '
        'to see which slots are actually left, check the official ticket site.</p>'
      + '<h2>Prices</h2>'
      + '<div class="tw narrow"><table><tr><th>Ticket</th><th>Age</th><th>Price</th></tr>' + _efzm_price + '</table></div>'
      + f'<p class="disc">{html.escape(_efzm_price_note)} {html.escape(_efzm_max)} Prices include tax.</p>'
      + '<h2>Entry time slots</h2>'
      + f'<p class="lede">{html.escape(_efzm_slot_rule)}</p>'
      + '<div class="tw narrow"><table><tr><th>Entry slot</th><th>Go in</th></tr>' + _efzm_slots + '</table></div>'
      + f'<p class="disc">Open {_efzm_hours}, last entry {FZM["last_entry"]}.</p>'
      + '<h2>How to buy</h2>'
      + '<ul class="lede">'
        f'<li><b>QR code ticket (recommended)</b>: {html.escape(_efzm_qr)}</li>'
        f'<li><b>Pay and collect at 7-Eleven</b>: {html.escape(_efzm_711)}</li></ul>'
      + _efzm_cta
      + f'<p class="disc">This is the museum\'s official ticket site (in Japanese); this site earns nothing from it. '
        f'The museum\'s own site has <a href="{html.escape(FZM["_來源"]["english"])}" target="_blank" rel="nofollow noopener">an English page</a>.</p>'
      + '<h2>Cancelling and changing the date</h2>'
      + f'<ul class="lede"><li>{html.escape(_efzm_cancel)}</li><li>{html.escape(_efzm_change)}</li></ul>'
      + '<h2>Inside the museum</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _efzm_inside) + '</ul>'
      + '<h2>Getting there</h2>'
      + '<ul class="lede">' + ''.join(f'<li>{html.escape(x)}</li>' for x in _efzm_access)
      + f'<li>Address: {html.escape(_efzm_addr)}</li></ul>'
      + (f'<p class="lede">Another museum where you book a timed ticket in advance: the <a href="{U(_efzm_ghibli)}">Ghibli Museum</a>.</p>'
         if _efzm_ghibli else '')
      + faq_visible(_efzm_faq, 'FAQ')
      + '<p class="disc">Prices, the sale schedule and entry rules are as stated by the Fujiko F. Fujio Museum and its official ticket site; '
        'this summary may miss things. This page has no connection with the museum.</p>'
      + en_foot())
    pages.append(('/en/japan-fujiko-museum/', 0.6))
