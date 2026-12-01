# page: /okinawa/churaumi/ | Churaumi Aquarium: tickets, hours and feeding times | Tickets and attractions
# 美麗海水族館英文版。資料同 churaumi.json；日期、票價、延長營業、休館與海豚劇場停演都直接讀 json 當場算，
# 只有中文說明文字在這個檔翻成英文（_ECH 以 json 欄位名對應）。
# _ECH_OF 是翻譯當時 churaumi.json（不含 _ 開頭的註解、checked、bogo_note、klook）的雜湊：中文改了會印「英文版待更新」。
# 英文頁不放台幣、Klook（含 klook_card）、買一送一那題、飛沖繩的機票與台灣向的互連；KKday 18680 是中文頁本來就放的門票。
if 'CHU' in globals():
    _ECH_OF = '668ff3be'
    _ech_src = {k: v for k, v in CHU.items() if not k.startswith('_') and k not in ('checked', 'bogo_note', 'klook')}
    _ech_h = hashlib.sha1(json.dumps(_ech_src, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:8]
    if _ech_h != _ECH_OF:
        _en_todo.append(f'美麗海水族館：churaumi.json 改過（新雜湊 {_ech_h}），對照 en_pages/okinawa-churaumi.py 更新英文後改 _ECH_OF')

    _ECH = {
     'age': {'大人': 'Adults', '高中生': 'High school students', '國中小': 'Elementary and junior high', '未滿 6 歲': 'Under 6'},
     'age_note': ("School years follow Japan's April start, and you may be asked for ID to confirm your age or student status. "
                  "There's no resident price and no senior discount."),
     'new_year': 'Open as usual over the New Year, planned hours 8:30 to 18:30 (last entry 17:30)',
     'outside': 'the Dolphin Theater, Dolphin Lagoon, Sea Turtle Pool and Manatee Pool outside the aquarium',
     'web_valid': 'use within 1 month of purchase, no set date',
     'web_cancel': ("no cancellations, refunds or date changes for your own reasons; if you have to cancel because of a typhoon or other "
                    'natural disaster, contact the aquarium directly'),
     'web_entry': 'scan the QR code on your online ticket at the entrance gate',
     'web_pay': 'credit card, Paidy (a Japanese pay-later service) or PayPay',
     'web_queue': 'When it is crowded or entry is being limited, you still queue to get in with an online ticket',
     'kk_valid': 'two plans: one says valid for 1 month from purchase, the other for 30 days from purchase',
     'kk_cancel': "no cancellations once bought, and lost tickets can't be reissued",
     'kk_entry': 'no exchange needed, show the QR code to get in',
     'kk_combo': 'There is also a set with a one-day pass for the Okinawa monorail (Yui Rail)',
     'reentry': 'You can go back in on the same day: show your ticket when you return.',
     'duration': ('The official site says an average visit takes 1.5 to 2 hours, not counting the Dolphin Theater, Dolphin Lagoon, '
                  'Sea Turtle Pool and Manatee Pool outside.'),
     'feed': {'黑潮之海（鯨鯊大水槽）': 'Kuroshio Sea (the whale shark tank)', '熱帶魚之海': 'Tropical Fish Sea',
              '看鬼蝠魟進食': 'Watch the manta rays feed', '大水槽的魚一起進食': 'The fish in the big tank are fed together'},
     'feed_note': 'Times can change or be cancelled without notice if the animals are unwell.',
     'exploration': ("Look down into the Kuroshio Sea tank from above, on the 4th floor. No booking needed. The way in is a dedicated lift in the "
                     "whale shark and manta ray area on the 1st floor; at other times it's closed while staff look after the animals."),
     'backyard': ("A 30-minute backstage tour of the Kuroshio Sea, ¥2,000 per person plus admission. Three tours a day at 10:00, 11:00 and 13:00, "
                  'one group of up to 5 people each. Tickets go on sale on Asoview at 10:00, 30 days before the tour. You need to understand everyday '
                  "Japanese, and if you're 10 minutes or more late it counts as a cancellation, with no refund."),
     'dolphin_free': "The Dolphin Theater is free and doesn't need an aquarium ticket.",
     'car': 'About 2 hours by car from Naha Airport on the expressway',
     'bus': 'About 2 hours 30 minutes by highway bus (another part of the official FAQ says about 3 hours)',
     'walk': "From the Kinen Koen-mae bus stop it's about a 10-minute walk to the aquarium entrance",
     'park': 'All parking at Ocean Expo Park is free; the closest to the aquarium is the North Gate multi-storey car park (P7)',
     'bus_co': ('The buses from the airport listed on the official site are the Okinawa Airport Shuttle (沖縄エアポートシャトル), the Yanbaru Express Bus '
                "(やんばる急行バス) and local routes 111 and 117. Routes and stops differ, so check each bus company's timetable before you go"),
    }

    def _ech_t(key, zh):
        e = _ECH[key].get(zh)
        if e is None:
            _en_todo.append(f'美麗海水族館：{key}「{zh}」沒有英文')
        return e

    _ech_today = NOW.astimezone(datetime.timezone(datetime.timedelta(hours=9))).date()
    _ech_D = datetime.date.fromisoformat
    _ECH_WD = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')

    def _ech_d(d, wd=False, y=True):
        return (f'{_ECH_WD[d.weekday()]}, ' if wd else '') + f'{_EN_MON[d.month - 1]} {d.day}' + (f', {d.year}' if y else '')

    def _ech_hrs(s):
        return s.replace('～', ' to ')

    def _ech_li(label, text):
        return f'<li><b>{label}</b>: {html.escape(text)}</li>'

    def _ech_y(p):
        if p is None:
            return '–'
        return 'Free' if p == 0 else f'¥{p:,}'

    _ech_p = CHU['price']
    _ech_g = _ech_p['general']
    _ech_ages = [_ech_t('age', a) or a for a in CHU['age']]
    _ech_hdr = '<tr><th>Ticket</th>' + ''.join(f'<th>{html.escape(a)}</th>' for a in _ech_ages) + '</tr>'
    _ech_rows = ''.join(
        f'<tr><td class="nm"><b>{n}</b></td>' + ''.join(f'<td class="nm">{_ech_y(p)}</td>' for p in ps) + '</tr>'
        for n, ps in (('General', _ech_g), ('Annual pass (unlimited visits for a year)', _ech_p['passport']),
                      ('Group (20 or more paying together)', _ech_p['group'])))
    _ech_pp_twice = _ech_p['passport'][0] == 2 * _ech_g[0]

    # 延長營業：只列還沒結束的；全都過了就說明年還沒公布（和中文頁同一套）
    _ech_ext = [e for e in CHU['extended'] if _ech_D(e['to']) >= _ech_today]
    if _ech_ext:
        _ech_ext_txt = 'Extended hours: ' + '; '.join(
            f'{_ech_d(_ech_D(e["from"]), y=False)} to {_ech_d(_ech_D(e["to"]))}, {_ech_hrs(e["hours"])} (last entry {e["last"]})'
            for e in _ech_ext) + '.'
    else:
        _ech_y0 = _ech_D(CHU['extended'][-1]['to']).year
        _ech_ext_txt = (f'In {_ech_y0} it stayed open until 20:00 or 21:00 over Golden Week and in July and August; '
                        f"the {_ech_y0 + 1} extended dates haven't been announced yet.")
    _ech_cu = _ech_D(CHU['closed_until'])
    if _ech_today <= _ech_cu:
        _ech_closed = f'The official site says there are no planned closing days until {_ech_d(_ech_cu)} (except unscheduled closures for typhoons and the like).'
    else:
        _ech_closed = f'The official no-closure period ran until {_ech_d(_ech_cu)}; for closures after that, check the official site.'
    _ech_dp = CHU['dolphin_pause']
    _ech_dp_on = _ech_today <= _ech_D(_ech_dp['to'])
    _ech_dp_txt = (f' The Dolphin Theater is being renovated from {_ech_d(_ech_D(_ech_dp["from"]), True)} to {_ech_d(_ech_D(_ech_dp["to"]), True)}, '
                   'and there are no dolphin shows then.' if _ech_dp_on else '')

    _ech_w = CHU['web']
    _ech_kk = CHU['kkday']
    _ech_a = CHU['access']
    _ech_ex = CHU['exploration']
    _ech_feed = ''
    for _a, _b, _c in CHU['feed']:
        _ta, _tc = _ech_t('feed', _a), (_ech_t('feed', _c) if _c else '–')
        if _ta is None or _tc is None:
            continue
        _ech_feed += f'<tr><td class="nm"><b>{html.escape(_ta)}</b></td><td class="nm">{_b.replace("、", ", ")}</td><td class="nm">{html.escape(_tc)}</td></tr>'
    _ech_of_h = html.escape(CHU['src_web'])
    _ech_site_h = html.escape(CHU['src'])

    _ech_kks = []
    if _ech_kk.get('id') == '18680':
        _ech_kks = [{'provider': 'kkday', 'id': '18680', 'url': 'https://www.kkday.com/en/product/18680',
                     'name': 'Okinawa Churaumi Aquarium admission ticket', 'area': 'Motobu, Okinawa', 'note': ''}]
    else:
        _en_todo.append(f'美麗海水族館：KKday 商品換成 {_ech_kk.get("id")}，英文頁先不放')
    _ech_ad = (adbox_tickets(_ech_kks, 'en_churaumi', 'Churaumi Aquarium tickets on KKday',
                             f'QR code entry, {_ECH["kk_cancel"]}',
                             "Prices and availability as shown on KKday; this page doesn't list prices.", en=True) if _ech_kks else '')

    _ech_faq = [
     ('Do I need to buy Churaumi Aquarium tickets in advance?',
      f"No. There's no booking and no set date, and you can buy at the ticket window on the day. The official online ticket costs the same as at the window "
      f'(¥{_ech_g[0]:,} for adults) and is valid for 1 month from purchase; buying ahead only saves you the queue at the window. {_ECH["web_queue"]}.'),
     ('Can I buy a ticket on the day?',
      "Yes, at the aquarium's ticket window. The official FAQ says you can buy at the window or as an official online ticket (through Asoview); "
      'group tickets and annual passes are only sold at the window.'),
     ('How much is admission?',
      f'¥{_ech_g[0]:,} for adults, ¥{_ech_g[1]:,} for high school students, ¥{_ech_g[2]:,} for elementary and junior high school students, and free under 6. '
      + _ECH['age_note']),
     ("Is there a cheaper ticket after 16:00?",
      "The current official price list only has general, annual pass and group tickets, with no price for entering after 16:00. "
      "Pages online that say it's cheaper after 16:00 are out of date."),
     ('How do KKday tickets work?',
      f'{_ECH["kk_valid"][0].upper() + _ECH["kk_valid"][1:]}; {_ECH["kk_cancel"]}; {_ECH["kk_entry"]}. The rules on the booking page are what count.'),
     ('Is the annual pass worth it?',
      f'The adult annual pass is ¥{_ech_p["passport"][0]:,}, '
      + ('exactly the price of two visits, so it pays for itself on your second visit within a year.' if _ech_pp_twice
         else f'against ¥{_ech_g[0]:,} for a general ticket.')
      + " It's only issued at the ticket window, for the holder only, and can't be transferred."),
     ('Can I leave and come back in?', _ECH['reentry']),
     ('Do I need a separate ticket for the dolphin show?', _ECH['dolphin_free'] + _ech_dp_txt),
     ('What time is the whale shark feeding?',
      'In the Kuroshio Sea tank, the manta rays are fed at 9:30, and at 15:00 and 17:00 the fish in the big tank are fed together. '
      'The Tropical Fish Sea is fed at 13:00 and 15:30. ' + _ECH['feed_note']),
     ('How long does a visit take, and what are the opening hours?',
      f'{_ECH["duration"]} The aquarium is open {_ech_hrs(CHU["hours"])}, last entry {CHU["last_entry"]}; '
      f'{_ECH["outside"]} are open {_ech_hrs(CHU["outside_hours"])}, closing earlier than the aquarium.'),
     ('How do I get there from Naha?',
      f'{_ECH["car"]}, or {_ECH["bus"][0].lower() + _ECH["bus"][1:]}. {_ECH["walk"]}. {_ECH["park"]}; the map code is {_ech_a["mapcode"]}.'),
    ]
    _ech_ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage',
                          'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in _ech_faq]},
                         ensure_ascii=False)

    _ech_see = ''.join(
        f'<a class="ct" href="{U(EN_PAGES[z])}"><b>{t}</b><s>{s}</s></a>'
        for z, t, s in (('/ishigaki/ferry/', '⛴️ Ishigaki island ferries', 'Taketomi, Iriomote and the other Yaeyama islands'),)
        if z in EN_PAGES)

    write('en/okinawa/churaumi/index.html',
      en_head(f'Okinawa Churaumi Aquarium Tickets: Do You Need to Buy Ahead? Prices (¥{_ech_g[0]:,} Adults), Hours and Feeding Times',
              "Churaumi Aquarium has no bookings and no set dates, so you can buy at the window; the official online ticket costs the same "
              f'(¥{_ech_g[0]:,} for adults), is valid for a month and can\'t be cancelled. Prices, hours, KKday tickets, feeding times in the '
              'whale shark tank, the annual pass and getting there from Naha, from the official site.',
              '/okinawa/churaumi/', '<script type="application/ld+json">' + _ech_ld + '</script>')
      + en_topnav('/okinawa/churaumi/')
      + '<h1>Okinawa Churaumi Aquarium: do you need to buy tickets ahead?</h1>'
      + "<p class=\"lede\">Okinawa Churaumi Aquarium is inside Ocean Expo Park in Motobu, in the north of Okinawa's main island. Prices and rules below are from "
        "the aquarium's official site, and the online ticket's validity and cancellation rules from the ticket page the official site links to, "
        f'checked on {CHU["checked"]}. Dates update every day.</p>'
      + '<div class="tldr"><ul>'
        f'<li><b>No need to buy ahead</b>: no booking and no set date, and the ticket window sells tickets on the day. The official online ticket costs the same '
        f'(¥{_ech_g[0]:,} for adults); buying ahead only saves you the queue at the window.</li>'
        "<li><b>Online and KKday tickets can't be cancelled</b>: they're valid for 30 days to 1 month, so buy once your plans are fixed.</li>"
        f'<li><b>To see the whale shark tank being fed</b>: the Kuroshio Sea tank is fed at 15:00 and 17:00, and last entry is {CHU["last_entry"]}, '
        "so if you're going in the afternoon, don't leave it too late.</li>"
        + (f'<li><b>No dolphin shows {_ech_d(_ech_D(_ech_dp["from"]), y=False)} to {_ech_d(_ech_D(_ech_dp["to"]), y=False)}</b>: the Dolphin Theater is being renovated.</li>'
           if _ech_dp_on else '')
        + '</ul></div>'
      + '<h2>Prices</h2>'
      + '<div class="tw"><table>' + _ech_hdr + _ech_rows + '</table></div>'
      + f'<p class="disc">Prices include tax, from the official admission page. {html.escape(_ECH["age_note"])} '
        'Group tickets are only sold at the window on the day, and annual passes are only issued at the window.</p>'
      + "<h2>Ticket window, online ticket or KKday: what's different</h2>"
      + '<div class="tw"><table><tr><th>Where</th><th>Valid</th><th>Cancelling</th><th>Getting in</th></tr>'
        '<tr><td class="nm"><b>Ticket window</b></td><td class="nm">That day</td><td class="nm">–</td><td class="nm">Buy and go straight in</td></tr>'
        f'<tr><td class="nm"><b>Official online ticket</b></td><td class="nm">{html.escape(_ECH["web_valid"])}</td>'
        f'<td class="nm">{html.escape(_ECH["web_cancel"])}</td><td class="nm">{html.escape(_ECH["web_entry"])}</td></tr>'
        f'<tr><td class="nm"><b>KKday</b></td><td class="nm">{html.escape(_ECH["kk_valid"])}</td>'
        f'<td class="nm">{html.escape(_ECH["kk_cancel"])}</td><td class="nm">{html.escape(_ECH["kk_entry"])}</td></tr>'
        '</table></div>'
      + "<p class=\"disc\">The official FAQ lists two ways to buy: the ticket window and the official online ticket (Asoview). It doesn't mention KKday. "
        "Platform prices change with exchange rates and promotions, so compare with the yen prices above before you book. "
        f'The official online ticket takes {html.escape(_ECH["web_pay"])}. {html.escape(_ECH["web_queue"])}.</p>'
      + '<h2>Where to buy</h2>'
      + f'<p class="lede">The official online ticket is sold through <a href="{_ech_of_h}" target="_blank" rel="nofollow noopener" hreflang="ja">Asoview</a> '
        "(in Japanese), at the full yen price. KKday also sells the ticket; "
        f'{html.escape(_ECH["kk_combo"][0].lower() + _ECH["kk_combo"][1:])}.</p>'
      + _ech_ad
      + '<h2>Opening hours and closures</h2>'
      + '<ul class="lede">'
        f'<li><b>Aquarium</b>: {_ech_hrs(CHU["hours"])}, last entry {CHU["last_entry"]}. {html.escape(_ech_ext_txt)}</li>'
        + _ech_li('New Year', _ECH['new_year'])
        + f'<li><b>Closures</b>: {html.escape(_ech_closed)}</li>'
        + f'<li><b>Outside the aquarium</b>: {html.escape(_ECH["outside"][0].upper() + _ECH["outside"][1:])} are open {_ech_hrs(CHU["outside_hours"])}, '
          f'closing earlier than the aquarium. {html.escape(_ECH["dolphin_free"] + _ech_dp_txt)}</li>'
        + _ech_li('Re-entry', _ECH['reentry'])
        + _ech_li('How long', _ECH['duration'])
        + '</ul>'
      + '<h2>Feeding times and the view from above the tank</h2>'
      + '<div class="tw narrow"><table><tr><th>Tank</th><th>Time</th><th>What you see</th></tr>' + _ech_feed + '</table></div>'
      + f'<p class="disc">{html.escape(_ECH["feed_note"])}</p>'
      + '<ul class="lede">'
        f'<li><b>Kuroshio Exploration</b> ({", ".join(_ech_hrs(s) for s in _ech_ex["slots"])}): {html.escape(_ECH["exploration"])}</li>'
        + _ech_li('Backstage tour (booking required)', _ECH['backyard'])
        + '</ul>'
      + '<h2>Getting there</h2>'
      + '<ul class="lede">'
        + _ech_li('By car', _ECH['car'] + f'; map code {_ech_a["mapcode"]}') + _ech_li('Parking', _ECH['park'])
        + _ech_li('By bus', _ECH['bus'] + '. ' + _ECH['bus_co']) + _ech_li('From the bus stop', _ECH['walk'])
        + '</ul>'
      + faq_visible(_ech_faq, 'FAQ')
      + (f'<h2>See also</h2><div class="cities">{_ech_see}</div>' if _ech_see else '')
      + f'<p class="disc">Prices, hours and rules are as given on the <a href="{_ech_site_h}" target="_blank" rel="nofollow noopener" hreflang="ja">'
        'Churaumi Aquarium official site</a> (in Japanese); this summary may miss something. This page is an independent summary of public information '
        'and has no connection with the aquarium.</p>'
      + en_foot(bool(_ech_ad)))
    pages.append(('/en/okinawa/churaumi/', 0.6))
