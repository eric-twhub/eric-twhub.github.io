# page: /nagasaki/huis-ten-bosch/ | Huis Ten Bosch: ticket prices by day, hotels and where to buy | Tickets and attractions
# 豪斯登堡英文版。資料同 htb.json；特定日、花火日、營業時間沿用中文段算好的 _htb_sp／_htb_ev／_htb_hours／_htb_blank／_htb_evs。
# _EHTB_OF 是翻譯當時 htb.json（不含 checked、hours、price、special_days、special_until、event_days、bogo_checked、klook 與底線開頭的註記）的雜湊：
# 中文改了會印「英文版待更新」，改完英文後換成新雜湊。活動（events）以中文 name 對應 _EHTB_EV，對不上的那一項英文頁先不放。
# 英文頁不放台幣、Klook、eSIM 與機票；KKday 只放中文段本來就有的 3988（英文商品頁）。
if 'HTB' in globals() and '_htb_hours' in globals():
    _EHTB_OF = '5a1abda8'
    _ehtb_src = {k: v for k, v in HTB.items()
                 if k not in ('checked', 'hours', 'price', 'special_days', 'special_until', 'event_days', 'bogo_checked', 'klook')
                 and not k.startswith('_')}
    _ehtb_h = hashlib.sha1(json.dumps(_ehtb_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ehtb_h != _EHTB_OF:
        _en_todo.append(f'豪斯登堡：htb.json 改過（新雜湊 {_ehtb_h}），對照英文更新後改 _EHTB_OF')

    _ehtb_wd = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _ehtb_md(d, wd=False, y=False):
        return ((f'{_ehtb_wd[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}'
                + (f', {d.year}' if y else ''))

    def _ehtb_mds(ds):
        # 連續日併成「Dec 24–30」
        out, i = [], 0
        while i < len(ds):
            j = i
            while j + 1 < len(ds) and (ds[j + 1] - ds[j]).days == 1:
                j += 1
            if i == j:
                out.append(_ehtb_md(ds[i]))
            elif ds[i].month == ds[j].month:
                out.append(f'{_ehtb_md(ds[i])}–{ds[j].day}')
            else:
                out.append(f'{_ehtb_md(ds[i])} to {_ehtb_md(ds[j])}')
            i = j + 1
        return ', '.join(out)

    def _ehtb_li(label, text):
        return f'<li><b>{html.escape(label)}</b>: {html.escape(text)}' + ('' if text.endswith('.') else '.') + '</li>'

    def _ehtb_kind(d):
        if d in _htb_ev:
            return 'Fireworks day'
        if d in _htb_sp:
            return 'Special day'
        if d <= _htb_until:
            return 'Regular day'
        return 'Not yet published'

    _ehtb_age = ['Adult (18 and over)', 'Junior high and high school', 'Elementary school', 'Age 4 to preschool', '65 and over']
    _ehtb_age_note = 'Children 3 and under are free.'
    _ehtb_multi = ('1.5DAY and 2DAY prices follow the first day: if the first day is a special day you pay the special-day price; '
                   'if only the second day is, you pay the regular price.')
    _ehtb_web = {
        'pay': 'credit cards only',
        'login': 'You need to register as a member of the official site',
        'entry': 'Show the QR code on the ticket page on your phone and walk straight in',
        'cancel': "No cancellations or refunds once bought",
        'change': ('For tickets bought on or after Jun 28, 2026, you can change the date up to 3 days before your visit: '
                   'buy a ticket for the new date, then apply through the form, and the park refunds the old ticket '
                   "(you can't rebuy for the same date)"),
    }
    _ehtb_counter = ("1DAY tickets are also sold at the gate. After 3 tickets go on sale at the window at 14:30 on the day and aren't sold on Dec 31. "
                     '1.5DAY and 2DAY tickets are sold on site only')
    _ehtb_agency = ("The official site says that if a ticket bought through a travel agency has no QR code, "
                    'you exchange it at the ticket office on the day')
    _ehtb_resale = "The official site warns that tickets resold on auction sites or social media can't be used"
    _ehtb_hotel = ('Stay at one of the 5 official hotels (Hotel Europe, Hotel Amsterdam, Forest Villa, Hotel Den Haag, Hotel Rotterdam) '
                   "and buy a 1DAY or After 3 ticket for your check-in day: the front desk gives you the next day's admission ticket free "
                   '(children aged 4 to 12 sharing a bed included)')
    _ehtb_harbor = 'The Harbor Zone (ハーバーゾーン) outside the entrance gate is normally free to enter, except on fireworks days'
    _ehtb_night = ("Every night there's a light projection show, 'Shower of Lights' (シャワー・オブ・ライツ), with added fireworks "
                   'on Nov 21–22, Dec 24–25, Jan 1–3 and Jan 9–10')
    _ehtb_hours_note = 'Last entry is 1 hour before closing.'
    _ehtb_acc = {
        'jr': ("The limited express 'Huis Ten Bosch' from JR Hakata Station takes about 1 hour 45 minutes to JR Huis Ten Bosch Station, "
               'then it\'s 5 to 7 minutes on foot to the entrance'),
        'bus_fuk': 'A highway bus from the Fukuoka Airport international terminal takes about 125 minutes (booking required, only 2 round trips a day)',
        'bus_ngs': 'A bus from stop 2 at Nagasaki Airport takes about 60 to 70 minutes (no booking needed)',
        'fw_bus': "On the fireworks day the Nagasaki Airport bus doesn't stop at the usual 'Huis Ten Bosch' stop but at a temporary stop",
    }
    _ehtb_kk = {
        'plans': '1-day passport and afternoon entry (After 3), plus packages with a Kyushu JR Pass or SUNQ bus pass',
        'cancel': 'Marked as free cancellation',
        'entry': 'No exchange at a window: scan the QR code at the entrance',
    }
    # 活動：中文 name → (英文名, 英文說明)
    _EHTB_EV = {
        '燈海「The Starlight Millions」': ("'The Starlight Millions' illuminations", 'Lights across the whole park'),
        '聖誕活動與米飛兔聖誕': ('Christmas events and Miffy Christmas', ''),
        '九州一大花火まつり': ('Kyushu Ichidai Hanabi Matsuri (fireworks festival)',
                        '18:45–20:30 (planned), 22,000 fireworks, with the park open until 24:00. Viewing seats are sold separately, '
                        'and you need an admission ticket as well'),
        '年末倒數活動': ('Year-end countdown events',
                    'Shows every night and 5,000 fireworks at midnight on Dec 31; you need an admission ticket to watch'),
    }

    _ehtb_rows = []
    for key, label, note in [('1day', '1DAY', 'All day'), ('after3', 'After 3', 'Entry from 15:00'),
                             ('1.5day', '1.5DAY', 'From 15:00 on day 1 plus all of day 2; sold on site only'),
                             ('2day', '2DAY', '2 consecutive days; sold on site only')]:
        for k2, l2 in [('general', 'regular day'), ('special', 'special day'), ('event', 'fireworks day')]:
            ps = _htb_P[key].get(k2)
            if not ps or (k2 == 'event' and not _htb_ev):
                continue
            _ehtb_rows.append(f'<tr><td class="nm"><b>{label}, {l2}</b><br><small style="color:var(--dim)">{note}</small></td>'
                              + ''.join(f'<td class="nm">¥{p:,}</td>' for p in ps) + '</tr>')
    _ehtb_hdr = '<tr><th>Ticket</th>' + ''.join(f'<th>{html.escape(a)}</th>' for a in _ehtb_age) + '</tr>'

    _ehtb_ev_txt = ', '.join(_ehtb_md(d) for d in sorted(_htb_ev)) + ' (fireworks festival)'
    _ehtb_sp_txt = _ehtb_mds(_htb_sp)
    _ehtb_until = _ehtb_md(_htb_until, y=True)

    _ehtb_14 = ''.join(
        f'<tr><td class="nm"><b>{_ehtb_md(d, wd=True)}</b></td><td class="nm">{_ehtb_kind(d)}</td>'
        + (f'<td class="nm">{v[0]}–{v[1]}</td><td class="nm">{v[2]}</td>' if v
           else '<td class="nm">Blank on the official chart</td><td class="nm">–</td>')
        + '</tr>'
        for d, v in _htb_hours[:14])

    _ehtb_evs = []
    for e in _htb_evs:
        t = _EHTB_EV.get(e['name'])
        if not t:
            _en_todo.append(f'豪斯登堡：活動「{e["name"]}」沒有英文')
            continue
        _ehtb_evs.append((e, t))

    def _ehtb_when(e):
        f, t = _htb_D(e['from']), _htb_D(e['to'])
        return (_ehtb_md(f) if f == t else f'{_ehtb_md(f)} to {_ehtb_md(t)}' if f.year == t.year
                else f'{_ehtb_md(f, y=True)} to {_ehtb_md(t, y=True)}')

    _ehtb_evli = ''.join(f'<li><b>{html.escape(t[0])}</b> ({_ehtb_when(e)})' + (f': {html.escape(t[1])}.' if t[1] else '') + '</li>'
                         for e, t in _ehtb_evs)

    _ehtb_blank_txt = (f"The official opening-hours chart is blank for {_ehtb_mds(_htb_blank)}, with no reason given; check the official site before going on those days. "
                       if _htb_blank else '')
    _ehtb_hl_txt = (f"Opening hours after {_ehtb_md(_htb_hlast, y=True)} haven't been published yet." if _htb_hlast else '')
    _ehtb_bogo = _htb_D(HTB['bogo_checked'])

    _ehtb_kkbox = adbox_tickets(
        [{'provider': 'kkday', 'id': HTB['kkday']['id'], 'url': f'https://www.kkday.com/en/product/{HTB["kkday"]["id"]}',
          'name': 'Huis Ten Bosch admission ticket', 'area': 'Sasebo, Nagasaki', 'note': ''}],
        'en_nagasaki-huis-ten-bosch', 'Huis Ten Bosch tickets on KKday',
        "KKday is one of the online travel agencies the official site's foreign-language ticket page links to.",
        "Prices and availability as shown on KKday; this page doesn't list prices.", en=True)

    _ehtb_fw = ''.join(f'{t[0]} ({_ehtb_when(e)}): {t[1]}. ' for e, t in _ehtb_evs
                       if ('花火' in e['name'] or '倒數' in e['name']) and t[1])

    _ehtb_faq = [
     ('How much are Huis Ten Bosch tickets?',
      f'A 1DAY passport for an adult is ¥{_htb_a1:,} on regular days and ¥{_htb_a1s:,} on special days'
      + (f', and ¥{_htb_a1e:,} on {_ehtb_ev_txt}' if _htb_ev else '')
      + f'. There are separate prices for junior high and high school students, elementary school children, ages 4 to preschool, '
      f'and 65 and over. {_ehtb_age_note} The After 3 ticket, for entry from 15:00, is cheaper.'),
     ('Which days are special days?',
      (f'The special days listed in the official FAQ (still to come): {_ehtb_sp_txt}. ' if _htb_sp else '')
      + f"Special days after {_ehtb_until} haven't been published yet. " + _ehtb_multi),
     ('Is there a buy-one-get-one-free deal?',
      'The official site has no buy-one-get-one-free offer and no special price for overseas visitors. '
      f'When this site checked the KKday product page on {_ehtb_md(_ehtb_bogo, y=True)}, it had no buy-one-get-one plan either. '
      'Platforms run promotions from time to time; check the page when you book.'),
     ('Do the park hotels include tickets?', _ehtb_hotel + ". Hotels outside the park don't offer this."),
     ('Can I get a refund on tickets from the official site?',
      f'No: {_ehtb_web["cancel"][0].lower() + _ehtb_web["cancel"][1:]}. But {_ehtb_web["change"][0].lower() + _ehtb_web["change"][1:]}.'),
     ('Are KKday tickets valid?',
      "Yes. The official site's foreign-language ticket page lists KKday among its online travel agencies for admission tickets. "
      f"KKday says there's no need to exchange it at a window: you scan the QR code at the entrance. {_ehtb_agency}. {_ehtb_resale}."),
     ('Can I buy tickets at the gate?', _ehtb_counter + '.'),
     ('What are the opening hours?',
      'Usually 10:00–21:00 on weekdays, and until 22:00 on Saturdays and the day before a run of holidays; last entry is 1 hour before closing. '
      + _ehtb_blank_txt + _ehtb_hl_txt),
     ('What time are the fireworks?', _ehtb_fw + _ehtb_night + '.'),
     ('How do I get to Huis Ten Bosch from Fukuoka?',
      f'{_ehtb_acc["jr"]}. {_ehtb_acc["bus_fuk"]}. From Nagasaki Airport: {_ehtb_acc["bus_ngs"][0].lower() + _ehtb_acc["bus_ngs"][1:]}.'),
    ]
    _ehtb_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                           'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ehtb_faq]},
                          ensure_ascii=False)
    _ehtb_w = _ehtb_web

    write('en/nagasaki/huis-ten-bosch/index.html',
      en_head('Huis Ten Bosch Tickets: Prices on Regular and Special Days, Free Next-Day Entry for Hotel Guests, Where to Buy',
              f'Huis Ten Bosch 1DAY passports cost ¥{_htb_a1:,} on regular days and ¥{_htb_a1s:,} on special days. Updated daily: '
              'official prices and the special-day list, whether official tickets can be refunded, free next-day entry at the official hotels, '
              'whether KKday is an official seller, opening hours, fireworks and how to get there.',
              '/nagasaki/huis-ten-bosch/', '<script type="application/ld+json">' + _ehtb_ld + '</script>')
      + en_topnav('/nagasaki/huis-ten-bosch/')
      + '<h1>Huis Ten Bosch tickets: prices by day, and where to buy</h1>'
      + '<p class="lede">Huis Ten Bosch (ハウステンボス) is a theme park in Sasebo, Nagasaki Prefecture, about 1 hour 45 minutes by JR from Hakata. '
        'Prices, opening hours and rules below are from the official Huis Ten Bosch site, its FAQ and its foreign-language ticket page, '
        f'checked on {HTB["checked"]}. Dates update daily.</p>'
      + '<div class="tldr"><ul>'
        f'<li><b>Adult 1DAY from ¥{_htb_a1:,}</b>: ¥{_htb_a1s:,} on special days'
        + (f', ¥{_htb_a1e:,} on {_ehtb_ev_txt}' if _htb_ev else '') + '. After 3, for entry from 15:00, is a good deal cheaper.</li>'
        + (f'<li><b>Coming special days</b>: {_ehtb_sp_txt} (published up to {_ehtb_md(_htb_until)}).</li>' if _htb_sp else '')
        + "<li><b>Stay at one of the 5 official hotels and the next day's ticket is free</b>: buy a 1DAY or After 3 ticket for your check-in day, "
          "and the front desk gives you the next day's ticket.</li>"
          '<li><b>No buy-one-get-one deal</b>: not on the official site, and not on KKday when checked.</li>'
          "<li><b>Official online tickets can't be refunded</b>, but the date can be changed up to 3 days before. KKday marks its ticket as free cancellation.</li>"
          "<li><b>KKday is an agency the official site links to</b> from its foreign-language ticket page.</li>"
        + (f'<li><b>Opening hours blank for {_ehtb_mds(_htb_blank)}</b>: the official site gives no reason; check before going.</li>' if _htb_blank else '')
        + '</ul></div>'
      + '<h2>Prices: regular days, special days and fireworks days</h2>'
      + '<p class="lede">The official site splits days into regular days and special days (tokutei-bi, 特定日: some weekends, and Christmas to early January). '
        '1DAY, After 3, 1.5DAY and 2DAY tickets each have the two prices, and fireworks festival days have their own price.</p>'
      + '<div class="tw"><table>' + _ehtb_hdr + ''.join(_ehtb_rows) + '</table></div>'
      + f'<p class="disc">{html.escape(_ehtb_age_note)} {html.escape(_ehtb_multi)} '
        "The official site lists regular-day prices as 'from'; the ticket page shows the actual price. Prices include tax.</p>"
      + (f'<p class="lede"><b>Special days</b> (from the official FAQ, still to come): {_ehtb_sp_txt}. '
         f"Special days after {_ehtb_until} haven't been published yet.</p>" if _htb_sp else
         f"<p class=\"lede\">Special days after {_ehtb_until} haven't been published yet.</p>")
      + ('<details class="faq"><summary>Opening hours and price type for the next 14 days</summary><div>'
         '<div class="tw narrow"><table><tr><th>Date</th><th>Price type</th><th>Open</th><th>Last entry</th></tr>'
         + _ehtb_14 + '</table></div></div></details>' if _ehtb_14 else '')
      + '<h2>At the gate, official online ticket or KKday</h2>'
      + '<div class="tw"><table><tr><th>Where you buy</th><th>Cancelling and changing</th><th>Getting in</th><th>Notes</th></tr>'
        '<tr><td class="nm"><b>Ticket window</b></td><td class="nm">–</td><td class="nm">Walk straight in</td>'
        '<td class="nm">The only place to buy 1.5DAY and 2DAY; After 3 goes on sale at 14:30 on the day</td></tr>'
        f'<tr><td class="nm"><b>Official online ticket</b></td><td class="nm">{html.escape(_ehtb_w["cancel"])}; date can be changed up to 3 days before</td>'
        f'<td class="nm">{html.escape(_ehtb_w["entry"])}</td><td class="nm">{html.escape(_ehtb_w["login"])}; {html.escape(_ehtb_w["pay"])}</td></tr>'
        f'<tr><td class="nm"><b>KKday</b></td><td class="nm">{html.escape(_ehtb_kk["cancel"])}</td>'
        f'<td class="nm">{html.escape(_ehtb_kk["entry"])}</td><td class="nm">{html.escape(_ehtb_kk["plans"])}</td></tr>'
        '</table></div>'
      + f'<p class="disc">{html.escape(_ehtb_agency)}. Platform cancellation rules are as on the plan page when you book. {html.escape(_ehtb_resale)}.</p>'
      + '<h2>Where to buy</h2>'
      + f'<a class="cta" href="{html.escape(HTB["src_ticket"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🎫</span><span class="ct"><b>Official Huis Ten Bosch prices and online tickets</b>'
        "<s>Membership needed, credit cards only, no refunds; in Japanese</s></span><span class=\"ca\">→</span></a>"
      + f'<a class="cta" href="{html.escape(HTB["src_multi"])}" target="_blank" rel="nofollow noopener">'
        '<span class="ci">🌐</span><span class="ct"><b>Official foreign-language ticket page</b>'
        '<s>Links to the online travel agencies the park works with</s></span><span class="ca">→</span></a>'
      + _ehtb_kkbox
      + "<p class=\"disc\">This site earns nothing from the official site. KKday's prices and plans are as shown on KKday.</p>"
      + '<h2>Staying at a park hotel: next day free</h2>'
      + f"<p class=\"lede\">{html.escape(_ehtb_hotel)}. You only pay for your check-in day's ticket; you don't buy one for the second day.</p>"
      + '<h2>Illuminations, fireworks and events</h2>'
      + '<ul class="lede">' + _ehtb_evli + _ehtb_li('Night show', _ehtb_night) + _ehtb_li('Harbor Zone', _ehtb_harbor) + '</ul>'
      + "<p class=\"disc\">The official event pages don't list start times for the illuminations and night shows; check the notices in the park on the day.</p>"
      + '<h2>Opening hours</h2>'
      + f'<p class="lede">Usually 10:00–21:00 on weekdays, and until 22:00 on Saturdays and the day before a run of holidays. {_ehtb_hours_note} '
        f'{html.escape(_ehtb_blank_txt)}{html.escape(_ehtb_hl_txt)}</p>'
      + '<h2>Getting there</h2>'
      + '<ul class="lede">'
        + _ehtb_li('From Hakata', _ehtb_acc['jr']) + _ehtb_li('From Fukuoka Airport', _ehtb_acc['bus_fuk'])
        + _ehtb_li('From Nagasaki Airport', _ehtb_acc['bus_ngs'])
        + (_ehtb_li('On the fireworks day', _ehtb_acc['fw_bus']) if _htb_ev else '')
        + '</ul>'
      + faq_visible(_ehtb_faq, 'FAQ')
      + '<p class="disc">Prices, opening hours and rules are as stated by the official Huis Ten Bosch site; this summary may miss something. '
        'This page is a summary of public information and has no connection with Huis Ten Bosch.</p>'
      + en_foot(True))
    pages.append(('/en/nagasaki/huis-ten-bosch/', 0.6))
